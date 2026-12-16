#!/usr/bin/env python3.12
"""Disagreement judge (Barry, 2026-12-07): when the Haiku agent and the script reader disagree on a product's stock,
price or ship date, a Fable 5.2 agent reads the store itself (growth/storecheck/judge-brief.md on top of the reader
brief), given the record's facts and both answers with their evidence, says which reader was right, and its own read
is what settle records for that product. Products where the readers agree go by the Haiku agent, as before.

    python3.12 tools/storecheck/judge.py diff  [--day D]
        Classifies the script reads (classify.py, once: settle reuses growth/stock/<day>/status-script.json while it is
        newer than reads.jsonl), lists the disagreements (judge/disagree.json, agent-diff.json) and prints the
        "agent vs script reader: N of M products disagree (X%)" line every run reports.
    python3.12 tools/storecheck/judge.py run   [--day D] [--agents 8] [--batch 5] [--model M (tests only)]
        Fable agents judge every disagreement, each in its own browser context. Skipped while Fable is paused
        (growth/storecheck/fable-paused.json): the disagreements then go by Haiku, as before.
    python3.12 tools/storecheck/judge.py merge [--day D]
        Verdicts -> growth/stock/<day>/judge-status.json ({slug: status in classify's shape, how "fable-judge", winner,
        why}), which settle lays over the agents' statuses. A product the judge could not read keeps Haiku's answer.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import agentread as AR  # noqa: E402

ROOT = AR.ROOT
MODEL = "claude-fable-5-2"     # Barry 12-07: the judge is Fable; no fallback model
SUB = "judge"
BRIEF = ROOT / "growth" / "storecheck" / "judge-brief.md"


def opt(argv, k, default=None):
    return argv[argv.index(k) + 1] if k in argv else default


def day_of(argv) -> str:
    return opt(argv, "--day") or dt.date.today().isoformat()


def script_status(day: str) -> dict:
    """The script reader's classified statuses, computed once per reads file (classify.py asks a model for the hard ones)."""
    d = AR.day_dir(day)
    f, reads_f = d / "status-script.json", d / "reads.jsonl"
    if f.exists() and (not reads_f.exists() or f.stat().st_mtime >= reads_f.stat().st_mtime):
        return json.loads(f.read_text())
    import importlib.util
    spec = importlib.util.spec_from_file_location("upkeep_run", ROOT / "tools" / "upkeep" / "run.py")
    U = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(U)
    by = {p["slug"]: p for p in U.fresh_products()}
    reads = {}
    if reads_f.exists():
        for line in reads_f.open():
            if line.strip():
                r = json.loads(line)
                if "error" not in r or r["slug"] not in reads:
                    reads[r["slug"]] = r
    st = U.K.classify([r for r in reads.values() if "error" not in r and r["slug"] in by], by)
    f.write_text(json.dumps(st, indent=1, ensure_ascii=False) + "\n")
    return st


def record_facts(p: dict) -> dict:
    return {"price": p.get("price"), "list_price": p.get("list_price"),
            "stock": "sold out" if p.get("in_stock") is False else "in stock",
            "ships": p.get("preorder") or "ships now", "deal": p.get("deal")}


def answer(x: dict, keys) -> dict:
    return {k: x.get(k) for k in keys if x.get(k) is not None}


def cmd_diff(argv) -> int:
    day = day_of(argv)
    d = AR.day_dir(day)
    ag = AR.load_status(day)
    if not ag:
        print("agent vs script reader: no agent reads today", flush=True)
        return 0
    sc = script_status(day)
    rows = AR.diff_rows(ag, sc)
    (d / "agent-diff.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False) + "\n")
    recs = {p["slug"]: p for p in AR.store_products()}
    items = []
    for r in rows:
        p = recs.get(r["slug"])
        if not p:
            continue
        items.append({**AR.item(p), "record": record_facts(p),
                      "haiku": answer(ag[r["slug"]], ("status", "price", "list_price", "ships_text", "ships_date", "waiting_item",
                                                      "auto", "store_identity", "evidence")),
                      "script": answer(sc[r["slug"]], ("status", "price", "ships_text", "ships_date", "evidence")),
                      "disagree": r["diffs"]})
    (d / SUB).mkdir(parents=True, exist_ok=True)
    (d / SUB / "disagree.json").write_text(json.dumps(items, indent=1, ensure_ascii=False) + "\n")
    print(AR.diff_line(len(rows), sum(1 for s in ag if s in sc), rows), flush=True)
    return 0


def cmd_run(argv) -> int:
    day = day_of(argv)
    model = opt(argv, "--model") or MODEL   # --model only for testing the plumbing; production has no fallback (Barry 12-07)
    if AR.fable_paused() and model == MODEL and not AR.W.on():   # 12-12: with the worker on, the judge is Astra (then Claude)
        print(f"judge: {AR.fable_paused()}; the disagreements go by Haiku's answer", flush=True)
        return 0
    if not AR.C.browser_ok():
        raise SystemExit("no browser on localhost:9222")
    d = AR.day_dir(day) / SUB
    items = json.loads((d / "disagree.json").read_text())
    have = AR.results(AR.day_dir(day), {x["slug"] for x in items}, SUB)
    todo = [x for x in items if x["slug"] not in have]
    n_agents, size = int(opt(argv, "--agents") or 8), int(opt(argv, "--batch") or 5)
    import japanthrottle as JT  # TEMPORARY Japan trip, off 12-30 (japanthrottle.py)
    n_agents = JT.agents(n_agents)
    start = len(list(d.glob("b[0-9][0-9][0-9].json")))
    batches = [(f"b{start + i // size + 1:03d}", todo[i:i + size]) for i in range(0, len(todo), size)]
    print(f"judge: {len(todo)} disagreements in {len(batches)} batches, {n_agents} {model} agents at a time", flush=True)
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=n_agents) as pool:
        futs = []
        for name, its in batches:
            futs.append(pool.submit(AR.run_batch, AR.day_dir(day), name, its, model, SUB, BRIEF, "judge"))
            time.sleep(3)
        for f in futs:
            info = f.result()
            if info.get("is_error") and AR.LIMIT.search(info.get("result", "")):
                print("judge: Fable usage limit reached; the rest go by Haiku's answer", flush=True)
    tot = {"model": model, "secs": round(time.time() - t0)}
    for f in d.glob("b*-run.json"):
        r = json.loads(f.read_text())
        for k in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"):
            tot[k] = tot.get(k, 0) + ((r.get("usage") or {}).get(k) or 0)
        tot["cost_usd_list"] = round(tot.get("cost_usd_list", 0) + (r.get("cost_usd_list") or 0), 2)
    (d / "usage.json").write_text(json.dumps(tot, indent=1) + "\n")
    return 0


def cmd_merge(argv) -> int:
    day = day_of(argv)
    sd = AR.day_dir(day)
    d = sd / SUB
    if AR.fable_paused() and not list(d.glob("b*-results.md")) and "--model" not in argv and not AR.W.on():
        print(f"judge: {AR.fable_paused()}; the disagreements went by Haiku's answer", flush=True)
        return 0
    items = json.loads((d / "disagree.json").read_text()) if (d / "disagree.json").exists() else []
    rows = AR.results(sd, {x["slug"] for x in items}, SUB)
    out, win = {}, Counter()
    for s, r in sorted(rows.items()):
        w = r.get("winner") if r.get("winner") in ("haiku", "script", "both", "neither", "unread") else "unread"
        x = AR.to_status(r)
        if w == "unread" or (x["status"] == "unknown" and not x.get("store_identity")):
            win["unread"] += 1
            continue   # settle keeps Haiku's answer
        win[w] += 1
        out[s] = {**x, "how": "fable-judge", "winner": w, "wrong": r.get("wrong"), "why": str(r.get("why") or "")[:500]}
    (sd / "judge-status.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    u = json.loads((d / "usage.json").read_text()) if (d / "usage.json").exists() else {}
    left = len(items) - len(rows)
    print(f"judge ({u.get('model', MODEL)}): {len(out)} of {len(items)} disagreements settled by its read: Haiku right {win['haiku']}, "
          f"script right {win['script']}, each partly {win['both']}, neither {win['neither']}; unread {win['unread'] + left} "
          f"(Haiku's answer kept); list-price value ${u.get('cost_usd_list', 0)}", flush=True)
    return 0


def load(day: str) -> dict:
    f = AR.day_dir(day) / "judge-status.json"
    return json.loads(f.read_text()) if f.exists() else {}


if __name__ == "__main__":
    cmds = {"diff": cmd_diff, "run": cmd_run, "merge": cmd_merge}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(2)
    sys.exit(cmds[sys.argv[1]](sys.argv[2:]))
