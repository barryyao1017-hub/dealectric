"""List typed stock and ship claims for products with no record, which the daily store read never covers.

Audit 12-04 r6: "Jackery Explorer 2000 v2 … pre-order, ships by Dec. 11" was typed into 30+ table cells, sentences and
source lines on a dozen pages; the next day Jackery's store had the station in stock and the 100 W Air bundles on
pre-order until Feb. 1, and nothing re-read it because no product record carries the Jackery. The same held for the
EcoFlow DELTA Pro Ultra X's "ships mid-December" (orders after Dec. 1 ship in late December).

    python3.12 tools/storecheck/typedships.py            # dated ship notices: one entry per store URL, with its pages
    python3.12 tools/storecheck/typedships.py --all      # also plain "in stock" / "sold out" claims

Reread each URL in the Agent Chrome (background tab) during the store check and fix every place listed when the store
says something else; with tools/setfact.py when the product has a record, by hand in src/gaps.py otherwise.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

CLAIM = re.compile(r"pre-?order|ships? (?:by|in|from|mid|late|early|starting|within)|dispatch|sold out|back in stock|in stock", re.I)
# a dated ship notice goes stale fastest (the Jackery's moved within a day); --all adds plain stock words
TIMED = re.compile(r"pre-?order|ships? (?:by|in|from|mid|late|early|starting|within)|dispatch", re.I)


def main() -> int:
    import gaps as G
    global CLAIM
    if "--all" not in sys.argv:
        CLAIM = TIMED
    by_url: dict[str, dict] = {}
    for g in G.GAP_PAGES:
        slug = g.get("slug", "?")
        for r in g.get("rows", []):
            if r.get("slug") or not r.get("url"):
                continue   # a record's stock is read daily by the store check
            txt = " ".join(str(v) for v in (r.get("cells") or {}).values()) + " " + str(r.get("model", ""))
            if CLAIM.search(txt):
                e = by_url.setdefault(r["url"], {"name": f'{r.get("brand", "")} {r.get("model", "")}'.strip(), "pages": set(), "says": set()})
                e["pages"].add(slug)
                for m in CLAIM.finditer(txt):
                    e["says"].add(txt[max(0, m.start() - 40): m.end() + 40].strip())
        for text, url in g.get("sources", []):
            if "amazon.com" in url or not CLAIM.search(text):
                continue
            e = by_url.setdefault(url, {"name": text[:60], "pages": set(), "says": set()})
            e["pages"].add(slug)
            e["says"].add(text[:160])
    for url, e in sorted(by_url.items(), key=lambda kv: -len(kv[1]["pages"])):
        print(f"{url}\n    {e['name']} — {len(e['pages'])} page(s): {', '.join(sorted(e['pages']))[:300]}")
        for s in sorted(e["says"])[:4]:
            print(f"    · {s}")
    print(f"{len(by_url)} store URLs with typed stock or ship claims")
    return 0


if __name__ == "__main__":
    sys.exit(main())
