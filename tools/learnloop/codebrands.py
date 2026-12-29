#!/usr/bin/env python3.12
"""Own-code brands (learning loop, Barry 2026-12-29): every brand whose Dealectric-only code works gets pages.

    python3.12 tools/learnloop/codebrands.py [--out <folder>]   # -> growth/learnings/reviews/<folder>/code-brands.md, code-orders-draft.json

The standing rule (growth/learnings/README.md "Own-code brands"): an own-name code is what earns (LEARNINGS L-2), but
the leads follow sales, so a brand whose code has not sold yet got no orders (12-29: 13 of 44 code brands had none).
At every review each brand with a working, published exclusive code in src/coupons.json must have:

- its code page live and printing the code (/<brand>-discount-codes, built from the records, so it needs records);
- a `coverage` order, open or done, so the page flow lists what the brand's store sells and builds its lines
  (a brand already at 10+ records and 20+ comparison pages is covered and gets none).

This file counts and drafts; the review queues. code-orders-draft.json holds one coverage order per brand that has
records in a cluster and no coverage order yet. A brand with no records, or with records in no cluster and no
`cluster` order naming it, is listed as such: the inbox's coverage order or a `cluster` order comes first. leads.py runs this at the end of its own run.
"""
from __future__ import annotations

import collections
import json
import re
import sys

import daily as Y
import data as D
import record as R

RETRY_FAILED_DAYS = 28   # a coverage order that failed is tried again after this long


DEEP = (10, 20)           # records, comparison pages: a brand at or past both is covered already and gets no coverage order


def code_slug(brand: str) -> str:
    """The brand's code page as the build names it; the spellings differ for names with & or an apostrophe."""
    forms = [brand.lower().replace(" ", "-"), re.sub(r"[^a-z0-9]+", "-", brand.lower()).strip("-"), re.sub(r"[^a-z0-9]+", "-", brand.lower().replace("'", "")).strip("-"),
             re.sub(r"[^a-z0-9]+", "-", brand.lower().replace("&", "")).strip("-"), re.sub(r"[^a-z0-9]+", "", brand.lower())]
    for f in forms:
        if (D.ROOT / "docs" / f"{f}-discount-codes.html").exists():
            return f"{f}-discount-codes"
    return forms[0] + "-discount-codes"


def rows(cat: dict, today: str) -> list[dict]:
    codes = collections.defaultdict(list)
    for c in json.loads((D.ROOT / "src/coupons.json").read_text())["codes"]:
        if c.get("exclusive") and c.get("publish") and c.get("result") == "works" and not c.get("retired_at") and not c.get("withdrawn_at"):
            codes[c["brand"]].append(c)
    orders = (json.loads((D.ROOT / "growth/pageflow/orders.json").read_text()) or {}).get("orders", [])
    trend = R.load_trend()
    sold = collections.Counter(s["advertiser"] for d in Y.window(trend, D.day_add(today, -1), 28) for s in d["sales"])
    led = cat.get("ledger") or {}
    out = []
    for brand, cs in sorted(codes.items()):
        recs = [p for p in cat["products"].values() if p.get("brand") == brand and not p.get("retired") and not p.get("track_only")]
        clusters = collections.Counter(p["cluster"] for p in recs if p.get("cluster"))
        pages = {pg for p in recs for pg in cat["pages_of"].get(p["slug"], [])}
        comp = {pg for pg in pages if (led.get(pg) or {}).get("kind") not in ("product", "brand codes", "site")} if led else pages
        f = D.ROOT / "docs" / (code_slug(brand) + ".html")
        code_page = f.exists() and any(c["code"].lower() in f.read_text(errors="ignore").lower() for c in cs)
        named = re.compile(r"(?<![a-z0-9])" + re.escape(brand.lower()) + r"(?![a-z0-9])")
        mine = [o for o in orders if o.get("brand") == brand or named.search(json.dumps({k: v for k, v in o.items() if k != "result"}, ensure_ascii=False).lower())
                or any((cat["products"].get(s) or {}).get("brand") == brand for s in (o.get("ours") or []))]
        cov = [o for o in mine if o["kind"] == "coverage" and o.get("brand") == brand]
        has_cov = any(o["status"] != "failed" or D.day_add(o.get("day", today), RETRY_FAILED_DAYS) > today for o in cov)
        need = []
        if not recs:
            need.append("records")
        elif not clusters:
            if not any(o["kind"] == "cluster" and o["status"] != "failed" for o in mine):
                need.append("cluster")
        elif not has_cov and not (len(recs) >= DEEP[0] and len(comp) >= DEEP[1]):
            need.append("coverage")
        if recs and not code_page:
            need.append("code page")
        out.append({"brand": brand, "codes": [c["code"] for c in cs], "off": [f"{c['value']:g}{'%' if c['type'] == 'percent' else ' USD'}" for c in cs],
                    "records": len(recs), "clusters": dict(clusters), "pages": len(pages), "comparison_pages": len(comp), "code_page": code_page,
                    "code_slug": code_slug(brand), "orders_28d": sold.get(brand, 0),
                    "orders": [f"{o['id']} {o['kind']} {o['status']}" for o in mine], "need": need})
    return out


def drafts(rs: list[dict]) -> list[dict]:
    d = []
    for r in rs:
        if "coverage" not in r["need"]:
            continue
        cl = max(r["clusters"], key=r["clusters"].get)
        d.append({"kind": "coverage", "mode": "explore", "cluster": cl, "brand": r["brand"], "hypothesis": "H-18",
                  "why": f"own-code rule (Barry 12-29): {r['brand']} holds a working Dealectric-only code ({', '.join(r['codes'])}, {', '.join(r['off'])}) "
                         f"on {r['records']} records and {r['comparison_pages']} comparison pages, {r['orders_28d']} orders in 28 days, and no coverage order yet.",
                  "brief": f"List the {r['brand']} products its US store sells now that we do not, one record per version a shopper searches by name, "
                           f"and build the lines where one honestly places in the top three. The code {r['codes'][0]} is cart-tested by the store check; "
                           "state the price after it only where the record carries the code.",
                  "data": {"records": r["records"], "comparison_pages": r["comparison_pages"], "orders_28d": r["orders_28d"], "codes": r["codes"]}})
    return d


def write(cat: dict, today: str, folder: str) -> tuple[list, list]:
    rs = rows(cat, today)
    dr = drafts(rs)
    out = D.LEARN / "reviews" / folder
    out.mkdir(parents=True, exist_ok=True)
    (out / "code-orders-draft.json").write_text(json.dumps(dr, indent=1, ensure_ascii=False) + "\n")
    L = [f"# Own-code brands {today}", "",
         f"{len(rs)} brands hold a working, published Dealectric-only code. Rule: each has its code page live and a coverage order "
         f"(README \"Own-code brands\"). Missing something: {sum(1 for r in rs if r['need'])}; coverage orders drafted: {len(dr)} (code-orders-draft.json).", "",
         "| brand | code | off | records | cluster | pages | comparison pages | code page | orders 28 d | page orders | needs |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rs, key=lambda r: (not r["need"], r["brand"].lower())):
        L.append(f"| {r['brand']} | {', '.join(r['codes'])} | {', '.join(r['off'])} | {r['records']} | {', '.join(r['clusters']) or '(none)'} | {r['pages']} | "
                 f"{r['comparison_pages']} | " + (f"[live](https://dealectric.com/{r['code_slug']})" if r["code_page"] else "MISSING")
                 + f" | {r['orders_28d']} | {'; '.join(r['orders']) or 'none'} | {', '.join(r['need']) or 'ok'} |")
    (out / "code-brands.md").write_text("\n".join(L) + "\n")
    return rs, dr


def main() -> int:
    today = D.pt_today()
    folder = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else today
    cat = D.catalog()
    sys.path.insert(0, str(D.ROOT / "tools/pageflow"))
    import ledger as LG
    cat["ledger"] = LG.build()["pages"]
    rs, dr = write(cat, today, folder)
    print(f"growth/learnings/reviews/{folder}/code-brands.md: {len(rs)} own-code brands, {sum(1 for r in rs if r['need'])} missing something, {len(dr)} coverage orders drafted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
