#!/usr/bin/env python3.12
"""Partner onboarding in one step (DLC-429, Barry 2026-12-07): a brand whose program approved us takes over its rival
records.

Every product named in a comparison table already has a record (src/products.py); a brand we had no program with has
them as "track_only" records that the store check reads but nothing links. When the brand's program approves us and
src/links.json holds it (the daily inbox writes that entry from the approval, as before: ids, rate, cookie_days), this
turns each of the brand's track_only records whose url is on the store the program credits into one of ours:
  - the record gets the program, loses track_only, and gets the fields a product page needs (specs, warranty, returns,
    summary, fit and caveats start minimal, as an alternative's record does; the page step and research fill them later);
  - every table row that tracked it ("track": slug) becomes our row ("slug": slug), so the table shows our buy link;
  - the product images are fetched (tools/images.py) and the page lists are checked (tools/pagelist.py).
Records on another store (Amazon, a reseller) stay track_only and are listed. Nothing is built, committed or pushed: the
caller builds and publishes under the repo lock, as for any record change.

    python3.12 tools/onboard.py BRAND --program cj:ugreen [--dry-run]
"""
from __future__ import annotations

import ast
import datetime as dt
import json
import re
import subprocess
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "src"))
import repolock  # noqa: E402
import pagelist  # noqa: E402

PRODUCTS_PY = ROOT / "src" / "products.py"


def host(u: str | None) -> str:
    return urllib.parse.urlsplit(u or "").netloc.lower().removeprefix("www.")


def program_entry(program: str) -> dict:
    net, _, key = program.partition(":")
    links = json.loads((ROOT / "src" / "links.json").read_text())
    e = (links.get(net) or {}).get(key)
    if not e:
        raise SystemExit(f"{program} is not in src/links.json: add the approved program there first (ids, home, rate, cookie_days)")
    if "NOT LIVE" in (e.get("note") or "") or e.get("live") is False:
        raise SystemExit(f"{program}: src/links.json marks it NOT LIVE (its tracking link does not reach the store yet); "
                         "onboard once a test click lands on the store (12-07: VIOFO's links went to awin1.com/closedMerchant.html)")
    missing = [k for k in ("home", "rate", "cookie_days") if k not in e]
    if missing:
        raise SystemExit(f"src/links.json {program} lacks {', '.join(missing)} (pages print them)")
    return e


def record_line(rec: dict) -> str:
    # Top-level keys double-quoted like every other record: tools/upkeep/apply.py's _set and setfact.py match
    # "price": etc. only (12-07: 71 records written with repr()'s 'price' took no store-check change all day)
    rest = ", ".join(f"{json.dumps(k)}: {v!r}" for k, v in rec.items() if k != "slug")
    return '{"slug": ' + json.dumps(rec["slug"]) + ", " + rest + "},"


def promote(rec: dict, program: str, today: str) -> dict:
    out = {k: v for k, v in rec.items() if k != "track_only"}
    out["program"] = program   # "verified" stays the date its price was read; the next store check reads it again
    out.setdefault("specs", [("Specs", "see the maker's page")])
    out.setdefault("warranty", "See the maker's warranty page")   # the page adds the period
    out.setdefault("returns", "See the store's return policy")
    out.setdefault("summary", f"{rec['brand']} {rec['name']}")
    out.setdefault("fit", "")
    out.setdefault("caveats", [])
    return out


def rows_to_ours(slugs: set) -> int:
    """'track': slug -> 'slug': slug on every row that tracks one of these records."""
    n = 0
    for path in pagelist.SOURCES:
        f = ROOT / path
        text = f.read_text()
        new = re.sub(r"""(['"])track\1(: )(['"])(""" + "|".join(map(re.escape, sorted(slugs))) + r""")\3""",
                     lambda m: f"{m.group(1)}slug{m.group(1)}{m.group(2)}{m.group(3)}{m.group(4)}{m.group(3)}", text) if slugs else text
        n += sum(1 for _ in re.finditer(r"""(['"])track\1: (['"])(""" + "|".join(map(re.escape, sorted(slugs))) + r""")\2""", text)) if slugs else 0
        if new != text:
            ast.parse(new)
            f.write_text(new)
        # our rows print the row's "model" as the product name, so it needs the brand the rival row printed beside it
        text, ents = pagelist._entries(path)
        edits = []
        for e, keys in ents.values():
            for rn in e.values[keys.index("rows")].elts:
                if not isinstance(rn, ast.Dict):
                    continue
                rk = [k.value if isinstance(k, ast.Constant) else None for k in rn.keys]
                r = {k: ast.literal_eval(v) for k, v in zip(rk, rn.values) if k in ("slug", "brand", "model")}
                if r.get("slug") in slugs and r.get("brand") and r.get("model") and not r["model"].lower().startswith(r["brand"].lower()):
                    v = rn.values[rk.index("model")]
                    edits.append((pagelist._pos(text, v.lineno, v.col_offset), pagelist._pos(text, v.end_lineno, v.end_col_offset),
                                  repr(f"{r['brand']} {r['model']}")))
        for a, b, s in sorted(edits, reverse=True):
            text = text[:a] + s + text[b:]
        if edits:
            ast.parse(text)
            f.write_text(text)
    return n


def main(argv: list[str]) -> int:
    if not argv or argv[0].startswith("-") or "--program" not in argv:
        print(__doc__)
        return 2
    brand, program, dry = argv[0], argv[argv.index("--program") + 1], "--dry-run" in argv
    e = program_entry(program)
    store = host(e["home"])
    import products as P
    mine = [p for p in P.TRACKED if p["brand"].lower() == brand.lower()]
    import rivalrule as RR   # the store's host, a subdomain, or a host our records under the program already use (12-08)
    take = [p for p in mine if RR.on_credited_store(p.get("url"), program, None, P.ALL_PRODUCTS) and not p.get("no_store")]
    leave = [p for p in mine if p not in take]
    print(f"{brand}: {len(mine)} rival records; {len(take)} on {store} become ours under {program}; {len(leave)} stay tracked"
          + (": " + ", ".join(f"{p['slug']} ({host(p.get('url')) or 'no url'})" for p in leave) if leave else ""))
    for p in take:
        print(f"  + {p['slug']}: {p['name']} ({p.get('url')})")
    if dry or not take:
        return 0
    today = dt.date.today().isoformat()
    with repolock.hold("onboard"):
        lines = PRODUCTS_PY.read_text().split("\n")
        want = {p["slug"]: promote(p, program, today) for p in take}
        done = set()
        for i, l in enumerate(lines):
            m = re.match(r'''\{"slug": ["']([^"']+)["']''', l)
            if m and m.group(1) in want and l.rstrip().endswith(","):
                lines[i] = record_line(want[m.group(1)])
                done.add(m.group(1))
        if done != set(want):
            raise SystemExit(f"records not found as one line in src/products.py: {sorted(set(want) - done)}")
        PRODUCTS_PY.write_text("\n".join(lines))
        n = rows_to_ours(done)
        print(f"{len(done)} records now ours; {n} table rows now show our buy link")
        subprocess.run([sys.executable, "tools/images.py", *sorted(done)], cwd=ROOT)
        pagelist.fill(None)
        probs = pagelist.problems()
        for x in probs:
            print("  LIST", x)
    print("next: build, then follow one new /go/ link to the store (curl -sL) before you publish: it must land on the product, "
          "not a network error page; then commit and push (the inbox routine's publish)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
