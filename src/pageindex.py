"""Page index (growth/stock/README.md): every page and source line that mentions each product, rebuilt on every build.

The weekly upkeep (tools/upkeep) reads it to find where a product whose stock, ship date or price changed is written
about, so it can reread those pages whole and correct everything that depends on the product. Generated pages (product
pages, brand code pages, kit pages) follow the records by themselves; hand-written sources (src/gaps.py,
src/compare.py, src/focus.py, the record's own prose in src/products.py) are what a page rewrite has to touch.

Written to growth/stock/page-index.json:
    {"built": <date>, "products": {slug: [{"page": "/<path>", "source": "src/gaps.py", "lines": [a, b],
                                           "how": ["row", "buy", "name", ...]}, ...]},
     "unlisted": [{"page", "source", "lines", "brand", "model"}]}   # rows naming a brand we have a program with, no record
"""
from __future__ import annotations

import datetime
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "growth", "stock", "page-index.json")
SLUG_KEY = re.compile(r"""["']slug["']\s*:\s*["']([a-z0-9-]+)["']""")


def _entry_lines(path: str) -> dict[str, list[int]]:
    """{entry slug: [first line, last line]} for a source file whose entries start with a "slug" key."""
    lines = open(os.path.join(ROOT, path), encoding="utf-8").read().split("\n")
    starts = []
    for i, l in enumerate(lines, 1):
        if l.startswith(("{\"slug\"", "{'slug'")):   # an entry opens at column 0 in all three files
            starts.append((i, SLUG_KEY.search(l).group(1)))
    out = {}
    for k, (i, s) in enumerate(starts):
        out.setdefault(s, [i, (starts[k + 1][0] - 1) if k + 1 < len(starts) else len(lines)])
    return out


def _name_pattern(p: dict) -> re.Pattern | None:
    m = (p.get("model") or "").strip()
    if len(m) < 3:
        return None
    return re.compile(r"(?<![A-Za-z0-9])" + re.escape(m).replace(r"\ ", r"[\s-]?") + r"(?![A-Za-z0-9])", re.I)


def detect(c: dict, kits, names, by) -> dict[str, set]:
    """{slug: how} for the records one gaps.py / compare.py entry names: its rows ("row": slug or track; "kit row": a kit's
    items), its {buy:}/{price:}/{after:}/{deal:} tokens ("buy"), its /go/ and /products/ links ("link"), and the records
    whose brand and model its text names ("name"). Everything but "name" must be in the entry's products list."""
    found: dict[str, set] = {}
    text = json.dumps({k: v for k, v in c.items() if k != "products"}, ensure_ascii=False)
    for r in c.get("rows") or []:
        if r.get("slug") or r.get("track"):   # "track": a rival record (DLC-429)
            found.setdefault(r.get("slug") or r["track"], set()).add("row")
        elif r.get("kit"):
            for it in (next((k for k in kits if k["slug"] == r["kit"]), {}) or {}).get("items", []):
                found.setdefault(it["slug"], set()).add("kit row")
    for s in re.findall(r"\{(?:buy|price|after|deal):([a-z0-9-]+)\}", text):
        found.setdefault(s, set()).add("buy")
    for s in re.findall(r"/(?:go|products)/([a-z0-9-]+)", text):
        if s in by:
            found.setdefault(s, set()).add("link")
    low = text.lower()
    for s, pat in names:
        if by[s]["brand"].lower() in low and pat.search(text):
            found.setdefault(s, set()).add("name")
    return found


def name_patterns(products) -> list:
    return [(p["slug"], pat) for p in products if (pat := _name_pattern(p))]


def build(products, gap_pages, comparisons, kits, buybox, compare_path, program_brands) -> dict:
    """Each page's own "products" list (DLC-429, Barry 12-07) says which records it names, nicknames included; what
    detect() finds and the list leaves out (a name added to the prose since) is indexed too, so a page is never missed."""
    by = {p["slug"]: p for p in products}
    idx: dict[str, list[dict]] = {p["slug"]: [] for p in products}
    names = name_patterns(products)
    unlisted = []

    def add(slug, page, source, lines, how):
        if slug not in idx:
            return
        for e in idx[slug]:
            if e["page"] == page and e["source"] == source:
                e["how"] = sorted(set(e["how"]) | set(how))
                return
        idx[slug].append({"page": page, "source": source, "lines": lines, "how": sorted(set(how))})

    for source, entries in (("src/gaps.py", gap_pages), ("src/compare.py", comparisons)):
        spans = _entry_lines(source)
        for c in entries:
            page, lines = "/" + c["slug"], spans.get(c["slug"])   # published extensionless at the root
            found = detect(c, kits, names, by)
            for s in c.get("products") or []:
                found.setdefault(s, set()).add("listed")
            for s, how in found.items():
                add(s, page, source, lines, how)
            for r in c.get("rows") or []:
                if not (r.get("slug") or r.get("track") or r.get("kit")) and r.get("brand") in program_brands and not r.get("asin"):
                    unlisted.append({"page": page, "source": source, "lines": lines, "brand": r["brand"], "model": r.get("model")})
    pspans = _entry_lines("src/products.py")
    for p in products:
        if not p.get("track_only"):   # a rival record has no page of its own
            add(p["slug"], f"/{p['slug']}", "src/products.py", pspans.get(p["slug"]), ["record"])
    for s in buybox or {}:
        add(s, f"/{s}", "src/focus.py", None, ["buybox"])
    return {"built": datetime.date.today().isoformat(), "products": idx, "unlisted": unlisted}


def write(index: dict) -> None:
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=0, sort_keys=True)
        f.write("\n")
