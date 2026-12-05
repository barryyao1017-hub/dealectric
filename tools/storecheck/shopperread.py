"""Shopper-view store read (Barry, 2026-12-05): read each product's store page the way a shopper sees it, not through
store-specific parsing. Each page is opened in a background tab of the Agent Chrome, pop-ups are cleared the way a
shopper would close them, and a model (Claude Sonnet 5.5) gets two screenshots of the page plus its visible text and
reports what a US shopper ordering this exact item would see: which product it is, the price, list price, automatic
discounts, availability, the store's own shipping words, and on Amazon who sells it.

The model is told which product and variant the record means, never what the record says about price or stock, so it
reads the page instead of confirming the record. Codes are not tested here (cart tests stay in tools/codesweep.py).

    python3.12 tools/storecheck/shopperread.py sample   <dir> [--n 40] [--seed N]   # pick a test sample (test only)
    python3.12 tools/storecheck/shopperread.py read     <dir> [--tabs 4] [--slugs a,b]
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
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "upkeep"))
sys.path.insert(0, str(ROOT / "src"))
import codesweep as C  # noqa: E402  (Tab: one background CDP tab of the Agent Chrome)
import llm  # noqa: E402  (claude -p on plan usage, token use added up)

MODEL = [("claude-sonnet-5-5", None)]   # Barry 12-05: Sonnet 5.5 reads, audited by Fable 5.2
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
    "price_basis": {"type": "string", "enum": ["buy_box", "cart_only", "from_banner_only", "not_shown", "other"]},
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
    "required": ["page_product", "identity", "price", "price_basis", "list_price", "usd_us_store", "auto_discounts",
                 "availability", "ship_words", "ships_by", "confidence", "notes"]}

PROMPT = """Today is {today}. You are reading one store page the way a US shopper would, for a shopping site that
reports prices and availability. Look at both screenshots (Read these files) and the page's visible text below.

The product we mean: {name}{variant}
Store: {store}
Page opened: {url}
Page landed on: {final_url}  (title: {title})

Screenshots: {shot1} (top of the page) and {shot2} (scrolled down {scroll}px).

Report what this page shows for that exact product (that model, size, bundle or variant), as a shopper ordering it today:
- identity: "match" if the page sells that exact item (for a page with a variant picker, the variant shown as selected
  must be the one we mean); "different_variant" if it is the same product in another variant, colour, size or bundle;
  "different_product" if it is another product; "not_a_product_page" for a home, collection, 404 or search page;
  "blocked" for a captcha or bot wall. Say in identity_note what the page actually sells and which variant is selected.
- price: what the shopper pays for this item before any coupon code, in USD: the buy-box price, a sale price shown for
  it, the price after an automatic discount the store applies to everyone. If the page says the price shows only in
  the cart, price_basis "cart_only" and price null. If only a "from $X" banner shows, "from_banner_only". A crossed-out
  figure is list_price, not price.
- auto_discounts: every discount the page says applies without a code (sale banners naming this product or the whole
  store, "extra X% off at checkout", first-order offers, spend thresholds, gifts), with its condition as written.
- availability: in_stock (can order now and it ships now), ships_later (can order now, store says it ships later
  without calling it a pre-order), preorder (store calls it a pre-order or reservation), sold_out (sold out, out of
  stock, notify me, currently unavailable), unavailable (not sold here at all), unclear.
- ship_words: the store's own words about shipping, dispatch, release or delivery for this item, quoted exactly (for a
  kit, every part's notice, including footnotes). ships_by: the date or window those words give, if any.
- Amazon only: sold_by_amazon (true if Amazon.com sells and ships it, false if another seller or no featured offer),
  seller (the buy box seller), others_from (the lowest "new from" figure in other buying options, if shown).
- usd_us_store: false if the page shows another currency or a non-US store.
- in_box: what the listing says comes in the box, if it says.
Report only what the page shows; where the page does not show something, use null. Keep notes short and factual.

Visible text of the page (may be cut off):
<<<
{text}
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


def capture(t, it: dict, shots: Path) -> dict:
    t.call("Page.navigate", url=it["url"])
    settle(t)
    time.sleep(2)
    t.eval(JS_CLEAR)
    time.sleep(0.8)
    s1, s2 = shots / f"{it['slug']}-1.jpg", shots / f"{it['slug']}-2.jpg"
    scroll = 800
    shot(t, s1, 0)
    shot(t, s2, scroll)
    page = json.loads(t.eval(JS_TEXT))
    return {"final_url": page["url"], "title": page["title"], "text": page["text"][:TEXT_CAP], "shot1": str(s1),
            "shot2": str(s2), "scroll": scroll, "read_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}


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
                           scroll=cap["scroll"], text=cap["text"])
    return llm.ask(prompt, models=MODEL, schema=SCHEMA, tools=["Read"], allowed=["Read"], timeout=900)


def cmd_read(d: Path, argv: list[str]) -> int:
    items = json.loads((d / "items.json").read_text())
    if "--slugs" in argv:
        want = set(argv[argv.index("--slugs") + 1].split(","))
        items = [x for x in items if x["slug"] in want]
    tabs = int(argv[argv.index("--tabs") + 1]) if "--tabs" in argv else 4
    out_f = d / "worker.jsonl"
    done = {json.loads(l)["slug"] for l in out_f.open()} if out_f.exists() else set()
    todo = [x for x in items if x["slug"] not in done]
    shots = d / "shots"
    shots.mkdir(parents=True, exist_ok=True)
    lock = threading.Lock()
    q = list(todo)
    caps: list[tuple[dict, dict]] = []
    pool = ThreadPoolExecutor(max_workers=6)
    futs = []

    def finish(it, cap):
        t0 = time.time()
        r = judge(it, cap) if "error" not in cap else {"status": "error", "reason": cap["error"]}
        row = {"slug": it["slug"], "url": it["url"], **{k: cap.get(k) for k in ("final_url", "title", "read_at", "shot1", "shot2")},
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
                    cap = capture(t, it, shots)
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

    ths = [threading.Thread(target=tab_worker, daemon=True) for _ in range(tabs)]
    for th in ths:
        th.start()
        time.sleep(2)
    for th in ths:
        th.join()
    for f in futs:
        f.result()
    print(llm.usage_line())
    (d / "worker-usage.json").write_text(json.dumps(llm.USAGE, indent=1) + "\n")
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
