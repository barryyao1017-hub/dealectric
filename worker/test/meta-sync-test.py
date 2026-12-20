#!/usr/bin/env python3.12
"""Checks worker/src/meta-sync.js (DLC-473) against the wipe-and-reload sync it replaced, on real past versions of
worker/src/dash-meta.json: after syncing version B on top of version A, the meta_* tables must hold exactly what the
old sync left, a repeat sync must write nothing, and a sync into empty tables must match too.

    python3.12 worker/test/meta-sync-test.py [N]    # N past versions of the file (default 12), from git
"""
import json, sqlite3, subprocess, sys, warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = """CREATE TABLE meta_pages (page TEXT PRIMARY KEY, kind TEXT, topic TEXT, experiment TEXT, hypothesis TEXT, batch TEXT, published TEXT, brand TEXT);
CREATE TABLE meta_brands (brand TEXT PRIMARY KEY, network TEXT, rate TEXT, topic TEXT, experiment TEXT, hypothesis TEXT, added TEXT);
CREATE TABLE meta_brand_alias (alias TEXT PRIMARY KEY, brand TEXT);
CREATE TABLE meta_offers (slug TEXT PRIMARY KEY, brand TEXT, page TEXT, network TEXT);"""
OLD = ["DELETE FROM meta_pages", "DELETE FROM meta_brands", "DELETE FROM meta_brand_alias", "DELETE FROM meta_offers",
       """INSERT OR REPLACE INTO meta_pages (page, kind, topic, experiment, hypothesis, batch, published, brand)
          SELECT json_extract(value, '$.page'), json_extract(value, '$.kind'), json_extract(value, '$.topic'),
                 json_extract(value, '$.experiment'), json_extract(value, '$.hypothesis'), json_extract(value, '$.batch'),
                 json_extract(value, '$.published'), json_extract(value, '$.brand') FROM json_each(?1, '$.pages')""",
       """INSERT OR REPLACE INTO meta_brands (brand, network, rate, topic, experiment, hypothesis, added)
          SELECT json_extract(value, '$.brand'), json_extract(value, '$.network'), json_extract(value, '$.rate'),
                 json_extract(value, '$.topic'), json_extract(value, '$.experiment'), json_extract(value, '$.hypothesis'),
                 json_extract(value, '$.added') FROM json_each(?1, '$.brands')""",
       """INSERT OR IGNORE INTO meta_brand_alias (alias, brand)
          SELECT a.value, json_extract(b.value, '$.brand') FROM json_each(?1, '$.brands') b, json_each(b.value, '$.aliases') a""",
       """INSERT OR REPLACE INTO meta_offers (slug, brand, page, network)
          SELECT json_extract(value, '$.slug'), json_extract(value, '$.brand'), json_extract(value, '$.page'),
                 json_extract(value, '$.network') FROM json_each(?1, '$.offers')"""]
NEW = json.loads(subprocess.run(["node", "--input-type=module", "-e",
    "import {META_SQL} from './worker/src/meta-sync.js'; console.log(JSON.stringify(META_SQL))"],
    cwd=ROOT, capture_output=True, text=True, check=True).stdout)


def db():
    c = sqlite3.connect(":memory:")
    c.executescript(SCHEMA)
    return c


def sync(c, stmts, text):
    before = c.total_changes
    for s in stmts:
        c.execute(s, (text,) if "?1" in s else ())
    return c.total_changes - before


def dump(c):
    return {t: sorted(c.execute(f"SELECT * FROM {t}").fetchall(), key=repr)
            for t in ("meta_pages", "meta_brands", "meta_brand_alias", "meta_offers")}


n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
revs = subprocess.run(["git", "log", "--format=%h", f"-n{n}", "--", "worker/src/dash-meta.json"], cwd=ROOT,
                      capture_output=True, text=True, check=True).stdout.split()[::-1]
texts = [subprocess.run(["git", "show", f"{r}:worker/src/dash-meta.json"], cwd=ROOT, capture_output=True, text=True,
                        check=True).stdout for r in revs] + [(ROOT / "worker/src/dash-meta.json").read_text()]
bad = 0
for i in range(1, len(texts)):
    a, b = texts[i - 1], texts[i]
    old, new = db(), db()
    sync(old, OLD, a); sync(new, OLD, a)
    w_old = sync(old, OLD, b)
    w_new = sync(new, NEW, b)
    again = sync(new, NEW, b)
    empty = db(); sync(empty, NEW, b)
    ok = dump(old) == dump(new) == dump(empty) and again == 0
    bad += not ok
    print(f"{(revs + ['work'])[i]}: {'ok ' if ok else 'BAD'} rows written old {w_old:5d}, new {w_new:4d}, repeat {again}")
print("all equal" if not bad else f"{bad} differ")
sys.exit(1 if bad else 0)
