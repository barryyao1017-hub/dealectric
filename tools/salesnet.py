#!/usr/bin/env python3.12
"""Net the networks' corrections out of D1 `sales` rows, in one place (DLC-515, 2026-12-30).

A network takes an order back in one of four shapes, and every reader of `sales` has to treat them alike:

    Awin        a second row `<txn_id>:declined` with the amounts negated          -> the order earns nothing
    impact.com  a second row `<id>:REVERSED` with the amounts negated              -> the order earns nothing
    Rakuten     a later row `<etransaction_id>:<sku>:<process_date>` with negative amounts
    CJ          a later row under its own commission id with negative amounts, same order time and sub-ID

Before this, the readers kept every row with commission > 0 and dropped only Awin's declined orders, so an order a
network had reversed stayed in earnings (CJ 3904957468, $31.06, reversed 2026-11-30).

    kept, corrections = net(rows)

`kept` is the orders that still earn, oldest first, each with its commission and sale after its corrections (a partial
correction lowers them; a full one drops the order). `corrections` is every negative or suffixed row with the order it
was matched to (the same network and, for CJ, the same advertiser, order time and sub-ID), or `original: None` when no
order was found: an unmatched correction changes nothing, so the caller can flag it. `excess` is what a correction took
back beyond what its order still earned (0 normally); it lowers nothing, so the caller flags that too. Pure: no I/O, the input rows are not changed.
"""
from __future__ import annotations

SUFFIXES = (":declined", ":REVERSED")
EPS = 0.005


def _f(v) -> float:
    try:
        return float(v or 0)
    except (TypeError, ValueError):
        return 0.0


def is_correction(r: dict) -> bool:
    return str(r.get("txn_id") or "").endswith(SUFFIXES) or _f(r.get("commission")) < 0


def _rakuten_key(txn_id: str) -> str:
    """etransaction_id:sku, without the process date the Worker appends."""
    return txn_id.rsplit(":", 1)[0] if txn_id.count(":") >= 2 else ""


def net(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    rows = sorted((dict(r) for r in rows), key=lambda r: str(r.get("ts") or ""))
    orders, seen = [], set()
    for r in rows:
        key = (r.get("network"), str(r.get("txn_id") or ""))
        if is_correction(r) or _f(r.get("commission")) <= 0 or key in seen:   # a network can send one order twice
            continue
        seen.add(key)
        orders.append(r)
    by_id = {(o.get("network"), str(o.get("txn_id") or "")): o for o in orders}
    left = {id(o): _f(o.get("commission")) for o in orders}   # what each order still earns
    corrections, done = [], set()
    for c in rows:
        if not is_correction(c):
            continue
        tid, netw = str(c.get("txn_id") or ""), c.get("network")
        if (netw, tid) in done:
            continue
        done.add((netw, tid))
        orig, whole = None, False
        suf = next((s for s in SUFFIXES if tid.endswith(s)), None)
        if suf:
            orig, whole = by_id.get((netw, tid[: -len(suf)])), True
        elif netw == "rakuten" and _rakuten_key(tid):
            orig = next((o for o in orders if o.get("network") == netw and _rakuten_key(str(o.get("txn_id") or "")) == _rakuten_key(tid)
                         and left[id(o)] > EPS and str(o.get("ts") or "") <= str(c.get("ts") or "")), None)
        elif c.get("event_date"):
            same = [o for o in orders if o.get("network") == netw and o.get("event_date") == c.get("event_date")
                    and (o.get("advertiser") or "") == (c.get("advertiser") or "")   # never another brand's order (12-30 review)
                    and (o.get("sub_id") or "") == (c.get("sub_id") or "") and left[id(o)] > EPS
                    and str(o.get("ts") or "") <= str(c.get("ts") or "")]
            # the order this row negates exactly, else the oldest one it can come off
            orig = next((o for o in same if abs(left[id(o)] + _f(c.get("commission"))) <= EPS), None) or (same[0] if same else None)
        excess = 0.0   # what the correction takes back beyond what its order still earned
        if orig is not None:
            if whole:
                left[id(orig)] = 0.0
            else:
                after = round(left[id(orig)] + _f(c.get("commission")), 4)
                excess, left[id(orig)] = (round(-after, 4), 0.0) if after < -EPS else (0.0, after)
                if orig.get("sale") is not None and c.get("sale") is not None:
                    orig["sale"] = round(_f(orig.get("sale")) + _f(c.get("sale")), 4)
        corrections.append({**c, "original": None if orig is None else str(orig.get("txn_id")),
                            "original_ts": None if orig is None else orig.get("ts"), "excess": excess})
    kept = []
    for o in orders:
        if left[id(o)] > EPS:
            o["commission"] = left[id(o)]
            kept.append(o)
    return kept, corrections


if __name__ == "__main__":   # python3.12 tools/salesnet.py : what the corrections in D1 do to the orders, read only
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "growth/evals"))
    import evallib as E
    rows, err = E.d1_query("SELECT ts, network, txn_id, advertiser, commission, sale, sub_id, event_date FROM sales ORDER BY ts")
    if err:
        raise SystemExit(err)
    kept, cors = net(rows)
    pos = [r for r in rows if _f(r.get("commission")) > 0 and not str(r.get("txn_id")).endswith(SUFFIXES)]
    print(f"{len(rows)} rows; {len(pos)} with commission > 0 (${sum(_f(r['commission']) for r in pos):,.2f}); "
          f"{len(kept)} orders still earn (${sum(_f(r['commission']) for r in kept):,.2f}); {len(cors)} corrections")
    for c in cors:
        print(f"  {str(c.get('ts'))[:10]} {c.get('network')} {c.get('txn_id')} {c.get('advertiser')} {_f(c.get('commission')):+.2f}"
              f" -> {c['original'] or 'NO ORDER FOUND'}")
