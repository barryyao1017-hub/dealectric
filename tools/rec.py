"""The hook the routines' scripts call to record what they saw (flywheel recording, tools/recorder.py, DLC-517).

    import rec
    rec.rec("sweep", row)                      # one line in the run's private recording
    rec.snap("settle", paths, keep=[...])      # what a stage starts from: hashes, and copies of the files in `keep`

Every call is a no-op unless this checkout carries the .dlx-record marker that a recording run writes, and none can
raise: recording must never break a run. The recorder itself is loaded only when the marker is there."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = ROOT / ".dlx-record"


def _recorder():
    if not MARK.exists():
        return None
    m = sys.modules.get("dlx_recorder")
    if m is None:
        import importlib.util
        sp = importlib.util.spec_from_file_location("dlx_recorder", ROOT / "tools" / "recorder.py")
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        sys.modules["dlx_recorder"] = m
    return m


def on() -> bool:
    try:
        m = _recorder()
        return bool(m and m.folder())
    except Exception:  # noqa: BLE001
        return False


def rec(kind: str, row, name: str | None = None) -> bool:
    try:
        m = _recorder()
        return bool(m and m.record(kind, row, name))
    except Exception:  # noqa: BLE001
        return False


def snap(stage: str, paths, keep=()) -> bool:
    try:
        m = _recorder()
        return bool(m and m.snapshot(stage, paths, keep))
    except Exception:  # noqa: BLE001
        return False


def copy(path, kind: str = "files"):
    try:
        m = _recorder()
        return m.copy(path, kind) if m else None
    except Exception:  # noqa: BLE001
        return None
