"""Which cart checks the daily store check runs, and in what order (growth/storecheck/README.md, "Check order").

Every live code is still tested on every product it applies to, every day: the pages say "tested daily, last passed
<date>" per product, and that date has to stay true. What changes against tools/codesweep.py's plan is the order
within a store, so the checks that matter most are answered before a store starts limiting, and three trims:

  1. products with a buy-link click or a sale in the last 30 days, on the code their buy line shows;
  2. pairs never tested, and products whose store price moved since the record was written;
  3. pairs the cart refused at their last test;
  4. pairs left unanswered at the last run;
  5. the other codes on the products in 1;
  6. everything else, the pair tested longest ago first.

Trims: a product the store read just found unavailable is not cart-checked (the cart could only say "sold out"); a
pair on the code's `excluded` list (refused twice running while the code passed elsewhere) is re-tested once a week,
not daily; and a store with a `budget` in growth/storecheck/stores.json (one that limits us: ALLPOWERS) gets only that
many checks a day, taken from the top of the order, so its tail rotates, oldest first. Every code keeps at least one
check a day whatever the budget.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
import codesweep as C  # noqa: E402

CODES_DIR = ROOT / "growth" / "codes"
STORES = ROOT / "growth" / "storecheck" / "stores.json"
CONTROL_EVERY_DAYS = 30


def verdict(r: dict) -> str:
    """accepted | refused | inconclusive (could not be put in the cart) | unanswered | error, for one logged row."""
    if r.get("inconclusive"):
        return "inconclusive"
    if r.get("unanswered"):
        return "unanswered"
    if r.get("error"):
        return "error"
    return "accepted" if r.get("applicable") else "refused"


def rows_of(day: str) -> list[dict]:
    f = CODES_DIR / f"{day}-checks.jsonl"
    out = []
    if f.exists():
        for line in f.read_text(encoding="utf-8").split("\n"):
            if line.strip():
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
    return out


def latest(rows: list[dict]) -> dict:
    """{(brand, code, url, qty): the pair's newest row}; control rows left out."""
    out: dict = {}
    for r in rows:
        if r.get("control"):
            continue
        k = (r["brand"], r["code"], r["url"], r.get("qty") or 1)
        if k not in out or r.get("checked_at", "") >= out[k].get("checked_at", ""):
            out[k] = r
    return out


def last_run(today: str, back: int = 10) -> tuple[str | None, dict]:
    """(day, {pair key: verdict}) for the newest earlier day that has a checks file."""
    d0 = dt.date.fromisoformat(today)
    for i in range(1, back + 1):
        day = (d0 - dt.timedelta(days=i)).isoformat()
        rows = rows_of(day)
        if rows:
            return day, {k: verdict(r) for k, r in latest(rows).items()}
    return None, {}


def stores_cfg() -> dict:
    return json.loads(STORES.read_text()) if STORES.exists() else {}


def weekly_due(key: tuple, today: str) -> bool:
    h = int(hashlib.sha1("|".join(map(str, key)).encode()).hexdigest(), 16)
    return h % 7 == dt.date.fromisoformat(today).weekday()


def plan(codes: list[dict], today: str, reads: dict | None = None, demand: set | None = None) -> tuple[list[dict], dict]:
    """(checks in run order, stats). reads: {slug: today's store read}; demand: slugs clicked or sold in 30 days."""
    reads, demand, cfg = reads or {}, demand or set(), stores_cfg()
    by_code = {(c["brand"], c["code"]): c for c in codes}
    prev_day, prev = last_run(today)
    pairs = C.plan_checks(codes)
    tested: dict = {}   # (brand, code, slug) -> newest test on record
    for c in codes:
        for t in c.get("tests") or []:
            k = (c["brand"], c["code"], t["product"])
            if k not in tested or t["date"] > tested[k]["date"]:
                tested[k] = t
    shown: dict = {}    # slug -> the code whose recorded saving on it is largest (the one its buy line shows)
    for (brand, code, slug), t in tested.items():
        if t.get("discount", 0) > 0 and (slug not in shown or t["discount"] > shown[slug][1]):
            shown[slug] = (code, t["discount"])
    stats = {"pairs": len(pairs), "sold_out_skipped": 0, "excluded_waiting": 0, "over_budget": 0, "groups": {}, "prev_day": prev_day}
    per_store: dict = {}
    for ch in pairs:
        c = by_code[(ch["brand"], ch["code"])]
        key = (ch["brand"], ch["code"], ch["url"], ch["qty"])
        rd = reads.get(ch["slug"]) or {}
        if rd.get("v_avail") is False:
            stats["sold_out_skipped"] += 1
            continue
        t = tested.get((ch["brand"], ch["code"], ch["slug"]))
        was = prev.get(key)
        price = C.BY_SLUG[ch["slug"]].get("price")
        moved = rd.get("v_price") is not None and price is not None and abs(float(rd["v_price"]) - float(price)) >= 0.01
        if any(x.get("slug") == ch["slug"] for x in c.get("excluded") or []):
            if not weekly_due(key, today):
                stats["excluded_waiting"] += 1
                continue
            g = 6
        elif ch["slug"] in demand and shown.get(ch["slug"], (ch["code"],))[0] == ch["code"]:
            g = 1
        elif t is None or moved:
            g = 2
        elif was == "refused" or (was is None and t.get("discount", 0) <= 0):
            g = 3
        elif was in ("unanswered", "error"):
            g = 4
        elif ch["slug"] in demand:
            g = 5
        else:
            g = 6
        ch = {**ch, "group": g, "last_test": (t or {}).get("date") or ""}
        per_store.setdefault(C.store_of(ch["url"])[1], []).append(ch)
    checks = []
    for host, items in per_store.items():
        items.sort(key=lambda x: (x["group"], x["last_test"], x["slug"], x["code"]))
        budget = (cfg.get(host) or {}).get("budget")
        take = items if not budget else items[:int(budget)]
        if budget:
            have = {(x["brand"], x["code"]) for x in take}
            for x in items[int(budget):]:   # every code keeps one check a day, whatever the budget
                if (x["brand"], x["code"]) not in have:
                    take.append(x)
                    have.add((x["brand"], x["code"]))
            stats["over_budget"] += len(items) - len(take)
        for x in take:
            stats["groups"][str(x["group"])] = stats["groups"].get(str(x["group"]), 0) + 1
        checks += take
    stats["planned"] = len(checks)
    stats["stores"] = len(per_store)
    return checks, stats


def control_hosts(checks: list[dict], today: str) -> set:
    """Stores that get the made-up control code this run: new ones, and each store once every CONTROL_EVERY_DAYS."""
    cfg = stores_cfg()
    due = set()
    for ch in checks:
        host = C.store_of(ch["url"])[1]
        last = (cfg.get(host) or {}).get("control_rejected")
        if not last or (dt.date.fromisoformat(today) - dt.date.fromisoformat(last)).days >= CONTROL_EVERY_DAYS:
            due.add(host)
    return due


def note_controls(rows: list[dict], today: str) -> None:
    """Record each store whose control code was rejected today (the proof its cart refuses a bad code)."""
    cfg = stores_cfg()
    for r in rows:
        if r.get("control") and verdict(r) == "refused":
            cfg.setdefault(r["store"], {})["control_rejected"] = today
    STORES.parent.mkdir(parents=True, exist_ok=True)
    STORES.write_text(json.dumps(cfg, indent=1, sort_keys=True) + "\n")
