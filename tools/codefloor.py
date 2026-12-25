#!/usr/bin/env python3.12
"""Best-offer rule (Barry, 2026-12-08): a Dealectric code must at least match the best offer a shopper can get today.

Lists every brand whose best Dealectric code (exclusive, or issued "for Dealectric") is beaten by a working, unexpired
public percent code that is store-wide, from any source (published or not). The daily brand inbox runs it and sends
each listed brand a match request (growth/inbox/README.md, step 3), unless the thread shows one already went out in
the last 14 days.

Store-wide (since 2026-12-25; the same idea as `covers` in growth/outreach/2026-11-28-code-asks/facts.py): the public
code has no "slugs", or its slugs cover at least half of the brand's listed products, or at least half of the products
the Dealectric code covers. "slugs" on a public code is mostly where we tested it, not its terms (ESR's MRCH20 carried
all 11 ESR slugs and was never listed).

Two more lists, printed after the beaten one:
    stale   a public code that would beat or tie ours, but whose newest passing cart test is older than 7 days (or
            missing). Re-test it in the cart first; it is never a reason to write to the brand as it stands.
    ties    a freshly tested public code equal to ours. Information for the report only, NOT a match request: the
            rule is "at least match", and a tie matches.

    python3.12 tools/codefloor.py          # one line per beaten brand and the count, then stale and ties
    python3.12 tools/codefloor.py --json   # the beaten list only (as before)
    python3.12 tools/codefloor.py --json-all   # {"beaten": [...], "stale": [...], "ties": [...]}
"""
import collections, datetime, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STALE_DAYS = 7      # a public code's newest passing cart test may be this old and still count


def ours(c):
    return bool(c.get("exclusive")) or "for dealectric" in (c.get("source") or "").lower()


def listed():
    """brand -> the slugs of its listed products (own, not retired)."""
    sys.path.insert(0, str(ROOT / "src"))
    import products
    out = collections.defaultdict(set)
    for p in products.PRODUCTS:
        if p["slug"] not in products.RETIRED and not p.get("track_only"):
            out[p["brand"]].add(p["slug"])
    return out


def storewide(c, brand_slugs, our_slugs):
    """No product list, or one covering at least half of the brand's listed products or of the products ours covers."""
    if not c.get("slugs"):
        return True
    sl = set(c["slugs"])
    return any(base and len(sl & base) * 2 >= len(base) for base in (brand_slugs, our_slugs))


def last_pass(c):
    """Date of the newest cart test in which the code took something off, or None."""
    return max((t["date"] for t in c.get("tests") or [] if (t.get("discount") or 0) > 0 and t.get("date")), default=None)


def floor(today=None):
    today = today or datetime.date.today()
    day = today.isoformat()
    fresh_from = (today - datetime.timedelta(days=STALE_DAYS)).isoformat()
    live = [c for c in json.load(open(ROOT / "src/coupons.json"))["codes"]
            if c.get("result") == "works" and c.get("type") == "percent" and not c.get("retired_at")
            and not c.get("withdrawn_at") and (c.get("expires") or "9999") >= day]
    by = collections.defaultdict(list)
    for c in live:
        by[c["brand"]].append(c)
    prods = listed()
    out = {"beaten": [], "stale": [], "ties": []}
    for b, cs in sorted(by.items()):
        mine = [c for c in cs if ours(c)]
        if not mine:
            continue
        m = max(mine, key=lambda c: c["value"])
        our_slugs = (set(m.get("slugs") or []) & prods[b]) or prods[b]
        public = [c for c in cs if not ours(c) and storewide(c, prods[b], our_slugs)]
        row = lambda p: {"brand": b, "ours": m["code"], "ours_pct": m["value"], "public": p["code"], "public_pct": p["value"],
                         "public_terms": p.get("terms"), "public_source": p.get("source"), "public_min_order": p.get("min_order")}
        more = lambda p: {"public_last_passed": last_pass(p), "public_expires": p.get("expires"), "on_our_pages": bool(p.get("publish"))}
        fresh = [p for p in public if (last_pass(p) or "") >= fresh_from]
        for p in sorted(public, key=lambda c: -c["value"]):
            if p not in fresh and p["value"] >= m["value"]:
                out["stale"].append({**row(p), **more(p)})
        if not fresh:
            continue
        p = max(fresh, key=lambda c: c["value"])
        if p["value"] > m["value"]:
            out["beaten"].append(row(p))
        elif p["value"] == m["value"]:
            twins = [x["code"] for x in fresh if x["value"] == m["value"]]
            out["ties"].append({**row(p), **more(p), "public_equal": twins})
    return out


def beaten():
    return floor()["beaten"]


if __name__ == "__main__":
    doc = floor()
    rows = doc["beaten"]
    if "--json-all" in sys.argv:
        print(json.dumps(doc, indent=1))
    elif "--json" in sys.argv:
        print(json.dumps(rows, indent=1))
    else:
        for r in rows:
            print(f"{r['brand']}: ours {r['ours']} {r['ours_pct']:g}% < {r['public']} {r['public_pct']:g}% "
                  f"({r['public_source']}; {r['public_terms']})")
        print(len(rows), "Dealectric codes below their brand's best public offer")
        print(f"\n## stale, re-test first ({len(doc['stale'])}): a public code that would beat or tie ours, last passed "
              f"more than {STALE_DAYS} days ago. Cart-test it before anything else; not a beat, no mail on it.")
        for r in doc["stale"]:
            print(f"{r['brand']}: {r['public']} {r['public_pct']:g}% vs ours {r['ours']} {r['ours_pct']:g}%, "
                  f"last passed {r['public_last_passed'] or 'never on record'}"
                  f"{'' if r['on_our_pages'] else ', unpublished'} ({r['public_source']})")
        print(f"\n## ties ({len(doc['ties'])}): information only, NOT a match request. The rule is \"at least match\", "
              f"and these match.")
        for r in doc["ties"]:
            print(f"{r['brand']}: ours {r['ours']} {r['ours_pct']:g}% = {', '.join(r['public_equal'])} "
                  f"(last passed {r['public_last_passed']}{', to ' + r['public_expires'] if r['public_expires'] else ''})")
