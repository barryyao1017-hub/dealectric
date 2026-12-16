#!/usr/bin/env python3.12
"""Shopper data for the learning loop (DLC-454): every source of traffic and sales, read the same way each time.

Only outside shoppers count. The filters are the ones the dashboard and the ledger already use:
- page views: D1 `dash_hv` (pageviews with bot_like = 0, a visitor = one browser on one Pacific day). Barry's own
  browsers carry bot_like = 2 (the /self-exclude cookie) and are already out.
- /go/ clicks: D1 `dash_hc` (redirects a person made: tagged by an assistant, an outside referrer, or one of our pages
  the same browser opened; scanners, link checkers and our probes removed), with page, platform and brand.
- sales: D1 `sales` (Awin callback, CJ, Rakuten and impact.com syncs); a declined order and its correction row drop out.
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
    """Credited network orders (commission > 0, not declined), oldest first."""
    rows = q("SELECT ts, " + PT_SQL.format(c="ts") + " AS day, network, txn_id, advertiser, commission, sale, sub_id, "
             "event_date, voucher, click_time FROM sales WHERE commission > 0 AND txn_id NOT LIKE '%:declined' "
             f"AND ts >= '{safe(since)}' AND txn_id NOT IN (SELECT substr(txn_id, 1, length(txn_id) - 9) FROM sales "
             "WHERE txn_id LIKE '%:declined') ORDER BY ts", errors)
    seen, out = set(), []
    for r in rows:   # a network can send the same order twice under one id; keep the first
        if (r["network"], r["txn_id"]) not in seen:
            seen.add((r["network"], r["txn_id"]))
            out.append(r)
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
