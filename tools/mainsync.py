#!/usr/bin/env python3.12
"""Keep the main checkout (~/Desktop/dealectric) on GitHub's main, without losing uncommitted edits (DLC-489, Barry 2026-12-29).

    python3.12 tools/mainsync.py              # update the main checkout; exit 0 when it is current
    python3.12 tools/mainsync.py --check      # change nothing: say how far behind it is
    python3.12 tools/mainsync.py --install    # (re)install the launchd job that runs this daily at 04:40

Why: the routines work in worktrees and push, so the main checkout only moves when someone pulls in it, and `git pull`
refuses while a locally edited file also changed on GitHub. It stood still from 12-17 to 12-29 (762 commits) that way, and
new sessions read old instructions.

How: fast-forward only. A local edit to a file main did not touch stays as it is. When main changed the same file, the edit
is merged into main's version (git merge-file; chatgpt-reads.jsonl by day, because a day's rows must not appear twice).
Everything is worked out before anything is written: one conflict, a local commit or another branch, and the checkout is
left exactly as it was, with a Mac notification. Files it rewrites are first copied to ~/.claude/backups/dealectric-mainsync/.
The daily update flags a checkout more than 30 hours behind (behind_flag), which also catches this job not running.
"""
from __future__ import annotations

import argparse
import json
import os
import plistlib
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
LABEL = "com.jiayiyao.dealectric.mainsync"
LOGS = Path.home() / "Library/Logs/claude-automations"
BACKUPS = Path.home() / ".claude/backups/dealectric-mainsync"
DAY_LOGS = {"growth/focus/crawls/chatgpt-reads.jsonl"}   # one day's rows are written once, whole
UPSTREAM = "origin/main"
LATE_H = 30


class Stop(RuntimeError):
    """The checkout cannot be updated safely; nothing was changed."""


def git(root: Path, *a: str, ok: bool = True) -> bytes:
    r = subprocess.run(["git", *a], cwd=root, capture_output=True)
    if ok and r.returncode:
        raise Stop(f"git {a[0]} failed: {r.stderr.decode(errors='replace').strip()[-300:]}")
    return r.stdout


def main_root(start: Path = HERE) -> Path:
    first = git(start, "worktree", "list", "--porcelain").decode().splitlines()[0]
    return Path(first.removeprefix("worktree "))


def names(raw: bytes) -> set[str]:
    return {x.decode() for x in raw.split(b"\0") if x}


def blob(root: Path, rev: str, f: str) -> bytes | None:
    r = subprocess.run(["git", "show", f"{rev}:{f}"], cwd=root, capture_output=True)
    return r.stdout if r.returncode == 0 else None


def merge(f: str, base: bytes | None, ours: bytes | None, theirs: bytes | None) -> bytes | None:
    """The local edit on top of main's version; None = the file is gone on both sides. Raises Stop on a conflict."""
    if ours == theirs or ours == base:
        return theirs
    if ours is None or theirs is None:
        raise Stop(f"{f}: deleted on one side and edited on the other")
    if f in DAY_LOGS:
        rows = [x for x in theirs.splitlines() if x.strip()]
        days = {json.loads(x)["day"] for x in rows}
        extra = [x for x in ours.splitlines() if x.strip() and json.loads(x)["day"] not in days]
        return b"\n".join(sorted(rows + extra, key=lambda x: json.loads(x)["day"])) + b"\n" if extra else theirs
    with tempfile.TemporaryDirectory() as t:
        for n, data in (("ours", ours), ("base", base or b""), ("theirs", theirs)):
            Path(t, n).write_bytes(data)
        r = subprocess.run(["git", "merge-file", "-p", "ours", "base", "theirs"], cwd=t, capture_output=True)
    if r.returncode:
        raise Stop(f"{f}: the local edit and main's change touch the same lines")
    return r.stdout


def write(root: Path, f: str, data: bytes | None) -> None:
    p = root / f
    if data is None:
        p.unlink(missing_ok=True)
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    mode = p.stat().st_mode if p.exists() else None
    tmp = p.with_name(p.name + ".mainsync")
    tmp.write_bytes(data)
    if mode is not None:
        os.chmod(tmp, mode)
    os.replace(tmp, p)


def behind(root: Path) -> int:
    return int(git(root, "rev-list", "--count", f"HEAD..{UPSTREAM}"))


def update(root: Path) -> str:
    branch = git(root, "branch", "--show-current").decode().strip()
    if branch != "main":
        raise Stop(f"it is on {branch or 'no branch'}, not main")
    gd = Path(git(root, "rev-parse", "--absolute-git-dir").decode().strip())
    if any((gd / x).exists() for x in ("MERGE_HEAD", "rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD")):
        raise Stop("a merge or rebase is in progress")
    ahead = int(git(root, "rev-list", "--count", f"{UPSTREAM}..HEAD"))
    if ahead:
        raise Stop(f"it has {ahead} commit(s) that are not on GitHub")
    n = behind(root)
    if not n:
        return "already current"
    both = sorted(names(git(root, "diff", "--name-only", "--no-renames", "-z", "HEAD"))
                  & names(git(root, "diff", "--name-only", "--no-renames", "-z", "HEAD", UPSTREAM)))
    ours = {f: (root / f).read_bytes() if (root / f).exists() else None for f in both}
    merged = {f: merge(f, blob(root, "HEAD", f), ours[f], blob(root, UPSTREAM, f)) for f in both}
    if both:
        keep = BACKUPS / time.strftime("%Y%m%d-%H%M%S")
        for f, data in ours.items():
            if data is not None:
                (keep / f).parent.mkdir(parents=True, exist_ok=True)
                (keep / f).write_bytes(data)
        for old in sorted(BACKUPS.iterdir())[:-14]:
            shutil.rmtree(old, ignore_errors=True)
    done = False
    try:
        if both:
            in_head = [f for f in both if blob(root, "HEAD", f) is not None]
            new = [f for f in both if f not in in_head]   # added here (staged) and on main
            if in_head:
                git(root, "checkout", "-q", "HEAD", "--", *in_head)
            if new:
                git(root, "rm", "-q", "-f", "--", *new)
        git(root, "merge", "-q", "--ff-only", UPSTREAM)
        done = True
    finally:
        for f in both:
            write(root, f, merged[f] if done else ours[f])
    return f"updated by {n} commits" + (f"; local edits merged into {', '.join(both)}" if both else "")


def fetch(root: Path) -> None:
    for i in range(6):   # the Mac may just have woken up, with no network yet
        r = subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=root, capture_output=True, timeout=600)
        if r.returncode == 0:
            return
        time.sleep(20 * (i + 1))
    raise Stop("GitHub did not answer: " + r.stderr.decode(errors="replace").strip()[-200:])


def behind_flag(start: Path = HERE) -> str | None:
    """For the daily update: the main checkout has missed a commit for more than LATE_H hours."""
    root = main_root(start)
    times = git(root, "log", "--format=%ct", f"HEAD..{UPSTREAM}").split()
    late = (time.time() - min(map(int, times))) / 3600 if times else 0
    if late <= LATE_H:
        return None
    return (f"MAIN FOLDER BEHIND: ~/Desktop/dealectric misses {len(times)} commits, the oldest {late:.0f} h old, so new sessions "
            f"read old instructions; run python3.12 tools/mainsync.py there (log {LOGS}/dealectric-mainsync.log)")


def notify(text: str) -> None:
    subprocess.run(["osascript", "-e", "on run a", "-e", 'display notification (item 1 of a) with title "Dealectric: main folder not updated"',
                    "-e", "end run", text[:220]], capture_output=True)


def install(root: Path) -> None:
    p = Path.home() / f"Library/LaunchAgents/{LABEL}.plist"
    log = str(LOGS / "dealectric-mainsync.log")
    p.write_bytes(plistlib.dumps({
        "Label": LABEL,
        "ProgramArguments": [sys.executable, str(root / "tools/mainsync.py")],
        "StartCalendarInterval": {"Hour": 4, "Minute": 40},
        "EnvironmentVariables": {"PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"},
        "StandardOutPath": log, "StandardErrorPath": log}))
    dom = f"gui/{os.getuid()}"
    subprocess.run(["launchctl", "bootout", f"{dom}/{LABEL}"], capture_output=True)
    subprocess.run(["launchctl", "bootstrap", dom, str(p)], check=True)
    print(f"installed {p}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--install", action="store_true")
    a = ap.parse_args()
    root = main_root()
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    if a.install:
        install(root)
        return 0
    try:
        fetch(root)
        if a.check:
            print(f"{root}: {behind(root)} commits behind")
            return 0
        import repolock
        repolock.ROOT = root   # the lock of the checkout being updated, also when run from a worktree
        with repolock.hold("mainsync", wait=1800):
            print(f"[{stamp}] {update(root)}", flush=True)
        return 0
    except Exception as e:  # noqa: BLE001  whatever stopped it, say so: a silent failure is how it got 762 behind
        print(f"[{stamp}] NOT UPDATED: {type(e).__name__}: {e}", flush=True)
        if not a.check:
            notify(str(e))
        return 1


if __name__ == "__main__":
    sys.exit(main())
