#!/usr/bin/env python3.12
"""Daily cart check of every published discount code, through the agent's Chrome.

For each code the site publishes (src/coupons.json: publish true, result works, not expired) and every catalog
product it applies to, the script opens the brand's own Shopify store in a tab of the agent's Chrome (DevTools
protocol on localhost:9222, the same browser growth/evals/ui.py drives) and, from the page's own context, puts one
unit (or the code's minimum quantity) in a fresh cart, applies the code and reads the cart back. The store's answer,
accepted with the amount it took off or rejected, is appended to growth/codes/<date>-checks.jsonl in the shape
tools/codecheck.py writes, then folded into src/coupons.json (tools/codes_merge.py). Then tools/linkcheck.py checks that
every product URL still lands on its product and that /go/<slug> still redirects to the link map's deep link (DLC-35; its
own process, see check_links(): a failure there is logged and never stops the sweep). The site is rebuilt, and the
result is committed, pushed and, when the Worker's link map changed, deployed. Before the rebuild, tools/amzprice.py
re-reads the Amazon prices the pages show (src/amazon_prices.json).

Rules: a made-up control code must be rejected by each store or that store's checks are discarded; a code that fails
on every product in one sweep keeps its last passing date and gets a strike; two strikes in a row retire it
(result rejected, so it leaves every page and offers.json); a 429 or a network error is never a rejection, and a code
with any unanswered check gets no strike that day; a product the store cannot put in the cart (sold out) is
inconclusive. Pacing is per store, with backoff on 429 (see GAP_PER_STORE); the store deadline counts awake time, so
the Mac sleeping through a run does not use it up (see RUN_WALL_MAX). No order is ever placed and no personal data
entered.

    python3.12 tools/codesweep.py                 # check, merge, rebuild, commit, push, deploy if needed
    python3.12 tools/codesweep.py --dry-run       # list the checks
    python3.12 tools/codesweep.py --no-push       # check, merge, rebuild; leave the commit to you

Scheduled daily by ~/Library/LaunchAgents/com.jiayiyao.dealectric.codesweep.plist via tools/codesweep.sh.
"""
from __future__ import annotations

import argparse
import datetime as dt
import email.utils
import json
import math
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from urllib.parse import unquote, urlsplit

import websocket  # websocket-client (python3.12 -m pip install --user websocket-client)

sys.path.insert(0, str(Path(__file__).resolve().parent))
import usproxy  # noqa: E402  (US exit while the Mac is abroad: plain-HTTP store calls go through the relay when it is on)
usproxy.apply()
import codecheck  # noqa: E402  (plain-HTTP cart check, the fallback when a store's tab leaves its cart origin)

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from products import PRODUCTS, VERIFIED  # noqa: E402
import codes_merge  # noqa: E402

CDP = "http://localhost:9222"
COUPONS = ROOT / "src" / "coupons.json"
LOG_DIR = ROOT / "growth" / "codes"
CONTROL = "ZZNOTACODE7Q"
# Pacing (DLC-48). Shopify answers 429 to a burst from one client, and some stores (ALLPOWERS, BLUETTI, ESR) stay
# limited for many minutes: on 2026-10-22 and -23 only 6-9 of 32 checks got an answer at 14 s between a store's calls
# with one or three short requeues. Now: a slower base gap, and after a 429 the store cools down (the store's
# Retry-After when it sends one, else an exponential backoff) and its gap widens for the rest of the run. A check is
# tried up to MAX_TRIES times; a store that is still limited STORE_DEADLINE after the sweep started gives up its
# remaining checks. Unanswered checks are never rejections (see merge()).
GAP_PER_STORE = 30.0      # seconds between two checks on the same store
STORE_GAP = {"iallpowers.com": 90.0,   # ALLPOWERS stays limited for minutes after a burst
             "us.soundcore.com": 60.0}  # Soundcore's 429 says Retry-After 60; four calls a check, so one check a minute
GAP_MAX = 300.0           # a store's gap widens x1.5 after each 429, up to this
BACKOFF_BASE = 180.0      # cool-down after a store's first 429 in a row; doubles with each further 429 in a row
BACKOFF_MAX = 1200.0
MAX_TRIES = 6             # attempts per check before it is logged as unanswered
STORE_DEADLINE = 3 * 3600  # seconds of awake time after the sweep starts; a store still rate-limiting then gives up its checks
REQ_PAUSE_MS = 600        # between the few cart calls inside one check
# Sleep (DLC-48, 2026-10-24 and -26). With the lid closed on battery the Mac sleeps through the run whatever caffeinate
# asks (pmset log: "Clamshell Sleep" at 02:08 on 10-26, then DarkWakes of 2-30 s every ~16 min until the lid opened at
# 11:12). The sweep only ran inside those slices, so every log line of the 10-26 run sits on a DarkWake, the 3 h
# deadline (then wall-clock) ran out with 1 of 47 checks answered, and a fetch cut by the sleep came back "Failed to
# fetch". The deadline now counts awake time (time.monotonic stops while the Mac sleeps; cool-downs stay on the clock,
# since a store's limit expires in real time), RUN_WALL_MAX caps the run by the clock, and a check whose call spanned a
# sleep and failed on the network is retried without using up a try. Code cannot keep a closed laptop awake.
RUN_WALL_MAX = 12 * 3600  # by the clock: past this the remaining checks are left unanswered, however long the Mac slept
SLEEP_GAP = 60.0          # clock time running ahead of awake time by more than this means the Mac slept
# Bounds: no single call may hold the run. Every DevTools command waits at most CDP_TIMEOUT for its reply (EVAL_TIMEOUT
# for the in-page check, whose fetches each abort after FETCH_TIMEOUT_MS), and the publish step's commands time out too.
CDP_TIMEOUT = 30.0
EVAL_TIMEOUT = 150.0      # six fetches of at most FETCH_TIMEOUT_MS each, plus the pauses between them
FETCH_TIMEOUT_MS = 20000
PLAIN_HEAD_START = 15 * 60  # awake seconds the plain-HTTP stores run alone at the start, before any store tab opens
# Where a brand's cart lives when it is not the host in products.py (Soundcore's US cart is us.soundcore.com).
CART_HOST = {"www.soundcore.com": "us.soundcore.com"}
# Cart hosts checked over plain HTTP (tools/codecheck.py) instead of a browser tab: a browser tab opened on
# us.soundcore.com is sent on to www.soundcore.com, a non-Shopify front end whose /products/<handle>.js is its 404
# page, so every in-tab lookup (the control code too) read "product 404" and the whole store was discarded on 10-22
# and 10-23. The handles themselves are right (us.soundcore.com/products/<handle>.js is a 200 for all seven).
# "Plain HTTP" means Python's urllib over https; http:// only 301s to https (Cloudflare in front of Shopify).
# From 10-24 on, Soundcore's first call of each run was a 429 (Shopify's JSON TOO_MANY_REQUESTS, Retry-After 60) that
# lasted hours (10-25: 11 tries, 13:38-16:19Z). On 2026-10-27 at 09:12Z, with no other store traffic, the same calls
# from this Mac all answered 200 (curl and codecheck.py; the control was rejected), so it is not a ban on this IP or on
# Python. Every failing run had made its first Soundcore call seconds after the agent's Chrome loaded the other Shopify
# stores and ran their cart calls from the same IP. So the plain-HTTP stores now go first and alone: no store tab opens
# until their queues are done or PLAIN_HEAD_START has passed (a hypothesis to confirm in the 10-27 log, not a proven cause).
# 2026-11-30 (DLC-392 follow-up): that plain-HTTP first call 429'd on every run from 11-26 to 11-29 too, while a tab
# parked on https://us.soundcore.com/cart.js (a JSON URL, so no redirect to www.soundcore.com) answered the product
# and cart calls with 200s. Soundcore's checks now run in such a tab; PLAIN_HTTP stays as the mechanism, empty.
PLAIN_HTTP: set[str] = set()
# The path a store's tab opens on, when the store's home page would send the tab away from its cart host, or when
# the store's own page scripts freeze the tab after a cart add (Aurzen, 2026-11-30: adding the ZIP Pro froze a tab on
# its home page, even fetch's 20 s abort never fired, every check on it went unanswered; from /cart.js, no store
# script loads and all calls answered in under a second).
TAB_PATH = {"us.soundcore.com": "/cart.js", "aurzen.com": "/cart.js"}
BY_SLUG = {p["slug"]: p for p in PRODUCTS}

# Five cart calls per check (the product lookup only on a product's first check; its variant is cached), a short pause
# between them, and each failure carries its HTTP status and the store's Retry-After header. Each fetch aborts after
# FETCH_MS. PICK is the variant the record's URL names (?variant=<id>), else null for the first available variant: the
# BLUETTI AC180 + 200 W solar kit is a variant of /products/ac180, and adding the listing's first variant tested the
# AC180 alone ($499 against the page's $769) on 10-25.
CHECK_JS = r"""
(async () => {
  const H = {'Content-Type': 'application/json', 'Accept': 'application/json'};
  const pause = () => new Promise(r => setTimeout(r, PAUSE));
  const j = async (u, o) => { await pause();
    const r = await fetch(u, Object.assign({credentials: 'same-origin', signal: AbortSignal.timeout(FETCH_MS)}, o || {}));
    const t = await r.text(); let b = null; try { b = JSON.parse(t); } catch (e) {}
    return {status: r.status, retry_after: r.headers.get('Retry-After'), body: b, text: t.slice(0, 200)}; };
  const fail = (step, x) => ({error: `${step} ${x.status} ${x.text}`, status: x.status, retry_after: x.retry_after});
  let v = VARIANT;
  if (!v) {
    const want = PICK;
    const prod = await j(`/products/HANDLE.js`);
    if (prod.status !== 200 || !prod.body) return fail('product', prod);
    const pv = want ? prod.body.variants.find(x => x.id === want) : (prod.body.variants.find(x => x.available) || prod.body.variants[0]);
    if (!pv) return {error: `product: variant ${want} is not on /products/HANDLE`, status: 404};
    v = {id: pv.id, available: !!pv.available, title: want ? `${prod.body.title} - ${pv.title}` : prod.body.title};
  }
  const out = {variant: v, product: v.title, variant_available: v.available};
  if (!v.available) return Object.assign(out, {soldout: true, error: 'sold out (no available variant)'});
  await j('/cart/clear.js', {method: 'POST', headers: H});
  const add = await j('/cart/add.js', {method: 'POST', headers: H, body: JSON.stringify({items: [{id: v.id, quantity: QTY}]})});
  if (add.status >= 400) return Object.assign(out, fail('add', add));
  const upd = await j('/cart/update.js', {method: 'POST', headers: H, body: JSON.stringify({discount: CODE})});
  if (upd.status >= 400) return Object.assign(out, fail('update', upd));
  const cart = await j('/cart.js');
  if (cart.status !== 200 || !cart.body) return Object.assign(out, fail('cart', cart));
  await j('/cart/clear.js', {method: 'POST', headers: H});
  return Object.assign(out, {cart: cart.body});
})()
"""


def log(msg: str) -> None:
    print(f"{dt.datetime.now(dt.timezone.utc).strftime('%H:%M:%S')} {msg}", flush=True)


# ---------------------------------------------------------------- the agent's Chrome

def reply(ws, want: int, method: str, timeout: float):
    """Read the socket until the reply to command `want`, for at most `timeout` seconds in all (events in between
    included); TimeoutError past that. A CDP error comes back as RuntimeError."""
    end = time.monotonic() + timeout
    while True:
        left = end - time.monotonic()
        if left <= 0:
            raise TimeoutError(f"{method}: no reply in {timeout:.0f} s")
        ws.settimeout(left)
        msg = json.loads(ws.recv())
        if msg.get("id") == want:
            if "error" in msg:
                raise RuntimeError(f"{method}: {msg['error']}")
            return msg.get("result", {})


def browser_call(method: str, **params):
    """One command on the browser-level DevTools socket (the URL in /json/version); a fresh connection each time."""
    v = json.loads(urllib.request.urlopen(f"{CDP}/json/version", timeout=10).read())
    ws = websocket.create_connection(v["webSocketDebuggerUrl"], timeout=CDP_TIMEOUT, suppress_origin=True)
    try:
        ws.send(json.dumps({"id": 1, "method": method, "params": params}))
        return reply(ws, 1, method, CDP_TIMEOUT)
    finally:
        ws.close()


def new_context() -> str:
    """An isolated browser context in the Agent Chrome (like a fresh incognito profile: its own cookies, carts and
    region), for one reader agent (Barry 12-06: one Agent Chrome, one context per agent, so agents never share a cart
    or inherit another reader's code or a store's GB region cookie). It lives until dispose_context()."""
    return browser_call("Target.createBrowserContext", disposeOnDetach=False)["browserContextId"]


def dispose_context(ctx: str) -> None:
    try:
        browser_call("Target.disposeBrowserContext", browserContextId=ctx)
    except Exception:
        pass


class Tab:
    """A tab opened in its own minimized window (Target.createTarget newWindow, windowState minimized; closed with
    Target.closeTarget), so the sweep never brings Chrome to the front or switches Spaces; /json/new and /json/close would. In the browser context named by
    `context` or $DLC_BROWSER_CONTEXT (a reader agent's own context, new_context), else the default one."""

    def __init__(self, url: str, context: str | None = None):
        ctx = context or os.environ.get("DLC_BROWSER_CONTEXT")
        # 12-12 (Barry: Chrome kept taking the screen): every tab opens in its own new MINIMIZED window. A tab added to
        # an existing window switched macOS to that window's Space when the window was fullscreen (the Agent Chrome's
        # main window was), and a new window that is not minimized comes to the front even with background=true (each
        # reader agent's context gets one whenever it has none). Minimized new windows never became the frontmost app in
        # tests; the window closes with its tab. Nothing is ever added to a window someone is looking at.
        self.target_id = browser_call("Target.createTarget", url=url, background=True, newWindow=True, windowState="minimized",
                                      **({"browserContextId": ctx} if ctx else {}))["targetId"]
        self.info = None
        end = time.monotonic() + 15
        while not self.info and time.monotonic() < end:
            for t in json.loads(urllib.request.urlopen(f"{CDP}/json/list", timeout=5).read()):
                if t.get("id") == self.target_id and t.get("webSocketDebuggerUrl"):
                    self.info = t
            if not self.info:
                time.sleep(0.1)
        if not self.info:
            raise RuntimeError("new background tab not found in /json/list")
        self.ws = websocket.create_connection(self.info["webSocketDebuggerUrl"], timeout=CDP_TIMEOUT, suppress_origin=True)
        self._id = 0

    def call(self, method: str, _timeout: float = CDP_TIMEOUT, **params):
        self._id += 1
        self.ws.send(json.dumps({"id": self._id, "method": method, "params": params}))
        return reply(self.ws, self._id, method, _timeout)

    def eval(self, js: str):
        r = self.call("Runtime.evaluate", _timeout=EVAL_TIMEOUT, expression=js, returnByValue=True, awaitPromise=True)
        if "exceptionDetails" in r:
            raise RuntimeError(f"JS: {r['exceptionDetails'].get('text')} {str(r['exceptionDetails'].get('exception', {}).get('description', ''))[:200]}")
        return r.get("result", {}).get("value")

    def fresh_cart(self, host: str):
        """Drop the store's cart cookies so the next call starts a new cart with no discount attached."""
        for name in ("cart", "cart_sig", "cart_ts", "cart_currency", "discount_code", "cart_ver"):
            for dom in (host, "." + host, host.split(".", 1)[-1] if host.count(".") > 1 else host, "." + host.split(".", 1)[-1]):
                try:
                    self.call("Network.deleteCookies", name=name, domain=dom)
                except RuntimeError:   # a CDP error; a timeout or a dead socket goes up (the sweep reopens the tab)
                    pass
            try:   # 12-05: the domain form can leave a host-only cookie in place; the url form removes it
                self.call("Network.deleteCookies", name=name, url=f"https://{host}/")
            except RuntimeError:
                pass

    def close(self):
        try:
            self.ws.close()
        finally:
            try:
                browser_call("Target.closeTarget", targetId=self.target_id)
            except Exception:
                pass


def browser_ok() -> str | None:
    try:
        return json.loads(urllib.request.urlopen(f"{CDP}/json/version", timeout=5).read()).get("Browser")
    except Exception:
        return None


# ---------------------------------------------------------------- what to check

def live_published(codes: list[dict], today: str) -> list[dict]:
    """Published codes to re-test, plus "pending" ones (network- or brand-issued codes added untested, 2026-11-06, DLC-192):
    the site shows a pending code nowhere; its first sweep with an answer makes it works (shown) or rejected."""
    return [c for c in codes if c.get("publish") and c.get("result") in ("works", "pending") and not (c.get("expires") and c["expires"] < today)
            and not c.get("hand_checked")]   # a store only a person can get into (K&F Concept, 2026-11-30): checked by hand, never by the sweep


def in_scope(c: dict, p: dict) -> bool:
    if p["brand"] != c["brand"] or p["price"] is None:
        return False
    if c.get("categories") and p["category"] not in c["categories"]:
        return False
    if c.get("slugs") and p["slug"] not in c["slugs"]:
        return False
    return True


def plan_checks(codes: list[dict]) -> list[dict]:
    """One check per (code, product, qty) the code applies to; min_order codes only on products that reach it."""
    checks = []
    for c in codes:
        qty = int(c.get("min_qty") or 1)
        for p in PRODUCTS:
            if not in_scope(c, p):
                continue
            if "/products/" not in p["url"]:   # not a Shopify product URL (EarFun, K&F, Xencelabs: 11-06); the cart check can't run
                continue
            if c.get("min_order") and p["price"] * qty < c["min_order"]:
                continue
            checks.append({"brand": c["brand"], "code": c["code"], "slug": p["slug"], "url": p["url"], "qty": qty})
    return checks


def store_of(url: str) -> tuple[str, str, str]:
    """(cart origin, cart host, product handle) for a Shopify product URL."""
    s = urlsplit(url)
    host = CART_HOST.get(s.netloc, s.netloc)
    # decoded, because the cart calls quote() it: a handle kept percent-encoded (ALLPOWERS' R2500 V2 kits end in
    # "%E5%89%AF%E6%9C%AC") was encoded twice and every check on it read "product 404" (2026-11-30)
    handle = unquote(s.path.rstrip("/").split("/products/")[1])
    return f"{s.scheme}://{host}", host, handle


def variant_of(url: str) -> int | None:
    """The variant a product URL names (?variant=<id>); None means the listing's first available variant."""
    v = urllib.parse.parse_qs(urlsplit(url).query).get("variant", [""])[0]
    return int(v) if v.isdigit() else None


_CART_VARIANT: dict | None = None


def record_variant(slug: str | None) -> int | None:
    """The record's cart_variant, for a record whose URL names no ?variant= (DLC-319, 2026-12-04: 153 records name
    their variant only there, so their cart test added the listing's first available variant, sometimes another product
    or size, as the read step already avoided via upkeep/read.py)."""
    global _CART_VARIANT
    if not slug:
        return None
    if _CART_VARIANT is None:
        try:
            sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
            import products  # noqa: PLC0415
            _CART_VARIANT = {p["slug"]: p["cart_variant"] for p in products.PRODUCTS if str(p.get("cart_variant", "")).isdigit()}
        except Exception:  # noqa: BLE001
            _CART_VARIANT = {}
    v = _CART_VARIANT.get(slug)
    return int(v) if v is not None else None


# ---------------------------------------------------------------- one check

# Checkout add-ons some stores put in every cart by themselves (Seel "Worry-Free Purchase" on gardepro.com, thedryair.com,
# bougerv.com: DLC-319/341). They are not the product: their price is left out of subtotal and total, so a record's
# price and saving are compared with the product line alone.
ADDON_LINE = re.compile(r"\bseel\b|worry[- ]free|shipping protection|package protection|route protection|insure|insurance", re.I)


def strip_addons(cart: dict) -> dict:
    items = cart.get("items") or []
    extra = [it for it in items if ADDON_LINE.search(" ".join(str(it.get(k) or "") for k in ("title", "product_title", "vendor", "product_type")))]
    if not extra or len(extra) == len(items):
        return cart
    out = dict(cart)
    out["original_total_price"] = cart["original_total_price"] - sum(it.get("original_line_price", it.get("line_price", 0)) for it in extra)
    out["total_price"] = cart["total_price"] - sum(it.get("final_line_price", it.get("line_price", 0)) for it in extra)
    out["items"] = [it for it in items if it not in extra]
    out["addons_removed"] = [str(it.get("title"))[:60] for it in extra]
    return out


def cart_answer(cart: dict, code: str, product: str, available) -> dict:
    cart = strip_addons(cart)
    dc = next((d for d in cart.get("discount_codes", []) if str(d.get("code", "")).upper() == code.upper()), None)
    apps = ([{"title": a.get("title"), "type": a.get("type"), "value": a.get("value"), "value_type": a.get("value_type"),
              "amount": (a.get("total_allocated_amount") or 0) / 100} for a in cart.get("cart_level_discount_applications", [])]
            + [{"title": (a.get("discount_application") or {}).get("title"), "amount": a["amount"] / 100, "line": True}
               for it in cart.get("items", []) for a in it.get("line_level_discount_allocations", [])])
    total = cart["total_price"] / 100
    if cart.get("addons_removed"):
        # A cart-level percent code is also taken off the add-on line (Seel's Worry-Free Purchase), and Shopify reports
        # one allocated amount for the whole cart: the 12-08 fact check found BVBF07 "saves $11.12" on a $151.99
        # fridge, 7% of fridge + Seel. Keep only our item's share; a line-level or fixed-amount code is left as is.
        base = cart["original_total_price"] / 100 - sum(a["amount"] for a in apps if a.get("line"))
        for a in apps:
            if not a.get("line") and a.get("value_type") == "percentage" and a.get("value") not in (None, ""):
                own = math.floor(float(a["value"]) * base + 1e-6) / 100   # Shopify drops the part-cent (12-08: $79.99 at 15% = $11.99)
                if own < a["amount"]:
                    total, a["amount"] = round(total + a["amount"] - own, 2), own
    return {"product": product, "variant_available": available,
            "applicable": bool(dc and dc.get("applicable")),
            "subtotal": cart["original_total_price"] / 100, "total": total, "discount": cart["total_discount"] / 100,
            "code_amount": round(sum(a["amount"] for a in apps if (a.get("title") or "").upper() == code.upper()), 2),
            "applications": apps,
            # what else the cart held (12-06, Barry: a line other than our item calls the code auditor)
            "lines": [{"title": str(it.get("title"))[:80], "qty": it.get("quantity")} for it in cart.get("items", [])],
            "addons": cart.get("addons_removed") or []}


def plain_check(host: str, handle: str, want: int | None, code: str, qty: int, variants: dict) -> dict:
    """The cart check over plain HTTP (a tools/codecheck.py session, so a fresh cart) against the cart host, the same
    steps and variant choice as CHECK_JS. An HTTP error comes back with the step that failed, its status and Retry-After."""
    call = codecheck.session(wait_on_429=False, pause=REQ_PAUSE_MS / 1000)
    base, step, v = f"https://{host}", "product", variants.get((host, handle, want))
    cached = v is not None
    try:
        if not cached:
            prod = call(f"{base}/products/{urllib.parse.quote(handle)}.js")
            pv = (next((x for x in prod["variants"] if x["id"] == want), None) if want
                  else next((x for x in prod["variants"] if x.get("available")), prod["variants"][0]))
            if not pv:
                return {"error": f"product: variant {want} is not on /products/{handle}", "status": 404}
            v = variants[(host, handle, want)] = {"id": pv["id"], "available": bool(pv.get("available")),
                                                  "title": f"{prod['title']} - {pv['title']}" if want else prod["title"]}
        if not v["available"]:
            return {"soldout": True, "error": "sold out (no available variant)", "product": v["title"], "variant_available": False,
                    "network": not cached}
        step = "add"
        call(f"{base}/cart/add.js", {"items": [{"id": v["id"], "quantity": qty}]})
        step = "update"
        call(f"{base}/cart/update.js", {"discount": code})
        step = "cart"
        cart = call(f"{base}/cart.js")
    except urllib.error.HTTPError as e:
        try:
            body = e.read()[:200].decode("utf-8", "replace")
        except Exception:  # noqa: BLE001
            body = ""
        return {"error": f"{step} HTTP {e.code} {body}", "status": e.code, "retry_after": e.headers.get("Retry-After") if e.headers else None}
    return cart_answer(cart, code, v["title"], v["available"])


# Stores whose address in products.py redirects, and where the cart then answered in the tab: record host -> landed host.
LANDED: dict[str, str] = {}


def run_check(tab: "Tab | None", host: str, handle: str, want: int | None, code: str, qty: int, variants: dict) -> dict:
    if tab is None or host in PLAIN_HTTP:
        return plain_check(host, handle, want, code, qty, variants)
    # A store whose address redirects (www.iaohi.com -> iaohi.com, www.esrgear.com -> www.esrtech.com) lands the tab,
    # and every shopper, on another host, and the cart lives there: the check runs in the tab on that host (the fetches
    # below are relative). Until 2026-11-29 such a store went to plain HTTP on the record's host, which Shopify answers
    # with a 429 on every call, so eight stores (57 checks a day) had gone unanswered for two to four weeks (DLC-392).
    # Plain HTTP is kept only for a landed host that does not have the product (a non-Shopify front end, as Soundcore's).
    landed = urlsplit(tab.eval("location.origin")).netloc
    if not landed:   # about:blank or Chrome's error page: the sweep reopens the tab and tries again
        raise RuntimeError("the store's tab is not on a page")
    moved = landed != host
    cached = variants.get((host, handle, want))
    if cached and not cached.get("available"):
        return {"soldout": True, "error": "sold out (no available variant)", "product": cached.get("title"),
                "variant_available": False, "network": False}
    tab.fresh_cart(landed)
    js = (CHECK_JS.replace("HANDLE", urllib.parse.quote(handle)).replace("QTY", str(int(qty))).replace("PAUSE", str(REQ_PAUSE_MS))
          .replace("FETCH_MS", str(FETCH_TIMEOUT_MS)).replace("PICK", json.dumps(want))
          .replace("CODE", json.dumps(code)).replace("VARIANT", json.dumps(cached)))   # CODE and VARIANT last: they hold store text
    r = tab.eval(js)
    if not isinstance(r, dict):
        return {"error": f"no result ({r!r})"[:300], "transient": True}
    if r.get("variant"):
        variants[(host, handle, want)] = r.pop("variant")
    if moved and LANDED.get(host) != landed:
        if str(r.get("error") or "").startswith("product 404"):   # the landed host is not this store's cart
            return plain_check(host, handle, want, code, qty, variants)
        if not r.get("error"):
            LANDED[host] = landed
            log(f"{host}: the store sends its visitors to {landed}; its checks run there")
    if r.get("error"):
        return r
    return cart_answer(r["cart"], code, r["product"], r["variant_available"])


def classify(res: dict) -> str:
    """ok (the store answered: accepted or rejected), rate (429), soldout (the item could not be put in the cart: sold out
    or a quantity limit, so the code is untested), transient (network, 5xx, tab trouble) or error (anything else)."""
    if not res.get("error"):
        return "ok"
    err, status = str(res["error"]), res.get("status")
    if status == 429 or (status is None and re.search(r"\b429\b|Too Many Requests", err[:120])):
        return "rate"
    if res.get("soldout") or status == 422 or re.search(r"\b422\b|sold out", err[:200], re.I):
        return "soldout"
    if res.get("transient") or (isinstance(status, int) and status >= 500) or status is None:
        return "transient"
    return "error"


def retry_after_s(v) -> float | None:
    """Seconds from a Retry-After header (delta-seconds or an HTTP date); None when absent or unreadable."""
    if not v:
        return None
    try:
        return max(0.0, float(v))
    except (TypeError, ValueError):
        pass
    try:
        return max(0.0, (email.utils.parsedate_to_datetime(v) - dt.datetime.now(dt.timezone.utc)).total_seconds())
    except Exception:  # noqa: BLE001
        return None


def sweep(checks: list[dict], out: Path, control: "bool | set[str]" = True) -> list[dict]:
    """Run every check, stores interleaved, with each store's own pacing (see GAP_PER_STORE and below).

    control: True runs the made-up control code first on every store (the daily sweep); a set of cart hosts runs it on
    those stores only (tools/storecheck runs it when a store is new and once a month, not daily).

    Every planned check ends as exactly one row: answered (applicable true/false), inconclusive (the store could not
    put the item in the cart), or unanswered (429s or errors until it gave up). Only answered rows count in merge()."""
    by_store: dict[str, list[dict]] = {}
    for ch in checks:
        origin, host, handle = store_of(ch["url"])
        by_store.setdefault(origin, []).append({**ch, "host": host, "handle": handle,
                                                "variant": variant_of(ch["url"]) or record_variant(ch.get("slug"))})
    # the control code first on each store, on its first product (moved to another product if that one is sold out)
    queue: dict[str, list[dict]] = {}
    for origin, items in by_store.items():
        first = items[0]
        with_control = control is True or (bool(control) and urlsplit(origin).netloc in control)
        queue[origin] = ([{**first, "code": CONTROL, "qty": 1, "control": True}] if with_control else []) + items
    plain = {o for o in queue if urlsplit(o).netloc in PLAIN_HTTP}
    t0, m0 = time.time(), time.monotonic()

    def asleep() -> float:
        """Seconds the Mac has slept since the sweep started: clock time minus awake time (see RUN_WALL_MAX)."""
        return (time.time() - t0) - (time.monotonic() - m0)

    slept_seen = 0.0
    state = {o: {"next": 0.0, "gap": STORE_GAP.get(urlsplit(o).netloc, GAP_PER_STORE), "streak": 0} for o in queue}
    tabs: dict[str, Tab | None] = {}   # a store's tab opens on its first check (see PLAIN_HEAD_START)
    variants: dict = {}
    soldout_handles: set = set()
    rows, tries = [], {}

    def record(ch: dict, row: dict) -> None:
        if ch.get("control"):
            row["control"] = True
        rows.append(row)
        with open(out, "a", encoding="utf-8") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    def base_row(ch: dict) -> dict:
        return {"code": ch["code"], "brand": ch["brand"], "url": ch["url"], "qty": ch["qty"], "store": ch["host"],
                "checked_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")}

    try:
        while any(queue.values()):
            progressed = False
            if asleep() - slept_seen > SLEEP_GAP:
                log(f"the Mac was asleep for {(asleep() - slept_seen) / 60:.0f} min (lid closed or system sleep); "
                    f"the store deadline counts awake time only")
            slept_seen = asleep()
            # The plain-HTTP stores (Soundcore) first and alone: no store tab opens until their queues are done or
            # PLAIN_HEAD_START has passed (see PLAIN_HTTP).
            hold_tabs = any(queue[o] for o in plain) and time.monotonic() - m0 < PLAIN_HEAD_START
            for origin, items in queue.items():
                st = state[origin]
                if not items:   # this store is done: close its tab now, not at the end of the sweep
                    t = tabs.pop(origin, None)
                    if t is not None:
                        try:
                            t.close()
                        except Exception:  # noqa: BLE001
                            pass
                    continue
                if time.time() < st["next"] or (hold_tabs and origin not in plain):
                    continue
                progressed = True
                if time.monotonic() - m0 > STORE_DEADLINE or time.time() - t0 > RUN_WALL_MAX:
                    why = (f"still limited {STORE_DEADLINE // 60} min of awake time into the sweep" if time.monotonic() - m0 > STORE_DEADLINE
                           else f"{RUN_WALL_MAX // 3600} h by the clock into the sweep, {asleep() / 60:.0f} min of it asleep")
                    log(f"{origin}: {why}; {len(items)} checks left unanswered")
                    for ch in items:
                        record(ch, {**base_row(ch), "error": f"unanswered: {why}", "unanswered": True})
                    items.clear()
                    continue
                ch = items.pop(0)
                key = (origin, ch["code"], ch["slug"], ch["qty"], bool(ch.get("control")))
                row = base_row(ch)
                s0 = asleep()
                try:
                    if origin not in tabs:
                        tabs[origin] = None if origin in plain else Tab(origin + TAB_PATH.get(urlsplit(origin).netloc, "/"))
                        if tabs[origin] is not None:
                            time.sleep(6)   # let the store's page load before the first in-page fetch
                    res = run_check(tabs[origin], ch["host"], ch["handle"], ch["variant"], ch["code"], ch["qty"], variants)
                except Exception as e:  # noqa: BLE001  (tab or socket trouble: reopen the tab and try again)
                    res = {"error": f"{type(e).__name__}: {e}"[:300], "transient": True}
                    if tabs.get(origin) is not None:
                        try:
                            tabs[origin].close()
                        except Exception:  # noqa: BLE001
                            pass
                        try:
                            tabs[origin] = Tab(origin + TAB_PATH.get(urlsplit(origin).netloc, "/"))
                            time.sleep(4)
                        except Exception as e2:  # noqa: BLE001
                            log(f"{origin}: could not reopen the tab ({e2}); plain HTTP from here")
                            tabs[origin] = None
                kind = classify(res)
                now = time.time()
                if res.get("network", True):
                    st["next"] = now + st["gap"]
                if kind == "rate":
                    tries[key] = tries.get(key, 0) + 1
                    st["streak"] += 1
                    ra = retry_after_s(res.get("retry_after"))
                    cool = max(ra or 0.0, min(BACKOFF_BASE * 2 ** (st["streak"] - 1), BACKOFF_MAX))
                    st["next"] = now + cool
                    st["gap"] = min(st["gap"] * 1.5, GAP_MAX)
                    if tries[key] < MAX_TRIES:
                        items.insert(0, ch)
                        log(f"{ch['brand']} {ch['code']} on {ch['slug']}: 429 (try {tries[key]}/{MAX_TRIES}); store cools down "
                            f"{cool:.0f} s" + (f" (Retry-After {res.get('retry_after')})" if ra is not None else "") + f", gap now {st['gap']:.0f} s")
                        continue
                    row.update(error=f"unanswered: 429 on {tries[key]} tries ({str(res['error'])[:200]})", unanswered=True)
                    log(f"{ch['brand']} {ch['code']} on {ch['slug']}: UNANSWERED after {tries[key]} 429s (not a rejection)")
                    record(ch, row)
                    continue
                st["streak"] = 0
                if kind == "transient" and asleep() - s0 > SLEEP_GAP:   # cut by the Mac's sleep: not the store's doing
                    items.insert(0, ch)
                    log(f"{ch['brand']} {ch['code']} on {ch['slug']}: {str(res['error'])[:120]} (the Mac slept during the call; "
                        f"not counted as a try), retrying")
                    continue
                if kind == "transient":
                    tries[key] = tries.get(key, 0) + 1
                    if tries[key] < MAX_TRIES:
                        items.insert(0, ch)
                        log(f"{ch['brand']} {ch['code']} on {ch['slug']}: {str(res['error'])[:120]} (try {tries[key]}/{MAX_TRIES}), retrying")
                        continue
                    row.update(error=f"unanswered: {str(res['error'])[:250]}", unanswered=True)
                    log(f"{ch['brand']} {ch['code']} on {ch['slug']}: UNANSWERED ({str(res['error'])[:120]}; not a rejection)")
                    record(ch, row)
                    continue
                if kind == "soldout":
                    soldout_handles.add((ch["host"], ch["handle"], ch["variant"], ch["qty"]))
                    if ch.get("control"):
                        nxt = next((x for x in items if (x["host"], x["handle"], x["variant"], 1) not in soldout_handles
                                    and (x["handle"], x["variant"]) != (ch["handle"], ch["variant"])), None)
                        if nxt:
                            log(f"{ch['brand']} control: {ch['slug']} could not be put in the cart ({str(res['error'])[:80]}); control moves to {nxt['slug']}")
                            items.insert(0, {**nxt, "code": CONTROL, "qty": 1, "control": True})
                            continue
                    row.update(error=str(res["error"])[:300], inconclusive="the store could not put the item in the cart (sold out or quantity limit); the code is untested on it")
                    log(f"{ch['brand']} {ch['code']} on {ch['slug']} x{ch['qty']}: INCONCLUSIVE, {str(res['error'])[:120]} (not a rejection)")
                    record(ch, row)
                    continue
                if kind == "error":
                    row["error"] = str(res["error"])[:300]
                    log(f"{ch['brand']} {ch['code']} on {ch['slug']}: ERROR {row['error'][:120]} (not a rejection)")
                    record(ch, row)
                    continue
                res = {k: v for k, v in res.items() if k not in ("network", "status", "retry_after")}
                row.update(res)
                # The page price may be the store's list price (the cart subtotal) or what the cart charges after the store's
                # automatic discounts and before our code (total + the code's own amount: BLUETTI Elite 300 is $1,699
                # with $600 off automatically; Soundcore takes $5 "Buy More Save More" off a single Liberty 4 Pro).
                # Only a price that matches neither is a mismatch.
                price = BY_SLUG[ch["slug"]]["price"]
                paid = round(res["total"] + res["code_amount"], 2)
                if ch["qty"] == 1 and price is not None and min(abs(res["subtotal"] - price), abs(paid - price)) >= 0.01:
                    row["price_mismatch"] = {"page": price, "store": res["subtotal"], "store_after_automatic": paid}
                    log(f"PRICE MISMATCH {ch['slug']}: page ${price:.2f}, store cart ${res['subtotal']:.2f} (${paid:.2f} after its "
                        f"automatic discounts) (fix in the weekly price check, DLC-9)")
                log(f"{ch['brand']} {ch['code']} on {ch['slug']} x{ch['qty']}: "
                    + (f"accepted, ${res['code_amount']:.2f} off ${res['subtotal']:.2f}" if res["applicable"] else f"rejected (subtotal ${res['subtotal']:.2f})"))
                record(ch, row)
            if not progressed:
                time.sleep(1)
    finally:
        for t in tabs.values():
            if t is not None:
                t.close()
    log(f"sweep took {(time.time() - t0) / 60:.0f} min" + (f", {asleep() / 60:.0f} min of it with the Mac asleep" if asleep() > SLEEP_GAP else ""))
    return rows


# ---------------------------------------------------------------- merge with the two-strikes rule

def merge(rows: list[dict], log_path: Path, today: str) -> dict:
    data = json.load(open(COUPONS, encoding="utf-8"))
    by_key = {(c["brand"], c["code"]): c for c in data["codes"]}
    # Stores whose control code was accepted (or never answered) prove nothing: drop their rows.
    bad_stores = set()
    for r in rows:
        if r.get("control") and (r.get("error") or r.get("applicable")):
            bad_stores.add(r["store"])
            log(f"control code not rejected on {r['store']} ({r.get('error') or 'accepted'}); that store's checks are discarded")
    usable = [r for r in rows if not r.get("control") and r["store"] not in bad_stores and not r.get("error")]
    # Two strikes: a code that was rejected on every product today keeps its last passing tests this once. A strike
    # needs a complete answer: every product the code was planned on either answered (rejected) or could not be put in
    # the cart (sold out / quantity limit, which tests nothing). If any of its checks went unanswered (429s, errors),
    # nothing changes for that code today, no strike and no new tests: on 2026-10-23 BULKRATE took a strike from one
    # real rejection while its other four products had all 429'd.
    held, incomplete = [], []
    for (brand, code), c in by_key.items():
        mine = [r for r in usable if r["brand"] == brand and r["code"] == code]
        if not mine:
            continue
        if any(r["applicable"] for r in mine):
            c.pop("fail_streak", None)
            continue
        open_ = [r for r in rows if not r.get("control") and r["store"] not in bad_stores and r["brand"] == brand
                 and r["code"] == code and r.get("error") and not r.get("inconclusive")]
        if open_:
            incomplete.append((brand, code))
            log(f"{brand} {code}: rejected on {len(mine)} product(s), {len(open_)} unanswered (429 or error); no strike, "
                f"kept as it was (fail_streak {int(c.get('fail_streak') or 0)})")
            continue
        streak = int(c.get("fail_streak") or 0) + 1
        c["fail_streak"] = streak
        c["last_failed_at"] = today
        if streak < 2:
            held.append((brand, code))
            log(f"{brand} {code}: rejected on every product today (strike {streak}); kept with its last passing date, retired on a second strike")
        else:
            log(f"{brand} {code}: rejected on every product for the second sweep in a row; retired")
    kept_rows = [r for r in usable if (r["brand"], r["code"]) not in held and (r["brand"], r["code"]) not in incomplete]
    # codes_merge rebuilds each code's tests from a log file: write the rows it should see.
    merge_log = log_path.with_suffix(".merge.jsonl")
    with open(merge_log, "w", encoding="utf-8") as f:
        for r in kept_rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # Persist the strike bookkeeping before codes_merge rewrites the file (it keeps unknown fields per code).
    with open(COUPONS, "w", encoding="utf-8") as f:
        f.write('{\n "_notes": ' + json.dumps(data["_notes"], ensure_ascii=False) + ',\n "checked": ' + json.dumps(data["checked"]) + ',\n "codes": [\n')
        f.write(",\n".join("  " + json.dumps(c, ensure_ascii=False) for c in data["codes"]) + "\n ]\n}\n")
    if kept_rows:
        codes_merge.main([str(merge_log)])
    merge_log.unlink(missing_ok=True)
    data = json.load(open(COUPONS, encoding="utf-8"))
    if usable:
        data["checked"] = max(r["checked_at"][:10] for r in usable)
    with open(COUPONS, "w", encoding="utf-8") as f:
        f.write('{\n "_notes": ' + json.dumps(data["_notes"], ensure_ascii=False) + ',\n "checked": ' + json.dumps(data["checked"]) + ',\n "codes": [\n')
        f.write(",\n".join("  " + json.dumps(c, ensure_ascii=False) for c in data["codes"]) + "\n ]\n}\n")
    return {"usable": len(usable), "bad_stores": sorted(bad_stores), "held": held, "incomplete": incomplete,
            "unanswered": sum(1 for r in rows if not r.get("control") and r.get("error") and not r.get("inconclusive")),
            "inconclusive": sum(1 for r in rows if not r.get("control") and r.get("inconclusive")),
            "accepted": sum(r["applicable"] for r in usable), "rejected": sum(not r["applicable"] for r in usable),
            "mismatch": sorted({f"{r['url'].rsplit('/', 1)[-1]}: page ${r['price_mismatch']['page']:.2f} vs store ${r['price_mismatch']['store']:.2f}"
                                + (f" (${r['price_mismatch']['store_after_automatic']:.2f} after automatic discounts)"
                                   if r["price_mismatch"].get("store_after_automatic") is not None else "")
                                for r in usable if r.get("price_mismatch")})}


# ---------------------------------------------------------------- product links (DLC-35)

LINKCHECK = ROOT / "tools" / "linkcheck.py"
LINKCHECK_TIMEOUT = 15 * 60   # linkcheck stops its own requests at 12 min; this kills it if it hangs anyway


def check_links(today: str, cmd: list[str] | None = None, timeout: float = LINKCHECK_TIMEOUT) -> str:
    """Run tools/linkcheck.py in its own process and return the "links: ..." line for the commit message.

    Never raises: a crash, a non-zero exit, a timeout or an unreadable result is logged and comes back as
    "links: check failed (...)", and the sweep goes on to publish. Each finding is logged. linkcheck writes
    growth/codes/<today>-links.json, which publish() commits with the rest of growth/codes. It flags only; fixes to
    products.py are the weekly price check's (DLC-9)."""
    out = LOG_DIR / f"{today}-links.json"
    cmd = cmd or [sys.executable, str(LINKCHECK), "--date", today]
    try:
        before = out.stat().st_mtime if out.exists() else None
        r = sh(cmd, timeout=timeout)
        if r.returncode != 0:
            why = f"timed out after {timeout:.0f} s" if r.returncode == 124 else f"exit {r.returncode}"
            log(f"linkcheck failed ({why}); the sweep continues: {(r.stderr or r.stdout or '').strip()[-600:]}")
            return f"links: check failed ({why}; see the sweep log)"
        if not out.exists() or (before is not None and out.stat().st_mtime == before):
            log(f"linkcheck exited 0 but did not write {out}; the sweep continues")
            return "links: check failed (no result file; see the sweep log)"
        data = json.loads(out.read_text(encoding="utf-8"))
        for f in data.get("findings", []):
            log("LINK " + str(f.get("line") or f)[:400])
        line = str(data["summary_line"])
        log(line)
        return line
    except Exception as e:  # noqa: BLE001  (whatever goes wrong here, the cart results still get published)
        log(f"linkcheck: {type(e).__name__}: {e}; the sweep continues")
        return f"links: check failed ({type(e).__name__}; see the sweep log)"


# ---------------------------------------------------------------- publish

def read_stock() -> str:
    """DLC-201: re-read every Shopify record's stock into src/stock.json before the rebuild, so a product that sold out
    since the weekly check sends its /go/ clicks to its sold_out_alt, and one that is back opens itself again. Never
    raises: on a failure the previous stock.json stays and the build uses it."""
    try:
        r = sh([sys.executable, "tools/pricecheck.py", "--stock-out", "src/stock.json"], timeout=1500)
    except Exception as e:  # noqa: BLE001
        log(f"stock read: {type(e).__name__}: {e}; previous stock.json kept")
        return ""
    line = next((l for l in reversed(r.stdout.splitlines()) if l.startswith("stock:")), "")
    log(line or f"stock read failed (exit {r.returncode}): {r.stderr.strip()[-300:]}")
    return line


def sh(cmd: list[str], timeout: float = 600, **kw) -> subprocess.CompletedProcess:
    """Run a command in the repo; one that hangs (a push waiting on credentials, say) fails after `timeout` seconds."""
    log("$ " + " ".join(cmd))
    try:
        return subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True, timeout=timeout, **kw)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", f"timed out after {timeout:.0f} s")


def indexnow_urls(status: str) -> list[str]:
    """DLC-87: the docs pages to send to IndexNow: new, removed, or changed in more than their dates (src/pagediff.py).
    Bing asks for changed URLs only; before this every run resent ~80 pages whose only change was "last passed"."""
    sys.path.insert(0, str(ROOT / "src"))
    from pagediff import real_change
    urls, skipped = [], 0
    for line in status.splitlines():
        path = line.split()[-1]
        if not (path.startswith("docs/") and path.endswith(".html")):
            continue
        old = subprocess.run(["git", "show", f"HEAD:{path}"], cwd=ROOT, capture_output=True).stdout or None
        new = (ROOT / path).read_bytes() if (ROOT / path).exists() else None
        if real_change(old, new):
            urls.append("https://dealectric.com/" + path[len("docs/"):-len(".html")].replace("index", ""))
        else:
            skipped += 1
    log(f"indexnow: {len(urls)} pages changed in more than their dates; {skipped} date-only changes not sent")
    return urls


def publish(today: str, summary: dict, push: bool, deploy: bool, links: str | None = None) -> None:
    """Build, commit and push under the repo lock (tools/repolock.py, DLC-267), so no other build or commit of
    src/ and docs/ in this clone lands in the middle. A lock that cannot be imported never stops the sweep."""
    try:
        sys.path.insert(0, str(ROOT / "tools"))
        import repolock
        held = repolock.hold("codesweep")
    except Exception as e:  # noqa: BLE001
        log(f"repolock unavailable ({e!r}); publishing without it")
        import contextlib
        held = contextlib.nullcontext()
    with held:
        _publish(today, summary, push, deploy, links)


def _publish(today: str, summary: dict, push: bool, deploy: bool, links: str | None = None) -> None:
    before = (ROOT / "worker" / "src" / "links-map.json").read_bytes()
    r = sh([sys.executable, "src/build.py"])
    if r.returncode != 0:
        raise SystemExit(f"build failed: {r.stderr[-800:]}")
    log(r.stdout.strip().splitlines()[-1])
    map_changed = (ROOT / "worker" / "src" / "links-map.json").read_bytes() != before
    st = sh(["git", "status", "--porcelain", "--", "src/coupons.json", "src/stock.json", "src/kits-tested.json", "src/amazon_prices.json", "docs", "worker/src/links-map.json", "worker/src/dash-meta.json", "growth/codes"]).stdout
    index_urls = indexnow_urls(st)   # DLC-87: decided against HEAD, before this run's commit
    if not st.strip():
        log("nothing changed; no commit")
        return
    if not push:
        log("changes left uncommitted (--no-push)")
        return
    import docsguard   # DLC-149: never stage a missing, truncated or duplicated docs/
    docsguard.check(str(ROOT))
    # growth/codes holds <today>-checks.jsonl and linkcheck's <today>-links.json (check_links)
    sh(["git", "add", "src/coupons.json", "src/stock.json", "src/kits-tested.json", "src/amazon_prices.json", "docs", "worker/src/links-map.json", "worker/src/dash-meta.json", "growth/codes"])
    msg = (f"codes: daily cart check {today}\n\n{summary['accepted']} checks accepted, {summary['rejected']} rejected"
           + (f"; held on a first strike: {', '.join(c for _, c in summary['held'])}" if summary["held"] else "")
           + (f"; {summary['unanswered']} unanswered (429 or error, not rejections)" if summary.get("unanswered") else "")
           + (f"; {summary['inconclusive']} inconclusive (sold out or quantity limit)" if summary.get("inconclusive") else "")
           + (f"; unchanged for lack of answers: {', '.join(c for _, c in summary['incomplete'])}" if summary.get("incomplete") else "")
           + (f"; stores discarded (control not rejected): {', '.join(summary['bad_stores'])}" if summary["bad_stores"] else "")
           + (f"; PRICE MISMATCH for the weekly check: {'; '.join(summary['mismatch'])}" if summary.get("mismatch") else "")
           + ". Run by tools/codesweep.py through the agent's Chrome."
           + (f"\n\n{links}" if links else "")
           + "\n\nCo-Authored-By: Claude Fable 5.1 <noreply@anthropic.com>")
    r = sh(["git", "commit", "-q", "-m", msg])
    if r.returncode != 0:
        raise SystemExit(f"commit failed: {r.stderr[-400:]}")
    r = sh(["git", "push", "-q", "origin", "HEAD:main"])
    if r.returncode != 0:
        # Another session pushed to main after this run pulled (2026-10-29: the day's commit sat unpushed and the
        # Worker undeployed). Retry once on top of main: take the commit back, drop the generated files (docs/ and the
        # link map would clash with main's own rebuilds), pull, rebuild from the merged src/ and commit again.
        why = next((l.strip() for l in r.stderr.splitlines() if "rejected" in l), r.stderr.strip()[:200])
        log(f"push rejected ({why}); rebuilding on top of main and retrying once")
        sh(["git", "reset", "-q", "HEAD~1"])
        # growth/stock/page-index.json is a build product too (src/pageindex.py): left modified, the pull's autostash
        # clashed on it on 2026-11-29 and the day's results stayed unpushed
        sh(["git", "checkout", "-q", "--", "docs", "worker/src/links-map.json", "worker/src/dash-meta.json",
            "growth/stock/page-index.json"])
        sh(["git", "clean", "-fdq", "--", "docs"])
        r = sh(["git", "pull", "-q", "--rebase", "--autostash", "origin", "main"])
        clash = sh(["git", "diff", "--name-only", "--diff-filter=U"]).stdout.split()
        if r.returncode != 0 or clash:
            raise SystemExit(f"push failed, and pulling main failed or clashed ({' '.join(clash) or r.stderr[-300:]}); "
                             "today's src/coupons.json and growth/codes are uncommitted in the clone")
        r = sh([sys.executable, "src/build.py"])
        if r.returncode != 0:
            raise SystemExit(f"rebuild on top of main failed: {r.stderr[-800:]}")
        docsguard.check(str(ROOT))
        sh(["git", "add", "src/coupons.json", "src/stock.json", "src/kits-tested.json", "src/amazon_prices.json", "docs", "worker/src/links-map.json", "worker/src/dash-meta.json", "growth/codes"])
        r = sh(["git", "commit", "-q", "-m", msg])
        if r.returncode != 0:
            raise SystemExit(f"commit on top of main failed: {r.stderr[-400:]}")
        # main's own commits may have changed the link map too; deploying a map that is already live is harmless
        map_changed = (ROOT / "worker" / "src" / "links-map.json").read_bytes() != before
        r = sh(["git", "push", "-q", "origin", "HEAD:main"])
        if r.returncode != 0:
            raise SystemExit(f"push failed again on top of main: {r.stderr[-400:]}")
    log("pushed")
    if map_changed and deploy:
        tok = subprocess.run(["security", "find-generic-password", "-a", "dealectric", "-s", "cloudflare-workers-token", "-w"],
                             capture_output=True, text=True).stdout.strip()
        if not tok:
            log("Worker link map changed but no Cloudflare token in the keychain; deploy by hand")
        else:
            try:
                r = subprocess.run(["bash", "deploy.sh"], cwd=ROOT / "worker", text=True, capture_output=True,   # wrangler deploy + page route fail open
                                   env={**os.environ, "CLOUDFLARE_API_TOKEN": tok}, timeout=600)
            except subprocess.TimeoutExpired:
                r = subprocess.CompletedProcess([], 124, "", "timed out after 600 s; deploy by hand")
            log("worker deployed" if r.returncode == 0 else f"worker deploy failed: {(r.stderr or r.stdout)[-400:]}")
    urls = index_urls
    if urls:
        time.sleep(90)   # let GitHub Pages publish before IndexNow fetches
        r = sh([sys.executable, "tools/indexnow.py", *urls[:200]])   # indexnow.py brings its own CA bundle (certifi or macOS's)
        log("indexnow: " + (r.stdout or r.stderr).strip()[-200:])


def retest_kits() -> str:
    """DLC-223: re-test every kit's cart (tools/kitcheck.py, no network click) so the kit price and 'tested <date>' on the
    page stay current. A kit whose cart doesn't answer keeps its last passing result; never stops the sweep."""
    try:
        sys.path.insert(0, str(ROOT / "src"))
        import kits as K
        slugs = [k["slug"] for k in K.KITS]
    except Exception as e:  # noqa: BLE001
        return f"kits: not re-tested ({type(e).__name__}: {e})"
    ok = []
    for s in slugs:
        try:
            r = sh([sys.executable, "tools/kitcheck.py", s], timeout=1200)
            ok.append(f"{s} {'pass' if r.returncode == 0 else 'FAIL'}")
        except Exception as e:  # noqa: BLE001
            ok.append(f"{s} error ({type(e).__name__})")
        time.sleep(20)   # Shopify 429s bursts of cart calls (BLUETTI, 2026-11-10)
    log("kits: " + "; ".join(ok))
    return "kits: " + "; ".join(ok) if ok else ""


def refresh_amazon_prices() -> str:
    """Re-read every Amazon price the site shows (tools/amzprice.py -> src/amazon_prices.json; Barry 11-12: keep them
    current). Never raises: a failure leaves yesterday's file, logged in the report."""
    r = sh([sys.executable, "tools/amzprice.py"], timeout=5400)
    last = (r.stdout.strip().splitlines() or [""])[-1]
    log(f"amazon prices: rc {r.returncode}: {last}")
    return f"amazon prices: {last}" if r.returncode == 0 else f"amazon prices: refresh failed (rc {r.returncode}): {r.stderr[-300:]}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-push", action="store_true", help="check, merge and rebuild, but do not commit or push")
    ap.add_argument("--no-deploy", action="store_true", help="never run wrangler deploy")
    ap.add_argument("--brand", default=None, help="only this brand (testing)")
    args = ap.parse_args()
    today = dt.datetime.now(dt.timezone.utc).date().isoformat()   # UTC, like the checked_at stamps and the build
    data = json.load(open(COUPONS, encoding="utf-8"))
    codes = live_published(data["codes"], today)
    if args.brand:
        codes = [c for c in codes if c["brand"].lower() == args.brand.lower()]
    checks = plan_checks(codes)
    log(f"{len(codes)} published codes, {len(checks)} checks across {len({store_of(c['url'])[1] for c in checks})} stores")
    if args.dry_run:
        for ch in checks:
            print(f"  {ch['brand']:10s} {ch['code']:12s} x{ch['qty']} {ch['slug']}")
        return 0
    if not browser_ok():
        raise SystemExit("no browser on localhost:9222; start it: uv --directory ~/Desktop/agent-vault run agent-vault browser")
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    out = LOG_DIR / f"{today}-checks.jsonl"
    rows = sweep(checks, out)
    summary = merge(rows, out, today)
    log(f"merged: {summary}")
    try:   # check_links() never raises; this guard is for the call itself
        links = check_links(today)
    except Exception as e:  # noqa: BLE001
        log(f"linkcheck hook: {type(e).__name__}: {e}; the sweep continues")
        links = "links: check failed (see the sweep log)"
    kits = retest_kits()
    if kits:
        links = (links + "\n\n" if links else "") + kits
    try:
        links = (links + "\n\n" if links else "") + refresh_amazon_prices()
    except Exception as e:  # noqa: BLE001
        log(f"amzprice hook: {type(e).__name__}: {e}; the sweep continues")
    # read_stock() (DLC-201) is off since 11-29: the daily catalog upkeep (tools/upkeep) reads stock and rewrites the pages
    publish(today, summary, push=not args.no_push, deploy=not args.no_deploy, links=links)
    return 0


if __name__ == "__main__":
    sys.exit(main())
