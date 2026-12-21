"""Re-run the 66 November pinned app chats with the identical prompt.

Usage: python3.12 pin_rerun.py [outdir]   (default pinned-now; a re-test uses pinned-<YYYY-MM-DD>)
Then: python3.12 analyze.py [outdir]. This is the re-test of LEARNINGS.md L-15.
"""
import json, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "growth/evals"))
import ctxprobe as X, evallib as E
D = E.RUNS_DIR / "2026-12-21-index-shift"
X.OUT = D / (sys.argv[1] if len(sys.argv) > 1 else "pinned-now")
jobs = json.loads((D / "pinned-then.json").read_text())  # built 12-21 from the November pinned chats
X.OUT.mkdir(parents=True, exist_ok=True)
print(len(jobs), "prompts", flush=True)
for i, j in enumerate(jobs):
    tag = f"p{i:02d}"
    if (X.OUT / f"{tag}.json").exists(): continue
    rec = X.chat(j["prompt"], [], tag)
    print(i, rec.get("error"), rec.get("models"), flush=True)
    time.sleep(12)
