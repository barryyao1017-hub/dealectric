#!/usr/bin/env python3.12
"""Brand flow (Barry 2026-12-19): finds new brands on the affiliate networks, applies to their programs, and creates
new clusters for the page flow. Write-up: growth/brandflow/README.md. This is the script stage; the routine
(dealectric-brand-flow) reads its report and does what needs judgement.

    python3.12 tools/brandflow/run.py weekly [--no-apply] [--no-propose] [--cap N]
    python3.12 tools/brandflow/run.py report            # rebuild today's report from the files, run nothing

    supply    every advertiser on each network, with our status          (supply.py; Agent Chrome, reads only)
    classify  which are US electronics brands, and what they sell         (classify.py; worker, gather tier)
    propose   categories outside our clusters -> candidate clusters       (clusters.py; worker, research tier)
    gate      enough linkable brands, a real commission, demand, a considered purchase
    apply     standard-terms applications, existing clusters first        (apply.py; Agent Chrome)
    create    candidates with MIN_APPROVED approved brands -> growth/pageflow/clusters.json (2 a week at most)
    tag       "clusters" on src/links.json entries, so the page flow finds the programs
    report    growth/brandflow/runs/<day>.md and .json

Nothing is committed or pushed here.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import apply as A  # noqa: E402
import classify  # noqa: E402
import clusters as K  # noqa: E402
import supply  # noqa: E402


def _step(res: dict, name: str, fn):
    t0 = time.time()
    print(f"[brandflow] {name} ...", flush=True)
    try:
        res[name] = fn()
    except Exception as e:   # a failed step is reported; the later steps work from the files already on disk
        res[name] = {"error": f"{type(e).__name__}: {str(e)[:300]}"}
    res[name + "_s"] = round(time.time() - t0)
    print(f"[brandflow] {name}: {json.dumps(res[name], ensure_ascii=False)[:600]}", flush=True)


def report(res: dict | None = None) -> str:
    day = C.today()
    res = res if res is not None else (C.jload(C.RUNS / f"{day}.json") or {})
    st = A.status()
    cands = C.jload(K.FILE, {}) or {}
    brands = classify.brands()
    cl = C.clusters()
    L = [f"# Brand flow, {day}", ""]
    sup = res.get("supply") or {}
    L.append("## Networks read")
    for net in C.NETWORKS:
        v = sup.get(net)
        if v is None:
            d = C.jload(C.SUPPLY / f"{net}.json")
            v = {"rows": len(d["rows"]), "note": f"not read today; file of {d['pulled']}"} if d else {"error": supply.NO_READER.get(net, "not read")}
        L.append(f"- **{net}**: " + (f"NOT READ. {v['error']}" if "error" in v else
                                     ", ".join(f"{k} {x}" for k, x in v.items() if x is not None)))
    L += ["", "## Electronics brands found",
          f"{len(brands)} US electronics brands across the networks read "
          f"({sum(b['status'] == 'joined' for b in brands)} joined, {sum(b['status'] == 'pending' for b in brands)} pending, "
          f"{sum(b['status'] == 'declined' for b in brands)} declined, {sum(b['status'] == 'open' for b in brands)} open). "
          f"{sum(bool(K.assign(b, cl)) for b in brands)} sell in a cluster we already have."]
    if res.get("classify"):
        L.append(f"Classified this run: {json.dumps(res['classify'], ensure_ascii=False)}")
    ap = res.get("apply")
    L += ["", "## Applications this run"]
    if ap is None:
        L.append("None (apply step not run).")
    else:
        L.append(json.dumps(ap, ensure_ascii=False))
        for r in [x for x in A.ledger() if x["day"] == day]:
            t = r.get("terms") or {}
            L.append(f"- {r['net']} **{r['name']}** ({', '.join(r.get('clusters') or [])}): {r['result']}"
                     + (f" — terms read: {'nothing unusual' if t.get('ordinary') else 'FLAGS: ' + '; '.join(t.get('flags') or [])[:300]}" if t else "")
                     + (f" — {r['note']}" if r.get("note") else ""))
    L += ["", "## Candidate clusters"]
    for state in ("ready", "applying", "candidate", "created", "held"):
        for cid, c in cands.items():
            if c.get("state") != state:
                continue
            g = c.get("gate") or {}
            L.append(f"- **{cid}** ({c.get('name')}): {state}. {g.get('linkable', '?')} linkable brands ({g.get('approved', 0)} approved, "
                     f"{g.get('pending', 0)} pending, {g.get('open', 0)} open, {g.get('declined', 0)} declined), typical price "
                     f"${c.get('typical_price')}, commission about ${g.get('commission')}"
                     + (f". Fails: {'; '.join(g['why'])}" if g.get("why") else "")
                     + (f". Created {c['created']}" if c.get("created") else ""))
    if not cands:
        L.append("None yet.")
    if res.get("create"):
        L.append(f"\nCreated this run: {json.dumps(res['create'], ensure_ascii=False)}")
    L += ["", "## For the routine's agent"]
    L.append(f"### Invitations waiting for our answer ({len(st['invited'])}): accepting an invitation is allowed")
    L += [f"- {x['name']} ({x['k']}) {x.get('url') or ''}" for x in st["invited"]] or ["- none"]
    L.append(f"### Approved, no src/links.json entry yet ({len(st['approved_not_linked'])})")
    L += [f"- {x['name']} ({x['k']}; {', '.join(x['cats'])}) {x.get('url') or ''}" for x in st["approved_not_linked"]] or ["- none"]
    L.append(f"### Pending {C.NUDGE_DAYS}+ days or from before the flow: nudge ({len(st['pending_to_nudge'])})")
    L += [f"- {x['name']} ({x['k']}; applied {x['applied']}; {', '.join(x['cats'])})" for x in st["pending_to_nudge"]] or ["- none"]
    L.append(f"### Held for Barry: terms beyond the standard ones ({len(st['held_for_barry'])})")
    for x in st["held_for_barry"]:
        t = x.get("terms") or {}
        L.append(f"- {x['name']} ({x['k']}; {', '.join(x.get('clusters') or [])}): {x['why']}"
                 + (f" — {'nothing unusual found' if t.get('ordinary') else 'FLAGS: ' + '; '.join(t.get('flags') or [])[:400]}. {t.get('summary', '')}" if t else " — terms not read"))
    if not st["held_for_barry"]:
        L.append("- none")
    try:      # the approval-to-code pipeline the inbox works daily (tools/brandflow/approvals.py)
        import approvals
        pipe = approvals.build()
        L += ["", "## Approval-to-code pipeline (the inbox routine works it daily)",
              "Stages: " + ", ".join(f"{k} {v}" for k, v in pipe["counts"].items())]
        for stg in ("code_to_onboard", "onboard", "ask", "follow_up"):
            rs = [r["brand"] for r in pipe["rows"] if r["stage"] == stg]
            if rs:
                L.append(f"- {stg} ({len(rs)}): " + ", ".join(rs[:40]) + (" ..." if len(rs) > 40 else ""))
    except Exception as e:
        L += ["", f"## Approval-to-code pipeline: not read ({type(e).__name__}: {e})"]
    if res.get("tag", {}).get("tagged"):
        L += ["", "## links.json entries tagged with clusters", ", ".join(res["tag"]["tagged"])]
    text = "\n".join(L) + "\n"
    C.RUNS.mkdir(parents=True, exist_ok=True)
    (C.RUNS / f"{day}.md").write_text(text)
    return text


def weekly(apply: bool = True, propose: bool = True, cap: int = C.APPLY_CAP) -> dict:
    res: dict = {"day": C.today()}
    _step(res, "supply", supply.pull)
    _step(res, "classify", classify.run)
    if propose:
        _step(res, "propose", K.propose)
    _step(res, "gate", K.gate)
    if apply:
        _step(res, "apply", lambda: A.run(cap))
        _step(res, "supply_after", supply.pull)     # statuses after applying: instant approvals count at once
        _step(res, "gate_after", K.gate)
    _step(res, "create", K.create)
    _step(res, "tag", K.tag)
    C.jsave(C.RUNS / f"{res['day']}.json", res)
    report(res)
    C.jappend(C.DATA / "log.jsonl", {"day": res["day"], "what": "weekly run",
                                     **{k: v for k, v in res.items() if k in ("apply", "create", "gate_after", "gate")}})
    print(f"[brandflow] report: {C.RUNS / (res['day'] + '.md')}", flush=True)
    return res


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["weekly", "report"])
    ap.add_argument("--no-apply", action="store_true")
    ap.add_argument("--no-propose", action="store_true")
    ap.add_argument("--cap", type=int, default=C.APPLY_CAP)
    a = ap.parse_args()
    if a.cmd == "report":
        print(report())
        return 0
    res = weekly(apply=not a.no_apply, propose=not a.no_propose, cap=a.cap)
    return 1 if any(isinstance(v, dict) and "error" in v for k, v in res.items() if k in ("supply", "classify", "gate")) else 0


if __name__ == "__main__":
    sys.exit(main())
