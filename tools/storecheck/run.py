#!/usr/bin/env python3.12
"""Daily store check: one visit a day to each store, then an agent settles the results (growth/storecheck/README.md).

It replaces the two routines that each visited every store daily (the launchd cart sweep, tools/codesweep.py, and the
catalog upkeep, tools/upkeep/run.py; both paused, not deleted, since 2026-11-30). The commands below are the tools of
the Claude scheduled task dealectric-daily-store-check: the scripts only read the stores and write down what they
answered; the agent that runs them decides what the answers mean, retries what failed, retires codes, has every
affected page reread, and publishes once.

    python3.12 tools/storecheck/run.py check    [--brands A,B] [--slugs a,b] [--skip reads,agents,judge,read_audit,cart,code_audit,amazon,kits,links] [--tabs 3] [--agents 10]
        Read every product in Agent Chrome tabs (stock, ship date, price, where the link lands), then cart-test the
        codes in the order of tools/storecheck/plan.py, Amazon prices alongside, then the kit carts and the link
        check. Store products (not Amazon) are also read by Haiku agents (tools/storecheck/agentread.py, Barry 12-06),
        alongside, each in its own browser context; settle takes their answer over the script reader's.
        Writes results only: growth/stock/<day>/reads.jsonl, agent/ and agent-status.json, growth/codes/<day>-checks.jsonl,
        src/kits-tested.json, src/amazon_prices.json, growth/codes/<day>-links.json. No record, code or page changes.
    python3.12 tools/storecheck/run.py status
        What the day's results hold so far and what needs the agent.
    python3.12 tools/storecheck/run.py retry
        Second pass: re-read the products whose read failed and re-run the cart checks left unanswered.
    python3.12 tools/storecheck/run.py retest BRAND CODE [--n 3 | --all]
        Confirm a refusal: the control code, then the code again on up to n products it last passed on.
    python3.12 tools/storecheck/run.py settle   [--max-research 15]
        Turn the reads into product-record changes, record the cart answers (never retiring a code), research
        alternatives for sold-out and long-pre-order products, and list every product whose facts changed.
    python3.12 tools/storecheck/run.py retire BRAND CODE --reason "..."
        The agent's decommission of a dead code; the products that showed it join the page reread.
    python3.12 tools/storecheck/run.py seasonal [--no-awin]
        The brands' sale events (Barry 12-16, growth/seasonal/README.md): CJ and Awin promotions plus the sale banners
        the agent readers saw on each store, classified by shopping event; writes growth/seasonal/<day>/harvest.json
        only. The agent reads the CHECK lines, then `seasonal-apply [--skip id,id]` files the phases in src/seasonal.json
        (the build turns them into dated sale lines and event pages; nothing is typed into a page).
    python3.12 tools/storecheck/run.py seasonal-apply [--skip id,id]
    python3.12 tools/storecheck/run.py pages    [--max-pages 60]
        Whole-page reread of every page that names a product whose stock, ship date, price, alternative or code changed.
    python3.12 tools/storecheck/run.py lint     [--pages a,b] [--days 14]
        Build, then list every sentence on today's pages (and the pages of every changed product) that contradicts
        today's records (tools/storecheck/claimlint.py). The agent fixes each flag in src/ or confirms it, then publishes.
    python3.12 tools/storecheck/run.py publish  [--no-push]
        One build, commit, push, Worker deploy when the link map changed, IndexNow, /go/ check, and the day's report.
"""
from __future__ import annotations

import copy
import datetime as dt
import fcntl
import importlib.util
import json
import os
import subprocess
import sys
import time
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
import judge as J  # noqa: E402
import nonus as NU  # noqa: E402

_spec = importlib.util.spec_from_file_location("upkeep_run", ROOT / "tools" / "upkeep" / "run.py")
U = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(U)   # the upkeep's own steps: read (R), classify (K), apply (A), alts (L), pages (G), llm

MARKS = Path(os.environ.get("DLC_STORECHECK_MARKS") or Path.home() / "Library/Logs/claude-automations/dealectric-storecheck.log")   # a test run points it elsewhere
OUT = ROOT / "growth" / "storecheck"


def log(m: str) -> None:
    print(f"{time.strftime('%H:%M:%S')} {m}", flush=True)


def _rec(kind: str, row, name=None) -> None:
    """Flywheel recording (tools/rec.py, DLC-517): save what this run saw. A no-op without the .dlx-record marker."""
    try:
        import rec
        rec.rec(kind, row, name)
    except Exception:  # noqa: BLE001
        pass


def _snap(stage: str, d) -> None:
    """Flywheel recording: what this stage is about to decide on. Hashes of every input; a copy of the files a later step
    overwrites, so a rerun can start from this point. A no-op without the .dlx-record marker."""
    try:
        import rec
        if not rec.on():
            return
        s = d.stock_dir
        keep = [d.state_f, s / "agent-status.json", s / "judge-status.json", s / "status-script.json", s / "status.json", s / "status-final.json",
                ROOT / "growth" / "stock" / "pending-pages.json", ROOT / "growth" / "stock" / "facts.json",
                ROOT / "src" / "coupons.json", ROOT / "src" / "products.py", ROOT / "src" / "amazon_prices.json", ROOT / "src" / "seasonal.json"]
        rec.snap(stage, [d.reads_f, d.checks_f, s / "agent-reads.jsonl", ROOT / "src" / "gaps.py", ROOT / "src" / "compare.py"], keep=keep)
    except Exception:  # noqa: BLE001
        pass


def mark(text: str) -> None:
    """Start and end lines the daily update reads (tools/dailyupdate.py), like the sweep's own log."""
    try:
        MARKS.parent.mkdir(parents=True, exist_ok=True)
        with open(MARKS, "a") as f:
            f.write(f"===== {dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} storecheck {text}\n")
    except OSError:
        pass


def sh(cmd, timeout=1800, **kw):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=ROOT, **kw)
    except subprocess.TimeoutExpired:
        return subprocess.CompletedProcess(cmd, 124, "", f"timed out after {timeout:.0f} s")


def opt(argv, k, default=None):
    return argv[argv.index(k) + 1] if k in argv else default


class Day:
    """The run's files. `day` is the local date (the upkeep's folders), `codes_day` the UTC date of the cart rows."""

    def __init__(self, new: bool = False):
        today = dt.date.today().isoformat()
        f = OUT / today / "state.json"
        if not f.exists() and not new:   # a run that crossed midnight: carry on with the newest day that has a state
            olds = sorted(OUT.glob("2*/state.json"))
            if not olds:
                raise SystemExit("no store check has run yet: start with `run.py check`")
            f = olds[-1]
        self.dir = f.parent
        self.dir.mkdir(parents=True, exist_ok=True)
        self.state_f = f
        self.state = json.loads(f.read_text()) if f.exists() else {
            "day": today, "codes_day": dt.datetime.now(dt.timezone.utc).date().isoformat(), "steps": {}}
        self._base = copy.deepcopy(self.state)   # what this process read: save() writes back only what it changed since
        self.day, self.codes_day = self.state["day"], self.state["codes_day"]
        self.stock_dir = ROOT / "growth" / "stock" / self.day
        self.reads_f = self.stock_dir / "reads.jsonl"
        self.checks_f = ROOT / "growth" / "codes" / f"{self.codes_day}-checks.jsonl"

    def save(self) -> None:
        """Write this process's changes into the state file as it is now, not over it. Steps can overlap (`pages` runs
        for hours; a `retire` or a second settle may run meanwhile), and writing the whole state read at the start would
        erase what the others wrote in between. Under a lock: re-read the file, three-way merge (see _merge), write."""
        with open(self.state_f.with_suffix(".lock"), "w") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            disk = json.loads(self.state_f.read_text()) if self.state_f.exists() else copy.deepcopy(self._base)
            merged = _merge(self._base, self.state, disk)
            tmp = self.state_f.with_suffix(".tmp")
            tmp.write_text(json.dumps(merged, indent=1, ensure_ascii=False) + "\n")
            tmp.replace(self.state_f)
        self.state, self._base = merged, copy.deepcopy(merged)

    def reads(self) -> dict:
        out = {}
        if self.reads_f.exists():
            for line in self.reads_f.open():
                if line.strip():
                    r = json.loads(line)
                    if "error" not in r and "chrome-error://" in line:   # 12-13: a proxy failure read before upkeep/read.py marked it
                        r["error"] = "network: the browser could not load the page (chrome-error)"
                    if "error" not in r or r["slug"] not in out:
                        out[r["slug"]] = r
        return out

    def rows(self) -> list[dict]:
        return P.rows_of(self.codes_day)


_GONE = object()


def _merge(base, mine, disk):
    """Three-way merge of the day's state: `base` is what this process read, `mine` what it holds now, `disk` the file
    now. Where this process changed nothing, the file wins; where the file is unchanged, ours wins. Both changed: dicts
    merge key by key, lists keep the file's items minus the ones we removed plus the ones we added (the `changed`
    lists, `retired`), and any other value is ours."""
    if _same(mine, base):
        return disk
    if _same(disk, base):
        return mine
    if isinstance(mine, dict) and isinstance(disk, dict):
        b = base if isinstance(base, dict) else {}
        out = {}
        for k in list(disk) + [k for k in mine if k not in disk]:
            v = _merge(b.get(k, _GONE), mine.get(k, _GONE), disk.get(k, _GONE))
            if v is not _GONE:
                out[k] = v
        return out
    if isinstance(mine, list) and isinstance(disk, list):
        key = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False)   # noqa: E731
        b = {key(x) for x in base} if isinstance(base, list) else set()
        m = {key(x) for x in mine}
        removed = b - m
        have = [x for x in disk if key(x) not in removed]
        seen = {key(x) for x in have}
        return have + [x for x in mine if key(x) not in b and key(x) not in seen]
    return mine


def _same(a, b) -> bool:
    return a is b or (a is not _GONE and b is not _GONE and a == b)


def selection(state: dict) -> list[dict]:
    sel = state.get("selection") or {}
    ps = U.R.select(U.fresh_products(), set(sel["slugs"]) if sel.get("slugs") else None, set(sel["brands"]) if sel.get("brands") else None)
    return ps if sel.get("slugs") else [p for p in ps if AR.due(p)]   # Barry 12-07: no_store records once a week


def demand_slugs() -> set:
    """Products with a real buy-link click or a sale in the last 30 days (D1). Empty when D1 does not answer."""
    out = set()
    try:
        for r in U.d1("SELECT DISTINCT slug FROM clicks WHERE ts >= datetime('now','-30 days') AND kind='redirect' AND bot_like=0 AND method='GET'"):
            out.add(r["slug"])
        for r in U.d1("SELECT DISTINCT sub_id FROM sales WHERE ts >= datetime('now','-30 days') AND sub_id IS NOT NULL"):
            out.add(str(r["sub_id"]).split(".")[0])
    except Exception as e:  # noqa: BLE001
        log(f"demand read failed ({type(e).__name__}: {e}); the order falls back to refusals, unanswered, oldest first")
    return out


# ---------------------------------------------------------------- check

def do_reads(d: Day, sel: list[dict], tabs: int) -> None:
    d.stock_dir.mkdir(parents=True, exist_ok=True)
    log(f"reading {len(sel)} products in {tabs} tabs")
    U.R.read_all(sel, d.reads_f, tabs)
    bad = [s for s, r in d.reads().items() if "error" in r]
    if bad:
        log(f"{len(bad)} reads failed; reading them once more")
        U.R.read_all(sel, d.reads_f, tabs)
    reads = d.reads()
    d.state["steps"]["reads"] = {"read": len(reads), "errors": sorted(s for s, r in reads.items() if "error" in r),
                                 "at": time.strftime("%H:%M")}
    d.save()


def live_codes(d: Day) -> list[dict]:
    codes = C.live_published(KC.load()["codes"], d.codes_day)
    brands = (d.state.get("selection") or {}).get("brands")
    slugs = (d.state.get("selection") or {}).get("slugs")
    if brands:
        codes = [c for c in codes if c["brand"] in brands]
    if slugs:
        codes = [c for c in codes if any(C.BY_SLUG[s]["brand"] == c["brand"] for s in slugs if s in C.BY_SLUG)]
    return codes


def do_cart(d: Day) -> None:
    if not C.browser_ok():
        raise SystemExit("no browser on localhost:9222; start it: uv --directory ~/Desktop/agent-vault run agent-vault browser")
    codes = live_codes(d)
    demand = demand_slugs()
    checks, stats = P.plan(codes, d.codes_day, d.reads(), demand)
    _rec("cart-plan", {"demand": sorted(demand), "checks": checks, "stats": stats})   # the click-and-sale list is read live and kept nowhere
    slugs = (d.state.get("selection") or {}).get("slugs")
    if slugs:
        checks = [c for c in checks if c["slug"] in slugs]
    done = {k for k, r in P.latest(d.rows()).items() if P.verdict(r) in ("accepted", "refused", "inconclusive")}
    todo = [c for c in checks if (c["brand"], c["code"], c["url"], c["qty"]) not in done]   # a stopped run resumes
    ctrl = P.control_hosts(todo, d.codes_day)
    log(f"cart: {len(codes)} codes, {stats['pairs']} pairs in scope, {len(todo)} checks to run across {stats['stores']} stores "
        f"({stats['sold_out_skipped']} skipped as sold out, {stats['excluded_waiting']} excluded pairs waiting for their weekly "
        f"re-test, {stats['over_budget']} over a store's budget); control code on {len(ctrl)} stores; groups {stats['groups']}")
    d.checks_f.parent.mkdir(parents=True, exist_ok=True)
    rows = C.sweep(todo, d.checks_f, control=ctrl) if todo else []
    P.note_controls(rows, d.codes_day)
    # a code refused on everything it was tried on gets the rest of its products now, so a strike rests on a full answer
    new = P.latest(d.rows())
    by_code: dict = {}
    for k, r in new.items():
        by_code.setdefault((k[0], k[1]), []).append(P.verdict(r))
    dead = {k for k, vs in by_code.items() if "refused" in vs and "accepted" not in vs}
    rest = [c for c in C.plan_checks([c for c in codes if (c["brand"], c["code"]) in dead])
            if (c["brand"], c["code"], c["url"], c["qty"]) not in new and (d.reads().get(c["slug"]) or {}).get("v_avail") is not False]
    if rest:
        log(f"cart: {len(dead)} codes refused on every product tried; running their other {len(rest)} pairs")
        C.sweep(rest, d.checks_f, control=False)
    d.state["steps"]["cart"] = {**stats, "ran": len(todo) + len(rest), "control_stores": len(ctrl), "at": time.strftime("%H:%M")}
    d.save()


def do_code_audit(d: Day) -> None:
    """Barry 12-06: cart answers that show a sign of doubt go to auditor agents (tools/storecheck/codeaudit.py), whose
    answer becomes the pair's newest row; the agent reviews every answer the auditor overturned."""
    step = {"at": time.strftime("%H:%M")}
    if AR.fable_paused() and not AR.W.on():  # the worker's judge tier (Codex Astra) runs it while Fable is paused
        d.state["steps"]["code_audit"] = {**step, "skipped": AR.fable_paused()}
        d.save()
        log(f"code audit: {AR.fable_paused()}")
        return
    for args, to in ((["signals", "--day", d.codes_day, "--stock-day", d.day], 600), (["run", "--day", d.codes_day], 3 * 3600),
                     (["apply", "--day", d.codes_day], 600)):
        r = sh([sys.executable, "tools/storecheck/codeaudit.py", *args], timeout=to)
        step[args[0]] = ((r.stdout or "").strip().splitlines() or [(r.stderr or "")[-200:]])[0][:300]
    try:
        step["overturned"] = json.loads((ROOT / "growth" / "codes" / f"{d.codes_day}-audit" / "applied.json").read_text())["disagree"]
    except Exception as e:  # noqa: BLE001
        step["error"] = f"{type(e).__name__}: {e}"
    d.state["steps"]["code_audit"] = step
    d.save()
    log(f"code audit: {step.get('apply') or step.get('error')}")


def do_kits(d: Day) -> None:
    try:
        import kits as KT
        slugs = [k["slug"] for k in KT.KITS]
    except Exception as e:  # noqa: BLE001
        d.state["steps"]["kits"] = {"error": f"{type(e).__name__}: {e}"}
        d.save()
        return
    res = {}
    for s in slugs:
        r = sh([sys.executable, "tools/kitcheck.py", s], timeout=1200)
        res[s] = "pass" if r.returncode == 0 else ("timeout" if r.returncode == 124 else "FAIL")
        time.sleep(20)   # Shopify 429s bursts of cart calls
    d.state["steps"]["kits"] = {"n": len(res), "failed": sorted(s for s, v in res.items() if v != "pass"), "at": time.strftime("%H:%M")}
    d.save()
    log(f"kits: {len(res)} re-tested, {len(d.state['steps']['kits']['failed'])} did not pass")


def do_rowlinks(d: Day) -> None:
    """Links typed into table rows with no product record (rowlinks.py); after the Amazon read, whose titles it uses."""
    out = ROOT / "growth" / "codes" / f"{d.codes_day}-rowlinks.json"
    r = sh([sys.executable, "tools/storecheck/rowlinks.py", "--date", d.codes_day], timeout=90 * 60)
    step = {"rc": r.returncode, "at": time.strftime("%H:%M")}
    try:
        data = json.loads(out.read_text())
        step.update(line=data["summary_line"], findings=[f"{f['verdict']} {f.get('url') or 'amazon ' + f['asin']} [{f['name']}] "
                                                         f"{f['detail']} (pages: {', '.join(f['pages'][:3])})"[:300] for f in data.get("findings", [])])
    except Exception as e:  # noqa: BLE001
        step["error"] = f"{type(e).__name__}: {e}; {(r.stderr or r.stdout)[-300:]}"
    d.state["steps"]["rowlinks"] = step
    d.save()
    log(step.get("line") or f"row links: check failed ({step.get('error')})")


def do_links(d: Day) -> None:
    out = ROOT / "growth" / "codes" / f"{d.codes_day}-links.json"
    r = sh([sys.executable, "tools/linkcheck.py", "--date", d.codes_day], timeout=20 * 60)
    step = {"rc": r.returncode, "at": time.strftime("%H:%M")}
    try:
        data = json.loads(out.read_text())
        step.update(line=data["summary_line"], findings=[str(f.get("line") or f)[:300] for f in data.get("findings", [])])
    except Exception as e:  # noqa: BLE001
        step["error"] = f"{type(e).__name__}: {e}; {(r.stderr or r.stdout)[-300:]}"
    if not AR.W.on() or dt.date.fromisoformat(d.day[:10]).weekday() == 0:
        # Mondays: one live buy link per program that fills carts (Barry 2026-12-30). A network or store that stops passing
        # the click ID to the product page costs the commission while every page still looks right.
        f = sh([sys.executable, "tools/preapply.py", "--programs"], timeout=20 * 60)
        rows = [x for x in f.stdout.splitlines() if x.startswith(("OK", "FAIL", "NO ANSWER"))]
        bad = [x[:300] for x in rows if not x.startswith("OK")]
        step["line"] = f"{step.get('line') or 'links'}; filled-cart links: {len(rows) - len(bad)} of {len(rows)} programs pass"
        step["findings"] = step.get("findings", []) + bad + ([f"filled-cart link check failed: {f.stderr[-200:]}"] if not rows else [])
    d.state["steps"]["links"] = step
    d.save()
    log(step.get("line") or f"links: check failed ({step.get('error')})")


def cmd_check(argv: list[str]) -> int:
    d = Day(new=True)
    skip = set((opt(argv, "--skip") or "").split(",")) - {""}
    if opt(argv, "--brands") or opt(argv, "--slugs"):
        d.state["selection"] = {"brands": sorted(opt(argv, "--brands").split(",")) if opt(argv, "--brands") else None,
                                "slugs": sorted(opt(argv, "--slugs").split(",")) if opt(argv, "--slugs") else None}
    d.state.setdefault("started", time.strftime("%Y-%m-%d %H:%M"))
    d.save()
    mark("start")
    sel = selection(d.state)
    agents = None
    if "agents" not in skip:
        a_slugs = ",".join(p["slug"] for p in sel) if d.state.get("selection") else None
        cmd = [sys.executable, "tools/storecheck/agentread.py", "run", "--day", d.day, "--agents", opt(argv, "--agents") or "10"]
        (d.stock_dir / "agent").mkdir(parents=True, exist_ok=True)
        agent_log = (d.stock_dir / "agent" / "run.log").open("a")
        agents = subprocess.Popen(cmd + (["--slugs", a_slugs] if a_slugs else []), cwd=ROOT, stdout=agent_log,
                                  stderr=subprocess.STDOUT, text=True)
        log("agent reads started (Haiku agents, one browser context each)")
    if "reads" not in skip:
        do_reads(d, sel, int(opt(argv, "--tabs") or 3))
    amz = None
    if "amazon" not in skip and not d.state.get("selection"):
        amz = subprocess.Popen([sys.executable, "tools/amzprice.py"], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if "cart" not in skip:
        do_cart(d)
        if "code_audit" not in skip:
            do_code_audit(d)
    if amz is not None:
        try:
            outp, _ = amz.communicate(timeout=5400)
            d.state["steps"]["amazon"] = {"rc": amz.returncode, "line": (outp.strip().splitlines() or [""])[-1][:300]}
        except subprocess.TimeoutExpired:
            amz.kill()
            d.state["steps"]["amazon"] = {"rc": 124, "line": "timed out after 90 min; yesterday's prices kept"}
        d.save()
        log(f"amazon prices: {d.state['steps']['amazon']['line']}")
    if agents is not None:
        try:
            agents.wait(timeout=4 * 3600)
            outp = (d.stock_dir / "agent" / "run.log").read_text()
        except subprocess.TimeoutExpired:
            agents.kill()
            outp = "timed out after 4 h; the products left unread keep the script reader's answer"
        sh([sys.executable, "tools/storecheck/agentread.py", "merge", "--day", d.day])
        lines = (outp or "").strip().splitlines()
        d.state["steps"]["agents"] = {"rc": agents.returncode, "line": (lines or [""])[-1][:300], "at": time.strftime("%H:%M")}
        d.save()
        log(f"agent reads: {d.state['steps']['agents']['line']}")
    raud = None
    if agents is not None and "read_audit" not in skip and AR.fable_paused() and not AR.W.on():
        d.state["steps"]["read_audit"] = {"line": AR.fable_paused()}
        d.save()
        log(f"reader audit: {AR.fable_paused()}")
    elif agents is not None and "read_audit" not in skip and AR.load_status(d.day):
        # Barry 12-06: Fable agents re-read, blind, a random sample of Haiku's reads, half changed, half unchanged.
        ra = f"{sys.executable} tools/storecheck/readaudit.py"
        raud = subprocess.Popen(["sh", "-c", f"{ra} sample --day {d.day} && {ra} run --day {d.day} && {ra} compare --day {d.day}"],
                                cwd=ROOT, stdout=(d.stock_dir / "readaudit.log").open("a"), stderr=subprocess.STDOUT, text=True)
        log("reader audit started (Fable re-reads a sample of Haiku's reads)")
    judge = None
    if agents is not None and "judge" not in skip and AR.load_status(d.day):
        # Barry 12-07: every product where Haiku and the script reader disagree is judged by a Fable agent, whose read
        # settle records; while Fable is paused, judge.py run skips and the disagreements go by Haiku.
        jp = f"{sys.executable} tools/storecheck/judge.py"
        judge = subprocess.Popen(["sh", "-c", f"{jp} diff --day {d.day} && {jp} run --day {d.day} && {jp} merge --day {d.day}"],
                                 cwd=ROOT, stdout=(d.stock_dir / "judge.log").open("a"), stderr=subprocess.STDOUT, text=True)
        log("judge started (agent vs script disagreements)")
    if "kits" not in skip and not d.state.get("selection"):
        do_kits(d)
    if "links" not in skip:
        do_links(d)
        if not d.state.get("selection") and (not AR.W.on() or dt.date.fromisoformat(d.day[:10]).weekday() == 0 or "--rowlinks" in argv):
            do_rowlinks(d)   # Barry 12-12: rival row links (not our buy links) are checked on Mondays in the worker routine
        elif not d.state.get("selection"):
            d.state["steps"]["rowlinks"] = {"line": "row links: weekly, next on Monday (worker routine)"}
            d.save()
    if judge is not None:
        try:
            judge.wait(timeout=3 * 3600)
        except subprocess.TimeoutExpired:
            judge.kill()
        outp = (d.stock_dir / "judge.log").read_text() if (d.stock_dir / "judge.log").exists() else ""
        lines = outp.splitlines()
        d.state["steps"]["judge"] = {
            "rc": judge.returncode,
            "diff": next((l for l in lines if l.startswith("agent vs script reader")), "no diff line"),
            "line": next((l for l in reversed(lines) if l.startswith("judge")), (lines or ["no output"])[-1])[:400]}
        d.save()
        log(f"{d.state['steps']['judge']['diff']}; {d.state['steps']['judge']['line']}")
    if raud is not None:
        try:
            raud.wait(timeout=90 * 60)
        except subprocess.TimeoutExpired:
            raud.kill()
        outp = (d.stock_dir / "readaudit.log").read_text() if (d.stock_dir / "readaudit.log").exists() else ""
        line = next((l for l in reversed(outp.splitlines()) if l.startswith("reader audit (Fable")), None)
        d.state["steps"]["read_audit"] = {"rc": raud.returncode, "line": line or (outp.strip().splitlines() or ["no output"])[-1][:300]}
        d.save()
        log(f"reader audit: {d.state['steps']['read_audit']['line']}")
    d.state["checked"] = time.strftime("%Y-%m-%d %H:%M")
    d.save()
    print(status_text(d), flush=True)
    log("check done; nothing is changed or published yet")
    return 0


# ---------------------------------------------------------------- status

def cart_view(d: Day) -> dict:
    new = P.latest(d.rows())
    v: dict = {"accepted": 0, "refused": 0, "inconclusive": 0, "unanswered": 0, "open": [], "by_code": {}}
    slug_of = {p["url"]: p["slug"] for p in C.PRODUCTS}
    for k, r in new.items():
        x = P.verdict(r)
        x = "unanswered" if x == "error" else x
        v[x] += 1
        v["by_code"].setdefault((k[0], k[1]), []).append(x)
        if x == "unanswered":
            v["open"].append({"brand": k[0], "code": k[1], "slug": slug_of.get(k[2]), "url": k[2], "qty": k[3],
                              "store": r.get("store"), "why": str(r.get("error"))[:140]})
    v["all_refused"] = sorted(f"{b} {c}" for (b, c), vs in v["by_code"].items() if "refused" in vs and "accepted" not in vs)
    v["bad_stores"] = sorted({r["store"] for r in d.rows() if r.get("control") and r.get("applicable")})
    return v


def status_text(d: Day) -> str:
    st, L = d.state["steps"], [f"# Store check {d.day}: what the stores answered", ""]
    reads = d.reads()
    bad = sorted(s for s, r in reads.items() if "error" in r)
    L.append(f"Reads: {len(reads)} products read, {len(bad)} failed" + (": " + ", ".join(bad[:15]) + (" ..." if len(bad) > 15 else "") if bad else "") + ".")
    v = cart_view(d)
    L.append(f"Cart checks: {v['accepted']} accepted, {v['refused']} refused, {v['inconclusive']} could not be put in the cart, "
             f"{v['unanswered']} unanswered.")
    if v["open"]:
        by = {}
        for o in v["open"]:
            by.setdefault(o["store"], []).append(o)
        L.append("  Unanswered by store (run `retry`, after a wait if the store was limiting): "
                 + "; ".join(f"{s} {len(x)} ({x[0]['why'][:60]})" for s, x in sorted(by.items(), key=lambda kv: -len(kv[1]))))
    if v["all_refused"]:
        L.append("  Refused on every product answered (strike candidates; `retest` each before deciding): " + ", ".join(v["all_refused"]))
    if v["bad_stores"]:
        L.append("  CONTROL CODE ACCEPTED (this store's answers prove nothing today and are dropped): " + ", ".join(v["bad_stores"]))
    ag = st.get("agents")
    L.append(f"Agent reads (store products, Haiku): {ag.get('line')}" if ag else "Agent reads: not run.")
    jd = st.get("judge")
    if jd:
        L.append(f"Agent vs script: {jd.get('diff')}")
        L.append(f"Judge: {jd.get('line')}")
    ra = st.get("read_audit")
    if ra:
        L.append(f"Reader audit: {ra.get('line')}" if str(ra.get("line", "")).startswith("skipped") else f"Reader audit: {ra.get('line')} (findings: growth/stock/{d.day}/readaudit/findings.json; set each cause, then `readaudit.py close`)")
    ca = st.get("code_audit")
    if ca:
        L.append(f"Code audit: {ca['skipped']}" if ca.get("skipped") else f"Code audit: {ca.get('signals', '')} {ca.get('apply', '')}".strip())
        L += [f"  - OVERTURNED {x}" for x in ca.get("overturned") or []]
    for k, label in (("amazon", "Amazon prices"), ("kits", "Kits"), ("links", "Links"), ("rowlinks", "Row links")):
        s = st.get(k)
        if not s:
            L.append(f"{label}: not run.")
        elif k == "kits":
            L.append(f"Kits: {s.get('n', 0)} re-tested" + (f"; did not pass: {', '.join(s['failed'])}" if s.get("failed") else "; all passed") + (f" ({s['error']})" if s.get("error") else "") + ".")
        elif k in ("links", "rowlinks"):
            L.append(f"{label}: {s.get('line') or 'check failed: ' + str(s.get('error'))}")
            fs = s.get("findings") or []
            if k == "rowlinks":   # every shopper-facing flag in full; moved links (still the right product) last
                fs = sorted(fs, key=lambda f: f.startswith("moved"))
                L += [f"  - {f}" for f in fs if not f.startswith("moved")]
                mv = [f for f in fs if f.startswith("moved")]
                if mv:
                    L.append(f"  - {len(mv)} moved (right product, new URL): see growth/codes/{d.codes_day}-rowlinks.json")
            else:
                L += [f"  - {f}" for f in fs[:40]]
        else:
            L.append(f"{label}: {s.get('line')} (exit {s.get('rc')})")
    se = d.state.get("settle")
    if se:
        L += ["", "## Settled", "", f"Record changes: {len(se['changes'])}. Codes: {len(se['codes']['candidates'])} strike candidates, "
              f"{len(se['codes']['newly_refused'])} pairs newly refused, {len(se['codes']['excluded_added'])} pairs excluded, "
              f"{len(se['codes']['partial'])} codes with a partial answer, {len(se['codes']['silent'])} codes silent for 3+ days. "
              f"Products with changed facts for the page reread: {len(d.state.get('changed', {}))}."]
        if d.state.get("facts_build"):
            L.append(f"Publish build (changes made outside this run, queued for the next page step): {d.state['facts_build']['line']}")
        for c in se["codes"]["candidates"]:
            L.append(f"  - CANDIDATE {c['brand']} {c['code']}: refused on all {c['refused_on']} products, strike {c['strikes']}, last passed "
                     f"{c['last_passed']}" + (f", EXCLUSIVE, agreed end {c['expires'] or 'none'}" if c["exclusive"] else f", ends {c['expires'] or 'not dated'}"))
        for c in se["codes"]["silent"]:
            L.append(f"  - SILENT {c['brand']} {c['code']}: no cart answer for {c['days']} days running; find out why")
        for c in se["codes"]["partial"]:
            L.append(f"  - PARTIAL {c['brand']} {c['code']}: refused on {c['refused']}, {c['unanswered']} unanswered; nothing changed")
        for f in se.get("flags", []):
            L.append(f"  - CHECK {f}")
    for r in d.state.get("retired", []):
        L.append(f"  - RETIRED {r['brand']} {r['code']}: {r['reason']}")
    pg = d.state.get("pages")
    if pg:
        L.append(f"Pages: {len(pg['pages'])} edited, {len(pg['failed'])} failed, {pg.get('deferred', 0)} over the cap, {len(pg.get('carry', []))} waiting.")
        if pg.get("full"):
            L.append(full_line(pg["full"]))
    return "\n".join(L)


def cmd_status(argv: list[str]) -> int:
    print(status_text(Day()))
    return 0


# ---------------------------------------------------------------- retry, retest

def cmd_retry(argv: list[str]) -> int:
    d = Day()
    bad = [s for s, r in d.reads().items() if "error" in r]
    if bad:
        log(f"re-reading {len(bad)} products")
        U.R.read_all([p for p in selection(d.state) if p["slug"] in bad], d.reads_f, 2)
        reads = d.reads()
        d.state["steps"].setdefault("reads", {})["errors"] = sorted(s for s, r in reads.items() if "error" in r)
    open_ = cart_view(d)["open"]
    todo = [{"brand": o["brand"], "code": o["code"], "slug": o["slug"], "url": o["url"], "qty": o["qty"]} for o in open_ if o["slug"]]
    if todo:
        log(f"second pass on {len(todo)} unanswered cart checks")
        C.sweep(todo, d.checks_f, control=False)
    d.state["steps"]["retry"] = d.state["steps"].get("retry", 0) + 1
    d.save()
    print(status_text(d), flush=True)
    return 0


def cmd_retest(argv: list[str]) -> int:
    d = Day()
    brand, code = argv[0], argv[1]
    c = next((x for x in KC.load()["codes"] if x["brand"] == brand and x["code"] == code), None)
    if not c:
        raise SystemExit(f"no code {brand} {code}")
    reads = d.reads()
    pairs = [p for p in C.plan_checks([c]) if (reads.get(p["slug"]) or {}).get("v_avail") is not False]
    passed = {t["product"]: t["date"] for t in c.get("tests") or [] if t.get("discount", 0) > 0}
    pairs.sort(key=lambda p: passed.get(p["slug"], ""), reverse=True)
    if "--all" not in argv:
        pairs = pairs[:int(opt(argv, "--n") or 3)]
    if not pairs:
        raise SystemExit("no product in stock to test it on")
    rows = C.sweep(pairs, d.checks_f, control={C.store_of(p["url"])[1] for p in pairs})
    P.note_controls(rows, d.codes_day)
    for r in rows:
        print(f"  {'control' if r.get('control') else r['code']:14s} {r['url'].split('/products/')[-1][:60]:60s} {P.verdict(r)}"
              + (f" (${r.get('code_amount')} off)" if r.get("applicable") else ""))
    return 0


# ---------------------------------------------------------------- settle

def cmd_settle(argv: list[str]) -> int:
    d = Day()
    _snap("settle", d)
    sel, reads = selection(d.state), d.reads()
    by = {p["slug"]: p for p in U.fresh_products()}
    before = KC.offers()
    log("classifying the reads (reusing the check stage's status-script.json when it is newer than the reads)")
    sel_s = {p["slug"] for p in sel}
    statuses = {k: v for k, v in J.script_status(d.day).items() if k in sel_s}
    # 12-11 (Mac in Tokyo): a read that landed on a non-US store, or priced in another currency, records nothing; the
    # cart answers of a store that sent us to its non-US shop count as unanswered (tools/storecheck/nonus.py).
    nonus_q, nonus_hosts = NU.quarantine(reads, by, AR.load_status(d.day))
    for s_ in nonus_q:
        if s_ in statuses:
            statuses[s_] = {"status": "unknown", "evidence": "non-US read: " + nonus_q[s_], "how": "nonus"}
    if nonus_q:
        log(f"non-US: {len(nonus_q)} reads dropped; cart answers dropped for {', '.join(sorted(h for h in nonus_hosts if h)) or 'none'}")
    (d.stock_dir / "status.json").write_text(json.dumps(statuses, indent=1, ensure_ascii=False) + "\n")
    # Barry 12-06: store products are read by Haiku agents (agentread.py); their answer wins over the script reader's.
    # An agent that could not tell (blocked, unclear) leaves the script's answer; one that found another product on the
    # page records nothing and is flagged below.
    ag = AR.load_status(d.day)
    sel_slugs0 = {p["slug"] for p in sel}
    used = 0
    for s_, x in ag.items():
        if s_ not in sel_slugs0 or s_ not in by:
            continue
        if x["status"] == "unknown" and not x.get("store_identity") and s_ in statuses:
            continue
        statuses[s_] = x
        used += 1
    if ag:
        log(f"agent reads used for {used} of {len(ag)} store products")
        jd = J.load(d.day)   # Barry 12-07: where Haiku and the script disagreed, the Fable judge's own read is the fact
        for s_, x in jd.items():
            if s_ in sel_slugs0 and s_ in by:
                # 12-26 (BLUETTI Apex 300 + B300K + SolarX 4K): the reader saw "Sold out", the store's own data said not
                # available, and the judge answered "unknown", so the old "ships early February" stayed. An undecided
                # judge never overrules a sold-out product data flag on the page's only (or named) variant.
                r_ = reads.get(s_) if isinstance(reads, dict) else None
                if x["status"] == "unknown" and r_ and r_.get("v_avail") is False and r_.get("variant_how") in ("single variant", "named"):
                    statuses[s_] = {**x, "status": "sold", "how": "judge unknown; store data says not available"}
                    continue
                statuses[s_] = x
        log(f"judge reads used for {sum(1 for s_ in jd if s_ in sel_slugs0)} disagreements" if jd else
            "judge: no verdicts (skipped or none); disagreements went by Haiku")
        (d.stock_dir / "status-final.json").write_text(json.dumps(statuses, indent=1, ensure_ascii=False) + "\n")
    for p in sel:   # an alternative already chosen is a product too
        a = (p.get("alt") or {}).get("slug")
        if a and a in by and a not in statuses:
            statuses[a] = U.verify_read(by[a])
    changes = U.A.apply(sel, statuses, reads, d.day)
    log(f"{len(changes)} record changes")
    by_url = {p_.get("url"): p_ for p_ in by.values()}
    rows = d.rows()
    kept = [r_ for r_ in rows if not NU.row_non_us(r_, nonus_hosts, by_url)]
    if len(kept) < len(rows):
        log(f"non-US: {len(rows) - len(kept)} cart answers left out (treated as unanswered)")
    cres = KC.settle(kept, d.codes_day)
    log(f"codes: {cres['accepted']} accepted, {cres['refused']} refused, {cres['unanswered']} unanswered, {len(cres['candidates'])} strike candidates")
    code_ch = KC.offer_changes(before, KC.offers(), d.codes_day)
    products = U.fresh_products()
    sel_slugs = {p["slug"] for p in sel}
    alt = U.L.run([p for p in products if p["slug"] in sel_slugs or p["slug"] in statuses], statuses, d.stock_dir, U.verify_read,
                  int(opt(argv, "--max-research") or 15))
    log("alternatives: " + ", ".join(f"{k} {len(v)}" for k, v in alt.items()))
    by = {p["slug"]: p for p in U.fresh_products()}
    changed: dict[str, list[str]] = {}
    for c in changes:
        changed.setdefault(c["slug"], []).append(f"{c['field']}: {c['old']} → {c['new']}")
    for k in ("added", "replaced"):
        for a in alt[k]:
            changed.setdefault(a["slug"], []).append(f"alternative line now shown under it: {U.name(by, a['alt'])} ({a['reason']})")
    for a in alt["removed"]:
        changed.setdefault(a["slug"], []).append(f"alternative line removed ({a['why']})")
    for s, items in code_ch.items():
        changed.setdefault(s, []).extend(items)
    flags = []
    for c in changes:
        if c["field"] == "price" and c["old"] and c["new"] and abs(float(c["new"]) - float(c["old"])) / float(c["old"]) >= 0.30:
            flags.append(f"{c['slug']}: price {c['old']} → {c['new']} (a move of 30% or more; confirm it is the same variant)")
    for c in changes:   # audit 12-04: Wasserstein's store opened on its 3-pack; a guessed variant's price is not news
        r = reads.get(c["slug"]) or {}
        if c["field"] == "price" and (r.get("n_variants") or 0) > 1 and r.get("variant_how") != "named":
            flags.append(f"{c['slug']}: price {c['old']} → {c['new']} read on a guessed variant ({r.get('vtitle')!r} of {r.get('n_variants')}); "
                         f"confirm it is the record's variant and put ?variant=<id> in its url")
    for s, st in statuses.items():   # audit 12-04: Amazon listings that open another product (classify.amazon_identity)
        if st.get("identity"):
            flags.append(f"{s}: IDENTITY {st['identity']}. Nothing was recorded from this read. If it is another product, mark the "
                         f"record sold out with tools/setfact.py and set amz_redirect on it to what the listing opens now (\"the Elite 30 mini "
                         f"station alone (B0HMJ527CS, $249.99, sold by Bluetti), with no solar panel\"), so its page says that once instead of "
                         f"\"unavailable\" + \"sold out\" + \"no new unit\" (pattern 52); if it is ours, add amz_title_ok")
    for s, st in statuses.items():   # Barry 12-07: a record marked no_store that reads as buyable again (its weekly read)
        p_ = by.get(s) or {}
        if (p_.get("no_store") or p_.get("not_retail")) and st.get("status") in ("now", "pre") and st.get("price") is not None:
            flags.append(f"{s}: NO-STORE BUYABLE: marked \"{p_.get('no_store') or p_.get('not_retail')}\", but today's read found it for ${st['price']} at {p_.get('url')}. "
                         f"If it is this exact product, run python3.12 tools/rivalcheck.py check {s} (it clears the mark)")
    for s, st in statuses.items():   # 12-06: the agent reader found another product, variant or no buy box at the record's url
        if st.get("store_identity"):
            flags.append(f"{s}: STORE IDENTITY {st['store_identity']}. Nothing was recorded from this read. Open the record's url: if "
                         f"the store moved the product, fix the url (and ?variant=); if it no longer sells it, mark the record sold out")
    for s, r in reads.items():
        if s in ag and ag[s]["status"] != "unknown":
            continue   # the agent read it
        if r.get("listing") or "missing" in str(r.get("variant_how") or ""):
            flags.append(f"{s}: {r.get('listing') or r.get('variant_how')} at {r.get('url')} (moved or delisted? find the product's new URL or retire the record)")
    for s in d.state["steps"].get("reads", {}).get("errors", []):
        if s in ag and ag[s]["status"] != "unknown":
            continue
        flags.append(f"{s}: the store page could not be read today")
    d.state["settle"] = {"changes": changes, "alt": alt, "codes": cres, "flags": flags, "code_changes": len(code_ch), "at": time.strftime("%H:%M")}
    # A second settle on the same day (a rerun after a fix) adds to the list: replacing it dropped the first pass's
    # changes from the page step (12-02: 82 products settled, a rerun kept 15, and the publish build queued the other 67).
    prev = d.state.get("changed") or {}
    for s, items in changed.items():
        prev.setdefault(s, []).extend(x for x in items if x not in prev[s])
    d.state["changed"] = prev
    d.save()
    print(status_text(d), flush=True)
    log("settled in the worktree; review `git diff src/`, then retire codes, then `pages`")
    return 0


def cmd_retire(argv: list[str]) -> int:
    d = Day()
    _snap("retire", d)
    _rec("retire-calls", {"argv": argv})
    brand, code, reason = argv[0], argv[1], opt(argv, "--reason")
    if not reason:
        raise SystemExit("--reason is required: what the cart answered and when")
    try:   # KC.offers() imports src/build.py, whose checks refuse at import (12-19: a refusal ended the retire unwritten)
        before = KC.offers()
    except SystemExit as e:
        print(f"NOT RETIRED: {brand} {code} is unchanged in src/coupons.json and the day's state, because src/build.py "
              f"refuses to load:\n{e}\nFix what the build names, then run this retire again.", file=sys.stderr)
        return 2
    res = KC.retire(brand, code, reason, d.codes_day, d.rows())
    ch = KC.offer_changes(before, KC.offers(), d.codes_day)
    for s, items in ch.items():
        d.state.setdefault("changed", {}).setdefault(s, []).extend(items)
    d.state.setdefault("retired", []).append({**res, "reason": reason, "products": sorted(ch)})
    d.save()
    early = res["exclusive"] and (not res["expires"] or res["expires"] > d.codes_day)
    print(f"retired {brand} {code}; {len(ch)} products showed it and join the page reread."
          + (f" It is OUR EXCLUSIVE code and stopped before its agreed end ({res['expires'] or 'no end date'}): draft a code ask for Barry (never send it)." if early else ""))
    return 0


# ---------------------------------------------------------------- pages

def full_line(f: dict) -> str:
    """The report's one line on the whole-page checks (DLC-521)."""
    if f.get("error"):
        return "WARNING: " + f["error"]
    return (f"Whole-page checks: {f['pages']} pages ({f['rolling']} of them the longest unchecked), {f['edits']} corrections, {len(f['held'])} held"
            + (f" ({', '.join(f['held'][:5])})" if f["held"] else "") + f"; {f['never_checked']} pages never checked yet"
            + (f", oldest check {f['oldest']}" if f["oldest"] else "") + ".")


def cmd_pages(argv: list[str]) -> int:
    d = Day()
    _snap("pages", d)
    import evallib as E
    changed = d.state.get("changed") or {}
    # DLC-429 step 4: every move goes to today's reread, including those the settle step does not list (Amazon prices,
    # which amzprice.py writes to src/amazon_prices.json, and changes made since the last build by anyone)
    fd = sh([sys.executable, "src/facts.py", "diff", "--json"])
    try:
        for s, items in json.loads(fd.stdout.strip().splitlines()[-1]).items():
            changed.setdefault(s, []).extend(x for x in items if x not in changed.get(s, []))
        d.state["changed"] = changed
    except (ValueError, IndexError):
        log(f"facts diff failed; only the settle step's changes go to the reread: {(fd.stderr or fd.stdout)[-200:]}")
    index = json.loads((ROOT / "growth" / "stock" / "page-index.json").read_text())
    carry_f = ROOT / "growth" / "stock" / "pending-pages.json"
    carry = json.loads(carry_f.read_text()) if carry_f.exists() else []
    if E.claude_cli_login():
        # Barry 12-07 (DLC-429): every move is reread and usage is no concern, so the cap only bounds a run's length:
        # about 2 minutes a page per worker (12-06: 48 pages in 33 min on 3 workers)
        # Barry 12-12: with the worker on (DLX_WORKER=1, rereads on Codex Sol) there is no cap.
        cap = int(opt(argv, "--max-pages") or (100000 if AR.W.on() else 600))
        # Barry 12-30 (DLC-521): each reread checks the whole page against today's records, and the 30 pages checked longest
        # ago are added (tools/upkeep/fullcheck.py). Off: --no-full, or a file growth/stock/FULLCHECK_OFF.
        full = "--no-full" not in argv and not (ROOT / "growth" / "stock" / "FULLCHECK_OFF").exists()
        pg = U.G.run(changed, index, carry=carry, max_pages=cap, workers=int(opt(argv, "--workers") or 10), today=d.day,
                     full=full, rolling=int(opt(argv, "--rolling") or 30) if full else 0)
    else:
        pg = U.G.run(changed, index, carry=carry, max_pages=0, today=d.day)
        pg["failed"].append({"page": "-", "source": "-", "why": "claude CLI not logged in; every page waits for the next run"})
    carry_f.write_text(json.dumps(pg["carry"], indent=1, ensure_ascii=False) + "\n")
    d.state["pages"] = pg
    d.save()
    # src/facts.py: these products' pages were reread or are in the queue now, so the publish build must not queue
    # them again; only changes made outside this run (a hand edit, another session) are left for the build to find.
    if changed:
        m = sh([sys.executable, "src/facts.py", "mark", *sorted(changed)])
        log((m.stdout or m.stderr).strip()[-200:])
    log(f"pages: {len(pg['pages'])} edited, {len(pg['failed'])} failed, {pg['deferred']} over the cap, {len(pg['carry'])} carried to the next run")
    if pg.get("full"):
        log(full_line(pg["full"]))
    for x in pg["failed"]:
        print(f"  FAILED {x['page']}: {x['why']}")
    return 0


# ---------------------------------------------------------------- lint

def cart_price_gaps(day: str) -> list[str]:
    """Products whose newest cart test charged another price than the record holds (12-26: the read came first and
    Enabot's, Autel's and Vantrue's prices moved before the cart tests a day later; the pages kept the older ones).
    Some are explained: a fee the cart adds (ALLPOWERS, Nature's Generator), the cart's list price before an automatic
    discount (soundcore), a kit tested by its first part. Reread each of the others in the store and fix the record."""
    by = {p["slug"]: p for p in U.fresh_products()}
    data = json.loads((ROOT / "src" / "coupons.json").read_text())
    rows = data if isinstance(data, list) else [x for v in data.values() if isinstance(v, list) for x in v]
    out: dict[str, str] = {}
    for c in rows:
        for t in c.get("tests", []):
            p = by.get(t.get("product"))
            if not p or not p.get("price") or p.get("in_stock") is False or (t.get("qty") or 1) != 1 or not t.get("subtotal"):
                continue
            if t["date"] >= max(day, str(p.get("verified") or "")) and abs(float(t["subtotal"]) - float(p["price"])) > 0.02:
                out[p["slug"]] = f"{p['slug']}: record ${p['price']}, cart charged ${t['subtotal']} on {t['date']}"
    return [out[k] for k in sorted(out)]


def cmd_lint(argv: list[str]) -> int:
    """After `pages`: build, then list every sentence on today's pages that contradicts today's records (wrong stock word,
    "pre-order" for a ships-in-N-weeks product, "sold out" for an Amazon listing other sellers still stock, a figure no
    record holds, a buy link standing where a product name should be, a price dated more than 14 days back). The
    12-03 fact check and the 12-04 blind audit found these left behind after the page step on most pages it touched.
    The agent fixes each flag in src/ (or confirms it), then runs `lint` again; `publish` builds once more."""
    d = Day()
    b = sh([sys.executable, "tools/repolock.py", "run", "storecheck-lint", "--", sys.executable, "src/build.py"], timeout=3600)
    if b.returncode != 0:
        log("lint: build failed: " + (b.stdout or b.stderr).strip()[-300:])
        return 1
    index = json.loads((ROOT / "growth" / "stock" / "page-index.json").read_text())
    pages = {x["page"].strip("/") for x in (d.state.get("pages") or {}).get("pages", [])}
    for slug in (d.state.get("changed") or {}):
        pages |= {x["page"].strip("/") for x in index.get("products", {}).get(slug, [])}
    if opt(argv, "--pages"):
        pages |= set(opt(argv, "--pages").split(","))
    sys.path.insert(0, str(ROOT / "tools" / "storecheck"))
    import claimlint
    res = claimlint.lint(sorted(pages), int(opt(argv, "--days") or 14))
    d.state["lint"] = {"pages": len(pages), "findings": res}
    d.save()
    kinds: dict[str, int] = {}
    for r in res:
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
        print(f"  {r['kind'].upper()} {r['page']} [{r['product']}] {r['record']}\n      {r['says'][:240]}")
    for g in cart_price_gaps(d.day):
        print("  CART PRICE " + g)
    log(f"lint: {len(res)} findings on {len(pages)} pages: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
    return 0


# ---------------------------------------------------------------- publish

def write_reports(d: Day, extra: dict) -> None:
    se = d.state.get("settle") or {"changes": [], "alt": {k: [] for k in ("added", "replaced", "removed", "none", "pending")}, "codes": {}}
    pg = d.state.get("pages") or {"pages": [], "failed": [], "carry": [], "deferred": 0}
    by = {p["slug"]: p for p in U.fresh_products()}
    index = json.loads((ROOT / "growth" / "stock" / "page-index.json").read_text())
    statuses = json.loads((d.stock_dir / "status.json").read_text()) if (d.stock_dir / "status.json").exists() else {}
    clicks = U.soldout_clicks([s for s, v in statuses.items() if v.get("status") == "sold"])
    d.stock_dir.mkdir(parents=True, exist_ok=True)
    U.write_report(d.stock_dir, d.day, by, se["changes"], se["alt"], pg, index, clicks, {"read": len(d.reads()), **extra})
    v = cart_view(d)
    head = (f"Store check {d.day}: {len(d.reads())} products read, {len(se['changes'])} record changes; cart checks {v['accepted']} accepted, "
            f"{v['refused']} refused, {v['unanswered']} unanswered; {len(d.state.get('retired', []))} codes retired; "
            f"{len(pg['pages'])} pages reread and edited, {len(pg.get('carry', []))} waiting")
    d.state["headline"] = head
    d.save()
    (d.dir / "REPORT.md").write_text(head + ".\n\n" + status_text(d) + f"\n\nRecord, alternative and page detail: growth/stock/{d.day}/CHANGES.md\n")


def cmd_publish(argv: list[str]) -> int:
    d = Day()
    push = "--no-push" not in argv
    # 12-31: this commit takes src, docs, worker/src and growth only. A tool fixed during the run and left uncommitted let
    # it commit and push, then stopped the rebase when main had moved ("You have unstaged changes").
    left = [x[3:] for x in sh(["git", "status", "--porcelain", "--untracked-files=no"]).stdout.splitlines()
            if not x[3:].startswith(("src/", "docs/", "worker/src/", "growth/stock/", "growth/codes/", "growth/storecheck/"))]
    if left and push:
        log("these edits are outside what publish commits; commit them on their own first, then publish: " + ", ".join(left[:12]))
        return 1
    # The committed map, not the file: `lint` has already rebuilt the file, so comparing with it found no change on
    # 12-07 and the Worker kept sending the day's moved links (QIDI Plus4, DDPAI) to their old pages.
    before = subprocess.run(["git", "show", "HEAD:worker/src/links-map.json"], cwd=ROOT, capture_output=True).stdout
    # every code named in typed page text carries its last cart-test pass date (Barry, 12-07; tools/storecheck/codedates.py)
    cd = sh([sys.executable, "tools/repolock.py", "run", "codedates", "--", sys.executable, "tools/storecheck/codedates.py"], timeout=600)
    log((cd.stdout.strip().splitlines() or ["codedates: no output"])[-1][:300] if cd.returncode == 0
        else "WARNING: codedates failed, typed code dates not refreshed:\n" + (cd.stdout + cd.stderr)[-800:])
    d.state["codedates"] = (cd.stdout.strip().splitlines() or [""])[-1][:300]
    b = sh([sys.executable, "tools/repolock.py", "run", "storecheck", "--", sys.executable, "src/build.py"], timeout=3600)
    if b.returncode != 0:
        log("build failed:\n" + (b.stdout + b.stderr)[-2000:])
        mark("end (exit 1)")
        return 1
    # src/facts.py: what this build queued for the next run's page step. The run's own changes were marked by `pages`,
    # so only changes made outside the run (hand edits, other sessions) should appear; many more means the marking
    # missed something (DLC-411, 12-04: a second settle had dropped 67 products from the page step).
    fl = next((x for x in b.stdout.splitlines() if x.startswith("facts:")), "facts: nothing queued")
    log(fl[:400])
    n_q = int(fl.split()[1]) if fl.split()[1].isdigit() else 0
    d.state["facts_build"] = {"line": fl[:400], "queued": n_q}
    if n_q > 25:
        log(f"WARNING: the publish build queued {n_q} products for a page reread that this run did not mark; check the "
            "settle and pages steps before the queue grows (growth/stock/pending-pages.json)")
    d.save()
    g = sh([sys.executable, "tools/docsguard.py"])
    if g.returncode != 0:
        log("docs guard refused: " + g.stdout[-500:])
        mark("end (exit 1)")
        return 1
    extra: dict = {}
    write_reports(d, extra)
    st = sh(["git", "status", "--porcelain", "--", "docs"]).stdout
    index_urls = C.indexnow_urls(st)
    paths = ["src", "docs", "worker/src", "growth/stock", "growth/codes", "growth/storecheck"]
    sh(["git", "add", *paths])
    msg = (f"store check: daily run {d.day}\n\n{d.state['headline']}.\n\nReport: growth/storecheck/{d.day}/REPORT.md\n\n"
           "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>")
    c = sh(["git", "commit", "-q", "-m", msg])
    log("commit: " + ((c.stdout + c.stderr).strip()[-300:] or "ok"))
    if c.returncode != 0 and sh(["git", "status", "--porcelain", "--", *paths]).stdout.strip():
        # DLC-515: a refused commit (the commit guard, a hook) used to be only logged; the run then pushed its older
        # commits and stamped itself published. A non-zero exit with a clean tree just means there was nothing to commit.
        log("the day's commit did not land and its changes are still in the tree, so nothing was pushed. Fix what the "
            "commit line above names (python3.12 tools/repolock.py status), then run publish again.")
        mark("end (exit 1)")
        return 1
    if not push:
        log("--no-push: stopping before push and deploy")
        return 0
    # DLC-515: the deploy is owed from before the push (a crash between the two used to leave nothing to retry), and a
    # push that does not happen withdraws it.
    import deploypending as DP
    map_changed = (ROOT / "worker" / "src" / "links-map.json").read_bytes() != before
    intent = map_changed and not DP.pending() and DP.intend("store check")
    if map_changed and not intent and not DP.pending():
        log("WARNING: could not write the Worker deploy marker; if this run stops after the push, deploy by hand")

    def not_pushed(why: str) -> int:
        if intent:
            DP.withdraw()
        log(why)
        mark("end (exit 1)")
        return 1
    p = sh(["git", "push", "-q", "origin", "HEAD:main"])
    for attempt in (1, 2):   # main moved during the run (page flow, another session): rebase, rebuild, push again
        if p.returncode == 0:
            break
        log(f"push rejected; rebasing onto main and rebuilding (try {attempt})")
        sh(["git", "fetch", "-q", "origin", "main"])
        rb = sh(["git", "rebase", "-q", "origin/main"])
        if rb.returncode != 0:
            built = ["docs", "worker/src", "growth/stock/page-index.json", "growth/stock/facts.json"]
            sh(["git", "checkout", "-q", "--theirs", "--", *built])   # facts.json: the rebuild below re-diffs main's changes
            sh(["git", "add", *built])
            rb = sh(["git", "-c", "core.editor=true", "rebase", "--continue"])
        if rb.returncode != 0:
            sh(["git", "rebase", "--abort"])
            return not_pushed("the rebase onto origin/main did not apply: " + (rb.stdout + rb.stderr)[-500:] + "\nThe commit is in this worktree; resolve by hand.")
        b2 = sh([sys.executable, "tools/repolock.py", "run", "storecheck", "--", sys.executable, "src/build.py"], timeout=3600)
        if b2.returncode != 0:
            return not_pushed("rebuild after the rebase failed:\n" + (b2.stdout + b2.stderr)[-1500:])
        rebuilt = ["docs", "worker/src", "growth/stock/page-index.json", "growth/stock/facts.json", "growth/stock/pending-pages.json"]
        if sh(["git", "status", "--porcelain", "--", *rebuilt]).stdout.strip():
            sh(["git", "add", *rebuilt])
            c2 = sh(["git", "commit", "-q", "-m", f"store check: rebuild after rebase {d.day}\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"])
            if c2.returncode != 0 and sh(["git", "status", "--porcelain", "--", *rebuilt]).stdout.strip():
                # 12-30 review: this commit's result was not checked, so a refused one let the push go out without the rebuilt docs
                return not_pushed("the rebuild commit after the rebase did not land, so nothing was pushed: " + (c2.stdout + c2.stderr).strip()[-300:])
        p = sh(["git", "push", "-q", "origin", "HEAD:main"])
    if p.returncode != 0:
        return not_pushed("push failed: " + p.stderr[-500:])
    log("pushed")
    # DLC-515: a failed deploy used to be only logged, and the next publish, its map unchanged, never retried it. Now it
    # is tried twice, a failure leaves a marker every publish (this one and the page flow's) retries, and the run exits 2.
    deploy_failed = ""
    if (ROOT / "worker" / "src" / "links-map.json").read_bytes() != before or DP.pending():
        tok = subprocess.run(["security", "find-generic-password", "-s", "cloudflare-workers-token", "-w"], capture_output=True, text=True).stdout.strip()
        ok, detail = DP.deploy("store check", timeout=600, env={**os.environ, "CLOUDFLARE_API_TOKEN": tok})
        log("worker deploy: " + ("ok" if ok else detail[-300:]))
        deploy_failed = "" if ok else detail[-300:]
    time.sleep(90)   # let GitHub Pages publish
    changed = d.state.get("changed") or {}
    by = {p["slug"]: p for p in U.fresh_products()}
    bad = U.check_links([s for s in changed if s in by and not by[s].get("track_only")   # rivals have no /go/ link
                         and not str(by[s].get("program", "")).startswith("amazon")])
    if bad:
        extra["link_failures"] = bad
        write_reports(d, extra)
        sh(["git", "add", "growth/stock", "growth/storecheck"])
        sh(["git", "commit", "-q", "-m", f"store check: /go/ link failures {d.day}\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"])
        sh(["git", "push", "-q", "origin", "HEAD:main"])
    if index_urls:
        r = sh([sys.executable, "tools/indexnow.py", *index_urls[:1000]])
        log("indexnow: " + (r.stdout or r.stderr).strip()[-200:])
    d.state["published"] = time.strftime("%Y-%m-%d %H:%M")
    if deploy_failed:
        d.state["worker_deploy"] = "failed, pending: " + deploy_failed
    d.save()
    if deploy_failed:
        log("the pages are live, but the Worker deploy failed twice, so new or moved /go/ links may open old pages until it "
            "lands. It is marked pending and every publish retries it; to retry now: python3.12 tools/deploypending.py retry")
        mark("end (exit 2)")
        return 2
    mark("end (exit 0)")
    log(f"done; {d.state['headline']}; /go/ failures: {len(bad)}; {U.llm.usage_line()}")
    return 0


def _harvest():
    spec = importlib.util.spec_from_file_location("seasonal_harvest", ROOT / "tools/seasonal/harvest.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def cmd_seasonal(argv: list[str]) -> int:
    """Seasonal harvest (Barry 12-16): reads only; the agent reviews, then seasonal-apply files the phases."""
    return _harvest().cmd_run(([] if "--no-awin" in argv else ["--awin"]) + [a for a in argv if a != "--no-awin"])


def cmd_seasonal_apply(argv: list[str]) -> int:
    return _harvest().cmd_apply(argv)


def cmd_note(argv: list[str]) -> int:
    """`note SLUG --saw "<what the store showed>" [--url U] [--for STEP]`: the agent's own look at a store, saved before it
    acts on it (flywheel recording, DLC-517). Until now such a visit survived only as the edit it led to."""
    if not argv or not opt(argv, "--saw"):
        raise SystemExit('usage: run.py note SLUG --saw "<what the store showed>" [--url URL] [--for STEP]')
    import rec
    ok = rec.rec("hand-visits", {"slug": argv[0], "saw": opt(argv, "--saw"), "url": opt(argv, "--url"), "for": opt(argv, "--for")})
    print("noted" if ok else "this run is not recording; nothing noted (carry on)")
    return 0


CMDS = {"note": cmd_note, "check": cmd_check, "seasonal": cmd_seasonal, "seasonal-apply": cmd_seasonal_apply, "status": cmd_status, "retry": cmd_retry, "retest": cmd_retest, "settle": cmd_settle,
        "retire": cmd_retire, "pages": cmd_pages, "lint": cmd_lint, "publish": cmd_publish}

if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in CMDS:
        print(__doc__)
        sys.exit(2)
    sys.exit(CMDS[sys.argv[1]](sys.argv[2:]))
