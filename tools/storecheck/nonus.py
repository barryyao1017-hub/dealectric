#!/usr/bin/env python3.12
"""Non-US answers are not facts for US pages (Barry 2026-12-11, the Mac in Tokyo).

When the Agent Chrome's connection is outside the US, some stores send it to their local shop (us.store.bambulab.com ->
jp.store.bambulab.com, us.ugreen.com -> ugreen.jp, torraslife.com -> torras.co.jp, ...) or price the US domain in the
local currency (Shopify Markets: AURZEN, Oscal, Yaber at ~150x the record's dollar price). The cart test follows the
same redirect. So settle drops, as if unanswered:
  - a read that landed on a non-US store host, or whose price is in another currency (20x off the record);
  - an agent read whose usd_us_store is false (its stock is the local shop's, not the US store's);
  - every cart answer for a store host whose reads landed on a non-US host today, or whose cart total is 20x off.
Nothing changes in the record or the code for those: the pages keep the last US facts and passing dates.

    python3.12 tools/storecheck/nonus.py [--day D]     lists what today's settle will drop
"""
from __future__ import annotations

import json
import re
import sys
from urllib.parse import urlparse

NON_US_HOST = re.compile(r"(^|\.)(jp|uk|eu|de|fr|au|ca|kr|cn|hk|tw|sg|es|it|nl)\.|\.(jp|uk|de|fr|au|ca|kr|cn|tw|sg|es|it|nl)$"
                         r"|\.co\.(jp|uk|kr)$|\.com\.(au|cn|hk|tw|sg)$|wubenjp\.")
NON_US_PATH = re.compile(r"^/((ja|jp|uk|eu|de|fr)|[a-z]{2}-(?!us(/|$))[a-z]{2})(/|$)", re.I)   # /jp/, /en-jp/, /ja-jp/; never /en-us/


def host(u: str | None) -> str:
    return (urlparse(u or "").netloc or "").lower()


def non_us_url(u: str | None) -> bool:
    p = urlparse(u or "")
    h = (p.netloc or "").lower()
    if not h or h == "chromewebdata" or h.endswith("amazon.com"):
        return False
    return bool(NON_US_HOST.search(h) or NON_US_PATH.match(p.path or ""))


def _ratio(x, base) -> float | None:
    try:
        x, base = float(x), float(base)
    except (TypeError, ValueError):
        return None
    return x / base if x > 0 and base > 0 else None


def foreign_price(x, rec_price) -> bool:
    r = _ratio(x, rec_price)
    return r is not None and (r > 20 or r < 0.05)


def read_why(r: dict, rec: dict | None) -> str | None:
    if r.get("kind") == "amazon":
        return None
    if non_us_url(r.get("final_url")):
        return f"landed on {host(r.get('final_url'))}"
    if rec and foreign_price(r.get("v_price"), rec.get("price")):
        return f"priced {r.get('v_price')} against the record's ${rec.get('price')} (another currency)"
    return None


def quarantine(reads: dict, recs: dict, agent: dict | None = None) -> tuple[dict, set]:
    """{slug: why} for reads that are not US facts, and the store hosts whose cart answers are not US answers."""
    out, hosts = {}, set()
    for s, r in reads.items():
        w = read_why(r, recs.get(s))
        if w:
            out[s] = w
            if non_us_url(r.get("final_url")):
                hosts.add(host(r.get("url")))
                hosts.add(host(r.get("final_url")))
    for s, x in (agent or {}).items():
        if x.get("non_us") and s not in out:
            out[s] = "the agent could read only a non-US store or currency"
    return out, hosts


def row_non_us(row: dict, hosts: set, recs_by_url: dict) -> bool:
    if host(row.get("url")) in hosts or (row.get("store") or "").lower() in hosts:
        return True
    rec = recs_by_url.get(row.get("url"))
    return bool(rec and foreign_price(row.get("subtotal"), rec.get("price")))


def main(argv: list[str]) -> int:
    import datetime as dt
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root / "src"))
    import products as P
    day = argv[argv.index("--day") + 1] if "--day" in argv else dt.date.today().isoformat()
    recs = {p["slug"]: p for p in P.ALL_PRODUCTS}
    reads = {}
    f = root / "growth" / "stock" / day / "reads.jsonl"
    for line in f.open() if f.exists() else []:
        if line.strip():
            r = json.loads(line)
            reads.setdefault(r["slug"], r)
    q, hosts = quarantine(reads, recs)
    for s, w in sorted(q.items()):
        print(f"{s}: {w}")
    print(f"{len(q)} reads dropped; cart answers dropped for {sorted(h for h in hosts if h)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
