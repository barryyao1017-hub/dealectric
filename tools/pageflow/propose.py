#!/usr/bin/env python3.12
"""Proposals and gates (page flow, DLC-369): the lines of a cluster's map become queue items only when they pass every
gate, so the flow never builds a page for the sake of a page. A run in which nothing passes queues nothing.

    python3.12 tools/pageflow/propose.py gate <cluster> [--no-demand]   # gate the map's lines -> growth/pageflow/queue.json
    python3.12 tools/pageflow/propose.py queue                          # what is queued, best first
    python3.12 tools/pageflow/propose.py pick <n> [--cluster <id>]      # the next n by the 70/20/10 split

The gates, in order (the first that fails is recorded with its reason, on the line and in the queue):
  1. real       the line's breakpoint or feature is sourced (a `why` and a source URL), and shoppers ask it (`asked`),
                unless it is marked a hunch;
  2. ours       a product we can link is honestly in the line's top three (the map's ours_rank), and it exists: a record
                that can be bought, a product on an approved program's store, or the exact item on amazon.com through
                our Associates tag (Barry 12-08: Amazon counts, so the brands we cover do not limit the lines);
  3. uncovered  no page of ours answers the line already (the map's covered_by, and a title match against the ledger);
  4. demand     search suggestions complete the question (growth/evals/gapmine.py keystroke depth); a hunch needs
                demand, a sourced line may pass without it at a lower score. Openness, the other half of Barry's
                "opening = demand x (1 - coverage)", is read from ChatGPT's own results in the build's harvest step
                (driver.py keep), before any research is paid for;
  5. value      never fails a line: it orders the queue (brand ticket, cart-tested code, own program against Amazon;
                growth/evals/brandvalue.py).
Score = prior x demand x value x rank, where prior is the ledger's shopper visits a page for this cluster and page type
(shrunk toward the site-wide rate): what worked gets more, what did not gets less.
"""
from __future__ import annotations

import contextlib
import fcntl
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import ledger as L  # noqa: E402

TIER_SHARE = {"proven": 0.7, "adjacent": 0.2, "new": 0.1}
RANK = {1: 1.0, 2: 0.8, 3: 0.6}
ORDER_BOOST = 3.0   # a line the learning loop ordered scores ahead of the flow's own lines (orders.py, Barry 2026-12-20)
STOP = set("the a an for with and or of to in on best top which what is are that can under over my your i buy should 2026 2027".split())


def _tokens(s: str) -> set:
    return {t for t in re.findall(r"[a-z0-9.]+", s.lower().replace("-", " ")) if t not in STOP}


def similar(a: str, b: str) -> float:
    x, y = _tokens(a), _tokens(b)
    return len(x & y) / len(x | y) if x and y else 0.0


def _host(u: str) -> str:
    return re.sub(r"^www\.", "", urlparse(u).netloc.lower())


def ours_exist(line: dict, cid: str) -> tuple[bool, str]:
    import gappage
    recs = {p["slug"]: p for p in C.records()}
    stores = {_host(v.split("store ")[-1]) for v in gappage.programs().values() if "store " in v}   # any approved program's store
    good = []
    for o in line.get("ours") or []:
        if o in recs:
            if recs[o].get("in_stock") is not False:
                good.append(o)
        elif o.startswith("http") and (_host(o) in stores or "amazon.com" in o):
            good.append(o)
    if not good:
        return False, "the products named as ours are sold out, unknown, or not on an approved program's store or amazon.com"
    return True, ", ".join(good)[:200]


def demand(question: str) -> tuple[float, dict]:
    import gapmine
    q0 = re.sub(r"\s+", " ", question.lower().replace("-", " ").replace("?", "")).strip()   # suggestions write "usb c", not "usb-c"
    variants = [q0] + ([question.lower()] if question.lower() != q0 else [])
    if not q0.startswith("best "):
        variants.append("best " + q0)
    best, seen = 0.0, {}
    for q in variants:
        d = gapmine.depth(q)
        v = gapmine.demand_from_depth(d)
        seen[q] = d
        best = max(best, v)
    return best, seen


def value(line: dict, cid: str) -> float:
    import brandvalue as V
    recs = {p["slug"]: p for p in C.records()}
    names = [recs[o]["brand"] for o in line.get("ours") or [] if o in recs] or [(line.get("product") or {}).get("brand") or ""]
    f = max((V.factor(V.brand(n)) for n in names if n), default=V.factor(None))
    return round(min(max(f / 300.0, 0.3), 3.0), 2)   # 1.0 = a $300 ticket with no code; clipped so value orders, never decides alone


def gate_line(line: dict, cid: str, led: dict, with_demand: bool = True) -> dict:
    g = {"date": C.today()}
    srcs = [s for s in line.get("sources") or [] if str(s).startswith("http")]
    if not line.get("why") or not srcs:
        return dict(g, passed=False, failed="real", reason="no sourced breakpoint or feature")
    ordered = bool(line.get("order"))   # the learning loop ordered it: our own traffic and sales are its evidence (orders.py)
    if not line.get("hunch") and not line.get("asked") and not ordered:
        return dict(g, passed=False, failed="real", reason="no evidence shoppers ask it, and not marked a hunch")
    if line["ptype"] == "shape" and not (ordered and line.get("shape")):
        return dict(g, passed=False, failed="real", reason="a shape line with no learning-loop order behind it")
    if line["ptype"] not in C.PTYPES:
        return dict(g, passed=False, failed="real", reason=f"page type {line['ptype']!r} is not one the flow builds")
    if not 1 <= int(line.get("ours_rank") or 0) <= 3:
        return dict(g, passed=False, failed="ours", reason="none of the top three can be linked, Amazon included")
    ok, what = ours_exist(line, cid)
    if not ok:
        return dict(g, passed=False, failed="ours", reason=what)
    if line.get("covered_by"):
        return dict(g, passed=False, failed="uncovered", reason="covered by /" + line["covered_by"])
    if line["ptype"] != "product":
        for slug, p in led["pages"].items():
            if p["cluster"] == cid and p["kind"] != "product" and max(similar(line["question"], p["title"]), similar(line["question"], slug)) >= 0.85:   # a backstop for exact repeats only: one more word ("wireless") is another line
                return dict(g, passed=False, failed="uncovered", reason="covered by /" + slug + " (title match)")
    dem, seen = (demand(line["question"]) if with_demand and line["ptype"] != "product" else (None, {}))
    if line.get("hunch") and dem is not None and dem <= 0 and not ordered:
        return dict(g, passed=False, failed="demand", reason="a hunch, and no search suggestion completes the question", depth=seen)
    val = value(line, cid)
    pri = L.prior(led, cid, line["ptype"])
    dfac = 1.0 if dem is None else 0.5 + dem      # 0.5 (never suggested) to 1.5
    score = round(max(pri, 0.1) * dfac * val * RANK[int(line["ours_rank"])] * (0.7 if line.get("hunch") else 1.0) * (ORDER_BOOST if ordered else 1.0), 3)
    return dict(g, passed=True, ours=what, demand=dem, depth=seen, value=val, prior=pri, score=score, **({"order": line["order"]} if ordered else {}))


def gate(cid: str, with_demand: bool = True) -> list[dict]:
    m = C.jload(C.MAPS / f"{cid}.json")
    if not m:
        raise SystemExit(f"no map for {cid}: run maps.py build {cid}")
    led = C.jload(C.LEDGER) or L.build()
    q = C.jload(C.QUEUE) or {"items": []}
    items = {i["id"]: i for i in q["items"]}
    out = []
    for line in m["lines"]:
        iid = f"{cid}:{line['id']}"
        if line.get("status") in ("built", "retired") or items.get(iid, {}).get("status") in ("building", "built"):
            continue
        g = gate_line(line, cid, led, with_demand)
        line["gate"] = {k: v for k, v in g.items() if k != "depth"}
        item = {"id": iid, "cluster": cid, "line": line["id"], "ptype": line["ptype"], "question": line["question"], "hunch": bool(line.get("hunch")),
                "status": "queued" if g["passed"] else "failed:" + g["failed"], "reason": g.get("reason", ""), "score": g.get("score", 0),
                "gate": g, "map_built": m["built"], "added": items.get(iid, {}).get("added", C.today()),
                **({"order": line["order"]} if line.get("order") else {})}
        if items.get(iid, {}).get("status", "").startswith("skipped"):   # the harvest or the research said no: keep that verdict until the map changes the line
            item["status"], item["reason"] = items[iid]["status"], items[iid].get("reason", "")
        items[iid] = item
        out.append(item)
    C.jsave(C.MAPS / f"{cid}.json", m)
    q["items"] = sorted(items.values(), key=lambda i: -i.get("score", 0))
    q["updated"] = C.today()
    C.jsave(C.QUEUE, q)
    return out


def code_rank(items: list[dict]) -> dict:
    """{line id: 0..3}: how close a queued line is to a code a brand issued to Dealectric alone (Barry 2027-01-02: lines we
    hold an exclusive code for are built first). 0 our first pick has one; 1 another of our picks has one; 2 the brand
    has one but the product has no record yet, so the code is unproven on it; 3 none. Read live from
    src/coupons.json, so a retired code stops counting."""
    import json
    codes = [c for c in json.loads((C.ROOT / "src" / "coupons.json").read_text())["codes"]
             if c.get("exclusive") and c.get("publish") and c.get("result") == "works"]
    recs = {p["slug"]: p for p in C.records()}
    brands = {c["brand"] for c in codes}
    hosts = {_host(p["url"]): p["brand"] for p in recs.values() if p["brand"] in brands and "amazon." not in _host(p.get("url") or "")}

    def has(slug: str) -> bool:
        p = recs[slug]
        return any(c["brand"] == p["brand"] and (not c.get("slugs") or slug in c["slugs"])
                   and (not c.get("categories") or p.get("category") in c["categories"]) for c in codes)
    maps: dict = {}
    out = {}
    for i in items:
        cid = i["cluster"]
        if cid not in maps:
            maps[cid] = {x["id"]: x for x in (C.jload(C.MAPS / f"{cid}.json") or {"lines": []})["lines"]}
        line = maps[cid].get(i.get("line")) or {}
        ours = line.get("ours") or [o.strip() for o in str((i.get("gate") or {}).get("ours") or "").split(",") if o.strip()]
        held = [o in recs and has(o) for o in ours]
        named = (line.get("product") or {}).get("brand") in brands or any(o.startswith("http") and _host(o) in hosts for o in ours)
        out[i["id"]] = 0 if held and held[0] else 1 if any(held) else 2 if named else 3
    return out


def pick(n: int, cluster: str | None = None) -> list[dict]:
    """The next n queued lines: lines with a code issued to us alone first (code_rank, Barry 2027-01-02), the learning
    loop's orders ahead inside each rank; then, for what is left, as before. Across clusters the build budget is split 70/20/10 between proven, adjacent and new
    clusters (best score first inside each); whatever a tier leaves unused goes to the best of the rest."""
    q = (C.jload(C.QUEUE) or {"items": []})["items"]
    queued = [i for i in q if i["status"] == "queued" and (cluster is None or i["cluster"] == cluster)]
    rank = code_rank(queued)
    coded = sorted((i for i in queued if rank[i["id"]] < 3), key=lambda i: (rank[i["id"]], not i.get("order"), -i["score"]))[:n]
    if len(coded) >= n:
        return coded
    return coded + _pick_rest(n - len(coded), [i for i in queued if rank[i["id"]] == 3], cluster)


def _pick_rest(n: int, queued: list[dict], cluster: str | None) -> list[dict]:
    if cluster:
        return queued[:n]
    tiers = {cid: c.get("tier", "new") for cid, c in C.clusters().items()}
    out = [i for i in queued if i.get("order")][:n]   # the learning loop's orders first, whatever their cluster's tier (Barry 12-20)
    if len(out) >= n:
        return out
    queued, n, first = [i for i in queued if i not in out], n - len(out), out
    out = []
    for tier, share in TIER_SHARE.items():
        out += [i for i in queued if tiers.get(i["cluster"]) == tier][:max(1, round(n * share)) if n >= 3 else n]
    out = sorted(out, key=lambda i: -i["score"])[:n]
    for i in queued:
        if len(out) >= n:
            break
        if i not in out:
            out.append(i)
    return first + out


def recheck_covered(led: dict) -> list[str]:
    """Queued comparison lines against today's ledger: a page another session or tool published since the line was
    gated covers it (the same title match as the gate). Cheap, so every run does it before it plans."""
    q = C.jload(C.QUEUE) or {"items": []}
    hit = []
    for i in q["items"]:
        if i["status"] != "queued" or i["ptype"] == "product" or i.get("rework_of"):
            continue   # a rework is meant to land on the page that "covers" it (12-21: O-16 was failed by its own page)
        for slug, pg in led["pages"].items():
            if pg["cluster"] == i["cluster"] and pg["kind"] != "product" and max(similar(i["question"], pg["title"]), similar(i["question"], slug)) >= 0.85:
                hit.append((i["id"], slug))
                break
    for iid, slug in hit:
        set_status(iid, "failed:uncovered", reason="covered by /" + slug + " (title match, published after the line was gated)")
    return [iid for iid, _ in hit]


def release(pattern: str = r"-pf-\d{2,}$") -> list[str]:
    """Lines a run set aside ("held") or left mid-build ("building", for the routine's own batch ids only, which never run
    two at a time) go back to "queued". Called at the start and the end of every routine run."""
    q = C.jload(C.QUEUE) or {"items": []}
    back = [i["id"] for i in q["items"] if i["status"] == "held" or (i["status"] == "building" and re.search(pattern, str(i.get("run") or "")))]
    for iid in back:
        set_status(iid, "queued")
    return back


@contextlib.contextmanager
def queue_lock():
    """Barry 12-12 (pipeline): the chats lane, the research pool and the publisher write the queue and the maps from
    separate processes, so every read-modify-write of them holds this lock."""
    C.QUEUE.parent.mkdir(parents=True, exist_ok=True)
    with open(C.QUEUE.with_suffix(".lock"), "a+") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(fh, fcntl.LOCK_UN)


def set_status(iid: str, status: str, **extra) -> None:
    with queue_lock():
        _set_status(iid, status, **extra)


def _set_status(iid: str, status: str, **extra) -> None:
    q = C.jload(C.QUEUE) or {"items": []}
    for i in q["items"]:
        if i["id"] == iid:
            i.update(status=status, **extra)
    C.jsave(C.QUEUE, q)
    cid, _, lid = iid.partition(":")
    m = C.jload(C.MAPS / f"{cid}.json")
    if m:
        for l in m["lines"]:
            if l["id"] == lid:
                l["status"] = status
                l.update({k: v for k, v in extra.items() if k in ("page", "run", "reason")})
        C.jsave(C.MAPS / f"{cid}.json", m)


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "queue"
    if cmd == "gate":
        items = gate(sys.argv[2], "--no-demand" not in sys.argv)
        for i in sorted(items, key=lambda i: -i["score"]):
            print(f"{i['status']:18s} {i['score']:6.2f} | {i['ptype']:8s} | {i['question']}" + (f"  [{i['reason']}]" if i["reason"] else ""))
        print(f"{sum(1 for i in items if i['status'] == 'queued')} of {len(items)} lines queued")
    elif cmd == "queue":
        for i in (C.jload(C.QUEUE) or {"items": []})["items"]:
            print(f"{i['status']:18s} {i['score']:6.2f} | {i['cluster']:16s} | {i['ptype']:8s} | {i['question']}")
    elif cmd == "pick":
        cl = sys.argv[sys.argv.index("--cluster") + 1] if "--cluster" in sys.argv else None
        for i in pick(int(sys.argv[2]), cl):
            print(f"{i['score']:6.2f} | {i['id']} | {i['question']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
