#!/usr/bin/env python3.12
"""Recording: a live routine saves what it saw before each decision, so a later rerun of the same run (the flywheel's
gray lane) can be fed exactly that (Barry 2026-12-30, DLC-517; cards in the flywheel plan folder).

A run records only when its checkout carries the marker `.dlx-record` (git-ignored), which `start` writes. Every routine
runs in its own worktree, so the marker scopes recording to that one run. With no marker every hook in the code base is
a no-op: the hooks test for the marker before they even load this file.

    python3.12 tools/recorder.py start <routine> [--run ID]   # in the run's worktree: open a run folder, write the marker
    python3.12 tools/recorder.py note <kind> key=value ...    # one observation made by hand (the routine's agent)
    python3.12 tools/recorder.py end                           # close the run: hashes of everything saved
    python3.12 tools/recorder.py status

Recordings are PRIVATE: they hold mail, order ids and feedback text. They live outside the repo and every worktree, in
~/.config/dealectric-recordings/<routine>/<run>/ (mode 700), are kept KEEP_DAYS days and are never committed. A file
named OFF in that root switches all recording off, whatever a routine's prompt says.

From code (all of it safe to call at any time; nothing here raises, a recording must never break a run):
    record(kind, row)             # one JSON line appended to <kind>.jsonl, stamped with the time
    record(kind, obj, name="x")   # one whole object as <kind>/x.json (chats, mail)
    copy(path, kind)              # a gzipped copy of a file as it stands now, numbered so nothing is overwritten
    snapshot(stage, paths)        # hashes, sizes and line counts of a stage's inputs, plus copies of the ones passed in `keep`
"""
from __future__ import annotations

import datetime as dt
import fcntl
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = ROOT / ".dlx-record"
STORE = Path(os.environ.get("DLX_RECORD_ROOT") or Path.home() / ".config" / "dealectric-recordings")
KEEP_DAYS = 14


def _now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def folder() -> Path | None:
    """This run's folder, or None when this checkout is not recording."""
    try:
        if (STORE / "OFF").exists():
            return None
        p = Path(json.loads(MARK.read_text())["dir"])
        return p if p.is_dir() else None
    except (OSError, ValueError, KeyError, TypeError):
        return None


def _miss(what: str, e: Exception) -> None:
    """A save that failed: say so on stderr and in the run folder, and carry on."""
    try:
        print(f"recorder: could not save {what}: {type(e).__name__}: {str(e)[:200]}", file=sys.stderr, flush=True)
        d = folder()
        if d:
            with (d / "MISSES.txt").open("a") as f:
                f.write(f"{_now()} {what}: {type(e).__name__}: {str(e)[:300]}\n")
    except Exception:  # noqa: BLE001
        pass


def _safe(name: str) -> str:
    return "".join(c if c.isalnum() or c in "-_." else "_" for c in str(name))[:120] or "x"


def record(kind: str, row, name: str | None = None) -> bool:
    d = folder()
    if not d:
        return False
    try:
        if name is not None:
            sub = d / _safe(kind)
            sub.mkdir(exist_ok=True)
            p, n = sub / f"{_safe(name)}.json", 1
            while p.exists():   # never overwrite: a second save of the same name is a second observation
                n += 1
                p = sub / f"{_safe(name)}.{n}.json"
            p.write_text(json.dumps({"at": _now(), "data": row}, ensure_ascii=False, default=str))
            return True
        line = json.dumps({"at": _now(), **(row if isinstance(row, dict) else {"data": row})}, ensure_ascii=False, default=str) + "\n"
        with (d / f"{_safe(kind)}.jsonl").open("a") as f:
            fcntl.flock(f, fcntl.LOCK_EX)   # threads and worker processes of one run write here at once
            f.write(line)
        return True
    except Exception as e:  # noqa: BLE001
        _miss(kind, e)
        return False


def _sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def copy(path, kind: str = "files") -> str | None:
    d = folder()
    if not d:
        return None
    try:
        src = Path(path)
        if not src.is_file():
            return None
        sub = d / _safe(kind)
        sub.mkdir(exist_ok=True)
        n = 1
        while (sub / f"{_safe(src.name)}.{n}.gz").exists():
            n += 1
        dest = sub / f"{_safe(src.name)}.{n}.gz"
        with src.open("rb") as a, gzip.open(dest, "wb", compresslevel=6) as b:
            shutil.copyfileobj(a, b)
        return dest.name
    except Exception as e:  # noqa: BLE001
        _miss(f"copy of {path}", e)
        return None


def _commit() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, timeout=20).stdout.strip()
    except Exception:  # noqa: BLE001
        return ""


def snapshot(stage: str, paths, keep=()) -> bool:
    """What a stage is about to decide on: for each input its hash, size and line count; a full copy of the ones in
    `keep` (files a later stage overwrites). Append-only files need no copy: their line count dates the state."""
    d = folder()
    if not d:
        return False
    try:
        files = {}
        for p in dict.fromkeys([*map(str, paths), *map(str, keep)]):
            q = Path(p) if Path(p).is_absolute() else ROOT / p
            if q.is_file():
                files[p] = {"sha256": _sha(q), "bytes": q.stat().st_size,
                            "lines": sum(1 for _ in q.open("rb")) if q.suffix in (".jsonl", ".py", ".json", ".md") else None}
            else:
                files[p] = None
        copies = {str(p): copy(Path(p) if Path(p).is_absolute() else ROOT / p, f"snap-{stage}") for p in keep}
        return record("snapshots", {"stage": stage, "commit": _commit(), "files": files, "copies": copies})
    except Exception as e:  # noqa: BLE001
        _miss(f"snapshot {stage}", e)
        return False


# ---------------------------------------------------------------- command line

def _prune(routine_dir: Path) -> int:
    n, cut = 0, dt.datetime.now() - dt.timedelta(days=KEEP_DAYS)
    for p in routine_dir.iterdir() if routine_dir.is_dir() else []:
        try:
            if p.is_dir() and dt.datetime.fromtimestamp(p.stat().st_mtime) < cut:
                shutil.rmtree(p)
                n += 1
        except OSError:
            pass
    return n


def start(routine: str, run: str | None = None) -> int:
    if (STORE / "OFF").exists():
        print(f"recording is switched off ({STORE / 'OFF'} exists); nothing is recorded")
        return 0
    if run is None:   # a worktree reused after an interruption keeps recording into the run it began
        try:
            old = json.loads(MARK.read_text())
            if old.get("routine") == routine and Path(old["dir"]).is_dir():
                print(f"already recording {routine} run {old['run']} to {old['dir']} (carried on)")
                return 0
        except (OSError, ValueError, KeyError, TypeError):
            pass
    run = _safe(run or dt.datetime.now().strftime("%Y-%m-%d-%H%M%S"))
    d = STORE / _safe(routine) / run
    d.mkdir(parents=True, exist_ok=True)
    for p in (STORE, STORE / _safe(routine), d):
        os.chmod(p, 0o700)
    pruned = _prune(STORE / _safe(routine))
    if not (d / "manifest.json").exists():
        (d / "manifest.json").write_text(json.dumps({"routine": routine, "run": run, "started": _now(), "commit": _commit(),
                                                     "checkout": str(ROOT), "host_clock": dt.datetime.now().astimezone().isoformat(timespec="seconds")},
                                                    indent=1) + "\n")
    MARK.write_text(json.dumps({"routine": routine, "run": run, "dir": str(d)}) + "\n")
    print(f"recording {routine} run {run} to {d} (private, kept {KEEP_DAYS} days{f'; {pruned} old run(s) deleted' if pruned else ''})")
    return 0


def end() -> int:
    d = folder()
    if not d:
        print("this checkout is not recording")
        return 0
    try:
        m = json.loads((d / "manifest.json").read_text())
        m["ended"] = _now()
        m["files"] = {str(p.relative_to(d)): {"sha256": _sha(p), "bytes": p.stat().st_size}
                      for p in sorted(d.rglob("*")) if p.is_file() and p.name != "manifest.json"}
        (d / "manifest.json").write_text(json.dumps(m, indent=1) + "\n")
        total = sum(v["bytes"] for v in m["files"].values())
        print(f"recording closed: {len(m['files'])} files, {total / 1e6:.1f} MB in {d}"
              + ("; some saves FAILED, see MISSES.txt there" if (d / "MISSES.txt").exists() else ""))
    except Exception as e:  # noqa: BLE001
        _miss("the closing manifest", e)
    return 0


def main(argv: list[str]) -> int:
    cmd = argv[0] if argv else "status"
    if cmd == "start" and len(argv) >= 2:
        return start(argv[1], argv[argv.index("--run") + 1] if "--run" in argv else None)
    if cmd == "end":
        return end()
    if cmd == "note" and len(argv) >= 2:
        row = {}
        for a in argv[2:]:
            k, _, v = a.partition("=")
            row[k] = v
        ok = record(argv[1], row)
        print("noted" if ok else "not recording here; nothing noted")
        return 0
    if cmd == "status":
        d = folder()
        print(f"recording to {d}" if d else ("recording is switched off for every routine" if (STORE / "OFF").exists() else "this checkout is not recording"))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
