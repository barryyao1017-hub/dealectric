#!/usr/bin/env python3.12
"""The learning loop's own ChatGPT harvest (Barry 2026-12-21; experiments H-14 and H-15 in growth/learnings/watch.json).

The page flow asks each of its questions in two chats, too few to tell an open search from a closed one. The loop's
review picks candidate searches with the whole picture in view (growth/learnings/harvest/CONTEXT.md), this script asks
each in several plain ChatGPT chats, scores what came back, and the agent turns the open ones into 'search' orders that
the page flow builds on directly (tools/pageflow/orders.py). Write-up: growth/learnings/harvest/README.md.

    python3.12 tools/learnloop/harvest.py dark [--batch B] [--n 60]           # the unseen catalog: brands and products no shopper saw (H-15 targets)
    python3.12 tools/learnloop/harvest.py lost [--batch B]                    # searches we were in and no longer are (H-14 targets)
    python3.12 tools/learnloop/harvest.py draft --exp H-15 --targets <json> [--batch B]   # worker drafts candidate questions for the targets
    python3.12 tools/learnloop/harvest.py add --file <json> [--batch B]       # the agent's own (or curated) candidates
    python3.12 tools/learnloop/harvest.py start [--batch B] [--chats 4] [--until 22:30]   # the chats, detached (Agent Chrome, one at a time)
    python3.12 tools/learnloop/harvest.py status [--batch B]
    python3.12 tools/learnloop/harvest.py score [--batch B]                   # judge every search whose chats are done -> scores.json, report.md
    python3.12 tools/learnloop/harvest.py order <qid> [--batch B]             # a draft 'search' order for one open search, for the agent to finish
    python3.12 tools/learnloop/harvest.py recheck --exp H-14 [--chats 3] [--until 22:30]  # re-ask the searches of built pages, detached
    python3.12 tools/learnloop/harvest.py rescore --exp H-14 [--batch check-h-14-<day>]   # presence of each built page in its own search -> watch.json
    python3.12 tools/learnloop/harvest.py close [--batch B]                   # collect a finished batch and remove its worktree

A batch is a folder growth/learnings/harvest/<batch>/ (default: today); its chats are the visibility scan's run
growth/evals/runs/<batch>-loopharvest/ (re-checks: batch check-<exp>-<day>, run <batch>-loopcheck/). 'start' runs the
chats in the batch's own worktree (.claude/worktrees/loopharvest-<batch>, from origin/main), because they outlast the
agent's run; 'score' and 'rescore' copy the data back into the agent's checkout (with the footprint lines), 'close'
removes the worktree. The chats run only while the page flow holds
no lock and stop at --until (the page flow starts at 23:00); a run stopped by the clock or the quota picks up where it
left off on the next 'start'. Model jobs go to the worker (abpage.claude with a tier); the agent decides every order.
"""
from __future__ import annotations

import collections
import datetime as _dt
import fcntl
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault("DLX_WORKER", "1")   # CLAUDE.md: a new workflow's model jobs go to the worker (Codex first, then Claude)
sys.path.insert(0, str(ROOT / "tools")); sys.path.insert(0, str(ROOT / "tools/pageflow")); sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "growth/evals")); sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

H = ROOT / "growth/learnings/harvest"
RUNS = ROOT / "growth/evals/runs"
LABELS = H / "domain-class.json"
EXPS = ("H-14", "H-15")
CHATS = 4
ME = "dealectric.com"


def arg(name: str, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def today() -> str:
    return _dt.date.today().isoformat()


def batch_name() -> str:
    return arg("--batch") or today()


def main_checkout() -> Path:
    d = Path(subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=ROOT, capture_output=True, text=True).stdout.strip())
    return (d if d.is_absolute() else ROOT / d).resolve().parent


def hw(batch: str) -> Path:
    """The harvest's own worktree: the chats run for hours, longer than the agent's run and its worktree live, so 'start'
    makes one per batch; 'score' copies what it holds back into the agent's checkout and 'close' removes it."""
    return main_checkout() / ".claude/worktrees" / f"loopharvest-{batch}"


def droot(batch: str | None = None) -> Path:
    w = hw(batch or batch_name())
    return w if w.exists() and w.resolve() != ROOT.resolve() else ROOT


def bdir(batch: str | None = None, data: bool = False) -> Path:
    """The batch folder in this checkout (data=False) or where its chats run (data=True)."""
    b = batch or batch_name()
    d = (droot(b) if data else ROOT) / "growth/learnings/harvest" / b
    d.mkdir(parents=True, exist_ok=True)
    return d


def dom(u: str) -> str:
    u = u if "://" in u else "https://" + u
    d = urlparse(u).netloc.lower()
    return d[4:] if d.startswith("www.") else d


def jl(p: Path, default=None):
    return json.loads(p.read_text()) if p.exists() else default


def js(p: Path, obj) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n")


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


# ---------------------------------------------------------------- targets

def _trend_window(days: int = 28) -> tuple[collections.Counter, collections.Counter, collections.Counter, str, str]:
    rows = [json.loads(l) for l in (ROOT / "growth/learnings/trend.jsonl").open()]
    rows = rows[-days:]
    vis, sal, bvis = collections.Counter(), collections.Counter(), collections.Counter()
    for r in rows:
        for k, v in (r.get("dims") or {}).get("product", {}).items():
            vis[k] += v.get("visitors", 0) + v.get("clicks", 0)
            sal[k] += v.get("sales", 0)
        for k, v in (r.get("dims") or {}).get("brand", {}).items():
            bvis[k] += v.get("visitors", 0) + v.get("clicks", 0) + v.get("sales", 0)
    return vis, sal, bvis, rows[0]["day"], rows[-1]["day"]


def own_codes() -> dict:
    """brand -> its best published code that works, marking own-name (exclusive) codes."""
    out = {}
    for c in json.loads((ROOT / "src/coupons.json").read_text()).get("codes", []):
        if c.get("publish") and c.get("result") == "works":
            b = out.get(c["brand"])
            if not b or (c.get("exclusive") and not b.get("exclusive")):
                out[c["brand"]] = {"code": c["code"], "exclusive": bool(c.get("exclusive")), "terms": str(c.get("terms", ""))[:120]}
    return out


def dark() -> Path:
    """Brands and products no shopper saw in 28 days, ranked for H-15: own Dealectric code first (L-2), then an approved
    program, then the bigger ticket. Writes dark.json (all) and prints the top --n brands."""
    vis, sal, bvis, d0, d1 = _trend_window()
    codes = own_codes()
    ofcat = C.cluster_of_category()
    by = collections.defaultdict(list)
    for p in C.records():
        if p.get("track_only") or p.get("in_stock") is False:
            continue
        if vis[p["slug"]] or sal[p["slug"]]:
            continue
        by[p["brand"]].append({"slug": p["slug"], "name": p["name"], "category": p.get("category"), "cluster": ofcat.get(p.get("category"), ""),
                               "price": p.get("price"), "program": p.get("program"),
                               "specs": "; ".join(f"{a}: {b}" for a, b in (p.get("specs") or [])[:8])})
    brands = []
    for b, ps in by.items():
        code = codes.get(b) or {}
        ticket = max((float(p["price"] or 0) for p in ps), default=0)
        brands.append({"brand": b, "seen_28d": bvis[b], "own_code": code.get("code") if code.get("exclusive") else None,
                       "code": code.get("code"), "amazon_only": all(str(p["program"]).startswith("amazon") for p in ps),
                       "products": sorted(ps, key=lambda p: -float(p["price"] or 0)), "top_ticket": ticket,
                       "rank": (3 if code.get("exclusive") else 2 if code else 0) + (0 if all(str(p["program"]).startswith("amazon") for p in ps) else 1)
                       + min(ticket, 1500) / 1500 - (1 if bvis[b] else 0)})
    brands.sort(key=lambda x: -x["rank"])
    out = bdir() / "dark.json"
    js(out, {"window": [d0, d1], "note": "products with no visitor, click or sale on their own page in the window; brand rank: own "
             "Dealectric code 3, other working code 2, an approved program (not Amazon only) +1, ticket up to +1, -1 if the brand drew "
             "anyone at all", "unseen_products": sum(len(b["products"]) for b in brands), "brands": brands})
    n = int(arg("--n", 60))
    print(f"{sum(len(b['products']) for b in brands)} unseen products in {len(brands)} brands ({d0}..{d1}); top {n} brands:")
    for b in brands[:n]:
        print(f"  {b['brand']:<24} products {len(b['products']):>3}  code {b['code'] or '-':<14} {'OWN' if b['own_code'] else '   '}  ticket ${b['top_ticket']:.0f}  seen {b['seen_28d']}")
    print(f"-> {out.relative_to(ROOT)}")
    return out


def lost() -> Path:
    """Searches a page of ours used to be in and no longer is: the index-shift run (Nov vs 12-21) and the canary."""
    import cardprobe as CP
    rows = []
    run = RUNS / "2026-12-21-index-shift"
    for i, j in enumerate(jl(run / "pinned-then.json", [])):
        nows = sorted(run.glob(f"pinned-*/p{i:02d}.json"))
        if not nows:
            continue
        a = CP.decompose(json.load(open(ROOT / j["file"])).get("sse") or [])
        b = CP.decompose(json.load(open(nows[-1])).get("sse") or [])
        ours_a = [r["url"] for r in a["results"] if dom(r.get("url") or "") == ME]
        ours_b = [r["url"] for r in b["results"] if dom(r.get("url") or "") == ME]
        if ours_a and not ours_b and a["queries"]:
            rows.append({"source": "index-shift", "search": a["queries"][0], "was": sorted({urlparse(u).path.strip("/") for u in ours_a})})
    cp = {p["id"]: p for p in (jl(ROOT / "growth/learnings/canary/prompts.json", {}) or {}).get("prompts", [])}
    for f in sorted((ROOT / "growth/learnings/canary").glob("20*.json"))[-1:]:
        day = jl(f, {}) or {}
        res = ((day.get("app") or {}).get("prompts") or {}) or ((day.get("cli") or {}).get("prompts") or {})
        for pid, v in res.items():
            if pid in cp and not v.get("present"):
                rows.append({"source": f"canary {f.stem}", "search": cp[pid]["prompt"], "cluster": cp[pid].get("cluster"),
                             "was": [urlparse(u).path.strip("/") for u in cp[pid].get("linked_then") or []]})
    out = bdir() / "lost.json"
    js(out, {"note": "searches where a page of ours was in ChatGPT's results and no longer is (H-14 targets; Black Friday searches are seasonal, skip them)", "searches": rows})
    for r in rows:
        print(f"  [{r['source']}] {r['search']}  (was {r['was']})")
    print(f"{len(rows)} lost searches -> {out.relative_to(ROOT)}")
    return out


# ---------------------------------------------------------------- candidates

def _ctx(section: str | None = None) -> str:
    t = (H / "CONTEXT.md").read_text()
    if not section:
        return t
    m = re.search(rf"^## {re.escape(section)}.*?(?=^## |\Z)", t, re.S | re.M)
    return m.group(0) if m else t


def draft() -> list[dict]:
    """Worker drafts candidate shopper questions for a set of targets (research tier). The agent curates the result
    (candidates.json is a file it may edit) before 'start'."""
    import abpage as A
    exp = arg("--exp")
    assert exp in EXPS, f"--exp is one of {EXPS}"
    targets = jl(Path(arg("--targets")))
    targets = targets.get("targets", targets) if isinstance(targets, dict) else targets
    per = int(arg("--per", 3))
    recs = {p["slug"]: p for p in C.records()}
    out = []
    for i in range(0, len(targets), 6):
        chunk = targets[i:i + 6]
        for t in chunk:
            for s in t.get("products") or []:
                if isinstance(s, str) and s in recs:
                    t.setdefault("facts", {})[s] = {"name": recs[s]["name"], "price": recs[s].get("price"),
                                                   "specs": "; ".join(f"{a}: {b}" for a, b in (recs[s].get("specs") or [])[:10])}
        prompt = f"""You draft shopper questions for a test of where ChatGPT's search results are weak (experiment {exp}).

{_ctx("What works now")}

{_ctx("Writing candidate questions")}

For each target below, write up to {per} questions a US shopper would type into ChatGPT, each one a different precise
need, where the target's product is honestly among the top three answers (say which product and why, from its facts),
and where you expect few pages answer exactly that question.

Demand comes first: every question must be one real buyers ask. Search the web (Reddit, forums, Amazon and store Q&A,
reviews' comment sections) and give in "asked" the URL where shoppers ask it or a close paraphrase. A need you made up
to fit the product's spec sheet (an exact storage-slot size, a rare battery chemistry setting) is not a candidate,
however precise. Prefer needs many buyers of this category share: a capacity or runtime for a common use, a
compatibility, a size or weight limit that matters for a common situation, a price cap. Never name Dealectric. Name a brand or model only when the
target says the question is about a rival the shopper already has in mind. When no honest question exists for a
product (it is not competitive on any precise need), say so under "none" with the reason: that is a finding.

Targets:
{json.dumps(chunk, ensure_ascii=False, indent=1)}

Your whole reply is ONE JSON object:
{{"candidates": [{{"question": "<as a shopper types it>", "cluster": "<cluster id from the target>", "products": ["<our slug>"],
  "why_ours": "<the fact that makes it a top-three answer>", "precise": "<the spec, limit or constraint the question pins>",
  "asked": "<URL where real shoppers ask this or a close paraphrase>",
  "target": "<target brand or search>"}}], "none": [{{"product": "<slug>", "why": "<why no honest precise question>"}}]}}"""
        res = A.claude(prompt, tools=True, timeout=2400, tier="research", label=f"harvest-draft-{exp}")
        if res.get("status") == "error":
            print("draft failed:", res.get("reason"), flush=True)
            continue
        for c in res.get("candidates") or []:
            if c.get("question") and str(c.get("asked") or "").startswith("http"):
                out.append({**c, "exp": exp, "source": "draft"})
            elif c.get("question"):
                print(f"  dropped (no source shows shoppers ask it): {c['question']}", flush=True)
        if res.get("none"):
            with open(bdir() / "no-honest-question.jsonl", "a") as f:
                for n in res["none"]:
                    f.write(json.dumps({"exp": exp, **n}, ensure_ascii=False) + "\n")
        print(f"drafted {len(out)} so far ({(res.get('_meta') or {}).get('model')})", flush=True)
    p = bdir() / f"drafts-{exp}.json"
    js(p, {"note": "worker drafts; the agent curates them and adds the keepers with 'add --file'", "candidates": out})
    print(f"{len(out)} drafted -> {p.relative_to(ROOT)}")
    return out


def add() -> Path:
    """Add candidates (JSON list, or {"candidates": [...]}) to the batch: question, exp, cluster, products, why_ours."""
    src = jl(Path(arg("--file")))
    src = src.get("candidates", src) if isinstance(src, dict) else src
    cf = bdir() / "candidates.json"
    cur = jl(cf, {"candidates": []})
    have = {c["question"].strip().lower() for c in cur["candidates"]}
    cl = C.clusters()
    n = 0
    for c in src:
        q = str(c.get("question") or "").strip()
        if not q or q.lower() in have:
            continue
        if c.get("exp") not in EXPS:
            raise SystemExit(f"candidate without exp H-14|H-15: {q}")
        if c.get("cluster") and c["cluster"] not in cl:
            print(f"  note: cluster {c['cluster']!r} is not in clusters.json ({q}): its order will need a cluster order first")
        qid = f"{c['exp'].lower()}-{slugify(q)[:48]}"
        cur["candidates"].append({**c, "question": q, "qid": qid, "slug": qid, "prompt": q, "added": today()})
        have.add(q.lower())
        n += 1
    js(cf, cur)
    print(f"{n} added; {len(cur['candidates'])} candidates in {cf.relative_to(ROOT)}")
    return cf


# ---------------------------------------------------------------- the chats

def _pageflow_busy() -> bool:
    d = Path(subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=ROOT, capture_output=True, text=True).stdout.strip())
    p = (d if d.is_absolute() else ROOT / d) / "pageflow-daily.lock"
    if not p.exists():
        return False
    with open(p, "a+") as fh:
        try:
            fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return True
        fcntl.flock(fh, fcntl.LOCK_UN)
    return False


def _deadline(hhmm: str) -> _dt.datetime:
    h, m = map(int, hhmm.split(":"))
    return _dt.datetime.now().replace(hour=h, minute=m, second=0, microsecond=0)   # past it already: the run stops at once


def start(kind: str = "harvest") -> int:
    """Run the chats detached (their own session) in the batch's own worktree, so the agent's run and its worktree can
    end while the chats go on for hours. A second start of a running batch is refused; a stopped one resumes."""
    import shutil
    b = batch_name() if kind == "harvest" else f"check-{arg('--exp', '').lower()}-{today()}"
    w = hw(b)
    st = jl(w / "growth/learnings/harvest" / b / "status.json", {}) or {}
    if _running(st):
        print(f"batch {b} is already running (pid {st.get('pid')})")
        return 1
    if not w.exists():
        mc = main_checkout()
        subprocess.run(["git", "fetch", "-q", "origin"], cwd=mc, check=True)
        subprocess.run(["git", "worktree", "add", "-q", "-B", f"loopharvest-{b}", str(w), "origin/main"], cwd=mc, check=True)
        fp = w / "growth/evals/footprint.jsonl"
        js(w / "growth/learnings/harvest" / b / "status.json",
           {"worktree": str(w), "footprint_lines_at_start": sum(1 for _ in fp.open()) if fp.exists() else 0})
    if kind == "harvest":   # the candidates the agent curated in its own checkout
        src = ROOT / "growth/learnings/harvest" / b
        for f in ("candidates.json",):
            if (src / f).exists() and src.resolve() != (w / "growth/learnings/harvest" / b).resolve():
                shutil.copy(src / f, w / "growth/learnings/harvest" / b / f)
    else:                   # the orders file says which pages were built
        shutil.copy(ROOT / "growth/pageflow/orders.json", w / "growth/pageflow/orders.json")
    log = Path.home() / "Library/Logs/claude-automations" / f"dealectric-loop{kind}-{b}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    args = [x for k in ("--chats", "--until", "--exp") if arg(k) for x in (k, arg(k))]
    cmd = ["python3.12", str(w / "tools/learnloop/harvest.py"), "chats" if kind == "harvest" else "rechats", "--batch", b, *args]
    p = subprocess.Popen(cmd, cwd=w, stdout=open(log, "a"), stderr=subprocess.STDOUT, start_new_session=True,
                         env={**os.environ, "PYTHONUNBUFFERED": "1"})
    print(f"started pid {p.pid} in {w}; log {log}")
    return 0


def collect(b: str) -> None:
    """Copy a batch's data from its worktree into this checkout: the batch folder, its scan runs, and the footprint lines
    its chats logged (our own ChatGPT traffic must stay counted as ours, growth/evals/README.md)."""
    import shutil
    w = hw(b)
    if not w.exists() or w.resolve() == ROOT.resolve():
        return
    st = jl(w / "growth/learnings/harvest" / b / "status.json", {}) or {}
    shutil.copytree(w / "growth/learnings/harvest" / b, ROOT / "growth/learnings/harvest" / b, dirs_exist_ok=True)
    for r in (w / "growth/evals/runs").glob(f"*{b}*"):
        shutil.copytree(r, ROOT / "growth/evals/runs" / r.name, dirs_exist_ok=True)
    if st.get("run_id") and (w / "growth/evals/runs" / st["run_id"]).exists():
        shutil.copytree(w / "growth/evals/runs" / st["run_id"], ROOT / "growth/evals/runs" / st["run_id"], dirs_exist_ok=True)
    fp, mine = w / "growth/evals/footprint.jsonl", ROOT / "growth/evals/footprint.jsonl"
    if fp.exists():
        new = fp.read_text().splitlines()[int(st.get("footprint_lines_at_start") or 0):]
        have = set(mine.read_text().splitlines()) if mine.exists() else set()
        add_ = [l for l in new if l not in have]
        if add_:
            with open(mine, "a") as f:
                f.write("\n".join(add_) + "\n")
        st["footprint_collected"] = len(new)
        js(w / "growth/learnings/harvest" / b / "status.json", st)
        shutil.copy(w / "growth/learnings/harvest" / b / "status.json", ROOT / "growth/learnings/harvest" / b / "status.json")


def close() -> None:
    """Remove a finished batch's worktree once its data is collected (refused while its chats run)."""
    b = batch_name()
    w = hw(b)
    st = jl(w / "growth/learnings/harvest" / b / "status.json", {}) or {}
    if _running(st):
        raise SystemExit(f"{b} is still running")
    collect(b)
    subprocess.run(["git", "worktree", "remove", "--force", str(w)], cwd=main_checkout())
    subprocess.run(["git", "branch", "-D", f"loopharvest-{b}"], cwd=main_checkout(), capture_output=True)
    print(f"closed {b}; data collected into {ROOT}")


def _chats(qfile: Path, run_id: str, n: int, until: str, status: Path) -> str:
    """The visibility scan in slices of 6 chats: between slices, the clock, the page flow's lock and the sign-in are read."""
    import driver as D
    lock = open(status.with_suffix(".lock"), "a+")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return "another harvest of this batch is running"
    stop_at = _deadline(until)
    gl = open(main_checkout() / ".git" / "loopharvest-chats.lock", "a+")   # one ChatGPT user among the loop's harvests and re-checks
    while True:
        try:
            fcntl.flock(gl, fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except OSError:
            if _dt.datetime.now() >= stop_at:
                return "clock: another harvest of the loop held the ChatGPT tab until the deadline"
            time.sleep(120)
    st = jl(status, {}) or {}
    st.update(run_id=run_id, started=st.get("started") or _dt.datetime.now().isoformat(timespec="seconds"), until=until, chats_per_search=n, pid=os.getpid())
    reason = ""
    while True:
        if _dt.datetime.now() >= stop_at:
            reason = f"clock: {until}"
            break
        if _pageflow_busy():
            reason = "the page flow holds the ChatGPT tab (its lock is taken)"
            break
        if D.chatgpt_signed_in() is False and not D.chatgpt_sign_in():
            reason = "ChatGPT signed out in the Agent Chrome and the sign-in did not hold"
            break
        r = subprocess.run(["python3.12", str(ROOT / "growth/evals/visibility_scan.py"), "--questions", str(qfile), "--run-id", run_id,
                            "--n", str(n), "--limit", "6", "--stop-on-limit"], cwd=ROOT, capture_output=True, text=True)
        tail = (r.stdout or "").strip().splitlines()
        done_now = [l for l in tail if re.match(r"\d+/\d+ ", l)]
        st.update(last=_dt.datetime.now().isoformat(timespec="seconds"), last_line=(done_now[-1] if done_now else (tail[-1] if tail else ""))[:200])
        js(status, st)
        if r.returncode == 3:
            reason = "quota: the full model stopped answering (downgraded answer); the next start resumes"
            break
        if r.returncode == 2:
            reason = "not signed in"
            break
        if not done_now:
            reason = "done: every search has its chats" if r.returncode == 0 else f"scan exit {r.returncode}: {(r.stderr or '')[-300:]}"
            break
    st.update(stopped=_dt.datetime.now().isoformat(timespec="seconds"), stop_reason=reason)
    js(status, st)
    print(reason, flush=True)
    return reason


def chats() -> str:
    b = bdir()
    cands = jl(b / "candidates.json", {"candidates": []})["candidates"]
    if not cands:
        raise SystemExit("no candidates in this batch: 'add' them first")
    qf = b / "scan-questions.json"
    js(qf, {"version": today(), "questions": [{"qid": c["qid"], "slug": c["slug"], "prompt": c["prompt"], "phrasing": "plain"} for c in cands]})
    return _chats(qf, f"{b.name}-loopharvest", int(arg("--chats", CHATS)), arg("--until", "22:30"), b / "status.json")


def _cells(run_id: str, base: Path | None = None) -> dict[str, list[dict]]:
    """qid -> the full-model chats of a scan run, each with its searches, results and answer."""
    out = collections.defaultdict(list)
    d = (base or ROOT) / "growth/evals/runs" / run_id
    if not (d / "scan.jsonl").exists():
        return out
    for row in map(json.loads, (d / "scan.jsonl").open()):
        if row.get("downgraded"):
            continue
        f = d / "chatgpt" / f"{row['cell']}.json"
        rec = jl(f, {}) or {}
        res = (rec.get("response") or {}).get("search_results") or []
        cited = {dom(c.get("url") or "") for c in (rec.get("citations") or []) + (rec.get("cite_pills") or [])}
        out[row["qid"]].append({"cell": row["cell"], "queries": row.get("queries") or [], "our_rank": row.get("our_rank"),
                                "results": [{"rank": i + 1, "domain": dom(r.get("url") or ""), "url": r.get("url"), "title": r.get("title") or "",
                                             "cited": dom(r.get("url") or "") in cited} for i, r in enumerate(res)],
                                "answer": (rec.get("text") or "")[:1600]})
    return out


def status() -> None:
    b = bdir(data=True)
    st = jl(b / "status.json", {}) or {}
    cands = jl(b / "candidates.json", {"candidates": []})["candidates"]
    cells = _cells(f"{b.name}-loopharvest", droot())
    n = int(st.get("chats_per_search") or CHATS)
    full = sum(1 for c in cands if len(cells.get(c["qid"], [])) >= n)
    scored = len((jl(b / "scores.json", {}) or {}).get("searches", {}))
    print(json.dumps({"batch": b.name, "candidates": len(cands), "by_exp": dict(collections.Counter(c["exp"] for c in cands)),
                      "chats": sum(len(v) for v in cells.values()), "searches_with_all_chats": full, "scored": scored,
                      "running": _running(st), **{k: st.get(k) for k in ("started", "last", "stopped", "stop_reason", "last_line")}}, indent=1))


def _running(st: dict) -> bool:
    pid = int(st.get("pid") or 0)
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
        return not st.get("stopped") or st.get("last", "") > st.get("stopped", "")
    except (OSError, ValueError):
        return False


# ---------------------------------------------------------------- scoring

LABEL_PROMPT = """Label each web domain below with the kind of site it is, for a study of which sites a search engine returns for US consumer-electronics shopping questions. Use your general knowledge of the site; do not browse.

Kinds (pick exactly one):
- maker: a manufacturer's or brand's own site, including its store, blog, support or manuals pages
- retailer: a store or marketplace selling many brands (Amazon, Best Buy, Newegg, Walmart, specialty multi-brand shops, deal aggregators that sell)
- major_pub: an established editorial publication with a known masthead and staff (e.g. TechRadar, Wired, The Verge, RTINGS, Tom's Guide, CNET, GearJunkie, PCMag)
- independent: a small or independent review, blog, niche, comparison or affiliate site, including enthusiast one-person sites and AI-written listicle sites
- community: forum, Reddit, YouTube, Q&A, social network
- reference: academic paper host, journal, government, standards body, Wikipedia, manual or PDF host, file storage, press-release wire
- other: anything else

Your whole reply is ONE JSON object mapping each domain to its kind.

Domains:
"""


def label(domains: set[str]) -> dict:
    """Site kinds, cached in growth/learnings/harvest/domain-class.json (seeded from the index-shift run's labels)."""
    import abpage as A
    cache = jl(LABELS, {}) or {}
    todo = sorted(d for d in domains if d and d != ME and d not in cache)
    for i in range(0, len(todo), 120):
        res = A.claude(LABEL_PROMPT + "\n".join(todo[i:i + 120]), tools=False, timeout=900, tier="gather", label="harvest-labels")
        cache.update({k.lower().removeprefix("www."): v for k, v in res.items() if not k.startswith("_") and isinstance(v, str)})
        LABELS.write_text(json.dumps(cache, indent=0, sort_keys=True) + "\n")
    return cache


JUDGE = """For each shopper question below you get what ChatGPT did in several separate plain chats: the searches it
ran, the results its search returned (domain, kind of site, title, whether the answer cited it) and the start of its
answer. Judge how well the web ChatGPT can see already answers EXACTLY this question, with its number, limit or
feature. A general "best X" roundup is not an exact answer; a page about another number or feature is not; a maker's
own product page answers only when that product meets the need and the page says so.

For each question return:
- exact: how many distinct results answer exactly this question (0 if none)
- exact_pages: those results, "domain: title"
- verdict: "open" (0-1 exact answers, or only thin or off-target ones), "contested" (2-3 decent exact answers), or
  "answered" (an authoritative exact answer, or 4+)
- missing: what a shopper asking this still cannot get from these results, in one sentence (the gap a page would fill)
- slot_holders: in a few words, what kinds of pages hold the top results (e.g. "maker spec pages and a 2019 forum thread")

{questions}

Your whole reply is ONE JSON object: {{"<qid>": {{"exact": 0, "exact_pages": [], "verdict": "open", "missing": "...", "slot_holders": "..."}}}}"""


def score() -> Path:
    """Every search whose chats are done (all of them, or all the batch will get when its harvest has stopped): our
    presence, the searches ChatGPT ran, the site kinds in the slots, and the worker judge's exact-answer verdict."""
    import abpage as A
    collect(batch_name())
    b = bdir()
    st = jl(b / "status.json", {}) or {}
    n_need = int(st.get("chats_per_search") or CHATS)
    final = bool(str(st.get("stop_reason", "")).startswith("done")) or "--final" in sys.argv
    cands = {c["qid"]: c for c in jl(b / "candidates.json", {"candidates": []})["candidates"]}
    cells = _cells(f"{b.name}-loopharvest")
    sf = b / "scores.json"
    sc = jl(sf, {"searches": {}}) or {"searches": {}}
    ready = [q for q in cands if q not in sc["searches"] and (len(cells.get(q, [])) >= n_need or (final and cells.get(q)))]
    if not ready:
        print("nothing new to score")
        return sf
    kinds = label({r["domain"] for q in ready for ch in cells[q] for r in ch["results"]})
    feats = {}
    for q in ready:
        chs = cells[q]
        slots = [r for ch in chs for r in ch["results"]]
        k = collections.Counter(kinds.get(r["domain"], "other") for r in slots if r["domain"] != ME)
        tot = sum(k.values()) or 1
        searched = collections.Counter(s for ch in chs for s in ch["queries"][:1])
        feats[q] = {"chats": len(chs), "searched": [s for s, _ in searched.most_common(3)], "searched_any": sum(1 for ch in chs if ch["queries"]),
                    "ours_in": sum(1 for ch in chs if ch["our_rank"]), "results_per_chat": round(len(slots) / max(len(chs), 1), 1),
                    "kinds": {x: round(v / tot, 2) for x, v in k.most_common()},
                    "top": [f"{d} ({kinds.get(d, 'other')})" for d, _ in collections.Counter(r["domain"] for r in slots if r["domain"] != ME).most_common(8)]}
    for i in range(0, len(ready), 6):
        chunk = ready[i:i + 6]
        blob = []
        for q in chunk:
            res, seen = [], set()
            for ch in cells[q]:
                for r in ch["results"][:14]:
                    if r["url"] in seen:
                        continue
                    seen.add(r["url"])
                    res.append({"domain": r["domain"], "kind": kinds.get(r["domain"], "other"), "title": r["title"][:110], "cited": r["cited"]})
            blob.append(f"### {q}\nQuestion: {cands[q]['question']}\nChatGPT searched: {feats[q]['searched']}\nResults: "
                        + json.dumps(res[:30], ensure_ascii=False) + "\nAnswer starts: " + cells[q][0]["answer"][:700].replace("\n", " "))
        out = A.claude(JUDGE.format(questions="\n\n".join(blob)), tools=False, timeout=1200, tier="judge", label="harvest-judge")
        for q in chunk:
            v = out.get(q) if isinstance(out.get(q), dict) else {"verdict": "unjudged", "why": str(out.get("reason", ""))[:200]}
            f = feats[q]
            open_ = v.get("verdict") == "open" and f["ours_in"] == 0 and f["searched_any"] >= max(1, f["chats"] // 2)
            sc["searches"][q] = {"question": cands[q]["question"], "exp": cands[q]["exp"], "cluster": cands[q].get("cluster"),
                                 "products": cands[q].get("products", []), "why_ours": cands[q].get("why_ours", ""), **f, **v,
                                 "open": open_, "weakness": round((1 if open_ else 0) + 0.25 * (1 - min(int(v.get("exact") or 0), 4) / 4)
                                                                  + 0.25 * f["kinds"].get("reference", 0) + 0.25 * f["kinds"].get("maker", 0), 3),
                                 "scored": today()}
        js(sf, sc)
    _report(b, sc)
    print(f"{len(ready)} scored; {sum(1 for v in sc['searches'].values() if v['open'])} open of {len(sc['searches'])} -> {(b / 'report.md').relative_to(ROOT)}")
    return sf


def _report(b: Path, sc: dict) -> None:
    rows = sorted(sc["searches"].items(), key=lambda kv: (kv[1]["exp"], not kv[1]["open"], -kv[1]["weakness"]))
    allk = collections.Counter()
    for _, v in rows:
        for k, x in v["kinds"].items():
            allk[k] += x
    n = max(len(rows), 1)
    lines = [f"# Harvest {b.name}: {len(rows)} searches scored, {sum(1 for _, v in rows if v['open'])} open", "",
             "Open = the judge found at most one thin exact answer, no page of ours in any chat, and ChatGPT searched in at least half the chats.",
             "Site kinds over all slots (mean share per search): " + ", ".join(f"{k} {allk[k] / n:.0%}" for k, _ in allk.most_common()), ""]
    for exp in EXPS:
        lines += [f"## {exp}", "", "| | qid | question | ChatGPT searched | ours in | exact | slots held by | missing |", "|---|---|---|---|---|---|---|---|"]
        for q, v in rows:
            if v["exp"] != exp:
                continue
            lines.append(f"| {'OPEN' if v['open'] else v.get('verdict', '')} | {q} | {v['question']} | {'; '.join(v['searched'][:2])} | {v['ours_in']}/{v['chats']} "
                         f"| {v.get('exact', '?')} | {v.get('slot_holders', '')} ({', '.join(f'{k} {x:.0%}' for k, x in list(v['kinds'].items())[:3])}) | {v.get('missing', '')} |")
        lines.append("")
    (b / "report.md").write_text("\n".join(lines) + "\n")


def order() -> None:
    """A draft 'search' order for one scored search, filled from the harvest. The agent completes the fields only it can
    judge (ptype or shape, top3 and ours_rank, sources, the brief) and queues it with tools/pageflow/orders.py add."""
    qid = sys.argv[2]
    v = (jl(bdir() / "scores.json", {"searches": {}}) or {"searches": {}})["searches"].get(qid)
    if not v:
        raise SystemExit(f"{qid} is not scored in this batch")
    d = {"kind": "search", "mode": "explore" if v["exp"] == "H-15" else "exploit", "experiment": v["exp"], "cluster": v.get("cluster"),
         "question": v["question"], "search_words": v["searched"], "ptype": "numbered|finder|shape (pick; shape also needs shape: {name, brief})",
         "ours": v.get("products", []), "ours_rank": "1-3 (judge it)", "top3": [{"product": "<name>", "why": "<the deciding fact>"}],
         "sources": ["<http source for the deciding fact>"],
         "why": f"harvest {bdir().name}: {v['chats']} chats, ours in {v['ours_in']}, {v.get('exact', '?')} exact answers ({v.get('verdict')}); slots held by {v.get('slot_holders', '')}",
         "evidence": {"batch": bdir().name, "qid": qid, "chats": v["chats"], "ours_in": v["ours_in"], "exact": v.get("exact"),
                      "exact_pages": v.get("exact_pages", []), "kinds": v["kinds"], "top": v["top"], "missing": v.get("missing", "")},
         "exemplar": "<the page of ours this one should be like, from CONTEXT.md, and why>",
         "brief": f"<what the page must do: answer '{v['question']}' exactly; fill the gap: {v.get('missing', '')}; lead with the deciding figure; what the current results get wrong>"}
    print(json.dumps(d, indent=1, ensure_ascii=False))


# ---------------------------------------------------------------- re-checks (the experiments' "in results" measure)

def _built(exp: str) -> list[dict]:
    """Pages built from an experiment's 'search' orders: [{order, page, question}]."""
    out = []
    for o in (jl(ROOT / "growth/pageflow/orders.json", {"orders": []}) or {"orders": []})["orders"]:
        if o.get("kind") == "search" and o.get("experiment") == exp:
            for pg in (o.get("result") or {}).get("pages") or []:
                out.append({"order": o["id"], "page": pg, "question": o["question"]})
    return out


def rechats() -> str:
    exp = arg("--exp")
    pages = _built(exp)
    if not pages:
        raise SystemExit(f"{exp}: no page built from its orders yet")
    b = bdir()
    run_id = f"{b.name}-loopcheck"
    qf = b / "check-questions.json"
    js(qf, {"version": today(), "questions": [{"qid": f"{p['page']}--check", "slug": p["page"], "prompt": p["question"], "phrasing": "check"} for p in pages]})
    return _chats(qf, run_id, int(arg("--chats", 3)), arg("--until", "22:30"), b / "status.json")


def rescore() -> dict:
    """Each built page in its own search's results: share of the re-check chats. Appended to the experiment's
    'recheck' list in watch.json (the daily evidence rows stay record.py's)."""
    exp = arg("--exp")
    b = arg("--batch") or next((p.name for p in sorted((main_checkout() / ".claude/worktrees").glob(f"loopharvest-check-{exp.lower()}-*"), reverse=True)), None) \
        or next((p.name for p in sorted(H.glob(f"check-{exp.lower()}-*"), reverse=True)), None)
    if not b:
        raise SystemExit(f"no re-check batch for {exp}")
    b = b.removeprefix("loopharvest-")
    collect(b)
    run = RUNS / f"{b}-loopcheck"
    cells = _cells(run.name)
    per = {}
    for qid, chs in cells.items():
        page = qid.removesuffix("--check")
        hit = sum(1 for ch in chs if any(dom(r["url"] or "") == ME and urlparse(r["url"]).path.strip("/") == page for r in ch["results"]))
        per[page] = {"chats": len(chs), "in_results": hit, "share": round(hit / len(chs), 2) if chs else None}
    judged = [v for v in per.values() if v["chats"]]
    summ = {"day": run.name[:10], "run": run.name, "pages": len(judged), "in_half_or_more": sum(1 for v in judged if (v["share"] or 0) >= 0.5), "per_page": per}
    w = json.loads((ROOT / "growth/learnings/watch.json").read_text())
    for h in w["hypotheses"]:
        if h["id"] == exp:
            h["recheck"] = [r for r in h.get("recheck", []) if r["run"] != run.name] + [summ]
    (ROOT / "growth/learnings/watch.json").write_text(json.dumps(w, indent=1, ensure_ascii=False) + "\n")
    print(f"{exp}: {summ['in_half_or_more']} of {summ['pages']} pages in their own search's results in half the chats or more ({run.name})")
    return summ


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "recheck":
        return start("check")
    fn = {"dark": dark, "lost": lost, "draft": draft, "add": add, "start": start, "chats": chats, "rechats": rechats,
          "status": status, "score": score, "order": order, "rescore": rescore, "close": close}.get(cmd)
    if not fn:
        print(__doc__)
        return 2
    fn()
    return 0


if __name__ == "__main__":
    sys.exit(main())
