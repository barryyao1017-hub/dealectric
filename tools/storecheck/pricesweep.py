"""Second look at every Shopify price just before the page step (README mistake pattern 99).

A run can take a day or two, and store sales end in the middle of it: on 12-29 a sweep found about 95 of 1,250 products had
changed price or stock since their read the day before (Christmas sales ended at Revopoint, Birdfy, Amazfit, Vantrue).
This opens one background tab per store, asks the store's own product data for each product (1.3 s apart) and prints the
products whose price or availability differs from the run's read. It decides nothing: reread the products it lists
(upkeep/read.py), fix their records, then run `pages`.

    python3.12 tools/storecheck/pricesweep.py [--day 2026-12-28] [--stores 3] [--only host,host]
        --only: just these stores (the ones a first pass printed as "timed out"); their rows are added to the day's sweep
Writes growth/stock/<day>/sweep.jsonl ({slug, then, now}: price, crossed-out price, available) and prints MOVE lines.
"""
from __future__ import annotations

import collections
import json
import re
import sys
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
JS = """(async()=>{const H=%s,o={};for(const h of H){try{const r=await fetch(h+'.js');
if(r.ok){const d=await r.json();o[h]=d.variants.map(v=>[v.id,v.price/100,v.compare_at_price?v.compare_at_price/100:null,v.available])}
else o[h]=r.status}catch(e){o[h]='ERR'}await new Promise(s=>setTimeout(s,1300))}window.__sw=JSON.stringify(o)})();1"""


def opt(k, default=None):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else default


def moved(then: list, now) -> bool:
    return isinstance(now, list) and (abs(now[1] - then[0]) > 0.02 or bool(now[3]) != bool(then[2]))


def _rec(kind: str, row, name=None) -> None:
    """Flywheel recording (tools/rec.py, DLC-517): save what this run saw. A no-op without the .dlx-record marker."""
    try:
        import rec
        rec.rec(kind, row, name)
    except Exception:  # noqa: BLE001
        pass


def main() -> int:
    import codesweep as C
    sweep_id = time.strftime("%Y-%m-%dT%H:%M:%S")   # one id per sweep: a run can sweep more than once
    day = opt("--day") or sorted((ROOT / "growth" / "stock").glob("2*/reads.jsonl"))[-1].parent.name
    folder = ROOT / "growth" / "stock" / day
    last = {}
    for line in (folder / "reads.jsonl").open():
        r = json.loads(line)
        if r.get("variant") and r.get("v_price"):
            last[r["slug"]] = r
    by = collections.defaultdict(list)
    for r in last.values():
        u = r.get("final_url") or r["url"]
        m = re.search(r"https?://[^/]+((?:/[^?#]*)?/products/[^/?#]+)", u)   # keep /en-us/ (DDPAI): the bare path is another market
        if m:
            by[urllib.parse.urlsplit(u).netloc].append((r, m.group(1), u))
    only = set((opt("--only") or "").split(",")) - {""}
    if only:
        by = {h: v for h, v in by.items() if h in only}
    rows: list[dict] = []

    def store(item):
        host, items = item
        ctx = C.new_context()
        try:
            t = C.Tab(items[0][2], ctx)
            time.sleep(8)
            handles, res = sorted({x[1] for x in items}), {}
            for i in range(0, len(handles), 10):
                chunk = handles[i:i + 10]
                t.eval("window.__sw=null;1")
                t.eval(JS % json.dumps(chunk))
                for _ in range(40):
                    time.sleep(1.5)
                    got = t.eval("window.__sw")
                    if got:
                        res.update(json.loads(got))
                        break
                if any(res.get(c) == 429 for c in chunk):
                    time.sleep(45)
            t.close()
            for r, h, _ in items:
                v = res.get(h)
                d = (next((x for x in v if x[3]), v[0]) if isinstance(v, list) and v else None)
                if d and "variant=" not in r["url"] and d[0] != r["variant"] and abs(d[1] - r["v_price"]) > 0.02:
                    print(f"OPTION {r['slug']}: the link names no variant and opens a ${d[1]} option, not the ${r['v_price']} one; "
                          f"add ?variant={r['variant']}", flush=True)   # blind audit 12-28: ten links opened another version
                    _rec("sweep-options", {"sweep": sweep_id, "slug": r["slug"], "opens": d, "record_variant": r["variant"], "record_price": r["v_price"]})
                v = next((x for x in v if x[0] == r["variant"]), "gone") if isinstance(v, list) else v
                rows.append({"slug": r["slug"], "then": [r["v_price"], r.get("v_compare"), r["v_avail"]], "now": v})
                # recording: saved as read. sweep.jsonl below is written once at the end and overwritten by the next sweep,
                # and the 12-28 run's file never reached main though it moved 85 facts
                _rec("sweep", {"sweep": sweep_id, "host": host, **rows[-1]})
        except Exception as e:   # noqa: BLE001 - one store's failure must not stop the others
            print(f"  store {host}: {str(e)[:100]}", flush=True)
        finally:
            C.dispose_context(ctx)

    stores = int(opt("--stores") or 3)
    with ThreadPoolExecutor(stores) as ex:
        list(ex.map(store, sorted(by.items(), key=lambda x: -len(x[1]))))
    with (folder / "sweep.jsonl").open("a" if only else "w") as f:
        f.write("".join(json.dumps(r) + "\n" for r in rows))
    mv = [r for r in rows if moved(r["then"], r["now"])]
    for r in mv:
        print(f"MOVE {r['slug']}: ${r['then'][0]} → ${r['now'][1]}, {'available' if r['now'][3] else 'not available'}")
    print(f"sweep: {len(rows)} products at {len(by)} stores, {len(mv)} moved since the read, "
          f"{sum(not isinstance(r['now'], list) for r in rows)} not answered by the store's product data")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
