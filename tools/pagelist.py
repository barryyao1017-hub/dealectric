#!/usr/bin/env python3.12
"""Each page's "products" list (DLC-429, Barry 2026-12-07): every record a src/gaps.py or src/compare.py page names.

The page index (src/pageindex.py) is built from these lists, so a change to any listed product sends the page to the
reread. Name matching alone missed pages that call a product by a nickname ("the 300 W Anker"), so every list was first
filled by a model pass over each page's text. The build refuses a page with no list, a list naming a slug with no record,
or a row, {buy:}-style token or /go/ or /products/ link whose product the list leaves out (src/build.py, check_lists).

    python3.12 tools/pagelist.py fill SLUG [SLUG ...]   # add what the page's rows, tokens, links and names show (never removes)
    python3.12 tools/pagelist.py fill --all             # the same for every page
    python3.12 tools/pagelist.py check                  # what the build would refuse, and names the lists leave out
    python3.12 tools/pagelist.py model [--pages a,b] [--workers 4]   # the model pass: nicknames the matcher cannot see

Page tools (gappage, abpage) call fill() after they write an entry. A session that adds a row or names a new product by
hand runs `fill <slug>`, or adds the slug to the list itself.
"""
from __future__ import annotations

import ast
import importlib
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ("src/gaps.py", "src/compare.py")
REQUIRED = {"row", "kit row", "buy", "link"}   # what a list must hold; "name" matches are added by fill but not enforced


def _mods():
    sys.path.insert(0, str(ROOT / "src"))
    import products, gaps, compare, kits, pageindex   # noqa: E401
    for m in (products, gaps, compare, kits, pageindex):
        importlib.reload(m)
    return products, gaps, compare, kits, pageindex


def _entries(path: str):
    text = (ROOT / path).read_text()
    tree = ast.parse(text)
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.List):
            out = {}
            for e in node.value.elts:
                if isinstance(e, ast.Dict):
                    keys = [k.value if isinstance(k, ast.Constant) else None for k in e.keys]
                    if "slug" in keys and "rows" in keys:
                        out[ast.literal_eval(e.values[keys.index("slug")])] = (e, keys)
            if out:
                return text, out
    return text, {}


def _pos(text: str, lineno: int, col: int) -> int:
    lines = text.split("\n")
    return sum(len(l) + 1 for l in lines[:lineno - 1]) + len(lines[lineno - 1].encode()[:col].decode())


def write_lists(lists: dict[str, list[str]]) -> int:
    """Set each page's "products" list in its source file (replacing the list it has, else adding one before the closing
    brace of the entry). Returns pages written."""
    done = 0
    for path in SOURCES:
        text, ents = _entries(path)
        edits = []
        for slug, slugs in lists.items():
            if slug not in ents:
                continue
            e, keys = ents[slug]
            val = "[" + ", ".join(repr(s) for s in slugs) + "]"
            if "products" in keys:
                v = e.values[keys.index("products")]
                edits.append((_pos(text, v.lineno, v.col_offset), _pos(text, v.end_lineno, v.end_col_offset), val))
            else:
                end = _pos(text, e.end_lineno, e.end_col_offset) - 1   # the entry's closing brace
                assert text[end] == "}", (path, slug, text[end - 20:end + 5])
                q = '"' if text[_pos(text, e.lineno, e.col_offset) + 1] == '"' else "'"
                edits.append((end, end, f",\n {q}products{q}: {val}"))
            done += 1
        for a, b, s in sorted(edits, reverse=True):
            text = text[:a] + s + text[b:]
        if edits:
            ast.parse(text)
            (ROOT / path).write_text(text)
    return done


def detected(pages=None) -> dict[str, dict[str, set]]:
    """{page slug: {record slug: how}} for every live page (or those named)."""
    P, G, C, K, I = _mods()
    by = {p["slug"]: p for p in P.ALL_PRODUCTS}
    names = I.name_patterns(P.ALL_PRODUCTS)
    out = {}
    for c in G.GAP_PAGES + C.COMPARISONS:
        if c.get("retired") or (pages and c["slug"] not in pages):
            continue
        out[c["slug"]] = {s: h for s, h in I.detect(c, K.KITS, names, by).items() if s in by}
    return out


def current() -> dict[str, list | None]:
    P, G, C, K, I = _mods()
    return {c["slug"]: c.get("products") for c in G.GAP_PAGES + C.COMPARISONS if not c.get("retired")}


def fill(pages: list[str] | None = None) -> dict[str, list[str]]:
    """Add every record the page's rows, tokens, links and names show to its list; keeps what the list has."""
    det, cur = detected(set(pages) if pages else None), current()
    lists = {}
    for slug, found in det.items():
        have = list(cur.get(slug) or [])
        add = [s for s in sorted(found) if s not in have]
        if add or cur.get(slug) is None:
            lists[slug] = have + add
    write_lists(lists)
    return lists


def problems() -> list[str]:
    """What the build refuses (the same check as src/build.py check_lists)."""
    P, G, C, K, I = _mods()
    known = {p["slug"] for p in P.ALL_PRODUCTS}
    det = detected()
    out = []
    for c in G.GAP_PAGES + C.COMPARISONS:
        if c.get("retired"):
            continue
        lst = c.get("products")
        if lst is None:
            out.append(f"{c['slug']}: no products list")
            continue
        miss = sorted(s for s, h in det.get(c["slug"], {}).items() if h & REQUIRED and s not in lst)
        bad = sorted(s for s in lst if s not in known)
        if miss:
            out.append(f"{c['slug']}: products list leaves out {', '.join(miss)} (named by a row, token or link)")
        if bad:
            out.append(f"{c['slug']}: products list names {', '.join(bad)}, which no record holds")
    return out


# ------------------------------------------------------------------ the model pass

PROMPT = """A shopping page names products. Below are the page's text and a list of catalog records (slug | brand | model).
Some records are already known to be on the page. Find every OTHER record from the list that the page names or refers
to, in any wording: a short name ("the C2000"), a nickname ("Anker's 300 W bank"), a series name that can only mean that
record on this page, or a mention inside a table cell, a source line or an alternative. Count a record only when the page
clearly means that exact product (the same capacity, variant or kit); a different size or a mere brand mention is not it.

Answer with JSON only: {{"add": ["slug", ...], "why": {{"slug": "the words on the page that name it"}}}}. Use slugs from the list
only. An empty "add" is a fine answer.

ALREADY KNOWN: {known}

CATALOG RECORDS (candidates):
{cands}

PAGE TEXT:
{text}
"""


def page_text(slug: str) -> str:
    f = ROOT / "docs" / f"{slug}.html"
    if not f.exists():
        return ""
    import html as H
    t = f.read_text()
    t = re.sub(r"(?s)<(script|style|head)\b.*?</\1>", " ", t)
    t = re.sub(r"<(br|p|li|tr|h\d|div)\b[^>]*>", "\n", t)
    t = H.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"[ \t]+", " ", re.sub(r"\n\s*\n+", "\n", t)).strip()[:60000]


def candidates(text: str, known: set, products) -> list[dict]:
    """Records not yet listed whose brand the page names (a nickname almost always keeps the brand nearby), or one of
    whose distinctive model tokens (letters and digits, 3+ chars) appears in the text."""
    low = text.lower()
    toks = set(re.findall(r"[a-z0-9+-]+", low))
    out = []
    for p in products:
        if p["slug"] in known:
            continue
        b = (p.get("brand") or "").lower()
        mt = {t for t in re.findall(r"[a-z0-9+-]+", (p.get("model") or p.get("name") or "").lower())
              if len(t) >= 3 and re.search(r"\d", t) and re.search(r"[a-z]", t)}
        if (b and b in low) or (mt & toks):
            out.append(p)
    return out


def model_pass(pages: list[str] | None, workers: int) -> dict:
    sys.path.insert(0, str(ROOT / "tools" / "upkeep"))
    import llm
    P, G, C, K, I = _mods()
    cur, det = current(), detected(set(pages) if pages else None)
    out_f = ROOT / "growth" / "stock" / "pagelist-model.jsonl"
    done = {}
    if out_f.exists():
        for l in out_f.read_text().splitlines():
            x = json.loads(l)
            done[x["page"]] = x
    todo = [s for s in det if s not in done]
    by = {p["slug"]: p for p in P.ALL_PRODUCTS}

    def one(slug):
        text = page_text(slug)
        known = set(cur.get(slug) or []) | set(det[slug])
        cands = candidates(text, known, P.ALL_PRODUCTS) if text else []
        if not cands:
            return {"page": slug, "add": [], "why": {}, "candidates": 0}
        cl = "\n".join(f"{p['slug']} | {p.get('brand')} | {p.get('model') or p.get('name')}" for p in cands[:400])
        r = llm.ask(PROMPT.format(known=", ".join(sorted(known)) or "(none)", cands=cl, text=text),
                    schema={"type": "object", "properties": {"add": {"type": "array", "items": {"type": "string"}},
                                                             "why": {"type": "object"}}, "required": ["add"]}, timeout=900)
        add = [s for s in r.get("add") or [] if s in by and s not in known] if r.get("status") != "error" else []
        return {"page": slug, "add": add, "why": {k: v for k, v in (r.get("why") or {}).items() if k in add},
                "candidates": len(cands), "error": r.get("reason") if r.get("status") == "error" else None}

    with ThreadPoolExecutor(max_workers=workers) as ex, out_f.open("a") as f:
        for i, res in enumerate(ex.map(one, todo), 1):
            f.write(json.dumps(res, ensure_ascii=False) + "\n")
            f.flush()
            done[res["page"]] = res
            if i % 20 == 0:
                print(f"model pass: {i}/{len(todo)}", flush=True)
    return done


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "fill":
        lists = fill(None if "--all" in argv else argv[1:])
        print(f"pagelist: {len(lists)} lists written")
    elif argv[0] == "check":
        ps = problems()
        for x in ps:
            print(x)
        print(f"{len(ps)} problems")
        return 1 if ps else 0
    elif argv[0] == "model":
        pages = argv[argv.index("--pages") + 1].split(",") if "--pages" in argv else None
        res = model_pass(pages, int(argv[argv.index("--workers") + 1]) if "--workers" in argv else 4)
        errs = [r for r in res.values() if r.get("error")]
        print(f"model pass: {len(res)} pages, {sum(len(r['add']) for r in res.values())} records added on "
              f"{sum(1 for r in res.values() if r['add'])} pages, {len(errs)} errors")
        if "--apply" in argv:
            cur = current()
            lists = {}
            for r in res.values():
                have = list(cur.get(r["page"]) or [])
                add = [s for s in r["add"] if s not in have]
                if add:
                    lists[r["page"]] = have + sorted(add)
            print(f"pagelist: {write_lists(lists)} lists extended")
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
