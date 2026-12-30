#!/usr/bin/env python3.12
"""Brand flow, step 1: the supply map. Reads every advertiser each affiliate network lists, with our relationship to it
(joined, pending, declined, open), into growth/brandflow/supply/<network>.json. Reads only; it applies to nothing.

Runs in minimized background windows of the Agent Chrome (codesweep.Tab), which must be signed in to each network
(agent-vault: cj.com on signin.cj.com; rakutenmarketing.com on auth.rakutenmarketing.com). A signed-out or unreadable
network is reported and its file left as it was.

    python3.12 tools/brandflow/supply.py pull [--only cj|rakuten]
    python3.12 tools/brandflow/supply.py show

Row: {net, id, name, url, cats, desc, status, us, currency, rate, epc}. status: joined | pending | declined | open | invited (Awin: the advertiser invited us).
Awin and Impact are read but not applied to yet (README "Networks").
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


# ---- Awin --------------------------------------------------------------------------------------------------------------
# The directory's data endpoint takes the filters as GET parameters and SAVES them as the account's directory filter
# (found 12-20: one query left "United States only" where Europe + US had been set), and tools/brandnet.py and the
# inbox read the directory through that saved filter. So the pull notes the filter it finds and puts it back at the end.
AWIN_PUB = "3120687"
AWIN_US = "3"
# Retail & Shopping sectors that hold consumer electronics: Audio Visual, Computers, Electronic Accessories, Electronic
# Superstore, Gadgets, PC & Video Games, Photography, White Goods.
AWIN_SECTORS = (12, 18, 21, 22, 27, 39, 42, 48)
AWIN_ENRICH_CAP = 1200   # profile pages read per pull (website and description); the rest wait for the next pull

AWIN_JS = r"""(async()=>{
const base="/awin/affiliate/%(pub)s/merchant-directory/xhr-directory/?";
const saved={sectors:[...document.querySelectorAll("#refineSector li.selected")].map(l=>l.dataset.value).filter(v=>/^\d+$/.test(v)),
             regions:[...document.querySelectorAll("#refineTargetRegions li.selected")].map(l=>l.dataset.value).filter(v=>/^\d+$/.test(v))};
if(!document.querySelector("#refineSector")) return JSON.stringify({error:"directory page did not load"});
const get=async q=>{const r=await fetch(base+q,{credentials:"include",headers:{"X-Requested-With":"XMLHttpRequest"}});return {s:r.status,t:await r.text()}};
const q0="pageLength=40&sortColumn=programmeName&sortMode=asc&targetRegions%%5B%%5D=%(us)s&"+%(sectors)s.map(x=>"sector%%5BprimarySector%%5D%%5B%%5D="+x).join("&");
const rows=[];let total=null,err=null;
try{
 for(let p=1;p<200;p++){
  const r=await get("pageNumber="+p+"&"+q0); if(r.s!==200){err="directory answered "+r.s;break}
  const d=new DOMParser().parseFromString(r.t,"text/html"); const m=r.t.match(/Results \((\d+)\)/); if(m) total=+m[1];
  const trs=[...d.querySelectorAll("tbody tr")]; if(!trs.length) break;
  for(const tr of trs){const a=tr.querySelector("a[href*='merchant-profile/']"); if(!a) continue; const tds=[...tr.querySelectorAll("td")];
   rows.push({id:a.getAttribute("href").split("merchant-profile/")[1].split(/[/?#]/)[0],name:a.textContent.trim(),
     epc:(tds[3]||{}).textContent||"",action:((tr.querySelector("td.action")||{}).textContent||"").replace(/\s+/g," ").trim()})}
  if(total!==null && rows.length>=total) break;
  await new Promise(r=>setTimeout(r,500));
 }
 const need=new Set(%(need)s); let n=0;
 for(const row of rows){ if(!need.has(row.id)||n>=%(cap)s) continue; n++;
  try{const r=await fetch("/awin/affiliate/%(pub)s/merchant-profile/"+row.id,{credentials:"include"}); const d=new DOMParser().parseFromString(await r.text(),"text/html");
   row.url=([...d.querySelectorAll("a[href^='http']")].map(a=>a.getAttribute("href")).find(h=>!/awin\.|google\.com|facebook|twitter|linkedin|instagram|youtube/.test(h)))||"";
   row.desc=((d.querySelector("#descriptionShort")||{}).textContent||"").replace(/\s+/g," ").trim().slice(0,400); row.read=true;
  }catch(e){}
  await new Promise(r=>setTimeout(r,350));
 }
}finally{
 const back="pageNumber=1&pageLength=10"+saved.regions.map(x=>"&targetRegions%%5B%%5D="+x).join("")+saved.sectors.map(x=>"&sector%%5BprimarySector%%5D%%5B%%5D="+x).join("");
 await get(back);
}
return JSON.stringify({rows,total,err,saved})})()"""


def pull_awin() -> dict:
    prev = {r["id"]: r for r in (C.jload(C.SUPPLY / "awin.json") or {}).get("rows", [])}
    t = _tab(f"https://ui.awin.com/awin/affiliate/{AWIN_PUB}/merchant-directory/index/tab/notJoined/page/1")
    try:
        for _ in range(12):     # the directory is slow through the relay: wait for its filter panel, up to a minute
            time.sleep(5)
            try:
                if t.eval("!!document.querySelector('#refineSector')"):
                    break
            except Exception:
                pass
        if "merchant-directory" not in (t.eval("location.pathname") or ""):
            return {"error": "Awin is signed out in the Agent Chrome (sign in through a relay-bypass context: README 'Awin sign-in')"}
        known = [i for i, r in prev.items() if r.get("url")]
        js = AWIN_JS % {"pub": AWIN_PUB, "us": AWIN_US, "sectors": json.dumps(list(AWIN_SECTORS)), "cap": AWIN_ENRICH_CAP,
                        "need": "[]"}
        # which rows need their profile read is only known once the directory is listed: list first, then read the new ones
        d = json.loads(t.call("Runtime.evaluate", _timeout=900, expression=js, returnByValue=True, awaitPromise=True)["result"]["value"])
        if d.get("error") or d.get("err"):
            return {"error": "Awin: " + (d.get("error") or d["err"])}
        need = [r["id"] for r in d["rows"] if r["id"] not in known]
        if need:
            js2 = AWIN_JS % {"pub": AWIN_PUB, "us": AWIN_US, "sectors": json.dumps(list(AWIN_SECTORS)), "cap": AWIN_ENRICH_CAP,
                             "need": json.dumps(need)}
            d = json.loads(t.call("Runtime.evaluate", _timeout=1800, expression=js2, returnByValue=True, awaitPromise=True)["result"]["value"])
            if d.get("error") or d.get("err"):
                return {"error": "Awin: " + (d.get("error") or d["err"])}
        rows, seen = [], set()
        for r in d["rows"]:
            if r["id"] in seen:
                continue
            seen.add(r["id"])
            a = r["action"].lower()
            # "Approve Decline" is an invitation from the advertiser waiting for our answer
            status = ("invited" if "approve" in a else "joined" if "promote" in a or "leave" in a else "pending" if "pending" in a else "open" if "join" in a
                      else "declined" if "reject" in a or "declin" in a else "open")
            old = prev.get(r["id"], {})
            rows.append({"net": "awin", "id": r["id"], "name": r["name"], "url": r.get("url") or old.get("url") or "",
                         "cats": [], "desc": r.get("desc") or old.get("desc") or "", "status": status, "us": True, "currency": "",
                         "rate": "", "epc": float(m.group(1)) if (m := __import__("re").search(r"USD\s*([\d.]+)", r["epc"])) else None,
                         "action": r["action"]})
        if d.get("total") and len(rows) < 0.9 * d["total"]:
            return {"error": f"Awin: read {len(rows)} of {d['total']} programs; file left as it was"}
        return {"rows": rows}
    finally:
        t.close()


# ---- Impact ------------------------------------------------------------------------------------------------------------
# app.impact.com answers a proxy address with a Cloudflare bot check (12-19), and off the proxy with its normal page
# (12-20). While the US-exit relay is on, Impact is read in a browser context of its own that skips the relay for
# impact.com; the session cookies are kept in the main profile and copied in and out (README "Sign-ins and the relay").
IMPACT_CATEGORIES = "39,38,40,42"   # Consumer Electronics, Computers, Accessories & Peripherals, Gaming (ids read 12-20)
IMPACT_TABLE = "t4892"              # the Marketplace table's id; the listing answers empty without it
IMPACT_STATE = {"NOT_APPLIED": "open", "ACTIVE": "joined", "JOINED": "joined", "PENDING": "pending", "APPLIED": "pending",
                "DECLINED": "declined", "REJECTED": "declined", "EXPIRED": "declined", "DECLINED_BY_CAMPAIGN": "declined",
                "PENDING_CAMPAIGN_APPROVAL": "pending", "PRE_QUALIFIED": "open"}   # PRE_QUALIFIED: approved at once on applying

IMPACT_JS = r"""(async()=>{
const rows=[];let total=null;
for(let p=1;p<60;p++){
 const r=await fetch("/secure/nositemesh/market/campaign/newAll.ihtml?joinState=&q=&featuredBrands=&categories=%(cats)s&sellsAt=&additional=&servicearea=US&eligibility=&hcid=&sortBy=salepercent&sortOrder=DESC&tableId=%(table)s&page="+p+"&startIndex="+((p-1)*200)+"&pageSize=200",{credentials:"include",headers:{"X-Requested-With":"XMLHttpRequest"}});
 const x=await r.text(); let d; try{d=JSON.parse(x)}catch(e){return JSON.stringify({error:"listing answered "+r.status+" with "+x.length+" bytes"})}
 total=d.totalCount;
 for(const rec of d.records){const m=rec._modalProperty; rows.push({id:String(m.id),name:m.name,cats:m.subTitle,desc:m.description,domain:m.domain,landing:m.landingPage,
   state:m.state,joined:m.joined,pre:m.preQualified,disq:m.disqualified,payout:(m.payout||{}).label+" "+(m.payout||{}).value})}
 if(!d.records.length||rows.length>=total) break;
 await new Promise(r=>setTimeout(r,600));
}
return JSON.stringify({rows,total})})()"""


def _relay_on() -> bool:
    try:
        import usproxy
        return bool(usproxy.is_on())
    except Exception:
        return False


def _copy_cookies(domain: str, src: str | None, dst: str | None) -> int:
    from codesweep import browser_call
    ck = [c for c in browser_call("Storage.getCookies", **({"browserContextId": src} if src else {}))["cookies"] if domain in c["domain"]]
    keep = ("name", "value", "domain", "path", "secure", "httpOnly", "sameSite", "expires")
    if ck:
        browser_call("Storage.setCookies", **({"browserContextId": dst} if dst else {}),
                     cookies=[{k: c[k] for k in keep if k in c and not (k == "expires" and c[k] < 0)} for c in ck])
    return len(ck)


class bypass_tab:
    """A tab for a site that must not go through the US-exit relay. With the relay on: a browser context that uses the
    relay for everything but `hosts`, seeded with the main profile's cookies for `domain`; on exit the cookies go back
    to the main profile (so the session survives) and the context is disposed. With the relay off: an ordinary tab."""

    def __init__(self, url: str, hosts: str, domain: str):
        self.url, self.hosts, self.domain, self.ctx, self.tab = url, hosts, domain, None, None

    def __enter__(self):
        from codesweep import Tab, browser_call
        if _relay_on():
            import usproxy
            self.ctx = browser_call("Target.createBrowserContext", proxyServer=usproxy.RELAY, proxyBypassList=self.hosts,
                                    disposeOnDetach=False)["browserContextId"]
            _copy_cookies(self.domain, None, self.ctx)
        self.tab = Tab(self.url, context=self.ctx) if self.ctx else Tab(self.url)
        return self.tab

    def __exit__(self, *exc):
        from codesweep import browser_call
        try:
            if self.ctx:
                _copy_cookies(self.domain, self.ctx, None)
        finally:
            try:
                self.tab.close()
            finally:
                if self.ctx:
                    try:
                        browser_call("Target.disposeBrowserContext", browserContextId=self.ctx)
                    except Exception:
                        pass
        return False


IMPACT_GOOGLE = "barrryyao@gmail.com"   # CLAUDE.md "Logins": this Google account signs in without asking


def _impact_signin(t, ctx) -> bool:
    """Impact drops its session after under an hour idle. Sign back in with Google (never a password: if Google asks
    for one, or a bot check shows, this gives up and the pull reports signed out)."""
    def ev(js):
        try:
            return t.eval(js)
        except Exception:      # the page is between two documents
            return None
    def click(text=None, ident=None):
        return ev("(()=>{const b=%s;if(b)b.click();return !!b})()" % (
            f"document.querySelector('[data-identifier=\"{ident}\"]')" if ident else
            f"[...document.querySelectorAll('button,a')].find(e=>(e.innerText||'').trim()=={json.dumps(text)})"))
    if ctx:
        _copy_cookies("google.com", None, ctx)
    if "login" not in (ev("location.pathname") or ""):
        ev('location.href="https://app.impact.com/login.user"')
        time.sleep(10)
    if not click("Sign in with Google"):
        return False
    for _ in range(10):
        time.sleep(6)
        where = ev("location.host + location.pathname") or ""
        if where.startswith("app.impact.com/secure"):
            return True
        if "accountchooser" in where:
            click(ident=IMPACT_GOOGLE)
        elif "signin/oauth" in where:
            click("Continue")
        elif "challenge" in where or "identifier" in where:
            return False
    return False


IMPACT_HOSTS = "*.impact.com,impact.com,challenges.cloudflare.com"


def pull_impact() -> dict:
    bt = bypass_tab("https://app.impact.com/secure/mediapartner/marketplace/new-campaign-marketplace-flow.ihtml", IMPACT_HOSTS,
                    "impact.com")
    with bt as t:
        time.sleep(14)
        where = t.eval("location.pathname + ' | ' + document.title") or ""
        if "marketplace" not in where and "login" in where and _impact_signin(t, bt.ctx):
            t.eval('location.href="https://app.impact.com/secure/mediapartner/marketplace/new-campaign-marketplace-flow.ihtml"')
            time.sleep(14)
            where = t.eval("location.pathname + ' | ' + document.title") or ""
        if "marketplace" not in where:
            return {"error": f"Impact is signed out or behind a check in the Agent Chrome ({where[:80]}); sign in as README "
                             "'Sign-ins and the relay' says"}
        d = json.loads(t.call("Runtime.evaluate", _timeout=600, expression=IMPACT_JS % {"cats": IMPACT_CATEGORIES.replace(",", "%2C"),
                                                                                         "table": IMPACT_TABLE},
                              returnByValue=True, awaitPromise=True)["result"]["value"])
        if d.get("error"):
            return {"error": "Impact: " + d["error"]}
        rows, unknown = [], set()
        for r in d["rows"]:
            st = "joined" if r.get("joined") else IMPACT_STATE.get(r["state"])
            if st is None:
                unknown.add(r["state"])
                st = "pending" if "PEND" in r["state"] else "declined" if "DECLIN" in r["state"] else "open"
            import html as _h
            rows.append({"net": "impact", "id": r["id"], "name": _h.unescape(r["name"] or ""), "url": r.get("landing") or ("https://" + r["domain"] if r.get("domain") else ""),
                         "cats": [c.strip() for c in _h.unescape(r.get("cats") or "").split(",") if c.strip()][:6],
                         "desc": _h.unescape(r.get("desc") or "")[:400], "status": st, "us": True, "currency": "",
                         "rate": (r.get("payout") or "").replace("Online Sale ", "").strip(), "epc": None,
                         "state": r["state"], "prequalified": bool(r.get("pre")), "disqualified": bool(r.get("disq"))})
        if d.get("total") and len(rows) < 0.9 * d["total"]:
            return {"error": f"Impact: read {len(rows)} of {d['total']} brands; file left as it was"}
        if unknown:
            print(f"[supply] impact: states not in IMPACT_STATE: {sorted(unknown)}", file=sys.stderr)
        return {"rows": rows}


READERS = {"cj": pull_cj, "rakuten": pull_rakuten, "awin": pull_awin, "impact": pull_impact}
NO_READER: dict = {}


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
        C.rec_copy(C.SUPPLY / f"{net}.json", "supply")   # recording: a run pulls up to three times and each pull overwrites this file
        counts: dict = {}
        for r in d["rows"]:
            counts[r["status"]] = counts.get(r["status"], 0) + 1
        res[net] = {"rows": len(d["rows"]), "us": sum(r["us"] for r in d["rows"]), "new": sum(r["id"] not in prev for r in d["rows"]) if prev else None,
                    **counts}
    for net, why in NO_READER.items():
        if not only:
            res[net] = {"error": why}
    C.rec("supply-pulls", res)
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
