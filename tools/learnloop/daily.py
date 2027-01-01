#!/usr/bin/env python3.12
"""The daily update (DLC-454, replaces the retired task dealectric-daily-report and answers DLC-374): run each morning
by the scheduled task dealectric-learning-loop. It reads every sales and traffic source, records the day for the
learning loop (record.py), flags what changed, writes growth/learnings/daily/<day>.md and prints the one-line headline
first. It says when the weekly review is due.

    python3.12 tools/learnloop/daily.py [--no-amazon] [--no-cj]

Side reads it keeps current, as the old daily update did: Amazon Associates totals into D1 amazon_daily
(tools/amzsales.py, Agent Chrome), GoAffPro orders into D1 sales (tools/goaffsales.py, Agent Chrome), ChatGPT's page reads (tools/chatgptreads.py), CJ through its API as a check on D1.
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
REBUILT_DAYS = NS_DAYS   # days main() rebuilds each run (--days); flags() reads it for the late-correction check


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

QUIET_MIN, QUIET_RUN, QUIET_DAYS = 3, 10, 7   # 3+ code orders inside 10 days, then none for 7: one prompt per quiet spell


def _bkey(s: str) -> str:
    return "".join(ch for ch in (s or "").lower() if ch.isalnum())


def own_codes(day: str) -> dict[str, list[dict]]:
    """Live Dealectric-only codes by brand: the codes a no-click order can have been credited through."""
    out = collections.defaultdict(list)
    for c in D.coupons():
        if c.get("exclusive") and c.get("publish") and c.get("result") == "works" and not (c.get("expires") and c["expires"] < day):
            out[_bkey(c["brand"])].append(c)
    return out


def code_covers(c: dict, slug: str, prods: dict) -> bool:
    """Whether our pages show the code on this product: the scope the build and the cart tests use (slugs, categories,
    excluded in src/coupons.json)."""
    if c.get("slugs") and slug not in c["slugs"]:
        return False
    if c.get("categories") and prods.get(slug, {}).get("category") not in c["categories"]:
        return False
    return slug not in {x["slug"] if isinstance(x, dict) else x for x in c.get("excluded") or []}


def _code_orders(day: dict) -> list[dict]:
    return [s for s in day.get("sales", []) if s.get("code_only") and s.get("platform") == "no click"]


def scope_flags(trend: dict, y: str, prods: dict) -> list[str]:
    """A no-click order (so credited through our code) whose matched product, or one of its candidates, our pages show
    without the code: the cart took the code where we say it does not apply (GL.iNet 12-09, 12-22, 12-23)."""
    codes, hits = own_codes(y), collections.OrderedDict()
    for s in _code_orders(trend.get(y, {})):
        mine = codes.get(_bkey(s["advertiser"]))
        if not mine or not s.get("product"):
            continue
        fits = [x for x in dict.fromkeys([s["product"]] + list(s.get("candidates") or [])) if x in prods]
        outside = [x for x in fits if not any(code_covers(c, x, prods) for c in mine)]
        if outside:   # weaker when the amount also fits a product that does carry the code: say so
            also = [x for x in fits if x not in outside]
            hits.setdefault((s["advertiser"], " or ".join(outside) + (f" (the amount also fits {', '.join(also)}, which "
                                                                       f"carries the code)" if also else "")), []).append(s)
    out = []
    for (brand, names), ss in hits.items():
        c = codes[_bkey(brand)][0]
        n = len(c.get("slugs") or [])
        on = (f"{n} named product{'s' * (n != 1)}" if n else "categories " + ", ".join(c["categories"]) if c.get("categories")
              else "every product but the excluded ones")
        out.append(f"code order outside the code's scope: {brand} {names}, {len(ss)} no-click order{'s' * (len(ss) != 1)} "
                   f"({', '.join(sorted({s['method'] for s in ss}))}); code {c['code']} is on {on} on our pages, narrower than "
                   f"what the cart accepted: cart-test it on this product and widen the scope")
    return out


def quiet_flags(trend: dict, y: str, since: str) -> list[str]:
    """A brand with a live Dealectric-only code whose code orders came in a run (3+ inside 10 days) and then stopped for
    7 days. It fires on the day the spell reaches 7 days, or in the first update after it when updates were missed
    (`since` = the day of the update before this one), so once per spell and with no state of its own."""
    out = []
    for bkey, mine in own_codes(y).items():
        per_day = {d: n for d in trend if d <= y and (n := sum(1 for s in _code_orders(trend[d]) if _bkey(s["advertiser"]) == bkey))}
        if not per_day:
            continue
        last = max(per_day)
        if not since < D.day_add(last, QUIET_DAYS) <= y:
            continue
        lo = D.day_add(last, -(QUIET_RUN - 1))
        n = sum(v for d, v in per_day.items() if d >= lo)
        if n < QUIET_MIN:
            continue
        c = mine[0]
        passed = max((t["date"] for t in c.get("tests") or [] if isinstance(t, dict) and (t.get("discount") or 0) > 0), default=None)
        gap = (dt.date.fromisoformat(y) - dt.date.fromisoformat(last)).days
        out.append(f"code brand gone quiet: {c['brand']} {n} code-credited orders {min(d for d in per_day if d >= lo)}..{last}, "
                   f"none in the {gap} days since; code {c['code']} last passed a cart test {passed or 'never'}. A prompt to check, "
                   f"not a verdict (gaps this long also happen by chance at this volume): the code's cart state, the store's "
                   f"price / stock / URL moves since {last}, its delivery promise against the next holiday, and the network's "
                   f"transaction list (pending and declined)")
    return out


def last_update_before(y: str) -> str | None:
    days = sorted(p.stem for p in (D.LEARN / "daily").glob("20??-??-??.md") if p.stem < y)
    return days[-1] if days else None


def missing_flags(y: str, prev: str | None) -> list[str]:
    """Pacific days between the last written update and this one with no daily/<day>.md, so a gap is never silent."""
    gone = []
    d = D.day_add(prev, 1) if prev else y
    while d < y:
        gone.append(d)
        d = D.day_add(d, 1)
    if not gone:
        return []
    return [f"daily update missing: no growth/learnings/daily file for {', '.join(gone) if len(gone) <= 5 else f'{gone[0]}..{gone[-1]}'} "
            f"({len(gone)} day{'s' * (len(gone) != 1)}; the last update before this one is {prev}): the routine did not run or did "
            f"not finish; find out why, and read this update's flags as covering those days too"]


def code_flags(trend: dict, y: str, prods: dict | None = None) -> list[str]:
    """The flags that need no D1 read (so they replay on trend.jsonl: daily.py --replay-flags N)."""
    prev = last_update_before(y)
    if prods is None:
        prods = D.catalog()["products"]
    return missing_flags(y, prev) + scope_flags(trend, y, prods) + quiet_flags(trend, y, prev or D.day_add(y, -1))


def flags(trend: dict, y: str, errors: list) -> list[str]:
    out = []
    yd = trend.get(y)
    if not yd:   # still say which updates are missing: a gap is never silent
        return [f"no data recorded for {y}"] + missing_flags(y, last_update_before(y))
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
    try:
        out += code_flags(trend, y)
    except Exception as e:  # noqa: BLE001
        out.append(f"data error: code flags not computed ({e})")
    try:   # corrections the rebuilt days cannot show (DLC-515): never a silent overstatement
        lc_errors: list = []
        out += D.late_corrections(D.day_add(y, -(REBUILT_DAYS - 1)), lc_errors)
        out += [f"data error: late corrections not checked ({e})" for e in lc_errors]   # a failed read is never "no flag"
    except Exception as e:  # noqa: BLE001
        out.append(f"data error: late corrections not checked ({e})")
    if not yd.get("amazon"):
        out.append("Amazon: no amazon_daily row for yesterday (read failed or Amazon not posted yet)")
    out += [f"data error: {e}" for e in errors]
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        import mainsync
        late = mainsync.behind_flag()
        if late:
            out.append(late)
    except Exception as e:  # noqa: BLE001
        out.append(f"main folder check failed ({e})")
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
            # GoAffPro has no callback (DLC-540): the signed-in dashboard is read once a day, before the record reads D1
            import goaffsales
            out["GoAffPro orders"], ok = goaffsales.sync()
            if not ok:
                out["GoAffPro failed"] = "yes"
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
    # 14, the North Star's own window (was 7 until 12-30, DLC-515): a network takes an order back days later, and a
    # correction for an order 8 to 14 days old left that order in the headline's earnings
    ap.add_argument("--days", type=int, default=NS_DAYS)
    ap.add_argument("--no-canary", action="store_true", help="skip the citation canary (about 10 minutes of Codex CLI searches)")
    ap.add_argument("--replay-flags", type=int, metavar="N", help="print the code and missing-update flags for the last N "
                    "recorded days from trend.jsonl as it stands, then stop (no D1, no browser, nothing written)")
    a = ap.parse_args()
    global REBUILT_DAYS
    REBUILT_DAYS = a.days
    if a.replay_flags:
        trend, prods = R.load_trend(), D.catalog()["products"]
        for y in sorted(trend)[-a.replay_flags:]:
            ran = (D.LEARN / "daily" / f"{y}.md").exists() or not last_update_before(y)
            for f in code_flags(trend, y, prods):
                print(f"{y}  {f}" + ("" if ran else "  [no update was written for this day: it would not have been seen]"))
        return 0
    side = side_reads(a.no_amazon)          # Amazon first, so amazon_daily has yesterday before the record reads it
    goaff_failed = side.pop("GoAffPro failed", None)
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
    if goaff_failed:
        fl.insert(0, f"GoAffPro orders {side['GoAffPro orders']}. Sign in at https://goaffpro.com/login through agent-vault, then `python3.12 tools/goaffsales.py --store`")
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
