"""Re-run 40 December one-search app chats now, pinned to the same query (index-shift check, 12-21)."""
import json, glob, random, re, sys, time, collections
from pathlib import Path
ROOT = Path.home() / "Desktop/dealectric"
sys.path.insert(0, str(ROOT / "growth/evals"))
import ctxprobe as X, fastloop as F, evallib as E
OUTDIR = E.RUNS_DIR / "2026-12-21-index-shift"
X.OUT = OUTDIR / "app"
rows = []
for f in glob.glob(str(ROOT / "growth/focus/ab/pf-*/harvest.json")):
    try: h = json.load(open(f))
    except Exception: continue
    for c in h.get("chats", []):
        at = str(c.get("at", ""))[:10]
        if "2026-12-10" <= at <= "2026-12-16" and len(c.get("queries") or []) == 1 and len(c.get("results") or []) >= 8:
            rows.append({"dir": Path(f).parent.name, "at": at, "query": c["queries"][0], "results": c["results"]})
random.seed(1221)
by = collections.defaultdict(list)
for r in rows:
    by[re.sub(r"-\d{4}p\d+.*$", "", r["dir"]).split("-")[1]].append(r)
pick, keys = [], sorted(by)
while len(pick) < 40 and any(by.values()):
    for k in keys:
        if by[k] and len(pick) < 40:
            pick.append(by[k].pop(random.randrange(len(by[k]))))
OUTDIR.mkdir(parents=True, exist_ok=True)
(OUTDIR / "baseline.json").write_text(json.dumps(pick, indent=1))
for i, r in enumerate(pick):
    tag = f"q{i:02d}"
    if (X.OUT / f"{tag}.json").exists(): continue
    rec = X.chat(F.PINNED.format(q=r["query"]), [], tag)
    print(i, tag, rec.get("error"), rec.get("models"), flush=True)
    time.sleep(12)
