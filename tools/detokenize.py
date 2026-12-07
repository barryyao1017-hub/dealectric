#!/usr/bin/env python3.12
"""Typed text instead of prose tokens (DLC-429 step 3, Barry 2026-12-07).

Pages in src/gaps.py and src/compare.py no longer carry {buy:slug}, {price:slug}, {after:slug}, {deal:slug}, {amzp:slug}
or {kit:slug}: every figure is typed text, so a price on the page is exactly what the source says, and a change to a
listed product's price, stock, ship date or code sends the page to the reread (src/facts.py queues every move). The
build no longer fills tokens in these pages and refuses one that has any (src/build.py check_lists).

This writes each token as the text the build rendered for it today, with the build's own functions (build.fill_v2 for
research-method pages, build.compare_fill, after build._pilot_fill on buy-link pilot pages, for the rest), so a page
reads the same before and after. Drafting prompts may still use tokens: the page tools (gappage, abpage) run this on the
entry they wrote, before they build.

    python3.12 tools/detokenize.py SLUG [SLUG ...]   # convert these pages
    python3.12 tools/detokenize.py --all             # every page
    python3.12 tools/detokenize.py --check           # list pages that still hold a token
"""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
TOKEN = re.compile(r"\{(?:buy|price|after|deal|amzp|kit):[a-z0-9-]+\}")


def has_token(v) -> bool:
    return bool(TOKEN.search(repr(v)))


def converter(c: dict, B):
    """The function the build used to fill this page's prose."""
    if c.get("method") == B.METHOD_V2:
        return B.fill_v2
    if c.get("buy_compare"):
        return lambda t: B.compare_fill(B._pilot_fill(t))
    return lambda t: B.compare_fill(B.fill_kits(t))


def convert_value(v, fill):
    if isinstance(v, str):
        return fill(v) if TOKEN.search(v) else v
    if isinstance(v, list):
        return [convert_value(x, fill) for x in v]
    if isinstance(v, tuple):
        return tuple(convert_value(x, fill) for x in v)
    if isinstance(v, dict):
        return {k: convert_value(x, fill) for k, x in v.items()}
    return v


def run(slugs: set | None) -> dict[str, int]:
    import build as B
    import pagelist
    pages = {g["slug"]: g for g in B.GAP_PAGES + B.RETIRED_PAGES + B.COMPARISONS}
    done = {}
    for path in pagelist.SOURCES:
        text, ents = pagelist._entries(path)
        edits = []
        for slug, (e, keys) in ents.items():
            if (slugs and slug not in slugs) or slug not in pages or not has_token(pages[slug]):
                continue
            fill = converter(pages[slug], B)
            n = 0
            for k, vn in zip(keys, e.values):
                if k in ("slug", "products"):
                    continue
                v = ast.literal_eval(vn)
                if not has_token(v):
                    continue
                nv = convert_value(v, fill)
                if has_token(nv):
                    raise SystemExit(f"{slug}.{k}: a token survived conversion: {TOKEN.findall(repr(nv))[:3]}")
                n += len(TOKEN.findall(repr(v)))
                edits.append((pagelist._pos(text, vn.lineno, vn.col_offset), pagelist._pos(text, vn.end_lineno, vn.end_col_offset), repr(nv)))
            done[slug] = n
        for a, b, s in sorted(edits, reverse=True):
            text = text[:a] + s + text[b:]
        if edits:
            ast.parse(text)
            (ROOT / path).write_text(text)
    return done


def check() -> list[str]:
    import importlib
    import gaps, compare   # noqa: E401
    importlib.reload(gaps)
    importlib.reload(compare)
    return [g["slug"] for g in gaps.GAP_PAGES + compare.COMPARISONS if has_token(g)]


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    if argv[0] == "--check":
        left = check()
        print("\n".join(left) + f"\n{len(left)} pages hold a token")
        return 1 if left else 0
    done = run(None if argv[0] == "--all" else set(argv))
    print(f"detokenize: {sum(done.values())} tokens typed out on {len(done)} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
