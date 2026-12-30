#!/usr/bin/env python3.12
"""Kit pages (DLC-223, Barry 2026-11-10): the research method of tools/abpage.py, aimed at "what do I need for X"
questions whose answer is a bundle, sold behind one link that opens a filled cart (src/kits.py, tools/kitcheck.py).

Barry: the kit is worth handing over only when picking the set takes real knowledge. So the five research angles are
about what makes a set work (sizing, compatibility, traps), what our stores can put in one cart, and what the shopper
would otherwise assemble; the composer picks the one fact no result ChatGPT got states and builds the page and the kit
around it. Research runs on abpage.MODELS (Opus 5.6 high).

    python3.12 tools/kitpage.py harvest <slug>... --runs <run id>
    python3.12 tools/kitpage.py research <slug>...
    python3.12 tools/kitpage.py apply <slug>... [--local]   kit -> src/kits.py, cart test, page -> src/gaps.py, build, gate
Files per page: growth/focus/ab/<slug>/ (harvest.json, angle-K*.json, compose.json, verify.json, draft.json).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src"), str(ROOT / "growth/evals")]
import abpage as A  # noqa: E402
import repolock  # noqa: E402

KIT_ANGLES = {
    "K1": ("Sizing", "The numbers that decide each item of the kit for this need: watt-hours against the actual load and "
           "hours, panel watts against refill time, storage against retention, wattage against a circuit or port limit. "
           "Each figure from the maker's spec or a named measurement, with the one-line arithmetic."),
    "K2": ("Compatibility", "Exact pairings between the kit's items: connectors, voltages, protocols, firmware, mounts, "
           "generations, input windows. Which model works with which, from the makers' own documents, and the "
           "exclusions they state. This is where a wrong set fails."),
    "K3": ("Traps", "The combinations shoppers get wrong for this need and what happens (it won't charge, it trips, it "
           "voids the warranty, it is unsafe, it needs an adapter nobody mentions), each from a maker document, a named "
           "reviewer, or a forum thread with the date and how many people report it."),
    "K4": ("Carts", "Which approved stores (list below) can put two or more of the kit's items in ONE cart: the brand's "
           "own US store (same Shopify store) or Amazon. For each candidate cart: the products with their store URL, "
           "today's price, whether the brand already sells the same combination as a bundle SKU (and its price: if it "
           "is cheaper than the items bought separately, that bundle SKU is the item to use) and any free gift. Use "
           "storecheck.py for Shopify stores."),
    "K5": ("What else is out there", "The kits and product sets the shopper would otherwise assemble: what ChatGPT's "
           "answer recommended, what the cited rival pages list, the big brands' own bundles, each priced today from the "
           "maker or the retailer shown, and where each set falls short for this need."),
}


def kit_angle_prompt(slug: str, letter: str, h: dict, query: str) -> str:
    name, what = KIT_ANGLES[letter]
    return "\n\n".join([
        A.COMMON_RULES.replace("TOOLS", str(ROOT / "tools")),
        f"## Your job: research ONE angle, \"{letter}. {name}\", for the shopper question below\n{what}",
        "The shopper needs a SET of products that work together. The page this feeds will recommend one kit, sold as one "
        "link that fills one store's cart, and it must hold one fact about making the set work that none of the results "
        "ChatGPT got already states. Read the cited rival pages (and the top results) first, then research your angle, "
        "then judge how much your best finding would stand out against those pages.",
        f"## Today\n{A.today()}",
        f"## The shopper question\n{query}",
        "## What ChatGPT did with it (saved app chats)\n" + A._harvest_text(h),
        "## Approved programs (a kit's cart must be one of these stores, or Amazon)\n" + A._programs(),
        "## Products Dealectric already lists (slug | brand | category | program | name)\n" + A._ours_list(),
        """## Output JSON
{"angle": "%s",
 "gap": "<one sentence: 'No result ChatGPT got states <X>.' X is your angle's best finding>",
 "standout": <0-3: 0 = a cited rival already has it, 1 = rivals have part of it, 2 = new and useful, 3 = new and it decides the set>,
 "standout_why": "<which rival pages you compared against and what they lack>",
 "kit_items": ["<item type>: <brand model that fits, and why>", ...],
 "carts": [{"store": "<brand store or Amazon>", "items": ["<brand model> | <url> | <price today> | <date>"], "bundle_sku": "<the store's own bundle of these, with price, or none>"}],
 "findings": [{"product": "<brand model or 'general'>", "label": "<what>", "value": "<value with unit>", "source": "<url>", "source_title": "<title>", "read": "YYYY-MM-DD", "note": "<method, conditions, arithmetic>"}],
 "unsourced": ["<what you looked for and could not source>"]}""" % letter,
    ])


def kit_compose_prompt(slug: str, h: dict, query: str, angles: dict) -> str:
    base = A.compose_prompt(slug, h, query, angles, True)
    base = base.replace("Six research agents each researched one angle", "Five research agents each researched one angle "
                        "of making the set work (K1 sizing, K2 compatibility, K3 traps, K4 carts, K5 what else is out there)")
    base = base.replace("Angle F (category, priced) is not\nchosen as the angle; its rows and prices go in every page's table.",
                        "K4 and K5 are not chosen as the angle; they supply the kit and the table.")
    kit = """
## This page sells a KIT (DLC-223)
The answer to this question is a set of products. Build ONE kit: 2-5 items that together answer the need, every item
from ONE cart: the same approved brand's own US store (all items with that brand's program), or all items on Amazon
(program amazon:us, any brands). Never mix stores in one kit. Use products we already list where they fit; add product
records (in "products") for the others, each from the maker's page, with the store URL of the exact item. A kit item is
only in the kit because the need requires it: no padding. If the store sells the exact combination as its own bundle SKU
for less than the items, use that bundle SKU as one item and say so. If no single cart can hold 2+ items that honestly
fit, return status "skip" with the reason.
- kit: {"slug": "kit-<short need words>", "name": "<what the kit is for, 2-5 words, e.g. 'CPAP camping kit'>",
  "items": [{"slug": "<product slug>", "qty": 1, "option": "<variant words if the product page has options, e.g. '1 Set' or 'Black', else ''>",
  "role": "<the job this item does in the kit, with the deciding figure>"}]}
- The page's rows are the kit's items first (each its own row with the item's role in a column), then the alternatives
  the shopper would consider (other kits or the parts a rival recommends), so the table shows why this set works.
- answer: names the kit's items and carries the one fact that makes the set work (the angle's finding). The renderer puts
  the kit's single buy link, with what it costs through the link, under the H1. That link opens the store's product page
  with every item in the cart, never the checkout (Barry 12-30): never write that it "opens checkout"; put {kit:<kit slug>} once in "after"
  where the page explains the set ("The kit: ..." line).
- "must": phrases from the answer that carry the kit and its deciding fact."""
    return base.replace("## Today", kit + "\n\n## Today", 1).replace(
        '"angle": "<A-E>"', '"angle": "<K1-K3>"').replace(
        '"products": [', '"kit": {"slug", "name", "items": [...]},\n "products": [')


def compare_compose_prompt(slug: str, h: dict, query: str, angles: dict) -> str:
    base = kit_compose_prompt(slug, h, query, angles)
    i = base.index("## This page sells a KIT (DLC-223)")
    j = base.index("## Today", i)
    block = """## This page COMPARES BUNDLES (DLC-223, Barry 11-11)
The shopper needs a set of products. Build 2-4 kits that each answer the need for a DIFFERENT shopper situation (budget
vs capacity, portability vs runtime, older vs newer device, one user vs a family...), so the table shows a real
tradeoff and the shopper can find their own row. Rules:
- Every kit is ONE cart that pays Dealectric a commission: all items from one approved brand's own US store (same
  program, list below), or all items on Amazon (program amazon:us, any brands). Never mix stores inside a kit. Kits may
  come from different stores. Prefer brand stores over Amazon (higher commission, cart and code tested daily).
- 2-5 items per kit, each there because the need requires it; no padding. If the store sells the exact combination as
  one bundle SKU for less, use that SKU as one item and say so.
- kits: [{"slug": "kit-<short words>", "name": "<who it is for, 2-5 words>", "items": [{"slug", "qty", "option", "role"}]}],
  best overall first. Use products we list where they fit; add product records (in "products") for the others, each
  from the maker's page with the store URL of the exact item.
- page.rows: one row per kit, {"kit": "<kit slug>", "model": "<kit name>", "cells": {...}}, in the kits' order, then
  optionally 1-3 rows for sets the shopper would otherwise assemble that we don't sell ({"brand", "model", "url",
  "cells"} with cells.price dated). Columns carry the tradeoff: who each kit is for and the deciding figures.
- answer: names the best kit for most people and the one figure that decides between the kits, in the question's words.
- A kit's link opens the store's product page (or its cart page) with every item in the cart, never the checkout (Barry
  12-30): never write that it "opens checkout".
- after: put {kit:<slug>} once for each kit where the page explains who should pick it.
- "must": phrases from the answer carrying the best kit and the deciding figure.

"""
    return base[:i] + block + base[j:]


def research(slug: str, force: bool = False, compare: bool = False) -> dict:
    d = A.pdir(slug)
    if not force and (d / "draft.json").exists():
        return {"slug": slug, "status": "drafted (cached)"}
    h = A.jload(d / "harvest.json")
    if not h or not h["chats"]:
        return {"slug": slug, "status": "no harvest"}
    q = A.query_for(slug, h)
    todo = [x for x in KIT_ANGLES if force or not (d / f"angle-{x}.json").exists() or A.jload(d / f"angle-{x}.json", {}).get("status") == "error"]
    with cf.ThreadPoolExecutor(max_workers=len(KIT_ANGLES)) as ex:
        for x, out in zip(todo, ex.map(lambda x: A.claude(kit_angle_prompt(slug, x, h, q)), todo)):
            A.jsave(d / f"angle-{x}.json", out)
    angles = {x: {k: v for k, v in A.jload(d / f"angle-{x}.json", {}).items() if k != "_meta"} for x in KIT_ANGLES}
    if sum(1 for a in angles.values() if a.get("findings")) < 3:
        return {"slug": slug, "status": "error", "reason": "fewer than 3 angle reports came back"}
    comp = A.jload(d / "compose.json")
    if force or not comp or comp.get("status") not in ("ok", "skip"):
        comp = A.claude((compare_compose_prompt if compare else kit_compose_prompt)(slug, h, q, angles))
        A.jsave(d / "compose.json", comp)
    if comp.get("status") != "ok":
        return {"slug": slug, "status": comp.get("status"), "reason": comp.get("reason")}
    ver = A.jload(d / "verify.json")
    if force or not ver or not ver.get("draft"):
        ver = A.claude(A.verify_prompt({k: v for k, v in comp.items() if k != "_meta"}))
        A.jsave(d / "verify.json", ver)
    if not ver.get("draft"):
        return {"slug": slug, "status": "error", "reason": "verifier returned no draft"}
    draft = ver["draft"]
    draft.setdefault("kit", comp.get("kit"))
    if compare:
        draft.setdefault("kits", comp.get("kits"))
        draft["bundle_compare"] = True
    import products as P
    import gaps
    taken = {p["slug"] for p in P.PRODUCTS} | {g["slug"] for g in gaps.GAP_PAGES} | {p["slug"] for p in draft.get("products") or []}
    s2 = draft.get("slug") or ""
    if s2 in taken or not re.fullmatch(r"[a-z0-9-]{8,90}", s2):
        s2 = re.sub(r"[^a-z0-9]+", "-", (draft.get("page") or {}).get("title", "").split(":")[0].lower()).strip("-")[:80]
    draft.update({"status": "ok", "slug": s2, "new_page": True, "searched_as": h["searched_as"], "angle": comp.get("angle"),
                  "why_angle": comp.get("why_angle"), "query": q, "kit_page": True})
    A.jsave(d / "draft.json", draft)
    return {"slug": slug, "status": "drafted", "page": s2, "kit": (draft.get("kit") or {}).get("name")}


def draft_kits(draft: dict) -> list[dict]:
    return draft.get("kits") or ([draft["kit"]] if draft.get("kit") else [])


def kit_errors(draft: dict) -> list[str]:
    if draft.get("bundle_compare"):
        ks = draft.get("kits") or []
        errs = [] if 2 <= len(ks) <= 4 else [f"a bundle comparison needs 2-4 kits, has {len(ks)}"]
        rows = [r.get("kit") for r in (draft.get("page") or {}).get("rows") or [] if r.get("kit")]
        if rows[:len(ks)] != [k.get("slug") for k in ks]:
            errs.append("page.rows must start with one row per kit, in the kits' order")
        for k in ks:
            errs += [f"{k.get('slug')}: {e}" for e in one_kit_errors(draft, k)]
        return errs
    return one_kit_errors(draft, draft.get("kit") or {})


def one_kit_errors(draft: dict, k: dict) -> list[str]:
    import products as P
    errs = []
    if not re.fullmatch(r"kit-[a-z0-9-]{4,60}", k.get("slug") or ""):
        errs.append(f"kit slug {k.get('slug')!r} must look like kit-<words>")
    items = k.get("items") or []
    have = {p["slug"]: p for p in P.PRODUCTS + (draft.get("products") or [])}
    if len(items) < 2:
        p1 = have.get(items[0].get("slug")) if items else None
        name = f"{(p1 or {}).get('name', '')} {(p1 or {}).get('model', '')} {items[0].get('option', '') if items else ''}".lower()
        if not (p1 and (items[0].get("qty", 1) >= 2 or re.search(r"bundle|\+|\bkit\b|combo|\bwith\b", name))):
            errs.append("a kit needs 2+ items, or one item that is the store's own bundle SKU")
    missing = [i.get("slug") for i in items if i.get("slug") not in have]
    if missing:
        errs.append(f"kit items not among our products or the draft's new products: {missing}")
    progs = {have[i["slug"]]["program"] for i in items if i.get("slug") in have}
    hosts = {re.sub(r"^www\.", "", re.sub(r"^https?://([^/]+).*", r"\1", have[i["slug"]]["url"])) for i in items if i.get("slug") in have}
    amazon = all(p.startswith("amazon:") for p in progs)
    if not amazon and (len(progs) > 1 or len(hosts) > 1 or any(p.startswith("amazon:") for p in progs)):
        errs.append(f"kit items span more than one cart: programs {sorted(progs)}, stores {sorted(hosts)}")
    if "{kit:" + (k.get("slug") or "") + "}" not in (draft.get("page") or {}).get("after", ""):
        errs.append("the after-section must carry {kit:" + str(k.get("slug")) + "} once")
    return errs


PRODUCT_KEYS = ["slug", "brand", "program", "asin", "category", "name", "model", "url", "official_page", "price", "list_price",
                "verified", "codes_excluded", "specs", "warranty", "returns", "summary", "fit", "ship_notes", "caveats"]


def normalize_products(draft: dict, before: list[dict]) -> list[dict]:
    """Fix passes sometimes return product records in their own shape (price "$29", price_date, warranty_source...):
    merge each over the record it replaces and keep only products.py's keys, with a numeric price."""
    old = {p["slug"]: p for p in before}
    out = []
    for p in draft.get("products") or []:
        m = {**old.get(p.get("slug"), {}), **{k: v for k, v in p.items() if v not in (None, "", [])}}
        if isinstance(m.get("price"), str):
            n = re.sub(r"[^0-9.]", "", m["price"])
            m["price"] = float(n) if n else None
        if m.get("program", "").startswith("amazon:"):
            m["price"] = None
        if isinstance(m.get("specs"), dict):
            m["specs"] = [[k.replace("_", " ").capitalize(), str(v)] for k, v in m["specs"].items()]
        m.setdefault("verified", A.today())
        if not m.get("name") and m.get("brand") and m.get("model"):
            m["name"] = f"{m['brand']} {m['model']}"
        out.append({k: m[k] for k in PRODUCT_KEYS if k in m})
    return out


def agent_listing(asin: str) -> dict | None:
    """Amazon's product page read in the Agent Chrome (background tab) when amzcheck's plain HTTP is walled (DLC-193)."""
    import codesweep as C, time
    try:
        t = C.Tab(f"https://www.amazon.com/dp/{asin}")
    except Exception:  # noqa: BLE001
        return None
    try:
        time.sleep(8)
        title = (t.eval("(document.querySelector('#productTitle') || {}).innerText || ''") or "").strip()
    finally:
        t.close()
    return {"asin": asin, "found": bool(title), "title": title, "blocked": False, "via": "agent-chrome"} if title else None


def product_errors(draft: dict) -> list[str]:
    """gappage's checks on the draft's new product records (fields, program, category, Amazon listing), with
    amzcheck retried while Amazon walls it (11-10: 3 of 5 ASINs blocked on one pass, found on the next)."""
    import gappage, amzcheck, time
    real = amzcheck.listing
    def patient(a):
        for i in range(3):
            info = real(a)
            if info.get("found") or not info.get("blocked"):
                return info
            time.sleep(15 * (i + 1))
        return agent_listing(a) or info
    amzcheck.listing = patient
    try:
        errs = gappage.validate({**draft, "status": "products_only"}) if draft.get("products") else []
    finally:
        amzcheck.listing = real
    if any("unknown category" in e for e in errs):
        import products as P
        errs.append("for an unknown category use one of these keys: " + ", ".join(P.CATEGORIES) +
                    "; or add it under the draft's top-level \"new_categories\": {key: [label, one-line description]}")
    return errs


def write_kit(draft: dict) -> None:
    """Add (or replace) the kit in src/kits.py."""
    k = dict(draft["kit"])
    k["page"] = draft["slug"]
    k["items"] = [{x: i[x] for x in ("slug", "qty", "option", "role") if i.get(x) not in (None, "")} for i in k["items"]]
    p = ROOT / "src/kits.py"
    src = p.read_text()
    src = re.sub(r"\n # ---- " + re.escape(k["slug"]) + r" ----\n \{.*?\},\n", "\n", src, flags=re.S)
    j = src.rstrip().rfind("]")
    src = src[:j] + f" # ---- {k['slug']} ----\n {json.dumps(k, ensure_ascii=False)},\n" + src[j:]
    p.write_text(src)


def apply(slug: str, local: bool) -> dict:
    d = A.pdir(slug)
    draft = A.jload(d / "draft.json")
    if not draft:
        return {"slug": slug, "status": "no draft"}
    errs = kit_errors(draft) + product_errors(draft)
    if errs and not draft.get("kit_fix"):
        fx = A.claude(A.fix_prompt(draft, errs + ["(this page sells " + ("bundles: keep the 'kits' list and the kit rows, same shape" if draft.get("bundle_compare") else "a kit: keep the 'kit' key, same shape") + "; never drop a kit item to fix a field, source the field instead)"]))
        if fx.get("draft"):
            keep = {k: draft[k] for k in ("new_page", "searched_as", "angle", "why_angle", "query", "slug", "kit_page", "bundle_compare") if k in draft}
            before = draft.get("products") or []
            draft = {**fx["draft"], **keep, "status": "ok", "kit_fix": {"errors": errs, "log": fx.get("log")}}
            draft["products"] = normalize_products(draft, before)
            A.jsave(d / "draft.json", draft)
            errs = kit_errors(draft) + product_errors(draft)
    if errs:
        return {"slug": slug, "status": "failed", "errors": errs}
    if not local:
        return {"slug": slug, "status": "skipped", "reason": "kit pages apply with --local only (the kit and its products are committed first)"}
    # From the first edit of src/ through the kit commit and the page, one holder: nothing else builds or commits here (DLC-267).
    with repolock.hold("kitpage"):
        dirty = [l for l in subprocess.run(["git", "status", "--porcelain", "src", "docs"], cwd=ROOT, capture_output=True, text=True).stdout.splitlines()
                 if not l.endswith(("docs/offers.json", "docs/price-history.json", "docs/app-data.json"))]
        if dirty:
            return {"slug": slug, "status": "skipped", "reason": "src/ or docs/ has uncommitted changes"}
        # 1. products and the kit, cart-tested, committed first (abpage.apply refuses a dirty src/)
        import gappage
        # Undo only this run's own edits on a failed cart test (DLC-268): each file goes back to its text from before
        # the run unless someone else changed it between this run's steps; new images go, other untracked ones stay.
        kit_files = [ROOT / f for f in ("src/products.py", "src/kits.py", "src/kits-tested.json")]
        text = lambda f: f.read_text() if f.exists() else None   # noqa: E731
        imgs = lambda: set(subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "src/img"], cwd=ROOT, capture_output=True, text=True).stdout.split())   # noqa: E731
        before, imgs_before, foreign = {f: text(f) for f in kit_files}, imgs(), set()
        mine = dict(before)
        def step_start():
            foreign.update(f for f in kit_files if text(f) != mine[f])
        def step_end():
            mine.update({f: text(f) for f in kit_files})
        news = [p["slug"] for p in draft.get("products") or []]
        if news:
            gappage.insert({**draft, "status": "products_only"}, {})
            subprocess.run(["python3.12", "tools/images.py", *news], cwd=ROOT, capture_output=True, text=True)
        step_end()
        fails = []
        import time
        for n, k in enumerate(draft_kits(draft)):
            if n:
                time.sleep(90)   # Shopify 429s back-to-back cart tests on one store (UGREEN, 11-11)
            step_start()
            write_kit({**draft, "kit": k})
            r = subprocess.run(["python3.12", "tools/kitcheck.py", k["slug"]], cwd=ROOT, capture_output=True, text=True)
            step_end()
            print(k["slug"], r.stdout[-1200:], r.stderr[-400:], flush=True)
            if r.returncode:
                fails.append(k["slug"] + ": " + (r.stdout or r.stderr)[-300:])
        if fails:
            step_start()
            for f in kit_files:
                if f in foreign:
                    print(f"kitpage: {f.relative_to(ROOT)} changed under this run, so its edit was left in place; remove it by hand", file=sys.stderr, flush=True)
                elif before[f] is None:
                    f.unlink(missing_ok=True)
                else:
                    f.write_text(before[f])
            for i in imgs() - imgs_before:
                (ROOT / i).unlink(missing_ok=True)
            return {"slug": slug, "status": "failed", "errors": ["cart test: " + f for f in fails]}
        subprocess.run(["git", "add", "src/products.py", "src/kits.py", "src/kits-tested.json", "src/img"], cwd=ROOT)
        subprocess.run(["git", "commit", "-q", "-m", f"Kits {', '.join(k['slug'] for k in draft_kits(draft))} for /{draft['slug']}: products and cart test (DLC-223)\n\n"
                        "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n"], cwd=ROOT)
        sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        # 2. the page: abpage.apply with the record carrying "kit"; products are already in, so none are re-inserted
        import importlib
        for m in ("products", "gaps"):
            if m in sys.modules:
                importlib.reload(sys.modules[m])
        full = draft   # the draft with its new product records, written back if the page step fails
        draft = {**draft, "products": []}
        A.jsave(d / "draft.json", draft)
        orig_rt, orig_pc = A.record_text, A.pick_check
        orig_val = A.validate
        if not draft.get("bundle_compare"):
            A.record_text = lambda dr, old, g: orig_rt(dr, old, g).replace('"method": ', f'"kit": {dr["kit"]["slug"]!r},\n "method": ', 1)
        A.pick_check = lambda dr: []   # the pick is the kit (kit_errors checked it); the row-1 product check doesn't apply
        A.validate = lambda dr, new: [e for e in orig_val(dr, new) if not e.startswith("NO_LISTED_PRODUCT")]   # kit rows sell
        try:
            res = A.apply(slug, True)
        finally:
            A.record_text, A.pick_check, A.validate = orig_rt, orig_pc, orig_val
        if res.get("status") != "committed":
            subprocess.run(["git", "revert", "--no-edit", sha], cwd=ROOT, capture_output=True)
            after = A.jload(d / "draft.json", {})   # keep abpage's gate notes, put the product records back
            A.jsave(d / "draft.json", {**after, "products": full.get("products") or []})
        return res


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["harvest", "research", "apply"])
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--runs", nargs="*", default=[])
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--local", action="store_true")
    ap.add_argument("--compare", action="store_true", help="research: a bundle-comparison page (2-4 kits)")
    a = ap.parse_args()
    if a.cmd == "harvest":
        for s in a.slugs:
            h = A.harvest(s, a.runs)
            print(f"{s}: {len(h['chats'])} chats, tags {h['searched_as'][:3]}")
    elif a.cmd == "research":
        with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
            for r in ex.map(lambda s: research(s, a.force, a.compare), a.slugs):
                print(json.dumps(r, ensure_ascii=False), flush=True)
    else:
        for s in a.slugs:
            print(json.dumps(apply(s, a.local), ensure_ascii=False)[:1200], flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
