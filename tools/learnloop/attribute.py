#!/usr/bin/env python3.12
"""Which product each sale was, and how sure we are (learning loop, DLC-454).

A network order names a brand and an amount; only some name our click. In order:
1. `subid`: the order carries our sub-ID `<slug>.<click_id>` (every /go/ link sets it): the product is the slug, and
   the click (D1 dash_hc) gives the page and the platform the shopper came from.
2. `price`: no sub-ID, so the order came through a code of ours (Awin credits a code-only order to us with no click;
   its callback has sent no click time since 2026-11-12). The sale amount is matched against the brand's products at
   the prices they had that week, as paid with none, one or two units and with or without each code the brand has
   with us (percent or fixed), within 1.5% or $1.50. One product matching = `price` (unique); several = `price?` with
   the candidates; tie-break by the products our pages name most.
3. `brand`: nothing matches (a basket of several items, shipping or tax in the amount, a product we have no record
   of): only the brand is known.

Price history: growth/stock/facts.json as each day's last commit left it (from 2026-12-03), and src/products.py's
records weekly before that; cached in growth/learnings/cache/prices.json. Coupon cart tests that logged a paid total
count as exact prices.
"""
from __future__ import annotations

import collections
import json
import re
import subprocess
from pathlib import Path

import data as D

ROOT = D.ROOT
CACHE = D.LEARN / "cache/prices.json"
TOL_PCT, TOL_ABS = 0.015, 1.50


def _git(*a) -> str:
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout


def _products_at(commit: str) -> dict[str, float]:
    src = _git("show", f"{commit}:src/products.py")
    ns: dict = {}
    try:
        exec(compile(src, "products_at", "exec"), ns)   # our own file at an earlier commit
    except Exception:  # noqa: BLE001
        return {}
    out = {}
    for p in ns.get("PRODUCTS", []):
        for k in ("price", "list_price"):
            if isinstance(p.get(k), (int, float)):
                out.setdefault(p["slug"], [])
                out[p["slug"]].append(float(p[k]))
    return {s: sorted(set(v)) for s, v in out.items()}


def price_history(since: str) -> dict[str, dict[str, list[float]]]:
    """day -> slug -> [prices seen that day] for every day from `since`; days already cached are kept."""
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    days = {}
    for line in _git("log", f"--since={since}", "--format=%H %cs", "--", "growth/stock/facts.json").splitlines():
        h, d = line.split()
        days.setdefault(d, h)              # newest commit of each day comes first in git log
    for d, h in days.items():
        if d in cache and d != D.pt_today():
            continue
        try:
            f = json.loads(_git("show", f"{h}:growth/stock/facts.json"))
        except ValueError:
            continue
        cache[d] = {s: sorted({float(v[k]) for k in ("price", "list_price") if isinstance(v.get(k), (int, float))})
                    for s, v in f.items()}
    first_facts = min(days) if days else D.pt_today()
    if since < first_facts:                # before facts.json: weekly snapshots of the records themselves
        for line in _git("log", f"--since={since}", f"--until={first_facts}", "--format=%H %cs", "--", "src/products.py").splitlines():
            h, d = line.split()
            wk = d[:8] + ("01" if d[8:] < "08" else "08" if d[8:] < "15" else "15" if d[8:] < "22" else "22")
            if wk not in cache:
                cache[wk] = _products_at(h)
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    CACHE.write_text(json.dumps(cache, sort_keys=True))
    return cache


def _prices_near(hist: dict, day: str, slug: str) -> set[float]:
    out = set()
    keys = sorted(hist)
    near = [k for k in keys if D.day_add(day, -10) <= k <= D.day_add(day, 1)] or [k for k in keys if k <= day][-1:]
    for k in near:
        out.update(hist[k].get(slug, []))
    return out


def _brand_key(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def build_brand_index(cat: dict) -> dict[str, list[str]]:
    idx = collections.defaultdict(list)
    for slug, p in cat["products"].items():
        if str(p.get("program", "")).split(":")[0] in ("cj", "awin", "rakuten", "impact", "partnerize", "refersion", "goaffpro"):
            idx[_brand_key(p.get("brand"))].append(slug)
    return idx


def brand_match(adv: str, bidx: dict) -> str:
    a = _brand_key(adv)
    for k in sorted(bidx, key=len, reverse=True):
        if k and (k == a or k in a or a in k):
            return k
    return ""


def codes_by_brand(coupons: list[dict]) -> dict[str, list[dict]]:
    out = collections.defaultdict(list)
    for c in coupons:
        if c.get("result") != "rejected" and c.get("type") in ("percent", "fixed") and c.get("value"):
            out[_brand_key(c.get("brand"))].append(c)
    return out


def paid_totals(coupons: list[dict]) -> dict[str, set[float]]:
    out = collections.defaultdict(set)
    for c in coupons:
        for t in c.get("tests") or []:
            if isinstance(t, dict) and t.get("product") and isinstance(t.get("paid_total"), (int, float)):
                out[t["product"]].add(float(t["paid_total"]))
    return out


def attribute(sales: list[dict], clicks_by_id: dict, cat: dict, coupons: list[dict], hist: dict) -> list[dict]:
    bidx = build_brand_index(cat)
    codes = codes_by_brand(coupons)
    paid = paid_totals(coupons)
    reach = {s: len(cat["pages_of"].get(s, [])) for s in cat["products"]}
    clicked_days = collections.defaultdict(set)
    for c in clicks_by_id.values():
        clicked_days[c.get("slug")].add(c.get("day"))
    out = []
    for s in sales:
        r = dict(s, product=None, candidates=[], method="brand", page=None, platform="no click", cluster="")
        sub = s.get("sub_id") or ""
        bkey = brand_match(s.get("advertiser") or "", bidx)
        r["brand_key"] = bkey
        if "." in sub:
            slug, cid = sub.split(".", 1)
            r.update(product=slug, method="subid")
            c = clicks_by_id.get(cid)
            if c:
                r.update(page=c.get("page"), platform=c.get("platform") or "direct")
            else:
                r["platform"] = "untraced click"
        elif bkey:
            amt = float(s.get("sale") or 0)
            best: dict[str, float] = {}      # slug -> smallest gap between a way it could be paid and the amount
            for slug in bidx[bkey]:
                base = _prices_near(hist, s["day"], slug)
                cands = set(paid.get(slug, set()))
                for p in base:
                    cands.add(p)
                    for c in codes.get(bkey, []):
                        v = float(c["value"])
                        cands.add(p * (1 - v / 100) if c["type"] == "percent" else p - v)
                for p in cands:
                    for qty in (1, 2):
                        gap = abs(p * qty - amt)
                        if p > 0 and gap <= max(TOL_ABS, TOL_PCT * amt) and gap < best.get(slug, 1e9):
                            best[slug] = gap
            if best:
                g0 = min(best.values())
                close = sorted((x for x in best if best[x] <= g0 + 0.10), key=lambda x: -reach.get(x, 0))
                if len(close) == 1:          # one product explains the amount better than any other
                    r.update(product=close[0], method="price" if g0 <= 0.10 else "price~", gap=round(g0, 2))
                else:
                    # several products cost the same: the one a shopper clicked through us in the 14 days before wins
                    lo = D.day_add(s["day"], -14)
                    clicked = [x for x in close if any(lo <= d <= s["day"] for d in clicked_days.get(x, ()))]
                    if len(clicked) == 1:
                        r.update(product=clicked[0], candidates=close[:6], method="price+click", gap=round(g0, 2))
                    else:
                        pool = clicked or close
                        r.update(product=pool[0], candidates=close[:6], method="price?", gap=round(g0, 2))
        if r["product"] and r["product"] in cat["products"]:
            r["cluster"] = cat["products"][r["product"]].get("cluster", "")
        out.append(r)
    return out


def coverage(rows: list[dict]) -> dict[str, int]:
    return dict(collections.Counter(r["method"] for r in rows))
