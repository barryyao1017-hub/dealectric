#!/usr/bin/env python3.12
"""GoAffPro orders into D1 `sales`, read from the signed-in affiliate dashboard (2026-12-31, DLC-540).

GoAffPro's affiliate API needs a key that is confirmed with an emailed code; until that key exists the Worker's own sync
(worker/src/index.js pollGoaffpro) does nothing. This opens goaffpro.com/affiliate/orders in a background tab of the
Agent Chrome (signed in as barrryyao@gmail.com) and reads the answer the page itself gets from /v1/user/feed/orders,
asked for the last 35 days and 100 orders instead of this month's first 10. The sign-in token stays in the page: it is
never read or printed. One account covers every GoAffPro store we joined.

Rows use the Worker's ids (the order id; a cancelled order adds a negative "<id>:declined" row), so running both never
counts an order twice. Only the amounts, the store, the code and our sub_id are kept, never the buyer's address or browser.

    python3.12 tools/goaffsales.py            # the orders, nothing written
    python3.12 tools/goaffsales.py --store    # also write new ones to D1 (the daily update runs this)
Signed out: open https://goaffpro.com/login in the Agent Chrome and sign in through agent-vault (site goaffpro.com).
"""
from __future__ import annotations

import json
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit, urlencode

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "growth" / "evals")]
PAGE = "https://goaffpro.com/affiliate/orders"
DAYS, LIMIT = 35, 100


def _host(x: str) -> str:
    return re.sub(r"^www\.", "", (x or "").lower())


def brands() -> dict[str, str]:
    """Store host -> brand, from the GoAffPro links in the Worker's link map."""
    m = json.loads((ROOT / "worker/src/links-map.json").read_text())
    return {_host(urlsplit(v["url"]).netloc): v["brand"] for v in (m.get("links", m)).values()
            if isinstance(v, dict) and v.get("network") == "goaffpro" and v.get("brand")}


def read() -> tuple[list[dict] | None, str | None]:
    """(orders as GoAffPro returns them, error)."""
    import codesweep
    if not codesweep.browser_ok():
        return None, "no Agent Chrome on localhost:9222"
    now = datetime.now(timezone.utc)
    want = urlencode({"limit": LIMIT, "offset": 0, "created_at_min": f"{now - timedelta(days=DAYS):%Y-%m-%d}",
                      "created_at_max": f"{now + timedelta(days=2):%Y-%m-%d}"})
    tab = codesweep.Tab("about:blank")
    try:
        tab.call("Network.enable")
        tab.call("Fetch.enable", patterns=[{"urlPattern": "*/v1/user/feed/orders*", "requestStage": "Request"}])
        n, done, status = 50000, None, None

        def send(method, **params):
            nonlocal n
            n += 1
            tab.ws.send(json.dumps({"id": n, "method": method, "params": params}))
            return n
        send("Page.navigate", url=PAGE)
        tab.ws.settimeout(1)
        end = time.monotonic() + 30
        while time.monotonic() < end and not done:
            try:
                m = json.loads(tab.ws.recv())
            except Exception:  # noqa: BLE001  (one second without an event)
                continue
            p = m.get("params") or {}
            if m.get("method") == "Fetch.requestPaused":
                url = p["request"]["url"]
                args = {"url": url.split("?")[0] + "?" + want} if p["request"]["method"] == "GET" else {}
                send("Fetch.continueRequest", requestId=p["requestId"], **args)
            elif m.get("method") == "Network.responseReceived" and "/feed/orders" in p["response"]["url"] and p.get("type") != "Preflight":
                status, rid = p["response"]["status"], p["requestId"]
            elif m.get("method") == "Network.loadingFinished" and status and p.get("requestId") == rid:
                done = rid
        tab.ws.settimeout(30)
        tab._id = n + 1000
        if not done:
            href = tab.eval("location.href") or ""
            return None, ("GoAffPro is signed out in the Agent Chrome (sign in through agent-vault)" if "login" in href
                          else f"the orders page asked for no orders in 30 s (at {href[:60]})")
        body = tab.call("Network.getResponseBody", requestId=done)["body"]
    finally:
        tab.close()
    if status != 200:
        return None, f"GoAffPro's order feed answered {status}"
    orders = json.loads(body).get("orders")
    return (orders, None) if isinstance(orders, list) else (None, "GoAffPro's answer had no orders list")


def rows(orders: list[dict], names: dict[str, str]) -> list[dict]:
    """The `sales` rows of the orders, as the Worker's goaffproSales writes them."""
    out = []
    for o in orders:
        num = lambda v: float(v) if v not in (None, "") else None  # noqa: E731
        codes = list(dict.fromkeys(c for l in o.get("line_items") or [] for c in l.get("coupons") or []))
        base = {"ts": o["created_at"], "network": "goaffpro", "txn_id": str(o["id"]),
                "advertiser": names.get(_host(o.get("website"))) or o.get("store_name") or f"goaffpro {o.get('site_id')}",
                "commission": num(o.get("commission")), "sale": num(o.get("subtotal") if o.get("subtotal") is not None else o.get("total")),
                "currency": o.get("currency") or "USD", "sub_id": (o.get("sub_id") or "")[:200], "event_date": o["created_at"],
                "voucher": ",".join(codes)[:60]}
        out.append(base)
        if re.search(r"reject|cancel|declin|refund", o.get("status") or "", re.I) and base["commission"]:
            out.append({**base, "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"), "txn_id": base["txn_id"] + ":declined",
                        "commission": -base["commission"], "sale": None if base["sale"] is None else -base["sale"]})
    return out


def store(rs: list[dict]) -> tuple[list[dict], str | None]:
    """Write the rows D1 does not hold yet, then read them back. (new rows, error)."""
    import evallib as E
    held = lambda: E.d1_query("SELECT txn_id FROM sales WHERE network = 'goaffpro'")  # noqa: E731
    have, err = held()
    if err:
        return [], err
    ids = {str(r["txn_id"]) for r in have}
    new = [r for r in rs if r["txn_id"] not in ids]
    if not new:
        return [], None
    lit = lambda v: "NULL" if v is None else repr(v) if isinstance(v, float) else "'" + str(v).replace("'", "''") + "'"  # noqa: E731
    cols = list(new[0])
    _, err = E.d1_query(f"INSERT OR IGNORE INTO sales ({', '.join(cols)}) VALUES "
                        + ", ".join("(" + ", ".join(lit(r[c]) for c in cols) + ")" for r in new))
    if err:
        return [], err
    have, err = held()
    missing = {r["txn_id"] for r in new} - {str(r["txn_id"]) for r in have}
    return new, err or (f"not in the table after writing: {sorted(missing)}" if missing else None)


def sync() -> tuple[str, bool]:
    """(one line for the daily update, ok)."""
    try:
        orders, err = read()
        if err:
            return f"failed: {err}; NEW GOAFFPRO ORDERS ARE MISSING FROM THE SALES DASHBOARD", False
        rs = rows(orders, brands())
        new, err = store(rs)
        if err:
            return f"read {len(orders)} orders but the sales table was not updated: {err[:160]}", False
        return (f"ok; {len(orders)} orders in {DAYS} days, {len(new)} new"
                + (": " + "; ".join(f"{r['advertiser']} ${r['commission']:.2f} on ${r['sale'] or 0:.2f}" for r in new) if new else "")), True
    except Exception as e:  # noqa: BLE001  (a broken read never stops the update)
        return f"failed: {type(e).__name__}: {str(e)[:160]}", False


if __name__ == "__main__":
    if "--store" in sys.argv:
        line, ok = sync()
        print("GoAffPro:", line)
        sys.exit(0 if ok else 1)
    got, problem = read()
    if problem:
        sys.exit(f"GoAffPro: {problem}")
    for r in rows(got, brands()):
        print({k: r[k] for k in ("ts", "advertiser", "txn_id", "commission", "sale", "voucher", "sub_id")})
