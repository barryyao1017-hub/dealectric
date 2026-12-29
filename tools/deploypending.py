#!/usr/bin/env python3.12
"""Deploy the edge Worker and remember a deploy that failed, so the next publish retries it (DLC-515, 2026-12-30).

The store check and the page flow each deployed the Worker only when their own publish changed the link map, and only
logged a failure. A failed deploy was then never retried: the next publish saw an unchanged map and skipped it, and the
site's new or moved /go/ links kept opening old pages. Now both call deploy() here:

    ok, detail = deploy("store check")      # worker/deploy.sh, a second try after a pause; on failure a marker is left
    pending()                               # the marker, or None: a publish deploys when its map changed OR this is set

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
    try:
        return json.loads(path().read_text())
    except (OSError, ValueError):
        return None


def _set(by: str, why: str) -> None:
    old = pending() or {}
    try:
        path().write_text(json.dumps({"since": old.get("since") or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                                      "by": by, "why": why[-400:], "tries": int(old.get("tries") or 0) + 1}) + "\n")
    except OSError:
        pass


def _clear() -> None:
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
    _set(by, detail)
    return False, detail


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    p = pending()
    if cmd == "status":
        print("no Worker deploy is pending" if not p else f"Worker deploy PENDING since {p['since']} (from the {p['by']}, {p['tries']} failed publish(es)): {p['why']}")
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
