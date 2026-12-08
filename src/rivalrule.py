"""Which store a product row links (Barry, 2026-12-08; replaces the 12-07 "up to 15% over" band).

1. A brand we have a program with (src/links.json; any network but Amazon Associates) is never a rival: its products
   get a record of ours and the /go/ link, never Amazon, even when Amazon is cheaper. The one exception is a product
   the store our program credits does not sell (a reseller-only item): the record says so in "program_uncredited".
2. A true rival (no program of ours): the cheapest wins. Its row links the exact item on Amazon (our Associates tag)
   when Amazon's price today is below the seller's, the same, or within a small margin above it; otherwise the
   seller's own US page. A price under half the seller's is a used or wrong unit and never wins.

Used by src/build.py (rows, refusals), src/facts.py (what a page shows), tools/rivalamazon.py and the page flow's links
step (growth/focus/open-pages/openpage.py). Change the margin here only.
"""
from __future__ import annotations

import json
import os
import re
import urllib.parse

# Amazon may be dearer than the seller by at most the smaller of these (3% of the seller's price, capped at $5).
AMAZON_MARGIN_PCT = 0.03
AMAZON_MARGIN_USD = 5.00

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def amazon_wins(amazon_price, seller_price) -> bool:
    """True when a rival row should link Amazon: Amazon prices it today, at no more than the margin above the seller's
    price and not under half of it. No seller price (sold only on Amazon) means Amazon is the only store."""
    if amazon_price is None:
        return False
    a = float(amazon_price)
    if not seller_price:
        return True
    s = float(seller_price)
    return 0.5 * s <= a <= s + min(AMAZON_MARGIN_USD, AMAZON_MARGIN_PCT * s)


def norm_brand(b) -> str:
    return re.sub(r"[^a-z0-9]", "", str(b or "").lower())


def host(u) -> str:
    return urllib.parse.urlsplit(u or "").netloc.lower().removeprefix("www.")


def live(program: str, links: dict) -> bool:
    """False for a program links.json marks NOT LIVE (its tracking link does not reach the store yet: no commission)."""
    net, _, key = program.partition(":")
    e = (links.get(net) or {}).get(key)
    return bool(e) and e.get("live") is not False and "NOT LIVE" not in str(e.get("note") or "")


def program_brands(products, links=None) -> dict:
    """{normalized brand: sorted programs} for every brand we have a live program with: the brands of our own records
    under a network program (not amazon:), plus each links.json program's own name for programs with no record yet."""
    if links is None:
        with open(os.path.join(ROOT, "src", "links.json")) as f:
            links = json.load(f)
    out: dict[str, set] = {}
    for p in products:
        prog = str(p.get("program") or "")
        if prog and not prog.startswith("amazon:") and not p.get("track_only") and live(prog, links):
            out.setdefault(norm_brand(p.get("brand")), set()).add(prog)
    used = {x for s in out.values() for x in s}
    for net, progs in links.items():
        if net in ("amazon", "_notes") or not isinstance(progs, dict):
            continue
        for key, e in progs.items():
            if key.startswith("_") or not isinstance(e, dict) or f"{net}:{key}" in used or not live(f"{net}:{key}", links):
                continue
            # a program with no record yet: its brand is the links.json name, or the key when that names a brand we know
            k = norm_brand(key) if norm_brand(key) in out else norm_brand(e.get("name") or key)
            out.setdefault(k, set()).add(f"{net}:{key}")
    return {k: sorted(v) for k, v in out.items() if k}


def credited_hosts(program: str, links=None, products=None) -> set:
    """The store host(s) a program credits: its links.json home, plus the hosts of our own records under it (UGREEN's
    CJ link lands on both us.ugreen.com and its NAS store ai.ugreen.com)."""
    if links is None:
        with open(os.path.join(ROOT, "src", "links.json")) as f:
            links = json.load(f)
    if products is None:
        import products as _P
        products = _P.ALL_PRODUCTS
    net, _, key = program.partition(":")
    e = (links.get(net) or {}).get(key) or {}
    hosts = {host(e.get("home"))} | {host(p.get("url")) for p in products
                                     if p.get("program") == program and not p.get("track_only")}
    return {h for h in hosts if h}


def on_credited_store(url, program: str, links=None, products=None) -> bool:
    h = host(url)
    # the store's own host or a subdomain of it; not its parent (creality.com is the info site, store.creality.com the store)
    return any(h == c or h.endswith("." + c) for c in credited_hosts(program, links, products)) if h else False
