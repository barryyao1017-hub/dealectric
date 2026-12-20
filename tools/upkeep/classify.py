"""Step 2a of the daily upkeep: turn each read into a status: ships now, pre-order (with the date its last item ships),
or sold out, plus the price as read.

Rules decide what they can: a Shopify variant the store marks unavailable is sold out; an Amazon listing that is
"Currently unavailable" is sold out and one "released on <date>" is a pre-order. A page with no pre-order, ship-date or
stock note ships now. Everything else (a page whose notes may belong to this product, a kit part, or another product
on the page; a store that is not Shopify) goes to a model in small batches, which must quote the note it relied on.

Status dict per slug:
    {"status": "now" | "pre" | "sold" | "unknown", "ships_text": "Jan 19" | "late January" | None,
     "ships_date": "2027-01-19" | None, "waiting_item": "the 200 W panel" | None, "price": 549.0 | None,
     "evidence": "<the note quoted>", "how": "rule" | "<model>"}
"""
from __future__ import annotations

import datetime as dt
import json
import re

import llm

NOTE = re.compile(r"pre-?order|expected to (begin )?ship|ships? (from|on|in|by|starting)|ship(ping)? starting|dispatch|"
                  r"coming soon|back ?order|sold ?out|out of stock|notify me|currently unavailable|reserve|"
                  r"will (be )?ship|available (from|on|in)|estimated (ship|deliver)", re.I)
GENERIC = re.compile(r"^(free (ground )?shipping\b.*|shipping( & returns| policy)?|shipping calculated at checkout\.?|"
                     r"\d.?\d? business days delivery.*|swift delivery|delivered in .*days|in stock.*|order now to ship in \d+ business days?)$", re.I)

SCHEMA = {"type": "object", "properties": {"items": {"type": "array", "items": {"type": "object", "properties": {
    "slug": {"type": "string"}, "status": {"type": "string", "enum": ["now", "pre", "sold", "unknown"]},
    "ships_text": {"type": ["string", "null"]}, "ships_date": {"type": ["string", "null"]},
    "waiting_item": {"type": ["string", "null"]}, "price": {"type": ["number", "null"]},
    "evidence": {"type": "string"}}, "required": ["slug", "status", "evidence"]}}}, "required": ["items"]}

PROMPT = """Today is {today}. For each product below, read its store page excerpts and say whether a shopper ordering
the EXACT product named (this variant or bundle) today gets it now, on pre-order, or cannot buy it.

Rules:
- status "sold": the store won't sell it (sold out, out of stock, notify me, unavailable, delisted).
- status "pre": orders are taken but ship later. ships_text: the date in this exact form: a day as "Jan 19" / "Dec 14"
  (three-letter month, no ordinal, no year), or a part of a month as "late January" / "mid-February" / "early
  December"; ships_date: your best ISO estimate (early=5th, mid=15th, late=25th of the month; a date with
  no year is the next one after today). For a bundle, the date is when its LAST item ships (e.g. a station ships now but
  its panel ships Jan 19: status pre, waiting_item "the 200 W panel" — a singular subject for "ships", lower case
  "the ..."). A dispatch date already in the past, with the
  pre-order label still up: status pre, ships_date null, ships_text "date passed, none given".
- status "now": nothing says it ships later. Generic shipping lines (free shipping, "2-5 business days except
  pre-sale", "ships in 1 business day") mean now.
- Pages also print notes for OTHER products (add-ons, other variants, "you may also need", old notices from past
  years). Ignore any note that is not about this product or one of its bundle items. If the page doesn't let you tell,
  status "unknown".
- "store_data_lists_variant_available": true means the store's own product data lists this exact variant as
  purchasable today: it is then "now" or "pre", never "sold". Notes for other variants, other products on the page or
  a comparison table ("Out of stock", "Sold out") do not change that.
- price: the price shown for this exact variant, a number, or null when the excerpt doesn't show it.
- evidence: quote the note you relied on (or "no ship note for this product").

Products:
{items}

Answer with JSON {{"items": [...]}}, one entry per slug, same slugs."""


def _norm(t: str) -> str:
    return re.sub(r"[^a-z0-9+]", "", (t or "").lower())


def amazon_identity(r: dict) -> str | None:
    """Why this Amazon read is not of the record's product, or None. Amazon sends a /dp/ link to a sibling ASIN (another
    colour or bundle, or a different item in the family): the landed ASIN must be the one asked for, and the record's
    model must appear in the landed title (audit 12-04: F2400 -> "Fossibot F2400 pink" from a reseller, Apex 300 -> the
    B300K x2 battery pack, Elite 30 kit -> the station alone)."""
    a = r.get("amazon") or {}
    asked, landed = r.get("asked_asin"), a.get("landed")
    if asked and landed and landed != asked:
        return f"Amazon opened another listing: {landed} ({(a.get('title') or '')[:90]}), not {asked}"
    title = a.get("title") or ""
    ok = r.get("title_ok")   # a title the agent confirmed is this product ("amz_title_ok" in the record: a prefix)
    ok = ok if isinstance(ok, str) else ""   # 12-20: a record carried amz_title_ok True and crashed the judge; only a prefix counts
    if title and not (ok and title.lower().startswith(ok.lower())):
        model = r.get("model") or ""
        toks = model_tokens(model)
        tj = _norm(title)
        whole = _norm(re.sub(r"\(.*?\)", "", model))
        if toks and not (len(whole) >= 4 and whole in tj) and not any(t in tj for t in toks):
            return (f"the landed title names none of {sorted(toks)[:6]}: {title[:110]} (if it is the same product, put "
                    f"\"amz_title_ok\": '<start of that title>' in the record)")
    return None


UNIT = re.compile(r"\d+(\.\d+)?(w|wh|kwh|mah|v|a|ah|gb|tb|mm|cm|in|ft|lb|kg|k|p|hz|l|pack|pk|x|ch|db|nm|gbe)$|ip\d\d|ddr\d|lifepo4|usb\w*")


def model_tokens(text: str) -> set[str]:
    """Model-like tokens of a record's model and name: mixed letters and digits (F2400, DS925+, 100AC, EP40), not
    sizes or ratings (160W, 1300mAh, 2-pack) or bare numbers."""
    text = re.sub(r"\(amazon[^)]*\)", "", text.lower())
    out = set()
    for t in re.findall(r"[a-z0-9+]+", text):
        if re.search(r"\d", t) and re.search(r"[a-z]", t) and len(t) >= 3 and not UNIT.fullmatch(t):
            out.add(t)
    return out


def others_from(a: dict) -> float | None:
    """The lowest new price other sellers offer when Amazon itself has no offer, or None."""
    t = a.get("others") or ""
    if not (a.get("nofeatured") or re.search(r"offers?|from", t, re.I)):
        return None
    m = re.search(r"\$\s?([\d,]+(?:\.\d\d)?)", t)
    return float(m.group(1).replace(",", "")) if m else None


def _rule(r: dict) -> dict | None:
    if r.get("error"):
        return {"status": "unknown", "evidence": r["error"], "how": "rule"}
    if r["kind"] == "amazon":
        a = r.get("amazon") or {}
        price = float(re.sub(r"[^\d.]", "", a["price"])) if a.get("price") and re.search(r"\d", a["price"]) else None
        if a.get("captcha") or not a.get("title"):
            return {"status": "unknown", "evidence": "Amazon page did not load (captcha or no title)", "how": "rule"}
        wrong = amazon_identity(r)
        if wrong:   # audit 12-04: three listings opened another product and their prices were taken as ours for weeks
            return {"status": "unknown", "evidence": wrong, "how": "rule", "identity": wrong}
        av = (a.get("avail") or "")
        m = re.search(r"released on (\w+ \d{1,2}(, \d{4})?)", av, re.I)
        if m:
            try:   # 12-04: an undated record ("no date given") lost Amazon's own release date
                sd = dt.datetime.strptime(m.group(1), "%B %d, %Y").date().isoformat()
            except ValueError:
                sd = None
            return {"status": "pre", "ships_text": m.group(1), "ships_date": sd, "price": price, "evidence": av, "how": "rule",
                    "delivery": a.get("delivery")}
        if re.search(r"currently unavailable|out of stock|unavailable", av, re.I) or not a.get("cart"):
            x = {"status": "sold", "price": price, "evidence": av or "no Add to Cart button", "how": "rule"}
            others = others_from(a)
            if others is not None:   # audit 12-04: "no featured offers" with new units from other sellers is not "sold out"
                x.update(others_from=others, evidence=f"no offer from Amazon itself; other sellers new from ${others:,.2f}")
            elif re.search(r"buying (choices|options)|offers?", a.get("others") or "", re.I):
                # 12-04: "See All Buying Options" with no figure means other sellers still list it; the price is on the
                # offer list, not this page. Never read it as "no other sellers" (DS425+, DS925+, TS-464 lost their
                # figures and the page step wrote "no new units from other sellers" on 14 pages).
                x.update(others_unpriced=True)
            return x
        return {"status": "now", "price": price, "evidence": av or "Add to Cart", "how": "rule", "delivery": a.get("delivery")}
    if r["kind"] == "shopify":
        if r.get("v_avail") is False:
            return {"status": "sold", "price": r.get("v_price"), "evidence": "store marks the variant unavailable", "how": "rule"}
        if "variant" not in r:
            return None   # no product data: let the page decide
        notes = [l for l in r.get("stock_lines", []) if NOTE.search(l) and not GENERIC.match(l.strip())]
        if not notes:
            return {"status": "now", "price": r.get("v_price"), "evidence": "no ship note on the page", "how": "rule"}
    return None


BUY_BTN = re.compile(r"add( selected)? to cart|add to bag|buy (it )?now|pre-?order|checkout", re.I)
NOT_BUY = re.compile(r"sold|out of stock|unavailable|notify", re.I)


def _not_sold_when_listed(r: dict, x: dict) -> dict:
    """A Shopify variant the store's data lists as available is not sold out, whatever stray text the page carries
    (2026-11-29: hidden option labels and other products' "Out of stock" notes were read as sold out). With a buy
    button on the page it ships now; without one the read is left undecided, and the record keeps what it had."""
    if r.get("kind") != "shopify" or r.get("v_avail") is not True or x.get("status") != "sold":
        return x
    buy = [b for b in r.get("btns") or [] if BUY_BTN.search(b) and not NOT_BUY.search(b)]
    return {**x, "status": "now" if buy else "unknown", "ships_text": None, "ships_date": None,
            "evidence": "store data lists this variant as available" + (f" and the page shows '{buy[0]}'" if buy else ", but no buy button was read")
                        + f"; the page text read as sold out was: {str(x.get('evidence'))[:200]}"}


FOREIGN_PRICE = re.compile(r"[£€]\s?\d|\d\s?(GBP|EUR)\b")


def _usd_only(r: dict, x: dict) -> dict:
    """Records hold US-dollar prices. A store that shows this browser another market's prices (2026-11-29: Blackview's
    store answered in pounds, and £375 was written as $375) gives a stock answer but no price."""
    if x.get("price") is not None and FOREIGN_PRICE.search((r.get("buy_area") or "")[:600]):
        return {**x, "price": None, "evidence": f"{x.get('evidence')} (price not taken: the page shows another currency)"}
    return x


def _item_text(r: dict, p: dict) -> str:
    return json.dumps({"slug": r["slug"], "product": p["name"], "variant": r.get("vtitle"), "store_price": r.get("v_price"),
                       "store_data_lists_variant_available": r.get("v_avail"),
                       "buttons": r.get("btns"), "stock_lines": r.get("stock_lines", [])[:40],
                       "text_from_title": (r.get("buy_area") or "")[:2500]}, ensure_ascii=False)


def classify(reads: list[dict], by_slug: dict, batch: int = 10) -> dict:
    out, todo = {}, []
    for r in reads:
        s = _rule(r)
        if s:
            out[r["slug"]] = _usd_only(r, s)
        elif r["slug"] in by_slug:
            todo.append(r)
    today = dt.date.today().isoformat()
    for i in range(0, len(todo), batch):
        chunk = todo[i:i + batch]
        res = llm.ask(PROMPT.format(today=today, items="\n".join(_item_text(r, by_slug[r["slug"]]) for r in chunk)), schema=SCHEMA)
        got = {x["slug"]: x for x in (res.get("items") or [])}
        for r in chunk:
            x = got.get(r["slug"]) or {"status": "unknown", "evidence": res.get("reason") or "no answer for this slug"}
            x["how"] = res.get("_model", "model")
            x = _usd_only(r, _not_sold_when_listed(r, x))
            if x.get("price") is None and r.get("v_price") is not None:
                x["price"] = r["v_price"]
            out[r["slug"]] = x
        print(f"classified {min(i + batch, len(todo))}/{len(todo)} by model", flush=True)
    return out


def ship_line(s: dict) -> str:
    """The status phrase the alternative line and the record's stock caveat use: "sold out", "ships Jan 19",
    "the 200 W panel ships Jan 19", "pre-order, no current ship date"."""
    if s["status"] == "sold":
        return "sold out"
    if s["status"] != "pre":
        return ""
    t = s.get("ships_text")
    if not t or "passed" in t or "none" in t:
        return "pre-order, no current ship date"
    t = re.sub(r",? 20\d\d$", "", t)
    return f"{s['waiting_item']} ships {t}" if s.get("waiting_item") else f"ships {t}"


def far(s: dict, days: int = 14) -> bool:
    """Sold out, or a pre-order shipping more than `days` out (or with no date): the cases that get an alternative."""
    if s["status"] == "sold":
        return True
    if s["status"] != "pre":
        return False
    d = s.get("ships_date")
    if not d:
        return True
    try:
        return dt.date.fromisoformat(d) > dt.date.today() + dt.timedelta(days=days)
    except ValueError:
        return True
