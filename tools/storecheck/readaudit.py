#!/usr/bin/env python3.12
"""Reader audit (Barry, 2026-12-06): are the Haiku store readers right? Each day a random sample of the products the
Haiku agents read is read again, blind, by Fable 5.2 agents on the same brief (growth/storecheck/reader-brief.md), each
in its own browser context of the Agent Chrome, and the two answers are compared field by field.

The sample has two strata of the same size, drawn at random (seeded by the day):
  changed    Haiku's answer would change the record (stock, price, ship date, list price, automatic discount, or the
             page no longer sells the product): catches the readers inventing changes.
  unchanged  Haiku's answer matches the record: catches the readers missing a change.
The Fable agents never see Haiku's answer or the stratum.

    python3.12 tools/storecheck/readaudit.py sample  [--day D] [--n 10]
    python3.12 tools/storecheck/readaudit.py run     [--day D] [--agents 4] [--batch 5]
    python3.12 tools/storecheck/readaudit.py compare [--day D]
        Writes growth/stock/<day>/readaudit/findings.json: one finding per field where Haiku and Fable disagree.
        The store-check agent re-reads the store for each one and sets "cause": haiku (Haiku was wrong), fable (the
        auditor was wrong), drift (the store changed between the two reads) or unclear, with a "note".
    python3.12 tools/storecheck/readaudit.py close   [--day D]
        Refuses while a finding has no cause. For each product with a "haiku" finding it puts Fable's answer into
        agent-status.json (before settle, so settle writes the right fact; after settle it says to use setfact).
        Appends the day to growth/storecheck/readaudit-log.jsonl.
    python3.12 tools/storecheck/readaudit.py summary [--days 7]
"""
from __future__ import annotations

import datetime as dt
import json
import random
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import agentread as AR  # noqa: E402

ROOT = AR.ROOT
MODEL = "claude-fable-5-2"     # Barry 12-06: auditors are Fable; the readers are Haiku
SUB = "readaudit"
LOG = ROOT / "growth" / "storecheck" / "readaudit-log.jsonl"
CAUSES = ("haiku", "fable", "drift", "unclear")
FIELDS = ("identity", "status", "price", "list_price", "auto", "ships_date")


def opt(argv, k, default=None):
    return argv[argv.index(k) + 1] if k in argv else default


def day_of(argv) -> str:
    return opt(argv, "--day") or dt.date.today().isoformat()


def rdir(day: str) -> Path:
    return AR.day_dir(day) / SUB


def rec_status(p: dict) -> str:
    return "sold" if p.get("in_stock") is False else "pre" if p.get("preorder") else "now"


def rec_ships(p: dict) -> str | None:
    t = re.sub(r"\s*\(.*\)$", "", str(p.get("preorder") or "")).strip()
    for f in ("%b %d, %Y", "%B %d, %Y", "%Y-%m-%d"):
        try:
            return dt.datetime.strptime(t, f).date().isoformat()
        except ValueError:
            pass
    return t or None


def neq(a, b) -> bool:
    if a is None or b is None:
        return (a is None) != (b is None)
    return abs(float(a) - float(b)) >= 0.01


def changes(p: dict, s: dict) -> list[str]:
    """What Haiku's answer would change on the record (empty: the record stands)."""
    if s.get("store_identity"):
        return ["identity"]
    if s["status"] == "unknown":
        return []
    out = []
    if s["status"] != rec_status(p):
        out.append("status")
    if s.get("price") is not None and neq(s["price"], p.get("price")):
        out.append("price")
    if "list_price" in s and "list_price" in p and neq(s.get("list_price"), p.get("list_price")):
        out.append("list_price")
    if "auto" in s and neq((s.get("auto") or {}).get("total"), (p.get("deal") or {}).get("auto_total")):
        out.append("auto")
    if s["status"] == "pre" and rec_status(p) == "pre" and s.get("ships_date") and s["ships_date"] != rec_ships(p):
        out.append("ships_date")
    return out


# ---------------------------------------------------------------- sample / run

def cmd_sample(argv) -> int:
    day, n = day_of(argv), int(opt(argv, "--n") or 10)
    st = AR.load_status(day)
    if not st:
        raise SystemExit(f"no agent-status.json for {day}: run agentread.py merge first")
    recs = {p["slug"]: p for p in AR.store_products()}
    strata: dict[str, list] = {"changed": [], "unchanged": []}
    why = {}
    for slug, s in sorted(st.items()):
        p = recs.get(slug)
        if not p or (s["status"] == "unknown" and not s.get("store_identity")):
            continue   # Haiku could not read it: the script's answer stands, nothing of Haiku's to audit
        ch = changes(p, s)
        strata["changed" if ch else "unchanged"].append(slug)
        why[slug] = ch
    rng = random.Random(f"readaudit-{day}")
    pick = {k: sorted(rng.sample(v, min(n, len(v)))) for k, v in strata.items()}
    items = [{**AR.item(recs[s]), "_stratum": k, "_changes": why[s]} for k, v in pick.items() for s in v]
    rng.shuffle(items)
    d = rdir(day)
    d.mkdir(parents=True, exist_ok=True)
    (d / "sample.json").write_text(json.dumps({"day": day, "pool": {k: len(v) for k, v in strata.items()},
                                                "items": items}, indent=1, ensure_ascii=False) + "\n")
    print(f"reader audit sample: {len(pick['changed'])} of {len(strata['changed'])} changed, "
          f"{len(pick['unchanged'])} of {len(strata['unchanged'])} unchanged -> {d / 'sample.json'}", flush=True)
    return 0


def cmd_run(argv) -> int:
    if AR.fable_paused() and not opt(argv, "--model") and not AR.W.on():
        print(f"{'code' if 'code' in __file__ else 'reader'} audit: {AR.fable_paused()}", flush=True)
        return 0
    day = day_of(argv)
    d = rdir(day)
    items = json.loads((d / "sample.json").read_text())["items"]
    n_agents, size = int(opt(argv, "--agents") or 4), int(opt(argv, "--batch") or 5)
    import japanthrottle as JT  # TEMPORARY Japan trip, off 12-30 (japanthrottle.py)
    n_agents = JT.agents(n_agents)
    slugs = {x["slug"] for x in items}
    have = AR.results(AR.day_dir(day), slugs, SUB)
    todo = [{k: v for k, v in x.items() if not k.startswith("_")} for x in items if x["slug"] not in have]   # blind
    start = len(list(d.glob("b[0-9][0-9][0-9].json")))
    batches = [(f"b{start + i // size + 1:03d}", todo[i:i + size]) for i in range(0, len(todo), size)]
    shown = AR.W.claude_model("judge") if AR.W.on() else MODEL   # 12-20: Opus in a .dlx-no-fable checkout
    print(f"reader audit: {len(todo)} products in {len(batches)} batches, {n_agents} {shown} agents at a time", flush=True)
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=n_agents) as pool:
        futs = []
        for name, its in batches:
            futs.append(pool.submit(AR.run_batch, AR.day_dir(day), name, its, MODEL, SUB, AR.BRIEF, "judge", "claude"))   # 12-12: the master's own check of the worker stays on Claude (Fable; Opus while Fable is out)
            time.sleep(3)
        for f in futs:
            f.result()
    tot = {"model": shown, "secs": round(time.time() - t0)}
    for f in d.glob("b*-run.json"):
        r = json.loads(f.read_text())
        for k in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"):
            tot[k] = tot.get(k, 0) + ((r.get("usage") or {}).get(k) or 0)
        tot["cost_usd_list"] = round(tot.get("cost_usd_list", 0) + (r.get("cost_usd_list") or 0), 2)
    (d / "usage.json").write_text(json.dumps(tot, indent=1) + "\n")
    have = AR.results(AR.day_dir(day), slugs, SUB)
    print(f"reader audit: Fable read {len(have)}/{len(slugs)} in {tot['secs'] // 60} min "
          f"(list-price value ${tot.get('cost_usd_list', 0)})", flush=True)
    return 0


# ---------------------------------------------------------------- compare

def fields(s: dict) -> dict:
    return {"identity": "different" if s.get("store_identity") else "match", "status": s["status"], "price": s.get("price"),
            "list_price": s.get("list_price"), "auto": (s.get("auto") or {}).get("total") if "auto" in s else "n/a",
            "ships_date": s.get("ships_date") if s["status"] == "pre" else None}


def cmd_compare(argv) -> int:
    day = day_of(argv)
    d = rdir(day)
    sample = json.loads((d / "sample.json").read_text())
    stratum = {x["slug"]: x["_stratum"] for x in sample["items"]}
    hk = AR.load_status(day)
    fb_rows = AR.results(AR.day_dir(day), set(stratum), SUB)
    products, findings = [], []
    for slug, k in sorted(stratum.items()):
        h = hk.get(slug, {}).get("_haiku") or hk.get(slug)
        if slug not in fb_rows or not h:
            products.append({"slug": slug, "stratum": k, "checked": 0, "why": "Fable left it unread"})
            continue
        fr = fb_rows[slug]
        f = AR.to_status(fr)
        if f["status"] == "unknown" and not f.get("store_identity"):
            products.append({"slug": slug, "stratum": k, "checked": 0, "why": "Fable could not read it: " + f.get("evidence", "")[:120]})
            continue
        a, b = fields(h), fields(f)
        names = ["identity"] if "different" in (a["identity"], b["identity"]) else [
            x for x in FIELDS if not (x == "auto" and "n/a" in (a["auto"], b["auto"]))
            and not (x == "ships_date" and "pre" not in (a["status"], b["status"]))]
        n = 0
        for x in names:
            n += 1
            va, vb = a[x], b[x]
            same = (not neq(va, vb)) if x in ("price", "list_price", "auto") and "n/a" not in (va, vb) else va == vb
            if not same:
                findings.append({"slug": slug, "stratum": k, "field": x, "haiku": va, "fable": vb,
                                 "haiku_evidence": h.get("evidence", "")[:400], "fable_evidence": f.get("evidence", "")[:400],
                                 "url": next((i["url"] for i in sample["items"] if i["slug"] == slug), None),
                                 "cause": None, "note": ""})
        products.append({"slug": slug, "stratum": k, "checked": n})
    old = json.loads((d / "findings.json").read_text()) if (d / "findings.json").exists() else {"findings": []}
    keep = {(x["slug"], x["field"]): x for x in old["findings"] if x.get("cause")}
    for x in findings:   # a re-run keeps causes already set
        if (x["slug"], x["field"]) in keep:
            x.update(cause=keep[(x["slug"], x["field"])]["cause"], note=keep[(x["slug"], x["field"])].get("note", ""))
    (d / "findings.json").write_text(json.dumps({"day": day, "products": products, "findings": findings},
                                                indent=1, ensure_ascii=False) + "\n")
    line = scoreline(products, findings)
    print(line, flush=True)
    for i, x in enumerate(findings):
        print(f"  [{i}] {x['stratum']:9} {x['slug']} {x['field']}: Haiku {x['haiku']} / Fable {x['fable']}", flush=True)
    return 0


def scoreline(products, findings) -> str:
    out = []
    for k in ("changed", "unchanged"):
        ps = [p for p in products if p["stratum"] == k]
        c = sum(p["checked"] for p in ps)
        dis = sum(1 for x in findings if x["stratum"] == k)
        out.append(f"{k} {len([p for p in ps if p['checked']])}/{len(ps)} products, {dis}/{c} fields disagree")
    return "reader audit (Fable vs Haiku): " + "; ".join(out)


# ---------------------------------------------------------------- close / summary

def cmd_close(argv) -> int:
    day = day_of(argv)
    d = rdir(day)
    j = json.loads((d / "findings.json").read_text())
    bad = [x for x in j["findings"] if x.get("cause") not in CAUSES]
    if bad:
        raise SystemExit(f"{len(bad)} findings have no cause yet ({' / '.join(CAUSES)}): "
                         + "; ".join(f"{x['slug']} {x['field']}" for x in bad))
    wrong = sorted({x["slug"] for x in j["findings"] if x["cause"] == "haiku"})
    if wrong:
        sd = AR.day_dir(day)
        settled = (sd / "status-final.json").exists()
        st = json.loads((sd / "agent-status.json").read_text())
        fb = AR.results(sd, set(wrong), SUB)
        for s in wrong:
            if s in fb and "_haiku" not in st.get(s, {}):
                st[s] = {**AR.to_status(fb[s]), "how": "fable-audit", "_haiku": st.get(s)}
        (sd / "agent-status.json").write_text(json.dumps(st, indent=1, ensure_ascii=False) + "\n")
        print(f"Fable's answer now stands in agent-status.json for {', '.join(wrong)}"
              + ("; settle already ran today, so fix these records with tools/setfact.py" if settled else
                 "; settle will use it"), flush=True)
    lines = [l for l in (LOG.read_text().splitlines() if LOG.exists() else []) if json.loads(l).get("day") != day]
    for p in j["products"]:
        lines.append(json.dumps({"day": day, "kind": "product", **p}, ensure_ascii=False))
    for x in j["findings"]:
        lines.append(json.dumps({"day": day, "kind": "finding", **{k: v for k, v in x.items() if not k.endswith("evidence")}},
                                ensure_ascii=False))
    LOG.write_text("\n".join(lines) + "\n")
    print(f"reader audit {day} closed -> {LOG.relative_to(ROOT)}")
    print(summary(7))
    return 0


def summary(days: int = 7) -> str:
    if not LOG.exists():
        return "reader audit: no runs logged yet"
    rows = [json.loads(l) for l in LOG.read_text().splitlines() if l.strip()]
    last = sorted({r["day"] for r in rows})[-days:]
    rows = [r for r in rows if r["day"] in last]
    out, causes = [], {}
    for k in ("changed", "unchanged"):
        c = sum(r.get("checked", 0) for r in rows if r["kind"] == "product" and r["stratum"] == k)
        w = sum(1 for r in rows if r["kind"] == "finding" and r["stratum"] == k and r.get("cause") == "haiku")
        out.append(f"{k} {w}/{c} fields Haiku wrong ({100 * w / c:.1f}%)" if c else f"{k} none")
    for r in rows:
        if r["kind"] == "finding":
            causes[r.get("cause")] = causes.get(r.get("cause"), 0) + 1
    return (f"reader audit {len(last)}d ({last[0]}..{last[-1]}): " + "; ".join(out)
            + "; disagreements by cause: " + (", ".join(f"{k} {v}" for k, v in sorted(causes.items())) or "none"))


if __name__ == "__main__":
    cmds = {"sample": cmd_sample, "run": cmd_run, "compare": cmd_compare, "close": cmd_close,
            "summary": lambda a: print(summary(int(opt(a, "--days") or 7))) or 0}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(2)
    sys.exit(cmds[sys.argv[1]](sys.argv[2:]))
