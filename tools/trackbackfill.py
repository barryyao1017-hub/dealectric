#!/usr/bin/env python3.12
"""One-time backfill (DLC-429, Barry 2026-12-07): a record for every comparison-table product that has none.

Every row in src/gaps.py and src/compare.py with no "slug", "kit" or "asin" names a product the daily store check never
read, so its typed price and ship notes went stale unseen (store check mistake patterns 49, 54, 62). This script groups
those rows by the store page they link (else by brand + model), writes one record per product into src/products.py
(brand with a program of ours or not, all "track_only": tools/onboard.py makes a brand's records ours once its program
approves us, which also needs a product page), and points each row at it with "track": <slug>. The record starts from
the row: its typed price (first $ figure of the price cell), "sold out" when the cell says so, the page's checked date.
The first store check then reads every one; any difference from the typed figure sends the page to the reread.

    python3.12 tools/trackbackfill.py            # dry run: what it would add
    python3.12 tools/trackbackfill.py --apply    # write src/products.py, src/gaps.py, src/compare.py
    python3.12 tools/trackbackfill.py --apply --brand Keychron [--brand ...]   # only those brands' rows (onboarding)
"""
from __future__ import annotations

import ast
import collections
import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
SOURCES = ("src/gaps.py", "src/compare.py")
MONEY = re.compile(r"\$\s?([\d,]+(?:\.\d\d)?)")


def norm_url(u: str) -> str:
    s = urllib.parse.urlsplit(u.strip())
    host = s.netloc.lower().removeprefix("www.")
    q = urllib.parse.parse_qs(s.query)
    keep = "&".join(f"{k}={q[k][0]}" for k in ("variant", "sku", "id", "pid") if k in q)   # the variant is the product
    return f"{host}{s.path.rstrip('/').lower()}" + (f"?{keep}" if keep else "")


def slugify(text: str, taken: set) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower().replace("+", " plus ")).strip("-")
    if len(s) > 64:
        s = s[:64].rsplit("-", 1)[0]
    base, n = s, 2
    while s in taken:
        s, n = f"{base}-{n}", n + 1
    taken.add(s)
    return s


def entry_nodes(path: str):
    """(source text, [(entry slug, ast.Dict of the entry)]) for the list literal the file assigns."""
    text = (ROOT / path).read_text()
    tree = ast.parse(text)
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.List):
            out = []
            for e in node.value.elts:
                if isinstance(e, ast.Dict):
                    keys = [k.value if isinstance(k, ast.Constant) else None for k in e.keys]
                    if "slug" in keys and "rows" in keys:
                        out.append((ast.literal_eval(e.values[keys.index("slug")]), e))
            if out:
                return text, out
    raise SystemExit(f"no page list in {path}")


def offset(lines_b: list[bytes], lineno: int, col: int) -> int:
    """Character offset in the text of an ast (line, utf-8 byte column) position."""
    before = sum(len(l.decode()) + 1 for l in lines_b[:lineno - 1])
    return before + len(lines_b[lineno - 1][:col].decode())


def main(apply: bool, brands: set | None = None) -> int:
    import products as P
    import gaps
    import compare
    pages = {g["slug"]: g for g in gaps.GAP_PAGES + compare.COMPARISONS}
    cat_of = {p["slug"]: p.get("category") for p in P.ALL_PRODUCTS}
    taken = {p["slug"] for p in P.ALL_PRODUCTS} | set(P.RETIRED) | set(pages)
    groups: dict[str, list] = collections.OrderedDict()
    for src in SOURCES:
        text, nodes = entry_nodes(src)
        for slug, e in nodes:
            g = pages[slug]
            if g.get("retired"):
                continue
            keys = [k.value for k in e.keys]
            rows_node = e.values[keys.index("rows")]
            for r, rn in zip(g.get("rows") or [], rows_node.elts):
                if r.get("slug") or r.get("kit") or r.get("track") or (r.get("asin") and not brands):
                    continue
                # --brand (onboarding a program brand): its rows, Amazon (asin) rows included, since the build refuses a
                # program brand's row with no record of ours; the row's asin stays and is ignored once onboard gives it "slug"
                if brands and str(r.get("brand") or "").lower() not in brands:
                    continue
                key = norm_url(r["url"]) if r.get("url") else f'{r.get("brand", "")}|{r.get("model", "")}'.lower()
                groups.setdefault(key, []).append((src, slug, r, rn))
    records, inserts = [], collections.defaultdict(list)
    ours_url = {norm_url(p["url"]): p["slug"] for p in P.PRODUCTS if p.get("url")}
    for p in P.PRODUCTS:   # a row with no variant in its url names the product our record (with one) already is
        if p.get("url") and "?" in norm_url(p["url"]):
            ours_url.setdefault(norm_url(p["url"]).split("?")[0], p["slug"])
    for key, items in groups.items():
        if key in ours_url:   # a row linking the store page of a record we have: point it there (12-07: 15 such rows)
            for src, pg, _, rn in items:
                inserts[src].append((rn.lineno, rn.col_offset, ours_url[key]))
            continue
        src, page, r, _ = items[0]
        names = collections.Counter((x[2].get("brand") or "", x[2].get("model") or "") for x in items)
        brand, model = names.most_common(1)[0][0]
        cats = collections.Counter(cat_of.get(x.get("slug")) for _, pg, _, _ in items
                                   for x in pages[pg]["rows"] if x.get("slug") and cat_of.get(x.get("slug")))
        cell = str(r.get("cells", {}).get("price") or "")
        m = MONEY.search(cell)
        rec = {"slug": slugify(f"{brand} {model}", taken), "brand": brand, "program": None, "track_only": True,
               "category": cats.most_common(1)[0][0] if cats else None, "name": model, "model": model,
               "url": r.get("url"), "price": round(float(m.group(1).replace(",", "")), 2) if m else None}
        if re.search(r"sold out|out of stock|unavailable", cell, re.I):
            rec["in_stock"] = False
        rec["verified"] = pages[page].get("checked") or pages[page].get("updated") or pages[page].get("published")
        rec["track_rows"] = len(items)
        records.append(rec)
        for src, pg, _, rn in items:
            inserts[src].append((rn.lineno, rn.col_offset, rec["slug"]))
    by_brand = collections.Counter(r["brand"] for r in records)
    print(f"{sum(len(v) for v in inserts.values())} rows -> {len(records)} records "
          f"({sum(1 for r in records if r['price'] is None)} with no typed price, {sum(1 for r in records if not r['url'])} with no url, "
          f"{sum(1 for r in records if r.get('in_stock') is False)} sold out, {sum(1 for r in records if not r['category'])} with no category)")
    print("brands:", ", ".join(f"{b} {n}" for b, n in by_brand.most_common(20)), "…")
    out = ROOT / "growth" / "stock" / "trackbackfill.json"
    out.write_text(json.dumps(records, indent=1, ensure_ascii=False) + "\n")
    print(f"records -> {out.relative_to(ROOT)}")
    if not apply:
        return 0
    for src, ins in inserts.items():
        text = (ROOT / src).read_text()
        lines_b = [l.encode() for l in text.split("\n")]
        for lineno, col, s in sorted(ins, key=lambda x: offset(lines_b, x[0], x[1]), reverse=True):
            i = offset(lines_b, lineno, col)
            assert text[i] == "{", (src, lineno, text[i:i + 30])
            q = "'" if text[i + 1] == "'" else '"'
            text = text[:i + 1] + f"{q}track{q}: {q}{s}{q}, " + text[i + 1:]
        (ROOT / src).write_text(text)
    body = "".join(json.dumps({k: v for k, v in r.items() if k != "track_rows"}, ensure_ascii=False)
                   .replace(": null", ": None").replace(": true", ": True").replace(": false", ": False") + ",\n"
                   for r in records)
    pp = ROOT / "src" / "products.py"
    txt = pp.read_text()
    i = txt.index("\n]\n", txt.index("PRODUCTS = ["))
    head = ("\n\n# ---------------- rival records (track_only, DLC-429): read daily, never linked; one per comparison-table "
            "product we have no record of ----------------\n")
    pp.write_text(txt[:i] + head + body.rstrip(",\n") + ",\n" + txt[i + 1:])
    print("written; the build refuses the new rival records until each is confirmed buyable or marked no store: "
          "python3.12 tools/rivalcheck.py missing, then check <slugs> / nostore <slug> --why ... (Barry 12-07)")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    sys.exit(main("--apply" in a, {x.lower() for i, x in enumerate(a) if i and a[i - 1] == "--brand"} or None))
