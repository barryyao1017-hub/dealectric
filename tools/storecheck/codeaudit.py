#!/usr/bin/env python3.12
"""Code cart audit (Barry, 2026-12-06): the cart-test script's answer goes to an auditor agent when it shows a sign of
doubt. The auditor (a Fable 5.2 agent, Barry 12-06, on growth/storecheck/code-audit-brief.md, in its own browser context of the Agent
Chrome) tests the pair again the way a shopper would and its answer is recorded as the pair's newest row, so `settle`
counts it.

Signals (any one sends the pair to the auditor):
  refused        the code was refused (marked "after a pass" when it passed at the last run): the BLUETTI kits
                 wrongly marked refused.
  changed        the answer moved since the last run: accepted <-> refused, or the amount off moved.
  other lines    the cart held lines other than our item (an add-on, a protection plan, a gift): BougeRV's Worry-Free
                 line, the Seel line Creality added.
  mismatch       the amount differs from the code's stated percent or dollar value, or a discount line in the cart is
                 not our code (an automatic discount): GGP10, Lumary.
  ambiguous      a kit or bundle, or a product with several variants the script could not match by name.
  errored        the test errored, timed out, was inconclusive, or the store was rate-limiting.
  new code       the first test of a code.

    python3.12 tools/storecheck/codeaudit.py signals [--day CODES_DAY] [--stock-day DAY] [--max 80]
    python3.12 tools/storecheck/codeaudit.py run     [--day CODES_DAY] [--agents 6] [--batch 8]
    python3.12 tools/storecheck/codeaudit.py apply   [--day CODES_DAY]

Files: growth/codes/<day>-audit/signals.json, a<NNN>.json / a<NNN>-results.md / a<NNN>-run.json, applied.json.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(HERE))
import codesweep as C  # noqa: E402
import plan as P  # noqa: E402
import codes as KC  # noqa: E402
import agentread as AR  # noqa: E402

MODEL = "claude-fable-5-2"   # Barry 12-06: the auditor is Fable; the readers stay Haiku (agentread.MODEL)

BRIEF = ROOT / "growth" / "storecheck" / "code-audit-brief.md"
KIT = re.compile(r"\bkit\b|bundle|combo|\s\+\s", re.I)
RATE = re.compile(r"\b429\b|rate.?limit|too many|timed? ?out|timeout", re.I)
ORDER = ["refused after a pass", "changed", "new code", "refused", "mismatch", "other lines", "errored", "ambiguous"]
STORE_CAP = 12   # pairs a day per store unless stores.json gives the store a smaller cart budget (ALLPOWERS limits us)

PROMPT = """You audit coupon-code cart tests for a shopping site. Read the brief at {brief} and follow it exactly.
<repo> in the brief is {root}. Today is {today}.
Your pairs are in {items}; test them all, in the order listed.
Write your results to {out}. Do not open any other file under {root} except the ones the brief names."""


def opt(argv, k, default=None):
    return argv[argv.index(k) + 1] if k in argv else default


def audit_dir(day: str) -> Path:
    d = ROOT / "growth" / "codes" / f"{day}-audit"
    d.mkdir(parents=True, exist_ok=True)
    return d


def key_str(k: tuple) -> str:
    return "|".join(map(str, k))


def terms(c: dict | None) -> str:
    if not c:
        return "unknown"
    v = c.get("value")
    t = c.get("type")
    s = f"{v:g}% off" if t == "percentage" and v is not None else (f"${v:,.2f} off" if t == "fixed" and v is not None else "")
    return "; ".join(x for x in (s, c.get("terms")) if x)


def expected_off(c: dict | None, subtotal) -> float | None:
    if not c or subtotal is None or c.get("value") is None:
        return None
    if c.get("type") == "percentage":
        return round(float(subtotal) * float(c["value"]) / 100, 2)
    if c.get("type") == "fixed":
        return float(c["value"])
    return None


def signals_for(r: dict, prev: str | None, prev_row: dict | None, c: dict | None, p: dict | None, read: dict | None, today: str,
                new_code: bool = False) -> list[str]:
    out = []
    v = P.verdict(r)
    if v == "refused":
        out.append("refused after a pass" if prev == "accepted" else "refused")
    if prev and v in ("accepted", "refused") and prev in ("accepted", "refused") and v != prev:
        out.append(f"changed ({prev} -> {v})")
    elif prev_row and v == "accepted" and prev == "accepted":
        a0, a1 = prev_row.get("code_amount") or 0, r.get("code_amount") or 0
        if (c or {}).get("type") == "percentage" and prev_row.get("subtotal") and r.get("subtotal"):
            moved = abs(a1 / r["subtotal"] - a0 / prev_row["subtotal"]) > 0.005   # the percent taken, not the dollars
        else:
            moved = abs(a1 - a0) >= 0.01
        if moved:
            out.append(f"changed (amount {a0} -> {a1})")
    lines = r.get("lines") or []
    if r.get("addons") or len(lines) > 1:
        out.append("other lines: " + ", ".join([x.get("title", "") for x in lines] + list(r.get("addons") or []))[:200])
    if v == "accepted":
        exp = expected_off(c, r.get("subtotal"))
        amt = r.get("code_amount") or 0
        if exp is not None and abs(amt - exp) > max(0.02, 0.01 * exp):
            out.append(f"mismatch (took {amt}, the code's terms give {exp})")
    others = [a.get("title") for a in r.get("applications") or [] if (a.get("title") or "").upper() != r["code"].upper()]
    if others:
        out.append(f"mismatch (discount not our code in the cart: {', '.join(map(str, others))[:120]})")
    name = f"{(p or {}).get('name', '')} {r.get('product', '')}"
    guessed = str((read or {}).get("variant_how") or "").startswith(("ambiguous", "named variant missing")) and not (p or {}).get("cart_variant")
    if KIT.search(name) or guessed:
        out.append("ambiguous (kit, bundle or unmatched variant)")
    if v in ("error", "inconclusive", "unanswered") or RATE.search(str(r.get("error") or "")):
        out.append(f"errored ({str(r.get('error') or v)[:80]})")
    if new_code:
        out.append("new code")
    return out


def rank(sig: list[str]) -> int:
    return min((i for i, o in enumerate(ORDER) for s in sig if s.startswith(o)), default=len(ORDER))


def cmd_signals(argv: list[str]) -> int:
    day = opt(argv, "--day") or dt.datetime.now(dt.timezone.utc).date().isoformat()
    sday = opt(argv, "--stock-day") or dt.date.today().isoformat()
    cap = int(opt(argv, "--max") or 300)
    rows = P.rows_of(day)
    new = P.latest(rows)
    _, prev = P.last_run(day)
    pday, _ = P.last_run(day)
    prev_rows = P.latest(P.rows_of(pday)) if pday else {}
    codes = {(c["brand"], c["code"]): c for c in KC.load()["codes"]}
    by_url = {p["url"]: p for p in C.PRODUCTS}
    rf = ROOT / "growth" / "stock" / sday / "reads.jsonl"
    reads = {}
    if rf.exists():
        for line in rf.open():
            if line.strip():
                x = json.loads(line)
                reads[x["slug"]] = x
    out = []
    seen_codes = {(k[0], k[1]) for k in prev}
    for k, r in new.items():
        p = by_url.get(r["url"])
        sig = signals_for(r, prev.get(k), prev_rows.get(k), codes.get((k[0], k[1])), p, reads.get((p or {}).get("slug")), day,
                          new_code=bool(prev) and (k[0], k[1]) not in seen_codes)
        if sig:
            out.append({"key": key_str(k), "brand": k[0], "code": k[1], "code_terms": terms(codes.get((k[0], k[1]))),
                        "product": (p or {}).get("name") or r.get("product"), "slug": (p or {}).get("slug"),
                        "variant": (p or {}).get("variant") or r.get("product"), "url": AR.target_url(p) if p else r["url"],
                        "qty": k[3], "signals": sig,
                        "script": {x: r.get(x) for x in ("applicable", "subtotal", "total", "code_amount", "applications", "lines", "addons", "error")}})
    import hashlib   # within a signal, a daily rotation, so pairs past a store's cap get their turn on other days
    out.sort(key=lambda x: (rank(x["signals"]), hashlib.sha1((x["key"] + day).encode()).hexdigest()))
    cfg, per, audited, rest = P.stores_cfg(), {}, [], []
    for x in out:   # strongest signals first; a store gets at most its budget, so the audit never trips its limiter
        host = x["url"].split("/")[2]
        lim = min(STORE_CAP, int(((cfg.get("stores") or cfg).get(host) or {}).get("budget") or STORE_CAP)) if isinstance(cfg, dict) else STORE_CAP
        if len(audited) < cap and per.get(host, 0) < lim:
            per[host] = per.get(host, 0) + 1
            audited.append(x)
        else:
            rest.append(x)
    for i, x in enumerate(audited + rest, 1):
        x["id"] = f"c{i:03d}"   # a short id the auditor copies back (12-06: one copied the long key with ?variant= added)
    d = audit_dir(day)
    (d / "signals.json").write_text(json.dumps({"day": day, "pairs": len(new), "flagged": len(out), "audited": audited,
                                                "not_audited": rest}, indent=1, ensure_ascii=False) + "\n")
    from collections import Counter
    cnt = Counter(s.split(" (")[0].split(":")[0] for x in out for s in x["signals"])
    print(f"code audit: {len(out)} of {len(new)} pairs show a signal ({', '.join(f'{k} {v}' for k, v in cnt.most_common())}); "
          f"{len(audited)} go to the auditor ({len(rest)} left over a store's daily cap)")
    return 0


def run_batch(d: Path, name: str, items: list[dict], model: str) -> dict:
    import os
    import subprocess
    import evallib as E
    lst, out = d / f"{name}.json", d / f"{name}-results.md"
    lst.write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n")
    ctx = C.new_context()
    t0 = time.time()
    cmd = [E.claude_cli(), "-p", PROMPT.format(brief=BRIEF, root=ROOT, today=dt.date.today().isoformat(), items=lst, out=out),
           "--model", model, "--effort", AR.EFFORT, "--output-format", "json", "--tools", "Bash,Read,Write",
           "--allowedTools", "Bash", "Read", "Write", "--add-dir", str(ROOT), *E.CLI_ISOLATION]
    info = {"batch": name, "n": len(items), "model": model}
    try:
        p = AR.W.run(cmd, tier="judge", outputs={str(out): str(out)}, label=f"codeaudit-{name}",   # 12-12: worker Astra, then Claude
                     capture_output=True, text=True, timeout=AR.AGENT_TIMEOUT, cwd=E.cli_cwd(),
                     env={**os.environ, "DLC_BROWSER_CONTEXT": ctx, "PYTHONDONTWRITEBYTECODE": "1"})
        try:
            j = json.loads(p.stdout)
        except ValueError:
            j = {"is_error": True, "result": (p.stderr or p.stdout)[-600:]}
        info.update(rc=p.returncode, is_error=bool(j.get("is_error")), result=str(j.get("result") or "")[-400:],
                    usage=j.get("usage") or {}, cost_usd_list=j.get("total_cost_usd"), engine=j.get("_engine", "claude"),
                    worker_model=j.get("_model", model))
    except subprocess.TimeoutExpired:
        info.update(rc=124, is_error=True, result="timed out")
    finally:
        C.dispose_context(ctx)
    info["secs"] = round(time.time() - t0)
    info["answered"] = len(AR.parse_results(out))
    (d / f"{name}-run.json").write_text(json.dumps(info, indent=1) + "\n")
    print(f"{name}: {info['answered']}/{len(items)} pairs audited in {info['secs']} s", flush=True)
    return info


def cmd_run(argv: list[str]) -> int:
    if AR.fable_paused() and not opt(argv, "--model") and not AR.W.on():
        print(f"{'code' if 'code' in __file__ else 'reader'} audit: {AR.fable_paused()}", flush=True)
        return 0
    day = opt(argv, "--day") or dt.datetime.now(dt.timezone.utc).date().isoformat()
    d = audit_dir(day)
    sig = json.loads((d / "signals.json").read_text())
    done = {r.get("id") or r.get("key") for f in d.glob("a*-results.md") for r in AR.parse_results(f)}
    todo = [x for x in sig["audited"] if x.get("id") not in done and x["key"] not in done]
    if not todo:
        print("code audit: nothing left to audit")
        return 0
    # one auditor per store (its pairs in one batch), so no two auditors are in one store's cart at once; small stores
    # share a batch up to --batch pairs
    n = int(opt(argv, "--agents") or 6)
    k = int(opt(argv, "--batch") or 8)
    by_host: dict = {}
    for x in sorted(todo, key=lambda x: (x["url"].split("/")[2], x["code"])):
        by_host.setdefault(x["url"].split("/")[2], []).append(x)
    groups, cur = [], []
    for host, xs in sorted(by_host.items(), key=lambda kv: -len(kv[1])):
        if len(xs) >= k:
            groups.append(xs)
        elif len(cur) + len(xs) > k:
            groups.append(cur)
            cur = list(xs)
        else:
            cur += xs
    if cur:
        groups.append(cur)
    start = len(list(d.glob("a[0-9][0-9][0-9].json")))
    batches = [(f"a{start + i + 1:03d}", g) for i, g in enumerate(groups)]
    print(f"code audit: {len(todo)} pairs in {len(batches)} batches, {n} {MODEL} auditors at a time", flush=True)
    with ThreadPoolExecutor(max_workers=n) as pool:
        for f in [pool.submit(run_batch, d, name, its, opt(argv, "--model") or MODEL) for name, its in batches]:
            f.result()
    return 0


def without_addons(row: dict, code: dict | None) -> dict:
    """The auditor reports the cart as it stood. When its subtotal still counts a protection plan the store ticked by itself
    (Seel's "Worry-Free Purchase" at LiTime, BougeRV, Heybike), take the plan out of the subtotal, the total and a percentage
    code's saving, the way codesweep.strip_addons does, or the pages quote a price the product never had (12-30: 26 rows)."""
    ls = [x for x in row.get("lines") or [] if isinstance(x, dict) and x.get("price")]
    plan = sum(float(x["price"]) * (x.get("qty") or 1) for x in ls if C.ADDON_LINE.search(str(x.get("title") or "")))
    sub = row.get("subtotal")
    if not plan or not sub or plan >= sub or abs(sum(float(x["price"]) * (x.get("qty") or 1) for x in ls) - sub) > 0.02:
        return row
    new, off = round(sub - plan, 2), row.get("code_amount") or 0.0
    code = code or {}
    on_all = code.get("type") != "fixed" and (code.get("value") is None or abs(off / sub - float(code["value"]) / 100) < 0.0006)
    off2 = round(off * new / sub, 2) if on_all else off   # some codes never touched the plan (BougeRV DEC10): their saving stands
    other = round((row.get("discount") or 0) - off, 2)
    return {**row, "subtotal": new, "code_amount": off2, "discount": round(off2 + other, 2), "total": round(new - off2 - other, 2),
            "applications": [{**a, "amount": off2} if a.get("title") == row["code"] else a for a in row.get("applications") or []],
            "plan_removed": round(plan, 2)}


def cmd_apply(argv: list[str]) -> int:
    """Each definite auditor answer becomes the pair's newest row in the day's checks file (P.latest picks it)."""
    day = opt(argv, "--day") or dt.datetime.now(dt.timezone.utc).date().isoformat()
    d = audit_dir(day)
    aud = json.loads((d / "signals.json").read_text())["audited"]
    sig = {x["id"]: x for x in aud if x.get("id")} | {x["key"]: x for x in aud}
    bare = {re.sub(r"\?[^|]*", "", x["key"]): x for x in aud}
    new = P.latest(P.rows_of(day))
    known = {(c["brand"], c["code"]): c for c in json.loads((ROOT / "src" / "coupons.json").read_text())["codes"]}
    applied, disagree = [], []
    lines = []
    for f in sorted(d.glob("a*-results.md")):
        for a in AR.parse_results(f):
            x = sig.get(a.get("id")) or sig.get(a.get("key")) or bare.get(re.sub(r"\?[^|]*", "", str(a.get("key"))))
            if not x or a.get("verdict") not in ("accepted", "refused", "inconclusive"):
                continue
            k = (x["brand"], x["code"], next((r["url"] for kk, r in new.items() if key_str(kk) == x["key"]), x["url"]), x["qty"])
            old = new.get(k) or {}
            if a["verdict"] == "inconclusive" and P.verdict(old) in ("accepted", "refused"):
                continue   # an auditor who could not cart it does not overturn a cart answer
            row = {"code": x["code"], "brand": x["brand"], "url": k[2], "qty": x["qty"], "store": old.get("store") or k[2].split("/")[2],
                   "checked_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "product": old.get("product") or x["product"],
                   "variant_available": a["verdict"] != "inconclusive", "applicable": a["verdict"] == "accepted",
                   "subtotal": AR.money(a.get("subtotal")), "total": AR.money(a.get("total")), "code_amount": AR.money(a.get("code_amount")) or 0.0,
                   "discount": round((AR.money(a.get("subtotal")) or 0) - (AR.money(a.get("total")) or 0), 2),
                   "applications": [{"title": z.get("title"), "amount": AR.money(z.get("amount"))} for z in a.get("discounts") or [] if isinstance(z, dict)],
                   "lines": a.get("lines") or [], "addons": a.get("addons") or [], "auditor": True, "audit_signals": x["signals"],
                   "audit_evidence": str(a.get("evidence") or "")[:300], "auto_total": AR.money(a.get("auto_total")),
                   "matches_terms": a.get("matches_terms")}
            if a["verdict"] == "inconclusive":
                row["inconclusive"] = True
            lines.append(without_addons(row, known.get((x["brand"], x["code"]))))
            applied.append(x["key"])
            if P.verdict(old) != a["verdict"]:
                disagree.append(f"{x['brand']} {x['code']} on {x['product']}: script {P.verdict(old)}, auditor {a['verdict']} ({row['audit_evidence'][:160]})")
    if lines:
        with (ROOT / "growth" / "codes" / f"{day}-checks.jsonl").open("a") as f:
            for r in lines:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    (d / "applied.json").write_text(json.dumps({"applied": applied, "disagree": disagree}, indent=1, ensure_ascii=False) + "\n")
    print(f"code audit: {len(applied)} auditor answers recorded; {len(disagree)} overturn the script")
    for x in disagree:
        print("  " + x)
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("signals", "run", "apply"):
        print(__doc__)
        sys.exit(2)
    sys.exit({"signals": cmd_signals, "run": cmd_run, "apply": cmd_apply}[sys.argv[1]](sys.argv[2:]))
