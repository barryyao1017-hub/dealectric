#!/usr/bin/env python3.12
"""Citation canary (learning loop, Barry 2026-12-20): is OpenAI's search still finding our pages?

On 12-17 ChatGPT's search started returning us less (tagged landings fell by two thirds) and nothing said so until a
hand-run review two days later. The canary asks a fixed set of shopper prompts every morning and records, per prompt,
whether one of our pages is in the search results and whether the answer links it.

    python3.12 tools/learnloop/citecanary.py run [--app N] [--day YYYY-MM-DD]   # today's reading -> growth/learnings/canary/
    python3.12 tools/learnloop/citecanary.py line                                # the daily update's line and flag
    python3.12 tools/learnloop/citecanary.py table                               # every day so far

Engine: the Codex CLI with live web search (`codex exec`, the Pro plan; no browser, no sign-in, runs unattended). It is
not the ChatGPT app: on 12-20 the two agreed on "our page is in the results" for 21 of 29 prompts (chance: about half)
and on "the answer links us" no better than chance, because the CLI searches several times and cites makers. So the
canary's number is PRESENT (in results), and it is read against its own trailing week, never as a citation rate.
Citation and buy-link rates stay with the app (growth/evals/visibility_scan.py), which the review runs.
This is a measurement of OpenAI's search, so it calls codex directly and has no Claude stand-in (tools/workerjobs is
for model jobs whose result either engine can give); it stops quietly when Codex is out of usage.

Calibration (until prompts.json "calibrate_until"): `--app N` also asks the first N prompts in the ChatGPT app in the
Agent Chrome, one at a time, when no page flow run holds the chat quota, so two weeks of pairs show whether the CLI's
number moves when the app's does. If it does not, the canary moves to the app.

Files: growth/learnings/canary/prompts.json (the fixed set, the pinned model), <day>.json (per prompt),
trend.jsonl (one line a day). Every prompt that surfaces a page of ours is logged in the footprint.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import data as D

HOME = D.LEARN / "canary"
PROMPTS = HOME / "prompts.json"
TREND = HOME / "trend.jsonl"
OURS = re.compile(r"https?://(?:www\.)?dealectric\.com/[^\s\"'\\)\]>]*")
PARALLEL = 5
FEATURES_OFF = ("memories", "apps", "plugins", "browser_use", "computer_use", "hooks", "goals")


def cfg() -> dict:
    return json.loads(PROMPTS.read_text())


def codex_out() -> str | None:
    sys.path.insert(0, str(D.ROOT / "tools/workerjobs"))
    try:
        import worker as W
        return W.codex_out()
    except Exception:  # noqa: BLE001
        return None


def parse(events: str, answer: str) -> dict:
    """One prompt's reading from the CLI's event stream: searches run, results returned, whether a page of ours was in
    them or opened, whether the answer links one, and the other pages the answer links (what took the place)."""
    searches, results, present, ours = 0, 0, False, set()
    for line in events.splitlines():
        try:
            it = (json.loads(line).get("item") or {})
        except ValueError:
            continue
        if it.get("type") != "web_search":
            continue
        act = it.get("action") or {}
        if act.get("type") == "search":
            searches += 1
            results += len(it.get("results") or [])
        blob = json.dumps(it)
        if "dealectric.com" in blob:
            present = True
            ours.update(OURS.findall(blob))
    cited = sorted(set(OURS.findall(answer)))
    links = [u for u in re.findall(r"https?://[^\s\"'\\)\]>]+", answer) if "dealectric.com" not in u]
    doms = []
    for u in links:
        d = re.sub(r"^www\.", "", u.split("/")[2].lower())
        if d not in doms:
            doms.append(d)
    return {"answered": bool(answer.strip()), "searches": searches, "results": results, "present": present or bool(cited),
            "cited": bool(cited), "our_urls": sorted(ours | set(cited))[:8], "answer_domains": doms[:12], "answer_links": links[:12]}


def ask_cli(p: dict, model: str, work: Path) -> dict:
    import evallib as E
    job = work / p["id"]
    job.mkdir(parents=True, exist_ok=True)
    last = job / "last.txt"
    t0 = dt.datetime.now(dt.timezone.utc).isoformat()
    cmd = ["codex", "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check", "-m", model,
           "-c", "model_reasoning_effort=medium", "-c", "approval_policy=never", "-s", "read-only", "-c", "web_search=live",
           *[x for f in FEATURES_OFF for x in ("--disable", f)], "--json", "-o", str(last), "-C", str(job), p["prompt"]]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=600, stdin=subprocess.DEVNULL)
        out, err = r.stdout, r.stderr[-300:] if r.returncode else ""
    except subprocess.TimeoutExpired as e:
        out, err = (e.stdout.decode() if isinstance(e.stdout, bytes) else e.stdout or ""), "timed out after 600 s"
    (job / "events.jsonl").write_text(out)
    res = parse(out, last.read_text() if last.exists() else "")
    if err and not res["answered"]:   # the CLI's own message is in its event stream; stderr only says it read stdin
        said = re.findall(r'"message":\s*"((?:[^"\\]|\\.)*)"', out)
        res["error"] = said[-1] if said else err
    if res["our_urls"]:
        E.footprint("codex-cli", t0, script="tools/learnloop/citecanary.py", run_id="canary", prompt_id=p["id"], prompt=p["prompt"],
                    cited=[u for u in res["our_urls"] if res["cited"]], retrieved=res["our_urls"])
    return res


def run_cli(day: str, c: dict) -> dict:
    out = codex_out()
    if out:
        return {"engine": "codex-cli", "skipped": f"Codex is out of usage until {out}"}
    sys.path.insert(0, str(D.ROOT / "growth/evals"))
    work = D.LEARN / "cache" / "canary" / day
    with ThreadPoolExecutor(PARALLEL) as ex:
        res = list(ex.map(lambda p: ask_cli(p, c["model"], work), c["prompts"]))
    out = {"engine": "codex-cli", "model": c["model"], "prompts": {p["id"]: r for p, r in zip(c["prompts"], res)}}
    if not any(r["answered"] for r in res):   # 12-23: the plan's weekly limit answered nothing and read as a plain zero
        out["skipped"] = "no prompt answered: " + (next((r["error"] for r in res if r.get("error")), "no reason given"))[:200]
    return out


def pageflow_running() -> bool:
    return subprocess.run(["pgrep", "-f", "tools/pageflow/run.py|visibility_scan.py"], capture_output=True).returncode == 0


def run_app(day: str, c: dict, n: int, model: str | None = None) -> dict:
    """The first n prompts in the ChatGPT app (plain chats, Agent Chrome), for the calibration pairs. With `model`, answers
    from that model are accepted (the stand-in reading below) and the run is kept apart as <day>-canary-app-<model>."""
    if pageflow_running():
        return {"skipped": "a page flow run or another scan holds the ChatGPT chats"}
    qf = HOME / "app-questions.json"
    qf.write_text(json.dumps({"version": 1, "note": "citation canary, app side (calibration)", "questions": [
        {"qid": p["id"] + "--plain", "slug": p["id"], "prompt": p["prompt"]} for p in c["prompts"][:n]]}, indent=1))
    run = f"{day}-canary-app" + (f"-{model}" if model else "")
    try:
        r = subprocess.run([sys.executable, str(D.ROOT / "growth/evals/visibility_scan.py"), "--run-id", run, "--questions", str(qf),
                            "--stop-on-limit", *(["--model", model] if model else [])], capture_output=True, text=True, timeout=45 * 60, cwd=D.ROOT)
        note = "" if r.returncode == 0 else f"scan exit {r.returncode}: {(r.stderr or r.stdout)[-200:]}"
    except subprocess.TimeoutExpired:
        note = "scan stopped after 45 minutes (signed out, or throttled)"
    rows = {}
    sj = D.ROOT / "growth/evals/runs" / run / "scan.jsonl"
    for line in (sj.read_text().splitlines() if sj.exists() else []):
        x = json.loads(line)
        if not x.get("downgraded"):
            rows[x["slug"]] = {"tier": x["tier"], "present": x["tier"] >= 2, "linked": x["tier"] >= 4, "our_rank": x.get("our_rank"),
                               "n_results": x.get("n_results"), "model": x.get("answer_model")}
    return {"run": run, "prompts": rows, **({"note": note} if note else {}), **({"model": model} if model else {})}


def app_stand_in(day: str, c: dict, app: dict | None) -> dict | None:
    """2026-12-24: with Codex out of usage (until 12-27) and the app answering every chat on gpt-instant-fallback, the
    canary went unread for five days. The search results arrive in the chat's stream whatever model answers, so when the
    CLI gave nothing and the app's first answer was downgraded, all the prompts are asked in the app with that model
    accepted. It is a reading of PRESENT only, on another model's search queries: compare it with app readings, not the CLI's."""
    if app is None or app.get("skipped") or app.get("prompts"):
        return app
    sj = D.ROOT / "growth/evals/runs" / app.get("run", "") / "scan.jsonl"
    rows = [json.loads(l) for l in sj.read_text().splitlines()] if sj.is_file() else []
    model = rows[-1].get("answer_model") if rows and rows[-1].get("downgraded") else None
    if not model:
        return app
    alt = run_app(day, c, len(c["prompts"]), model=model)
    return alt if alt.get("prompts") else app


def tally(day: str, reading: dict) -> dict:
    cli = reading.get("cli", {}).get("prompts") or {}
    ok = [r for r in cli.values() if r.get("answered")]
    row = {"day": day, "n": len(ok), "present": sum(1 for r in ok if r["present"]), "cited": sum(1 for r in ok if r["cited"])}
    if reading.get("cli", {}).get("skipped"):
        row["skipped"] = reading["cli"]["skipped"]
    app = (reading.get("app") or {}).get("prompts") or {}
    if app:
        both = [k for k in app if cli.get(k, {}).get("answered")]
        row["app"] = {**({"model": reading["app"]["model"]} if reading["app"].get("model") else {}), "n": len(app), "present": sum(1 for r in app.values() if r["present"]), "linked": sum(1 for r in app.values() if r["linked"]),
                      "pairs": len(both), "agree_present": sum(1 for k in both if app[k]["present"] == cli[k]["present"])}
    elif (reading.get("app") or {}).get("skipped") or (reading.get("app") or {}).get("note"):
        row["app_note"] = reading["app"].get("skipped") or reading["app"].get("note")
    return row


def load_trend() -> list[dict]:
    return [json.loads(x) for x in TREND.read_text().splitlines() if x.strip()] if TREND.exists() else []


def save_row(row: dict) -> None:
    rows = [r for r in load_trend() if r["day"] != row["day"]] + [row]
    TREND.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in sorted(rows, key=lambda r: r["day"])))


def line() -> tuple[str, str | None]:
    """(the daily update's line, a flag or None). The flag: present fell to 60% of its trailing mean or lower, with four
    earlier readings behind the mean."""
    rows = [r for r in load_trend() if r.get("n")]
    if not rows:
        last = (load_trend() or [{}])[-1]
        return "not read yet" + (f" ({last['skipped']})" if last.get("skipped") else ""), None
    newest = load_trend()[-1]
    if not newest.get("n"):   # never pass an older day off as today's reading
        why = newest.get("skipped") or "no prompt answered"
        app = f"; app not read ({newest['app_note'][:80].strip()})" if newest.get("app_note") else ""
        if newest.get("app"):
            x = newest["app"]
            base = next((y["app"] for y in reversed(load_trend()[:-1]) if y.get("app")), None)
            app = (f"; app stand-in on {x.get('model', 'the app')}: in the results for {x['present']} of {x['n']}, linked in {x['linked']}"
                   + (f" (last app reading: {base['present']} of {base['n']}, linked {base['linked']})" if base else ""))
        r = rows[-1]
        return (f"{newest['day']}: NOT READ ({why}){app}; last reading {r['day']}: in the results for {r['present']} of {r['n']}, "
                f"linked in {r['cited']}"), None
    t, prev = rows[-1], rows[-8:-1]
    rate = t["present"] / t["n"]
    s = f"{t['day']}: a page of ours in the results for {t['present']} of {t['n']} prompts ({rate:.0%}), linked in {t['cited']} (Codex CLI)"
    if t.get("app"):
        a = t["app"]
        s += f"; app, {a['n']} of the same prompts: in results {a['present']}, linked {a['linked']}, agrees with the CLI on {a['agree_present']} of {a['pairs']}"
    elif t.get("app_note"):
        s += f"; app not read ({t['app_note'][:80]})"
    if len(prev) < 4:
        return s + f"; baseline building ({len(prev)} earlier days)", None
    mean = sum(r["present"] / r["n"] for r in prev) / len(prev)
    s += f"; trailing {len(prev)}-day mean {mean:.0%}"
    flag = None
    if mean > 0 and rate <= 0.6 * mean:
        flag = (f"CITATION CANARY: our pages were in OpenAI's search results for {rate:.0%} of the fixed prompts against a "
                f"{mean:.0%} trailing mean; confirm in the app (visibility_scan.py) before acting")
    return s, flag


def main() -> int:
    a = sys.argv[1:]
    cmd = a[0] if a else "line"
    if cmd == "run":
        day = a[a.index("--day") + 1] if "--day" in a else D.pt_today()
        c = cfg()
        n_app = int(a[a.index("--app") + 1]) if "--app" in a else (c.get("app_prompts", 0) if day <= c.get("calibrate_until", "") else 0)
        reading = {"day": day, "cli": run_cli(day, c)}
        if n_app:
            reading["app"] = run_app(day, c, n_app)
        if reading["cli"].get("skipped"):   # no CLI reading: the app stands in, on all the prompts (app_stand_in)
            reading["app"] = app_stand_in(day, c, reading.get("app") or run_app(day, c, len(c["prompts"])))
        (HOME / f"{day}.json").write_text(json.dumps(reading, indent=1, ensure_ascii=False) + "\n")
        save_row(tally(day, reading))
    if cmd in ("run", "line"):
        s, flag = line()
        print("Citation canary:", s)
        if flag:
            print("FLAG:", flag)
    elif cmd == "table":
        for r in load_trend():
            print(json.dumps(r, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
