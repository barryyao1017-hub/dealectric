#!/usr/bin/env python3.12
"""Page flow, the routine (DLC-369; growth/pageflow/README.md): one run reads the signals, refreshes the maps that are
due, gates their lines, and builds every line in the queue, best score first. No line passes the gates: nothing is built.

    python3.12 tools/pageflow/run.py daily [--publish] [--model opus] [--until HH:MM] [--batch 6] [--pages N]
                                           [--clusters 1] [--cluster <id>] [--no-chats]
    python3.12 tools/pageflow/run.py sense [--clusters 1] [--cluster <id>]     # ledger, due maps, gates; builds nothing
    python3.12 tools/pageflow/run.py build <run> [--pages 3] [--cluster <id>] [--publish]
    python3.12 tools/pageflow/run.py publish <run>
    python3.12 tools/pageflow/run.py report [<run>]

  sense    1. ledger: every page's cluster, type, line and shopper traffic (what worked, what did not);
           2. for each cluster that is due (no map, a map older than maps.REFRESH_DAYS, or a partner program approved
              for the cluster since its map was built (src/links.json "clusters"); at most --clusters a run,
              proven clusters first): the choices ChatGPT offers shoppers (ask.py, when older than ASK_DAYS), then the
              decision map (maps.py: reviews, releases, breakpoints, the field, our products' honest places);
           3. gates (propose.py): real, ours in the top three, uncovered, demand; scored by prior x demand x value;
              queued lines are checked again against today's pages (a page published since covers its line).
  build    in batches of --batch lines (Barry 11-29: no page cap; each batch is its own run <date>-pf-<nn> and is
           published before the next starts, so a stop leaves the finished pages live and the rest queued):
           plan (the next lines by score, 70/20/10 across proven / adjacent / new clusters) -> product records
           -> re-read of our own products (tools/upkeep) -> two plain ChatGPT chats per question -> harvest -> openness
           gate -> research (six angles, compose, verify) -> Amazon links -> apply (validation, pick check, fastloop
           check, build, local commit) -> close -> publish.
  stops    the queue is empty; research is out of usage on every model (the unfinished lines go back to the queue);
           ChatGPT gave no answer from its full model for a whole batch (signed out, or the chat quota is used up);
           --until HH:MM (no batch starts after it); a push failed; --pages N (a cap for a run by hand).
  publish  only with --publish, or when growth/pageflow/AUTOPUBLISH exists: merge main, rebuild, push, deploy the Worker
           when the link map changed, IndexNow for the new pages. Without it a run stops after research: drafts only.
  retire   the retire rule's states advance (retire.py); nothing is retired while growth/pageflow/RETIRE_ON is absent.
--model opus runs every research call (maps, records, the six angles, compose, verify, the re-read's rewrites) on Opus 5.6
high and leaves Fable out; without it the tools' own order applies (Fable, then Opus). One routine run at a time (a lock).
Each run appends one line to growth/pageflow/log.jsonl (the daily update reads it); each batch writes runs/<run>/report.md.
"""
from __future__ import annotations

import datetime as _dt
import fcntl
from concurrent.futures import ThreadPoolExecutor
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import ledger as L  # noqa: E402
import maps as M  # noqa: E402
import propose as P  # noqa: E402
import retire as R  # noqa: E402
import angles as AF  # noqa: E402  (angle-first pages, Barry 12-13)
sys.path.append(str(Path(__file__).resolve().parents[1]))   # tools/, last: nothing there may shadow this folder
import deploypending as DP  # noqa: E402
import orders as O  # noqa: E402  (the learning loop's orders, Barry 12-20)

ROOT = C.ROOT
ASK_DAYS = 30
HERE = Path(__file__).resolve().parent
LOG = C.DATA / "log.jsonl"
SWITCH = C.DATA / "AUTOPUBLISH"
TIER_ORDER = {"proven": 0, "adjacent": 1, "new": 2}
BATCH = 6          # lines a batch; each batch is published before the next starts
MAX_TRIES = 2      # a line two runs left unfinished (not for usage or chats) stops being retried: failed:build


def say(*a) -> None:
    print(f"[pageflow {time.strftime('%H:%M:%S')}]", *a, flush=True)


def sh(*cmd, timeout: int | None = None) -> subprocess.CompletedProcess:
    """One command in its own process group: on a timeout the whole group ends. subprocess.run ends only the direct child,
    and on 12-22 a timed-out chats step left its scan driving ChatGPT for another hour."""
    p = subprocess.Popen(list(cmd), cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        out, err = p.communicate(timeout=timeout)
    except BaseException:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        p.wait()
        raise
    return subprocess.CompletedProcess(list(cmd), p.returncode, out, err)


def publish_main(timeout: int = 3600) -> tuple[subprocess.CompletedProcess, str]:
    """publish.sh with the Worker deploy tied to it (DLC-515). The deploy is marked as owed before the push when this run's
    link map differs from main's, so a crash after the push still leaves it owed; a push that fails withdraws that. After
    a push it deploys when the map changed or a deploy is owed. Returns (publish.sh's result, the worker line or "")."""
    before = sh("git", "rev-parse", "origin/main:worker/src/links-map.json").stdout.strip()
    mine = sh("git", "rev-parse", "HEAD:worker/src/links-map.json").stdout.strip()
    intent = bool(mine) and mine != before and not DP.pending() and DP.intend("page flow")
    r = sh("bash", str(HERE / "publish.sh"), timeout=timeout)
    if r.returncode:
        if intent:
            DP.withdraw()
        return r, ""
    _snap("after-publish")   # publish.sh merged main into this run: the queue, orders and ledger may have moved
    worker = ""
    if sh("git", "rev-parse", "HEAD:worker/src/links-map.json").stdout.strip() != before or DP.pending():
        ok, detail = DP.deploy("page flow")   # two tries; a failure stays owed for the next publish
        worker = "deployed" if ok else "deploy failed, pending a retry: " + detail[-200:]
    return r, worker


def step(name: str, *args, timeout: int | None = None) -> tuple[int, str]:
    """One driver step as its own process (each step re-reads the run's files, so a crash loses that step only)."""
    say(name, *args)
    r = sh("python3.12", str(HERE / "driver.py"), name, *args, timeout=timeout)
    tail = (r.stdout or "")[-3000:] + ((r.stderr or "")[-800:] if r.returncode else "")
    print(tail, flush=True)
    return r.returncode, tail


def new_partners(cid: str, m: dict) -> list[str]:
    """Programs approved for this cluster since its map was built (2026-12-08): the map never checked their stores, so
    no line can place their products until it is rebuilt. A map built before maps saved "programs" counts the programs
    with a record in the cluster as known (that was all the map prompt listed then)."""
    known = set(m["programs"]) if "programs" in m else {p["program"] for p in C.records(cid) if p.get("program")}
    return sorted(set(C.cluster_programs(cid)) - known)


def due_clusters(limit: int, only: str | None) -> list[str]:
    """Clusters whose map is built this run: those the learning loop has an open order for (up to orders.order_maps(),
    whatever their map's age: the order is in the map prompt), then the ones that are due by age or a new partner."""
    if only:
        return [only]
    first = O.ordered_clusters()[:O.order_maps()]
    return first + [c for c in _due_by_age(limit + len(first)) if c not in first][:limit]


def _due_by_age(limit: int) -> list[str]:
    due = []
    for cid, c in C.clusters().items():
        m = C.jload(C.MAPS / f"{cid}.json")
        age = C.days_between(m["built"], C.today()) if m else 10 ** 6
        if age >= M.REFRESH_DAYS or (m and new_partners(cid, m)):
            due.append((TIER_ORDER.get(c.get("tier"), 3), -age, cid))
    return [cid for *_x, cid in sorted(due)][:limit]


def sense(n_clusters: int, only: str | None, chats: bool = True) -> dict:
    import ask
    out = {"refreshed": [], "errors": []}
    led = L.build()
    _snap("sense")   # the ledger the map and line choices below are made on; later builds overwrite it
    say(f"ledger: {len(led['pages'])} pages" + ("" if led["d1"] else f" (D1 not read: {led['errors']})"))
    try:   # the learning loop's orders (orders.py): new clusters and reworks first, then the ordered clusters' maps below
        out["orders"] = {"clusters_added": O.apply_clusters(), "reworks_queued": O.queue_reworks(), "searches_queued": O.queue_searches(), "mapped": []}
        if out["orders"]["clusters_added"] or out["orders"]["reworks_queued"] or out["orders"]["searches_queued"]:
            say(f"orders: clusters added {out['orders']['clusters_added'] or '-'}; reworks queued {out['orders']['reworks_queued'] or '-'}; "
                f"searches queued {out['orders']['searches_queued'] or '-'}")
    except Exception as e:  # noqa: BLE001
        out["orders"] = {"mapped": []}
        out["errors"].append(f"orders: {e}")
    ordered = set(O.ordered_clusters())
    for cid in due_clusters(n_clusters, only):
        o = C.jload(C.OPTIONS / f"{cid}.json")
        if chats and (not o or C.days_between(o["read"], C.today()) >= ASK_DAYS):
            say(f"{cid}: asking ChatGPT the broad questions")
            a = ask.run(cid)
            if a.get("status") == "error":
                out["errors"].append(f"{cid} ask: {a['reason']}")
        say(f"{cid}: building the decision map")
        m = M.build(cid, force=True)
        if m.get("status") == "error":
            out["errors"].append(f"{cid} map: {m['reason']}")
            continue
        items = P.gate(cid)
        if cid in ordered:
            got = O.after_gate(cid, C.jload(C.MAPS / f"{cid}.json") or m, items)
            out["orders"]["mapped"] += got
            say(f"{cid}: orders " + "; ".join(f"{g['order']} {g['lines']} lines, {g['queued']} queued" for g in got))
        q = [i for i in items if i["status"] == "queued"]
        out["refreshed"].append({"cluster": cid, "lines": len(m["lines"]), "queued": len(q),
                                 "failed": {k: sum(1 for i in items if i["status"] == "failed:" + k) for k in ("real", "ours", "uncovered", "demand")},
                                 "news": len(m.get("news", [])), "pages_to_fix": [p["page"] for p in m.get("pages_to_fix", [])]})
        say(f"{cid}: {len(m['lines'])} lines, {len(q)} queued")
    return out


def season_and_retire(publish: bool) -> dict:
    """Before the queue is built: new event pages from the sales the store check filed (seasonpages.py), then the retire
    rule's actions (retire.py act: only while RETIRE_ON exists; reworks it queues are built by this run). Each step that
    changes src/ builds and commits by itself; a publish pushes them with the run's first publish."""
    import seasonpages as SP
    out = {}
    try:
        out["seasonal_pages"] = SP.add(commit=publish)
        if out["seasonal_pages"]:
            say("seasonal pages added: " + ", ".join(out["seasonal_pages"]))
    except Exception as e:  # noqa: BLE001
        out["seasonal_error"] = str(e)[:300]
        say(f"seasonal pages: {e}")
    try:
        a = R.act(commit=publish)
        out["retire"] = {k: v for k, v in a.items() if v}
        if a.get("switch"):
            say(f"retire rule: {len(a['retired'])} retired, {len(a['seasonal'])} event pages ended, {len(a['reworks_queued'])} reworks queued"
                + (f"; skipped {len(a['skipped'])}" if a["skipped"] else ""))
    except Exception as e:  # noqa: BLE001
        out["retire_error"] = str(e)[:300]
        say(f"retire rule: {e}")
    if publish and (out.get("seasonal_pages") or (out.get("retire") or {}).get("retired") or (out.get("retire") or {}).get("seasonal")):
        r, worker = publish_main()
        out["pushed"] = r.returncode == 0
        if worker:
            out["worker"] = worker
        if r.returncode == 0 and out.get("seasonal_pages"):
            urls = [f"https://dealectric.com/{s}" for s in out["seasonal_pages"]]
            for _ in range(20):
                if sh("curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-A", "dealectric-linkcheck-bot", urls[-1]).stdout.strip() == "200":
                    out["indexnow"] = (sh("python3.12", "tools/indexnow.py", *urls).stdout or "").strip()[-120:]
                    break
                time.sleep(30)
    return out


def usage_out() -> str:
    """The note tools/abpage.py leaves (DLX_USAGE_MARK) when a research call found every model out of usage."""
    m = os.environ.get("DLX_USAGE_MARK")
    return Path(m).read_text().strip() if m and Path(m).exists() else ""


def wait_for_sweep(limit: int = 2 * 3600) -> None:
    """The 06:37 cart check drives the Agent Chrome hard: the plain chats wait until it is done."""
    t0, told = time.time(), False
    while time.time() - t0 < limit and subprocess.run(["pgrep", "-f", r"codesweep\.(py|sh)"], capture_output=True).returncode == 0:
        if not told:
            say("the daily cart check is running: the chats wait for it")
            told = True
        time.sleep(60)


def settle(run: str, usage: bool, starved: set, publish: bool) -> list[dict]:
    """Lines the batch planned and did not finish. Out of usage, no ChatGPT answer, or a drafts-only run: set aside
    ("held") and queued again when the routine ends. Anything else counts as a try; MAX_TRIES of them fail the line."""
    out = []
    for i in [i for i in (C.jload(C.QUEUE) or {"items": []})["items"] if i["status"] == "building" and i.get("run") == run]:
        if usage or i["id"] in starved or not publish:
            why = "research ran out of usage" if usage else ("no ChatGPT answer from the full model" if i["id"] in starved else "drafts only")
            P.set_status(i["id"], "held", reason=f"run {run}: {why}")
        else:
            tries = int(i.get("tries") or 0) + 1
            why = f"left unfinished by {tries} run(s), last {run} (growth/pageflow/runs/{run})"
            P.set_status(i["id"], "failed:build" if tries >= MAX_TRIES else "held", tries=tries, reason=why)
        out.append({"item": i["id"], "why": why})
    return out


def build(run: str, pages: int, cluster: str | None, publish: bool) -> dict:
    """One batch: plan, build, publish. out["stop"] says why no further batch should start."""
    out = {"run": run}
    args = ["--n", str(pages)] + (["--cluster", cluster] if cluster else [])
    rc, tail = step("plan", run, *args)
    qs = (C.jload(C.RUNS / run / "questions.json") or {"questions": []})["questions"]
    out["planned"] = len(qs)
    if not qs:
        say("nothing queued: no page is built in this batch")
        return out
    compare = any(q["ptype"] != "product" for q in qs)
    starved: set = set()
    if publish and any(q["ptype"] == "product" for q in qs):   # new records first, so the pages researched next can use them
        step("products", run, timeout=3 * 3600)
    # Barry 12-06: no store re-read here. The daily store check read every record this morning (the page flow only
    # runs on a day it published), and new records were read by the page research minutes ago.
    if compare:
        wait_for_sweep()
        rc_chats, _ = step("chats", run, timeout=3 * 3600)
        rc, tail = step("chatcount", run)
        try:
            cc = json.loads([l for l in tail.splitlines() if l.strip().startswith("{")][-1])
            starved = set(cc["need"]) - set(cc["have"])
            if cc["need"] and not cc["have"]:
                out["stop"] = ("chatgpt: signed out in the Agent Chrome" if rc_chats == 4 else
                               "chatgpt: no answer from the full model for any question of the batch (the chat quota is used up, or ChatGPT is down)")
        except (IndexError, ValueError, KeyError):
            pass
        step("harvest", run)
        step("keep", run, timeout=1800)
        # Barry 12-12: on the Codex worker, six pages research at once (was three) to work the queue down faster
        wk = "6" if (os.environ.get("DLX_WORKER") or (ROOT / ".dlx-worker").exists()) else "3"
        step("research", run, "--workers", wk, timeout=8 * 3600)
        step("links", run, timeout=2 * 3600)
    if publish:
        if compare:
            step("apply", run, timeout=4 * 3600)
        step("close", run)
    usage = usage_out()
    if usage:
        out["stop"] = "usage: " + usage[:200]
    out["unfinished"] = settle(run, bool(usage), starved, publish)
    if publish:
        out.update(do_publish(run))
        if out.get("pushed") is False:
            out["stop"] = out.get("stop") or ("publish: " + str(out.get("error")))
    else:
        say("drafts only (no --publish and no growth/pageflow/AUTOPUBLISH): research is saved, nothing is applied or pushed")
    return out


def commit_data(run: str) -> None:
    """The run's own records (maps, queue, ledger, chats, research folders): committed so the other checkouts see them."""
    sh("git", "add", "--", "growth/pageflow", "growth/focus/ab", "growth/evals/runs/fastloop")
    for d in ROOT.glob(f"growth/evals/runs/{run}-harvest"):
        sh("git", "add", "--", str(d))
    for d in ROOT.glob("growth/evals/runs/*-pageflow-ask-*"):
        sh("git", "add", "--", str(d))
    if sh("git", "diff", "--cached", "--quiet").returncode:
        sh("git", "commit", "-q", "-m", f"pageflow: run {run} (maps, queue, ledger, research)\n\nCo-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>\n")


def do_publish(run: str) -> dict:
    res = (C.jload(C.RUNS / run / "results.json") or {"results": []})["results"]
    pages = [p for r in res for p in r["pages"]]
    out = {"built": pages, "skipped": [{"question": r["question"], "why": r["why"]} for r in res if r["state"] in ("skipped", "failed")]}
    L.build()
    R.step()
    write_report(run)
    commit_data(run)
    if not pages and sh("git", "status", "-sb").stdout.count("ahead") == 0:
        return out
    r, worker = publish_main()
    print((r.stdout or "")[-1200:], (r.stderr or "")[-400:], flush=True)
    out["pushed"] = r.returncode == 0
    if r.returncode:
        out["error"] = f"publish exit {r.returncode}"
        return out
    if worker:
        out["worker"] = worker
        if worker != "deployed":
            out["error"] = "worker " + worker
    extra = [p for r in res for p in r.get("new_records") or []]   # product pages a comparison page's research added
    out["new_records"] = extra
    urls = [f"https://dealectric.com/{p}" for p in dict.fromkeys(pages + extra)]
    if urls:
        live = False
        for _ in range(40):   # GitHub Pages takes a few minutes; IndexNow only once the page answers
            c = sh("curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-A", "dealectric-linkcheck-bot", urls[-1])
            if c.stdout.strip() == "200":
                live = True
                break
            time.sleep(30)
        out["live"] = live
        if live:
            i = sh("python3.12", "tools/indexnow.py", *urls)
            out["indexnow"] = (i.stdout or i.stderr).strip()[-120:]
    return out


def write_report(run: str) -> str:
    res = (C.jload(C.RUNS / run / "results.json") or {"results": []})["results"]
    q = (C.jload(C.QUEUE) or {"items": []})["items"]
    lines = [f"# Page flow run {run}", "", "| Line | Type | Result | Page or reason |", "|---|---|---|---|"]
    for r in res:
        what = ", ".join(f"[{p}](https://dealectric.com/{p})" for p in r["pages"]) or r["why"].replace("|", "/")
        lines.append(f"| {r['question']} | {r['ptype']} | {r['state']} | {what} |")
    lines += ["", f"Queue after the run: {sum(1 for i in q if i['status'] == 'queued')} queued, "
              + ", ".join(f"{sum(1 for i in q if i['status'].startswith(k))} {k}" for k in ("failed:real", "failed:ours", "failed:uncovered", "failed:demand", "skipped", "built")),
              "", R.report()]
    text = "\n".join(lines) + "\n"
    (C.RUNS / run).mkdir(parents=True, exist_ok=True)
    (C.RUNS / run / "report.md").write_text(text)
    return text


def summary() -> str:
    """The lines tools/dailyupdate.py prints: the last run, the queue, how the flow's pages read, the retire states."""
    rows = [json.loads(x) for x in LOG.read_text().splitlines() if x.strip()] if LOG.exists() else []
    led = C.jload(C.LEDGER) or {"pages": {}, "built": "?"}
    q = (C.jload(C.QUEUE) or {"items": []})["items"]
    flow = {s: p for s, p in led["pages"].items() if p.get("line")}
    old = [p for p in flow.values() if (p["age"] or 0) >= 14]
    out = []
    if rows:
        last = rows[-1]
        b = last.get("build") or {}
        built = ", ".join(f"/{p}" for p in b.get("built") or []) or "no page"
        out.append(f"  last run {last['run']} ({'published' if last.get('publish') else 'drafts only'}"
                   + (f", {len(last['runs'])} batches" if last.get("runs") else "") + f"): {built}"
                   + (f"; skipped {len(b['skipped'])}" if b.get("skipped") else "") + (f"; {b['error']}" if b.get("error") else "")
                   + (f"; stopped: {last['stop']}" if last.get("stop") else ""))
        for r in (last.get("sense") or {}).get("refreshed", []):
            out.append(f"  map refreshed: {r['cluster']} ({r['lines']} lines, {r['queued']} queued, {r['news']} news items)")
    else:
        out.append("  no run logged yet")
    out.append(f"  queue: {sum(1 for i in q if i['status'] == 'queued')} lines queued of {len(q)} gated; "
               f"maps: {len(list(C.MAPS.glob('*.json')))} of {len(C.clusters())} clusters")
    out.append(f"  pages built by the flow: {len(flow)}; of the {len(old)} that are 14+ days old, {sum(1 for p in old if p['v14'])} had a shopper "
               f"visit in their first 14 days (ledger {led['built']})")
    st = C.jload(R.STATE) or {"pages": {}}
    n = lambda a: sum(1 for v in st["pages"].values() if not v.get("retired") and v.get("state") == "planned" and (v.get("plan") or {}).get("action") == a)   # noqa: E731
    m = lambda s: sum(1 for v in st["pages"].values() if v.get("state") == s)   # noqa: E731
    out.append(f"  retire rule {'on' if R.SWITCH.exists() else 'off'}: planned {n('rework')} reworks, {n('retire')} retirements, {n('hold')} held; "
               f"{m('rework-queued')} rework queued, {m('reworked')} reworked, {m('due')} due, {m('retired') + m('dormant')} retired or dormant")
    return "\n".join(out)


def log(entry: dict) -> None:
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def take_lock():
    """One routine run at a time, across every worktree of this clone (the lock file sits in the shared git dir)."""
    d = Path(sh("git", "rev-parse", "--git-common-dir").stdout.strip())
    fh = open((d if d.is_absolute() else ROOT / d) / "pageflow-daily.lock", "a+")
    try:
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return None
    fh.seek(0); fh.truncate(); fh.write(f"{os.getpid()} {time.strftime('%F %T')}\n"); fh.flush()
    return fh


def deadline(hhmm: str | None, start: _dt.datetime) -> _dt.datetime | None:
    """--until HH:MM as a moment after the start (a run started at 23:00 with --until 04:15 ends the next morning)."""
    if not hhmm:
        return None
    h, m = (int(x) for x in hhmm.split(":"))
    d = start.replace(hour=h, minute=m, second=0, microsecond=0)
    return d if d > start else d + _dt.timedelta(days=1)


def next_run(date: str) -> str:
    n = 1
    while (C.RUNS / f"{date}-pf-{n:02d}").exists():
        n += 1
    return f"{date}-pf-{n:02d}"


def _rec(kind: str, row, name=None) -> None:
    """Flywheel recording (tools/rec.py, DLC-517): save what this run saw. A no-op without the .dlx-record marker."""
    try:
        _t = str(Path(__file__).resolve().parents[2] / "tools")
        if _t not in sys.path:
            sys.path.append(_t)
        import rec
        rec.rec(kind, row, name)
    except Exception:  # noqa: BLE001
        pass


def _snap(tag: str) -> None:
    """Flywheel recording: the state this run is about to decide on (queue, orders, ledger, clusters, the retire plan),
    each copied, since every later build and publish overwrites them. A no-op without the .dlx-record marker."""
    try:
        import rec
        if not rec.on():
            return
        head = subprocess.run(["git", "rev-parse", "HEAD", "origin/main"], cwd=ROOT, capture_output=True, text=True).stdout.split()
        _rec("state", {"tag": tag, "head": head[:1], "origin_main": head[1:2], "autopublish": (C.DATA / "AUTOPUBLISH").exists(),
                       "retire_on": (C.DATA / "RETIRE_ON").exists()})
        rec.snap(tag, [], keep=[C.QUEUE, C.DATA / "orders.json", C.LEDGER, C.DATA / "clusters.json", C.DATA / "retire.json",
                                ROOT / "growth" / "stock" / "pending-pages.json"])
    except Exception:  # noqa: BLE001
        pass


def store_check_published(date: str) -> str | None:
    """Barry 12-06: the page flow runs only on a day the daily store check finished and published, since pages are
    built from the product records it refreshes. Returns None when it did, else why not."""
    subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=ROOT, capture_output=True)
    # the publish step's own commit; its state.json "published" stamp is written after the push and never reaches main
    r = subprocess.run(["git", "log", "-1", "--format=%h %ci", "--fixed-strings", f"--grep=store check: daily run {date}", "origin/main"],
                       cwd=ROOT, capture_output=True, text=True)
    # recording: the gate's own reading of main; until now it was only printed, and a refusal left no record at all
    _rec("gate", {"date": date, "matched": r.stdout.strip() or None, "skip_env": os.environ.get("DLX_PF_SKIP_GATE_ONCE"),
                  "origin_main": subprocess.run(["git", "rev-parse", "origin/main"], cwd=ROOT, capture_output=True, text=True).stdout.strip()})
    if r.stdout.strip():
        return None
    return f"no \"store check: daily run {date}\" commit on main (it failed, is still running, or did not run)"


# ---------------------------------------------------------------- pipeline (Barry 12-12)

HOLD_PUBLISH = Path.home() / ".config" / "dealectric-worker" / "hold-publish"


def codex_reserve() -> str | None:
    """Barry 2027-01-01: no new line once Codex has DLX_CODEX_RESERVE percent (default 20) of its week left; what is
    already in research finishes and publishes. An unreadable figure never stops a run (the worker's own limit does)."""
    sys.path.insert(0, str(ROOT / "tools" / "workerjobs"))
    import worker as W
    used, keep = W.codex_used(), int(os.environ.get("DLX_CODEX_RESERVE") or 20)
    return f"codex reserve: {100 - used}% of the week left" if used is not None and 100 - used <= keep else None


def pipeline_on() -> bool:
    """The continuous pipeline replaces the batches of six whenever the worker is on (tools/workerjobs/worker.py) or
    DLX_PF_PIPELINE=1; research depth is unchanged (six angles, compose, verify per page)."""
    return bool(os.environ.get("DLX_PF_PIPELINE") or os.environ.get("DLX_WORKER") or (ROOT / ".dlx-worker").exists())


def chat_part(run: str, n: int = 2) -> dict:
    """A run's plain ChatGPT chats, their count and the harvest (Agent Chrome work only; no src/, no queue writes)."""
    out: dict = {"starved": set()}
    wait_for_sweep()
    rc_chats, _ = step("chats", run, "--n", str(n), timeout=3 * 3600)
    rc, tail = step("chatcount", run)
    try:
        cc = json.loads([l for l in tail.splitlines() if l.strip().startswith("{")][-1])
        out["starved"] = set(cc["need"]) - set(cc["have"])
        if cc["need"] and not cc["have"]:
            out["stop"] = ("chatgpt: signed out in the Agent Chrome" if rc_chats == 4 else
                           "chatgpt: no answer from the full model for any question of the batch (the chat quota is used up, or ChatGPT is down)")
    except (IndexError, ValueError, KeyError):
        pass
    step("harvest", run)
    return out


def publish_group(runs: list[str], publish: bool, live_pending: list[str]) -> dict:
    """The publisher's turn: apply, close and settle each researched line, then ONE merge/build/push for all of them.
    IndexNow goes for the previous turn's pages (live by now); this turn's wait for the next turn or the run's end."""
    out = {"runs": runs, "built": [], "skipped": [], "unfinished": [], "new_records": []}
    if not publish:
        for r in runs:
            out["unfinished"] += settle(r, False, set(), False)
        return out
    for r in runs:
        qs = (C.jload(C.RUNS / r / "questions.json") or {"questions": []})["questions"]
        if any(q["ptype"] == "product" for q in qs):
            step("products", r, timeout=3600)
        if any(q["ptype"] != "product" for q in qs):
            step("apply", r, timeout=3600)
        step("close", r)
        out["unfinished"] += settle(r, bool(usage_out()), set(), True)
        res = (C.jload(C.RUNS / r / "results.json") or {"results": []})["results"]
        out["built"] += [p for x in res for p in x["pages"]]
        out["new_records"] += [p for x in res for p in x.get("new_records") or []]
        out["skipped"] += [{"question": x["question"], "why": x["why"]} for x in res if x["state"] in ("skipped", "failed")]
        write_report(r)
    L.build()
    R.step()
    commit_data(runs[-1])
    for r in runs[:-1]:
        for d in ROOT.glob(f"growth/evals/runs/{r}-harvest"):
            sh("git", "add", "--", str(d))
    if sh("git", "diff", "--cached", "--quiet").returncode:
        sh("git", "commit", "-q", "-m", f"pageflow: runs {runs[0]}..{runs[-1]} (chats)\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n")
    # 12-13: a close after the turn's last build marks the map line's page, so docs/decision-maps.json (and the facts
    # snapshot) can be left behind; src/ is clean here, so a rebuild from the committed records lands docs/ with its src/
    if sh("git", "status", "--porcelain", "--", "src").stdout.strip() == "" and sh("git", "status", "--porcelain", "--", "docs", "growth/stock").stdout.strip():
        sh("python3.12", "tools/repolock.py", "run", "pageflow", "--", "python3.12", "src/build.py", timeout=1800)
        sh("git", "add", "--", "docs", "growth/stock", "worker/src")
        if sh("git", "diff", "--cached", "--quiet").returncode:
            sh("git", "commit", "-q", "-m", "pageflow: docs rebuilt after the turn's closes (map pages, facts snapshot)\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n")
    if not out["built"] and sh("git", "status", "-sb").stdout.splitlines()[0].count("ahead") == 0:
        return out
    r, worker = publish_main()
    print((r.stdout or "")[-600:], (r.stderr or "")[-300:], flush=True)
    out["pushed"] = r.returncode == 0
    if r.returncode:
        out["error"] = f"publish exit {r.returncode}"
        return out
    if worker:
        out["worker"] = worker
        if worker != "deployed":
            out["error"] = "worker " + worker
    if live_pending:
        i = sh("python3.12", "tools/indexnow.py", *live_pending)
        out["indexnow"] = (i.stdout or i.stderr).strip()[-120:]
        live_pending.clear()
    live_pending += [f"https://dealectric.com/{p}" for p in dict.fromkeys(out["built"] + out["new_records"])]
    return out


def pipeline(date: str, cluster: str | None, publish: bool, cap: int, stop_at, entry: dict) -> str:
    """Three lanes at once, joined by the queue statuses (Barry 12-12: "a more efficient pipeline that creates pages very
    fast ... we don't want to skimp on research depth"). Each line is its own run <date>-pf-NN.
      chats lane (this thread's helper, the only ChatGPT user): plan one line, its 2 plain chats, chatcount, harvest,
          openness gate -> ready (product lines skip the chats);
      research pool (DLX_PF_RESEARCH lines at once, default 8 on the worker): the full research, unchanged -> researched;
      publisher (the main thread): every PUBLISH_MIN minutes or PUBLISH_N researched lines, apply them all and publish once.
    Returns the stop reason."""
    import queue as _q
    import threading
    n_research = int(os.environ.get("DLX_PF_RESEARCH") or 8)
    publish_n, publish_s = int(os.environ.get("DLX_PF_PUBLISH_N") or 15), 60 * int(os.environ.get("DLX_PF_PUBLISH_MIN") or 60)
    ready: _q.Queue = _q.Queue()
    probe_q: _q.Queue = _q.Queue()   # angle-first runs whose probe questions wait for the chats lane
    researched: list[str] = []
    lock = threading.Lock()
    state = {"chats_stop": None, "chats_done": False, "planned": 0, "in_research": 0, "stop": None}
    t = {"chat_s": [], "research_s": [], "publish_s": []}
    pool = ThreadPoolExecutor(max_workers=n_research)

    def research_one(run: str, product: bool) -> None:
        t0 = time.time()
        try:
            if usage_out() or state["stop"]:
                return
            if product:
                step("productdraft", run, timeout=3600)
            elif AF.on():   # angle-first (Barry 12-13): six angles, then the probe list; the probe chats go back to the chats lane
                step("angles", run, timeout=3 * 3600)
                step("probes", run, timeout=3600)
                if AF.is_af(run) and (C.jload(C.RUNS / run / "probes.json") or {}).get("seeds"):
                    probe_q.put(run)
                    return
            else:
                step("research", run, "--workers", "1", timeout=3 * 3600)
                step("links", run, timeout=3600)
            with lock:
                researched.append(run)
        finally:
            t["research_s"].append(time.time() - t0)
            with lock:
                state["in_research"] -= 1

    def compose_one(run: str) -> None:
        """Angle-first: compose and verify every picked question of the run (the angles are copied in), then links."""
        t0 = time.time()
        try:
            if usage_out() or state["stop"]:
                return
            step("research", run, "--workers", "2", timeout=4 * 3600)
            step("links", run, timeout=3600)
            with lock:
                researched.append(run)
        finally:
            t["research_s"].append(time.time() - t0)
            with lock:
                state["in_research"] -= 1

    def probe_part(run: str) -> None:
        """The chats lane's turn for a seed's probe questions: one plain chat each, harvest, openness judge, pick."""
        import driver as D
        t0 = time.time()
        chat_part(run, n=1)
        step("keep", run, timeout=1800)
        step("pick", run, timeout=600)
        kids = [q for q in D.questions(run) if q.get("parent")]
        if kids and not any(D._chat_files(run, q["slug"]) for q in kids):   # no probe got a full-model answer
            state["chats_stop"] = ("chatgpt: signed out in the Agent Chrome" if D.chatgpt_signed_in() is False else
                                   "chatgpt: no answer from the full model for any probe question (the chat quota is used up, or ChatGPT is down)")
        t["chat_s"].append(time.time() - t0)
        if AF.picked(run) and not state["chats_stop"]:
            with lock:
                state["in_research"] += 1
            pool.submit(compose_one, run)
        else:
            with lock:
                researched.append(run)   # nothing picked (or no chats): the publisher closes it

    def chats_lane() -> None:
        try:
            _chats_lane()
        except Exception as e:  # noqa: BLE001
            state["chats_stop"] = f"chats lane crashed: {type(e).__name__}: {e}"
            say(state["chats_stop"])
        finally:
            state["chats_done"] = True

    def _chats_lane() -> None:
        import driver as D
        while not state["stop"]:
            if state["chats_stop"]:
                break
            if not probe_q.empty():   # angle-first: a seed's probe chats come before any new seed
                if state["chats_stop"]:
                    break
                probe_part(probe_q.get())
                continue
            if state.get("no_seeds"):   # the queue is empty: serve probes until research is done
                with lock:
                    busy = state["in_research"]
                if busy == 0 and probe_q.empty():
                    break
                time.sleep(20)
                continue
            if usage_out():
                state["chats_stop"] = "usage: " + usage_out()[:200]
                break
            seed_stop = (f"clock: no line starts after {stop_at:%H:%M}" if stop_at and _dt.datetime.now() >= stop_at else
                         f"cap: --pages {cap}" if cap and state["planned"] >= cap else codex_reserve())
            if seed_stop:
                if AF.on():   # angle-first: no new seed, but the seeds in research still get their probe chats
                    state["no_seeds"], state["seed_stop"] = True, seed_stop
                    continue
                state["chats_stop"] = seed_stop
                break
            with lock:
                waiting = state["in_research"] + len(researched) + probe_q.qsize()
            if waiting >= 2 * n_research + publish_n:   # don't spend chats far ahead of research and publishing
                time.sleep(30)
                continue
            run = next_run(date)
            t0 = time.time()
            step("plan", run, "--n", "1", *(["--cluster", cluster] if cluster else []))
            qs = (C.jload(C.RUNS / run / "questions.json") or {"questions": []})["questions"]
            if not qs:
                shutil.rmtree(C.RUNS / run, ignore_errors=True)
                if AF.on():
                    state["no_seeds"] = True
                    continue
                state["chats_stop"] = "queue empty"
                break
            state["planned"] += 1
            entry["runs"].append(run)
            product = all(q["ptype"] == "product" for q in qs)
            if not product:
                cp = chat_part(run, n=1 if AF.on() else 2)
                if cp.get("stop"):
                    state["chats_stop"] = cp["stop"]
                    settle(run, False, cp["starved"], publish)   # this line goes back to the queue
                    break
                step("keep", run, timeout=1800)
                if not AF.on() and (not (C.RUNS / run).exists() or not D.kept(run)):
                    t["chat_s"].append(time.time() - t0)
                    continue   # closed by the openness gate (skipped:open, as before)
            t["chat_s"].append(time.time() - t0)
            with lock:
                state["in_research"] += 1
            pool.submit(research_one, run, product)

    lane = threading.Thread(target=chats_lane, name="chats", daemon=True)
    lane.start()
    live_pending: list[str] = []
    last = time.time()
    while True:
        time.sleep(20)
        with lock:
            n_ready, busy = len(researched), state["in_research"]
        drained = state["chats_done"] and busy == 0
        if n_ready and HOLD_PUBLISH.exists():   # Barry 2027-01-02: drafts are read before they go live; deleting the file publishes them
            continue
        if n_ready and (n_ready >= publish_n or time.time() - last >= publish_s or drained):
            with lock:
                group, researched[:] = list(researched), []
            say(f"publishing {len(group)} researched lines: {', '.join(group)}")
            t0 = time.time()
            b = publish_group(group, publish, live_pending)
            t["publish_s"].append(time.time() - t0)
            last = time.time()
            entry["batches"].append(b)
            say(f"published: {len(b['built'])} pages, {len(b['skipped'])} skipped, {len(b['unfinished'])} unfinished"
                + (f"; {b['error']}" if b.get("error") else ""))
            if publish and b.get("pushed") is False:
                state["stop"] = "publish: " + str(b.get("error"))
                break
            continue
        if drained:
            break
    lane.join(timeout=5)
    pool.shutdown(wait=True)
    if live_pending and publish:   # the last turn's pages: one liveness check, then IndexNow
        for _ in range(40):
            c = sh("curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "-A", "dealectric-linkcheck-bot", live_pending[-1])
            if c.stdout.strip() == "200":
                break
            time.sleep(30)
        i = sh("python3.12", "tools/indexnow.py", *live_pending)
        say("indexnow:", (i.stdout or i.stderr).strip()[-120:])
    built = sum(len(b.get("built") or []) for b in entry["batches"])
    hours = max((time.time() - entry["_t0"]) / 3600, 0.01)
    avg = lambda xs: round(sum(xs) / len(xs) / 60, 1) if xs else 0   # noqa: E731
    entry["pipeline"] = {"research_lanes": n_research, "pages_per_hour": round(built / hours, 1),
                         "chat_min_per_line": avg(t["chat_s"]), "research_min_per_line": avg(t["research_s"]),
                         "publish_min_per_turn": avg(t["publish_s"])}
    try:
        sys.path.insert(0, str(ROOT / "tools" / "workerjobs"))
        import worker as W
        entry["pipeline"]["worker"] = W.summary(date)
    except Exception:  # noqa: BLE001
        pass
    say(f"pipeline: {built} pages in {hours:.1f} h ({entry['pipeline']['pages_per_hour']}/h); chats {avg(t['chat_s'])} min/line, "
        f"research {avg(t['research_s'])} min/line, publish {avg(t['publish_s'])} min/turn")
    while not probe_q.empty():   # probe questions the chats lane never reached: their lines go back to the queue
        r = probe_q.get()
        settle(r, False, set(), publish)
    return state["stop"] or state["chats_stop"] or state.get("seed_stop") or "queue empty"


def daily(cluster: str | None, publish: bool, n_clusters: int, chats: bool, batch: int, cap: int, until: str | None, model: str | None) -> int:
    why = store_check_published(C.today())
    if why and os.environ.get("DLX_PF_SKIP_GATE_ONCE") == C.today():   # Barry's one-day exception, named by date so it never carries over
        say(f"store check gate skipped for {C.today()} (DLX_PF_SKIP_GATE_ONCE, Barry): {why}")
        why = None
    if why:
        say(f"page flow not run: {why}. Pages are built from the records the store check refreshes; nothing started.")
        return 4
    lock = take_lock()
    if lock is None:
        say("another routine run holds the lock: nothing started")
        return 3
    _snap("start")   # before P.release() and the orders intake below change the queue
    start, date = _dt.datetime.now(), C.today()
    stop_at = deadline(until, start)
    mark = Path(tempfile.gettempdir()) / f"pageflow-usage-{os.getpid()}"
    mark.unlink(missing_ok=True)
    os.environ["DLX_USAGE_MARK"] = str(mark)
    if model:
        os.environ["DLX_RESEARCH_MODEL"] = model
    entry = {"date": date, "started": start.strftime("%F %H:%M"), "run": f"{date}-pf", "runs": [], "publish": publish,
             "model": model or "default", "batches": []}
    stop, planned, run = None, 0, None
    try:
        back = P.release()
        if back:
            say(f"{len(back)} lines an earlier run left open are queued again")
        entry["upkeep"] = season_and_retire(publish)   # Barry 12-16: event pages from the store check's sale harvest; retire rule
        entry["sense"] = sense(n_clusters, cluster, chats)
        entry["covered"] = P.recheck_covered(C.jload(C.LEDGER) or L.build())
        if entry["covered"]:
            say(f"{len(entry['covered'])} queued lines are covered by pages published since they were gated")
        if pipeline_on():
            say("pipeline: chats lane, research pool and publisher run at once (Barry 12-12)")
            entry["_t0"] = time.time()
            stop = pipeline(date, cluster, publish, cap, stop_at, entry)
            entry.pop("_t0", None)
            planned = len(entry["runs"])
            run = None
        while not pipeline_on():
            if usage_out():
                stop = "usage: " + usage_out()[:200]
                break
            if stop_at and _dt.datetime.now() >= stop_at:
                stop = f"clock: no batch starts after {stop_at:%H:%M}"
                break
            size = min(batch, cap - planned) if cap else batch
            if size <= 0:
                stop = f"cap: --pages {cap}"
                break
            run = next_run(date)
            say(f"batch {len(entry['runs']) + 1}: run {run}")
            b = build(run, size, cluster, publish)
            if not b["planned"]:
                shutil.rmtree(C.RUNS / run, ignore_errors=True)
                stop = "queue empty"
                break
            entry["runs"].append(run)
            entry["batches"].append(b)
            planned += b["planned"]
            say(f"batch {len(entry['runs'])} done: {len(b.get('built') or [])} pages, {len(b.get('skipped') or [])} skipped, "
                f"{len(b.get('unfinished') or [])} unfinished" + (f"; stop: {b['stop']}" if b.get("stop") else ""))
            if b.get("stop"):
                stop = b["stop"]
                break
    finally:
        if publish and run and (C.RUNS / run / "questions.json").exists() and not (C.RUNS / run / "results.json").exists():
            try:   # a batch that died after a page was committed: its built lines are recorded before anything is queued again
                step("close", run)
            except Exception as e:  # noqa: BLE001
                say(f"close of {run} failed: {e}")
        P.release()
        mark.unlink(missing_ok=True)
        bs = entry["batches"]
        entry["run"] = entry["runs"][0] if entry["runs"] else entry["run"]
        entry["stop"] = stop or "crashed"
        entry["ended"] = time.strftime("%F %H:%M")
        entry["build"] = {"run": entry["run"], "planned": planned, "built": [p for b in bs for p in b.get("built") or []],
                          "new_records": [p for b in bs for p in b.get("new_records") or []],
                          "skipped": [s for b in bs for s in b.get("skipped") or []],
                          "unfinished": [u for b in bs for u in b.get("unfinished") or []],
                          **({"error": "; ".join(str(b["error"]) for b in bs if b.get("error"))} if any(b.get("error") for b in bs) else {})}
        q = (C.jload(C.QUEUE) or {"items": []})["items"]
        entry["queue"] = {"queued": sum(1 for i in q if i["status"] == "queued"), "total": len(q)}
        try:   # what became of the learning loop's orders, for its next review (orders.py)
            L.build()
            entry["orders"] = O.progress()
        except Exception as e:  # noqa: BLE001
            entry["orders_error"] = str(e)[:300]
        log(entry)
        if publish:   # the log line and the queue as the run left it reach main, where the daily update reads them
            L.build()
            commit_data(entry["run"])
            if sh("git", "status", "-sb").stdout.splitlines()[0].count("ahead"):
                r, worker = publish_main()
                say("final push:", ("ok" + (f"; worker {worker}" if worker else "")) if r.returncode == 0 else f"failed ({r.returncode}): " + (r.stderr or r.stdout)[-300:])
        elif entry["runs"]:
            L.build()
            R.step()
            write_report(entry["runs"][-1])
        say(f"done; {len(entry['runs'])} batches, {len(entry['build']['built'])} pages built, {len(entry['build']['skipped'])} skipped, "
            f"{len(entry['build']['unfinished'])} unfinished, {entry['queue']['queued']} still queued; stopped: {entry['stop']}")
    return 0


def main() -> int:
    a = sys.argv[1:]
    cmd = a[0] if a else "report"

    def opt(name, default=None):
        return a[a.index(name) + 1] if name in a else default
    cluster = opt("--cluster")
    publish = "--publish" in a or SWITCH.exists()
    if cmd == "sense":
        s = sense(int(opt("--clusters", 1)), cluster, "--no-chats" not in a)
        print(json.dumps(s, ensure_ascii=False, indent=1))
        return 0
    if cmd == "daily":
        return daily(cluster, publish, int(opt("--clusters", 1)), "--no-chats" not in a, int(opt("--batch", BATCH)),
                     int(opt("--pages", 0)), opt("--until"), opt("--model"))
    if cmd == "build":
        out = build(a[1], int(opt("--pages", 3)), cluster, publish)
        log({"date": C.today(), "run": a[1], "publish": publish, "build": out})
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0
    if cmd == "publish":
        step("close", a[1])
        out = do_publish(a[1])
        log({"date": C.today(), "run": a[1], "publish": True, "build": {"run": a[1], **out}})
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0 if out.get("pushed", True) else 2
    if cmd == "report":
        runs = sorted(p.name for p in C.RUNS.glob("*") if (p / "results.json").exists())
        print(write_report(a[1] if len(a) > 1 else runs[-1]) if (len(a) > 1 or runs) else R.report())
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
