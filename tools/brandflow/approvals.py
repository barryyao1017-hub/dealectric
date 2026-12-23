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


def _codes() -> dict:
    out: dict = {}
    for c in json.load(open(C.ROOT / "src" / "coupons.json"))["codes"]:
        if c.get("expires") and c["expires"] < C.today():
            continue
        ours = c.get("exclusive") or (c.get("publish") and "for Dealectric" in (c.get("source") or ""))
        if ours and c.get("result") == "works" and not c.get("retired_at"):
            out.setdefault(C.norm(c["brand"]), []).append(c["code"])
    return out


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
    linked = C.linked_programs()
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
                           names=_names(brand, r["name"], link)))
    # programs in links.json that no network list shows as joined (GoAffPro, Partnerize, ... or a stale pull)
    for p in linked:
        if (p["net"], p["key"]) in seen or p["net"] not in ("awin", "cj", "rakuten", "impact"):
            continue
        rows.append(_stage(f"{p['net']}:{p['key']}", p["net"], p["name"], p.get("home"), p, _names(p["name"], "", p)[-1], codes, asks,
                           skip, today, [], listed=False, names=_names(p["name"], "", p)))
    # one row per brand: the most advanced program wins (a brand on two networks is asked once)
    order = {"has_code": 0, "code_to_onboard": 1, "in_thread": 2, "waiting": 3, "follow_up": 4, "ask": 5, "onboard": 6, "skipped": 7}
    best: dict = {}
    for row in rows:
        b = row["brand_key"]
        if b not in best or order[row["stage"]] < order[best[b]["stage"]] or (
                row["stage"] == best[b]["stage"] and row.get("linked") and not best[b].get("linked")):
            best[b] = row
    out = sorted(best.values(), key=lambda x: (order[x["stage"]], x["brand"].lower()))
    counts: dict = {}
    for x in out:
        counts[x["stage"]] = counts.get(x["stage"], 0) + 1
    doc = {"day": C.today(), "counts": counts, "rows": out}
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


def _stage(k, net, brand, url, link, nb, codes, asks, skip, today, cats, listed=True, names=None) -> dict:
    names = names or [nb]
    nb = names[-1] if link else nb
    row = {"k": k, "net": net, "brand": brand, "brand_key": nb, "url": url, "cats": cats[:2],
           "linked": f"{link['net']}:{link['key']}" if link else None, "listed_joined": listed}
    a = _first(asks, names)
    if a:
        row["asked"] = {"first": a["first"], "last": a["last"], "n": a["n"], "channels": sorted(a["channels"]),
                        **({"round4": a["r4"]} if a.get("r4") else {}), **({"reply": a["reply"]} if a.get("reply") else {})}
    code = _first(codes, names)
    sk = skip.get(k) or (skip.get(f"{link['net']}:{link['key']}") if link else None) or _first(skip, names)
    if code:
        row.update(stage="has_code", codes=code)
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
