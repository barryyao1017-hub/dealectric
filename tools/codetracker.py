#!/usr/bin/env python3.12
"""Code tracker: every discount code we hold, indexed by brand and cluster, with its discount, end date, last cart
check and the orders it earned. Feeds the "Dealectric Code Tracker" dashboard (growth/codes/tracker/README.md).

It only reads and joins; it tests nothing and changes no record:
  src/coupons.json                 the codes, their terms, end dates and cart-test history (kept by the daily check)
  src/products.py                  which products each code covers, and so which cluster it belongs to
  growth/pageflow/clusters.json    the clusters (a product category outside them lands in "Outside the clusters")
  growth/codes/<date>-checks.jsonl the day's raw cart checks (how many ran and passed)
  D1 `sales`                       orders: CJ names the code on the order. Awin names none, but every link of ours
                                   carries a click reference, so an Awin order with no click reference can only
                                   have been credited through a code assigned to us: it goes to the brand's
                                   Dealectric-only code (DLC-209). A declined order is left out.

Output, in growth/codes/tracker/out/: codes.json (one row per code), brands.json (one row per partner brand),
clusters.json (one row per cluster), daily.json (one row per day), each as {rows, meta}; plus history.json, the
per-day counts (past days are rebuilt once from git, each run adds today).

    python3.12 tools/codetracker.py                 # build everything
    python3.12 tools/codetracker.py --no-sales      # skip D1 (keeps the last sales read)
    python3.12 tools/codetracker.py --rebuild-history
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "growth" / "evals"))

OUT = ROOT / "growth" / "codes" / "tracker"
OUTSIDE = "outside"
SOON = 14          # days: a code ending within this many days needs a look
STALE = 3          # days: a daily-checked code not tested for longer than this is flagged
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


def day(s: str | None) -> dt.date | None:
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


# ---- what a code covers -------------------------------------------------------------------------------------------
def covered(code: dict, by_brand: dict) -> list[dict]:
    prods = by_brand.get(norm(code["brand"]), [])
    if code.get("slugs"):
        want = set(code["slugs"])
        prods = [p for p in prods if p["slug"] in want]
    elif code.get("categories"):
        want = set(code["categories"])
        prods = [p for p in prods if p["category"] in want]
    return prods


def cluster_of(prods: list[dict], cat2cl: dict) -> tuple[str, list[str], list[str]]:
    """(primary cluster, every cluster, categories outside the clusters), by number of products."""
    n: dict = defaultdict(int)
    cats: dict = defaultdict(int)
    for p in prods:
        c = cat2cl.get(p["category"], OUTSIDE)
        n[c] += 1
        if c == OUTSIDE:
            cats[p["category"]] += 1
    if not n:
        return OUTSIDE, [OUTSIDE], []
    order = sorted(n, key=lambda c: (c == OUTSIDE, -n[c], c))
    return order[0], order, sorted(cats, key=lambda c: -cats[c])


def state_of(c: dict, today: dt.date) -> str:
    exp = day(c.get("expires"))
    res = c.get("result")
    if res == "rejected":
        return "Rejected"
    if exp and exp < today:
        return "Ended"
    if res == "pending":
        return "Awaiting first test"
    if res == "inconclusive":
        return "Inconclusive"
    if res == "works" and not c.get("publish"):
        return "Works, not shown"
    if res == "works" and c.get("fail_streak"):
        return "Failed last check"
    return "Live" if res == "works" else (res or "Unknown")


def kind_of(c: dict) -> str:
    src = (c.get("source") or "").lower()
    if c.get("exclusive"):
        return "Dealectric-only"
    if "coupon site" in src:
        return "Coupon site"
    return "Network or brand"


def discount(c: dict) -> str:
    v = c.get("value")
    if v is None:
        return ""
    v = int(v) if float(v).is_integer() else v
    return f"{v}%" if c.get("type") == "percent" else f"${v}"


def scope(c: dict, n: int) -> str:
    if c.get("slugs"):
        return f"{n} named product{'s' if n != 1 else ''}"
    if c.get("categories"):
        return ", ".join(c["categories"]).replace("-", " ") + f" ({n})"
    return f"Every product ({n})"


# ---- sales --------------------------------------------------------------------------------------------------------
def read_sales(use_d1: bool) -> tuple[list[dict], str]:
    cache = OUT / "sales_cache.json"
    if use_d1:
        import evallib as E
        rows, err = E.d1_query("SELECT ts, network, txn_id, advertiser, commission, sale, sub_id, event_date, voucher, click_time "
                               "FROM sales ORDER BY ts")
        if not err:
            cache.write_text(json.dumps({"read": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "rows": rows}) + "\n")
            return rows, "read now"
        print(f"D1 read failed ({err}); using the last sales read", file=sys.stderr)
    if cache.exists():
        d = json.loads(cache.read_text())
        return d["rows"], f"last read {d['read']}"
    return [], "no sales read"


def credit(sales: list[dict], codes: list[dict]) -> tuple[dict, dict]:
    """{(brand, code): [order, ...]} for orders a tracked code earned, and {brand: [order, ...]} for every order."""
    by_brand: dict = defaultdict(list)
    for c in codes:
        by_brand[norm(c["brand"])].append(c)
    declined = {str(r["txn_id"])[:-len(":declined")] for r in sales if str(r["txn_id"]).endswith(":declined")}
    per_code: dict = defaultdict(list)
    per_brand: dict = defaultdict(list)
    for r in sales:
        tid = str(r["txn_id"])
        if tid.endswith(":declined") or tid in declined:      # a declined order earns nothing: leave both rows out
            continue
        b = norm(r.get("advertiser") or "")
        o = {"date": (r.get("event_date") or r.get("ts") or "")[:10], "sale": r.get("sale") or 0, "commission": r.get("commission") or 0}
        per_brand[b].append(o)
        named = [v.strip().upper() for v in (r.get("voucher") or "").split(",") if v.strip()]
        hit = next((c for c in by_brand.get(b, []) if c["code"].upper() in named), None)
        if not hit and not named and not r.get("sub_id") and r.get("network") == "awin":
            ct, ev = r.get("click_time") or "", r.get("event_date") or ""
            if not ct or ct[:16] == ev[:16]:                    # no click of ours behind it: credited by our code
                ours = [c for c in by_brand.get(b, []) if c.get("exclusive") and c.get("publish") and c.get("result") == "works"]
                hit = ours[0] if ours else None
        if hit:
            per_code[(hit["brand"], hit["code"])].append(o)
    return per_code, per_brand


def window(orders: list[dict], today: dt.date, days: int, back: int = 0) -> list[dict]:
    lo, hi = today - dt.timedelta(days=days + back), today - dt.timedelta(days=back)
    return [o for o in orders if (d := day(o["date"])) and lo < d <= hi]


def money(orders: list[dict], k: str) -> float:
    return round(sum(o[k] for o in orders), 2)


# ---- the join -----------------------------------------------------------------------------------------------------
def build(today: dt.date, use_d1: bool) -> dict:
    import products as P
    coupons = json.loads((ROOT / "src" / "coupons.json").read_text())
    codes = coupons["codes"]
    clusters = json.loads((ROOT / "growth" / "pageflow" / "clusters.json").read_text())["clusters"]
    cat2cl = {cat: cid for cid, c in clusters.items() for cat in c["categories"]}
    cname = {cid: c["name"] for cid, c in clusters.items()} | {OUTSIDE: "outside the clusters"}
    prods = [p for p in P.PRODUCTS if p["slug"] not in getattr(P, "RETIRED", {})]
    own = [p for p in prods if not p["program"].startswith("amazon")]
    by_brand: dict = defaultdict(list)
    for p in own:
        by_brand[norm(p["brand"])].append(p)
    net = {b: ps[0]["program"].split(":")[0] for b, ps in by_brand.items()}
    sales, sales_read = read_sales(use_d1)
    per_code, per_brand = credit(sales, codes)

    last_checks = sorted((ROOT / "growth" / "codes").glob("20??-??-??-checks.jsonl"))
    last_check_day = last_checks[-1].name[:10] if last_checks else ""

    rows = []
    for c in codes:
        ps = covered(c, by_brand)
        cl, cls, cats = cluster_of(ps, cat2cl)
        tests = c.get("tests") or []
        passed = [t["date"] for t in tests if (t.get("discount") or 0) > 0]
        checked = [t["date"] for t in tests] + ([c["last_failed_at"]] if c.get("last_failed_at") else [])
        exp = day(c.get("expires"))
        st = state_of(c, today)
        on_site = bool(c.get("publish")) and st in ("Live", "Failed last check")
        last = max(checked) if checked else None
        age = (today - day(last)).days if last else None
        orders = per_code.get((c["brand"], c["code"]), [])
        o30 = window(orders, today, 30)
        left = (exp - today).days if exp else None
        flags = []
        if on_site and left is not None and left <= SOON:
            flags.append(f"ends in {left} day{'s' if left != 1 else ''}" if left > 0 else "ends today")
        if st == "Failed last check":
            flags.append(f"failed {c.get('fail_streak')} check{'s' if c.get('fail_streak') != 1 else ''} in a row")
        if st == "Awaiting first test":
            flags.append("never passed a cart test")
        if on_site and not c.get("hand_checked") and (age is None or age > STALE):
            flags.append("not tested for " + (f"{age} days" if age is not None else "ever"))
        if on_site and c.get("hand_checked") and (age is None or age > 7):
            flags.append("hand check overdue")
        note = EMAIL.sub("(email)", c.get("note") or "")
        rows.append({
            "brand": c["brand"], "code": c["code"], "cluster": cl, "cluster_name": cname[cl],
            "clusters": ", ".join(cname[x] for x in cls), "cluster_ids": "|" + "|".join(cls) + "|",
            "categories": ", ".join(x.replace("-", " ") for x in cats),
            "state": st, "on_site": on_site, "kind": kind_of(c), "network": net.get(norm(c["brand"]), ""),
            "discount": discount(c), "discount_type": c.get("type") or "", "discount_value": c.get("value"),
            "terms": c.get("terms") or "", "min_order": c.get("min_order"), "applies_to": scope(c, len(ps)), "products": len(ps),
            "expires": exp.isoformat() if exp else None,
            "ends": exp.isoformat() if exp else ("No end date" if "expires" in c else "Not known"),
            "days_left": left, "last_checked": last, "last_passed": max(passed) if passed else None,
            "last_failed": c.get("last_failed_at"), "fail_streak": c.get("fail_streak") or 0, "days_since_check": age,
            "check": "By hand" if c.get("hand_checked") else "Daily cart check",
            "orders_30d": len(o30), "sales_30d": money(o30, "sale"), "commission_30d": money(o30, "commission"),
            "orders_all": len(orders), "sales_all": money(orders, "sale"),
            "last_order": max((o["date"] for o in orders), default=None),
            "days_since_order": (today - d).days if (d := day(max((o["date"] for o in orders), default=None))) else None,
            "attention": "; ".join(flags), "urgent": bool(flags),
            "source": EMAIL.sub("(email)", c.get("source") or ""), "note": note[:400] + ("…" if len(note) > 400 else ""),
        })

    # one row per partner brand (products on its own program) or brand that holds a code
    live = [r for r in rows if r["on_site"]]
    brands = []
    names = {norm(p["brand"]): p["brand"] for p in own} | {norm(r["brand"]): r["brand"] for r in rows}
    for b, name in sorted(names.items(), key=lambda kv: kv[1].lower()):
        ps = by_brand.get(b, [])
        cl, cls, cats = cluster_of(ps, cat2cl)
        mine = [r for r in live if norm(r["brand"]) == b]
        ends = sorted(r["expires"] for r in mine if r["expires"])
        open_ended = any(r["expires"] is None for r in mine)
        best = max(mine, key=lambda r: (r["discount_type"] == "percent", r["discount_value"] or 0), default=None)
        bo = per_brand.get(b, [])
        co = [o for r in rows if norm(r["brand"]) == b for o in per_code.get((r["brand"], r["code"]), [])]
        covered_slugs = {p["slug"] for r in mine for p in covered(next(c for c in codes if c["brand"] == r["brand"] and c["code"] == r["code"]), by_brand)}
        brands.append({
            "brand": name, "cluster": cl, "cluster_name": cname[cl], "clusters": ", ".join(cname[x] for x in cls),
            "cluster_ids": "|" + "|".join(cls) + "|", "_slugs": covered_slugs,
            "lapsed": (max((r["expires"] for r in rows if norm(r["brand"]) == b and r["state"] == "Ended" and r["expires"]), default=None)
                       if not mine else None),
            "categories": ", ".join(x.replace("-", " ") for x in cats), "network": net.get(b, ""),
            "products": len(ps), "products_with_code": len(covered_slugs),
            "live_codes": len(mine), "codes_held": sum(1 for r in rows if norm(r["brand"]) == b),
            "standing": ("Dealectric-only code" if any(r["kind"] == "Dealectric-only" for r in mine)
                         else "Network or brand code" if mine else "No live code"),
            "best_code": best["code"] if best else "", "best_discount": best["discount"] if best else "",
            "next_end": (ends[0] if ends and not open_ended else "No end date" if open_ended and mine else ends[0] if ends else ""),
            "soonest_end": ends[0] if ends else None,
            "last_checked": max((r["last_checked"] for r in mine if r["last_checked"]), default=None),
            "needs_attention": sum(1 for r in rows if norm(r["brand"]) == b and r["urgent"]),
            "orders_30d": len(window(bo, today, 30)), "sales_30d": money(window(bo, today, 30), "sale"),
            "orders_by_code_30d": len(window(co, today, 30)), "sales_by_code_30d": money(window(co, today, 30), "sale"),
        })

    summary = []
    for cid in list(clusters) + [OUTSIDE]:
        tag = f"|{cid}|"
        bs = [b for b in brands if tag in b["cluster_ids"] and b["products"]]
        rs = [r for r in live if tag in r["cluster_ids"]]
        here = [p for p in own if cat2cl.get(p["category"], OUTSIDE) == cid]
        with_code = {s for b in bs for s in b["_slugs"]}
        summary.append({
            "cluster": cid, "name": cname[cid], "brands": len(bs),
            "brands_dealectric_only": sum(1 for b in bs if b["standing"] == "Dealectric-only code"),
            "brands_network_code": sum(1 for b in bs if b["standing"] == "Network or brand code"),
            "brands_no_code": sum(1 for b in bs if b["standing"] == "No live code"),
            "live_codes": len(rs), "dealectric_only_codes": sum(1 for r in rs if r["kind"] == "Dealectric-only"),
            "ending_soon": sum(1 for r in rs if r["days_left"] is not None and r["days_left"] <= SOON),
            "needs_attention": sum(1 for r in rows if tag in r["cluster_ids"] and r["urgent"]),
            "products": len(here), "products_with_code": sum(1 for p in here if p["slug"] in with_code),
            "orders_by_code_30d": sum(r["orders_30d"] for r in rows if tag in r["cluster_ids"]),
            "sales_by_code_30d": round(sum(r["sales_30d"] for r in rows if tag in r["cluster_ids"]), 2),
            "as_of": today.isoformat(),
        })

    for b in brands:
        del b["_slugs"]
    checks = {"ran": 0, "passed": 0, "unanswered": 0}
    if last_checks:
        for line in last_checks[-1].read_text().splitlines():
            try:
                k = json.loads(line)
            except ValueError:
                continue
            if k.get("control") or k.get("code", "").startswith("ZZNOTACODE"):
                continue
            checks["ran"] += 1
            checks["unanswered"] += bool(k.get("error"))
            checks["passed"] += bool(k.get("applicable"))
    all_code_orders = [o for v in per_code.values() for o in v]
    today_row = {
        "date": today.isoformat(), "source": "live", "codes_held": len(rows), "live_codes": len(live),
        "brands_with_code": len({norm(r["brand"]) for r in live}), "partner_brands": len(by_brand),
        "dealectric_only_codes": sum(1 for r in live if r["kind"] == "Dealectric-only"),
        "ending_soon": sum(1 for r in live if r["days_left"] is not None and r["days_left"] <= SOON),
        "failed_last_check": sum(1 for r in rows if r["state"] == "Failed last check"),
        "needs_attention": sum(1 for r in rows if r["urgent"]),
        "checks_date": last_check_day, "checks_ran": checks["ran"], "checks_passed": checks["passed"],
        "checks_unanswered": checks["unanswered"],
    }
    by_day: dict = defaultdict(list)
    for o in all_code_orders:
        by_day[o["date"]].append(o)
    return {"rows": rows, "brands": brands, "clusters": summary, "today": today_row, "orders_by_day": by_day,
            "sales_read": sales_read, "checked": coupons.get("checked"), "last_check_day": last_check_day}


# ---- history ------------------------------------------------------------------------------------------------------
def git_day(d: dt.date) -> dict | None:
    """Counts for a past day, from the last commit of src/coupons.json on or before it."""
    def sh(*a):
        return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout
    rev = sh("rev-list", "-1", f"--before={d.isoformat()} 23:59:59", "HEAD", "--", "src/coupons.json").strip()
    if not rev:
        return None
    try:
        codes = json.loads(sh("show", f"{rev}:src/coupons.json"))["codes"]
    except (ValueError, KeyError):
        return None
    live = [c for c in codes if c.get("publish") and state_of(c, d) in ("Live", "Failed last check")]
    return {"date": d.isoformat(), "source": f"git {rev[:8]}", "codes_held": len(codes), "live_codes": len(live),
            "brands_with_code": len({norm(c["brand"]) for c in live}),
            "dealectric_only_codes": sum(1 for c in live if c.get("exclusive")),
            "ending_soon": sum(1 for c in live if (e := day(c.get("expires"))) and (e - d).days <= SOON),
            "failed_last_check": sum(1 for c in live if c.get("fail_streak"))}


def history(today_row: dict, today: dt.date, rebuild: bool, days: int = 42) -> list[dict]:
    f = OUT / "history.json"
    hist = {} if rebuild or not f.exists() else {h["date"]: h for h in json.loads(f.read_text())}
    for i in range(days, 0, -1):
        d = today - dt.timedelta(days=i)
        if d.isoformat() not in hist and (h := git_day(d)):
            hist[h["date"]] = h
    hist[today_row["date"]] = today_row
    out = [hist[k] for k in sorted(hist)]
    f.write_text(json.dumps(out, indent=1) + "\n")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-sales", action="store_true", help="skip the D1 read and reuse the last one")
    ap.add_argument("--rebuild-history", action="store_true")
    ap.add_argument("--today")
    a = ap.parse_args()
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    (OUT / "out").mkdir(parents=True, exist_ok=True)
    b = build(today, not a.no_sales)
    hist = history(b["today"], today, a.rebuild_history)
    daily = []
    for h in hist[-42:]:
        o = b["orders_by_day"].get(h["date"], [])
        daily.append({**h, "orders_by_code": len(o), "sales_by_code": money(o, "sale"), "commission_by_code": money(o, "commission")})
    code = Path(__file__).read_text()
    made = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    meta = [{"label": "tools/codetracker.py", "value": code, "type": "code", "lang": "python"},
            {"label": "Inputs", "value": "src/coupons.json, src/products.py, growth/pageflow/clusters.json, growth/codes/<date>-checks.jsonl, D1 sales"},
            {"label": "Codes last cart-checked", "value": str(b["checked"])},
            {"label": "Sales", "value": b["sales_read"]}, {"label": "Built", "value": made}]
    for name, rows in (("codes", b["rows"]), ("brands", b["brands"]), ("clusters", b["clusters"]), ("daily", daily)):
        (OUT / "out" / f"{name}.json").write_text(json.dumps({"rows": rows, "meta": meta}, ensure_ascii=False, allow_nan=False) + "\n")
    t = b["today"]
    print(f"{today}: {t['live_codes']} live codes on {t['brands_with_code']} of {t['partner_brands']} partner brands, "
          f"{t['dealectric_only_codes']} Dealectric-only, {t['ending_soon']} ending within {SOON} days, "
          f"{t['needs_attention']} need attention; sales {b['sales_read']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
