#!/usr/bin/env python3.12
"""Message a brand inside impact.com (Barry 2026-12-20: code asks may go through Impact's messaging when the brand
lists no email; same standing approval and same writing rules as mail, growth/outreach/.../pitch.md).

    python3.12 tools/impactmsg.py send --to "<brand as Impact lists it>" --body <plain-text file> --brand <Brand> \
        --kind <code-ask|reply|follow-up|match-request> [--dry-run]
    python3.12 tools/impactmsg.py read --to "<brand as Impact lists it>"      # the thread, newest last
    python3.12 tools/impactmsg.py list                                        # brands Impact lets us message

How it works (read 2026-12-20): the partner Inbox (impact-message.ihtml?route=/inbox) has a Compose icon
(svg.chat-create); it opens "Search for contacts..." (brands we joined or applied to; results in
.search-bar-popup-results .contact-item) and a "Write a message..." box with a Send button. Text must be typed with
real input events (CDP Input.insertText): setting the box's value is not seen by the page. The "Start Conversation"
panel on Active Contracts looks the same but only creates an empty channel and never posts. Messages are plain text,
so the body file is plain text with the sign-off written out. Our application notes (tools/brandflow/apply.py) show in
the same Inbox as the first message of each brand's thread.
Every send is logged to growth/inbox/sent.jsonl with "channel": "impact", like tools/mailsend.py's mail, so the
inbox routine and tools/brandflow/approvals.py see the ask. Runs in the Agent Chrome through a relay-bypass context
while the US-exit relay is on (growth/brandflow/README.md "Sign-ins and the relay").
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools" / "brandflow"))
sys.path.insert(0, str(ROOT / "tools"))
from supply import bypass_tab, IMPACT_HOSTS, _impact_signin  # noqa: E402

PAGE = "https://app.impact.com/secure/mediapartner/fr/impact-message.ihtml?route=/inbox"   # the partner Inbox
SENT = ROOT / "growth" / "inbox" / "sent.jsonl"

HELPERS = r"""
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const R=()=>{const roots=[];const walk=n=>{roots.push(n);for(const e of n.querySelectorAll("*"))if(e.shadowRoot)walk(e.shadowRoot)};walk(document);return roots};
const all=sel=>R().flatMap(r=>[...r.querySelectorAll(sel)]);
const vis=e=>{const b=e.getBoundingClientRect();const s=getComputedStyle(e);return b.width>0&&b.height>0&&s.visibility!="hidden"&&s.display!="none"};
const setVal=(el,v)=>{const proto=el.tagName=="TEXTAREA"?HTMLTextAreaElement.prototype:HTMLInputElement.prototype;
  Object.getOwnPropertyDescriptor(proto,"value").set.call(el,v);el.dispatchEvent(new Event("input",{bubbles:true}));el.dispatchEvent(new Event("change",{bubbles:true}))};
"""


class _Session:
    """A relay-bypass tab on Active Contracts, signed in; ev() runs page JS with the helpers loaded."""

    def __enter__(self):
        self.bt = bypass_tab(PAGE, IMPACT_HOSTS, "impact.com")
        self.t = self.bt.__enter__()
        time.sleep(14)
        if "login" in (self.t.eval("location.pathname") or ""):
            if not _impact_signin(self.t, self.bt.ctx):
                raise RuntimeError("Impact is signed out and Google sign-in did not complete")
            self.t.eval(f"location.href={json.dumps(PAGE)}")
            time.sleep(14)
        return self

    def __exit__(self, *exc):
        return self.bt.__exit__(*exc)

    def ev(self, js: str, timeout: int = 120) -> dict:
        r = self.t.call("Runtime.evaluate", _timeout=timeout, returnByValue=True, awaitPromise=True,
                        expression="(async()=>{" + HELPERS + js + "})()")
        v = (r.get("result") or {}).get("value")
        if not isinstance(v, str):
            return {"error": f"page script failed: {str(r.get('exceptionDetails') or r.get('result'))[:300]}"}
        return json.loads(v)


def _tab_run(js: str, timeout: int = 120) -> dict:
    try:
        with _Session() as S:
            return S.ev(js, timeout)
    except RuntimeError as e:
        return {"error": str(e)}


COMPOSE = ('await wait(3000); let c=null; for(let i=0;i<20;i++){c=all("svg.chat-create")[0]; if(c) break; await wait(1500)}'   # the Inbox can take 20 s to draw (12-26)
           'await wait(1500); if(!c) return JSON.stringify({error:"no Compose icon in the Inbox"});'
           'c.closest(".icon-button-container").click(); await wait(4000);'
           'const s=all("input").find(i=>i.placeholder=="Search for contacts..."); if(!s) return JSON.stringify({error:"no contact search after Compose"});'
           's.focus(); return JSON.stringify({ok:true})')

PICK = ('const its=all(".search-bar-popup-results .contact-item").filter(vis).map(e=>({e,name:(e.innerText||"").trim().split("\\n")[0].trim()}));'
        'const want=%s; const exact=its.filter(x=>x.name===want); const hit=exact.length===1?exact:(its.length===1?its:[]);'
        'if(hit.length!==1) return JSON.stringify({error:its.length?"several contacts match "+JSON.stringify(want)+": "+its.slice(0,8).map(x=>x.name).join(" | "):"no contact matches "+JSON.stringify(want)+" (the brand may not take messages)"});'
        'hit[0].e.click(); await wait(4000);'
        'const ta=all("textarea").filter(vis).find(t=>/Write a message/.test(t.placeholder)); if(!ta) return JSON.stringify({error:"no message box after picking"});'
        'let p=ta; for(let i=0;i<12&&p.parentElement;i++){p=p.parentElement; if(p.getBoundingClientRect().height>400) break}'
        'ta.focus(); return JSON.stringify({contact:hit[0].name, thread:(p.innerText||"").trim().slice(-4000)})')


def _open(S, to: str) -> dict:
    c = S.ev(COMPOSE)
    if c.get("error"):
        return c
    S.t.call("Input.insertText", text=to)
    time.sleep(4)
    return S.ev(PICK % json.dumps(to))


def list_contacts(prefix: str = "") -> dict:
    try:
        with _Session() as S:
            c = S.ev(COMPOSE)
            if c.get("error"):
                return c
            if prefix:
                S.t.call("Input.insertText", text=prefix)
                time.sleep(4)
            return S.ev('return JSON.stringify({contacts:all(".contact-item").filter(vis).map(e=>(e.innerText||"").trim().split("\\n")[0])})')
    except RuntimeError as e:
        return {"error": str(e)}


def _rec(kind: str, row, name=None) -> None:
    """Flywheel recording (tools/rec.py, DLC-517): save what this run saw. A no-op without the .dlx-record marker."""
    try:
        _t = str(Path(__file__).resolve().parents[1] / "tools")
        if _t not in sys.path:
            sys.path.append(_t)
        import rec
        rec.rec(kind, row, name)
    except Exception:  # noqa: BLE001
        pass


def read(to: str) -> dict:
    try:
        with _Session() as S:
            p = _open(S, to)
            _rec("impact-threads", {"to": to, "page": p})   # recording (private): the thread as read
            return p
    except RuntimeError as e:
        return {"error": str(e)}


def chunks(body: str) -> list[str]:
    """Impact's chat drops line breaks inside a message (12-20: Renogy's ask arrived as one run-on block), so each
    paragraph goes as its own message; the sign-off lines join into one ("Thanks, Barry (Barry Yao, Dealectric)")."""
    paras = [" ".join(p.split()) for p in body.strip().split("\n\n") if p.strip()]
    if len(paras) >= 2 and len(paras[0]) < 50 and paras[0].endswith(","):
        paras[1] = paras[0] + " " + paras[1]      # "Hi Renogy team," rides with the first paragraph
        paras = paras[1:]
    if len(paras) >= 2 and paras[-1].lower().startswith("thanks"):
        lines = [x.strip() for x in body.strip().split("\n\n")[-1].splitlines() if x.strip()]
        paras[-1] = lines[0].rstrip(",") + ", " + (lines[1] if len(lines) > 1 else "") + (". " + " ".join(lines[2:]) if len(lines) > 2 else "")
    return paras


def send(to: str, body: str, brand: str, kind: str, dry_run: bool = False) -> dict:
    """Types each paragraph for real, clicks Send, and logs the message only once every paragraph shows in the
    thread (compared without whitespace) and the box is empty again."""
    body = body.strip()
    if len(body) < 40:
        return {"error": "body is too short"}
    parts = chunks(body)
    squash = lambda x: "".join(x.split())
    sent_parts = 0
    try:
        with _Session() as S:
            p = _open(S, to)
            if p.get("error"):
                return p
            if dry_run:
                return {"dry_run": True, "contact": p["contact"], "messages": parts, "thread_before": p.get("thread", "")[-300:]}
            # recording (private): the thread as it stood and the message, before the first part is sent
            _rec("impact-out", {"to": to, "brand": brand, "kind": kind, "body": body, "thread_before": p.get("thread", "")})
            for part in parts:
                S.ev('const ta=all("textarea").filter(vis).find(t=>/Write a message/.test(t.placeholder)); ta.focus(); return "{}"')
                S.t.call("Input.insertText", text=part)
                time.sleep(1.2)
                chk = S.ev('const ta=all("textarea").filter(vis).find(t=>/Write a message/.test(t.placeholder));'
                           'const ss=all("button").filter(vis).filter(b=>(b.innerText||"").trim()=="Send");'
                           'return JSON.stringify({len:ta?ta.value.length:-1,sends:ss.length,disabled:ss[0]?ss[0].disabled:null})')
                if chk.get("len", 0) < len(part) * 0.9 or chk.get("sends") != 1 or chk.get("disabled"):
                    return {"error": f"message box or Send not ready ({chk}) after {sent_parts} of {len(parts)} parts"}
                S.ev('all("button").filter(vis).find(b=>(b.innerText||"").trim()=="Send").click(); return "{}"')
                time.sleep(5)
                sent_parts += 1
            time.sleep(3)
            after = S.ev('const ta=all("textarea").filter(vis).find(t=>/Write a message/.test(t.placeholder));'
                         'return JSON.stringify({left:ta?ta.value.length:-1,text:document.body.innerText})')
            page = squash(after.get("text") or "")
            missing = [i for i, part in enumerate(parts) if squash(part)[:60] not in page]
            res = {"contact": p["contact"], "messages": len(parts), "box_left": after.get("left"), "missing_parts": missing}
            if missing or after.get("left"):
                return {"error": "not every part shows in the thread", **res}
    except RuntimeError as e:
        return {"error": f"{e} (after {sent_parts} parts sent)"}
    rec = {"ts": dt.datetime.now().astimezone().isoformat(timespec="seconds"), "channel": "impact",
           "to": [f"impact:{res['contact']}"], "cc": [], "subject": None, "brand": brand, "kind": kind,
           "chars": len(body), "messages": len(parts)}
    with open(SENT, "a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return {"sent": True, **res, "logged": str(SENT.relative_to(ROOT))}


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("send")
    s.add_argument("--to", required=True, help="the brand's name, or enough of it that Impact's contact search finds one")
    s.add_argument("--body", required=True, help="plain-text file")
    s.add_argument("--brand", required=True)
    s.add_argument("--kind", required=True, choices=["code-ask", "reply", "follow-up", "match-request"])
    s.add_argument("--dry-run", action="store_true")
    r = sub.add_parser("read")
    r.add_argument("--to", required=True)
    li = sub.add_parser("list")
    li.add_argument("prefix", nargs="?", default="")
    a = ap.parse_args()
    if a.cmd == "send":
        out = send(a.to, Path(a.body).read_text(), a.brand, a.kind, a.dry_run)
    elif a.cmd == "read":
        out = read(a.to)
    else:
        out = list_contacts(a.prefix)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if not out.get("error") else 1


if __name__ == "__main__":
    sys.exit(main())
