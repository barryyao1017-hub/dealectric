#!/usr/bin/env python3.12
"""Seasonal pages (page flow, Barry 2026-12-16; growth/seasonal/README.md): the brands' sale events the store check
filed in src/seasonal.json become event pages, one per shopping event and cluster, before the event starts.

    python3.12 tools/pageflow/seasonpages.py plan            # which event pages are due, and why (writes nothing)
    python3.12 tools/pageflow/seasonpages.py add [--commit]  # add the due pages to src/seasonal.json; --commit builds and commits

A page is due when its event is inside its lead window (src/seasonal.LEAD_DAYS before the start) or running with at
least MIN_DAYS_LEFT to go, and the cluster has
  - at least MIN_BRANDS of our brands with a sale filed under that event (the store check's harvest), and
  - search demand for "<event> <noun> deals" (Google's suggestions, propose.demand), or at least DEMAND_FREE brands on sale.
An event page that already exists for the event and cluster is left alone. An annual event's page from an earlier year
(dormant after the retire rule, or a legacy Black Friday page) is revived at its old URL for the new cycle, so the URL
keeps its age and crawl history. Pages are templated from the records (build.season_page): prices, codes and sale dates
come from the same data the daily rebuild refreshes, so nothing on them is typed by a model. The retire rule ends them
(tools/pageflow/retire.py, seasonal trigger).
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

ROOT = C.ROOT
sys.path.insert(0, str(ROOT / "src"))
import seasonal as S  # noqa: E402

MIN_BRANDS = 2
DEMAND_FREE = 3
MIN_DAYS_LEFT = 7


def plural(noun: str) -> str:
    w = noun.split()
    last = w[-1]
    if re.search(r"[^aeiou]y$", last):
        last = last[:-1] + "ies"
    elif re.search(r"(s|x|ch|sh)$", last):
        last += "es"
    else:
        last += "s"
    return " ".join(w[:-1] + [last])


def slugify(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", t.lower().replace("'", "")).strip("-")


def our_products(cats: list[str]) -> list[dict]:
    import products as P
    return [p for p in P.PRODUCTS if p["category"] in cats and not (p.get("program") or "").startswith("amazon") and p.get("price")]


def existing(d: dict, eid: str, cats: list[str]) -> tuple[str | None, dict | None]:
    """An event page of this event whose product groups overlap the cluster's: (slug, spec)."""
    for s, p in d["pages"].items():
        if p["event"] == eid and set(p.get("categories") or []) & set(cats):
            return s, p
    return None, None


def plan(d: dict | None = None, with_demand: bool = True) -> list[dict]:
    d = d or S.load()
    day = C.today()
    out = []
    cycles = {(ph["event"], ph.get("cycle")) for ps in d["brands"].values() for ph in ps if ph["event"] != "brand-sale"}
    for eid, cyc in sorted(cycles):
        e = d["events"].get(eid) or {}
        st = S.event_state(eid, cyc, d, day)
        s, en = S.window(eid, cyc, d)
        if st not in ("lead", "on") or (st == "on" and en and S.days_between(day, en) < MIN_DAYS_LEFT):
            out.append({"event": eid, "cycle": cyc, "cluster": "-", "due": False, "why": f"event {st}" + (f", ends {en}" if en else "")})
            continue
        for cid, c in C.clusters().items():
            prods = our_products(c["categories"])
            brands = sorted({p["brand"] for p in prods} & {b for b, ps in d["brands"].items() if any(ph["event"] == eid and ph.get("cycle") == cyc for ph in ps)})
            slug, spec = existing(d, eid, c["categories"])
            row = {"event": eid, "cycle": cyc, "cluster": cid, "brands": brands, "slug": slug}
            if spec and spec.get("cycle") == cyc and not spec.get("retired"):
                out.append({**row, "due": False, "why": "page exists"})
                continue
            if len(brands) < MIN_BRANDS:
                out.append({**row, "due": False, "why": f"{len(brands)} brand(s) on sale (need {MIN_BRANDS})"})
                continue
            q = f"{e.get('title', eid)} {c['noun']} deals".lower()
            dem = 0.0
            if with_demand and len(brands) < DEMAND_FREE:
                try:
                    import propose as P
                    dem, _ = P.demand(q)
                except Exception:  # noqa: BLE001  (no network: the brand count alone decides)
                    dem = 0.0
            if len(brands) < DEMAND_FREE and dem <= 0:
                out.append({**row, "due": False, "why": f"no search demand for {q!r} and only {len(brands)} brands on sale"})
                continue
            out.append({**row, "due": True, "why": f"{len(brands)} brands on sale" + (f", demand {dem:.2f} for {q!r}" if dem else ""),
                        "slug": slug or f"{slugify(e.get('title', eid))}-{slugify(c['noun'])}-deals", "revive": bool(spec),
                        "noun": c["noun"], "noun_plural": plural(c["noun"]), "categories": c["categories"], "query": q})
    return out


def add(commit: bool = False) -> list[str]:
    d = S.load()
    due = [x for x in plan(d) if x["due"]]
    for x in due:
        old = d["pages"].get(x["slug"]) or {}
        d["pages"][x["slug"]] = {"event": x["event"], "cycle": x["cycle"], "created": old.get("created") or C.today(),
                                 "noun": x["noun"], "noun_plural": x["noun_plural"], "categories": x["categories"], "cluster": x["cluster"],
                                 "gate": {"date": C.today(), "brands": x["brands"], "why": x["why"]},
                                 **({"revived": C.today(), "earlier": {k: old.get(k) for k in ("cycle", "retired", "legacy") if old.get(k)}} if old else {})}
    if due:
        S.save(d)
    if due and commit:
        msg = "pageflow: seasonal pages " + ", ".join(x["slug"] for x in due) + "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
        r = subprocess.run(["python3.12", "tools/repolock.py", "run", "pageflow-seasonal", "--", "sh", "-c",
                            "python3.12 src/build.py > /dev/null && git add -A src docs worker/src growth/stock && git commit -q -m \"$0\"", msg],
                           cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError("seasonal commit failed: " + (r.stderr or r.stdout)[-400:])
    return [x["slug"] for x in due]


def main() -> int:
    a = sys.argv[1:]
    cmd = a[0] if a else "plan"
    if cmd == "plan":
        rows = plan()
        for x in rows:
            print(f"{'DUE ' if x['due'] else '    '}{x['event']} {x['cycle']} | {x['cluster']:18s} | {x.get('slug') or '-'} | {x['why']}")
        if not rows:
            print("no sale events on file (src/seasonal.json brands): the store check's harvest fills them")
    elif cmd == "add":
        print("added:", ", ".join(add("--commit" in a)) or "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
