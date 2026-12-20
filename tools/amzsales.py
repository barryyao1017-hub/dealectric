#!/usr/bin/env python3.12
"""Amazon Associates numbers for the daily update, read from Associates Central's own JSON (stopgap, 2026-11-26).

Amazon has no reporting API for Associates website accounts (PA-API / the Creators API are product data only). This
opens the reporting page in a background tab of the agent's Chrome (localhost:9222, signed in to
affiliate-program.amazon.com as barrryyao@gmail.com) and asks for its "By day" table widget
(`POST /reporting/w/overview-days`, last 30 days, 100 rows) from inside the page, so the session's cookies carry it.
The answer is HTML: one row per day with clicks, ordered items, ordered revenue, shipped items and earnings. (Amazon
redesigned reporting in mid-December 2026; until 12-17 this read the old page's `/reporting/summary` JSON. The widgets
load lazily and never fire in a hidden tab, hence the direct request.) Amazon notes that low-volume days may be hidden.

It is undocumented and will break when Amazon changes the page or the session signs out. When it fails for more than
a day or two, the fallback is the S3 data feed Associates support can turn on (see the Dealectric To-Dos).

Limits: every tracking ID is lumped into one total, so test-tag clicks (dealectrictest-20, tools/kitcheck.py) are
counted with shoppers'. The per-item table (`/reporting/table`, group_by purchased_asin) answered 400 even to Amazon's
own page on 11-26, so which products sold is not read here.

    python3.12 tools/amzsales.py          # human summary
    python3.12 tools/amzsales.py --json   # the parsed numbers
    python3.12 tools/amzsales.py --store  # also write the days into D1 `amazon_daily` (the sales dashboard reads it)
"""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

STORE = "dealectric-20"
HOST = "https://affiliate-program.amazon.com"
PAGE = f"{HOST}/reporting?view=overview-days"
MARKETPLACE = "ATVPDKIKX0DER"
FIELDS = ("clicks", "ordered_items", "ordered_revenue", "shipped_items", "shipped_revenue", "returned_items",
          "total_earnings")
COLUMNS = {"clicks": "Clicks", "ordered_items": "Ordered items", "ordered_revenue": "Ordered revenue",
           "shipped_items": "Items shipped", "shipped_revenue": "Items shipped revenue",
           "returned_items": "Items returned", "total_earnings": "Total earnings"}


def num(v) -> float:
    try:
        return float(str(v).replace(",", "").replace("$", ""))
    except ValueError:   # Amazon writes "-" for a field it doesn't fill
        return 0.0


def widget_body(days: int) -> str:
    rng = {7: "last_7_days", 30: "last_30_days"}.get(days, "last_30_days")
    return (f"storeId={STORE}&marketplaceId={MARKETPLACE}&locale=en-US&hasCustomerId=true&layout=table&frame=desktop"
            f"&view=overview-days&dateRangeType={rng}&pageSize=100")


def cell_text(html: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html)).strip()


def parse_table(body: str) -> tuple[dict, dict, str, str]:
    """(per_day, total, last day of the range or '', 'Updated ...' text) from the by-day widget's HTML."""
    per_day, total, heads = {}, {}, []
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", body, re.S):
        cells = [cell_text(c) for c in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", tr, re.S)]
        if not cells:
            continue
        if cells[0] == "Date":
            heads = cells
            continue
        if not heads or len(cells) != len(heads):
            continue
        row = dict(zip(heads, cells))
        vals = {f: num(row.get(h)) for f, h in COLUMNS.items()}
        if cells[0] == "Total":
            total = vals
            continue
        try:
            day = datetime.strptime(cells[0], "%b %d, %Y").date().isoformat()
        except ValueError:
            continue
        per_day[day] = vals
    end = ""
    m = re.search(r"cr-widget-subtitle[^>]*>([^<]*)", body)
    if m:   # "Nov 18 – Dec 17, 2026"
        try:
            end = datetime.strptime(m.group(1).split("–")[-1].strip(), "%b %d, %Y").date().isoformat()
        except ValueError:
            pass
    u = re.search(r"cr-metrics-updated-text[^>]*>([^<]*)", body)
    return per_day, total, end, (u.group(1).strip() if u else "")


def read(days: int = 30) -> tuple[dict | None, str | None]:
    """({'days': {day: {field: number}}, 'total': {...}, 'yesterday': {...}, 'updated': str}, error)."""
    import codesweep
    if not codesweep.browser_ok():
        return None, "no Agent Chrome on localhost:9222"
    tab = codesweep.Tab(PAGE)
    try:
        href = ""
        for _ in range(20):
            time.sleep(1)
            href = tab.eval("location.href") or ""
            # a new tab reports "complete" on about:blank before the page starts loading (12-20: the
            # relative fetch below then had no base URL), so wait for a real page
            if href.startswith("http") and tab.eval("document.readyState") == "complete":
                break
        if not href.startswith("http"):
            return None, f"Associates Central did not load in 20 s (tab at {href[:40] or 'nothing'})"
        if "/ap/signin" in href or "signin" in href:
            return None, "Associates Central signed out in the Agent Chrome (log in through agent-vault)"
        js = ("(async()=>{const r=await fetch('/reporting/w/overview-days',{method:'POST',credentials:'include',"
              "headers:{'Content-Type':'application/x-www-form-urlencoded'},body:%s});"
              "return [r.status, await r.text()]})()") % json.dumps(widget_body(days))
        status, body = tab.eval(js)
    finally:
        tab.close()
    if status != 200:
        return None, f"by-day widget answered {status} (page {href[:80]})"
    per_day, total, end, updated = parse_table(body)
    if not per_day and not total:
        return None, f"by-day widget had no table (page {href[:80]})"
    # Amazon hides low-volume days, so a day missing from the table is stored as zeros only when it has no row at all
    end = end or max(per_day)
    start = (date.fromisoformat(end) - timedelta(days=days - 1)).isoformat()
    zero = {f: 0.0 for f in FIELDS}
    total = total or {f: sum(v[f] for v in per_day.values()) for f in FIELDS}
    return {"start": start, "end": end, "days": per_day, "total": total, "yesterday": per_day.get(end, zero),
            "updated": updated.removeprefix("Updated ").strip()}, None


def store(r: dict) -> str | None:
    """Upsert every day of a read into D1 `amazon_daily` (worker/schema.sql). Returns an error or None."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "growth" / "evals"))
    import evallib
    from datetime import datetime, timezone
    at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = []
    for day, v in sorted(r["days"].items()):
        if len(day) != 10 or not day[:4].isdigit():
            continue
        rows.append(f"('{day}', {int(v['clicks'])}, {int(v['ordered_items'])}, {v['ordered_revenue']:.2f}, "
                    f"{int(v['shipped_items'])}, {v['shipped_revenue']:.2f}, {int(v['returned_items'])}, "
                    f"{v['total_earnings']:.2f}, '{at}')")
    if not rows:
        return "no days to store"
    sql = ("INSERT INTO amazon_daily (day, clicks, ordered_items, ordered_revenue, shipped_items, shipped_revenue, "
           "returned_items, earnings, read_at) VALUES " + ", ".join(rows) +
           " ON CONFLICT(day) DO UPDATE SET clicks=excluded.clicks, ordered_items=excluded.ordered_items, "
           "ordered_revenue=excluded.ordered_revenue, shipped_items=excluded.shipped_items, "
           "shipped_revenue=excluded.shipped_revenue, returned_items=excluded.returned_items, "
           "earnings=excluded.earnings, read_at=excluded.read_at")
    _, err = evallib.d1_query(sql)
    return err


def line(r: dict) -> str:
    t, y = r["total"], r["yesterday"]
    return (f"Amazon {r['start']}..{r['end']}: {t['clicks']:.0f} clicks, {t['ordered_items']:.0f} items ordered "
            f"(${t['ordered_revenue']:.2f}), {t['shipped_items']:.0f} shipped, ${t['total_earnings']:.2f} earned; "
            f"yesterday {y['clicks']:.0f} clicks, {y['ordered_items']:.0f} ordered, ${y['total_earnings']:.2f}"
            + (f" (Amazon data as of {r['updated']})" if r.get("updated") else ""))


def main(argv: list[str]) -> int:
    r, err = read()
    if err:
        print(f"Amazon: {err}")
        return 1
    if "--store" in argv:
        err = store(r)
        print(f"D1 amazon_daily: {err or str(len(r['days'])) + ' days written'}")
    if "--json" in argv:
        print(json.dumps(r, indent=1))
        return 0
    print(line(r))
    for day, v in sorted(r["days"].items()):
        if v["ordered_items"] or v["total_earnings"]:
            print(f"  {day}: {v['ordered_items']:.0f} ordered (${v['ordered_revenue']:.2f}), "
                  f"{v['shipped_items']:.0f} shipped, ${v['total_earnings']:.2f} earned, {v['clicks']:.0f} clicks")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
