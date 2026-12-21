#!/usr/bin/env python3.12
"""The daily update (DLC-454, replaces the retired task dealectric-daily-report and answers DLC-374): run each morning
by the scheduled task dealectric-learning-loop. It reads every sales and traffic source, records the day for the
learning loop (record.py), flags what changed, writes growth/learnings/daily/<day>.md and prints the one-line headline
first. It says when the weekly review is due.

    python3.12 tools/learnloop/daily.py [--no-amazon] [--no-cj]

Side reads it keeps current, as the old daily update did: Amazon Associates totals into D1 amazon_daily
(tools/amzsales.py, Agent Chrome), ChatGPT's page reads (tools/chatgptreads.py), CJ through its API as a check on D1.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

import data as D
import record as R

STATE = D.LEARN / "state.json"
GOAL_PER_DAY = 200   # North Star 1 (DLC-463, Barry 2026-12-18): dollars earned a day, averaged over 14 Pacific days
NS_DAYS = 14


def state() -> dict:
    s = json.loads(STATE.read_text()) if STATE.exists() else {}
    s.setdefault("review_every_days", 7)
    s.setdefault("last_review", None)
    return s


def review_due(s: dict, today: str) -> bool:
    return not s["last_review"] or (dt.date.fromisoformat(today) - dt.date.fromisoformat(s["last_review"])).days >= s["review_every_days"]


def window(trend: dict, end: str, n: int) -> list[dict]:
    return [trend[D.day_add(end, -i)] for i in range(n) if D.day_add(end, -i) in trend]


def agg(days: list[dict], dim: str) -> dict[str, collections.Counter]:
    out = collections.defaultdict(collections.Counter)
    for d in days:
        for k, v in d["dims"].get(dim, {}).items():
            out[k].update(v)
    return out


def tot(days: list[dict], field: str) -> float:
    return sum(d["totals"].get(field, 0) for d in days)


def money(c: float) -> str:
    return f"${c / 100:,.2f}"


def earned_c(days: list[dict]) -> tuple[float, float]:
    """North Star money in cents: network commission on credited orders, and Amazon Associates earnings."""
    return tot(days, "commission_c"), sum(100 * float((d.get("amazon") or {}).get("earnings") or 0) for d in days)


def flags(trend: dict, y: str, errors: list) -> list[str]:
    out = []
    yd = trend.get(y)
    if not yd:
        return [f"no data recorded for {y}"]
    hist = window(trend, D.day_add(y, -1), 59)
    seen_products = {s["product"] for d in hist for s in d["sales"] if s["product"]}
    for s in yd["sales"]:
        if s["product"] and s["product"] not in seen_products and s["method"] != "price?":
            out.append(f"first sale of {s['product']} in 60 days ({s['advertiser']}, {s['method']})")
    first_brand, _ = D.E.d1_query("SELECT advertiser, MIN(ts) t FROM sales WHERE commission > 0 GROUP BY advertiser")
    for r in first_brand or []:
        if r["t"] and D.day_add(r["t"][:10], 0) >= D.day_add(y, -1) and any(s["advertiser"] == r["advertiser"] for s in yd["sales"]):
            out.append(f"FIRST EVER sale for {r['advertiser']}")
    prev28 = window(trend, D.day_add(y, -1), 28)
    pv = agg(prev28, "page")
    for page, v in yd["dims"]["page"].items():
        mean = pv.get(page, {}).get("visitors", 0) / 28
        if v.get("visitors", 0) >= 5 and v["visitors"] >= 3 * max(mean, 0.5):
            out.append(f"page spike: /{page} {v['visitors']} visitors (28-day mean {mean:.1f}/day)")
    w7, w21 = agg(window(trend, y, 7), "platform"), agg(window(trend, D.day_add(y, -7), 21), "platform")
    for p in set(w7) | set(w21):
        a, b = w7[p].get("visitors", 0) / 7, w21[p].get("visitors", 0) / 21
        if max(a, b) * 7 >= 10 and (a >= 2 * max(b, 0.1) or a <= 0.5 * b):
            out.append(f"platform shift: {p} {a:.1f} visitors/day this week vs {b:.1f} the 3 weeks before")
    b7, b14 = agg(window(trend, y, 7), "brand"), agg(window(trend, y, 14), "brand")
    for b, v in b7.items():
        if v.get("clicks", 0) >= 10 and not b14[b].get("sales"):
            out.append(f"clicks without sales: {b} {v['clicks']} clicks in 7 days, no sale in 14")
    if not yd.get("amazon"):
        out.append("Amazon: no amazon_daily row for yesterday (read failed or Amazon not posted yet)")
    out += [f"data error: {e}" for e in errors]
    return out


def report(trend: dict, y: str, fl: list[str], side: dict, s: dict, today: str) -> tuple[str, str]:
    yd = trend.get(y, {"totals": {}, "sales": [], "dims": {}})
    d7, d30 = window(trend, y, 7), window(trend, y, 30)
    prev28 = window(trend, D.day_add(y, -1), 28)
    mean28 = tot(prev28, "commission_c") / max(len(prev28), 1)
    sales30 = int(tot(d30, "sales"))
    amz = yd.get("amazon") or {}
    d14 = window(trend, y, NS_DAYS)
    net14, amz14 = earned_c(d14)
    ns = (net14 + amz14) / NS_DAYS
    head = (f"North Star {money(ns)}/day of ${GOAL_PER_DAY} (14d avg) · yday {int(yd['totals'].get('sales', 0))} sales "
            f"{money(yd['totals'].get('commission_c', 0))} (28d avg {money(mean28)}/day) · "
            f"{int(yd['totals'].get('visitors', 0))} visitors, {int(yd['totals'].get('clicks', 0))} clicks"
            + (f" · Amazon {amz.get('ordered_items', 0)} items" if amz else "")
            + (f" · {len(fl)} flag{'s' * (len(fl) != 1)}" if fl else "")
            + (" · REVIEW DUE" if review_due(s, today) else ""))
    L = [f"# Daily update {y} (Pacific day)", "", f"**{head}**", ""]
    L += ["## Sales", f"- Yesterday {int(yd['totals'].get('sales', 0))}, 7 days {int(tot(d7, 'sales'))} "
          f"({money(tot(d7, 'commission_c'))}), 30 days {sales30} ({money(tot(d30, 'commission_c'))}); "
          f"commission per day: yesterday {money(yd['totals'].get('commission_c', 0))}, 7-day "
          f"{money(tot(d7, 'commission_c') / 7)}, previous 28-day {money(mean28)}.",
          f"- North Star: {money(net14 + amz14)} earned in the {NS_DAYS} days to {y} ({money(net14)} commission, "
          f"{money(amz14)} Amazon) = {money(ns)}/day against ${GOAL_PER_DAY}/day ({100 * ns / (GOAL_PER_DAY * 100):.0f}%)"
          + (f"; only {len(d14)} of {NS_DAYS} days recorded" if len(d14) < NS_DAYS else "") + "."]
    for x in yd["sales"]:
        how = {"subid": "our link", "price": "code, amount matches one product", "price~": "code, amount close to one product",
               "price+click": "code, same-priced products, the clicked one", "price?": "code, several products fit",
               "brand": "code, product unknown"}.get(x["method"], x["method"])
        L.append(f"- {x['advertiser']}: ${x['sale']:,.2f} sale, ${x['commission']:,.2f} commission; "
                 f"{x['product'] or 'product unknown'} ({how}"
                 + (f"; also {', '.join(x['candidates'][1:4])}" if x["method"] == "price?" and x["candidates"] else "")
                 + f"); {'from /' + x['page'] + ' via ' + x['platform'] if x.get('page') else 'no click of ours' if x['code_only'] else x['platform']}"
                 + (f"; code {x['voucher']}" if x.get("voucher") else ""))
    m30 = collections.Counter(x["method"] for d in d30 for x in d["sales"])
    L.append(f"- How 30 days of sales were credited and matched: " + ", ".join(f"{k} {v}" for k, v in m30.most_common()))
    if amz:
        L.append(f"- Amazon (counts toward the North Star): yesterday {amz.get('clicks', 0)} clicks, {amz.get('ordered_items', 0)} "
                 f"items ordered (${amz.get('ordered_revenue') or 0:,.2f}), ${amz.get('earnings') or 0:,.2f} earned.")
    L += ["", "## Shoppers by platform (visitors, clicks; yesterday | 7 days)"]
    p1, p7 = yd["dims"].get("platform", {}), agg(d7, "platform")
    for p, v in sorted(p7.items(), key=lambda kv: -kv[1].get("visitors", 0)):
        L.append(f"- {p}: {p1.get(p, {}).get('visitors', 0)}, {p1.get(p, {}).get('clicks', 0)} | "
                 f"{v.get('visitors', 0)}, {v.get('clicks', 0)}" + (f", {v.get('sales', 0)} sales" if v.get("sales") else ""))
    L += ["", "## Top pages, 7 days (visitors, clicks, sales)"]
    for pg, v in sorted(agg(d7, "page").items(), key=lambda kv: -(kv[1].get("visitors", 0) + 3 * kv[1].get("clicks", 0)))[:12]:
        L.append(f"- [{pg}](https://dealectric.com/{'' if pg == '(home)' else pg}): {v.get('visitors', 0)}, {v.get('clicks', 0)}, {v.get('sales', 0)}")
    L += ["", "## Flags"] + ([f"- {f}" for f in fl] or ["- none"])
    L += ["", "## Routines and sources"] + [f"- {k}: {v}" for k, v in side.items()]
    L += ["", f"Review: last {s['last_review'] or 'never'}, every {s['review_every_days']} days"
          + (" — DUE" if review_due(s, today) else "") + "."]
    return head, "\n".join(L) + "\n"


def side_reads(no_amazon: bool) -> dict:
    out = {}
    sys.path.insert(0, str(D.ROOT / "tools"))
    try:
        import dailyupdate as U
        if not no_amazon:
            amz, err = U.amazon_read()
            out["Amazon read"] = (f"ok; {U.AMAZON_STORE}" if amz else f"failed: {err}; SALES DASHBOARD NOT UPDATED")
        today = D.pt_today()
        out["Store check"] = U.sweep_health(today)
    except Exception as e:  # noqa: BLE001
        out["Amazon/store check"] = f"not read ({e})"
    try:
        import chatgptreads
        chatgptreads.store()
        out["ChatGPT page reads"] = chatgptreads.summary()
    except Exception as e:  # noqa: BLE001
        out["ChatGPT page reads"] = f"not stored ({e})"
    try:
        import importlib.util as ilu
        spec = ilu.spec_from_file_location("sc_audit", D.ROOT / "tools/storecheck/audit.py")
        mod = ilu.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out["Store check audit"] = mod.summary(7)
    except Exception as e:  # noqa: BLE001
        out["Store check audit"] = f"not read ({e})"
    try:
        log = (D.ROOT / "growth/pageflow/log.jsonl").read_text().splitlines()
        last = json.loads(log[-1]) if log else {}
        built = sum(len(b.get("built") or []) for b in last.get("batches") or [])
        out["Page flow"] = (f"last run {last.get('date', '?')}: {built} pages built in {len(last.get('batches') or [])} batches"
                            + (f", stopped: {last['stopped']}" if last.get("stopped") else ""))
    except Exception as e:  # noqa: BLE001
        out["Page flow"] = f"not read ({e})"
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-amazon", action="store_true")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--no-canary", action="store_true", help="skip the citation canary (about 10 minutes of Codex CLI searches)")
    a = ap.parse_args()
    side = side_reads(a.no_amazon)          # Amazon first, so amazon_daily has yesterday before the record reads it
    canary_flag = None
    try:   # Barry 12-20: is OpenAI's search still finding our pages (tools/learnloop/citecanary.py)
        import citecanary as K
        if not a.no_canary:
            r = subprocess.run([sys.executable, str(D.ROOT / "tools/learnloop/citecanary.py"), "run"], capture_output=True, text=True, timeout=75 * 60)
            if r.returncode:
                side["Citation canary run"] = "failed: " + (r.stderr or r.stdout)[-200:]
        side["Citation canary"], canary_flag = K.line()
    except Exception as e:  # noqa: BLE001
        side["Citation canary"] = f"not read ({e})"
    try:   # Barry 12-21: his notes to the review (tools/learnloop/steer.py, growth/learnings/STEERING.md)
        import steer as S
        side["Steering"] = S.line()
    except Exception as e:  # noqa: BLE001
        side["Steering"] = f"not read ({e})"
    try:   # the loop's own ChatGPT harvest for H-14/H-15 (tools/learnloop/harvest.py): a batch still to score or to finish
        hv = sorted((D.ROOT / "growth/learnings/harvest").glob("*/status.json"))
        mc = D.ROOT
        wt = sorted((mc.parent if mc.parent.name == "worktrees" else mc / ".claude/worktrees").glob("loopharvest-*/growth/learnings/harvest/*/status.json"))
        side["Harvest"] = "; ".join(sorted({f"{p.parent.name}: " + (__import__("json").loads(p.read_text()).get("stop_reason") or "running")
                                            for p in hv + wt})) or "no batch"
    except Exception as e:  # noqa: BLE001
        side["Harvest"] = f"not read ({e})"
    errors: list = []
    trend, _ = R.run(a.days, errors)
    today = D.pt_today()
    y = D.day_add(today, -1)
    fl = flags(trend, y, errors)
    if canary_flag:
        fl.insert(0, canary_flag)
    if "NOT UPDATED" in side.get("Amazon read", ""):   # the dashboard is missing Amazon's day: the run must fix it
        fl.insert(0, "Amazon sales are NOT in the sales dashboard: " + side["Amazon read"][:200])
    s = state()
    head, md = report(trend, y, fl, side, s, today)
    out = D.LEARN / "daily" / f"{y}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(md)
    print(head)
    print(f"\n(full update: {out.relative_to(D.ROOT)})")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
