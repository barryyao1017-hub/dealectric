import json, glob, sys, collections, statistics as st
from pathlib import Path
from urllib.parse import urlparse
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "growth/evals")); import cardprobe as CP
D = Path(__file__).resolve().parent
NOW = sys.argv[1] if len(sys.argv) > 1 else "pinned-now"  # a re-test passes pinned-<date>
C = json.loads((D / "domain-class.json").read_text())
KINDS = ["independent", "major_pub", "maker", "retailer", "community", "reference", "other"]
def dom(u):
    u = u if "://" in u else "https://" + u
    d = urlparse(u).netloc.lower(); return d[4:] if d.startswith("www.") else d
def mix(lists):
    """lists: {query: [list of domains per chat]} -> share by kind (over slots), plus per-query independent share"""
    tot = collections.Counter(); perq = {}
    for q, chats in lists.items():
        qs = []
        for ds in chats:
            ds = [d for d in ds if d and d != "dealectric.com"]
            if not ds: continue
            k = collections.Counter(C.get(d, "other") for d in ds); tot.update(k)
            qs.append({x: k[x] / len(ds) for x in KINDS} | {"dpd": len(ds) / len(set(ds)), "n": len(ds), "ours": 0})
        if qs: perq[q] = {x: st.mean(s[x] for s in qs) for x in KINDS + ["dpd", "n"]}
    n = sum(tot.values())
    return {x: tot[x] / n for x in KINDS}, perq
def show(name, a, b, la, lb):
    (ma, pa), (mb, pb) = a, b
    common = sorted(set(pa) & set(pb))
    print(f"\n== {name}: {len(common)} queries ==")
    print(f"{'kind':12} {la:>10} {lb:>10}   queries where share went up/down")
    for x in KINDS + ["dpd", "n"]:
        up = sum(pb[q][x] > pa[q][x] + 1e-9 for q in common); dn = sum(pb[q][x] < pa[q][x] - 1e-9 for q in common)
        va = st.mean(pa[q][x] for q in common); vb = st.mean(pb[q][x] for q in common)
        fmt = (lambda v: f"{v:10.0%}") if x in KINDS else (lambda v: f"{v:10.2f}")
        print(f"{x:12} {fmt(va)} {fmt(vb)}   {up:>3} up / {dn:>3} down")
# API: 10-30 vs now, same 30 queries, same model and prompt
old = collections.defaultdict(list); new = collections.defaultdict(list)
for f in glob.glob(str(ROOT / "growth/evals/runs/2026-10-30-queryreplay/*.json")):
    r = json.load(open(f))
    if r.get("status") == 200 and r.get("api_queries") == [r["app_query"]]: old[r["app_query"]].append([dom(s) for s in r["sources"]])
for f in glob.glob(str(D / "api/*.json")):
    r = json.load(open(f))
    if r.get("status") == 200 and r.get("api_queries") == [r["query"]]: new[r["query"]].append([dom(s) for s in r["sources"]])
show("API (Responses web_search, gpt-6-luna), same queries", mix(old), mix(new), "Oct 30", "Dec 21")
# App: Dec 10-16 harvest vs pinned now
base = json.loads((D / "baseline.json").read_text())
bo = {r["query"]: [[dom(x["url"]) for x in r["results"] if x.get("url")]] for r in base}
ours_then = {r["query"]: any(dom(x["url"]) == "dealectric.com" for x in r["results"] if x.get("url")) for r in base}
bn = {}; ours_now = {}; skipped = 0
for f in sorted(glob.glob(str(D / "app/*.json"))):
    rec = json.load(open(f)); x = CP.decompose(rec.get("sse") or [])
    q = base[int(Path(f).stem[1:])]["query"]
    if x["queries"] != [q]: skipped += 1; continue
    ds = [dom(r["url"]) for r in x["results"] if r.get("url") and r.get("type") in ("search", None)]
    bn[q] = [ds]; ours_now[q] = "dealectric.com" in ds
if bn:
    show(f"ChatGPT app, pinned same query (skipped {skipped} that searched differently)", mix(bo), mix(bn), "Dec 10-16", "Dec 21")
    common = [q for q in bn if q in bo]
    print(f"dealectric.com in results: then {sum(ours_then[q] for q in common)}/{len(common)}, now {sum(ours_now[q] for q in common)}/{len(common)}")
# Pinned vs pinned: November chats vs the same prompt now
pt = D / "pinned-then.json"
if pt.exists():
    jobs = json.loads(pt.read_text()); po, pn, oth, onw = {}, {}, {}, {}
    for i, j in enumerate(jobs):
        nf = D / NOW / f"p{i:02d}.json"
        if not nf.exists(): continue
        a = CP.decompose(json.load(open(ROOT / j["file"])).get("sse") or []); b = CP.decompose(json.load(open(nf)).get("sse") or [])
        if len(a["queries"]) != 1 or a["queries"] != b["queries"]: continue
        da = [dom(r["url"]) for r in a["results"] if r.get("url") and r.get("type") in ("search", None)]
        db = [dom(r["url"]) for r in b["results"] if r.get("url") and r.get("type") in ("search", None)]
        if not da or not db: continue
        po[j["prompt"]] = [da]; pn[j["prompt"]] = [db]; oth[j["prompt"]] = "dealectric.com" in da; onw[j["prompt"]] = "dealectric.com" in db
    if po:
        show("ChatGPT app, identical pinned prompt", mix(po), mix(pn), "Nov 1-22", "Dec 21")
        print(f"dealectric.com in results: then {sum(oth.values())}/{len(oth)}, now {sum(onw.values())}/{len(onw)}")
