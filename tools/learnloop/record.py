#!/usr/bin/env python3.12
"""The learning loop's memory between reviews (DLC-454): one line per Pacific day in growth/learnings/trend.jsonl, the
evidence each open hypothesis in growth/learnings/watch.json collects, and the day's flags.

A day's line holds, for every dimension (platform, page, cluster, brand, product), only what was non-zero:
visitors and views (page views), clicks (/go/), sales and commission, plus the day's sales one by one with how each
was matched to a product (attribute.py; no order or commission ids: they stay out of the public repo), Amazon's
totals, agent calls (MCP), feedback and ChatGPT's page reads. Sales arrive late (Awin validates, CJ posts days
after the order), so every run rewrites the last 7 days.

    python3.12 tools/learnloop/record.py [--days 7]     # rewrite the last N days (60 the first time)
"""
from __future__ import annotations

import argparse
import collections
import json
import sys

import attribute as A
import data as D

TREND = D.LEARN / "trend.jsonl"
WATCH = D.LEARN / "watch.json"
DIMS = ("platform", "page", "cluster", "brand", "product")


def _bump(dims, dim, key, field, n=1):
    if key:
        dims[dim].setdefault(key, collections.Counter())[field] += n


def build_days(first: str, last: str, errors: list) -> dict[str, dict]:
    cat = D.catalog()
    led, prods = cat["ledger"], cat["products"]
    vw = D.views(first, errors)
    ck = D.clicks(D.day_add(first, -14), errors)
    sl = D.sales(D.day_add(first, -1) + "T08:00:00Z", errors)
    hist = A.price_history(D.day_add(first, -12))
    rows = A.attribute(sl, {c["click_id"]: c for c in ck}, cat, D.coupons(), hist)
    amz = {r["day"]: r for r in D.amazon(first, errors)}
    ag = D.agents(D.day_add(first, -1) + "T08:00:00Z", errors)
    reads = D.chatgpt_reads(first)

    def page_cluster(page):
        if page in led:
            return led[page].get("cluster") or ""
        return prods.get(page, {}).get("cluster", "")

    days = {}
    d = first
    while d <= last:
        days[d] = {"day": d, "dims": {k: {} for k in DIMS}, "sales": [], "totals": collections.Counter()}
        d = D.day_add(d, 1)
    for r in vw:
        if r["day"] not in days:
            continue
        x, page, plat = days[r["day"]], r["page"] or "(home)", r["platform"]
        for dim, key in (("platform", plat), ("page", page), ("cluster", page_cluster(r["page"])),
                         ("product", r["page"] if r["page"] in prods else ""),
                         ("brand", prods.get(r["page"], {}).get("brand", ""))):
            _bump(x["dims"], dim, key, "views", r["n"])
            _bump(x["dims"], dim, key, "visitors", r["v"])
        x["totals"]["views"] += r["n"]
        x["totals"]["visitors"] += r["v"]
    for c in ck:
        if c["day"] not in days:
            continue
        x = days[c["day"]]
        brand = c.get("brand") or prods.get(c["slug"], {}).get("brand", "")
        for dim, key in (("platform", c.get("platform")), ("page", c.get("page")), ("product", c["slug"]),
                         ("brand", brand), ("cluster", prods.get(c["slug"], {}).get("cluster", ""))):
            _bump(x["dims"], dim, key, "clicks")
        x["totals"]["clicks"] += 1
    for s in rows:
        if s["day"] not in days:
            continue
        x = days[s["day"]]
        brand = prods.get(s["product"] or "", {}).get("brand") or s["advertiser"]
        com = round(float(s.get("commission") or 0), 2)
        x["sales"].append({k: s.get(k) for k in ("network", "advertiser", "product", "method", "candidates", "page",
                                                 "platform", "cluster", "voucher")}
                          | {"sale": round(float(s.get("sale") or 0), 2), "commission": com, "code_only": not s.get("sub_id")})
        for dim, key in (("platform", s["platform"]), ("page", s.get("page")), ("cluster", s.get("cluster")),
                         ("brand", brand), ("product", s["product"] if s["method"] in ("subid", "price", "price~", "price+click") else "")):
            _bump(x["dims"], dim, key, "sales")
            _bump(x["dims"], dim, key, "commission_c", int(round(com * 100)))
        x["totals"]["sales"] += 1
        x["totals"]["commission_c"] += int(round(com * 100))
    for day, a in amz.items():
        if day in days:
            days[day]["amazon"] = {k: a.get(k) for k in ("clicks", "ordered_items", "ordered_revenue", "shipped_items", "earnings")}
    for m in ag["mcp"]:
        if m["day"] in days:
            days[m["day"]]["totals"]["mcp_calls"] += 1
    for f in ag["feedback"]:
        dd = D.day_add(f["ts"][:10], 0)
        if dd in days:
            # counts by kind only: the privacy page promises that what is sent to /feedback is never published, and this
            # file is in the public repo (DLC-514). The Worker keeps `kind` to a fixed list; the text stays in D1.
            days[dd].setdefault("feedback", collections.Counter())[f.get("kind") or "other"] += 1
    for l in ag["landings"]:
        if l["day"] in days:
            days[l["day"]].setdefault("landings", collections.Counter())[l["utm_source"] or "?"] += l["n"]
    for r in reads:
        dd = str(r.get("day") or r.get("date") or r.get("ts") or "")[:10]
        if dd in days:
            days[dd]["totals"]["chatgpt_reads"] += int(r.get("n") or r.get("count") or 1)
    for x in days.values():
        x["totals"] = dict(x["totals"])
        x["dims"] = {dim: {k: dict(v) for k, v in vals.items()} for dim, vals in x["dims"].items()}
        if "landings" in x:
            x["landings"] = dict(x["landings"])
        if "feedback" in x:
            x["feedback"] = dict(x["feedback"])
    return days


def load_trend() -> dict[str, dict]:
    out = {}
    if TREND.exists():
        for line in TREND.read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                out[r["day"]] = r
    return out


def save_trend(trend: dict) -> None:
    TREND.parent.mkdir(parents=True, exist_ok=True)
    TREND.write_text("".join(json.dumps(trend[d], sort_keys=True) + "\n" for d in sorted(trend)))


def value(day: dict, dim: str, key: str, measure: str) -> float:
    v = (day.get("dims", {}).get(dim, {}).get(key) or {})
    if measure == "commission":
        return v.get("commission_c", 0) / 100
    return v.get(measure, 0)


def update_watch(trend: dict, days: list[str]) -> int:
    """Append each open hypothesis's tracked values for the given days (replacing a day already there)."""
    w = json.loads(WATCH.read_text()) if WATCH.exists() else {"hypotheses": []}
    n = 0
    for h in w["hypotheses"]:
        if h.get("status", "open") != "open" or not h.get("track"):
            continue
        ev = {e["day"]: e for e in h.setdefault("evidence", [])}
        for d in days:
            if d in trend:
                ev[d] = {"day": d, "values": {f"{t['dim']}:{t['key']}:{t['measure']}": value(trend[d], t["dim"], t["key"], t["measure"])
                                              for t in h["track"]}}
                n += 1
        h["evidence"] = [ev[d] for d in sorted(ev)]
    WATCH.write_text(json.dumps(w, indent=1, ensure_ascii=False) + "\n")
    return n


def run(n_days: int, errors: list) -> tuple[dict, list[str]]:
    trend = load_trend()
    last = D.day_add(D.pt_today(), -1)
    first = D.day_add(last, -(n_days - 1)) if trend else D.day_add(last, -59)
    days = build_days(first, last, errors)
    if errors:   # a failed read must not overwrite good days with zeros
        keep = {d for d in days if d in trend}
        for d in keep:
            days.pop(d)
    trend.update(days)
    save_trend(trend)
    update_watch(trend, sorted(days))
    return trend, sorted(days)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7)
    a = ap.parse_args()
    errors: list = []
    trend, days = run(a.days, errors)
    print(f"trend: {len(trend)} days, rewrote {days[0] if days else '-'}..{days[-1] if days else '-'}" + (f"; errors: {errors}" if errors else ""))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
