#!/usr/bin/env python3.12
"""Change a product's price, stock or ship date, and reread every page that names it (Barry, 2026-12-03).

The one way to change a product fact outside the daily store check (a session fixing a price by hand, a sale that
ended, a listing that sold out). It edits the record in src/products.py, then sends every hand-written page the page
index lists for the product (comparison pages, buy boxes, the record's own prose) to the page step at once, the same
whole-page reread the store check uses, and marks the product in the facts snapshot so the next build does not queue
the same pages again (src/facts.py). A record edited by hand without this command is still caught: the next build sees
the change and queues those pages for the store check's page step, but only this command fixes them right away.

    python3.12 tools/setfact.py SLUG --price 289.99 [--list-price 329.99|none] --why "sale ended; store reads $289.99 on 12-02"
    python3.12 tools/setfact.py SLUG --stock sold|in [--preorder "mid-January 2027"|none] --why "..."
    options: --queue-only   (edit the record and queue the pages for the next store check instead of rereading now)
             --build        (rebuild docs/ afterwards; commit src/, docs/ and growth/stock/ together yourself)

Amazon listings (program "amazon:us") take their price from tools/amzprice.py's daily read, not from here.
"""
from __future__ import annotations

import datetime as dt
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
import repolock  # noqa: E402

_spec = importlib.util.spec_from_file_location("upkeep_run", ROOT / "tools" / "upkeep" / "run.py")
U = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(U)   # A = tools/upkeep/apply.py (record editing), G = tools/upkeep/pages.py (page step)


def opt(argv, name):
    return argv[argv.index(name) + 1] if name in argv else None


def record(slug: str) -> dict:
    out = subprocess.run([sys.executable, "-c", f"import sys; sys.path.insert(0, 'src'); import products, json; "
                          f"print(json.dumps([p for p in products.ALL_PRODUCTS if p['slug'] == {slug!r}], default=str))"],
                         cwd=ROOT, capture_output=True, text=True, check=True).stdout
    found = json.loads(out)
    if not found:
        raise SystemExit(f"no product record {slug!r} in src/products.py")
    return found[0]


def main(argv: list[str]) -> int:
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    slug, why = argv[0], opt(argv, "--why")
    if not why:
        raise SystemExit("--why is required: what the store showed and when (it goes to the page step)")
    today = dt.date.today().isoformat()
    with repolock.hold("setfact"):
        p = record(slug)
        if str(p.get("program", "")).startswith("amazon") and (opt(argv, "--price") or opt(argv, "--list-price")):
            raise SystemExit("Amazon listings take their price from tools/amzprice.py's daily read; change src/amazon_prices.json there")
        txt = U.A.PRODUCTS_PY.read_text()
        a, b = U.A.record_span(txt, slug)
        block = new = txt[a:b]
        changes: list[str] = []
        if opt(argv, "--price"):
            v = round(float(opt(argv, "--price")), 2)
            if p.get("price") is None or abs(float(p["price"]) - v) >= 0.005:
                new = U.A._set(new, "price", v)
                changes.append(f"price: {p.get('price')} → {v}")
        if opt(argv, "--list-price"):
            raw = opt(argv, "--list-price")
            v = None if raw == "none" else round(float(raw), 2)
            if p.get("list_price") != v:
                new = U.A._set(new, "list_price", v)
                changes.append(f"list price: {p.get('list_price')} → {v}")
        if opt(argv, "--stock"):
            now_in = opt(argv, "--stock") == "in"
            was_in = p.get("in_stock", True) is not False
            if now_in != was_in:
                new = U.A._set(new, "in_stock", None if now_in else False)
                changes.append(f"stock: {'in stock' if was_in else 'sold out'} → {'in stock' if now_in else 'sold out'}")
        if opt(argv, "--preorder"):
            raw = opt(argv, "--preorder")
            v = None if raw == "none" else raw
            if (p.get("preorder") or None) != v:
                new = U.A._set(new, "preorder", v)
                changes.append(f"ship date: {p.get('preorder') or 'ships now'} → {v or 'ships now'}")
        if not changes:
            print(f"{slug}: the record already says that; nothing changed")
            return 0
        # 12-31: the store check's managed line "Checked <date> on <store>: sold out." stood under a record just set to
        # pre-order, and a cart total measured at the old price stayed on after a price change; both contradicted the page
        fresh = {**p, **{k: v for k, v in (("in_stock", None if opt(argv, "--stock") == "in" else False),) if opt(argv, "--stock")}}
        if opt(argv, "--preorder"):
            fresh["preorder"] = None if opt(argv, "--preorder") == "none" else opt(argv, "--preorder")
        if opt(argv, "--stock") or opt(argv, "--preorder"):
            body = ("sold out." if fresh.get("in_stock") is False else
                    f"pre-order; the page says ships {fresh['preorder']}." if fresh.get("preorder") else
                    "ships now (no pre-order label or ship date on the page).")
            line = f"Checked {today} on {U.A.store_name(p)}: {body}"
            new = U.A.MANAGED_LIT.sub(lambda m: (", " if m.group(0).startswith(",") else "") + repr(line), new, count=1)
        if opt(argv, "--price") and (p.get("deal") or {}).get("auto_total") and any(c.startswith("price:") for c in changes):
            new = U.A.DEAL.sub("", new, count=1)
            changes.append(f"automatic cart discount removed (${p['deal']['auto_total']} was measured at the old price)")
        new = re.sub(r'"verified": [\'"][\d-]+[\'"]', f'"verified": {today!r}', new, count=1)
        U.A.PRODUCTS_PY.write_text(txt[:a] + new + txt[b:])
        changes = [f"{c} ({why})" for c in changes]
        print(f"{slug}: " + "; ".join(changes))

        index = json.loads((ROOT / "growth" / "stock" / "page-index.json").read_text())
        pages = U.G.targets({slug: changes}, index)
        print(f"{len(pages)} hand-written pages name it: " + ", ".join(sorted(k[2] for k in pages)))
        if "--queue-only" in argv:
            import facts
            facts.enqueue({slug: changes}, index, today)
            print("queued for the store check's page step (growth/stock/pending-pages.json)")
        else:
            rep = U.G.run({slug: changes}, index, max_pages=None)
            for x in rep["pages"]:
                print(f"  edited {x['page']} ({x['source']}): {x['edits']} edits" + (f"; skipped {x['skipped']}" if x["skipped"] else ""))
                for e in x["log"]:
                    print(f"      - {e['old'][:140]!r}\n      + {e['new'][:140]!r}")
            for x in rep["failed"]:
                print(f"  FAILED {x['page']}: {x['why']}")
            if rep["carry"]:   # a page whose edit failed waits in the queue like the store check's
                q = ROOT / "growth" / "stock" / "pending-pages.json"
                cur = json.loads(q.read_text()) if q.exists() else []
                q.write_text(json.dumps(cur + rep["carry"], indent=1, ensure_ascii=False) + "\n")
                print(f"  {len(rep['carry'])} pages left in the reread queue")
            untouched = len(pages) - len(rep["pages"]) - len(rep["failed"])
            if untouched:
                print(f"  {untouched} pages needed no change")
        m = subprocess.run([sys.executable, "src/facts.py", "mark", slug], cwd=ROOT, capture_output=True, text=True)
        print((m.stdout or m.stderr).strip())
        if "--build" in argv:
            r = subprocess.run([sys.executable, "src/build.py"], cwd=ROOT, capture_output=True, text=True)
            print("build: " + ("ok" if r.returncode == 0 else (r.stdout + r.stderr)[-800:]))
            if r.returncode:
                return 1
    print("next: build if you didn't (--build), check `git diff src/`, then commit src/, docs/, worker/src/ and growth/stock/ together")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
