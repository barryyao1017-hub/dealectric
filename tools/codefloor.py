#!/usr/bin/env python3.12
"""Best-offer rule (Barry, 2026-12-08): a Dealectric code must at least match the best offer a shopper can get today.

Lists every brand whose best Dealectric code (exclusive, or issued "for Dealectric") is beaten by a working, unexpired
public percent code that is not limited to a product list, from any source (published or not). The daily brand inbox
runs it and sends each listed brand a match request (growth/inbox/README.md, step 3), unless the thread shows one
already went out in the last 14 days.

    python3.12 tools/codefloor.py          # one line per beaten brand
    python3.12 tools/codefloor.py --json
"""
import collections, datetime, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def ours(c):
    return bool(c.get("exclusive")) or "for dealectric" in (c.get("source") or "").lower()


def beaten():
    today = datetime.date.today().isoformat()
    live = [c for c in json.load(open(ROOT / "src/coupons.json"))["codes"]
            if c.get("result") == "works" and c.get("type") == "percent" and not c.get("retired_at")
            and not c.get("withdrawn_at") and (c.get("expires") or "9999") >= today]
    by = collections.defaultdict(list)
    for c in live:
        by[c["brand"]].append(c)
    out = []
    for b, cs in sorted(by.items()):
        mine = [c for c in cs if ours(c)]
        public = [c for c in cs if not ours(c) and not c.get("slugs")]
        if not mine or not public:
            continue
        m = max(mine, key=lambda c: c["value"])
        p = max(public, key=lambda c: c["value"])
        if p["value"] > m["value"]:
            out.append({"brand": b, "ours": m["code"], "ours_pct": m["value"], "public": p["code"], "public_pct": p["value"],
                        "public_terms": p.get("terms"), "public_source": p.get("source"), "public_min_order": p.get("min_order")})
    return out


if __name__ == "__main__":
    rows = beaten()
    if "--json" in sys.argv:
        print(json.dumps(rows, indent=1))
    else:
        for r in rows:
            print(f"{r['brand']}: ours {r['ours']} {r['ours_pct']:g}% < {r['public']} {r['public_pct']:g}% "
                  f"({r['public_source']}; {r['public_terms']})")
        print(len(rows), "Dealectric codes below their brand's best public offer")
