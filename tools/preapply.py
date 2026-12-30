#!/usr/bin/env python3.12
"""Check that a buy link opens the store's product page with the product in the cart, the code applied and the network's
click ID kept (Barry, 2026-12-30: no buy link opens a checkout; build.py cart_ready). "The code is pre-applied" is one of
the two selling points, said on the site whenever it is true (growth/codes/README.md "Selling points").

    python3.12 tools/preapply.py <slug> [<variant id>]   one product or store kit, before setting its `cart_variant`
                                                         (a DISCOUNT_LINK_HOSTS product: page, code and click ID);
                                                         with no variant id the first available one is read from <url>.js
    python3.12 tools/preapply.py --params <program>      e.g. awin:bluetti_us: what the network appends to the landing
                                                         URL, as the `landing_params` value for src/links.json
    python3.12 tools/preapply.py --programs              one live link per program that fills carts (all at once, one per
                                                         store): the guard for a network or a store changing its side

Follows the affiliate link the Worker redirects to with plain HTTP and its own cookie jar, then reads the store's
/cart.js. Nothing is bought; each check is one test click at the network. Exit 0 only when every check holds. "NO ANSWER"
means the network or the store did not reply (a timeout or a 429), which says nothing about the link: run it again."""
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import parse_qs, quote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src")]
import build as B  # noqa: E402

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
CLICK_ID = {"awin": "awc", "cj": "cjevent", "impact": "im_ref|irclickid", "rakuten": "ranSiteID|ranMID"}


def get(url: str, jar: str) -> tuple[int, str | None, str]:
    """(status, Location, body) of one request, no redirect followed."""
    hdr = Path(jar + ".h")   # headers apart from the body (a cart's text holds blank lines); no --compressed: Shopify answers curl 403 with it
    hdr.write_text("")
    body = subprocess.run(["curl", "-g", "-s", "-A", UA, "-b", jar, "-c", jar, "--connect-timeout", "12", "-m", "25", "-D", str(hdr), url],
                          capture_output=True, text=True, errors="replace").stdout
    h = hdr.read_text(errors="replace")
    heads = re.findall(r"(?m)^HTTP/\S+ (\d+)", h)
    loc = re.findall(r"(?im)^location: (.*?)\r?$", h)
    return int(heads[-1]) if heads else 0, loc[-1] if loc else None, body


def follow(url: str, jar: str) -> tuple[int, str]:
    """(status, URL) where the link ends. Stops at the product page's address: the page itself need not load."""
    for _ in range(8):
        status, loc, _b = get(url, jar)
        if not loc:
            return status, url
        url = urljoin(url, loc)
        path = urlsplit(url).path
        if "/products/" in path and "/discount/" not in path or path.rstrip("/") == "/cart" or "/checkouts/" in path:
            return 200, url
    return 0, url


def check(url: str, net: str, items: list[tuple[int, int]], code: str | None, total: float | None, page: str) -> tuple[str, list[str]]:
    jar = tempfile.mktemp(prefix="preapply-")
    status, end = follow(url, jar)
    if status in (0, 429) or status >= 500:
        return "NO ANSWER", [f"{status or 'timeout'} at {end[:120]}"]
    bad, s = [], urlsplit(end)
    if s.path.rstrip("/") != page.rstrip("/"):
        bad.append(f"opens {s.scheme}://{s.netloc}{s.path}, not {page}")
    ids = [v for k in CLICK_ID.get(net, "").split("|") if k for v in parse_qs(s.query).get(k, [])]
    if net in CLICK_ID and not any(v and "!!!" not in v for v in ids):
        bad.append(f"the click ID ({CLICK_ID[net]}) is missing or unfilled at the store: {s.query[:160]}")
    status, _, body = get(f"https://{s.netloc}/cart.js", jar)
    try:
        cart = json.loads(body)
    except ValueError:
        return ("FAIL" if bad else "NO ANSWER"), bad + [f"cart.js answered {status or 'nothing'}"]
    got = {i["variant_id"]: i["quantity"] for i in cart.get("items", [])}
    if got != {int(v): n for v, n in items}:
        bad.append(f"cart holds {got}, wanted {dict(items)}")
    if code and not any(c["code"].upper() == code.upper() and (c["applicable"] or not items) for c in cart.get("discount_codes", [])):
        bad.append(f"code {code} is not applied: {cart.get('discount_codes')}")
    if items and code and total is not None and abs(cart["total_price"] / 100 - total) > 0.02:
        bad.append(f"cart total {cart['total_price'] / 100:.2f} {cart.get('currency')}, the site says {total:.2f}")
    return ("FAIL" if bad else "OK"), bad or [f"{s.path}, {sum(got.values())} in the cart, total {cart['total_price'] / 100:.2f}" + (f" with {code}" if code else "")]


def first_variant(url: str) -> int:
    d = json.loads(get(url.split("?")[0] + ".js", tempfile.mktemp())[2])
    return next((v["id"] for v in d["variants"] if v.get("available")), d["variants"][0]["id"])


def job(slug: str, variant: int | None = None) -> tuple[str, str, list[str]]:
    if slug in B.KIT_BY_SLUG:
        k = B.KIT_BY_SLUG[slug]
        t, p0 = B.kit_test(k) or {}, B.kit_products(k)[0][0]
        url = B.tracked_link({**p0, "slug": slug}, dest=B.kit_cart_url(k))[0]
        page = urlsplit(p0["url"]).path if B.kit_on_product_page(k) else "/cart"
        return (slug, *check(url, p0["program"].split(":")[0], [(int(B.kit_variant(k, i)), i.get("qty", 1)) for i in k["items"]],
                             t.get("code"), t.get("after"), page))
    p = dict(B.BY_SLUG[slug])
    p["cart_variant"] = variant or p.get("cart_variant") or first_variant(p["url"])
    if B.landing(p) == "applied" and urlsplit(p["url"]).netloc in B.DISCOUNT_LINK_HOSTS:   # the page and the attached code; the cart stays empty
        return (slug, *check(B.tracked_link(p)[0], p["program"].split(":")[0], [], B.best_offer(p)[0]["code"], None, urlsplit(p["url"]).path))
    if B.landing(p) != "cart":
        net, key = p["program"].split(":")
        return slug, "FAIL", [f"its link does not fill the cart (landing: {B.landing(p)}): " + (
            "sold out" if not B.in_stock(p) else "its store takes the code from the link (COUPON_PARAM_HOSTS)" if B.landing(p) == "applied"
            else f"program {p['program']} has no landing_params; Awin only, see --params" if not B.cart_ready(B.LINKS[net][key]) else "?")]
    c, _, after, _ = B.best_offer(p)
    return (slug, *check(B.tracked_link(p)[0], p["program"].split(":")[0], [(int(p["cart_variant"]), 1)], c["code"] if c else None, after, urlsplit(p["url"]).path))


def params(program: str) -> str:
    """Awin's own redirect, never the store: a placeholder of ours comes back filled, and what follows it is appended."""
    net, key = program.split(":")
    if net != "awin":
        raise SystemExit(f"{net} fills no click-ID placeholder in a destination (CJ read 2026-12-30), so its links cannot fill the cart and be credited")
    prog = B.LINKS[net][key]
    home = next((p["url"] for p in B.PRODUCTS if p["program"] == program), prog.get("home"))
    dest = home.split("?")[0] + "?probe=!!!awc!!!"
    loc = get(f"https://www.awin1.com/cread.php?awinmid={prog['mid']}&awinaffid={B.AWIN_AFFID}&clickref=preapply-params&ued={quote(dest, safe='')}", tempfile.mktemp())[1]
    m = re.search(r"[?&]probe=([^&]+)&(.*)$", loc or "")
    if not m or "!!!" in m.group(1):
        raise SystemExit(f"NO ANSWER or no filled click ID from Awin: {loc}")
    return m.group(2).replace(m.group(1), "!!!awc!!!")


def main() -> int:
    a = sys.argv[1:]
    if not a:
        raise SystemExit(__doc__)
    if a[0] == "--params":
        print(f'"landing_params": {json.dumps(params(a[1]))}')
        return 0
    if a[0] == "--programs":
        first = {}
        for p in B.PRODUCTS:
            if B.landing(p) == "cart":
                first.setdefault(p["program"], p["slug"])
        jobs = [(s, None) for s in first.values()]
    else:
        jobs = [(a[0], int(a[1]) if len(a) > 1 else None)]
    with ThreadPoolExecutor(4) as ex:   # one link per store, so no store sees more than one chain
        res = list(ex.map(lambda j: job(*j), jobs))
    for slug, verdict, notes in res:
        print(f"{verdict:9} {slug}: {'; '.join(notes)}")
    if len(jobs) == 1 and res[0][1] == "OK" and jobs[0][0] in B.BY_SLUG and B.landing(B.BY_SLUG[jobs[0][0]]) != "applied":
        slug = jobs[0][0]
        v = jobs[0][1] or B.BY_SLUG[slug].get("cart_variant") or first_variant(B.BY_SLUG[slug]["url"])
        print(f'set "cart_variant": {v} on {slug} in src/products.py')
    return 0 if all(v == "OK" for _, v, _ in res) else 1


if __name__ == "__main__":
    sys.exit(main())
