#!/usr/bin/env python3
"""Claude Code PreToolUse hook (registered in .claude/settings.json, Barry 2026-12-08): the first time a session edits
src/gaps.py or src/compare.py, point it at the checklist (growth/pages/CHECKLIST.md), the one written source of the page
conventions. It catches sessions that write a page without loading the hand-written-pages or page-flow skill.

It fires on Edit / Write / MultiEdit of either file, and on a Bash command that names one and writes to it (sed -i, a
redirect, a script that opens it for writing, git apply). It never blocks: it adds a few lines to the session's context
and lets the edit run. Once per session (again after 2 h, when the first reminder may have been compacted away).
Standard library only, no network, always exits 0; anything unexpected prints nothing.
"""
import json
import re
import sys
import tempfile
import time
from pathlib import Path

PAGE_FILE = re.compile(r"(?:^|/)src/(gaps|compare)\.py$")
NAMED = re.compile(r"\bsrc/(gaps|compare)\.py\b")
# a Bash command that changes the file, not one that reads it
WRITES = re.compile(r"sed\s+(-\w+\s+)*-i|perl\s+(-\w+\s+)*-\w*i|>>?\s*\S*src/(?:gaps|compare)\.py|\btee\b|write_text|"
                    r"open\([^)]*,\s*['\"][wa+]|git\s+apply|\bpatch\b|fileinput")
CHECKLIST = "growth/pages/CHECKLIST.md"
AGAIN_AFTER = 2 * 3600

MESSAGE = (
    "Page conventions (project hook): {file} holds the site's pages. Every page, however it is built, follows the "
    "checklist, growth/pages/CHECKLIST.md, the only written source of the page conventions. If this session has not "
    "read it yet, read it now, before writing or changing a page entry (the hand-written-pages skill walks through "
    "it). The build refuses some breaches; the rest go stale unseen in the daily store check. A change that sets a "
    "new convention is not done until the checklist carries it, the build checks it where it can, existing pages "
    "meet it, and every skill or prompt that mentions it points to the checklist instead of restating it."
)


def repo_root(start: Path) -> Path | None:
    """The checkout (main or a worktree) that holds the checklist, walking up from a path."""
    for d in [start, *start.parents]:
        if (d / CHECKLIST).is_file() and (d / "src" / "gaps.py").is_file():
            return d
    return None


def target(event: dict) -> str | None:
    """'src/gaps.py' or 'src/compare.py' when this tool call edits one, else None."""
    tool, inp = event.get("tool_name") or "", event.get("tool_input") or {}
    if tool in ("Edit", "Write", "MultiEdit"):
        m = PAGE_FILE.search(str(inp.get("file_path") or ""))
        return f"src/{m.group(1)}.py" if m else None
    if tool == "Bash":
        cmd = str(inp.get("command") or "")
        m = NAMED.search(cmd)
        return f"src/{m.group(1)}.py" if m and WRITES.search(cmd) else None
    return None


def seen(session: str) -> bool:
    """True when this session got the reminder in the last two hours; records this one otherwise."""
    if not session:
        return False
    d = Path(tempfile.gettempdir()) / "dealectric-checklist-hook"
    mark = d / re.sub(r"[^\w.-]", "_", session)[:120]
    try:
        if mark.exists() and time.time() - mark.stat().st_mtime < AGAIN_AFTER:
            return True
        d.mkdir(parents=True, exist_ok=True)
        mark.touch()
    except OSError:
        pass
    return False


def main() -> None:
    event = json.load(sys.stdin)
    which = target(event)
    if not which:
        return
    inp = event.get("tool_input") or {}
    start = Path(str(inp.get("file_path") or event.get("cwd") or ".")).expanduser()
    if not start.is_absolute():
        start = Path(str(event.get("cwd") or ".")) / start
    if repo_root(start if start.is_dir() else start.parent) is None and repo_root(Path(str(event.get("cwd") or "."))) is None:
        return
    if seen(str(event.get("session_id") or "")):
        return
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": MESSAGE.format(file=which)}}))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
