#!/usr/bin/env python3.12
"""Leads (learning loop, Barry 2026-12-20): what sold and what drew, ranked, as the input to the week's build orders.

    python3.12 tools/learnloop/leads.py [--day YYYY-MM-DD] [--out <folder>]   # -> growth/learnings/reviews/<folder>/leads.md, leads.json, orders-draft.json

The review decides; this file counts. From growth/learnings/trend.jsonl (28 days) and the page ledger it lists:

- product leads: every product a sale points to. No sale is left out (Barry: a miss costs less than a missed
  opportunity): a sale matched to one product counts 1 for it; a sale several products fit (price?, price+click's
  other candidates) counts for every candidate, split between them; a sale matched to the brand only becomes a brand
  lead. Sales of the last 7 days count double. Confidence is shown, and orders the list, but drops nothing.
- brand leads: every brand with an order, with what could not be tied to a product.
- page leads: pages starting to draw (published in the last 14 days, a shopper visit already) and pages that keep
  drawing (older, 3+ shopper visits in the last 28 days, or a click or sale).
- for each product lead, the shape that worked: the page type with the most shopper visits a page among the pages that
  name it, else its cluster's best type in the ledger, else "numbered" (LEARNINGS L-4). Most orders are a code typed at
  checkout with no click, so the page that caused a sale is usually unknown: the shape is an inference from visits,
  and the file says which of the three it rests on.

orders-draft.json is a starting point for `tools/pageflow/orders.py add --file`: one exploit order per cluster that has
leads. The review edits it (drops, merges, adds the explore orders and the why) before anything is queued.

It also runs codebrands.py (the own-code rule, Barry 2026-12-29), which writes code-brands.md and code-orders-draft.json
into the same folder: sales order the leads, so a code that has not sold yet would otherwise get no pages.
"""
from __future__ import annotations

import collections
import json
import sys

import daily as Y
import data as D
import record as R

sys.path.insert(0, str(D.ROOT / "tools/pageflow"))

SURE = {"subid": 1.0, "price": 1.0, "price~": 0.9, "price+click": 0.8}


def sale_leads(M: list[dict], recent: set, cat: dict) -> tuple[dict, dict]:
    prods, brands = {}, {}

    def bump(d, key, w, s, how, day):
        x = d.setdefault(key, {"weight": 0.0, "orders": 0.0, "commission": 0.0, "how": collections.Counter(), "last": ""})
        x["weight"] += w * (2 if day in recent else 1)
        x["orders"] += w
        x["commission"] += w * s["commission"]
        x["how"][how] += 1
        x["last"] = max(x["last"], day)

    for d in M:
        for s in d["sales"]:
            m, cands = s["method"], [c for c in (s.get("candidates") or []) if c in cat["products"]]
            b = brands.setdefault(s["advertiser"], {"orders": 0, "commission": 0.0, "untied": 0, "last": "", "weight": 0.0})
            b["orders"] += 1
            b["commission"] += s["commission"]
            b["last"] = max(b["last"], d["day"])
            b["weight"] += 2 if d["day"] in recent else 1
            if m in SURE and s.get("product"):
                bump(prods, s["product"], SURE[m], s, m, d["day"])
                for c in [c for c in cands if c != s["product"]][:5] if m == "price+click" else []:
                    bump(prods, c, 0.2 / max(1, len(cands) - 1), s, "price+click (other candidate)", d["day"])
            elif cands:   # several products fit: each is a lead for its share
                for c in cands[:8]:
                    bump(prods, c, 1.0 / min(len(cands), 8), s, "price? (one of %d)" % len(cands), d["day"])
            else:
                b["untied"] += 1
    return prods, brands


def shape_for(slug: str, cat: dict, cells: dict) -> tuple[str, str]:
    led = cat["ledger"]
    by = collections.defaultdict(lambda: [0, 0])
    for pg in cat["pages_of"].get(slug, []):
        p = led.get(pg)
        if p and p.get("kind") != "product":
            by[p["ptype"]][0] += 1
            by[p["ptype"]][1] += p.get("visits", 0) + 3 * p.get("clicks", 0)
    # only shapes the page flow builds can be ordered (numbered, finder, or a shape an earlier order tried); what else drew
    # is shown beside it, as a lead for a shape order
    can = {k: v for k, v in by.items() if k in ("numbered", "finder") or k.startswith("shape:")}
    best = max(((v[1], v[1] / v[0], k) for k, v in can.items() if v[1]), default=None)
    seen = "; ".join(f"{k}: {v[0]} pages, {v[1]} visit points" for k, v in sorted(by.items(), key=lambda kv: -kv[1][1])[:4])
    if best:
        return best[2], f"its own pages ({seen})"
    if any(v[1] for v in by.values()):
        return "numbered", f"its own pages drew only in shapes the flow does not build ({seen}): numbered by the site-wide lesson"
    cl = cat["products"].get(slug, {}).get("cluster")
    cell = max(((c.get("per_page", 0), pt) for pt, c in (cells.get(cl) or {}).items()
                if (pt in ("numbered", "finder") or pt.startswith("shape:")) and c.get("pages", 0) >= 3),
               default=None)
    if cell and cell[0] > 0:
        return cell[1], f"its cluster's best page type ({cell[0]} visits a page)"
    return "numbered", "no visits to go on: the site-wide lesson (LEARNINGS L-4)"


def page_leads(led: dict) -> tuple[list, list]:
    start, steady = [], []
    for slug, p in led.items():
        if p.get("kind") in ("site", "brand codes") or p.get("age") is None:
            continue
        pts = p.get("visits", 0) + 3 * p.get("clicks", 0) + 30 * p.get("sales", 0)
        if p["age"] <= 14 and pts:
            start.append((pts, slug, p))
        elif p["age"] > 14 and (p.get("recent28", 0) >= 3 or p.get("sales") or (p.get("clicks", 0) and p.get("recent28", 0))):
            steady.append((p.get("recent28", 0) + 3 * p.get("clicks", 0) + 30 * p.get("sales", 0), slug, p))
    return sorted(start, key=lambda x: -x[0]), sorted(steady, key=lambda x: -x[0])


def main() -> int:
    today = sys.argv[sys.argv.index("--day") + 1] if "--day" in sys.argv else D.pt_today()
    folder = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else today   # the review's folder name, when it is not the Pacific day
    y = D.day_add(today, -1)
    trend = R.load_trend()
    M = Y.window(trend, y, 28)
    recent = {d["day"] for d in Y.window(trend, y, 7)}
    cat = D.catalog()
    import ledger as LG
    led_doc = LG.build()
    cat["ledger"] = led_doc["pages"]
    cells = LG.scores(led_doc)
    prods, brands = sale_leads(M, recent, cat)
    pclicks = Y.agg(M, "product")
    start, steady = page_leads(cat["ledger"])

    rows = []
    for slug, x in sorted(prods.items(), key=lambda kv: (-kv[1]["weight"], -kv[1]["commission"])):
        p = cat["products"].get(slug, {})
        shape, basis = shape_for(slug, cat, cells)
        rows.append({"product": slug, "name": p.get("name", ""), "brand": p.get("brand", ""), "cluster": p.get("cluster") or "",
                     "weight": round(x["weight"], 2), "orders": round(x["orders"], 2), "commission": round(x["commission"], 2),
                     "how": dict(x["how"]), "last": x["last"], "clicks": pclicks.get(slug, {}).get("clicks", 0),
                     "visitors": pclicks.get(slug, {}).get("visitors", 0), "pages": len(cat["pages_of"].get(slug, [])),
                     "shape": shape, "shape_basis": basis, "in_stock": p.get("in_stock") is not False})
    brow = [{"brand": b, **{k: (round(v, 2) if isinstance(v, float) else v) for k, v in x.items()},
             "clusters": sorted({p.get("cluster") for p in cat["products"].values() if p.get("brand") == b and p.get("cluster")}),
             "records": sum(1 for p in cat["products"].values() if p.get("brand") == b and not p.get("retired"))}
            for b, x in sorted(brands.items(), key=lambda kv: -kv[1]["weight"])]
    prow = lambda lst: [{"page": s, "cluster": p.get("cluster") or "", "ptype": p["ptype"], "published": p.get("published"), "visits": p.get("visits", 0),  # noqa: E731
                         "recent28": p.get("recent28", 0), "clicks": p.get("clicks", 0), "sales": p.get("sales", 0), "line": p.get("line"),
                         "products": p.get("products", [])[:5]} for _, s, p in lst]
    doc = {"day": today, "window": f"{D.day_add(y, -27)}..{y}", "products": rows, "brands": brow, "starting": prow(start[:60]), "steady": prow(steady[:60])}

    # --- a draft exploit order per cluster
    by = collections.defaultdict(list)
    for r in rows:
        if r["cluster"] and r["in_stock"]:
            by[r["cluster"]].append({"product": r["product"], "weight": r["weight"],
                                     "evidence": f"{r['orders']:g} orders (${r['commission']:.0f}) in 28 days, last {r['last']}; matched by "
                                                 + ", ".join(f"{k} x{v}" for k, v in r["how"].items()) + f"; {r['clicks']} clicks"})
    for b in brow:
        if b["untied"]:
            for cl in b["clusters"][:2]:
                by[cl].append({"brand": b["brand"], "weight": float(b["untied"]), "evidence": f"{b['untied']} of {b['orders']} orders in 28 days could not be tied to a product"})
    for r in doc["starting"][:40] + doc["steady"][:40]:
        if r["cluster"] and r["ptype"] not in ("product", "codes", "seasonal"):
            by[r["cluster"]].append({"page": r["page"], "weight": round(0.1 * (r["recent28"] or r["visits"]) + 0.3 * r["clicks"] + 3 * r["sales"], 2),
                                     "evidence": f"{r['ptype']} page published {r['published']}: {r['visits']} visits ({r['recent28']} in 28 days), {r['clicks']} clicks, {r['sales']} sales"})
    shapes = {cl: collections.Counter(r["shape"] for r in rows if r["cluster"] == cl).most_common(1) for cl in by}
    draft = [{"kind": "more", "mode": "exploit", "cluster": cl, "leads": sorted(ls, key=lambda l: -l["weight"])[:12],
              "shape": (shapes[cl][0][0] if shapes[cl] else "numbered"), "why": "<the review writes this: what sold or drew, with the numbers>",
              "hypothesis": ""} for cl, ls in sorted(by.items(), key=lambda kv: -sum(l["weight"] for l in kv[1]))]

    out = D.LEARN / "reviews" / folder
    out.mkdir(parents=True, exist_ok=True)
    (out / "leads.json").write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
    (out / "orders-draft.json").write_text(json.dumps(draft, indent=1, ensure_ascii=False) + "\n")
    L = [f"# Leads {today}", "", f"Window {doc['window']} (28 days; the last 7 count double). Every sale is a lead: one product, each of several "
         "candidates for its share, or the brand. Weight orders the list and drops nothing.", "",
         f"## Product leads ({len(rows)})", "| product | brand | cluster | weight | orders | comm | matched by | clicks | pages | shape that worked | basis |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {r['product']} | {r['brand']} | {r['cluster'] or '(no cluster)'} | {r['weight']} | {r['orders']:g} | ${r['commission']:.0f} | "
          + ", ".join(f"{k} x{v}" for k, v in r["how"].items()) + f" | {r['clicks']} | {r['pages']} | {r['shape']} | {r['shape_basis']}"
          + ("" if r["in_stock"] else " SOLD OUT") + " |" for r in rows]
    L += ["", f"## Brand leads ({len(brow)})", "| brand | orders | comm | not tied to a product | last | records | clusters |", "|---|---|---|---|---|---|---|"]
    L += [f"| {b['brand']} | {b['orders']} | ${b['commission']:.0f} | {b['untied']} | {b['last']} | {b['records']} | {', '.join(b['clusters']) or '(none)'} |" for b in brow]
    for title, key in (("Pages starting to draw (14 days old or less, a shopper already)", "starting"), ("Pages that keep drawing (older than 14 days)", "steady")):
        L += ["", f"## {title}: {len(doc[key])}", "| page | cluster | type | published | visits | last 28 d | clicks | sales |", "|---|---|---|---|---|---|---|---|"]
        L += [f"| [{r['page']}](https://dealectric.com/{r['page']}) | {r['cluster']} | {r['ptype']} | {r['published']} | {r['visits']} | {r['recent28']} | {r['clicks']} | {r['sales']} |"
              for r in doc[key]]
    L += ["", f"## Draft exploit orders: {len(draft)} clusters (orders-draft.json)", ""]
    L += [f"- {d['cluster']}: {len(d['leads'])} leads, total weight {sum(l['weight'] for l in d['leads']):.1f}, shape {d['shape']}; top: "
          + ", ".join(str(l.get("product") or l.get("brand") or l.get("page")) for l in d["leads"][:4]) for d in draft]
    nocl = [r for r in rows if not r["cluster"]]
    if nocl:
        L += ["", "## Product leads in no cluster (a cluster order would let the flow build for them)",
              *[f"- {r['product']} ({r['brand']}, category {cat['products'].get(r['product'], {}).get('category')}): weight {r['weight']}" for r in nocl]]
    (out / "leads.md").write_text("\n".join(L) + "\n")
    import codebrands as CB   # the own-code rule (Barry 2026-12-29): every code brand's pages and coverage order, beside the leads
    crs, cdr = CB.write(cat, today, folder)
    print(f"growth/learnings/reviews/{folder}/code-brands.md: {len(crs)} own-code brands, {sum(1 for r in crs if r['need'])} missing something, {len(cdr)} coverage orders drafted")
    print(f"{(out / 'leads.md').relative_to(D.ROOT)}: {len(rows)} product leads, {len(brow)} brands, {len(doc['starting'])} pages starting, "
          f"{len(doc['steady'])} steady, {len(draft)} draft orders")
    return 0


if __name__ == "__main__":
    sys.exit(main())
