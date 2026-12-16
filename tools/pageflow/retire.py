#!/usr/bin/env python3.12
"""Retire rule (page flow, DLC-369; split and seasonal trigger, Barry 2026-12-16): pages that never drew a shopper are
reworked when the question they answer is real, retired when it is not, and event pages end with their event.

    python3.12 tools/pageflow/retire.py report     # candidates, the action planned for each and why, what the guard allows
    python3.12 tools/pageflow/retire.py step       # recompute the plan into growth/pageflow/retire.json (touches no page)
    python3.12 tools/pageflow/retire.py act [--commit]   # carry the plan out (only while growth/pageflow/RETIRE_ON exists)

Comparison pages (gap, comparison; never product, codes or site pages: a product page leaves the site only when nobody
sells the product, under the catalog rules):
  candidate  live MIN_AGE days or more with no shopper visit, no buy-link click and no sale, and fetched at least once by
             OpenAI's crawler (a page it never fetched has an indexing problem; listed apart, not counted against it).
  hold       its cluster has no decision map (no way to tell a bad page from an unmet question), or every page of its
             cluster drew nobody in the last 28 days (a demand drop, as in December 2026, not a page problem), or it is
             a kit page (the kit builder owns those).
  rework     the page answers a question on its cluster's map (covered_by), or the map flags it (pages_to_fix) and a line
             fits, or its nearest line has no page of ours yet: rebuilt on that line, same URL, new title in ChatGPT's own
             search words (the driver's research method), at most REWORK_PER_RUN a run. Still at zero REWORK_WAIT days
             after the rework: due, retired.
  retire     its cluster is mapped but no line fits it (a narrow combination nobody decides on), or its nearest line is
             already covered by another page of ours: retired at once, pointing to that page. At most one comparison
             page retired for every two added in the trailing 30 days (the growth guard), least-visited clusters first.
Event pages (src/seasonal.json; the Black Friday 2026 pages included):
  dormant    an annual event's page, GRACE_DAYS after its event ended: a short noindex page at the same URL saying when the
             event returns; the page flow revives it there for the next cycle (tools/pageflow/seasonpages.py).
  retired    a one-off event's page, the same days after it ended. Event pages are outside the growth guard.
A retired page keeps its URL as a short noindex page linking the live one, out of every list and the sitemap.
Nothing is reworked or retired until growth/pageflow/RETIRE_ON exists (Barry: he switches it on); `step` and `report`
show what would happen.
"""
from __future__ import annotations

import ast
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import propose as P  # noqa: E402

ROOT = C.ROOT
sys.path.insert(0, str(ROOT / "src"))
import seasonal as S  # noqa: E402

MIN_AGE = 45
REWORK_WAIT = 30
REWORK_PER_RUN = 4
SIM_MIN = 0.3
KINDS = ("gap", "comparison", "kit")
STATE = C.DATA / "retire.json"
SWITCH = C.DATA / "RETIRE_ON"
SRC = {"gap": ROOT / "src/gaps.py", "comparison": ROOT / "src/compare.py"}


def fetched_pages() -> set | None:
    """Pages OAI-SearchBot fetched (200) at least once, from the crawl log storedcopy.py keeps; None when there is no log."""
    try:
        import storedcopy as SC
        crawls = SC.load_crawls()
        if not crawls:
            return None
        pc = SC.page_crawls(crawls)
        return {p.strip("/") for p, bots in pc.items() if any("OAI-SearchBot" in b or "ChatGPT" in b for b in bots)}
    except Exception:   # noqa: BLE001  (the log is a convenience: without it nothing is retired)
        return None


def live_comparison(slug: str, led: dict) -> bool:
    p = led["pages"].get(slug)
    return bool(p and p["kind"] in ("gap", "comparison"))


def successor(slug: str, led: dict) -> str:
    """The nearest live page: same cluster, visited, most alike by title; else the cluster's most visited page."""
    p = led["pages"][slug]
    peers = [(s, q) for s, q in led["pages"].items() if s != slug and q["cluster"] == p["cluster"] and q["kind"] in ("gap", "comparison") and q["visits"] > 0]
    if not peers:
        return ""
    best = max(peers, key=lambda x: (round(P.similar(p["title"], x[1]["title"]), 2), x[1]["visits"]))
    if P.similar(p["title"], best[1]["title"]) < 0.15:   # no real look-alike: send readers to the cluster's most visited page
        best = max(peers, key=lambda x: x[1]["visits"])
    return best[0]


def covered(line: dict) -> list[str]:
    cb = line.get("covered_by") or line.get("page") or []
    return [str(x).strip("/").split("/")[-1] for x in ([cb] if isinstance(cb, str) else cb) if x]


def plan_page(slug: str, p: dict, led: dict, maps: dict, live_clusters: set) -> dict:
    """What happens to one candidate: {action: hold|rework|retire, why, line?, to?}."""
    cid = p.get("cluster")
    if p["kind"] == "kit":
        return {"action": "hold", "why": "kit page (the kit builder owns kits)"}
    m = maps.get(cid)
    if not m:
        return {"action": "hold", "why": f"no decision map for cluster {cid or '-'}"}
    if cid not in live_clusters:
        return {"action": "hold", "why": f"no page of {cid} drew a shopper in the last 28 days (demand drop, not this page)"}
    lines = [l for l in m.get("lines", []) if l.get("ptype") in ("numbered", "finder")]
    mine = next((l for l in lines if slug in covered(l)), None)
    if mine:
        return {"action": "rework", "why": f"answers line {mine['id']} ({mine['question']}) but drew nobody: new title and opening in the search words",
                "line": mine["id"], "ptype": mine["ptype"], "question": mine["question"]}
    flagged = next((f for f in m.get("pages_to_fix", []) if str(f.get("page", "")).strip("/").split("/")[-1] == slug), None)
    best = max(lines, key=lambda l: P.similar(p.get("title") or slug.replace("-", " "), l["question"]), default=None)
    sim = P.similar(p.get("title") or slug.replace("-", " "), best["question"]) if best else 0.0
    if best and sim >= SIM_MIN:
        owners = [s for s in covered(best) if s != slug and live_comparison(s, led)]
        if not owners:
            return {"action": "rework", "why": ("the map flags it" + (f" ({flagged['why'][:120]})" if flagged and flagged.get("why") else "") + "; " if flagged else "")
                    + f"nearest line {best['id']} ({best['question']}, likeness {sim:.2f}) has no page of ours",
                    "line": best["id"], "ptype": best["ptype"], "question": best["question"]}
        return {"action": "retire", "why": f"nearest line {best['id']} ({best['question']}) is already answered by /{owners[0]}", "to": owners[0]}
    to = successor(slug, led)
    return {"action": "retire", "why": f"no line of the {cid} map fits it (best likeness {sim:.2f})" + (" and the map flags it" if flagged else ""), "to": to}


def candidates(led: dict) -> dict:
    seen = fetched_pages()
    out = {"candidates": [], "unseen": [], "crawl_log": seen is not None}
    for slug, p in led["pages"].items():
        if p["kind"] not in KINDS or p["age"] is None or p["age"] < MIN_AGE:
            continue
        if p["visits"] or p["clicks"] or p["sales"]:
            continue
        if seen is not None and slug not in seen:
            out["unseen"].append(slug)
            continue
        out["candidates"].append(slug)
    return out


def allowance(led: dict, st: dict) -> int:
    added = sum(1 for p in led["pages"].values() if p["kind"] in ("gap", "comparison") and p["age"] is not None and p["age"] < 30)
    retired = sum(1 for v in st["pages"].values() if v.get("retired") and not v.get("seasonal") and C.days_between(v["retired"], C.today()) < 30)
    return max(0, added // 2 - retired)


def seasonal_plan(led: dict) -> dict:
    """Event pages whose event ended more than GRACE_DAYS ago: {slug: {action dormant|retire, why, to}}."""
    d = S.load()
    out = {}
    for slug, sp in d["pages"].items():
        if sp.get("retired"):
            continue
        st = S.event_state(sp["event"], sp["cycle"], d)
        if st != "over":
            continue
        e = d["events"].get(sp["event"]) or {}
        _, end = S.window(sp["event"], sp["cycle"], d)
        to = "/discount-codes/"
        peers = [(s, q) for s, q in led["pages"].items() if q["kind"] in ("gap", "comparison") and q["visits"] > 0
                 and q.get("cluster") and q["cluster"] == sp.get("cluster")]
        if peers:
            to = "/" + max(peers, key=lambda x: x[1]["visits"])[0]
        out[slug] = {"action": "dormant" if e.get("recurring") == "annual" else "retire", "seasonal": True,
                     "why": f"{e.get('name', sp['event'])} {sp['cycle']} ended {end}, {S.GRACE_DAYS}+ days ago", "to": to}
    return out


def step() -> dict:
    """Recompute the plan (no page is touched)."""
    led = C.jload(C.LEDGER)
    st = C.jload(STATE) or {"pages": {}}
    maps = {f.stem: C.jload(f) for f in C.MAPS.glob("*.json")}
    live_clusters = {p["cluster"] for p in led["pages"].values() if p.get("cluster") and p.get("recent28")}
    c = candidates(led)
    today = C.today()
    q = {i["id"]: i for i in (C.jload(C.QUEUE) or {"items": []})["items"]}
    for slug in list(st["pages"]):   # a page that drew a shopper since is no longer a candidate
        v = st["pages"][slug]
        if v.get("retired") or v.get("seasonal"):
            continue
        if slug in led["pages"] and (led["pages"][slug]["visits"] or led["pages"][slug]["clicks"]):
            st["pages"].pop(slug)
    for slug in c["candidates"]:
        p = led["pages"][slug]
        v = st["pages"].setdefault(slug, {"first_flagged": today, "cluster": p["cluster"]})
        if v.get("retired"):
            continue
        if v.get("state") == "rework-queued":   # the driver built it: the wait starts
            it = q.get(v.get("queue_id", ""))
            if it and it["status"] == "built":
                v.update(state="reworked", reworked=it.get("built") or today)
            elif it and it["status"].startswith(("failed", "skipped")):
                v.update(state="planned", plan={"action": "retire", "why": f"rework did not build ({it['status']})", "to": successor(slug, led)})
            continue
        if v.get("state") == "reworked":
            if C.days_between(v["reworked"], today) >= REWORK_WAIT:
                v.update(state="due", plan={"action": "retire", "why": f"still at zero {REWORK_WAIT} days after its rework", "to": successor(slug, led)})
            continue
        v.update(state="planned", plan=plan_page(slug, p, led, maps, live_clusters))
    for slug, pl in seasonal_plan(led).items():
        st["pages"][slug] = {**st["pages"].get(slug, {}), "first_flagged": st["pages"].get(slug, {}).get("first_flagged", today),
                             "seasonal": True, "state": "due", "plan": pl}
    st.update(updated=today, switch=SWITCH.exists(), allowance=allowance(led, st), unseen=len(c["unseen"]), crawl_log=c["crawl_log"])
    C.jsave(STATE, st)
    return st


# ---------------------------------------------------------------- acting (RETIRE_ON only)

def set_record_field(path: Path, slug: str, key: str, value) -> bool:
    """Add or replace one key on the page record for slug in gaps.py / compare.py (found by parsing, not text search)."""
    src = path.read_text()
    for node in ast.walk(ast.parse(src)):
        if not isinstance(node, ast.Dict):
            continue
        keys = [k.value if isinstance(k, ast.Constant) else None for k in node.keys]
        if "slug" not in keys or "h1" not in keys:
            continue
        v = node.values[keys.index("slug")]
        if not (isinstance(v, ast.Constant) and v.value == slug):
            continue
        lines = src.splitlines(keepends=True)
        offs = [0]
        for ln in lines:
            offs.append(offs[-1] + len(ln))
        pos = lambda ln, col: offs[ln - 1] + len(lines[ln - 1].encode("utf-8")[:col].decode("utf-8"))   # ast columns count bytes
        text = f'"{key}": {value!r}'
        if key in keys:
            kv = node.values[keys.index(key)]
            a, b = pos(kv.lineno, kv.col_offset), pos(kv.end_lineno, kv.end_col_offset)
            new = src[:a] + repr(value) + src[b:]
        else:
            end = pos(node.end_lineno, node.end_col_offset) - 1   # the closing brace
            before = src[:end].rstrip()
            new = before + ("" if before.endswith(",") else ",") + "\n " + text + "\n" + src[end:]
        ast.parse(new)
        path.write_text(new)
        return True
    return False


def queue_rework(slug: str, v: dict) -> str:
    pl = v["plan"]
    iid = f"{v['cluster']}:rework:{slug}"
    with P.queue_lock():
        q = C.jload(C.QUEUE) or {"items": []}
        q["items"] = [i for i in q["items"] if i["id"] != iid]
        top = max((i.get("score", 0) for i in q["items"] if i["status"] == "queued"), default=1.0)
        q["items"].insert(0, {"id": iid, "cluster": v["cluster"], "line": pl["line"], "ptype": pl["ptype"], "question": pl["question"],
                              "status": "queued", "reason": "rework (retire rule): " + pl["why"], "score": round(top + 0.01, 3),
                              "rework_of": slug, "added": C.today(), "hunch": False})
        C.jsave(C.QUEUE, q)
    return iid


def act(commit: bool = False) -> dict:
    out = {"switch": SWITCH.exists(), "reworks_queued": [], "retired": [], "seasonal": [], "skipped": []}
    if not SWITCH.exists():
        out["note"] = "RETIRE_ON is absent: nothing acted on (report shows the plan)"
        return out
    st = step()
    led = C.jload(C.LEDGER)
    today = C.today()
    d = S.load()
    for slug, v in st["pages"].items():   # event pages: no guard
        if not v.get("seasonal") or v.get("retired") or slug not in d["pages"]:
            continue
        pl = v["plan"]
        d["pages"][slug]["retired"] = {"date": today, "mode": "dormant" if pl["action"] == "dormant" else "gone", "to": pl["to"], "why": pl["why"]}
        v.update(retired=today, state="dormant" if pl["action"] == "dormant" else "retired")
        out["seasonal"].append(slug)
    if out["seasonal"]:
        S.save(d)
    room = st["allowance"]
    by_cluster_visits = {}
    for p in led["pages"].values():
        by_cluster_visits[p.get("cluster")] = by_cluster_visits.get(p.get("cluster"), 0) + p["visits"]
    order = sorted((s for s, v in st["pages"].items() if not v.get("seasonal") and not v.get("retired")),
                   key=lambda s: (by_cluster_visits.get(st["pages"][s].get("cluster"), 0), s))
    nrework = 0
    for slug in order:
        v = st["pages"][slug]
        pl = v.get("plan") or {}
        kind = (led["pages"].get(slug) or {}).get("kind")
        if pl.get("action") == "rework" and v.get("state") == "planned":
            if nrework >= REWORK_PER_RUN:
                continue
            v.update(state="rework-queued", queue_id=queue_rework(slug, v), queued=today)
            out["reworks_queued"].append(slug)
            nrework += 1
        elif pl.get("action") == "retire" and v.get("state") in ("planned", "due"):
            if room <= 0:
                out["skipped"].append(f"{slug}: growth guard")
                continue
            if kind not in SRC:
                out["skipped"].append(f"{slug}: {kind} pages are not retired here")
                continue
            ok = set_record_field(SRC[kind], slug, "retired", {"date": today, "to": pl.get("to") or "", "why": pl["why"][:200]})
            if ok:
                v.update(retired=today, state="retired")
                out["retired"].append(slug)
                room -= 1
            else:
                out["skipped"].append(f"{slug}: record not found in {SRC[kind].name}")
    C.jsave(STATE, st)
    if commit and (out["retired"] or out["seasonal"]):
        msg = (f"pageflow: retire rule ({len(out['retired'])} retired, {len(out['seasonal'])} event pages ended, "
               f"{len(out['reworks_queued'])} reworks queued)\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n")
        r = subprocess.run(["python3.12", "tools/repolock.py", "run", "pageflow-retire", "--", "sh", "-c",
                            "python3.12 src/build.py > /dev/null && git add -A src docs worker/src growth/stock growth/pageflow/retire.json growth/pageflow/queue.json && git commit -q -m \"$0\"", msg],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            out["error"] = "commit failed: " + (r.stderr or r.stdout)[-300:]
    return out


def report() -> str:
    led = C.jload(C.LEDGER)
    st = step()
    pages = st["pages"]
    by = {}
    for slug, v in pages.items():
        k = "retired" if v.get("retired") else (v.get("state") if v.get("state") != "planned" else (v.get("plan") or {}).get("action", "?"))
        by.setdefault(k, []).append(slug)
    lines = [f"Retire rule ({'ON' if st['switch'] else 'off: nothing is reworked or retired yet'}), ledger of {led['built']}:",
             f"- comparison pages {MIN_AGE}+ days at zero: {sum(1 for v in pages.values() if not v.get('seasonal'))}; planned: "
             + ", ".join(f"{k} {len(v)}" for k, v in sorted(by.items())),
             f"- {st['unseen']} more are at zero but OpenAI's crawler never fetched them (an indexing problem, not counted against the page)"
             if st["crawl_log"] else "- no crawl log here, so 'never fetched' pages cannot be told apart yet",
             f"- the growth guard allows {st['allowance']} comparison retirements now; at most {REWORK_PER_RUN} reworks are queued a run"]
    holds = {}
    for slug, v in pages.items():
        pl = v.get("plan") or {}
        if pl.get("action") == "hold":
            holds[pl["why"].split(" (")[0][:70]] = holds.get(pl["why"].split(" (")[0][:70], 0) + 1
    if holds:
        lines.append("- held: " + "; ".join(f"{n} × {w}" for w, n in sorted(holds.items(), key=lambda x: -x[1])))
    for k in ("rework", "retire", "due", "dormant"):
        for slug in by.get(k, [])[:8]:
            pl = pages[slug].get("plan") or {}
            lines.append(f"  {k}: /{slug}: {pl.get('why', '')[:150]}" + (f" -> {pl['to']}" if pl.get("to") else ""))
    return "\n".join(lines)


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "step":
        st = step()
        print(f"retire states: {len(st['pages'])} pages tracked, allowance {st['allowance']}, switch {'on' if st['switch'] else 'off'}")
    elif cmd == "act":
        print(json.dumps(act("--commit" in sys.argv), indent=1))
    else:
        print(report())
    return 0


if __name__ == "__main__":
    sys.exit(main())
