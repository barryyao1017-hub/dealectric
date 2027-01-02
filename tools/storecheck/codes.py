"""Fold the day's cart answers into src/coupons.json for the daily store check (growth/storecheck/README.md).

The script records what the stores answered; it never retires a code. For each code:
- accepted on at least one product: every answer is recorded (a product it was refused on stops showing it at the next
  build, as before), the strike count is cleared, and a pair refused at two tests running joins the code's `excluded`
  list (re-tested weekly; an accept takes it off);
- refused on every product it was tried on, with no check left unanswered: a strike. Its answers are held back, so
  the pages keep its last passing date, and it is listed as a candidate for the agent, who re-tests it and retires it
  (`run.py retire`) or leaves it;
- refused on some, others unanswered: nothing changes today (never a strike on a partial answer).
A store whose made-up control code was ACCEPTED proves nothing that day: its answers are dropped and listed. A control
that went unanswered discards nothing.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import codes_merge  # noqa: E402
import plan as P  # noqa: E402

COUPONS = ROOT / "src" / "coupons.json"


def load() -> dict:
    return json.loads(COUPONS.read_text(encoding="utf-8"))


def save(data: dict) -> None:
    with open(COUPONS, "w", encoding="utf-8") as f:
        f.write('{\n "_notes": ' + json.dumps(data["_notes"], ensure_ascii=False) + ',\n "checked": ' + json.dumps(data["checked"]) + ',\n "codes": [\n')
        f.write(",\n".join("  " + json.dumps(c, ensure_ascii=False) for c in data["codes"]) + "\n ]\n}\n")


def _merge_rows(rows: list[dict]) -> None:
    if not rows:
        return
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    try:
        codes_merge.main([f.name])
    finally:
        Path(f.name).unlink(missing_ok=True)


def silent_days(brand: str, code: str, today: str, back: int = 7) -> int:
    """How many days running, today included, the code was checked and got no answer at all."""
    d0, n = dt.date.fromisoformat(today), 0
    for i in range(back):
        rows = [r for r in P.rows_of((d0 - dt.timedelta(days=i)).isoformat()) if not r.get("control") and r["brand"] == brand and r["code"] == code]
        if not rows:
            if i == 0:
                continue
            break
        if any(P.verdict(r) in ("accepted", "refused") for r in rows):
            break
        n += 1
    return n


def settle(rows: list[dict], today: str) -> dict:
    """Record today's answers (see the module text) and return what the agent has to look at."""
    data = load()
    by_key = {(c["brand"], c["code"]): c for c in data["codes"]}
    slug_of = {p["url"]: p["slug"] for p in codes_merge.PRODUCTS}
    bad_stores = sorted({r["store"] for r in rows if r.get("control") and r.get("applicable")})
    newest = {k: r for k, r in P.latest(rows).items() if r["store"] not in bad_stores}
    out = {"accepted": 0, "refused": 0, "inconclusive": 0, "unanswered": 0, "bad_stores": bad_stores, "candidates": [],
           "partial": [], "newly_refused": [], "excluded_added": [], "excluded_cleared": [], "silent": []}
    keep: list[dict] = []
    for key, c in by_key.items():
        mine = [r for k, r in newest.items() if (k[0], k[1]) == key]
        if not mine:
            continue
        v = {x: [r for r in mine if P.verdict(r) == x] for x in ("accepted", "refused", "inconclusive", "unanswered", "error")}
        out["accepted"] += len(v["accepted"]); out["refused"] += len(v["refused"])
        out["inconclusive"] += len(v["inconclusive"]); out["unanswered"] += len(v["unanswered"]) + len(v["error"])
        if v["accepted"]:
            c.pop("fail_streak", None)
            keep += v["accepted"] + v["refused"]
            old = {(t["product"], t.get("qty", 1)): t for t in c.get("tests") or []}
            excl = [x for x in c.get("excluded") or []]
            for r in v["refused"]:
                slug = slug_of.get(r["url"])
                o = old.get((slug, r.get("qty") or 1))
                if o and o.get("discount", 0) > 0:
                    out["newly_refused"].append({"brand": key[0], "code": key[1], "slug": slug, "last_passed": o["date"]})
                if o and o.get("discount", 0) <= 0 and o["date"] < today and not any(x["slug"] == slug for x in excl):
                    excl.append({"slug": slug, "since": o["date"],
                                 "reason": f"refused in the cart on {o['date']} and {today} while the code passed on other products"})
                    out["excluded_added"].append({"brand": key[0], "code": key[1], "slug": slug})
            for r in v["accepted"]:
                slug = slug_of.get(r["url"])
                if any(x["slug"] == slug for x in excl):
                    excl = [x for x in excl if x["slug"] != slug]
                    out["excluded_cleared"].append({"brand": key[0], "code": key[1], "slug": slug})
            if excl:
                c["excluded"] = excl
            else:
                c.pop("excluded", None)
        elif v["refused"]:
            if v["unanswered"] or v["error"]:
                out["partial"].append({"brand": key[0], "code": key[1], "refused": len(v["refused"]), "unanswered": len(v["unanswered"]) + len(v["error"])})
                continue
            if c.get("last_failed_at") != today:
                c["fail_streak"] = int(c.get("fail_streak") or 0) + 1
                c["last_failed_at"] = today
            out["candidates"].append({"brand": key[0], "code": key[1], "strikes": c["fail_streak"], "refused_on": len(v["refused"]),
                                      "exclusive": bool(c.get("exclusive")), "expires": c.get("expires"),
                                      "last_passed": max((t["date"] for t in c.get("tests") or [] if t.get("discount", 0) > 0), default=None)})
        if not (v["accepted"] or v["refused"]):
            n = silent_days(key[0], key[1], today)
            if n >= 3:
                out["silent"].append({"brand": key[0], "code": key[1], "days": n})
    extra = {k: {f: c.get(f) for f in ("fail_streak", "last_failed_at", "excluded") if f in c} for k, c in by_key.items()}
    save(data)
    _merge_rows(keep)
    data = load()
    for c in data["codes"]:   # codes_merge keeps unknown fields; this guards the three this module owns
        for f, val in extra.get((c["brand"], c["code"]), {}).items():
            c[f] = val
    if keep:
        data["checked"] = max(r["checked_at"][:10] for r in keep)
    save(data)
    return out


def retire(brand: str, code: str, reason: str, today: str, rows: list[dict]) -> dict:
    """The agent's decommission: the code leaves every page at the next build. Its refusals of today are recorded."""
    data = load()
    c = next((x for x in data["codes"] if x["brand"] == brand and x["code"] == code), None)
    if not c:
        raise SystemExit(f"no code {brand} {code} in src/coupons.json")
    was = c.get("result")
    mine = [r for r in P.latest(rows).values() if r["brand"] == brand and r["code"] == code and P.verdict(r) in ("accepted", "refused")]
    if any(P.verdict(r) == "accepted" for r in mine):
        raise SystemExit(f"{brand} {code} was accepted on a product today; not retired. Leave it, or settle again.")
    save(data)
    _merge_rows(mine)
    data = load()
    c = next(x for x in data["codes"] if x["brand"] == brand and x["code"] == code)
    c["result"] = "rejected"
    c["retired_at"] = today
    c["retired_reason"] = reason
    order = {"works": 0, "rejected": 1, "inconclusive": 2, "pending": 3}
    data["codes"].sort(key=lambda x: (order.get(x["result"], 4), not x.get("publish"), x["brand"], x["code"].upper()))
    save(data)
    return {"brand": brand, "code": code, "was": was, "exclusive": bool(c.get("exclusive")), "expires": c.get("expires"), "recorded": len(mine)}


def offers() -> dict:
    """{slug: (code or None, saving, price after)} as the build would show it right now (src/build.py's own rule)."""
    import build as B
    B.COUPONS = load()
    out = {}
    for p in B.PRODUCTS:
        if p.get("price") is None:
            continue
        c, s, after, _ = B.best_offer(p)
        out[p["slug"]] = (c["code"] if c else None, round(float(s or 0), 2), after)
    return out


def offer_changes(before: dict, after: dict, today: str) -> dict:
    """{slug: [sentence for the page reread]} where the code a product shows changed or went away."""
    ch = {}
    for slug, (code0, s0, _) in before.items():
        code1, s1, a1 = after.get(slug, (None, 0, None))
        if code0 == code1:
            continue
        if code0 and not code1:
            ch[slug] = [f"discount code: {code0} (${s0:.2f} off) no longer applies to this product (the store's cart refused it, {today}); "
                        f"no code applies to it now, so any 'with code' price, saving or code name for it on the page is out of date"]
        elif code0 and code1:
            ch[slug] = [f"discount code: {code0} (${s0:.2f} off) no longer applies to this product ({today}); the code it shows now is "
                        f"{code1} (${s1:.2f} off, ${a1:.2f} after the code)"]
        else:
            ch[slug] = [f"discount code: {code1} now applies to this product (${s1:.2f} off, ${a1:.2f} after the code; accepted in the store's cart {today})"]
    return ch
