#!/usr/bin/env python3.12
"""Shopper data for the learning loop (DLC-454): every source of traffic and sales, read the same way each time.

Only outside shoppers count. The filters are the ones the dashboard and the ledger already use:
- page views: D1 `dash_hv` (pageviews with bot_like = 0, a visitor = one browser on one Pacific day). Barry's own
  browsers carry bot_like = 2 (the /self-exclude cookie) and are already out.
- /go/ clicks: D1 `dash_hc` (redirects a person made: tagged by an assistant, an outside referrer, or one of our pages
  the same browser opened; scanners, link checkers and our probes removed), with page, platform and brand.
- sales: D1 `sales` (Awin callback, CJ, Rakuten and impact.com syncs), netted by tools/salesnet.py: an order a network
  declined, reversed or corrected to nothing drops out with its correction row; a partly corrected one keeps the rest.
- Amazon: D1 `amazon_daily` (totals per day, no products; written by tools/amzsales.py --store, which the daily
  update runs each morning).
- agents: D1 `mcp_calls` (the Dealectric MCP connector), `feedback` (/feedback), `landings` (utm-tagged page opens).
- ChatGPT's own reads of our pages: growth/focus/crawls/chatgpt-reads.jsonl (tools/chatgptreads.py, kept past
  Cloudflare's 8 days).

Days are Pacific days, as in the dashboard (UTC-8, DST not modelled).
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for _p in ("growth/evals", "src", "tools", "tools/pageflow"):
    if str(ROOT / _p) not in sys.path:
        sys.path.insert(0, str(ROOT / _p))
import evallib as E  # noqa: E402
import salesnet  # noqa: E402

PT_SQL = "date(datetime({c}, '-8 hours'))"
LEARN = ROOT / "growth/learnings"


def pt_today() -> str:
    return (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=8)).strftime("%Y-%m-%d")


def day_add(day: str, n: int) -> str:
    return (dt.date.fromisoformat(day) + dt.timedelta(days=n)).isoformat()


def q(sql: str, errors: list) -> list[dict]:
    rows, err = E.d1_query(sql)
    if err:
        errors.append(f"D1: {err[:200]} [{sql[:80]}]")
    return rows or []


def safe(s: str) -> str:
    return re.sub(r"[^0-9A-Za-z_.:/ -]", "", s)


def views(since: str, errors: list) -> list[dict]:
    """Page views per day, page and platform: views and distinct visitors."""
    return q(f"SELECT day, page, IFNULL(platform,'other') platform, COUNT(*) n, COUNT(DISTINCT visitor) v FROM dash_hv "
             f"WHERE day >= '{safe(since)}' GROUP BY day, page, platform", errors)


def clicks(since: str, errors: list) -> list[dict]:
    """Person-made /go/ clicks: one row each, with the page it came from, the product, platform and brand."""
    return q(f"SELECT day, ts, page, slug, platform, brand, click_id FROM dash_hc WHERE day >= '{safe(since)}'", errors)


def sales(since: str, errors: list) -> list[dict]:
    """Credited network orders, oldest first, after the networks' corrections (tools/salesnet.py, DLC-515): an order
    a network declined or reversed drops out, a partly corrected one keeps what is left of its commission. The whole
    table is read (a few hundred rows) because a correction arrives days after its order."""
    kept, _ = _netted(errors)
    return [r for r in kept if str(r["ts"]) >= since]


def _netted(errors: list) -> tuple[list[dict], list[dict]]:
    rows = q("SELECT ts, " + PT_SQL.format(c="ts") + " AS day, network, txn_id, advertiser, commission, sale, sub_id, "
             "event_date, voucher, click_time FROM sales ORDER BY ts", errors)
    return salesnet.net(rows)


def late_corrections(first_day: str, errors: list) -> list[str]:
    """Flag lines for corrections the stored trend cannot show: one that arrived on or after `first_day` (the oldest day
    the daily update rebuilds) for an order of an earlier day, whose stored earnings therefore stay too high; and one
    with no order found at all."""
    kept, cors = _netted(errors)
    del kept
    day_of = {}
    for r in q("SELECT network, txn_id, " + PT_SQL.format(c="ts") + " AS day FROM sales WHERE commission > 0", errors):
        day_of[(r["network"], str(r["txn_id"]))] = r["day"]
    out = []
    for c in cors:
        if str(c.get("day") or "") < first_day:
            continue
        who = f"{c.get('network')} {c.get('advertiser')} {abs(float(c.get('commission') or 0)):.2f} USD"
        if not c["original"]:
            out.append(f"correction with no order found: {who} on {c.get('day')} (row {c.get('txn_id')}); earnings were not lowered for it")
            continue
        if c.get("excess"):
            out.append(f"correction larger than its order: {who} on {c.get('day')} took back {c['excess']:.2f} USD more than order "
                       f"{c['original']} still earned; earnings were not lowered for the rest")
        od = day_of.get((c.get("network"), c["original"]), "")
        if od and od < first_day:
            out.append(f"late correction: {who} taken back on {c.get('day')} for an order of {od}, a day this update no longer "
                       f"rebuilds; the stored earnings of {od} stay that much too high")
    return out


def amazon(since: str, errors: list) -> list[dict]:
    return q(f"SELECT * FROM amazon_daily WHERE day >= '{safe(since)}' ORDER BY day", errors)


def agents(since: str, errors: list) -> dict:
    return {
        "mcp": q(f"SELECT {PT_SQL.format(c='ts')} day, tool, args, results, client FROM mcp_calls WHERE ts >= '{safe(since)}' "
                 "AND IFNULL(verified_bot,'') = ''", errors),
        "feedback": q(f"SELECT ts, kind, page, message, agent FROM feedback WHERE ts >= '{safe(since)}'", errors),
        "landings": q(f"SELECT {PT_SQL.format(c='ts')} day, page, utm_source, COUNT(*) n FROM landings WHERE bot_like = 0 "
                      f"AND ts >= '{safe(since)}' GROUP BY 1, 2, 3", errors),
    }


def chatgpt_reads(since: str) -> list[dict]:
    """OpenAI's fetches of our pages kept by tools/chatgptreads.py (one JSON line each)."""
    p = ROOT / "growth/focus/crawls/chatgpt-reads.jsonl"
    out = []
    if p.exists():
        for line in p.read_text().splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if str(r.get("day") or r.get("date") or r.get("ts") or "")[:10] >= since:
                out.append(r)
    return out


def catalog() -> dict:
    """Product records, the page index (which pages name each product), page metadata and the cluster of each."""
    import products as P
    import common as C
    retired = set(getattr(P, "RETIRED", ()))
    cat2cl = C.cluster_of_category()
    prods = {p["slug"]: dict(p, cluster=cat2cl.get(p.get("category"), ""), retired=p["slug"] in retired) for p in P.PRODUCTS}
    idx = C.jload(ROOT / "growth/stock/page-index.json", {"products": {}})["products"]
    pages_of = {s: sorted({e["page"].strip("/") for e in ents}) for s, ents in idx.items()}
    led = C.jload(C.LEDGER, {"pages": {}})["pages"]
    return {"products": prods, "pages_of": pages_of, "ledger": led}


def coupons() -> list[dict]:
    rows = json.loads((ROOT / "src/coupons.json").read_text())
    return rows if isinstance(rows, list) else rows.get("codes", [])
