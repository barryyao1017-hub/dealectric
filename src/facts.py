"""Product facts snapshot: every change to a product's price, stock, ship date or code sends the pages that name it to the
page reread, whoever made the change (Barry, 2026-12-03).

Why: until 12-03 only the daily store check queued page rereads (its settle step, for the changes it read itself). A
record changed anywhere else (a session fixing a price by hand, a code going live, a reverted misread) updated the
generated prices but left every hand-written sentence quoting the old figure: the iDock M10's ended $246.49 sale price
stayed in the math on three pages for a day after its record said $289.99.

How:
  - growth/stock/facts.json holds, per product, the facts the pages were last reread against: the price shown (the
    record's, or Amazon's daily read for an Amazon listing), list price, stock, ship date and the code it shows.
  - Every build (src/build.py) compares the records with the snapshot. Each product whose facts differ gets every page
    the page index lists for it added to growth/stock/pending-pages.json (the queue the store check's page step works
    through), and the snapshot moves to the new facts. The first build with no snapshot only writes it.
  - Changes that were already sent to the page step are marked here first, so the build does not queue them twice:
    tools/setfact.py (a change made by hand: edits the record and rereads the pages at once) and the store check's
    page step both call `python3.12 src/facts.py mark <slug> ...`.

Commit growth/stock/facts.json and growth/stock/pending-pages.json with the docs/ they were built with. If a build's
queue is thrown away with its snapshot, the next build finds the same differences and queues them again.

    python3.12 src/facts.py mark SLUG [SLUG ...]   # the snapshot takes these products' current facts (no queueing)
    python3.12 src/facts.py diff [--json]          # what the next build would queue, without writing anything
"""
from __future__ import annotations

import datetime
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP = os.path.join(ROOT, "growth", "stock", "facts.json")
QUEUE = os.path.join(ROOT, "growth", "stock", "pending-pages.json")
INDEX = os.path.join(ROOT, "growth", "stock", "page-index.json")
SOURCES = ("src/gaps.py", "src/compare.py", "src/products.py", "src/focus.py")   # hand-written text the page step edits


def current(products, best_offer, amz_price) -> dict:
    """{slug: facts} as the build shows them right now."""
    out = {}
    for p in products:
        amazon = str(p.get("program", "")).startswith("amazon")
        price = p.get("price")
        if p.get("track_only") and p.get("asin"):   # a rival is shown at Amazon only when Amazon is the cheapest (Barry 12-08)
            import rivalrule
            a = amz_price(p.get("asin"))
            seller = None if "amazon.com/" in str(p.get("url") or "") else p.get("price")
            amazon = bool(a and a[2] is not False and rivalrule.amazon_wins(a[0], seller))
        if amazon:
            a = amz_price(p.get("asin"))
            price = a[0] if a else None
        f = {"amazon": amazon, "price": None if price is None else round(float(price), 2),
             "list_price": p.get("list_price"),
             "in_stock": p.get("in_stock", True) is not False,
             "preorder": p.get("preorder") or None}
        if p.get("track_only"):   # Barry 12-07: a rival nobody sells is not listed; one sold at Amazon is linked there
            f["no_store"] = str(p["no_store"])[:200] if p.get("no_store") else None
            if p.get("not_retail"):
                f["not_retail"] = str(p["not_retail"])[:200]
        if not amazon and p.get("price") is not None and not p.get("track_only"):   # rivals carry no code of ours
            c, s, after, _ = best_offer(p)
            f["code"] = [c["code"], round(float(s or 0), 2)] if c else None
        out[p["slug"]] = f
    return out


def _money(v) -> str:
    return "none" if v is None else f"{float(v):g}"


# Every move counts (DLC-429 step 4, Barry 12-07): pages are typed text, so a figure the build used to refill (an
# Amazon price, a reworded ship note) now stands on the page as written until a reread corrects it. The DLC-411
# threshold (Amazon moves under $10 and 2%, ship notes reworded without a new date) is gone.


def describe(old: dict, new: dict, today: str) -> list[str]:
    """The changes in the page step's words ("price: 246.49 → 289.99", as the store check writes them)."""
    out = []
    p0, p1 = old.get("price"), new.get("price")
    if p0 != p1:
        out.append(f"price: {_money(p0)} → {_money(p1)}")
    if old.get("list_price") != new.get("list_price"):
        out.append(f"list price: {_money(old.get('list_price'))} → {_money(new.get('list_price'))}")
    if old.get("in_stock") != new.get("in_stock"):
        st = lambda v: "in stock" if v else "sold out"
        out.append(f"stock: {st(old.get('in_stock'))} → {st(new.get('in_stock'))}")
    if (old.get("preorder") or None) != (new.get("preorder") or None):
        out.append(f"ship date: {old.get('preorder') or 'ships now'} → {new.get('preorder') or 'ships now'}")
    if (old.get("no_store") or None) != (new.get("no_store") or None):
        if new.get("no_store"):
            out.append(f"no store: nobody sells this rival new in the US now ({new['no_store']}), so the page no longer lists it "
                       "(the build drops its table row); remove it from the short answer, picks, rankings and every other mention, "
                       "and re-pick where it was the pick")
        elif not new.get("not_retail"):
            out.append("back on sale: this rival can be bought again, so its table row is back; it may be named again")
    if new.get("not_retail") and not old.get("not_retail"):
        out.append(f"how it is bought: this rival has no store page to link ({new['not_retail']}); its row stays, without a "
                   "link; the text should say how it is bought (a subscription, a dealer quote, used) and give no store price "
                   "for it that it does not have")
    if new.get("amazon") and not old.get("amazon") and "no_store" in new:
        out.append("where to buy: this rival is now linked at Amazon (the exact item, through our Associates tag), where it "
                   "is the cheapest today, and the page shows Amazon's price; text that gives only another store's price for "
                   "it, or says it is sold only elsewhere, is out of date")
    if old.get("amazon") and not new.get("amazon") and "no_store" not in new:
        out.append("where to buy: this product now links its brand's own store through our program (/go/ link), not Amazon "
                   "(Barry 12-08: a brand we have a program with is never linked at Amazon); text that sends shoppers to "
                   "Amazon for it or quotes Amazon's price as where to buy it is out of date")
    if old.get("amazon") and not new.get("amazon") and "no_store" in new:
        out.append("where to buy: this rival's row now links the seller's own page, which is cheaper than Amazon today (or "
                   "Amazon no longer has it), and shows the seller's price; text that sends shoppers to Amazon for it or "
                   "quotes Amazon's price as where to buy it is out of date")
    c0, c1 = old.get("code"), new.get("code")
    if c0 != c1 and ("code" in old or "code" in new):
        if c0 and not c1:
            out.append(f"discount code: {c0[0]} (${c0[1]:.2f} off) no longer applies to this product ({today}); no code applies "
                       "to it now, so any 'with code' price, saving or code name for it on the page is out of date")
        elif c1 and not c0:
            out.append(f"discount code: {c1[0]} now applies to this product (${c1[1]:.2f} off, ${new['price'] - c1[1]:.2f} after the code)")
        elif c0 and c1 and c0[0] != c1[0]:
            out.append(f"discount code: {c0[0]} no longer applies to this product ({today}); the code it shows now is {c1[0]} (${c1[1]:.2f} off)")
        elif c0 and c1:
            out.append(f"discount code: {c1[0]} now takes ${c1[1]:.2f} off this product (was ${c0[1]:.2f})")
    return out


def _load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


def _write_snap(snap: dict) -> None:
    os.makedirs(os.path.dirname(SNAP), exist_ok=True)
    with open(SNAP, "w", encoding="utf-8") as f:   # one product per line, so two branches' snapshots merge line by line
        f.write("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False, sort_keys=True)}"
                                   for k, v in sorted(snap.items())) + "\n}\n")


def enqueue(changed: dict, index: dict, today: str) -> int:
    """Add every hand-written page the index lists for each changed product to the reread queue. Returns pages added."""
    queue = _load(QUEUE, [])
    by = {(c["source"], c["entry"], c["page"]): c for c in queue}
    added = 0
    for slug, items in changed.items():
        for e in index.get("products", {}).get(slug, []):
            if e["source"] not in SOURCES:
                continue
            entry = slug if e["source"] == "src/focus.py" else e["page"].strip("/").split("/")[-1]
            k = (e["source"], entry, e["page"])
            if k not in by:
                by[k] = {"source": k[0], "entry": k[1], "page": k[2], "changes": {}, "since": today, "tries": 0}
                queue.append(by[k])
                added += 1
            ch = by[k]["changes"].setdefault(slug, [])
            ch.extend(x for x in items if x not in ch)
    with open(QUEUE, "w", encoding="utf-8") as f:
        f.write(json.dumps(queue, indent=1, ensure_ascii=False) + "\n")
    return added


def diff(cur: dict, snap: dict, today: str) -> dict:
    """{slug: [change, ...]} for products already in the snapshot whose facts moved. New and removed products are not
    changes: a new product's pages are written with its facts, and a removed product's pages are retired with it."""
    out = {}
    for slug, f in cur.items():
        if slug in snap and snap[slug] != f:
            ch = describe(snap[slug], f, today)
            if ch:
                out[slug] = ch
    return out


def on_build(products, best_offer, amz_price, index: dict) -> dict:
    """Called by src/build.py after it writes the page index: queue the pages of every product whose facts moved since
    the snapshot, then move the snapshot. Returns {slug: [change, ...]}."""
    today = datetime.date.today().isoformat()
    cur = current(products, best_offer, amz_price)
    snap = _load(SNAP, None)
    if snap is None:
        _write_snap(cur)
        print(f"facts: snapshot started ({len(cur)} products); nothing queued")
        return {}
    changed = diff(cur, snap, today)
    if changed:
        added = enqueue(changed, index, today)
        print(f"facts: {len(changed)} products changed since the last build; their pages joined the reread queue "
              f"({added} new queue entries): {', '.join(sorted(changed)[:12])}{' …' if len(changed) > 12 else ''}")
    _write_snap(cur)
    return changed


def _build_module():
    sys.path.insert(0, os.path.join(ROOT, "src"))
    import build as B
    return B


def mark(slugs: list[str]) -> list[str]:
    """The snapshot takes these products' current facts, so the next build does not queue their pages (the caller has
    already sent them to the page step)."""
    B = _build_module()
    cur = current(B.ALL_PRODUCTS, B.best_offer, B.amz_price)
    snap = _load(SNAP, None)
    if snap is None:   # no snapshot yet: the next build starts it from the records, which already hold these changes
        return []
    done = [s for s in slugs if s in cur]
    for s in done:
        snap[s] = cur[s]
    _write_snap(snap)
    return done


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "mark":
        print(f"facts: marked {len(mark(sys.argv[2:]))} products")
    elif len(sys.argv) >= 2 and sys.argv[1] == "diff":
        B = _build_module()
        d = diff(current(B.ALL_PRODUCTS, B.best_offer, B.amz_price), _load(SNAP, {}), datetime.date.today().isoformat())
        if "--json" in sys.argv:
            print(json.dumps(d, ensure_ascii=False))
            sys.exit(0)
        for s, items in sorted(d.items()):
            print(f"{s}: " + "; ".join(items))
        print(f"{len(d)} products would be queued")
    else:
        print(__doc__)
        sys.exit(2)
