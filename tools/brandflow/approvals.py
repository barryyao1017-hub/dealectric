#!/usr/bin/env python3.12
"""The approval-to-code pipeline (Barry 2026-12-20): every program we are approved on is onboarded and asked for a
Dealectric code, whether or not an approval email came.

    python3.12 tools/brandflow/approvals.py [--pull]     # --pull refreshes the four networks' lists first

It reads the networks' own state (growth/brandflow/supply/*.json, refreshed by supply.py pull), src/links.json,
src/coupons.json, every code ask we sent (growth/inbox/sent.jsonl, mail and Impact messages since 12-18;
growth/inbox/asks-before-1218.json, the Gmail asks before it; the round-4 record
growth/outreach/2026-11-28-code-asks/sent.json in the main checkout) and growth/brandflow/pipeline_skip.json, and
puts each joined program in one stage:

    code_to_onboard  the brand sent a code (round-4 record) that src/coupons.json does not hold -> cart-test, onboard
    in_thread      a reply or a live conversation             -> the inbox answers the thread; no blind follow-up
    onboard        approved, no src/links.json entry yet      -> links.json, tools/onboard.py, records, publish
    ask            linked, no Dealectric code, never asked    -> code ask (mail to a sourced address, or Impact message)
    follow_up      no reply, last touch 7+ days ago (30+ after the second follow-up) -> follow-up with new evidence
    waiting        asked under 7 days ago
    has_code       a working code on file that the brand issued to Dealectric, exclusive or shared, and not expired
    skipped        in pipeline_skip.json, with the reason (a brand that said no, out of scope, ...)

has_code is not the end (since 2026-12-25). A brand that holds a code is checked for three more kinds of work, and
its stage is the first that applies (the row's "work" lists all of them):

    renew            a Dealectric code ends within 21 days and no code-upkeep, follow-up, match-request or renewal
                     mail went to the brand in the last 10 days -> renewal ask, asking first for no end date
    match_follow_up  a match request sent 7+ days ago, nothing sent to the brand since and no reply from it recorded
                     in growth/inbox/handled.jsonl -> one follow-up in the thread (check the brand's mail first)
    needs_records    a linked program (not "unused") with 0 own, non-retired records in src/products.py, on any
                     network or portal -> queue a page-flow order (tools/pageflow/orders.py, kind coverage or
                     cluster) or write a pipeline_skip.json line with the reason. An open or taken order for the brand
                     settles it; so does one that ended in the last 30 days, even with nothing built
                     ("records_order_ended"), so the same order is not filed again every day.

Portal programs (GoAffPro, BixGrow, Partnerize, ...) get a row only as has_code or one of the three stages above, never
as ask or follow_up: their asks went through portal forms no log holds, so a blind ask could repeat one. Programs on
the four networks keep their ask-side stage when they have no records; they carry "records": 0 and are printed under
needs_records as "stage kept". Programs with 1-2 records are listed as advisory ("few_records").

It writes growth/brandflow/pipeline.json and prints the work list. The daily inbox routine works it every day with
no cap (Barry 12-20: "onboard as many as possible, so far as tokens allow"); the weekly brand flow reports it. Only
programs the classifier calls US electronics brands, or that are already in links.json, are listed.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import classify  # noqa: E402

PIPE = C.DATA / "pipeline.json"
SKIP = C.DATA / "pipeline_skip.json"
SENT = C.ROOT / "growth" / "inbox" / "sent.jsonl"
GMAIL_ASKS = C.ROOT / "growth" / "inbox" / "asks-before-1218.json"
ROUND4 = Path.home() / "Desktop" / "dealectric" / "growth" / "outreach" / "2026-11-28-code-asks" / "sent.json"
FOLLOW_UP_DAYS = 7
ASK_KINDS = {"code-ask", "follow-up", "match-request"}
HANDLED = C.ROOT / "growth" / "inbox" / "handled.jsonl"
ORDERS = C.ROOT / "growth" / "pageflow" / "orders.json"
NETS = ("awin", "cj", "rakuten", "impact")     # the networks whose joined lists we read; anything else is a portal
RENEW_DAYS = 21                                 # a renewal ask goes out this long before a code's end date
RENEW_QUIET_DAYS = 10                           # ... unless one of RENEW_KINDS went to the brand this recently
RENEW_KINDS = {"code-upkeep", "follow-up", "match-request", "renewal"}
FEW_RECORDS = 2                                 # 1-2 records: advisory only
REORDER_DAYS = 30                               # an order that ended without records settles the row this long
FREE_MAIL = {"gmail.com", "163.com", "qq.com", "outlook.com", "hotmail.com", "126.com", "yahoo.com", "foxmail.com"}


def _codes() -> dict:
    out: dict = {}
    for c in json.load(open(C.ROOT / "src" / "coupons.json"))["codes"]:
        if c.get("expires") and c["expires"] < C.today():
            continue
        ours = c.get("exclusive") or (c.get("publish") and "for Dealectric" in (c.get("source") or ""))
        if ours and c.get("result") == "works" and not c.get("retired_at"):
            out.setdefault(C.norm(c["brand"]), []).append(c["code"])
    return out


def _ending(today: dt.date) -> dict:
    """norm(brand) -> [{code, expires, days}] for working Dealectric codes that end within RENEW_DAYS."""
    out: dict = {}
    for c in json.load(open(C.ROOT / "src" / "coupons.json"))["codes"]:
        ours = c.get("exclusive") or (c.get("publish") and "for Dealectric" in (c.get("source") or ""))
        if not (ours and c.get("result") == "works" and not c.get("retired_at") and c.get("expires")):
            continue
        days = (dt.date.fromisoformat(c["expires"]) - today).days
        if 0 <= days <= RENEW_DAYS:
            out.setdefault(C.norm(c["brand"]), []).append({"code": c["code"], "expires": c["expires"], "days": days})
    return out


def _sent() -> dict:
    """norm(brand) -> every line of growth/inbox/sent.jsonl for it, oldest first: {day, kind, to}."""
    out: dict = {}
    for line in C.jlines(SENT):
        if line.get("brand") and line.get("ts"):
            out.setdefault(C.norm(line["brand"]), []).append(
                {"day": line["ts"][:10], "kind": line.get("kind"), "to": [str(x).lower() for x in line.get("to") or []]})
    for v in out.values():
        v.sort(key=lambda x: x["day"])
    return out


def _replied_after(sent: list[dict], names: list[str], day: str) -> str | None:
    """The day of the first handled.jsonl message after `day` that came from the brand: from one of the addresses we
    wrote to (or its domain, when that is the brand's own), or from its Impact thread."""
    addrs = {a for s in sent for a in s["to"] if "@" in a}
    doms = {a.split("@")[1] for a in addrs} - FREE_MAIL
    for h in C.jlines(HANDLED):
        if (h.get("day") or "") <= day:
            continue
        frm = str(h.get("from") or "").lower()
        m = re.search(r"[\w.+-]+@([\w.-]+)", frm)
        if (m and (m.group(0) in addrs or m.group(1) in doms)) or (frm.startswith("impact:") and C.norm(frm[7:]) in names):
            return h["day"]
    return None


def _records() -> tuple[dict, dict]:
    """Own, non-retired records in src/products.py: by program ("goaffpro:aula") and by norm(brand)."""
    import products
    by_prog: dict = {}
    by_brand: dict = {}
    for p in products.PRODUCTS:
        if p["slug"] in products.RETIRED or p.get("track_only"):
            continue
        by_prog[p.get("program") or ""] = by_prog.get(p.get("program") or "", 0) + 1
        by_brand[C.norm(p["brand"])] = by_brand.get(C.norm(p["brand"]), 0) + 1
    return by_prog, by_brand


def _orders(today: dt.date) -> dict:
    """norm(brand) -> {id, status} of the page-flow order that brings its records (coverage, or a cluster order whose
    `brand` names it): an open or taken one, else one that ended (done, failed) in the last REORDER_DAYS. Without the
    second, a brand whose order built nothing would be listed again the next day and ordered again every day."""
    out: dict = {}
    for o in (C.jload(ORDERS, {}) or {}).get("orders", []):
        if o.get("kind") not in ("coverage", "cluster") or not o.get("brand"):
            continue
        b = C.norm(o["brand"])
        if o.get("status") in ("open", "taken"):
            out[b] = {"id": o["id"], "status": o["status"]}
        elif o.get("status") in ("done", "failed") and out.get(b, {}).get("status") not in ("open", "taken"):
            end = o.get("done") or o.get("taken") or o.get("day") or ""
            if end and (today - dt.date.fromisoformat(end)).days <= REORDER_DAYS:
                out[b] = {"id": o["id"], "status": o["status"], "ended": end}
    return out


def _after_code(row: dict, names: list[str], x: dict, today: dt.date) -> None:
    """The work a brand that holds a code (or, for records, any linked program) still needs: sets row["work"] and
    the fields each stage reads. `x` is the shared context built once in build()."""
    work = []
    sent = [s for n in dict.fromkeys(names) for s in x["sent"].get(n, [])]
    ago = lambda day: (today - dt.date.fromisoformat(day)).days
    ending = _first(x["ending"], names)
    if ending and row.get("codes"):
        row["ending"] = ending
        quiet = [s for s in sent if s["kind"] in RENEW_KINDS and ago(s["day"]) <= RENEW_QUIET_DAYS]
        if quiet:
            row["renew_asked"] = quiet[-1]["day"]
        else:
            work.append("renew")
    mr = [s for s in sent if s["kind"] == "match-request"]
    if mr and row.get("codes"):
        last = mr[-1]["day"]
        later = [s for s in sent if s["day"] > last]
        reply = _replied_after(sent, names, last)
        row["match_request"] = {"sent": last, "days": ago(last), **({"reply": reply} if reply else {}),
                                **({"later_send": later[-1]["day"]} if later else {})}
        if ago(last) >= FOLLOW_UP_DAYS and not later and not reply:
            work.append("match_follow_up")
    if row.get("linked") and not row.get("unused"):
        n = max(x["by_prog"].get(row["linked"], 0), max((x["by_brand"].get(nm, 0) for nm in names), default=0))
        row["records"] = n
        order = _first(x["orders"], names)
        if order:
            row["records_order"] = order["id"]
            if order.get("ended") and n == 0:      # it built nothing: say so, and do not order again for REORDER_DAYS
                row["records_order_ended"] = f"{order['status']} {order['ended']}"
        elif n == 0:
            work.append("needs_records")
    if work:
        row["work"] = work


def _asks() -> dict:
    """norm(brand) -> {"first": day, "last": day, "n": count, "channels": set} from every ask we sent."""
    out: dict = {}

    def add(brand, day, channel):
        r = out.setdefault(C.norm(brand), {"first": day, "last": day, "days": set(), "channels": set()})
        r["first"], r["last"] = min(r["first"], day), max(r["last"], day)
        r["days"].add(day)                  # the same ask can sit in two records: count it once
        r["n"] = len(r["days"])
        r["channels"].add(channel)

    for line in C.jlines(SENT):
        if line.get("kind") in ASK_KINDS and line.get("brand"):
            add(line["brand"], line["ts"][:10], line.get("channel") or "mail")
    for brand, days in (C.jload(GMAIL_ASKS, {}) or {}).get("asks", {}).items():
        for d in days:
            add(brand, d, "mail")
    facts = ROUND4.parent / "facts.py"
    if facts.exists():
        m = re.search(r"ASKED = \{x\.lower\(\) for x in \((.*?)\)\.split", facts.read_text(), re.S)
        if m:
            for b in "".join(re.findall(r'"([^"]*)"', m.group(1))).split(","):
                if b.strip():
                    add(b.strip(), "2026-11-20", "mail")      # rounds 1-3 (11-08 to 11-27); exact day not kept
    r4 = C.jload(ROUND4, {}) or {}
    for brand, v in r4.items():
        if not isinstance(v, dict) or v.get("status") in (None, "held") or not v.get("date"):
            continue
        day = lambda x: str(x.get("date") if isinstance(x, dict) else x)[:10]
        days = [day(v[f]) for f in ("date", "followup_1", "followup_2") if v.get(f)]
        for one in brand.split(" + "):      # one mail asked for two brands ("Wasserstein + Lectron")
            for d in days:
                add(one, d, "mail")
            r = out[C.norm(one)]
            if v.get("reply"):
                r["reply"] = day(v["reply"])
                r["last"] = max(r["last"], r["reply"])
            r["r4"] = v["status"]
    return out


def build() -> dict:
    today = dt.date.today()
    cls = C.jload(classify.FILE, {}) or {}
    skip = C.jload(SKIP, {}) or {}
    codes, asks = _codes(), _asks()
    by_prog, by_brand = _records()
    x = {"ending": _ending(today), "sent": _sent(), "by_prog": by_prog, "by_brand": by_brand, "orders": _orders(today)}
    linked = C.linked_programs()
    L = C.links()
    for p in linked:
        p["unused"] = bool((L.get(p["net"]) or {}).get(p["key"], {}).get("unused"))
    by_mid = {(p["net"], p["mid"]): p for p in linked if p["mid"]}
    by_name = {(p["net"], C.norm(p["name"])): p for p in linked}
    for p in linked:      # the links.json key ("tapo" for "TP-Link Tapo") and the store's domain also find a program
        by_name.setdefault((p["net"], _keyname(p["key"])), p)
        if p.get("home"):
            by_name.setdefault((p["net"], "@" + _domain(p["home"])), p)
    rows = []
    seen = set()
    for r in C.supply_rows():
        if r["status"] != "joined":
            continue
        k = C.key(r)
        v = cls.get(k) or {}
        brand = v.get("brand") or r["name"]
        link = (by_mid.get((r["net"], str(r["id"]))) or by_name.get((r["net"], C.norm(brand))) or by_name.get((r["net"], C.norm(r["name"])))
                or (by_name.get((r["net"], "@" + _domain(r["url"]))) if r.get("url") and "amazon." not in r["url"] else None))
        in_scope = (v.get("e") == "yes" and v.get("kind") == "brand" and r.get("us")) or link
        if not in_scope:
            continue
        nb = C.norm(brand) or C.norm(r["name"])
        seen.add((r["net"], link["key"] if link else k))
        rows.append(_stage(k, r["net"], brand, r.get("url"), link, nb, codes, asks, skip, today, v.get("cats") or [],
                           names=_names(brand, r["name"], link), x=x))
    # programs in links.json that no network list shows as joined (GoAffPro, Partnerize, ... or a stale pull)
    for p in linked:
        if (p["net"], p["key"]) in seen or p["net"] == "amazon":
            continue
        row = _stage(f"{p['net']}:{p['key']}", p["net"], p["name"], p.get("home"), p, _names(p["name"], "", p)[-1], codes, asks,
                     skip, today, [], listed=False, names=_names(p["name"], "", p), x=x)
        if p["net"] not in NETS:      # a portal: listed only for its code or its missing records, never to be asked blind
            if row["stage"] in ("ask", "follow_up", "waiting", "onboard", "in_thread", "code_to_onboard"):
                if "needs_records" not in row.get("work", []):
                    continue
                row["stage"] = "needs_records"
            elif row["stage"] == "skipped" and not row.get("codes"):
                continue
        rows.append(row)
    # one row per brand: the most advanced program wins (a brand on two networks is asked once)
    order = {"renew": -3, "match_follow_up": -2, "needs_records": -1,
             "has_code": 0, "code_to_onboard": 1, "in_thread": 2, "waiting": 3, "follow_up": 4, "ask": 5, "onboard": 6, "skipped": 7}
    for row in rows:      # a portal's needs_records row without a code never outranks the brand's network row
        if row["stage"] == "needs_records" and not row.get("codes"):
            row["_rank"] = 6.5
    rank = lambda r: r.get("_rank", order[r["stage"]])
    best: dict = {}
    for row in rows:
        b = row["brand_key"]
        if b not in best or rank(row) < rank(best[b]) or (
                row["stage"] == best[b]["stage"] and row.get("linked") and not best[b].get("linked")):
            best[b] = row
    out = sorted(best.values(), key=lambda r: (rank(r), r["brand"].lower()))
    counts: dict = {}
    for r in out:
        r.pop("_rank", None)
        counts[r["stage"]] = counts.get(r["stage"], 0) + 1
    doc = {"day": C.today(), "counts": counts, "rows": out,
           "few_records": sorted(f"{r['brand']} [{r['linked']}] {r['records']}" for r in out
                                 if r.get("linked") and not r.get("unused") and 0 < r.get("records", 9) <= FEW_RECORDS
                                 and r["stage"] != "skipped" and not r.get("records_order"))}
    C.jsave(PIPE, doc)
    return doc


def _names(brand: str, listed: str, link: dict | None) -> list[str]:
    """Every name a brand goes by here (classified brand, network listing, links.json name and key): codes and asks
    are filed under whichever the writer used ("AGM" for the program "AGM Mobile", "BLUETTI" for "BLUETTI's global
    program"). The links.json key is the cleanest, so it goes last and names the brand when nothing better does."""
    out = [C.norm(x) for x in (brand, listed, link and link.get("name")) if x]
    out = [x for i, x in enumerate(out) if x and x not in out[:i]]
    if link:      # last, even when it repeats an earlier name: it is the brand's key
        out = [x for x in out if x != _keyname(link["key"])] + [_keyname(link["key"])]
    return out


def _keyname(key: str) -> str:
    return re.sub(r"_?(us|usa|awin|cj|impact|rakuten|global)$", "", key.lower()).replace("_", "")


def _domain(url: str) -> str:
    h = re.sub(r"^https?://", "", url or "").split("/")[0].lower()
    return re.sub(r"^(www|us|shop|store|global)\.", "", h)


def _first(d: dict, names: list[str]):
    for n in names:
        if n in d:
            return d[n]
    return None


def _stage(k, net, brand, url, link, nb, codes, asks, skip, today, cats, listed=True, names=None, x=None) -> dict:
    names = names or [nb]
    nb = names[-1] if link else nb
    row = {"k": k, "net": net, "brand": brand, "brand_key": nb, "url": url, "cats": cats[:2],
           "linked": f"{link['net']}:{link['key']}" if link else None, "listed_joined": listed}
    if link and link.get("unused"):
        row["unused"] = True
    if link and link.get("clusters"):
        row["clusters"] = link["clusters"]
    a = _first(asks, names)
    if a:
        row["asked"] = {"first": a["first"], "last": a["last"], "n": a["n"], "channels": sorted(a["channels"]),
                        **({"round4": a["r4"]} if a.get("r4") else {}), **({"reply": a["reply"]} if a.get("reply") else {})}
    code = _first(codes, names)
    sk = skip.get(k) or (skip.get(f"{link['net']}:{link['key']}") if link else None) or _first(skip, names)
    if code:
        row.update(stage="has_code", codes=code)
    if x is not None:
        _after_code(row, names, x, today)
        if sk and "needs_records" in row.get("work", []):      # a skip line settles the missing records too
            row["work"].remove("needs_records")
            row["records_skip"] = sk.get("why") if isinstance(sk, dict) else str(sk)
            if not row["work"]:
                del row["work"]
    if code:
        if row.get("work"):
            row["stage"] = row["work"][0]
    elif sk:
        s = sk
        row.update(stage="skipped", why=s.get("why") if isinstance(s, dict) else str(s))
    elif not link:
        row["stage"] = "onboard"
    elif a and a.get("r4") in ("declined", "declined voucher"):
        row.update(stage="skipped", why=f"round 4: {a['r4']}")
    elif a and a.get("r4") in ("code issued", "code received"):
        row["stage"] = "code_to_onboard"          # the brand sent a code that is not in coupons.json yet
    elif a and (a.get("r4") in ("in progress", "conditional") or a.get("reply")):
        row["stage"] = "in_thread"                # a live conversation: the inbox answers it, no blind follow-up
    elif not a:
        row["stage"] = "ask"
    else:
        age = (today - dt.date.fromisoformat(a["last"])).days
        due = FOLLOW_UP_DAYS if a["n"] < 3 else 30          # pitch.md: follow-ups at a week, then 30 days with new evidence
        row["stage"] = "follow_up" if age >= due else "waiting"
        row["days_since_last_touch"] = age
    return row


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pull", action="store_true", help="refresh the four networks' lists first (supply.py pull)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if a.pull:
        import supply
        res = supply.pull(None)
        print(json.dumps({n: ({"error": v["error"]} if v.get("error") else {"joined": v.get("joined")}) for n, v in res.items()}))
    doc = build()
    if a.json:
        print(json.dumps(doc, indent=1, ensure_ascii=False))
        return 0
    print(json.dumps(doc["counts"]))
    for st in ("code_to_onboard", "onboard", "ask", "follow_up"):
        rs = [r for r in doc["rows"] if r["stage"] == st]
        print(f"\n## {st} ({len(rs)})")
        for r in rs:
            extra = f" last touch {r['days_since_last_touch']} d ago" if st == "follow_up" else ""
            print(f"- {r['brand']} [{r['k']}{' -> ' + r['linked'] if r['linked'] and r['linked'] != r['k'] else ''}] {r.get('url') or ''}{extra}")
    # work on brands that already hold a code, and on linked programs with no records (a row can be in several lists)
    for st in ("renew", "match_follow_up", "needs_records"):
        rs = [r for r in doc["rows"] if r["stage"] == st or st in r.get("work", [])]
        print(f"\n## {st} ({len(rs)})")
        for r in rs:
            if st == "renew":
                extra = "; ".join(f"{e['code']} ends {e['expires']} ({e['days']} d)" for e in r["ending"])
            elif st == "match_follow_up":
                extra = f"match request {r['match_request']['sent']}, {r['match_request']['days']} d ago, no reply on record"
            else:
                extra = (f"0 records; code {', '.join(r['codes'])}" if r.get("codes") else "0 records; no code") + \
                        (f"; clusters {', '.join(r['clusters'])}" if r.get("clusters") else "; no cluster in links.json") + \
                        ("" if r["stage"] in (st, "renew", "match_follow_up") else f"; stage kept: {r['stage']}")
            print(f"- {r['brand']} [{r['linked'] or r['k']}] {extra}")
    ended = [f"{r['brand']} ({r['records_order']} {r['records_order_ended']})" for r in doc["rows"] if r.get("records_order_ended")]
    if ended:
        print(f"\n## ordered, still 0 records ({len(ended)}): report the order's result; a skip line or, after {REORDER_DAYS} days, a new order")
        print("  " + "; ".join(ended))
    print(f"\n## advisory: 1-{FEW_RECORDS} records, no order ({len(doc['few_records'])}): settle once by an order or a pipeline_skip line")
    print("  " + "; ".join(doc["few_records"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
