#!/usr/bin/env python3.12
"""Brand flow, step 2: which advertisers are electronics brands, and what they sell.

Every US-serving advertiser in the supply map that has no verdict yet goes to the worker's gather tier in batches
(name, site, the network's category and description; no browsing). Advertisers the model does not know ("unsure") get
a second pass in small batches with web access, to read the store's home page. Verdicts are kept in
growth/brandflow/classified.json by "<net>:<id>" and are not asked again for RECHECK_DAYS.

    python3.12 tools/brandflow/classify.py run [--limit N]     # N = most advertisers to classify this run
    python3.12 tools/brandflow/classify.py show                # electronics brands by product category

Verdict: {e: yes|no|unsure, kind: brand|retailer|other, brand, cats: [category slugs], price: typical USD, day}.
"""
from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

FILE = C.DATA / "classified.json"
BATCH, BATCH_WEB = 60, 12
RECHECK_DAYS = 180

PROMPT = """You are sorting affiliate-network advertisers for a US shopping site that covers consumer electronics only:
anything a shopper plugs in, charges, or powers with a battery, and its accessories (power stations, chargers, cables,
audio, cameras, computers and peripherals, smart home, wearables, e-bikes and scooters, 3D printers, drones, projectors,
networking gear, car electronics, batteries, solar, small electric appliances, tools with a motor or battery).

For each advertiser below decide:
- "e": "yes" when its main business is making or selling consumer electronics as defined above; "no" when it is not
  (clothing, food, travel, finance, software or subscriptions with no hardware, services, B2B-only); "unsure" when you
  do not know this company from its name and site (do not guess from the name alone).
- "kind": "brand" (sells mainly its own brand's products from its own store), "retailer" (a shop or marketplace selling
  many brands), or "other".
- "brand": the brand name as shoppers write it.
- "cats": for e=yes, up to 4 product categories it mainly sells, most important first, as kebab-case singular slugs.
  Use a slug from this list when one fits, otherwise write a new specific slug (e.g. "robot-vacuum", "e-bike",
  "gaming-mouse"; never a broad one like "electronics" or "accessory"):
  %(known)s
- "price": for e=yes, the typical price in US dollars of the product it sells most (a number).
%(web)s
Advertisers (key | name | site | network category | description):
%(rows)s

Answer with one JSON object only:
{"rows": [{"k": "<key>", "e": "yes|no|unsure", "kind": "brand|retailer|other", "brand": "<name>", "cats": ["<slug>"], "price": <number or null>}]}
Every key above must appear once."""
WEB = ("You have web access: open each advertiser's site (and search its name if the site does not load) before "
       "deciding. Answer \"unsure\" only when the site is dead or shows nothing for sale.\n")


def known_slugs() -> list[str]:
    s = []
    for c in C.clusters().values():
        s += c["categories"]
    return sorted(set(s))


def todo(rows: list[dict], done: dict) -> list[dict]:
    out = []
    for r in rows:
        if not r["us"]:
            continue
        v = done.get(C.key(r))
        if v and (C.dt.date.today() - C.dt.date.fromisoformat(v["day"])).days < RECHECK_DAYS:
            continue
        out.append(r)
    return out


def _line(r: dict) -> str:
    return f"{C.key(r)} | {r['name']} | {r.get('url') or ''} | {'; '.join(r.get('cats') or [])[:120]} | {(r.get('desc') or '')[:240]}"


def _ask(rows: list[dict], web: bool) -> dict:
    import abpage
    p = PROMPT % {"known": ", ".join(known_slugs()), "web": WEB if web else "", "rows": "\n".join(_line(r) for r in rows)}
    out = abpage.claude(p, tools=web, timeout=2400, tier="gather", label="brandflow-classify" + ("-web" if web else ""))
    got = {}
    for x in out.get("rows") or []:
        if isinstance(x, dict) and x.get("k") and x.get("e") in ("yes", "no", "unsure"):
            got[x["k"]] = {"e": x["e"], "kind": x.get("kind") or "other", "brand": x.get("brand") or "",
                           "cats": [c for c in (x.get("cats") or []) if isinstance(c, str)][:4],
                           "price": x.get("price") if isinstance(x.get("price"), (int, float)) else None,
                           "day": C.today(), "by": (out.get("_meta") or {}).get("model", ""), "web": web}
    if not got:
        print(f"[classify] a batch of {len(rows)} came back empty: {str(out.get('reason') or out.get('raw') or '')[:160]}", flush=True)
    return got


def run(limit: int | None = None, workers: int = 6) -> dict:
    done = C.jload(FILE, {}) or {}
    rows = todo(C.supply_rows(), done)[: limit or None]
    batches = [rows[i:i + BATCH] for i in range(0, len(rows), BATCH)]
    n1 = 0
    with ThreadPoolExecutor(workers) as ex:
        for got in ex.map(lambda b: _ask(b, False), batches):
            done.update(got)
            n1 += len(got)
            C.jsave(FILE, done)
    by_key = {C.key(r): r for r in C.supply_rows()}
    unsure = [by_key[k] for k, v in done.items() if v["e"] == "unsure" and not v.get("web") and k in by_key]
    wb = [unsure[i:i + BATCH_WEB] for i in range(0, len(unsure), BATCH_WEB)]
    n2 = 0
    with ThreadPoolExecutor(workers) as ex:
        for got in ex.map(lambda b: _ask(b, True), wb):
            done.update(got)
            n2 += len(got)
            C.jsave(FILE, done)
    return {"asked": len(rows), "answered": n1, "unsure_read_on_the_web": n2,
            "electronics_brands": sum(v["e"] == "yes" and v["kind"] == "brand" for v in done.values()),
            "electronics_retailers": sum(v["e"] == "yes" and v["kind"] == "retailer" for v in done.values()),
            "still_unsure": sum(v["e"] == "unsure" for v in done.values())}


def brands() -> list[dict]:
    """Supply rows that are US electronics brands, each with its verdict under "v"."""
    done = C.jload(FILE, {}) or {}
    out = []
    for r in C.supply_rows():
        v = done.get(C.key(r))
        if r["us"] and v and v["e"] == "yes" and v["kind"] == "brand":
            out.append({**r, "v": v})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "show"])
    ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    if a.cmd == "run":
        print(json.dumps(run(a.limit), indent=1))
        return 0
    by: dict = {}
    for b in brands():
        for c in b["v"]["cats"][:2]:
            by.setdefault(c, []).append(f"{b['v']['brand'] or b['name']} ({b['net']} {b['status']})")
    for c, names in sorted(by.items(), key=lambda x: -len(x[1])):
        print(f"{len(names):3d} {c}: {', '.join(names[:12])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
