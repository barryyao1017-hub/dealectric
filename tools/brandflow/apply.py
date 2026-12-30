#!/usr/bin/env python3.12
"""Brand flow, step 4: apply to programs (Barry 2026-12-19: "applications can go without my okay").

    python3.12 tools/brandflow/apply.py plan                  # who would be applied to, and why
    python3.12 tools/brandflow/apply.py run [--cap N]         # apply; every attempt is a line in applications.jsonl
    python3.12 tools/brandflow/apply.py status                # approvals, old pending applications, held terms

Who: a US electronics brand (classify.py) that sells in an existing cluster or in a candidate cluster that passed the
gate (state applying or ready), whose program is open to us, or declined with no application of ours in the last
REAPPLY_DAYS. One program per brand per network a run (the one with the best earnings per click).

Limits (README "What it may do"): only the network's or the advertiser's STANDARD terms are accepted here.
  - CJ: `hasSpecialTerms` -> held. Otherwise the join URL applies at once.
  - Rakuten: `defaultTerms: false` (the advertiser's own agreement) -> held. Otherwise POST the partnership.
A held program's terms are read by the judge tier and the verdict goes in the run report for Barry; nothing held is
accepted by this script. Bot checks, fees, tax forms and new platform accounts are never touched.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import classify  # noqa: E402
import clusters as K  # noqa: E402
from supply import _get, _tab, bypass_tab, IMPACT_HOSTS, _impact_signin  # noqa: E402
import hashlib  # noqa: E402
import re  # noqa: E402

LEDGER = C.DATA / "applications.jsonl"
TERMS = C.DATA / "terms"
TIER_ORDER = {"proven": 0, "adjacent": 1, "new": 2}

TERMS_PROMPT = """Below are the terms an advertiser attaches to its affiliate program on %(net)s, beyond the network's
standard publisher agreement. A small US content site (it publishes product comparisons; it runs no paid search, no
email list, no coupon-only pages, no browser extension) would accept them by applying.

Say whether anything in them goes beyond the ordinary rules of an affiliate program. Ordinary: commission rates and
exclusions, cookie length, no bidding on the brand's trademark, no misleading claims, coupon codes only when issued to
the publisher, FTC disclosure, payment and reversal rules, termination at will. NOT ordinary, flag each one: exclusivity
or a ban on promoting competitors; any fee, deposit or minimum the publisher owes; indemnities or liability beyond the
commissions; a required volume or posting schedule; a licence over the publisher's content beyond showing the links;
auto-renewing paid placements; a governing-law or arbitration clause outside the US; anything a content site as
described could not comply with.

Answer with one JSON object only:
{"ordinary": true|false, "flags": ["<clause, quoted or closely paraphrased, and why it matters>"], "summary": "<two sentences>"}

TERMS:
%(text)s"""


def ledger() -> list[dict]:
    return C.jlines(LEDGER)


def _recent(rows: list[dict], k: str, days: int) -> bool:
    for r in rows:
        if r["k"] == k and r["result"] in ("applied", "approved") and (C.dt.date.today() - C.dt.date.fromisoformat(r["day"])).days < days:
            return True
    return False


def plan() -> list[dict]:
    cl = C.clusters()
    cands = C.jload(K.FILE, {}) or {}
    cand_of = {b["k"]: cid for cid, c in cands.items() if c.get("state") in ("applying", "ready") for b in c.get("brands") or []}
    led = ledger()
    held = {r["k"] for r in led if r["result"].startswith("held")}
    picks: dict = {}
    for b in classify.brands():
        k = C.key(b)
        if b["status"] not in ("open", "declined") or _recent(led, k, C.REAPPLY_DAYS) or k in held:
            continue
        ours = K.assign(b, cl)
        if ours:
            rank, target = min(TIER_ORDER.get(cl[c]["tier"], 3) for c in ours), ours
        elif k in cand_of:
            rank, target = 4, [cand_of[k]]
        else:
            continue
        row = {"k": k, "net": b["net"], "id": b["id"], "name": b["name"], "brand": b["v"]["brand"] or b["name"], "url": b.get("url"),
               "status": b["status"], "clusters": target, "rank": rank, "epc": b.get("epc") or 0, "rate": b.get("rate")}
        slot = (b["net"], C.norm(row["brand"]))
        if slot not in picks or (row["epc"] or 0) > (picks[slot]["epc"] or 0):
            picks[slot] = row
    return sorted(picks.values(), key=lambda r: (r["rank"], -(r["epc"] or 0)))


def judge_terms(net: str, k: str, text: str) -> dict:
    import abpage
    TERMS.mkdir(parents=True, exist_ok=True)
    (TERMS / f"{k.replace(':', '-')}.txt").write_text(text)
    out = abpage.claude(TERMS_PROMPT % {"net": net, "text": text[:60000]}, tools=False, timeout=1200, tier="judge",
                        label="brandflow-terms")
    return {"ordinary": out.get("ordinary"), "flags": out.get("flags") or [], "summary": out.get("summary") or str(out.get("reason") or "")[:200]}


# ---- CJ ----------------------------------------------------------------------------------------------------------------
def _cj_status(t, adv_id: str) -> str:
    base = f"/member/publisher/{C.CJ_PUB}/advertiserSearch.json?publisherId={C.CJ_PUB}&pageSize=100"
    for st, ours in (("pending_applications", "applied"), ("active", "approved"), ("declined_applications", "declined")):
        page = 1
        while page < 30:
            adv = json.loads(_get(t, f"{base}&pageNumber={page}&relationshipStatus={st}")[1]).get("advertisers", [])
            if any(str(a["advertiserId"]) == adv_id for a in adv):
                return ours
            if len(adv) < 100:
                break
            page += 1
    return "unconfirmed"


def apply_cj(rows: list[dict], read_terms: bool = True) -> list[dict]:
    if not rows:
        return []
    home = f"https://members.cj.com/member/publisher/{C.CJ_PUB}/advertiserSearch.json?publisherId={C.CJ_PUB}&pageSize=1&pageNumber=1&relationshipStatus=active"
    t = _tab(home)
    out = []
    try:
        time.sleep(4)
        for r in rows:
            res = {"day": C.today(), "k": r["k"], "net": "cj", "name": r["name"], "clusters": r["clusters"], "was": r["status"]}
            try:
                s, txt = _get(t, f"/member/publisher/{C.CJ_PUB}/advertiser/{r['id']}/defaultProgramTerms.json")
                terms = json.loads(txt) if s == 200 else {}
                C.rec("terms", {"net": "cj", "id": r["id"], "k": r["k"], "status": s, "text": txt})
                join = (f"https://members.cj.com/member/accounts/publisher/affiliations/joinprograms.do?onJoin=clickSearch"
                        f"&advertiserId={r['id']}&publisherId={C.CJ_PUB}&norefresh=true")
                if s != 200 or "hasSpecialTerms" not in terms:
                    res.update(result="error", note=f"terms answered {s}")
                elif terms["hasSpecialTerms"]:
                    res.update(result="held_special_terms", terms_name=terms.get("name"))
                    if read_terms:
                        # The join page of a program with special terms only SHOWS them, behind "Accept and Apply".
                        t.call("Page.navigate", url=join)
                        time.sleep(7)
                        text = t.eval("document.body ? document.body.innerText : ''") or ""
                        C.rec("terms", {"net": "cj", "id": r["id"], "k": r["k"], "special": True, "text": text})
                        if "Accept" in text and len(text) > 400:
                            res["terms"] = judge_terms("CJ", r["k"], text)
                        t.call("Page.navigate", url=home)
                        time.sleep(3)
                else:
                    C.rec("apply-intent", {"net": "cj", "id": r["id"], "k": r["k"], "name": r["name"]})   # before the click: results are logged only after it
                    t.call("Page.navigate", url=join)
                    time.sleep(7)
                    t.call("Page.navigate", url=home)
                    time.sleep(3)
                    res["result"] = _cj_status(t, r["id"])
                    res["terms_name"] = terms.get("name")
            except Exception as e:
                res.update(result="error", note=f"{type(e).__name__}: {str(e)[:160]}")
            C.jappend(LEDGER, res)
            out.append(res)
            print(f"[apply] cj {r['name']}: {res['result']}", flush=True)
            time.sleep(2)
    finally:
        t.close()
    return out


# ---- Rakuten -----------------------------------------------------------------------------------------------------------
def apply_rakuten(rows: list[dict], read_terms: bool = True) -> list[dict]:
    if not rows:
        return []
    t = _tab("https://publisher.rakutenadvertising.com/advertisers/find")
    out = []
    try:
        time.sleep(12)
        for r in rows:
            res = {"day": C.today(), "k": r["k"], "net": "rakuten", "name": r["name"], "clusters": r["clusters"], "was": r["status"]}
            try:
                s, txt = _get(t, f"/api/advertisers/{r['id']}/default-terms")
                d = json.loads(txt) if s == 200 else {}
                C.rec("terms", {"net": "rakuten", "id": r["id"], "k": r["k"], "status": s, "text": txt})
                if s != 200 or "defaultTerms" not in d:
                    res.update(result="error", note=f"default-terms answered {s}")
                elif not d["defaultTerms"]:
                    res["result"] = "held_custom_terms"
                    if read_terms:
                        s2, text = _get(t, f"/api/advertisers/{r['id']}/terms")
                        C.rec("terms", {"net": "rakuten", "id": r["id"], "k": r["k"], "special": True, "status": s2, "text": text})
                        if s2 == 200 and len(text) > 400:
                            res["terms"] = judge_terms("Rakuten Advertising", r["k"], text)
                else:
                    C.rec("apply-intent", {"net": "rakuten", "id": r["id"], "k": r["k"], "name": r["name"]})
                    s3, _txt = _get(t, f"/api/partnerships/{r['id']}", {"method": "POST", "headers": {"content-type": "application/json"},
                                                                        "body": json.dumps({"siteID": int(C.RAKUTEN_SITE)})})
                    s4, txt4 = _get(t, f"/api/partnerships/{r['id']}")
                    st = (json.loads(txt4).get("status") if s4 == 200 else "") or ""
                    res["result"] = {"pending": "applied", "active": "approved", "declined": "declined"}.get(st, "unconfirmed")
                    if res["result"] == "unconfirmed":
                        res["note"] = f"POST answered {s3}; status reads {st or s4}"
            except Exception as e:
                res.update(result="error", note=f"{type(e).__name__}: {str(e)[:160]}")
            C.jappend(LEDGER, res)
            out.append(res)
            print(f"[apply] rakuten {r['name']}: {res['result']}", flush=True)
            time.sleep(2)
    finally:
        t.close()
    return out


# ---- the note that goes with an application (Awin and Impact ask for one) ------------------------------------------------
NOTE = ("Dealectric (dealectric.com) is a US site of buying guides and product comparisons for consumer electronics. "
        "We'd like to feature %(brand)s on our %(what)s pages, with current prices and any code you issue to us.")


def _note(r: dict) -> str:
    cl = C.clusters()
    cands = C.jload(K.FILE, {}) or {}
    nouns = [(cl.get(c) or cands.get(c) or {}).get("name") for c in r["clusters"]]
    nouns = [n for n in nouns if n][:2]
    return NOTE % {"brand": r["brand"], "what": " and ".join(nouns) or "product"}


# Judged once per distinct text: many programs reuse one network template with only the brand name changed.
_VERDICTS = C.DATA / "terms" / "verdicts.json"


def judge_cached(net: str, r: dict, text: str) -> dict:
    norm = re.sub(r"\s+", " ", text.replace(r["name"], "BRAND").replace(r["brand"], "BRAND")).strip()
    h = hashlib.sha1(f"{net}|{norm}".encode()).hexdigest()[:16]
    cache = C.jload(_VERDICTS, {}) or {}
    if h not in cache:
        v = judge_terms(net, r["k"], text)
        if v.get("ordinary") is None:
            return v          # the judge failed: don't remember it
        cache = C.jload(_VERDICTS, {}) or {}
        cache[h] = v
        C.jsave(_VERDICTS, cache)
    else:
        (TERMS / f"{r['k'].replace(':', '-')}.txt").write_text(text)
    return {**cache[h], "hash": h}


# ---- Awin --------------------------------------------------------------------------------------------------------------
# Every Awin program carries its own terms page (most are short commission notes). Barry, 2026-12-20: apply when the
# judge finds them ordinary, hold the rest. The join modal (memory network-apply-mechanics): pick our promotional space
# dealectric.com, write a note, tick "accepted", click Join.
AWIN_PROMO = "promo:3578520"

AWIN_JOIN_JS = r"""(async()=>{
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const b=document.querySelector("#actionProgramme");
if(!b){const ops=((document.querySelector("#profileOperations")||{}).innerText||"").replace(/\s+/g," ").trim();
 return JSON.stringify(/rejected/i.test(ops)?{rejected:ops.slice(0,200)}:{error:"no join button: "+ops.slice(0,120)})}
const before=b.innerText.trim(); if(before!=="Join Program") return JSON.stringify({before});
b.click(); await wait(3500);
const sel=document.querySelector("select[name=promotion]"), ta=document.querySelector("textarea[name=message]"), cb=document.querySelector("input[type=checkbox][name=accepted]");
if(!sel||!ta||!cb) return JSON.stringify({error:"join form fields missing"});
if(![...sel.options].some(o=>o.value==%(promo)s)) return JSON.stringify({error:"promotional space dealectric.com not offered"});
const $=window.jQuery;
sel.value=%(promo)s; ta.value=%(note)s; cb.checked=true;
if($){$(sel).trigger("change");$(ta).trigger("change").trigger("keyup");$(cb).trigger("change")} else {[sel,ta,cb].forEach(e=>e.dispatchEvent(new Event("change",{bubbles:true})))}
await wait(800);
const save=document.querySelector("button.modal_save"); if(!save) return JSON.stringify({error:"no Join button in the modal"});
if(save.className.includes("disabled")) return JSON.stringify({error:"Join stayed disabled"});
save.click(); await wait(6000);
const after=(document.querySelector("#actionProgramme")||{}).innerText;
return JSON.stringify({before,after:(after||"").trim(),modal:(document.querySelector(".modal_save")?"open":"closed")})
})()"""


def _awin_state(text: str) -> str:
    t = (text or "").lower()
    return "applied" if "pending" in t else "approved" if ("leave" in t or "promote" in t) else "unconfirmed"


def apply_awin(rows: list[dict], read_terms: bool = True) -> list[dict]:
    if not rows:
        return []
    pub = "3120687"
    t = _tab(f"https://ui.awin.com/awin/affiliate/{pub}/merchant-directory/index/tab/notJoined/page/1")
    out = []
    try:
        time.sleep(14)
        if "merchant-directory" not in (t.eval("location.pathname") or ""):
            raise RuntimeError("Awin is signed out in the Agent Chrome (README 'Sign-ins and the relay')")
        for r in rows:
            res = {"day": C.today(), "k": r["k"], "net": "awin", "name": r["name"], "clusters": r["clusters"], "was": r["status"]}
            try:
                s, html = _get(t, f"/awin/affiliate/{pub}/merchant-profile-terms/{r['id']}",
                               {"headers": {"X-Requested-With": "XMLHttpRequest"}})
                text = t.eval("(h=>new DOMParser().parseFromString(h,'text/html').body.innerText)(%s)" % json.dumps(html)) if s == 200 else ""
                text = re.sub(r"\n{3,}", "\n\n", (text or "").strip())
                C.rec("terms", {"net": "awin", "id": r["id"], "k": r["k"], "status": s, "text": text})   # short answers too: they were never saved
                if s != 200:
                    res.update(result="error", note=f"terms answered {s}")
                else:
                    body = re.sub(r"^\s*Revision History\s*Latest Version\s*[\d\-: ]*", "", text).strip()
                    v = judge_cached("Awin", r, text) if len(body) > 120 else {"ordinary": True, "flags": [], "summary": "no terms beyond Awin's own"}
                    res["terms"] = v
                    if v.get("ordinary") is not True:
                        res["result"] = "held_custom_terms" if v.get("ordinary") is False else "error"
                        if v.get("ordinary") is None:
                            res["note"] = "the terms judge gave no verdict"
                    else:
                        t.call("Page.navigate", url=f"https://ui.awin.com/awin/affiliate/{pub}/merchant-profile/{r['id']}")
                        time.sleep(9)
                        note = _note(r)
                        C.rec("apply-intent", {"net": "awin", "id": r["id"], "k": r["k"], "name": r["name"], "note": note})
                        d = json.loads(t.call("Runtime.evaluate", _timeout=60, returnByValue=True, awaitPromise=True,
                                              expression=AWIN_JOIN_JS % {"promo": json.dumps(AWIN_PROMO), "note": json.dumps(note)})["result"]["value"])
                        if d.get("error"):
                            res.update(result="error", note=d["error"])
                        elif d.get("rejected"):
                            res.update(result="declined", note=d["rejected"])
                        elif "after" not in d:
                            res.update(result=_awin_state(d["before"]), note=f"button already read {d['before']!r}")
                        else:
                            res.update(result=_awin_state(d["after"]), message=note)
                            if res["result"] == "unconfirmed":
                                res["note"] = f"button reads {d['after']!r}, modal {d['modal']}"
            except Exception as e:
                res.update(result="error", note=f"{type(e).__name__}: {str(e)[:160]}")
            C.jappend(LEDGER, res)
            out.append(res)
            print(f"[apply] awin {r['name']}: {res['result']}", flush=True)
            time.sleep(2)
    finally:
        t.close()
    return out


# ---- Impact ------------------------------------------------------------------------------------------------------------
# Each Impact brand has its own contract ("Contract Terms": payout, locking, attribution, change notice, reversal
# policy, sometimes brand-specific rules). Barry, 2026-12-20: apply when the judge finds it ordinary. The apply dialog has
# no checkbox: clicking Apply accepts the contract.
MARKET = "https://app.impact.com/secure/mediapartner/marketplace/new-campaign-marketplace-flow.ihtml"
IMPACT_FIND_JS = r"""(async()=>{
const r=await fetch("/secure/nositemesh/market/campaign/newAll.ihtml?joinState=&q="+encodeURIComponent(%(q)s)+"&featuredBrands=&categories=&sellsAt=&additional=&servicearea=&eligibility=&hcid=&sortBy=salepercent&sortOrder=DESC&tableId=t4892&page=1&startIndex=0&pageSize=50",{credentials:"include",headers:{"X-Requested-With":"XMLHttpRequest"}});
const x=await r.text(); let d; try{d=JSON.parse(x)}catch(e){return JSON.stringify({error:"listing answered "+r.status})}
const rec=d.records.find(z=>String(z._modalProperty.id)===%(id)s); if(!rec) return JSON.stringify({error:"brand not found in the listing"});
const m=rec._modalProperty, act=(rec.rowActionsCol_||[]).find(a=>/^(Apply|Join|Accept|Get Link)/.test(a.label||"")&&/openApplyModal/.test(a.url||""));
return JSON.stringify({state:m.state,joined:m.joined,eid:m.eid,apply:act?act.url:null})})()"""

IMPACT_APPLY_JS = r"""(async()=>{
const wait=ms=>new Promise(r=>setTimeout(r,ms));
eval(%(act)s.replace(/^javascript:/,"")); await wait(6000);
const dlg=[...document.querySelectorAll("[role=dialog], .modal, .iui-modal")].find(e=>e.offsetParent!==null&&/(Apply to|Join|Accept)/.test(e.innerText));
if(!dlg) return JSON.stringify({nodialog:true});   // pre-qualified brands ("Get Link") may join without a dialog
const ta=dlg.querySelector("textarea"); if(ta){ta.focus(); ta.value=%(note)s; ta.dispatchEvent(new Event("input",{bubbles:true})); ta.dispatchEvent(new Event("change",{bubbles:true}))}
await wait(600);
const ap=[...dlg.querySelectorAll("button")].find(b=>/^(Apply|Join|Accept|Get Link)/.test(b.innerText.trim())); if(!ap||ap.disabled) return JSON.stringify({error:"Apply button missing or disabled"});
ap.click(); await wait(7000);
const still=[...document.querySelectorAll("[role=dialog], .modal, .iui-modal")].filter(e=>e.offsetParent!==null).map(e=>e.innerText.replace(/\s+/g," ").slice(0,200));
return JSON.stringify({clicked:true,still})})()"""

IMPACT_STATE = {"PENDING_CAMPAIGN_APPROVAL": "applied", "JOINED": "approved", "ACTIVE": "approved", "DECLINED_BY_CAMPAIGN": "declined"}


def apply_impact(rows: list[dict], read_terms: bool = True) -> list[dict]:
    """One fresh tab per brand: in one long-lived tab every lookup after the second application failed (12-20 run)."""
    out = []
    for r in rows:
        try:
            out += _apply_impact_one(r)
        except Exception as e:
            res = {"day": C.today(), "k": r["k"], "net": "impact", "name": r["name"], "clusters": r["clusters"], "was": r["status"],
                   "result": "error", "note": f"{type(e).__name__}: {str(e)[:160]}"}
            C.jappend(LEDGER, res)
            out.append(res)
            print(f"[apply] impact {r['name']}: error", flush=True)
            if "signed out" in str(e):
                break
    return out


def _apply_impact_one(r: dict) -> list[dict]:
    rows = [r]
    out = []
    bt = bypass_tab(MARKET, IMPACT_HOSTS, "impact.com")
    with bt as t:
        time.sleep(14)
        if "marketplace" not in (t.eval("location.pathname") or "") and not (_impact_signin(t, bt.ctx) and (t.eval(f'location.href="{MARKET}"') or True)):
            raise RuntimeError("Impact is signed out (README 'Sign-ins and the relay')")
        time.sleep(12)
        def ev(js, to=90):
            v = t.call("Runtime.evaluate", _timeout=to, returnByValue=True, awaitPromise=True, expression=js)
            val = (v.get("result") or {}).get("value")
            if not isinstance(val, str):
                return {"error": f"page script gave {type(val).__name__}: {str(v.get('exceptionDetails') or v.get('result'))[:150]}"}
            return json.loads(val)
        for r in rows:
            res = {"day": C.today(), "k": r["k"], "net": "impact", "name": r["name"], "clusters": r["clusters"], "was": r["status"]}
            try:
                if "marketplace" not in (t.eval("location.pathname") or ""):
                    t.call("Page.navigate", url=MARKET)
                    time.sleep(12)
                f = ev(IMPACT_FIND_JS % {"q": json.dumps(r["name"][:40]), "id": json.dumps(str(r["id"]))})
                if f.get("error"):
                    res.update(result="error", note=f["error"])
                elif f["state"] not in ("NOT_APPLIED", "PRE_QUALIFIED") or not f.get("apply"):
                    res.update(result=IMPACT_STATE.get(f["state"], "unconfirmed"), note=f"listing already reads {f['state']}")
                else:
                    t.call("Page.navigate", url="https://app.impact.com/secure/mediapartner/directory/insertionorder/"
                                                f"marketplace-bulk-apply-flow.ihtml?c={f['eid']}")
                    time.sleep(10)
                    text = (t.eval("document.body ? document.body.innerText : ''") or "").strip()
                    C.rec("terms", {"net": "impact", "id": r.get("id"), "k": r["k"], "text": text})
                    if len(text) < 300 or "Payout" not in text:
                        res.update(result="error", note=f"contract page read {len(text)} chars")
                    else:
                        v = judge_cached("impact.com", r, text)
                        res["terms"] = v
                        if v.get("ordinary") is not True:
                            res["result"] = "held_custom_terms" if v.get("ordinary") is False else "error"
                            if v.get("ordinary") is None:
                                res["note"] = "the terms judge gave no verdict"
                        else:
                            t.call("Page.navigate", url=MARKET)
                            time.sleep(12)
                            note = _note(r)
                            C.rec("apply-intent", {"net": "impact", "id": r.get("id"), "k": r["k"], "name": r["name"], "note": note})
                            a = ev(IMPACT_APPLY_JS % {"act": json.dumps(f["apply"]), "note": json.dumps(note)}, 60)
                            if a.get("error"):
                                res.update(result="error", note=a["error"])
                            else:
                                f2 = ev(IMPACT_FIND_JS % {"q": json.dumps(r["name"][:40]), "id": json.dumps(str(r["id"]))})
                                res.update(result=IMPACT_STATE.get(f2.get("state"), "unconfirmed"), message=note,
                                           prequalified=f["state"] == "PRE_QUALIFIED")
                                if res["result"] == "unconfirmed":
                                    res["note"] = f"listing reads {f2.get('state') or f2.get('error')}; dialog {a.get('still')}"
            except Exception as e:
                import traceback
                where = traceback.extract_tb(e.__traceback__)[-1]
                res.update(result="error", note=f"{type(e).__name__}: {str(e)[:160]} (line {where.lineno})")
            C.jappend(LEDGER, res)
            out.append(res)
            print(f"[apply] impact {r['name']}: {res['result']}", flush=True)
            time.sleep(2)
    return out


APPLIERS = {"cj": apply_cj, "rakuten": apply_rakuten, "awin": apply_awin, "impact": apply_impact}


def run(cap: int = C.APPLY_CAP, only: str | None = None) -> dict:
    todo = plan()
    C.rec("apply-plan", {"cap": cap, "only": only, "todo": todo})   # recording: whom it decided to apply to; only a count was kept
    done = []
    for net, fn in APPLIERS.items():
        if only and only != net:
            continue
        done += fn([r for r in todo if r["net"] == net][:cap])
    counts: dict = {}
    for r in done:
        counts[r["result"]] = counts.get(r["result"], 0) + 1
    return {"planned": len(todo), "attempted": len(done), **counts,
            "no_applier": sorted({r["net"] for r in todo} - set(APPLIERS))}


def status() -> dict:
    """What changed since we applied: approvals to onboard, applications pending past NUDGE_DAYS, held terms."""
    by_key = {C.key(r): r for r in C.supply_rows()}
    led = ledger()
    last: dict = {}
    for r in led:
        last[r["k"]] = r
    approved, old_pending, held = [], [], []
    linked = {(p["net"], p["mid"]) for p in C.linked_programs()} | {(p["net"], C.norm(p["name"])) for p in C.linked_programs()}
    cls = C.jload(classify.FILE, {}) or {}
    for k, r in by_key.items():
        v = cls.get(k)
        if not (v and v["e"] == "yes" and v["kind"] == "brand" and r["us"]):
            continue
        if r["status"] == "joined" and (r["net"], r["id"]) not in linked and (r["net"], C.norm(v["brand"] or r["name"])) not in linked:
            approved.append({"k": k, "name": r["name"], "url": r.get("url"), "cats": v["cats"][:2]})
        if r["status"] == "pending":
            day = (last.get(k) or {}).get("day") or r.get("first_seen")
            age = (C.dt.date.today() - C.dt.date.fromisoformat(day)).days if day else None
            if age is None or age >= C.NUDGE_DAYS or k not in last:
                old_pending.append({"k": k, "name": r["name"], "url": r.get("url"), "applied": (last.get(k) or {}).get("day") or "before the flow",
                                    "cats": v["cats"][:2]})
    for k, r in last.items():
        if r["result"].startswith("held") and by_key.get(k, {}).get("status") == "open":
            held.append({"k": k, "name": r["name"], "why": r["result"], "terms": r.get("terms"), "clusters": r.get("clusters")})
    invited = [{"k": k, "name": r["name"], "url": r.get("url")} for k, r in by_key.items() if r["status"] == "invited"]
    return {"invited": invited, "approved_not_linked": approved, "pending_to_nudge": old_pending, "held_for_barry": held}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "run", "status"])
    ap.add_argument("--cap", type=int, default=C.APPLY_CAP)
    ap.add_argument("--only", choices=list(APPLIERS))
    ap.add_argument("--k", help="apply to this one planned program only (net:id), for tests")
    a = ap.parse_args()
    if a.cmd == "plan":
        for r in plan():
            print(f"{r['net']:8s} {r['status']:8s} {r['brand'][:28]:28s} {','.join(r['clusters'])[:40]:40s} epc {r['epc']} rate {r['rate']}")
        return 0
    if a.cmd == "run" and a.k:
        rows = [r for r in plan() if r["k"] == a.k]
        print(json.dumps(APPLIERS[rows[0]["net"]](rows) if rows else {"error": f"{a.k} is not in the plan"}, indent=1, ensure_ascii=False))
        return 0
    print(json.dumps(run(a.cap, a.only) if a.cmd == "run" else status(), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
