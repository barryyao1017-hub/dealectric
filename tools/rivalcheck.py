#!/usr/bin/env python3.12
"""Rival records must point at a page where the product can be bought (Barry, 2026-12-07; follow-up to DLC-428/429).

Every track_only record carries one of two marks, and the build refuses one that carries neither:
  "buy_ok": "<date>"            a reader found this exact product with a price and a buy box at its url on that date;
  "no_store": "<date>: <why>"   nobody sells it new in the US (discontinued, EU-only, gone from every store): the build
                                drops its table rows and the page step writes it out of the page;
  "not_retail": "<date>: <how>" bought another way, with no store page to link: a subscription, a dealer or installer
                                quote, the used market, a factory option, parts sold separately. Its rows stay, unlinked,
                                and the page says how it is bought.
A rival of a brand we have a program with is refused by the build (Barry 12-08: it is ours; tools/onboard.py), unless
its record carries "program_uncredited": "<date>: <why>" (the program's store does not sell it).
The daily store check leaves no_store and not_retail records out of its reads except once a week (agentread.due), and flags one that
reads as buyable again.

    python3.12 tools/rivalcheck.py check SLUG [SLUG ...]     # read each url with a Haiku agent on the reader brief;
                                                            # buy_ok when it is this product with a price, else exit 1
    python3.12 tools/rivalcheck.py nostore SLUG --why "..."  # mark a record no_store
    python3.12 tools/rivalcheck.py notretail SLUG --why "..."  # mark a record not_retail (how it is bought)
    python3.12 tools/rivalcheck.py seturl SLUG URL           # point a record at a new page (then run check)
    python3.12 tools/rivalcheck.py stamp --day D             # buy_ok for every rival a day's agent reads found buyable
    python3.12 tools/rivalcheck.py missing                   # rival records with neither mark (what the build refuses)

Writes to src/products.py: run under the repo lock, e.g. python3.12 tools/repolock.py run rivals -- python3.12 tools/rivalcheck.py ...
"""
from __future__ import annotations

import datetime as dt
import importlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tools" / "storecheck"))
sys.path.insert(0, str(ROOT / "tools" / "upkeep"))
import apply as A  # noqa: E402  (tools/upkeep/apply.py: record_span, _set)
import agentread as AR  # noqa: E402

PRODUCTS_PY = ROOT / "src" / "products.py"


def opt(argv, k, default=None):
    return argv[argv.index(k) + 1] if k in argv else default


def today() -> str:
    return dt.date.today().isoformat()


def rivals() -> dict:
    import products
    importlib.reload(products)
    return {p["slug"]: p for p in getattr(products, "ALL_PRODUCTS", products.PRODUCTS)
            if p.get("track_only") and p["slug"] not in products.RETIRED}


def write(slug: str, **kv) -> None:
    txt = PRODUCTS_PY.read_text()
    a, b = A.record_span(txt, slug)
    block = txt[a:b]
    for k, v in kv.items():
        block = A._set(block, k, v)
    PRODUCTS_PY.write_text(txt[:a] + block + txt[b:])


def buyable(r: dict) -> bool:
    return r.get("identity") == "match" and AR.money(r.get("price")) is not None and r.get("usd_us_store") is not False


def cmd_check(argv) -> int:
    slugs = [a for a in argv if not a.startswith("--")]
    rv = rivals()
    ps = [rv[s] for s in slugs if s in rv and rv[s].get("url")]
    if not ps:
        raise SystemExit("no rival record with a url among " + ", ".join(slugs))
    d = AR.day_dir(today())
    (d / "rivalcheck").mkdir(parents=True, exist_ok=True)
    name = f"b{len(list((d / 'rivalcheck').glob('b[0-9][0-9][0-9].json'))) + 1:03d}"
    AR.run_batch(d, name, [AR.item(p) for p in ps], AR.MODEL, "rivalcheck")
    got = AR.results(d, {p["slug"] for p in ps}, "rivalcheck")
    bad = 0
    for p in ps:
        r = got.get(p["slug"])
        if r and buyable(r):
            write(p["slug"], buy_ok=today(), no_store=None, not_retail=None)
            print(f"{p['slug']}: buy_ok (${AR.money(r['price'])} at {p['url']})")
        else:
            bad += 1
            why = (f"{r.get('identity')}: {r.get('identity_note') or r.get('evidence') or ''}" if r else "the reader gave no answer")[:300]
            print(f"{p['slug']}: NOT BUYABLE at {p['url']} ({why}). Find a US page that sells this exact product "
                  f"(the maker's store first, then a major retailer) and run seturl + check, or mark it: nostore {p['slug']} --why \"...\"")
    return 1 if bad else 0


def cmd_nostore(argv) -> int:
    slug, why = argv[0], opt(argv, "--why")
    if not why:
        raise SystemExit("--why is required")
    write(slug, no_store=f"{today()}: {why}", buy_ok=None, not_retail=None)
    print(f"{slug}: no_store ({why})")
    return 0


def cmd_notretail(argv) -> int:
    slug, why = argv[0], opt(argv, "--why")
    if not why:
        raise SystemExit("--why is required (how it is bought: \"a subscription bought in iCloud settings\", \"dealer quote\")")
    write(slug, not_retail=f"{today()}: {why}", buy_ok=None, no_store=None)
    print(f"{slug}: not_retail ({why})")
    return 0


def cmd_seturl(argv) -> int:
    slug, url = argv[0], argv[1]
    write(slug, url=url, buy_ok=None)
    print(f"{slug}: url {url} (now run: check {slug})")
    return 0


def cmd_stamp(argv) -> int:
    day = opt(argv, "--day") or today()
    rv = rivals()
    rows = {}
    f = AR.day_dir(day) / "agent-reads.jsonl"
    for line in f.open():
        if line.strip():
            r = json.loads(line)
            rows[r["slug"]] = r
    n = 0
    for s, p in rv.items():
        if not p.get("buy_ok") and not p.get("no_store") and not p.get("not_retail") and s in rows and buyable(rows[s]):
            write(s, buy_ok=day)
            n += 1
    print(f"buy_ok stamped on {n} rival records from {day}'s agent reads")
    return 0


def missing() -> list[str]:
    return sorted(s for s, p in rivals().items() if not p.get("buy_ok") and not p.get("no_store") and not p.get("not_retail"))


def cmd_missing(argv) -> int:
    m = missing()
    print(f"{len(m)} rival records with none of buy_ok, no_store, not_retail" + (": " + ", ".join(m) if m else ""))
    return 1 if m else 0


if __name__ == "__main__":
    cmds = {"check": cmd_check, "nostore": cmd_nostore, "notretail": cmd_notretail, "seturl": cmd_seturl, "stamp": cmd_stamp, "missing": cmd_missing}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds:
        print(__doc__)
        sys.exit(2)
    sys.exit(cmds[sys.argv[1]](sys.argv[2:]))
