"""Replay the 10-30 queryreplay queries on the API now (same model, prompt, settings) for a before/after."""
import json, glob, sys, concurrent.futures as cf
from pathlib import Path
ROOT = Path.home() / "Desktop/dealectric"
sys.path.insert(0, str(ROOT / "growth/evals"))
import evallib as E, apiprobe as A, queryreplay as Q
OUT = E.RUNS_DIR / "2026-12-21-index-shift" / "api"
OUT.mkdir(parents=True, exist_ok=True)
old = [json.load(open(f)) for f in glob.glob(str(E.RUNS_DIR / "2026-10-30-queryreplay/*.json"))]
qs = sorted({r["app_query"] for r in old if r.get("status") == 200})
key = E.env_key("OPENAI_API_KEY")
def one(job):
    i, q, rep = job
    p = OUT / f"q{i:02d}--{rep}.json"
    if p.exists(): return None
    prompt = Q.PROMPT.format(q=q); started = E.now_iso()
    status, resp = A.post({"model": "gpt-6-luna", "input": prompt, "store": False, "max_tool_calls": 1,
                           "tools": [{"type": "web_search", "user_location": {"type": "approximate", "country": "US"}}],
                           "include": ["web_search_call.action.sources"]}, key)
    calls = [it for it in resp.get("output", []) if it.get("type") == "web_search_call"] if status == 200 else []
    acts = [(it.get("action") or {}) for it in calls]
    rec = {"query": q, "rep": rep, "status": status, "error": resp.get("error"), "api_queries": [a.get("query") for a in acts],
           "sources": [Q.norm(s.get("url")) for a in acts for s in a.get("sources") or []], "started_at": started}
    E.write_json(p, rec)
    E.footprint("openai-api", started, E.now_iso(), prompt=prompt, run_id=OUT.parent.name, prompt_id=p.stem, script="api_rerun.py",
                retrieved=[{"url": s} for s in rec["sources"]], error=str(resp.get("error")) if status != 200 else None)
    return rec
jobs = [(i, q, r) for i, q in enumerate(qs) for r in (1, 2, 3)]
with cf.ThreadPoolExecutor(3) as ex:
    for rec in ex.map(one, jobs):
        if rec: print(rec["rep"], rec["status"], len(rec["sources"]), rec["api_queries"] == [rec["query"]], str(rec["error"])[:80], flush=True)
