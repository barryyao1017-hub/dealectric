#!/usr/bin/env python3.12
"""Brand flow, step 1: the supply map. Reads every advertiser each affiliate network lists, with our relationship to it
(joined, pending, declined, open), into growth/brandflow/supply/<network>.json. Reads only; it applies to nothing.

Runs in minimized background windows of the Agent Chrome (codesweep.Tab), which must be signed in to each network
(agent-vault: cj.com on signin.cj.com; rakutenmarketing.com on auth.rakutenmarketing.com). A signed-out or unreadable
network is reported and its file left as it was.

    python3.12 tools/brandflow/supply.py pull [--only cj|rakuten]
    python3.12 tools/brandflow/supply.py show

Row: {net, id, name, url, cats, desc, status, us, currency, rate, epc}. status: joined | pending | declined | open.
Awin and Impact have no reader yet (README "Networks"): `pull` says so in its result, and the run report repeats it.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

FETCH = '(async()=>{const r=await fetch(%s,%s);return JSON.stringify({s:r.status,t:await r.text()})})()'


def _tab(url: str):
    from codesweep import Tab
    return Tab(url)


def _get(t, url: str, opts: dict | None = None) -> tuple[int, str]:
    d = json.loads(t.eval(FETCH % (json.dumps(url), json.dumps({"credentials": "include", **(opts or {})}))))
    return d["s"], d["t"]


# ---- CJ ----------------------------------------------------------------------------------------------------------------
CJ_STATUS = {"active": "joined", "pending_applications": "pending", "declined_applications": "declined"}


def _cj_rate(a: dict) -> str:
    best = 0.0
    for t in a.get("programTerms") or []:
        best = max(best, float(t.get("saleMaxPercent") or 0), float(t.get("maxPercentSaleCommission") or 0))
    return f"{best * 100:g}%" if best else ""


def pull_cj() -> dict:
    base = (f"https://members.cj.com/member/publisher/{C.CJ_PUB}/advertiserSearch.json?publisherId={C.CJ_PUB}&pageSize=100")
    t = _tab(base + "&pageNumber=1&relationshipStatus=active")
    try:
        time.sleep(4)

        def pages(extra: str) -> list[dict] | None:
            rows, page = [], 1
            while True:
                _s, txt = _get(t, f"{base}&pageNumber={page}{extra}")
                d = json.loads(txt)
                if "errors" in d:
                    return None
                adv = d.get("advertisers", [])
                rows += adv
                if len(adv) < 100 or page > 80:
                    return rows
                page += 1
                time.sleep(0.6)

        everything = pages("")
        if everything is None:
            return {"error": "CJ is signed out in the Agent Chrome"}
        status = {}
        for st, ours in CJ_STATUS.items():
            for a in pages(f"&relationshipStatus={st}") or []:
                status[a["advertiserId"]] = ours
        rows = []
        for a in everything:
            areas = a.get("serviceableAreas") or []
            rows.append({"net": "cj", "id": str(a["advertiserId"]), "name": a["advertiserName"], "url": a.get("advertiserUrl"),
                         "cats": [f"cj-category-{c}" for c in a.get("categoryIds") or []], "desc": "",
                         "status": status.get(a["advertiserId"], "open"), "us": "US" in areas,
                         "currency": a.get("functionalCurrency"), "rate": _cj_rate(a),
                         "epc": a.get("threeMonthEpc")})
        seen = {r["id"] for r in rows}
        return {"rows": rows, "missing_status_rows": sorted(str(i) for i in status if str(i) not in seen)}
    finally:
        t.close()


# ---- Rakuten -----------------------------------------------------------------------------------------------------------
def pull_rakuten() -> dict:
    t = _tab("https://publisher.rakutenadvertising.com/advertisers/find")
    try:
        time.sleep(12)
        if "publisher.rakutenadvertising.com" not in (t.eval("location.host") or ""):
            return {"error": "Rakuten is signed out in the Agent Chrome"}
        status = {}
        for st in ("active", "pending", "declined", "removed"):
            page = 1
            while True:
                s, txt = _get(t, f"/api/partnerships?siteID={C.RAKUTEN_SITE}&sort=advertiserName&order=ASC&page={page}&pageSize=100"
                                 f"&query=&download=false&deepLinksEnabled=false&pStatus={st}")
                if s != 200:
                    break
                d = json.loads(txt)
                for p in d.get("data") or []:
                    status[str(p["advertiser"]["id"])] = {"active": "joined", "pending": "pending"}.get(p.get("status"), "declined")
                if page * 100 >= int(d.get("totalRecords") or 0):
                    break
                page += 1
        rows, cursor, seen = [], "*", set()
        for _ in range(60):
            body = {"advertisers": {"query": "", "termsfilter": "field:mid values:all", "cursor": cursor, "filters": [], "hits": 100,
                                    "sortBy": "-score", "strID": None, "facet": ""}, "platform": "pubdash-renewal"}
            s, txt = _get(t, "/api/search", {"method": "POST", "headers": {"content-type": "application/json"},
                                             "body": json.dumps(body)})
            if s != 200:
                return {"error": f"Rakuten search answered {s}"}
            a = json.loads(txt)["advertisers"]
            for it in a.get("items") or []:
                mid = str(it["id"])
                if mid in seen:
                    continue
                seen.add(mid)
                prof, off = it.get("profile") or {}, it.get("baselineOffer") or {}
                lo, hi = off.get("minCommissionPercent") or 0, off.get("maxCommissionPercent") or 0
                rows.append({"net": "rakuten", "id": mid, "name": prof.get("name"), "url": prof.get("url"),
                             "cats": sorted({f"{c.get('parentName')} > {c.get('name')}" for c in prof.get("categories") or []}),
                             "desc": (prof.get("description") or "").strip()[:400], "status": status.get(mid, "open"),
                             "us": it.get("networkName") == "US", "currency": "USD" if it.get("networkName") == "US" else "",
                             "rate": (f"{lo:g}-{hi:g}%" if hi and hi != lo else f"{max(lo, hi):g}%") if max(lo, hi) else "", "epc": None})
            if not a.get("items") or not a.get("cursor") or a["cursor"] == cursor or len(rows) >= int(a.get("total") or 0):
                break
            cursor = a["cursor"]
            time.sleep(0.6)
        return {"rows": rows}
    finally:
        t.close()


READERS = {"cj": pull_cj, "rakuten": pull_rakuten}
NO_READER = {
    "awin": "no reader yet: Awin's sign-in host id.awin.com fails through the US-exit relay (every attempt since 2026-12-12), "
            "so the directory could not be explored when this was built (2026-12-19)",
    "impact": "no reader yet: app.impact.com was signed out behind a Cloudflare bot check on 2026-12-19 (Barry's step), so "
              "the Marketplace listing could not be explored",
}


def pull(only: str | None = None) -> dict:
    res = {}
    for net, fn in READERS.items():
        if only and only != net:
            continue
        try:
            d = fn()
        except Exception as e:   # one network's failure must not lose the others
            d = {"error": f"{type(e).__name__}: {str(e)[:200]}"}
        if d.get("error"):
            res[net] = {"error": d["error"]}
            continue
        prev = {r["id"]: r for r in (C.jload(C.SUPPLY / f"{net}.json") or {}).get("rows", [])}
        for r in d["rows"]:
            r["first_seen"] = prev.get(r["id"], {}).get("first_seen") or C.today()
        C.jsave(C.SUPPLY / f"{net}.json", {"pulled": C.today(), "rows": d["rows"]})
        counts: dict = {}
        for r in d["rows"]:
            counts[r["status"]] = counts.get(r["status"], 0) + 1
        res[net] = {"rows": len(d["rows"]), "us": sum(r["us"] for r in d["rows"]), "new": sum(r["id"] not in prev for r in d["rows"]) if prev else None,
                    **counts}
    for net, why in NO_READER.items():
        if not only:
            res[net] = {"error": why}
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["pull", "show"])
    ap.add_argument("--only", choices=list(READERS))
    a = ap.parse_args()
    if a.cmd == "pull":
        res = pull(a.only)
        print(json.dumps(res, indent=1))
        return 2 if any("error" in v for k, v in res.items() if k in READERS) else 0
    for net in C.NETWORKS:
        d = C.jload(C.SUPPLY / f"{net}.json")
        if d:
            c: dict = {}
            for r in d["rows"]:
                c[r["status"]] = c.get(r["status"], 0) + 1
            print(net, d["pulled"], len(d["rows"]), c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
