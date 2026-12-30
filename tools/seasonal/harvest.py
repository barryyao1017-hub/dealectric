#!/usr/bin/env python3.12
"""Seasonal harvest (store check stage, Barry 2026-12-16; growth/seasonal/README.md): every sale our brands run or
announce, from the three places they publish one, filed under the shopping event it belongs to.

    python3.12 tools/seasonal/harvest.py run [--day D] [--awin] [--no-cj]   # read, classify, compare: writes nothing in src/
    python3.12 tools/seasonal/harvest.py status [--day D]                   # what was found and what the agent must look at
    python3.12 tools/seasonal/harvest.py apply [--day D] [--skip id,id]     # file the accepted phases in src/seasonal.json
    python3.12 tools/seasonal/harvest.py drop <brand> <phase id> --why "..."  # remove a phase that was wrong

Sources (all read-only):
  cj      CJ's link-search API: every promotion our joined advertisers publish (name, code, start, end).
  awin    Awin's My Offers list in a background tab of the Agent Chrome (signed in), same fields.
  store   the store check's own agent readers: each reader records the sale banner or sale page a US shopper sees on the
          brand's store (field store_sale in growth/storecheck/reader-brief.md), so the store visit we already make
          finds the brand's own events, which the networks often never list.
A network promotion counts as a sale phase when its name names an event (calendar words in src/seasonal.json) or it is a
short sale (45 days or less) with an end date; never-ending codes stay the codes' business (coupons.json). Offers whose
name says another market (EU, UK, FR, DE, CA, AU) are left out.

Flags for the store check's agent (status): a phase whose dates fall far outside its event's window, a store banner
with no end date, and an event filed as a plain brand sale that reads like a holiday. Scripts read; the agent decides
(apply --skip, drop).
"""
from __future__ import annotations

import datetime as _dt
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
import seasonal as S  # noqa: E402

DAYS = ROOT / "growth/seasonal"
OTHER_MARKET = re.compile(r"(^|[^a-z])(eu|uk|fr|de|ca|au|jp|europe|canada|australia|germany|france|italy|spain)([^a-z]|$)|€|£", re.I)
SHORT = 45


def opt(argv, k, default=None):
    return argv[argv.index(k) + 1] if k in argv and argv.index(k) + 1 < len(argv) else default


def day_dir(day: str) -> Path:
    d = DAYS / day
    d.mkdir(parents=True, exist_ok=True)
    return d


def brands_by_key() -> dict:
    import products as P
    out = {}
    for p in P.PRODUCTS:
        if p.get("program") and ":" in p["program"]:
            out.setdefault(p["program"].split(":", 1)[1], p["brand"])
    return out


def from_network(offers: list[dict], day: str, d: dict) -> tuple[list[dict], int, list[dict]]:
    names = brands_by_key()
    out, skipped, codes = [], 0, []
    for o in offers:
        brand = names.get(o["brand_key"])
        if not brand:
            continue
        text = f"{o.get('name', '')} {o.get('code', '')}"
        if OTHER_MARKET.search(o.get("name", "")):
            skipped += 1
            continue
        s, e = (o.get("start") or None), (o.get("end") or None)
        if e and e < day:
            continue
        eid = S.classify(text, d)
        if o.get("code"):
            codes.append({"brand": brand, "code": o["code"], "event": eid, "name": o.get("name", "")[:160], "end": e, "network": o["network"]})
            continue   # a code-only promotion is a code (cart test, coupons.json), not a sale a shopper gets without it
        short = bool(s and e and S.days_between(s, e) <= SHORT)
        if eid == "brand-sale" and not short:
            continue   # an evergreen code, not a sale event
        out.append({"brand": brand, "event": eid, "name": S.clean_name(o.get("name", ""), o.get("code") or "")[:160], "headline": "",
                    "start": s, "end": e, "url": "", "code": "", "source": o["network"]})
    return out, skipped, codes


READS_BACK = 3   # days; the same span an undated sale stays "on" unseen (seasonal.phase_state)


def from_store(day: str, d: dict) -> list[dict]:
    """store_sale fields from the store check's newest agent reads (growth/stock/<day>/agent-reads.jsonl), at most
    READS_BACK days old. Each phase carries the day it was read ("seen"), never the harvest's day: a store check that ends
    after midnight harvests a day later than it read, and on 12-23 that found no reads, so no banner was refreshed and
    63 undated Christmas sales would have been called ended on December 24 (2026-12-24)."""
    import products as P
    by_slug = {p["slug"]: p for p in P.PRODUCTS}
    days = [S.add_days(day, -n) for n in range(READS_BACK + 1)]
    read_day = next((x for x in days if (ROOT / "growth/stock" / x / "agent-reads.jsonl").exists()), None)
    out, seen = [], set()
    if not read_day:
        return out
    f = ROOT / "growth/stock" / read_day / "agent-reads.jsonl"
    for line in f.read_text().splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        ss = r.get("store_sale")
        p = by_slug.get(r.get("slug"))
        if not ss or not p or not isinstance(ss, dict) or not ss.get("name"):
            continue
        key = (p["brand"], ss["name"].strip().lower())
        if key in seen:
            continue
        seen.add(key)
        head = re.sub(r"^" + re.escape(ss["name"].strip()) + r"[^\w$%]*", "", (ss.get("headline") or "").strip(), flags=re.I)   # not the name twice
        eid = S.classify(f"{ss.get('name', '')} {ss.get('headline', '')}", d)
        out.append({"brand": p["brand"], "event": eid, "name": S.clean_name(ss["name"], ss.get("code") or "")[:160], "headline": S.clean_name(head, ss.get("code") or "")[:160],
                    "start": ss.get("start") or None, "end": ss.get("end") or None, "url": ss.get("url") or "", "code": ss.get("code") or "",
                    "source": "store", "seen": read_day, "announced": bool(ss.get("announced")), "evidence": (ss.get("evidence") or "")[:200]})
    return out


def compare(cands: list[dict], day: str, d: dict) -> list[dict]:
    for c in cands:
        c["cycle"] = S.cycle_for(c["event"], c.get("start") or day, d)
        c["id"] = S.phase_id(c["brand"], c["event"], c["cycle"], c["name"])
        old = next((p for p in d["brands"].get(c["brand"], []) if p["id"] == c["id"]), None)
        c["change"] = "new" if not old else ("changed" if any((old.get(k) or None) != (c.get(k) or None) for k in ("start", "end", "headline", "code")) else "same")
        flags = []
        cyc = ((d["events"].get(c["event"]) or {}).get("cycles") or {}).get(c["cycle"]) or {}
        if cyc.get("start") and c.get("start") and abs(S.days_between(cyc["start"], c["start"])) > 40:
            flags.append(f"starts {c['start']}, far from the {c['event']} window ({cyc['start']})")
        if c["source"] == "store" and not c.get("end") and not c.get("announced"):
            flags.append("store banner with no end date (shown as 'no end date given' and dropped after 3 days unseen)")
        if c["event"] == "brand-sale" and re.search(r"sale|deal|off", c["name"], re.I) and re.search(r"day|season|week|festival", c["name"], re.I):
            flags.append("filed as a plain brand sale but the name reads like an event: check the calendar words")
        c["flags"] = flags
    # one candidate per id (a network and the store can both report a sale): the store's dates win, then the network's
    best: dict[str, dict] = {}
    for c in cands:
        k = c["id"]
        if k not in best or (c["source"] == "store" and best[k]["source"] != "store"):
            if k in best:
                for f in ("start", "end", "code", "headline", "url"):
                    c[f] = c.get(f) or best[k].get(f)
            best[k] = c
    return list(best.values())


def _rec(kind: str, row, name=None) -> None:
    """Flywheel recording (tools/rec.py, DLC-517): save what this run saw. A no-op without the .dlx-record marker."""
    try:
        import rec
        rec.rec(kind, row, name)
    except Exception:  # noqa: BLE001
        pass


def cmd_run(argv) -> int:
    day = opt(argv, "--day") or S.today()
    d = S.load()
    offers, errs = [], []
    if "--no-cj" not in argv:
        try:
            import bfcm_offers as B
            offers += B.cj()
        except Exception as e:  # noqa: BLE001
            errs.append(f"cj: {e}")
    if "--awin" in argv:
        try:
            import bfcm_offers as B
            offers += B.awin()
        except BaseException as e:  # noqa: BLE001  (SystemExit when Awin is signed out)
            errs.append(f"awin: {e}")
    _rec("sale-offers", {"day": day, "errors": errs, "offers": offers})   # recording: only the candidates drawn from these were kept
    net, other, codes = from_network(offers, day, d)
    store = from_store(day, d)
    if not store:
        errs.append(f"store: no sale banner in the store check's reads of the last {READS_BACK} days, so undated sales will lapse")
    cands = compare(net + store, day, d)
    out = {"day": day, "errors": errs, "offers_read": len(offers), "other_market_skipped": other,
           "store_reads": len(store), "candidates": cands, "codes": codes}
    (day_dir(day) / "harvest.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(summary(out))
    return 0 if not errs else 2


def summary(h: dict) -> str:
    c = h["candidates"]
    by = {}
    for x in c:
        by.setdefault(x["event"], []).append(x)
    lines = [f"seasonal harvest {h['day']}: {h['offers_read']} network offers read ({h['other_market_skipped']} for other markets left out), "
             f"{h['store_reads']} store sale banners; {len(c)} sale phases: "
             f"{sum(1 for x in c if x['change'] == 'new')} new, {sum(1 for x in c if x['change'] == 'changed')} changed"]
    for e, xs in sorted(by.items()):
        lines.append(f"  {e}: " + "; ".join(f"{x['brand']} {x['name'][:50]} ({S.span(x)}, {x['source']}{', ' + x['change'] if x['change'] != 'same' else ''})" for x in xs[:8])
                     + (f"; +{len(xs) - 8} more" if len(xs) > 8 else ""))
    import bfcm_offers as B   # codes are the coupon pipeline's: a sale's code is never printed until it passes a cart test
    newc = sorted({f"{x['brand']} {x['code']} ({x['event']}{', to ' + x['end'] if x.get('end') else ''})"
                   for x in c + h.get("codes", []) if x.get("code") and x["code"].upper() not in B.HAVE})
    if newc:
        lines.append(f"  NEW CODES not in coupons.json ({len(newc)}; cart-test and onboard them as the inbox does, or leave them): " + ", ".join(newc[:15]))
    fl = [x for x in c if x["flags"]]
    if fl:
        lines.append(f"  CHECK ({len(fl)}): " + " | ".join(f"{x['id']} {x['brand']} {x['name'][:40]}: {'; '.join(x['flags'])}" for x in fl[:12]))
    for e in h.get("errors") or []:
        lines.append(f"  ERROR {e}")
    return "\n".join(lines)


def cmd_status(argv) -> int:
    day = opt(argv, "--day") or S.today()
    f = DAYS / day / "harvest.json"
    if not f.exists():
        print(f"no harvest for {day}: run `harvest.py run` first")
        return 1
    print(summary(json.loads(f.read_text())))
    return 0


def same_sale(c: dict, ps: list[dict]) -> dict | None:
    """The sale already on file that the store has only renamed ("Christmas Sales" / "2026 Christmas Sales"): same event
    and cycle, same headline once punctuation is dropped. Filed apart, a page listed it twice, once with its end date and
    once with "no end date given" (LONGER, blind audit 12-24; about ten brands had such pairs)."""
    norm = lambda s: re.sub(r"[^a-z0-9%$]+", "", (s or "").lower())
    h = norm(c.get("headline"))
    if len(h) < 6:
        return None
    return next((p for p in ps if p.get("event") == c["event"] and p.get("cycle") == c["cycle"] and norm(p.get("headline")) == h), None)


def cmd_apply(argv) -> int:
    day = opt(argv, "--day") or S.today()
    skip = set((opt(argv, "--skip") or "").split(",")) - {""}
    f = DAYS / day / "harvest.json"
    if not f.exists():
        print(f"no harvest for {day}: run `run.py seasonal` (or `harvest.py run`) first; nothing filed")
        return 1
    h = json.loads(f.read_text())
    d = S.load()
    n = 0
    for c in h["candidates"]:
        if c["id"] in skip:
            continue
        ps = d["brands"].setdefault(c["brand"], [])
        old = next((p for p in ps if p["id"] == c["id"]), None) or same_sale(c, ps)
        if old:
            c["id"] = old["id"]
        rec = {k: c.get(k) for k in ("id", "event", "cycle", "name", "headline", "start", "end", "url", "code", "source") if c.get(k) not in (None, "")}
        if c.get("announced"):
            rec["announced"] = True
        # A banner that no longer prints its dates keeps the ones on file; an end date the sale has outlived is dropped.
        for k in ("start", "end"):
            if old and old.get(k) and not rec.get(k) and (k == "start" or old[k] >= (c.get("seen") or day)):
                rec[k] = old[k]
        rec["seen"] = max(c.get("seen") or day, (old or {}).get("seen") or "")   # the day it was read, never moved back
        rec["first_seen"] = (old or {}).get("first_seen") or day
        if old:
            old.clear()
            old.update(rec)
        else:
            ps.append(rec)
        n += 1
    # a phase that ended more than 60 days ago leaves the file (its pages have been retired by then)
    for b in list(d["brands"]):
        d["brands"][b] = [p for p in d["brands"][b] if not (p.get("end") and S.days_between(p["end"], day) > 60)]
        if not d["brands"][b]:
            d["brands"].pop(b)
    d["checked"] = max(day, d.get("checked") or "")
    S.save(d)
    print(f"seasonal: {n} phases filed in src/seasonal.json ({len(skip)} skipped by the agent); "
          f"{sum(len(v) for v in d['brands'].values())} phases on file for {len(d['brands'])} brands")
    return 0


def cmd_drop(argv) -> int:
    brand, pid = argv[0], argv[1]
    why = opt(argv, "--why") or ""
    d = S.load()
    before = len(d["brands"].get(brand, []))
    d["brands"][brand] = [p for p in d["brands"].get(brand, []) if p["id"] != pid]
    S.save(d)
    print(f"dropped {before - len(d['brands'][brand])} phase(s) of {brand}: {why}")
    return 0


def main() -> int:
    a = sys.argv[1:]
    cmd = a[0] if a else "status"
    return {"run": cmd_run, "status": cmd_status, "apply": cmd_apply, "drop": cmd_drop}[cmd](a[1:])


if __name__ == "__main__":
    sys.exit(main())
