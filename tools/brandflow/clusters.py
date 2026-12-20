#!/usr/bin/env python3.12
"""Brand flow, step 3: from the electronics brands the networks list to clusters.

    python3.12 tools/brandflow/clusters.py groups                 # brands by product category, existing clusters marked
    python3.12 tools/brandflow/clusters.py propose                # research job -> candidates.json (merge, verify, demand)
    python3.12 tools/brandflow/clusters.py gate                   # apply the gate, set each candidate's state
    python3.12 tools/brandflow/clusters.py create [--dry-run]     # ready candidates -> growth/pageflow/clusters.json
    python3.12 tools/brandflow/clusters.py tag [--dry-run]        # "clusters" on src/links.json entries of sorted brands

A candidate's state: candidate (fails the gate) -> applying (passes; apply.py applies to its brands) -> ready
(MIN_APPROVED brands approved) -> created (in the page flow's clusters.json). `held` is set by hand and never changed.
Nothing here commits: the routine commits growth/ and src/links.json under the repo lock.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import classify  # noqa: E402

FILE = C.DATA / "candidates.json"
CLUSTERS_JSON = C.ROOT / "growth" / "pageflow" / "clusters.json"

PROMPT = """A US shopping site for consumer electronics is deciding which new product categories ("clusters") to cover.
It earns a commission when a shopper buys from a brand's own store through an affiliate program, so a category is only
worth covering when several brands that sell it run programs the site can join.

Below are product-category slugs with the brands that an earlier, quick pass put in each. The brands come from
affiliate-network directories; the slugs were guessed from names and descriptions and are rough. The site already
covers these clusters, so do not propose them or a near-duplicate of one: %(existing)s

Your job, using web search and the brands' own stores:
1. Merge slugs that are one buying decision (a shopper comparing them picks one product) and split a slug that is two.
   Name each resulting candidate cluster.
2. For each candidate, check every listed brand's US store: keep the brands that really sell that product in the US in
   US dollars under their own brand, drop the others (say why in "dropped").
3. Give the typical price a shopper pays for the product (US dollars, one number), and whether it is a considered
   purchase (people compare models before buying) or an impulse or commodity one.
4. Give the evidence that US shoppers ask for help choosing it: review roundups from known reviewers, an Amazon
   best-seller category, forum threads, search suggestions. Real URLs you opened; no invented figures.
5. Write three broad prompts a shopper would type to an AI assistant when starting to choose one (no brand names).
Leave out anything that is not consumer electronics, and these lines entirely: %(excluded)s.
Only return candidates that keep at least two brands.

Slugs and brands (key | brand | store | network status | commission):
%(groups)s

Answer with one JSON object only:
{"candidates": [{"id": "<kebab-case singular slug>", "name": "<plural, lower case, as in 'portable power stations'>",
  "noun": "<singular>", "categories": ["<slug>", "..."], "merged_from": ["<input slug>"],
  "brands": [{"k": "<key>", "brand": "<name>", "sells": "<the product line and a price read on its US store>", "url": "<page opened>"}],
  "dropped": [{"k": "<key>", "why": "<reason>"}],
  "typical_price": <number>, "considered": true|false, "considered_why": "<one sentence>",
  "demand": [{"what": "<evidence in one sentence>", "url": "<url>"}],
  "seeds": ["<prompt>", "<prompt>", "<prompt>"]}]}"""


def assign(b: dict, cl: dict | None = None) -> list[str]:
    """Existing clusters a brand belongs to, from its category slugs."""
    cl = cl or C.clusters()
    cats = set(b["v"]["cats"][:2])   # the two lines it mainly sells; the third and fourth guesses are too loose to act on
    return [cid for cid, c in cl.items() if cats & set(c["categories"])]


def groups() -> dict:
    """{slug: [brand rows]} for slugs outside every existing cluster and every created candidate."""
    cl = C.clusters()
    covered = {cat for c in cl.values() for cat in c["categories"]}
    out: dict = {}
    for b in classify.brands():
        for cat in b["v"]["cats"]:
            if cat not in covered:
                out.setdefault(cat, []).append(b)
    return out


def _rate(r: dict) -> float:
    nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", r.get("rate") or "")]
    return max(nums) if nums else 0.0


def propose(min_brands: int = 2, max_slugs: int = 60) -> dict:
    import abpage
    g = {s: bs for s, bs in groups().items() if sum(b["status"] != "declined" for b in bs) >= min_brands}
    if not g:
        return {"candidates": 0, "note": "no category outside the clusters has two brands"}
    slugs = sorted(g, key=lambda s: -len(g[s]))[:max_slugs]
    text = []
    for s in slugs:
        text.append(f"\n## {s}")
        for b in g[s]:
            text.append(f"{C.key(b)} | {b['v']['brand'] or b['name']} | {b.get('url') or ''} | {b['net']} {b['status']} | {b.get('rate') or '?'}")
    cl = C.clusters()
    held = C.jload(FILE, {}) or {}   # candidates already proposed count as covered, or each run adds near-duplicates
    p = PROMPT % {"existing": "; ".join([f"{cid} ({c['name']})" for cid, c in cl.items()]
                                        + [f"{cid} ({c.get('name')})" for cid, c in held.items() if cid not in cl]),
                  "excluded": ", ".join(C.EXCLUDED), "groups": "\n".join(text)}
    out = abpage.claude(p, tools=True, timeout=3600, tier="research", label="brandflow-propose")
    got = [c for c in out.get("candidates") or [] if isinstance(c, dict) and c.get("id")]
    if not got:
        return {"candidates": 0, "error": str(out.get("reason") or out.get("raw") or "no candidates in the reply")[:300]}
    cands = C.jload(FILE, {}) or {}
    for c in got:
        cid = re.sub(r"[^a-z0-9-]", "", c["id"].lower())
        if cid in cl:
            continue
        old = cands.get(cid, {})
        if old.get("state") in ("created", "held"):
            continue
        cands[cid] = {**old, "name": c.get("name"), "noun": c.get("noun"), "categories": c.get("categories") or [cid],
                      "merged_from": c.get("merged_from") or [], "brands": c.get("brands") or [], "dropped": c.get("dropped") or [],
                      "typical_price": c.get("typical_price"), "considered": bool(c.get("considered")),
                      "considered_why": c.get("considered_why"), "demand": c.get("demand") or [], "seeds": (c.get("seeds") or [])[:3],
                      "first_seen": old.get("first_seen") or C.today(), "researched": C.today(),
                      "by": (out.get("_meta") or {}).get("model", ""), "state": old.get("state") or "candidate"}
    C.jsave(FILE, cands)
    return {"candidates": len(got), "slugs_sent": len(slugs)}


def gate() -> dict:
    """Set each candidate's gate result and state from today's supply statuses."""
    cands = C.jload(FILE, {}) or {}
    by_key = {C.key(r): r for r in C.supply_rows()}
    res = {}
    for cid, c in cands.items():
        if c.get("state") in ("created", "held"):
            continue
        # One brand can run several programs (Dell has four on CJ): count the brand once, by its best status.
        best: dict = {}
        order = {"joined": 0, "pending": 1, "open": 2, "declined": 3}
        for b in c.get("brands") or []:
            r = by_key.get(b.get("k"))
            if r:
                n = C.norm(b.get("brand") or r["name"])
                if n not in best or order[r["status"]] < order[best[n]["status"]]:
                    best[n] = r
        rows = list(best.values())
        linkable = [r for r in rows if r["status"] in ("joined", "pending", "open")]
        approved = [r for r in rows if r["status"] == "joined"]
        rates = sorted(_rate(r) for r in linkable if _rate(r))
        rate = rates[len(rates) // 2] if rates else 0.0
        price = float(c.get("typical_price") or 0)
        commission = round(price * rate / 100, 2)
        why = []
        if len(linkable) < C.MIN_BRANDS:
            why.append(f"{len(linkable)} linkable brands, {C.MIN_BRANDS} needed")
        if commission < C.MIN_COMMISSION:
            why.append(f"typical commission ${commission:.2f} (${price:g} x {rate:g}%), ${C.MIN_COMMISSION:g} needed")
        if not c.get("considered"):
            why.append("not a considered purchase")
        if not [d for d in c.get("demand") or [] if str(d.get("url", "")).startswith("http")]:
            why.append("no demand evidence with a source")
        if any(x in f"{cid} {c.get('name')}".lower() for x in C.EXCLUDED):
            why.append("excluded line")
        c["gate"] = {"day": C.today(), "linkable": len(linkable), "approved": len(approved), "pending": sum(r["status"] == "pending" for r in rows),
                     "open": sum(r["status"] == "open" for r in rows), "declined": sum(r["status"] == "declined" for r in rows),
                     "rate": rate, "commission": commission, "pass": not why, "why": why}
        c["state"] = "candidate" if why else ("ready" if len(approved) >= C.MIN_APPROVED else "applying")
        res[cid] = c["state"]
    C.jsave(FILE, cands)
    return res


def created_last_7d() -> int:
    cands = C.jload(FILE, {}) or {}
    return sum(1 for c in cands.values() if c.get("state") == "created"
               and (C.dt.date.today() - C.dt.date.fromisoformat(c["created"])).days < 7)


def _entry_text(cid: str, c: dict) -> str:
    q = lambda x: json.dumps(x, ensure_ascii=False)  # noqa: E731
    return (f'    {q(cid)}: {{"name": {q(c["name"])}, "noun": {q(c["noun"])}, "categories": {q(c["categories"])}, "tier": "new",\n'
            f'      "seeds": {q(c["seeds"])}, "added": {q(C.today())}, "by": "brandflow"}}')


def create(dry: bool = False) -> dict:
    """Ready candidates become page-flow clusters, best commission first, MAX_NEW_CLUSTERS_7D a week at most."""
    cands = C.jload(FILE, {}) or {}
    room = C.MAX_NEW_CLUSTERS_7D - created_last_7d()
    ready = sorted((cid for cid, c in cands.items() if c.get("state") == "ready"),
                   key=lambda cid: -(cands[cid]["gate"]["commission"] * cands[cid]["gate"]["approved"]))
    made, waiting = [], ready[max(room, 0):]
    txt = CLUSTERS_JSON.read_text()
    for cid in ready[:max(room, 0)]:
        c = cands[cid]
        if cid in C.clusters() or not (c.get("name") and c.get("noun") and len(c.get("seeds") or []) == 3):
            waiting.append(cid)
            continue
        cut = txt.rstrip().rfind("}", 0, txt.rstrip().rfind("}"))     # the brace that closes "clusters"
        head = txt[:cut].rstrip()
        txt = head + ",\n" + _entry_text(cid, c) + "\n  }\n}\n"
        json.loads(txt)   # must still parse
        made.append(cid)
        if not dry:
            c["state"], c["created"] = "created", C.today()
    if made and not dry:
        CLUSTERS_JSON.write_text(txt)
        C.jsave(FILE, cands)
        C.jappend(C.DATA / "log.jsonl", {"day": C.today(), "what": "clusters created", "clusters": made})
    return {"created": made, "ready_but_waiting": waiting, "room_this_week": max(room, 0)}


def tag(dry: bool = False) -> dict:
    """Write "clusters" on the src/links.json entries of brands the flow has sorted (page flow reads it to find an
    approved program that has no product record yet). Only adds; never removes a cluster someone set by hand."""
    cl = C.clusters()
    want: dict = {}
    for b in classify.brands():
        ids = assign(b, cl)
        if ids:
            for nk in {C.norm(b["v"]["brand"]), C.norm(b["name"])} - {""}:
                want.setdefault(nk, set()).update(ids)
            if C.host(b.get("url")):
                want.setdefault("host:" + C.host(b["url"]), set()).update(ids)
    links = C.links()
    changed = []
    for net, entries in links.items():
        if not isinstance(entries, dict) or net.startswith("_"):
            continue
        for k, v in entries.items():
            if not isinstance(v, dict) or not (v.get("home") or v.get("name")):
                continue
            ids = set(want.get(C.norm(v.get("name") or k), set())) | set(want.get("host:" + C.host(v.get("home")), set()))
            add = sorted(ids - set(v.get("clusters") or []))
            if add:
                changed.append(f"{net}:{k} +{','.join(add)}")
                if not dry:
                    v["clusters"] = sorted(set(v.get("clusters") or []) | ids)
    if changed and not dry:
        (C.ROOT / "src" / "links.json").write_text(json.dumps(links, indent=1, ensure_ascii=False) + "\n")
    return {"tagged": changed}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["groups", "propose", "gate", "create", "tag", "show"])
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.cmd == "groups":
        g = groups()
        for s, bs in sorted(g.items(), key=lambda x: -len(x[1])):
            print(f"{len(bs):3d} {s}: " + ", ".join(f"{b['v']['brand'] or b['name']} ({b['net']} {b['status']})" for b in bs[:10]))
        return 0
    if a.cmd == "show":
        for cid, c in (C.jload(FILE, {}) or {}).items():
            g = c.get("gate") or {}
            print(f"{c.get('state'):10s} {cid}: {g.get('linkable')} linkable, {g.get('approved')} approved, ${g.get('commission')} | {'; '.join(g.get('why') or [])}")
        return 0
    fn = {"propose": propose, "gate": gate, "create": lambda: create(a.dry_run), "tag": lambda: tag(a.dry_run)}[a.cmd]
    print(json.dumps(fn(), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
