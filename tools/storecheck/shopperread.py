"""Shopper-view store read (Barry, 2026-12-05): read each product's store page the way a shopper sees it, not through
store-specific parsing. Each page is opened in a background tab of the Agent Chrome, pop-ups are cleared the way a
shopper would close them, and a model (Claude Sonnet 5.6) gets two screenshots of the page plus its visible text and
reports what a US shopper ordering this exact item would see: which product it is, the price, list price, automatic
discounts, availability, the store's own shipping words, and on Amazon who sells it.

The model is told which product and variant the record means, never what the record says about price or stock, so it
reads the page instead of confirming the record. Codes are not tested here (cart tests stay in tools/codesweep.py).

v2 (12-05, after the first test): three things a shopper sees that a screenshot of the product page does not show.
- Cart: on Shopify stores the item is added to a fresh cookie-less cart (no code) and the cart line goes to the model,
  so an automatic discount the store takes only in the cart counts (BougeRV, Lofree, Redodo, Rexing, VIVIDSTORM).
- Amazon: the all-offers list is read too, for others_from (lowest NEW offer from a seller other than the featured one).
- US view: region and currency cookies are dropped before each store page, and a Shopify store that still opens in
  another country is switched to the US (store.blackview.hk kept a localization=GB cookie in the Agent Chrome).
The variants list from <product>.js goes to the model as well, so it prices the variant named, not the one selected.

    python3.12 tools/storecheck/shopperread.py sample   <dir> [--n 40] [--seed N]   # pick a test sample (test only)
    python3.12 tools/storecheck/shopperread.py read     <dir> [--tabs 4] [--slugs a,b] [--v1]   # --v1: page only
    python3.12 tools/storecheck/shopperread.py baseline <dir>                     # today's script reader on the same items
    python3.12 tools/storecheck/shopperread.py compare  <dir>                     # after the auditors: fields that disagree

<dir> holds items.json (the products to read), shots/, worker.jsonl, baseline.jsonl and the comparison files.
"""
from __future__ import annotations

import base64
import json
import random
import re
import sys
import threading
import time
import http.cookiejar
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "upkeep"))
sys.path.insert(0, str(ROOT / "src"))
import codesweep as C  # noqa: E402  (Tab: one background CDP tab of the Agent Chrome)
import llm  # noqa: E402  (claude -p on plan usage, token use added up)

MODEL = [("claude-sonnet-5-6", None)]   # Barry 12-05: Sonnet reads (5.6 since 12-22), audited by Fable 5.2
VIEW_W, VIEW_H = 1280, 900
TEXT_CAP = 16000

# A shopper closes cookie banners, newsletter pop-ups and chat bubbles before reading. Hide fixed layers (not sticky
# ones: many stores make the buy-box column sticky, 12-05) that are not the site header, and open dialogs, so the
# screenshot shows the page underneath.
JS_CLEAR = r"""
(() => {
  const vw = innerWidth; let n = 0;
  for (const el of document.querySelectorAll('body *')) {
    const s = getComputedStyle(el);
    if (s.position !== 'fixed') continue;
    const r = el.getBoundingClientRect();
    if (r.top <= 5 && r.height < 170 && r.width > vw * 0.6) continue;   // the site header
    if (r.width * r.height > 0) { el.style.setProperty('display', 'none', 'important'); n++; }
  }
  for (const el of document.querySelectorAll('dialog[open], [role=dialog], [aria-modal=true]')) {
    if (getComputedStyle(el).position === 'fixed' || el.tagName === 'DIALOG') { el.style.setProperty('display','none','important'); n++; }
  }
  document.documentElement.style.overflow = 'auto'; document.body.style.overflow = 'auto';
  return n;
})()
"""

JS_TEXT = r"""JSON.stringify({url: location.href, title: document.title,
  text: (document.body ? document.body.innerText : '').replace(/[ \t]+/g, ' ').replace(/\n\s*\n+/g, '\n')})"""

SCHEMA = {"type": "object", "properties": {
    "page_product": {"type": "string"},
    "identity": {"type": "string", "enum": ["match", "different_variant", "different_product", "not_a_product_page", "blocked", "unclear"]},
    "identity_note": {"type": "string"},
    "price": {"type": ["number", "null"]},
    "price_basis": {"type": "string", "enum": ["buy_box", "cart", "cart_only", "from_banner_only", "not_shown", "other"]},
    "price_evidence": {"type": "string"},
    "list_price": {"type": ["number", "null"]},
    "usd_us_store": {"type": "boolean"},
    "auto_discounts": {"type": "array", "items": {"type": "object", "properties": {
        "label": {"type": "string"}, "amount": {"type": "string"}, "condition": {"type": "string"}}, "required": ["label", "amount"]}},
    "availability": {"type": "string", "enum": ["in_stock", "ships_later", "preorder", "sold_out", "unavailable", "unclear"]},
    "ship_words": {"type": "array", "items": {"type": "string"}},
    "ships_by": {"type": ["string", "null"]},
    "sold_by_amazon": {"type": ["boolean", "null"]},
    "seller": {"type": ["string", "null"]},
    "others_from": {"type": ["number", "null"]},
    "in_box": {"type": ["string", "null"]},
    "confidence": {"type": "string", "enum": ["high", "medium", "low"]},
    "notes": {"type": "string"}},
    "required": ["page_product", "identity", "price", "price_basis", "price_evidence", "list_price", "usd_us_store", "auto_discounts",
                 "availability", "ship_words", "ships_by", "confidence", "notes"]}

PROMPT = """Today is {today}. You are reading one store page the way a US shopper would, for a shopping site that
reports prices and availability. Look at both screenshots (Read these files) and the page's visible text below.

The product we mean: {name}{variant}
Store: {store}
Page opened: {url}
Page landed on: {final_url}  (title: {title})

Screenshots: {shot1} (top of the page) and {shot2} (scrolled down {scroll}px).

Report what this page shows for that exact product (that model, size, bundle or variant), as a shopper ordering it today:
- identity: "match" if the page sells that exact item (with a variant picker, the item is available to select there;
  say in identity_note which variant the page opens on); "different_variant" if only another variant, colour, size or
  bundle is sold here; "different_product" if it is another product; "not_a_product_page" for a home, collection, 404
  or catalog page with no buy box; "blocked" for a captcha or bot wall.
- price: what a US shopper pays for this exact item today before entering any coupon code, in USD: the buy-box or sale
  price for this item (on a variant page, the price of the variant we mean, from the variants list if it is not the
  one selected), including an automatic discount the store applies to every shopper without a code. One that shows
  only in the cart counts: when the cart read below shows a lower final price for this item from an automatic
  discount, that is the price (price_basis "cart"). Not counted: first-order or new-customer offers, member, Prime or
  sign-in prices, quantity tiers, codes printed on the page. If the store shows no price for the item (e.g. Amazon
  "See price in cart"), price null, price_basis "cart_only". If only a "from $X" banner shows, "from_banner_only".
  A crossed-out figure is list_price, not price. price_evidence: the exact words or figure you took the price from
  and where (screenshot 1/2, page text, variants list, cart read); the price must appear in one of them.
- list_price: the crossed-out / compare-at figure shown with this item, else null.
- auto_discounts: every discount the page or cart says applies without a code, with its condition as written
  (including ones that don't count toward price, such as first-order offers, so we can see them).
- availability: in_stock (can order now and it ships now), ships_later (can order now, store says it ships later
  without calling it a pre-order), preorder (store calls it a pre-order or reservation), sold_out (sold out, out of
  stock, notify me, currently unavailable), unavailable (not sold here at all), unclear. For a variant page, the
  availability of the variant we mean.
- ship_words: the store's own words about shipping, dispatch, release or delivery for this item, quoted exactly (for a
  kit, every part's notice, including footnotes). ships_by: the date or window those words give, if any.
- Amazon only: sold_by_amazon (true if Amazon.com itself sells the featured offer, false otherwise), seller (the
  featured offer's seller), others_from (from the all-offers list below: the lowest price of a NEW offer from a seller
  other than the featured offer; used offers don't count; null if there is none).
- usd_us_store: false if the page shows another currency or a non-US store.
- in_box: what the listing says comes in the box, if it says.
Report only what the page shows; where it does not show something, use null. Keep notes short and factual.
{extra}
Visible text of the page (may be cut off):
<<<
{text}
>>>
"""

EXTRA_VARIANTS = """
Variants list from the store's product data (title, price, compare-at price, available), USD:
{rows}
"""
EXTRA_CART = """
Cart read: one unit of variant "{vtitle}" was added to a fresh, empty cart with no code. The cart showed:
{cart}
"""
EXTRA_CART_NONE = """
Cart read: none ({why}). Judge the price from the page.
"""
EXTRA_OFFERS = """
Amazon all-offers list (the "other buying options" panel), as text:
<<<
{offers}
>>>
"""


def records() -> list[dict]:
    from products import PRODUCTS, RETIRED
    return [p for p in PRODUCTS if p["slug"] not in RETIRED]


def target_url(p: dict) -> str:
    if str(p.get("program", "")).startswith("amazon") and p.get("asin"):
        return f"https://www.amazon.com/dp/{p['asin']}"
    u = p.get("url") or ""
    if p.get("cart_variant") and "variant=" not in u:
        u += ("&" if "?" in u else "?") + f"variant={p['cart_variant']}"
    return u


def item(p: dict) -> dict:
    return {"slug": p["slug"], "brand": p.get("brand"), "name": p.get("name"), "variant": p.get("variant") or p.get("cart_variant_name"),
            "url": target_url(p), "amazon": str(p.get("program", "")).startswith("amazon")}


# ------------------------------------------------------------------------------------------------------------ capture

def settle(t, cap: float = 25.0) -> None:
    t0, last = time.time(), -1
    while time.time() - t0 < cap:
        time.sleep(1.5)
        try:
            n = t.eval("document.readyState==='complete' ? (document.body ? document.body.innerText.length : 0) : -1")
        except Exception:
            continue
        if n is not None and n >= 800 and n == last:
            return
        last = n


def shot(t, path: Path, y: int = 0) -> None:
    # A clip below the viewport instead of scrolling: a background tab can stall on scrollTo (12-05, bougerv.com).
    r = t.call("Page.captureScreenshot", format="jpeg", quality=75, fromSurface=True, captureBeyondViewport=True,
               clip={"x": 0, "y": y, "width": VIEW_W, "height": VIEW_H, "scale": 1})
    path.write_bytes(base64.b64decode(r["data"]))


REGION_COOKIE = re.compile(r"^(localization|cart_currency|currency|country|country_code|region|geo\w*|\w*_country)$", re.I)
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/131.0.0.0 Safari/537.36")

JS_SHOPIFY = r"""(async () => {
  if (!window.Shopify) return JSON.stringify({shopify: false});
  const u = new URL(location.href);
  const form = document.querySelector('form[action*="/cart/add"] [name=id]');
  const sel = u.searchParams.get('variant') || (form && form.value) ||
              (window.ShopifyAnalytics && ShopifyAnalytics.meta && ShopifyAnalytics.meta.selectedVariantId) || null;
  return JSON.stringify({shopify: true, country: Shopify.country || null,
    currency: (Shopify.currency && Shopify.currency.active) || null, selected: sel ? String(sel) : null});
})()"""

JS_TO_US = r"""(async () => {
  const b = new URLSearchParams({form_type: 'localization', _method: 'put', country_code: 'US', return_to: location.pathname + location.search});
  const r = await fetch('/localization', {method: 'POST', body: b, redirect: 'follow'}); return r.status;
})()"""


def clear_region(t, url: str) -> None:
    """A shopper in the US gets the US store: drop region and currency cookies a past visit left in the Agent Chrome."""
    try:
        for c in t.call("Network.getCookies", urls=[url]).get("cookies", []):
            if REGION_COOKIE.match(c["name"]):
                t.call("Network.deleteCookies", name=c["name"], url=url)   # the domain form leaves them (12-05)
    except Exception:
        pass


def pick_variant(it: dict, sh: dict) -> dict | None:
    vs = sh.get("variants") or []
    if not vs:
        return None
    q = urllib.parse.parse_qs(urllib.parse.urlsplit(it["url"]).query).get("variant", [None])[0]
    for want in (q, sh.get("selected")):
        v = next((v for v in vs if want and v["id"] == str(want)), None)
        if v:
            return v
    name = (it.get("variant") or "").lower()
    if name:
        v = next((v for v in vs if v["title"].lower() == name), None) or next((v for v in vs if name in v["title"].lower()), None)
        if v:
            return v
    return vs[0]


def shop_read(origin: str, product_path: str, it: dict, selected: str | None) -> dict:
    """A fresh cookie-less session from this Mac (a US shopper with no past visits): the product's variants from
    <product>.js, then one unit of the variant we mean in an empty cart with no code, read back from /cart.js, so an
    automatic discount the store takes only in the cart shows up."""
    jar = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    hd = {"User-Agent": UA, "Accept": "application/json", "Content-Type": "application/json"}

    def go(path, body=None):
        r = op.open(urllib.request.Request(origin + path, data=json.dumps(body).encode() if body else None, headers=hd), timeout=30)
        return json.loads(r.read().decode())

    # The store's primary market can be foreign (store.blackview.hk: GBP); then its US market's subfolder.
    pre = ""
    for cand in ("", "/en-us", "/us", "/en-US"):
        try:
            if go(cand + "/cart.js").get("currency") == "USD":
                pre = cand
                break
        except Exception:
            continue
    else:
        pre = None
    out0 = {"us_prefix": pre}
    prod = go((pre or "") + product_path + ".js")
    vs = [{"id": str(v["id"]), "title": v.get("title"), "price": v["price"] / 100,
           "compare_at": v["compare_at_price"] / 100 if v.get("compare_at_price") else None, "available": v.get("available")}
          for v in prod.get("variants", [])]
    out = out0 | {"variants": vs}
    v = pick_variant(it, {"variants": vs, "selected": selected})
    out["variant"] = v
    if not v or not v["available"]:
        out["cart"] = {"error": "variant not available to add" if v else "no variant data"}
        return out
    go((pre or "") + "/cart/add.js", {"items": [{"id": int(v["id"]), "quantity": 1}]})
    c = go((pre or "") + "/cart.js")
    out["currency"] = c.get("currency")
    ln = next((x for x in c.get("items", []) if str(x.get("variant_id")) == v["id"]), None)
    if not ln:
        out["cart"] = {"error": "item not in cart after add"}
        return out
    out["cart"] = {"currency": c.get("currency"), "line_title": ln.get("title"), "quantity": ln.get("quantity"),
                   "original_unit_price": ln.get("original_price", 0) / 100, "final_unit_price": ln.get("final_price", 0) / 100,
                   "line_discounts": [{"title": x.get("discount_application", {}).get("title"), "amount": x.get("amount", 0) / 100}
                                      for x in ln.get("line_level_discount_allocations") or []],
                   "cart_discounts": [{"title": x.get("title"), "type": x.get("value_type"), "value": x.get("value"),
                                       "amount": x.get("total_allocated_amount", 0) / 100}
                                      for x in c.get("cart_level_discount_applications") or []],
                   "cart_total": c.get("total_price", 0) / 100}
    return out


def amazon_offers(t, asin: str) -> str:
    t.call("Page.navigate", url=f"https://www.amazon.com/dp/{asin}/ref=olp-opf-redir?aod=1")
    t0 = time.time()
    while time.time() - t0 < 20:
        time.sleep(1.5)
        try:
            n = t.eval("(document.querySelector('#aod-offer-list, #aod-pinned-offer') ? 1 : 0) + "
                       "(/captcha|Enter the characters you see/i.test(document.body ? document.body.innerText : '') ? 2 : 0)")
        except Exception:
            continue
        if n:
            break
    time.sleep(2)
    return t.eval("(() => { const b = document.body ? document.body.innerText : '';"
                  " if (/captcha|Enter the characters you see/i.test(b) && !document.querySelector('#aod-container')) return 'BOT CHECK: ' + b.slice(0, 300);"
                  " const el = document.querySelector('#all-offers-display, #aod-container');"
                  " return el ? el.innerText.replace(/[ \\t]+/g, ' ').replace(/\\n\\s*\\n+/g, '\\n') : 'NO OFFERS PANEL'; })()")[:8000]


def capture(t, it: dict, shots: Path, v2: bool = True) -> dict:
    if v2 and not it.get("amazon"):
        clear_region(t, it["url"])
    t.call("Page.navigate", url=it["url"])
    settle(t)
    time.sleep(2)
    sh = {}
    if v2 and not it.get("amazon"):
        try:
            sh = json.loads(t.eval(JS_SHOPIFY))
        except Exception as e:
            sh = {"shopify": False, "error": str(e)}
        if sh.get("shopify") and ((sh.get("country") and sh["country"] != "US") or (sh.get("currency") and sh["currency"] != "USD")):
            try:
                t.eval(JS_TO_US)
                t.call("Page.navigate", url=it["url"])
                settle(t)
                time.sleep(2)
                sh = json.loads(t.eval(JS_SHOPIFY)) | {"switched_to_us": True}
            except Exception as e:
                sh["switch_error"] = str(e)
    t.eval(JS_CLEAR)
    time.sleep(0.8)
    s1, s2 = shots / f"{it['slug']}-1.jpg", shots / f"{it['slug']}-2.jpg"
    scroll = 800
    shot(t, s1, 0)
    shot(t, s2, scroll)
    page = json.loads(t.eval(JS_TEXT))
    cap = {"final_url": page["url"], "title": page["title"], "text": page["text"][:TEXT_CAP], "shot1": str(s1),
           "shot2": str(s2), "scroll": scroll, "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "extra": ""}
    if not v2:
        return cap
    ex = []
    if it.get("amazon"):
        asin = it["url"].rstrip("/").rsplit("/", 1)[-1]
        try:
            offers = amazon_offers(t, asin)
        except Exception as e:
            offers = f"NOT READ ({type(e).__name__})"
        cap["offers"] = offers[:400]
        ex.append(EXTRA_OFFERS.format(offers=offers))
    elif sh.get("shopify"):
        sp = urllib.parse.urlsplit(page["url"])
        m = re.search(r"/products/[^/?#]+", sp.path)
        try:
            sr = shop_read(f"{sp.scheme}://{sp.netloc}", m.group(0) if m else sp.path, it, sh.get("selected"))
        except Exception as e:
            sr = {"error": f"{type(e).__name__}: {str(e)[:120]}"}
        if sr.get("us_prefix") and ((sh.get("country") and sh["country"] != "US") or (sh.get("currency") and sh["currency"] != "USD")):
            try:   # show the model the US market's page, not the foreign one the browser kept
                t.call("Page.navigate", url=f"{sp.scheme}://{sp.netloc}{sr['us_prefix']}{sp.path}?{sp.query}".rstrip("?"))
                settle(t)
                time.sleep(2)
                t.eval(JS_CLEAR)
                time.sleep(0.8)
                shot(t, s1, 0)
                shot(t, s2, scroll)
                page = json.loads(t.eval(JS_TEXT))
                cap.update(final_url=page["url"], title=page["title"], text=page["text"][:TEXT_CAP])
                sh = json.loads(t.eval(JS_SHOPIFY)) | {"us_subfolder": sr["us_prefix"]}
            except Exception as e:
                sh["subfolder_error"] = str(e)
        cur = sr.get("currency") or ("USD" if sr.get("us_prefix") is not None else "the store's default currency")
        vs = sr.get("variants") or []
        if vs:
            ex.append(EXTRA_VARIANTS.replace("USD:", f"read in a fresh US session, {cur}:").format(rows="\n".join(
                f"- {v['title']}: {v['price']:.2f}" + (f" (compare at {v['compare_at']:.2f})" if v['compare_at'] else "")
                + ("" if v["available"] else " [not available]") for v in vs[:40])))
        cr = sr.get("cart") or {"error": sr.get("error", "not read")}
        ex.append(EXTRA_CART.format(vtitle=(sr.get("variant") or {}).get("title"), cart=json.dumps(cr, indent=1))
                  if "error" not in cr else EXTRA_CART_NONE.format(why=cr["error"]))
        if (sh.get("country") and sh["country"] != "US") or (sh.get("currency") and sh["currency"] != "USD"):
            ex.append(f"\nNote: the browser view above stayed in country {sh.get('country')} / {sh.get('currency')}; the variants"
                      " list and cart read come from a fresh US session, so take the US price and availability from them.\n")
        cap["cart"] = {"variant": (sr.get("variant") or {}).get("title"), **cr}
        cap["shopify"] = {k: sh.get(k) for k in ("country", "currency", "selected", "switched_to_us", "switch_error", "us_subfolder")}
    else:
        ex.append(EXTRA_CART_NONE.format(why="not a Shopify store; the cart is not read here"))
    cap["extra"] = "".join(ex)
    return cap


def new_tab():
    t = C.Tab("about:blank")
    t.call("Page.enable")
    t.call("Emulation.setDeviceMetricsOverride", width=VIEW_W, height=VIEW_H, deviceScaleFactor=1, mobile=False)
    return t


def judge(it: dict, cap: dict) -> dict:
    store = urllib.parse.urlsplit(it["url"]).netloc
    prompt = PROMPT.format(today=time.strftime("%Y-%m-%d"), name=it["name"],
                           variant=f" (variant: {it['variant']})" if it.get("variant") else "", store=store, url=it["url"],
                           final_url=cap["final_url"], title=cap["title"], shot1=cap["shot1"], shot2=cap["shot2"],
                           scroll=cap["scroll"], text=cap["text"], extra=cap.get("extra", ""))
    return llm.ask(prompt, models=MODEL, schema=SCHEMA, tools=["Read"], allowed=["Read"], timeout=900)


def cmd_read(d: Path, argv: list[str]) -> int:
    items = json.loads((d / "items.json").read_text())
    if "--slugs" in argv:
        want = set(argv[argv.index("--slugs") + 1].split(","))
        items = [x for x in items if x["slug"] in want]
    tabs = int(argv[argv.index("--tabs") + 1]) if "--tabs" in argv else 4
    v2 = "--v1" not in argv
    tag = "worker-v2" if v2 else "worker"
    out_f = d / f"{tag}.jsonl"
    done = {json.loads(l)["slug"] for l in out_f.open()} if out_f.exists() else set()
    todo = [x for x in items if x["slug"] not in done]
    shots = d / ("shots-v2" if v2 else "shots")
    shots.mkdir(parents=True, exist_ok=True)
    lock = threading.Lock()
    q = list(todo)
    caps: list[tuple[dict, dict]] = []
    pool = ThreadPoolExecutor(max_workers=6)
    futs = []

    def finish(it, cap):
        t0 = time.time()
        r = judge(it, cap) if "error" not in cap else {"status": "error", "reason": cap["error"]}
        row = {"slug": it["slug"], "url": it["url"], **{k: cap.get(k) for k in ("final_url", "title", "read_at", "shot1", "shot2", "cart", "offers", "shopify")},
               "secs_model": round(time.time() - t0), "read": r}
        with lock:
            with out_f.open("a") as f:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(f"{it['slug'][:50]:50} {r.get('identity', r.get('status'))!s:18} {r.get('price')!s:>9} {r.get('availability', r.get('reason', ''))!s:.40}", flush=True)

    def tab_worker():
        t = new_tab()
        try:
            while True:
                with lock:
                    if not q:
                        return
                    it = q.pop(0)
                try:
                    cap = capture(t, it, shots, v2)
                except Exception as e:
                    cap = {"error": f"{type(e).__name__}: {e}"}
                    try:
                        t.close()
                    except Exception:
                        pass
                    t = new_tab()
                futs.append(pool.submit(finish, it, cap))
        finally:
            try:
                t.close()
            except Exception:
                pass

    t_start = time.time()
    ths = [threading.Thread(target=tab_worker, daemon=True) for _ in range(tabs)]
    for th in ths:
        th.start()
        time.sleep(2)
    for th in ths:
        th.join()
    for f in futs:
        f.result()
    print(llm.usage_line())
    print(f"wall time {round(time.time() - t_start)} s")
    (d / f"{tag}-usage.json").write_text(json.dumps(llm.USAGE, indent=1) + "\n")
    return 0


# ------------------------------------------------------------------------------------------------------------ test

def cmd_sample(d: Path, argv: list[str]) -> int:
    n = int(argv[argv.index("--n") + 1]) if "--n" in argv else 40
    rng = random.Random(int(argv[argv.index("--seed") + 1]) if "--seed" in argv else 1205)
    ps = [p for p in records() if target_url(p)]
    amz = [p for p in ps if str(p.get("program", "")).startswith("amazon")]
    store = [p for p in ps if p not in amz]
    rng.shuffle(amz)
    rng.shuffle(store)
    pick, seen = [], set()
    want_amz = round(n * 0.35)
    for pool, k in ((amz, want_amz), (store, n - want_amz)):
        got = 0
        for p in pool:
            if got >= k:
                break
            key = (p.get("brand"), pool is amz)
            if key in seen:
                continue
            seen.add(key)
            pick.append(p)
            got += 1
    d.mkdir(parents=True, exist_ok=True)
    (d / "items.json").write_text(json.dumps([item(p) for p in pick], indent=1, ensure_ascii=False) + "\n")
    print(f"{len(pick)} items ({sum(1 for p in pick if p in amz)} Amazon) -> {d / 'items.json'}")
    return 0


def cmd_baseline(d: Path, argv: list[str]) -> int:
    """The current system on the same items, read now: tools/upkeep/read.py, then classify (rules + model)."""
    import read as R
    import classify as K
    items = json.loads((d / "items.json").read_text())
    by = {p["slug"]: p for p in records()}
    ps = [by[x["slug"]] for x in items]
    raw = d / "baseline-raw.jsonl"
    R.read_all(ps, raw, tabs=3)
    reads = [json.loads(l) for l in raw.open() if l.strip()]
    st = K.classify(reads, by)
    with (d / "baseline.jsonl").open("w") as f:
        for r in reads:
            s = st.get(r["slug"], {})
            a = r.get("amazon") or {}
            f.write(json.dumps({"slug": r["slug"], "read_at": r.get("read_at"), "status": s, "amazon": a,
                                "v_price": r.get("v_price"), "v_compare": r.get("v_compare"), "page_title": r.get("page_title"),
                                "final_url": r.get("final_url"), "variant_how": r.get("variant_how")}, ensure_ascii=False) + "\n")
    print(llm.usage_line())
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[0] not in ("sample", "read", "baseline"):
        print(__doc__)
        return 2
    d = Path(argv[1]).resolve()   # shot paths go to a model run in another folder: absolute
    return {"sample": cmd_sample, "read": cmd_read, "baseline": cmd_baseline}[argv[0]](d, argv[2:])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
