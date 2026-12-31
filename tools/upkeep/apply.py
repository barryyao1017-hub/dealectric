"""Step 2b of the daily upkeep: write each status into its product record (src/products.py) and Amazon's reads into
src/amazon_prices.json. Structured fields only: in_stock, preorder, price, list_price (when the record keeps one),
verified, and the one managed caveat "Checked <date> on <store>: <status>." The record's prose (summary, fit, other
caveats) is reread and corrected by the page step (pages.py), like every other page that mentions the product.

Returns the list of changes: [{"slug", "field", "old", "new"}].
"""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PRODUCTS_PY = ROOT / "src" / "products.py"
AMAZON = ROOT / "src" / "amazon_prices.json"
MANAGED = re.compile(r"^Checked 20\d\d-\d\d-\d\d on ")
# The same caveat as a Python string literal inside a record's text, with the ", " that joins it to its neighbour.
MANAGED_LIT = re.compile(r"""(?:,\s*)?(?P<q>['"])Checked 20\d\d-\d\d-\d\d on (?:(?!(?P=q))[^\\]|\\.)*(?P=q)""")


def record_span(txt: str, slug: str) -> tuple[int, int]:
    m = re.search(r'\{"slug": [\'"]%s[\'"]' % re.escape(slug), txt)
    if not m:
        raise KeyError(slug)
    end = txt.find('\n{"slug"', m.start())
    return m.start(), (end if end > 0 else txt.rfind("\n]"))


def preorder_text(s: dict) -> str | None:
    if s["status"] != "pre":
        return None
    t, d = s.get("ships_text") or "", s.get("ships_date")
    if not d and re.search(r"\bafter (?:the |your |an )?(?:order|payment|full payment|purchase)", t, re.I):
        return re.sub(r"^approximately\b", "about", t.strip(), flags=re.I)   # the store's own wait, with no date made up from it
    if not d:
        return "an unannounced date; the store's dispatch date has passed" if "passed" in t else "no date given"
    day = dt.date.fromisoformat(d)
    base = f"{t} {day.year}" if re.match(r"(early|mid|late)", t, re.I) else f"{day:%b} {day.day}, {day.year}"
    base = base.replace("mid ", "mid-")
    return f"{base} ({s['waiting_item'].removeprefix('the ')})" if s.get("waiting_item") else base


def store_name(p: dict) -> str:
    if str(p.get("program", "")).startswith("amazon"):
        return "Amazon"
    b = p["brand"]
    return f"{b}' US store" if b.endswith("s") else f"{b}'s US store"


def caveat(p: dict, s: dict, today: str) -> str:
    import classify
    if s["status"] == "sold":
        body = "sold out."
    elif s["status"] == "pre":
        body = f"pre-order; the page says {classify.ship_line(s)}." if classify.ship_line(s).startswith(("ships", "the ")) else f"{classify.ship_line(s)}."
    else:
        body = "ships now (no pre-order label or ship date on the page)."
    return f"Checked {today} on {store_name(p)}: {body}"


def _set(block: str, key: str, val) -> str:
    pat = re.compile(r'"%s": (\'(?:[^\'\\]|\\.)*\'|"(?:[^"\\]|\\.)*"|[-\d.]+|True|False|None)' % key)
    if val is None:
        return re.sub(r',\s*"%s": (\'(?:[^\'\\]|\\.)*\'|"(?:[^"\\]|\\.)*"|[-\d.]+|True|False|None)' % key, "", block, count=1)
    if pat.search(block):
        return pat.sub(lambda m: f'"{key}": {val!r}', block, count=1)
    if re.search(r"'%s': " % key, block) or ("'price': " in block and '"price": ' not in block):
        # 12-07: records written with single-quoted keys ('price': ...) matched nothing here, so every change to them
        # was reported but never written. Refuse instead of returning the block unchanged.
        raise ValueError(f"record uses single-quoted keys; _set cannot write {key!r}: {block[:80]}")
    return re.sub(r'("price": (?:[-\d.]+|None))', lambda m: m.group(1) + f', "{key}": {val!r}', block, count=1)


DEAL = re.compile(r',?\s*"deal": \{[^{}]*\}')


def _set_deal(block: str, val: dict | None) -> str:
    """Set or drop the record's "deal" dict (_set handles only plain values)."""
    if val is None:
        return DEAL.sub("", block, count=1)
    lit = f'"deal": {val!r}'
    if DEAL.search(block):
        return DEAL.sub(lambda m: (", " if m.group(0).startswith(",") else "") + lit, block, count=1)
    return re.sub(r'("in_stock": (?:True|False|None))', lambda m: m.group(1) + ", " + lit, block, count=1) if '"in_stock"' in block \
        else re.sub(r'(\{"slug": [\'"][^\'"]+[\'"])', lambda m: m.group(1) + ", " + lit, block, count=1)


def auto_deal(p: dict, s: dict, today: str) -> tuple[dict | None, str | None, str | None] | None:
    """The store's automatic cart discount as the agent reader saw it (status "auto", agentread.py) against the record's
    deal: (new deal or None, old text, new text), or None for no change. A live sale-price deal ("regular") is the
    store's own sale and is left alone; only an automatic-total deal ("auto_total") is written or dropped."""
    if "auto" not in s or str(p.get("program", "")).startswith("amazon") or s.get("status") == "sold":
        return None
    d = p.get("deal") or None
    live = d if d and not (d.get("ends") and d["ends"] < today) else None
    a = s["auto"]
    if live and live.get("regular") is not None:
        return None
    if a is None:
        if live and live.get("auto_total") is not None:
            return None, f"{live.get('name')}: {live['auto_total']}", "no automatic discount in the cart"
        return None
    if live and live.get("auto_total") is not None and abs(float(live["auto_total"]) - float(a["total"])) < 0.01:
        return None
    new = {"name": a["label"], "auto_total": a["total"], "seen": today}
    if a.get("first_order"):
        new["first_order"] = True
    old = f"{live.get('name')}: {live.get('auto_total')}" if live else "none"
    return new, old, f"{a['label']}: {a['total']}"


# The daily sweep's tools/amzprice.py refreshes src/amazon_prices.json every morning (Amazon's price is shown with the
# date it was read), so by the time the upkeep runs that file already holds today's price and a change would never reach
# the pages' prose. The upkeep compares instead with the price it last saw itself, kept here.
AMAZON_SEEN = Path(__file__).resolve().parents[2] / "growth" / "stock" / "amazon-seen.json"

def apply(products: list[dict], statuses: dict, reads: dict, today: str | None = None) -> list[dict]:
    today = today or dt.date.today().isoformat()
    txt = PRODUCTS_PY.read_text()
    amz = json.loads(AMAZON.read_text())
    seen = json.loads(AMAZON_SEEN.read_text()) if AMAZON_SEEN.exists() else {}
    changes = []
    done = set()
    for p in products:
        s = statuses.get(p["slug"])
        if not s or s["status"] == "unknown" or p["slug"] in done:
            continue   # one write per slug: statuses holds one status per slug, and record_span finds the first record
        done.add(p["slug"])
        a, b = record_span(txt, p["slug"])
        block = new = txt[a:b]
        was_in, was_pre, was_price = p.get("in_stock", True), p.get("preorder"), p.get("price")
        now_in = s["status"] != "sold"
        now_pre = preorder_text(s)
        if was_in != now_in:
            new = _set(new, "in_stock", None if now_in else False)
            changes.append({"slug": p["slug"], "field": "stock", "old": "in stock" if was_in else "sold out", "new": "in stock" if now_in else "sold out"})
        if (was_pre or None) != (now_pre or None):
            new = _set(new, "preorder", now_pre)
            date_of = lambda t: re.sub(r"\s*\(.*\)$", "", t or "")
            if date_of(was_pre) != date_of(now_pre):   # the same date reworded ("(power station)") is no change for the pages
                changes.append({"slug": p["slug"], "field": "ship date", "old": was_pre or "ships now", "new": now_pre or "ships now"})
        if str(p.get("program", "")).startswith("amazon"):   # audit 12-04: no offer from Amazon itself is not "sold out"
            others = s.get("others_from") if not now_in else None
            if others is None and not now_in and s.get("others_unpriced"):
                others = p.get("amz_others_from")   # offers listed without a figure: keep the last read (classify)
            if (p.get("amz_others_from") or None) != (others or None):
                new = _set(new, "amz_others_from", others)
                new = _set(new, "amz_others_date", today if others else None)
                changes.append({"slug": p["slug"], "field": "other sellers", "old": p.get("amz_others_from"), "new": others})
        price = s.get("price")
        if str(p.get("program", "")).startswith("amazon"):
            if p.get("asin") and price is not None:
                old = seen[p["asin"]] if p["asin"] in seen else (amz["asins"].get(p["asin"]) or {}).get("price")
                seen[p["asin"]] = price
                amz["asins"][p["asin"]] = {"at": reads.get(p["slug"], {}).get("read_at", today + "T00:00:00Z"), "in_stock": now_in, "price": price}
                if old != price:
                    changes.append({"slug": p["slug"], "field": "price", "old": old, "new": price})
        elif price is not None and was_price is not None and abs(float(price) - float(was_price)) >= 0.01:
            new = _set(new, "price", float(price))
            changes.append({"slug": p["slug"], "field": "price", "old": was_price, "new": float(price)})
            r = reads.get(p["slug"], {})
            if "list_price" in p and "list_price" not in s:
                cmp_ = r.get("v_compare")
                new = _set(new, "list_price", cmp_ if cmp_ and cmp_ > float(price) else None)
        if "list_price" in s and "list_price" in p and not str(p.get("program", "")).startswith("amazon") \
                and (p.get("list_price") or None) != (s["list_price"] or None):   # the agent reader's crossed-out figure
            # keep the key (None, not dropped), so a crossed-out price that comes back is written again
            new = re.sub(r'"list_price": (?:[-\d.]+|None)', f'"list_price": {s["list_price"]!r}', new, count=1)
            changes.append({"slug": p["slug"], "field": "list price", "old": p.get("list_price"), "new": s["list_price"]})
        ad = auto_deal(p, s, today)
        if ad:
            new = _set_deal(new, ad[0])
            changes.append({"slug": p["slug"], "field": "automatic discount", "old": ad[1], "new": ad[2]})
        if price is not None or s["status"] == "sold":
            # 12-23: 25 records had no "verified" key, so this wrote nothing and their pages kept November dates
            if re.search(r'"verified": [\'"][\d-]+[\'"]', new):
                new = re.sub(r'"verified": [\'"][\d-]+[\'"]', f'"verified": {today!r}', new, count=1)
            elif '"price": ' in new:
                new = _set(new, "verified", today)
        # the managed caveat: exactly one per record, first in the list. Read what the record's text holds (not the
        # parsed p, which can lag the text), drop every earlier copy and put today's first, so a second call on the same
        # record (a rerun, or a duplicate slug before build.py refused them) replaces rather than appends.
        cav = caveat(p, s, today)
        k = new.find('"caveats": [')
        if k >= 0 and (MANAGED_LIT.search(new, k) or s["status"] != "now" or was_pre or not was_in):
            tail = MANAGED_LIT.sub("", new[k:])                     # only inside the caveats list (the record's last field)
            tail = re.sub(r'^"caveats": \[\s*,\s*', '"caveats": [', tail)
            empty = re.match(r'"caveats": \[\s*\]', tail)
            new = new[:k] + '"caveats": [' + repr(cav) + ("" if empty else ", ") + tail[len('"caveats": ['):].lstrip()
        if new != block:
            txt = txt[:a] + new + txt[b:]
    PRODUCTS_PY.write_text(txt)
    AMAZON.write_text(json.dumps(amz, indent=1, sort_keys=True) + "\n")
    AMAZON_SEEN.write_text(json.dumps(seen, indent=1, sort_keys=True) + "\n")
    return changes
