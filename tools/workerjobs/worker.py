#!/usr/bin/env python3.12
"""The worker: model jobs of the store check and the page flow run on Codex (the ChatGPT Pro plan on barrryyao@gmail.com)
first, and on Claude with the same job package when Codex is out of usage (Barry, 2026-12-12). The master (the Claude
scheduled task and its scripts) decides, edits, builds and commits; the worker only runs a job and returns its answer.

Tiers (Barry 2027-01-02: every job one model level down, because usage ran out; store reads stay on Terra until Luna
passes a side-by-side on a day's reads):
    check     Codex GPT-<latest>-Luna    then Claude Haiku    small yes/no and labelling jobs
    gather    Codex GPT-<latest>-Terra   then Claude Haiku    store reads
    research  Codex GPT-<latest>-Terra   then Claude Sonnet
    judge     Codex GPT-<latest>-Sol     then Claude Opus     also the page fact-check, one level above the writer
(2026-12-12 to 2027-01-02: gather Terra/Haiku, research Sol/Opus, judge Astra/Fable.)
The newest Codex model of each family is read from ~/.codex/models_cache.json; Claude's short name (haiku) resolves in
the installed CLI; Opus and Sonnet are named in full (OPUS, SONNET below), so a new one needs an edit there.

The worker gets no memory and no project context, on either engine: one job package (the WORKER preamble, the caller's
prompt, the files it names) in an empty job folder under ~/.config/dealectric-worker/jobs/, the only place it may
write. A file the caller wants back (`outputs`) is written there and copied to its place by this (master) process.
  Codex: `codex exec --ignore-user-config --ephemeral` (Barry's own ~/.codex config, MCP servers, memories and history
         are not loaded; only its sign-in is used), sandbox workspace-write = the job folder, network on (Agent Chrome
         on localhost:9222, the stores, web search), the repo read-only.
  Claude: `claude -p` with evallib.CLI_ISOLATION (no CLAUDE.md, memory, settings, MCP, saved session), cwd = the job folder.
         Claude has no write sandbox here: its Bash can write where the user can, as the Haiku readers could before.

Callers keep building their `claude -p` command and call `run(cmd, tier=..., **subprocess kwargs)` in place of
subprocess.run; it returns a CompletedProcess whose stdout is the same JSON `claude -p --output-format json` prints
(result, is_error, usage, structured_output, plus _engine and _model). With DLX_WORKER unset (and no .dlx-worker file at the
checkout's root) it is plain subprocess.run, so the paused routines behave exactly as before.

Switches (files in ~/.config/dealectric-worker/):
    codex-out.json     Codex is out of usage until its "until"; written on a Codex limit reply, deleted to retry early.
    .dlx-claude-first  (checkout root, git-ignored) Claude first, then Codex, in that checkout only (Barry 12-30, one run).
    claude-hold.json   the master holds Claude back from worker jobs (its weekly usage passed the 95% reserve line; Barry 12-23, was 75%).
    jobs.jsonl         one line per job: time, label, tier, engine, model, seconds, tokens, outcome.

    python3.12 tools/workerjobs/worker.py status          engines, models per tier, switches
    python3.12 tools/workerjobs/worker.py summary [DAY]   jobs per engine and tier for a day (the routines' reports)
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOME = Path.home() / ".config" / "dealectric-worker"
JOBS = HOME / "jobs"
LOG = HOME / "jobs.jsonl"
CODEX_OUT = HOME / "codex-out.json"
CLAUDE_HOLD = HOME / "claude-hold.json"
FABLE_PAUSE = ROOT / "growth" / "storecheck" / "fable-paused.json"
CODEX_HOME = Path.home() / ".codex"

CODEX_FAMILY = {"check": "luna", "gather": "terra", "research": "terra", "judge": "sol"}   # Barry 2027-01-02: one level down
OPUS = "claude-opus-5-6"   # by full name (Barry 12-22): the installed CLI's short name "opus" still meant 5.5
SONNET = "claude-sonnet-5-6"
CLAUDE_ALIAS = {"check": "haiku", "gather": "haiku", "research": SONNET, "judge": OPUS}   # Barry 2027-01-02: no Fable in worker jobs
TIER_OF_MODEL = [("haiku", "gather"), ("sonnet", "gather"), ("opus", "research"), ("fable", "judge")]

CODEX_CAP_S = 2700   # Barry 12-13: a Codex job is cut at 45 min (12-12: good research jobs took 6 min median, 40 max)
CAPACITY = re.compile(r"at capacity|too many requests|\b429\b|exceeded retry limit|overloaded|stream disconnected|"
                      r"routing discovery failed|reconnecting\.\.\.", re.I)   # 12-13: "workspace routing discovery failed" too
CAPACITY_WAIT_S = 120   # one retry on Codex after a capacity or 429 error, this long after it

LIMIT = re.compile(r"usage limit|limit reached|reached your \w+ limit|out of (extra )?usage|weekly limit|session limit|"
                   r"usage credits|usage_limit|rate_limits?_exceeded|quota|hit your (usage )?limit", re.I)

WORKER = """You are a worker job for Dealectric, a shopping site. Do the one job below and give back exactly what it asks for.
Rules for every job:
- Your working folder is {job}. Write files only there (or to the exact output paths the job names, which are in it).
  Never edit, create or delete anything in the code repository at {root}: read it only, and run only the commands the
  job or its brief names.
- No git, no commits, no builds, no publishing, no sign-ins, no purchases: never place an order or enter payment,
  account or personal details. A cart is filled only as far as the job's brief says.
- Do not open dealectric.com unless the job says to.
- When something blocks you, say so in your answer; do not guess a value you could not read.

The job:
"""


def on() -> bool:
    """DLX_WORKER=1 in the environment, or a file .dlx-worker at the checkout's root (git-ignored), which the worker
    routines create in their worktree so every command there runs on the worker without repeating the variable."""
    return os.environ.get("DLX_WORKER", "").lower() in ("1", "true", "yes", "on") or (ROOT / ".dlx-worker").exists()


# ---------------------------------------------------------------- models

def codex_model(tier: str) -> str:
    fam = CODEX_FAMILY[tier]
    best, bestv = None, ()
    try:
        cache = json.loads((CODEX_HOME / "models_cache.json").read_text())
        for m in (cache.get("models", []) if isinstance(cache, dict) else cache):
            mm = re.fullmatch(rf"gpt-(\d+(?:\.\d+)*)-{fam}", m.get("slug", ""))
            if mm and m.get("visibility", "list") == "list":
                v = tuple(int(x) for x in mm.group(1).split("."))
                if v > bestv:
                    best, bestv = m["slug"], v
    except (OSError, ValueError):
        pass
    return best or {"luna": "gpt-6-luna", "terra": "gpt-6.1-terra", "sol": "gpt-6.2-sol", "astra": "gpt-6.3-astra"}[fam]


def _until(f: Path) -> str | None:
    try:
        d = json.loads(f.read_text())
    except (OSError, ValueError):
        return None
    u = d.get("until")
    if u and dt.datetime.fromisoformat(u) > dt.datetime.now(dt.timezone.utc):
        return f"{d.get('why', '')[:160]} (until {u})"
    if u:
        return None
    return d.get("why") or "held"


def codex_out() -> str | None:
    return _until(CODEX_OUT)


def codex_used() -> int | None:
    """Percent of Codex's weekly allowance used, as the Codex CLI reports it (no model call); None when it can't be read."""
    import threading
    try:
        p = subprocess.Popen(["codex", "app-server"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    except OSError:
        return None
    t = threading.Timer(40, p.kill)
    t.start()

    def send(o: dict) -> None:
        p.stdin.write(json.dumps(o) + "\n")
        p.stdin.flush()
    try:
        send({"id": 1, "method": "initialize", "params": {"clientInfo": {"name": "dealectric-worker", "version": "1"}}})
        for line in p.stdout:
            d = json.loads(line)
            if d.get("id") == 1:
                send({"method": "initialized"})
                send({"id": 2, "method": "account/rateLimits/read", "params": None})
            elif d.get("id") == 2:
                return int(d["result"]["rateLimits"]["primary"]["usedPercent"])
    except (OSError, ValueError, KeyError, TypeError):
        return None
    finally:
        t.cancel()
        p.kill()
    return None


def claude_held() -> str | None:
    return _until(CLAUDE_HOLD)


def fable_out() -> str | None:
    return _until(FABLE_PAUSE)


def no_fable() -> bool:
    """Barry 12-20: a file .dlx-no-fable at the checkout's root (git-ignored), which the worker store check creates in its
    worktree, keeps every Claude judge-tier job there on Opus: the reader audit, and the judge and code audit when Codex
    is out. Other workflows keep Fable."""
    return (ROOT / ".dlx-no-fable").exists()


def claude_first() -> bool:
    """Barry 12-30, for one run: a file .dlx-claude-first at the checkout's root (git-ignored) turns the order around there:
    Claude first, Codex when Claude is out of usage, held or fails. It goes when the run's worktree is removed."""
    return (ROOT / ".dlx-claude-first").exists()


def claude_model(tier: str) -> str:
    return CLAUDE_ALIAS[tier]   # the judge is Opus everywhere since 2027-01-02, so Fable's pause changes nothing here


def tier_for(model: str | None) -> str:
    for k, t in TIER_OF_MODEL:
        if model and k in model:
            return t
    return "research"


# ---------------------------------------------------------------- the claude command a caller built

def _parse(cmd: list[str]) -> dict:
    o = {"tools": None, "allowed": [], "add_dirs": []}
    i = 1
    while i < len(cmd):
        a = cmd[i]
        if a == "-p":
            o["prompt"] = cmd[i + 1]; i += 2; continue
        if a in ("--model", "--effort", "--json-schema", "--system-prompt", "--append-system-prompt", "--tools"):
            o[a.lstrip("-").replace("-", "_")] = cmd[i + 1]; i += 2; continue
        if a in ("--allowedTools", "--allowed-tools"):
            i += 1
            while i < len(cmd) and not cmd[i].startswith("--"):
                o["allowed"].append(cmd[i]); i += 1
            continue
        if a == "--add-dir":
            o["add_dirs"].append(cmd[i + 1]); i += 2; continue
        i += 1
    return o


def _with_model(cmd: list[str], model: str) -> list[str]:
    c = list(cmd)
    if "--model" in c:
        c[c.index("--model") + 1] = model
    else:
        c[1:1] = ["--model", model]
    return c


def _with_prompt(cmd: list[str], prompt: str) -> list[str]:
    c = list(cmd)
    c[c.index("-p") + 1] = prompt
    return c


def _first_json(msg: str):
    dec = json.JSONDecoder()
    for m in list(re.finditer(r"\{", msg))[:80]:
        try:
            obj, _ = dec.raw_decode(msg[m.start():])
        except ValueError:
            continue
        if isinstance(obj, dict):
            return obj
    return None


# ---------------------------------------------------------------- engines

def _codex(job: Path, prompt: str, o: dict, tier: str, timeout: int, env: dict) -> dict:
    model = codex_model(tier)
    effort = o.get("effort") or ("medium" if tier in ("check", "gather") else "high")
    tools = (o.get("tools") or "").strip()
    shell = bool(tools) and "Bash" in tools or any(a.startswith("Bash") for a in o["allowed"])
    web = "WebSearch" in tools or "WebFetch" in tools or any(a.startswith("Web") for a in o["allowed"])
    if o.get("system_prompt") or o.get("append_system_prompt"):
        prompt = f"Instructions for this job:\n{o.get('system_prompt') or ''}\n{o.get('append_system_prompt') or ''}\n\n{prompt}"
    if o.get("json_schema"):
        prompt += ("\n\nYour final message is ONLY one JSON object (no prose, no code fence) matching this JSON schema:\n"
                   + o["json_schema"])
    if web and not shell:
        prompt += "\n\nYou may use web search, and the shell only to fetch a web page (curl -sL <url>)."
    last = job / "last-message.txt"
    cmd = ["codex", "exec", "--ignore-user-config", "--ignore-rules", "--ephemeral", "--skip-git-repo-check",
           "-m", model, "-c", f"model_reasoning_effort={effort}", "-c", "approval_policy=never",
           "-s", "workspace-write" if (shell or web) else "read-only",
           "-c", f"sandbox_workspace_write.network_access={'true' if (shell or web) else 'false'}",
           "-c", f"web_search={'live' if web else 'disabled'}",
           *[x for f in ("memories", "apps", "plugins", "browser_use", "computer_use", "hooks", "goals") for x in ("--disable", f)],
           "--json", "-o", str(last), "-C", str(job), prompt]
    t0 = time.time()
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=job, stdin=subprocess.DEVNULL,
                           env={**env, "CODEX_HOME": str(CODEX_HOME)})
        rc, out, err = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, out, err = 124, (e.stdout or b"").decode() if isinstance(e.stdout, bytes) else (e.stdout or ""), f"timed out after {timeout} s"
    usage, errors, fp = {}, [], set()
    for line in out.splitlines():
        try:
            ev = json.loads(line)
        except ValueError:
            continue
        if ev.get("type") == "turn.completed":
            u = ev.get("usage") or {}
            for k in ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens"):
                usage[k] = usage.get(k, 0) + (u.get(k) or 0)
        if ev.get("type") in ("error", "turn.failed"):
            errors.append(json.dumps(ev)[:600])
        if "dealectric.com" in line:
            fp.update(re.findall(r"https?://(?:www\.)?dealectric\.com/[^\s\"'\\)]*", line))
    msg = last.read_text() if last.exists() else ""
    is_error = rc != 0 or not msg.strip()
    reason = (" | ".join(errors) or err[-600:]) if is_error else ""
    return {"engine": "codex", "model": model, "effort": effort, "rc": rc, "is_error": is_error, "result": msg if not is_error else reason,
            "usage": {"input_tokens": usage.get("input_tokens", 0) - usage.get("cached_input_tokens", 0),
                      "cache_read_input_tokens": usage.get("cached_input_tokens", 0),
                      "output_tokens": usage.get("output_tokens", 0)},
            "limit": bool(is_error and LIMIT.search(reason)), "secs": round(time.time() - t0), "dealectric_urls": sorted(fp)}


def _claude(job: Path, cmd: list[str], prompt: str, tier: str, timeout: int, env: dict) -> dict:
    model = claude_model(tier)
    c = _with_prompt(_with_model(cmd, model), prompt)
    if "--no-session-persistence" not in c:
        c += ["--no-session-persistence", "--setting-sources", "", "--strict-mcp-config"]
    t0 = time.time()
    try:
        p = subprocess.run(c, capture_output=True, text=True, timeout=timeout, cwd=job, env=env, stdin=subprocess.DEVNULL)
        try:
            d = json.loads(p.stdout)
        except ValueError:
            d = {"is_error": True, "result": (p.stderr or p.stdout)[-600:]}
    except subprocess.TimeoutExpired:
        d = {"is_error": True, "result": f"timed out after {timeout} s"}
    msg = str(d.get("result") or "")
    return {**d, "engine": "claude", "model": model, "limit": bool(d.get("is_error") and LIMIT.search(msg)),
            "secs": round(time.time() - t0)}


def _rec(kind: str, row) -> None:
    """Flywheel recording (tools/recorder.py, DLC-517): the full prompt and answer of a model job, which nothing kept
    before. A no-op unless this checkout carries the .dlx-record marker; it can never raise."""
    try:
        if not (ROOT / ".dlx-record").exists():
            return
        if str(ROOT / "growth" / "evals") not in sys.path:
            sys.path.append(str(ROOT / "growth" / "evals"))
        import evallib
        evallib._rec(kind, row)
    except Exception:  # noqa: BLE001
        pass


# ---------------------------------------------------------------- run

def run(cmd: list[str], *, tier: str | None = None, engine: str = "auto", outputs: dict | None = None, label: str = "",
        timeout: int = 3600, env: dict | None = None, cwd=None, **kw) -> subprocess.CompletedProcess:
    """Run one model job. `cmd` is the caller's `claude -p ... --output-format json` command. With DLX_WORKER unset this
    is subprocess.run(cmd, ...). `tier`: check | gather | research | judge (default: from the command's model). `engine`: auto
    (Codex, then Claude) or claude (the master's own checks, which stay on Claude). `outputs`: {path the prompt names:
    path to copy the file to}; the worker writes it in its job folder."""
    if not on():
        p = subprocess.run(cmd, timeout=timeout, env=env, cwd=cwd, **kw)
        _rec("model-jobs", {"label": label, "engine": "claude (worker off)", "cmd": cmd, "rc": p.returncode, "stdout": getattr(p, "stdout", None)})
        return p
    o = _parse(cmd)
    tier = tier or tier_for(o.get("model"))
    no_claude = tier == "judge" and os.environ.get("DLX_JUDGE_NO_CLAUDE") == "1"   # Barry 12-21: judge jobs on Codex only, none on Claude
    if no_claude:
        engine = "auto"
    env = {**(env or os.environ)}
    job = JOBS / f"{dt.datetime.now():%Y-%m-%d}" / f"{dt.datetime.now():%H%M%S}-{(label or tier)[:40]}-{uuid.uuid4().hex[:6]}"
    job.mkdir(parents=True, exist_ok=True)
    prompt = o.get("prompt", "")
    back = {}
    for src, dest in (outputs or {}).items():
        local = job / Path(src).name
        prompt = prompt.replace(str(src), str(local))
        back[local] = Path(dest)
    prompt = WORKER.format(job=job, root=ROOT) + prompt
    tried = []
    r = None
    first = engine == "auto" and not no_claude and claude_first() and not claude_held()
    if first:
        r = _claude(job, cmd, prompt, tier, timeout, env)
        tried.append(f"claude {r['model']}: {'ok' if not r['is_error'] else ('limit' if r['limit'] else 'error')}")
    if first and not r["is_error"]:
        pass
    elif engine == "auto" and not codex_out():
        for attempt in (1, 2):   # Barry 12-13: one retry after OpenAI's "model at capacity" or a 429 (12-12: 7 jobs hung on it)
            r = _codex(job, prompt, o, tier, min(timeout, CODEX_CAP_S), env)
            tried.append(f"codex {r['model']}: {'ok' if not r['is_error'] else ('limit' if r['limit'] else 'error')}")
            if attempt == 2 or not r["is_error"] or r["limit"] or not CAPACITY.search(str(r["result"])):
                break
            tried[-1] += " (capacity, retried)"
            time.sleep(CAPACITY_WAIT_S)
        if r["limit"]:
            CODEX_OUT.parent.mkdir(parents=True, exist_ok=True)
            CODEX_OUT.write_text(json.dumps({"why": r["result"][:300], "since": dt.datetime.now(dt.timezone.utc).isoformat(),
                                             "until": (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=1)).isoformat()}) + "\n")
    elif engine == "auto":
        tried.append("codex: out of usage")
    if not first and (r is None or r["is_error"]):
        held = (claude_held() or ("judge jobs kept off Claude, DLX_JUDGE_NO_CLAUDE" if no_claude else None)) if engine == "auto" else None
        if held:
            tried.append(f"claude: held for the master ({held})")
            r = r if r and not r.get("limit") else {"engine": "none", "model": "", "is_error": True, "limit": True, "secs": 0,
                 "result": "worker: Codex is out of usage limit and Claude is held for the master; carry the job over"}
            if r.get("engine") == "codex":   # 12-12: only a real limit reply may say "usage limit" (callers stop the run on it)
                r["result"] = ("worker: Codex usage limit reached and Claude is held for the master; carry the job over. "
                               if r.get("limit") else
                               "worker: Codex job failed (an error or a timeout, not a Codex limit reply) and Claude is held for the master. "
                               ) + r["result"]
        else:
            r = _claude(job, cmd, prompt, tier, timeout, env)
            tried.append(f"claude {r['model']}: {'ok' if not r['is_error'] else ('limit' if r['limit'] else 'error')}")
    for local, dest in back.items():
        if local.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(local, dest)
    res = str(r.get("result") or "")
    out = {"type": "result", "is_error": bool(r.get("is_error")), "result": res, "usage": r.get("usage") or {},
           "total_cost_usd": r.get("total_cost_usd"), "num_turns": r.get("num_turns"),
           "_engine": r.get("engine"), "_model": r.get("model"), "_tier": tier, "_job": str(job), "_tried": tried}
    if o.get("json_schema") and not out["is_error"]:
        out["structured_output"] = r.get("structured_output") or _first_json(res)
    u = out["usage"]
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a") as f:
        f.write(json.dumps({"at": dt.datetime.now().isoformat(timespec="seconds"), "label": label, "tier": tier,
                            "engine": out["_engine"], "model": out["_model"], "secs": r.get("secs"), "error": out["is_error"],
                            "tried": tried, "tokens": sum(u.get(k, 0) or 0 for k in ("input_tokens", "output_tokens",
                                                                                     "cache_creation_input_tokens")),
                            "cache_read": u.get("cache_read_input_tokens", 0), "job": str(job)}) + "\n")
    if r.get("dealectric_urls"):
        try:
            sys.path.insert(0, str(ROOT / "growth" / "evals"))
            import evallib as E
            E.footprint("codex-worker", dt.datetime.now(dt.timezone.utc).isoformat(), script="tools/workerjobs/worker.py",
                        prompt=label or tier, fetched=r["dealectric_urls"])
        except Exception:  # noqa: BLE001
            pass
    _rec("model-jobs", {"label": label, "tier": tier, "engine": out["_engine"], "model": out["_model"], "tried": tried,
                        "job": str(job), "prompt": prompt, "error": out["is_error"], "result": res})
    return subprocess.CompletedProcess(cmd, 0 if not out["is_error"] else 1, stdout=json.dumps(out), stderr="")


# ---------------------------------------------------------------- reports

def summary(day: str | None = None) -> str:
    day = day or dt.date.today().isoformat()
    rows = []
    if LOG.exists():
        for line in LOG.read_text().splitlines():
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get("at", "").startswith(day):
                rows.append(d)
    if not rows:
        return f"worker: no jobs on {day}"
    agg: dict = {}
    for d in rows:
        k = (d["tier"], d.get("engine") or "none", d.get("model") or "")
        a = agg.setdefault(k, {"jobs": 0, "errors": 0, "secs": 0, "tokens": 0})
        a["jobs"] += 1; a["errors"] += bool(d.get("error")); a["secs"] += d.get("secs") or 0; a["tokens"] += d.get("tokens") or 0
    parts = [f"{t} {e} {m}: {a['jobs']} jobs ({a['errors']} failed), {a['secs'] // 60} agent-min, {a['tokens']:,} new tokens"
             for (t, e, m), a in sorted(agg.items())]
    fall = sum(1 for d in rows if d.get("engine") == "claude" and any(x.startswith("codex") for x in d.get("tried", [])))
    return f"worker {day}: " + "; ".join(parts) + (f"; {fall} jobs fell back from Codex to Claude" if fall else "")


def status() -> str:
    lines = [f"DLX_WORKER {'on' if on() else 'off'} in this shell"]
    for t in ("check", "gather", "research", "judge"):
        c, k = f"Codex {codex_model(t)}", f"Claude {claude_model(t)}"
        lines.append(f"  {t:9} {k:24} then {c}" if claude_first() else f"  {t:9} {c:22} then {k}")
    lines.append(f"  Codex out: {codex_out() or 'no'}; Claude held: {claude_held() or 'no'}; Fable out: {fable_out() or 'no'}; "
                 f"no-Fable checkout: {'yes' if no_fable() else 'no'}")
    return "\n".join(lines)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "status":
        print(status())
    elif a[0] == "summary":
        print(summary(a[1] if len(a) > 1 else None))
    elif a[0] == "codex-used":
        print(codex_used())
    elif a[0] == "hold-claude":
        CLAUDE_HOLD.parent.mkdir(parents=True, exist_ok=True)
        CLAUDE_HOLD.write_text(json.dumps({"why": " ".join(a[1:]) or "master reserve",
                                           "until": (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=24)).isoformat()}) + "\n")
        print("Claude held from worker jobs for 24 h")
    elif a[0] == "release-claude":
        CLAUDE_HOLD.unlink(missing_ok=True)
        print("Claude released for worker jobs")
    else:
        raise SystemExit(__doc__)
