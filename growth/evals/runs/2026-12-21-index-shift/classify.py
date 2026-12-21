"""Label every result domain by kind of site (cached); worker gather tier."""
import json, glob, sys, os
from pathlib import Path
from urllib.parse import urlparse
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "tools/workerjobs")); sys.path.insert(0, str(ROOT / "growth/evals"))
import worker as W, cardprobe as CP
D = Path(__file__).resolve().parent
CACHE = D / "domain-class.json"
def dom(u):
    u = u if "://" in u else "https://" + u
    d = urlparse(u).netloc.lower()
    return d[4:] if d.startswith("www.") else d
doms = set()
for f in glob.glob(str(ROOT / "growth/evals/runs/2026-10-30-queryreplay/*.json")) + glob.glob(str(D / "api/*.json")):
    doms |= {dom(s) for s in json.load(open(f)).get("sources") or []}
for r in json.load(open(D / "baseline.json")):
    doms |= {dom(x["url"]) for x in r["results"] if x.get("url")}
for f in glob.glob(str(D / "app/*.json")) + glob.glob(str(D / "pinned-*/*.json")) + [str(ROOT / j["file"]) for j in json.load(open(D / "pinned-then.json"))]:
    x = CP.decompose(json.load(open(f)).get("sse") or [])
    doms |= {dom(r["url"]) for r in x["results"] if r.get("url")}
doms.discard("dealectric.com"); doms.discard("")
cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
todo = sorted(d for d in doms if d not in cache)
print(len(doms), "domains,", len(todo), "to label", flush=True)
PROMPT = """Label each web domain below with the kind of site it is, for a study of which sites a search engine returns for US consumer-electronics shopping questions. Use your general knowledge of the site; do not browse.

Kinds (pick exactly one):
- maker: a manufacturer's or brand's own site, including its store, blog, support or manuals pages
- retailer: a store or marketplace selling many brands (Amazon, Best Buy, Newegg, Walmart, specialty multi-brand shops, deal aggregators that sell)
- major_pub: an established editorial publication with a known masthead and staff (e.g. TechRadar, Wired, The Verge, RTINGS, Tom's Guide, CNET, GearJunkie, Popular Mechanics, Good Housekeeping, Outdoor Life, PCMag, notebookcheck)
- independent: a small or independent review, blog, niche, comparison or affiliate site, including respected enthusiast one-person sites and AI-written listicle sites
- community: forum, Reddit, YouTube, Q&A, social network
- reference: academic paper host, journal, government, standards body, Wikipedia, manual or PDF host, file storage (s3), press-release wire
- other: anything else

Reply with only a JSON object mapping each domain to its kind, nothing else.

Domains:
"""
for i in range(0, len(todo), 120):
    batch = todo[i:i + 120]
    cmd = ["claude", "-p", PROMPT + "\n".join(batch), "--model", "haiku", "--output-format", "json"]
    p = W.run(cmd, tier="gather", label="index-shift-classify", capture_output=True, text=True, timeout=900)
    try:
        out = json.loads(p.stdout); res = out.get("result", "")
        j = json.loads(res[res.find("{"): res.rfind("}") + 1])
    except Exception as e:
        print("batch failed", i, e, (p.stdout or "")[:300]); continue
    cache.update({k.lower().removeprefix("www."): v for k, v in j.items()})
    CACHE.write_text(json.dumps(cache, indent=0, sort_keys=True))
    print("labelled", len(cache), out.get("_engine"), out.get("_model"), flush=True)
