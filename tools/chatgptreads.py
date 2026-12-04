#!/usr/bin/env python3.12
"""Keep ChatGPT's page reads past Cloudflare's ~8-day retention: one row per day and page (DLC-375, 2026-12-04).

    python3.12 tools/chatgptreads.py             # store every complete UTC day of the last 7 not yet stored
    python3.12 tools/chatgptreads.py --summary   # also print yesterday's outside reads by brand

ChatGPT-User fetches (a chat reading one of our pages while it answers) live only in Cloudflare, which keeps about eight
days; D1 holds only the /go/ reads. The Black Friday read (11-28) found these reads track orders far better than buy-link
clicks (BLUETTI r 0.39, ALLPOWERS 0.57, clicks ~0.1), so the daily update needs them per brand for longer than a week.

Each day is pulled with tools/fetchwho.py (Cloudflare-verified ChatGPT-User fetches, classed ours / outside /
outside-likely / ambiguous against our own chat log) and appended to growth/focus/crawls/chatgpt-reads.jsonl:
    {"day": "2026-12-02", "path": "/bluetti-elite-200-v2", "brands": ["BLUETTI"], "n": 3,
     "ours": 0, "outside": 1, "outside_likely": 2, "ambiguous": 0}
Brands: a product page or /go/ link names its record's brand; any other page names the brands of the products it lists
(growth/stock/page-index.json). A day is written once, complete, and never rewritten.
"""
from __future__ import annotations

import argparse
import collections
import datetime as dt
import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
LOG = REPO / "growth" / "focus" / "crawls" / "chatgpt-reads.jsonl"
PAGE_INDEX = REPO / "growth" / "stock" / "page-index.json"
KEEP_DAYS = 7   # Cloudflare's retention is ~8 days; the oldest day may already be partial, so stay inside it
CLASSES = {"ours": "ours", "ours (hook)": "ours", "ours (mtime)": "ours", "outside": "outside",
           "outside-likely": "outside_likely", "ambiguous": "ambiguous"}


def stored_days() -> set[str]:
    if not LOG.exists():
        return set()
    return {json.loads(x)["day"] for x in LOG.read_text().splitlines() if x.strip()}


def brand_map() -> dict[str, list[str]]:
    """page path -> brands of the products it shows; /<slug> and /go/<slug> of a product -> its brand."""
    sys.path.insert(0, str(REPO / "src"))
    import products  # noqa: PLC0415
    brand_of = {p["slug"]: p["brand"] for p in products.PRODUCTS}
    pages: dict[str, set[str]] = collections.defaultdict(set)
    for slug, b in brand_of.items():
        pages[f"/{slug}"].add(b)
        pages[f"/go/{slug}"].add(b)
    try:
        idx = json.loads(PAGE_INDEX.read_text())["products"]
        for slug, uses in idx.items():
            for u in uses:
                if slug in brand_of:
                    pages[u["page"]].add(brand_of[slug])
    except (OSError, KeyError, ValueError):
        pass
    return {k: sorted(v) for k, v in pages.items()}


def pull(day: str) -> list[dict]:
    nxt = (dt.date.fromisoformat(day) + dt.timedelta(days=1)).isoformat()
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "fw.json"
        r = subprocess.run([sys.executable, str(REPO / "tools" / "fetchwho.py"), "--since", day, "--until", nxt,
                            "--no-d1", "--json", str(out)], cwd=REPO, capture_output=True, text=True, timeout=900)
        if r.returncode or not out.exists():
            raise RuntimeError(f"fetchwho failed for {day}: {(r.stderr or r.stdout)[-300:]}")
        rows = json.loads(out.read_text()).get("cloudflare") or []
    return [x for x in rows if x.get("bot") == "ChatGPT-User" and x.get("verified") == "AI Assistant"
            and str(x.get("ts", ""))[:10] == day]


def aggregate(day: str, rows: list[dict], brands: dict[str, list[str]]) -> list[dict]:
    agg: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for x in rows:
        path = (x.get("path") or "/").split("?")[0].rstrip("/") or "/"
        n = int(x.get("n") or 1)
        agg[path]["n"] += n
        agg[path][CLASSES.get(x.get("cls") or "", "ambiguous")] += n
    return [{"day": day, "path": p, "brands": brands.get(p, []), "n": c["n"], "ours": c["ours"], "outside": c["outside"],
             "outside_likely": c["outside_likely"], "ambiguous": c["ambiguous"]} for p, c in sorted(agg.items())]


def store(days: int = KEEP_DAYS) -> list[str]:
    """Append every complete UTC day of the last `days` not yet stored. Returns the days written."""
    have = stored_days()
    today = dt.datetime.now(dt.timezone.utc).date()
    todo = [(today - dt.timedelta(days=k)).isoformat() for k in range(days, 0, -1)]
    todo = [d for d in todo if d not in have]
    if not todo:
        return []
    brands = brand_map()
    LOG.parent.mkdir(parents=True, exist_ok=True)
    done = []
    for day in todo:
        rows = aggregate(day, pull(day), brands)
        if not rows:   # an empty day is more likely a failed pull than no reads at all: leave it for the next run
            print(f"chatgptreads: no ChatGPT-User rows for {day}; not stored", file=sys.stderr)
            continue
        with LOG.open("a") as f:
            f.write("".join(json.dumps(r) + "\n" for r in rows))
        done.append(day)
    return done


def by_brand(day: str, outside_only: bool = True) -> collections.Counter:
    """Reads per brand on one stored day (outside + outside-likely by default). A page showing several brands counts
    once for each."""
    c: collections.Counter = collections.Counter()
    if not LOG.exists():
        return c
    for line in LOG.read_text().splitlines():
        r = json.loads(line)
        if r["day"] != day:
            continue
        k = r["outside"] + r["outside_likely"] if outside_only else r["n"]
        for b in r["brands"] or ["(no product)"]:
            c[b] += k
    return c


def summary(day: str | None = None) -> str:
    day = day or (dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1)).isoformat()
    c = by_brand(day)
    if not c:
        return f"no reads stored for {day}"
    total = sum(r["outside"] + r["outside_likely"] for r in map(json.loads, LOG.read_text().splitlines()) if r["day"] == day)
    top = ", ".join(f"{b} {k}" for b, k in c.most_common(8) if k)
    return f"{day} UTC: {total} outside reads; by brand (a page with several brands counts for each): {top}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--days", type=int, default=KEEP_DAYS)
    ap.add_argument("--summary", action="store_true")
    a = ap.parse_args()
    done = store(a.days)
    print(f"chatgptreads: stored {', '.join(done) if done else 'nothing new'} -> {LOG.relative_to(REPO)}")
    if a.summary:
        print(summary())
    return 0


if __name__ == "__main__":
    sys.exit(main())
