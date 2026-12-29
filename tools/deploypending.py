#!/usr/bin/env python3.12
"""Deploy the edge Worker and remember a deploy that failed, so the next publish retries it (DLC-515, 2026-12-30).

The store check and the page flow each deployed the Worker only when their own publish changed the link map, and only
logged a failure. A failed deploy was then never retried: the next publish saw an unchanged map and skipped it, and the
site's new or moved /go/ links kept opening old pages. Now both call deploy() here:

    intend("store check")                   # before a push that changes the link map: the deploy is owed from now
    ok, detail = deploy("store check")      # worker/deploy.sh, a second try after a pause; on failure the marker stays
    pending()                               # the marker, or None: a publish deploys when its map changed OR this is set
    withdraw()                              # the announced push did not happen

The marker lives in the shared git directory, so every worktree of this checkout sees the same one.

    python3.12 tools/deploypending.py status
    python3.12 tools/deploypending.py retry     # deploy now if one is pending (from a checkout that is level with main)
"""
from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def path() -> Path:
    r = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=ROOT, capture_output=True, text=True)
    d = Path(r.stdout.strip()) if r.returncode == 0 and r.stdout.strip() else ROOT / ".git"
    return (d if d.is_absolute() else ROOT / d) / "dealectric-deploy-pending.json"


def pending() -> dict | None:
    """The marker, None when there is none. A marker that cannot be read counts as a deploy owed: never as nothing."""
    p = path()
    if not p.exists():
        return None
    try:
        d = json.loads(p.read_text())
        return d if isinstance(d, dict) else {"by": "unknown", "why": "the marker file is not a record; treated as owed"}
    except (OSError, ValueError) as e:
        return {"by": "unknown", "why": f"the marker file is unreadable ({e}); treated as owed"}


def _head() -> str:
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()


def _set(by: str, why: str, tried: bool = True) -> bool:
    old = pending() or {}
    try:
        path().write_text(json.dumps({"since": old.get("since") or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                      "by": by, "why": why[-400:], "rev": _head(),
                                      "tries": int(old.get("tries") or 0) + (1 if tried else 0)}) + "\n")
        return True
    except OSError:
        return False


def intend(by: str) -> bool:
    """Before a push that changes the link map: the deploy is owed from now, so a crash between the push and the deploy
    still leaves it owed. False when the marker could not be written (say so in the log)."""
    return _set(by, "owed since before the push that changes the link map; not yet confirmed deployed", tried=False)


def withdraw() -> None:
    """The push that intend() announced did not happen: nothing new reached main, so nothing is owed for it."""
    try:
        path().unlink()
    except OSError:
        pass


def _is_ancestor(rev: str, of: str) -> bool:
    return subprocess.run(["git", "merge-base", "--is-ancestor", rev, of], cwd=ROOT, capture_output=True).returncode == 0


def _newer_release(rev: str | None, head: str = "HEAD") -> bool:
    """True when the marker's commit is on main but not in this checkout: someone pushed a release this deploy did not
    carry. A commit that is not on main at all (rebased away, never pushed) does not count."""
    return bool(rev) and _is_ancestor(rev, "origin/main") and not _is_ancestor(rev, head)


def _clear() -> None:
    """After a deploy from this checkout: clear the marker unless it names a commit this checkout does not hold (another
    publish pushed a newer map meanwhile; its deploy is still owed)."""
    if _newer_release((pending() or {}).get("rev")):
        return
    try:
        path().unlink()
    except OSError:
        pass


def deploy(by: str, timeout: int = 900, env: dict | None = None, tries: int = 2, wait: int = 30) -> tuple[bool, str]:
    """Run worker/deploy.sh from this checkout. True when the Worker is deployed; else the marker is set."""
    detail = ""
    for i in range(tries):
        if i:
            time.sleep(wait)
        try:
            r = subprocess.run(["bash", "worker/deploy.sh"], cwd=ROOT, capture_output=True, text=True, timeout=timeout, env=env)
            rc, detail = r.returncode, (r.stdout + r.stderr).strip()[-400:]
        except subprocess.TimeoutExpired:
            rc, detail = 124, f"timed out after {timeout} s"
        if rc == 0:
            _clear()
            return True, "ok"
        if rc == 3:   # deploy.sh refused a checkout that is behind main: a second try cannot change that
            break
    if not _set(by, detail):
        detail += " (and the pending marker could not be written: retry by hand, python3.12 tools/deploypending.py retry)"
    return False, detail


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    p = pending()
    if cmd == "status":
        print("no Worker deploy is pending" if not p else f"Worker deploy PENDING since {p.get('since') or '?'} (from the {p.get('by')}, "
              f"{p.get('tries') or 0} failed tries): {p.get('why')}")
        return 0
    if cmd == "retry":
        if not p:
            print("no Worker deploy is pending")
            return 0
        ok, detail = deploy("retry")
        print("deployed" if ok else f"deploy failed again: {detail}")
        return 0 if ok else 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
