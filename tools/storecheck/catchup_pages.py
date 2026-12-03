#!/usr/bin/env python3.12
"""One-off catch-up of the page reread queue (growth/stock/pending-pages.json) in batches (2026-12-01, Barry: reread all).
Usage: python3.12 tools/storecheck/catchup_pages.py [batch=100]
Edits src/ in place and rewrites pending-pages.json after every batch; it does not build or publish. A page that fails
is kept in the queue (tries + 1) and not asked again in this run."""
import importlib.util, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "tools"))
spec = importlib.util.spec_from_file_location("upkeep_run", ROOT / "tools/upkeep/run.py")
U = importlib.util.module_from_spec(spec); spec.loader.exec_module(U)
batch = int(sys.argv[1]) if len(sys.argv) > 1 else 100
index = json.loads((ROOT / "growth/stock/page-index.json").read_text())
cf = ROOT / "growth/stock/pending-pages.json"
key = lambda c: (c["source"], c["entry"], c["page"])
parked = []      # failed this run: stay in the queue, not retried now
edited = failed = 0
while True:
    queue = json.loads(cf.read_text())
    pk = {key(c) for c in parked}
    todo = [c for c in queue if key(c) not in pk]
    if not todo:
        break
    pg = U.G.run({}, index, carry=todo, max_pages=batch)
    edited += len(pg["pages"]); failed += len(pg["failed"])
    failed_keys = {(f["source"], f["page"]) for f in pg["failed"]}
    new_parked = [c for c in pg["carry"] if (c["source"], c["page"]) in failed_keys]
    waiting = [c for c in pg["carry"] if (c["source"], c["page"]) not in failed_keys]
    parked = [c for c in parked if key(c) not in {key(x) for x in new_parked}] + new_parked
    cf.write_text(json.dumps(waiting + parked, indent=1, ensure_ascii=False) + "\n")
    print(f"batch: {len(pg['pages'])} edited, {len(pg['failed'])} failed, {len(waiting)} still waiting", flush=True)
    for x in pg["failed"]:
        print(f"  FAILED {x['page']}: {x['why']}", flush=True)
    if not waiting:
        break
print(f"catch-up done: {edited} pages edited, {failed} failed, {len(json.loads(cf.read_text()))} left in the queue", flush=True)
