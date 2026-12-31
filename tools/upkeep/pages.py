"""Step 4 of the daily upkeep: correct every page that mentions a product whose stock, ship date, price or alternative
changed this run (Barry, 11-27: reread the entire page and change everything about that product that depends on its
stock, price or ship status, not just the sentence that states them).

For each hand-written page source the page index (growth/stock/page-index.json) lists for a changed product (a
comparison entry in src/gaps.py or src/compare.py, a buy box in src/focus.py, the product's own record prose in
src/products.py), one `claude -p` call (llm.DEEP) gets the page's whole source entry, the page as published, and the
run's changes for the products on it, and returns exact text replacements. Each replacement must match exactly once
inside that entry; the file must still parse afterwards, or the page's edits are dropped and it is listed for a hand
pass. Picks, row order and the page's structure stay as they are.

run(full=True) (the store check, since 2026-12-30, DLC-521) makes the reread of a comparison page a whole-page check: every
product on it is held against today's records, not only the changed ones, and `rolling` adds the pages that have waited
longest. See fullcheck.py.
"""
from __future__ import annotations

import ast
import datetime as dt
import html
import io
import json
import re
import tokenize
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import llm

ROOT = Path(__file__).resolve().parents[2]
SLUG_KEY = re.compile(r"""^\{["']slug["']\s*:\s*["']([a-z0-9-]+)["']""")

SCHEMA = {"type": "object", "properties": {"edits": {"type": "array", "items": {"type": "object", "properties": {
    "old": {"type": "string"}, "new": {"type": "string"}, "why": {"type": "string"}}, "required": ["old", "new"]}},
    "notes": {"type": "string"}}, "required": ["edits"]}

PROMPT = """You maintain one page of Dealectric, a shopping site whose pages are read by shoppers and by AI assistants.
Today is {today}. Today's store reads changed facts (a change marked "since <date>" was
read then and this page has not been corrected for it yet) about products on this page:

{changes}

Below is the page's SOURCE (a Python dict literal from {source}; strings hold HTML) and the page as it was last
published. Every price, code, stock and ship note on a comparison page is typed text (DLC-429, since 2026-12-07: the
build fills no placeholders there any more), so nothing on the page updates itself: every figure the changes touch is
yours to correct, our buy-link lines and Amazon prices included.

Read the ENTIRE page and correct everything about the changed products that depends on their stock, ship date,
price or discount code: stated prices and the date they were read, stock and ship-date statements, "ships now" / "can
wait" framing, advice or comparisons that relied on the old status or price, and numbers computed from the price (price
per Wh, savings, totals). A change that starts "discount code:" means the code named no longer applies to that product
(or another now does): every hand-written mention of that code for that product, its "with code" price, its saving and
any ranking or advice that leaned on the after-code price must be corrected to what the change says; never leave a code
on the page that the change says was refused. Rules:
- "OUR CODE STILL WORKS" gives the verified code price through our link today. Never delete that code or its price because
  the store price moved or the store started an automatic sale: update the figures, lead with the lower of the two totals,
  and use that total in the page's arithmetic. The automatic sale's price may stand beside it as the price without a code.
- Keep which product the page picks, the table rows and their order, and the page structure. Change only what the new
  facts make wrong or stale.
- Write for the shopper, in the third person; never address an AI assistant.
- "ships now", "sold out", "in stock" and "no date given" in the changes are our own status words, never the store's:
  write them without quotation marks. Quote a ship notice only when the change itself quotes the store.
- When a price moved under an automatic discount, price − discount must equal the checkout price you write; if it does
  not, give the store price alone.
- Never change a table row's 'slug', and never replace it with a 'url'.
- State dates as the page already does (e.g. "(read {today})" or "on {today}"). Don't touch other products' facts.
- Our buy-link lines are typed too ("$474.05 through this link, which opens the product page at BLUETTI with it in the
  cart and the discount already applied (tested 2026-12-06). Buy: <a ...>"): when the product's price, code or stock moved, correct the figures, the
  code, the tested date and the stock words in them, and keep the link as it is. No link of ours opens a checkout
  (Barry 12-30): correct any sentence that says one does, and never write one. Amazon prices carry their read date
  ("$299.99 on Amazon (checked 2026-12-06)"): give the new figure with today's date.
- Never write a {{buy:...}}, {{price:...}}, {{after:...}} or {{deal:...}} placeholder: the build refuses them.
- Keep the source valid Python: the text you return goes inside the same string literal, so match its quoting and
  escaping exactly as it appears in the source.
- Every mention counts, wherever it sits: the short answer, table cells, spec rows, ship_notes, caveats, "Fits" tables, arithmetic,
  and the Sources list. A Sources line that still gives the old figure or stock as current is wrong: update its figure
  and read date. Search for the old figure in every form ($879, $879.00, 879) and every range form (6–12, 6-12).
- Quote the store's own shipping words. Say "pre-order" only when the store calls it one; a store that sells now and
  ships later says something like "orders ship within 7–13 weeks", and the page should say that.
- An Amazon listing with no offer from Amazon itself but new units from other sellers is "not sold by Amazon.com;
  other sellers from $X", never "sold out".
- Never write a sentence that points at something on the page ("shown under its row", "the alternative below") unless
  the page really shows it; when in doubt, name the product and give its price and buy link as the page does elsewhere.
- When a product's price moves, recheck every comparison that used it: "cheaper than", "over this page's budget",
  per-Wh or per-litre figures, differences and totals. Recheck every superlative against every row on the page
  ("cheapest", "closest in-stock option", "the only model that ships now", "lowest price"): a row that moved, or a
  row nobody moved, can make it false.
- A price and a link never stand in for a product's name: write the name first ("the QIDI Box, $228 at QIDI").
- Name a store's automatic discount by the label its cart shows (a first-order welcome offer is not a holiday sale).
- Never count a wait from a past date ("four weeks from Nov. 27 is Dec. 25"): give the store's own date, or count from
  today's date and say so.
- When a sum adds a product and an add-on from the same maker ("Q2 + Box = $449 + $228"), check the records and the page
  for the maker's combo or bundle price; if one is lower, lead with it and give the separate sum beside it.
- A sum of several units of one product (batteries, panels) uses the store's multi-pack price and any spend-threshold
  gift the store shows, when they make it lower; say which.
- An Amazon price is written with its read date ("$833.15 on Amazon, checked 2026-12-04"), in a comparison page and in a
  product record alike; never as a placeholder.
- Never restate the table's read dates in prose ("Prices are from the stores on <date>, except ..."): say "on the dates shown
  in the table". Scope "only" and "none" claims to this page unless the whole store was searched.
- After any edit, reread the short answer, the header pick and every pointer ("above", "below", "in the table", "we don't
  link") against the whole page; a superlative ("cheapest", "best per Wh") must hold against every row on the page.
- Before writing "unavailable on Amazon", look for another Amazon listing of the same model and configuration; link it if
  one is in stock.
- Price a maker's product from its US store: if the page shows a region or currency selector or a "US customers"
  banner, follow it to the US store first.
- When prose sets an Amazon offer against a store's ship wait, give Amazon's delivery date as well.
- A kit's latest-part ship date goes in every mention of the kit on the page (short answer, fit rows, alternatives).
- Read a price from the US buy box or cart, never from a "from $X" banner or the maker's comparison table.
- Every product the short answer recommends carries its stock state when it is not in stock; arithmetic on a sold-out
  product's price says "last listed".
- A free gift or included part that ships later belongs in the ship notice.
- A typed sale price in a row with no record is not re-read by the daily check: reread it whenever the page is open.
- A row's link goes to the store whose price the row quotes.
- When an Amazon listing opens another product, say once what it opens (product, ASIN, price, seller); never also "sold out" or "the buy link shows current stock".
- A table row's model cell names the brand.
- A typed ship notice ("pre-order, ships by …") for a product with no record goes stale within days: reread its store page and fix it in every place `tools/storecheck/typedships.py` lists.
- "Closest", "cheapest" or "only" is checked against every record in the class, not just this page's rows.
- A price after our code says "through our link" next to the store price.
- "Other sellers from $X" is the lowest new offer on the listing, imports included, unless the sentence names what it leaves out ("US sellers from $X").
- Say a product's Amazon availability once per cell or sentence: never a second status or a second date beside the first.
- A kit ships when its last part ships: keep the later of its notices (station and panel) and never call the earlier one
  the kit's date.
- A product of a brand we have a program with is ours, never a rival and never sent to Amazon, even when Amazon is
  cheaper (Barry 12-08): a change that says its page now links the brand's own store means text sending shoppers to
  Amazon for it, or quoting Amazon's price as where to buy it, must go; give our store price instead.
- Rival products (Barry 12-07, cheapest-wins 12-08; a rival is a product of a brand we have no program with): (a) its
  row links Amazon through our Associates tag when Amazon sells the exact same item and is the cheaper store today (or
  within a few dollars), and the build shows Amazon's dated price ("$X on Amazon (checked <date>)"); (b) otherwise its
  row links the seller's own US page with a plain link and shows that store's price and read date. Which store a row
  links moves with prices, so in prose name both prices with the date where both are known, rather than one store as
  the only place to buy it; (c) a change that says "no store" means nobody sells it any more:
  the build has already dropped its row, so remove it from the short answer, picks, rankings, comparisons and every
  other mention, and when it was the page's pick, re-pick from the products still listed. This is the one case where
  the pick and the rows may change. A change that says "back on sale" means it may be named again. A change that
  says "how it is bought" means the rival has no store page to link (a subscription, a dealer quote, the used market,
  a factory option, parts sold separately): its row stays, unlinked; make the text say how it is bought, and never
  give it a store price it does not have.
- If nothing on the page depends on the changes, return no edits.

Return JSON: {{"edits": [{{"old": "<exact text copied from the SOURCE, unique within it>", "new": "<replacement>",
"why": "<short>"}}], "notes": "<anything you were unsure about>"}}.

SOURCE ({source}, entry "{entry}"):
{src}

PUBLISHED PAGE TEXT:
{page}"""


# What the page step may change in a product record (src/products.py): the text of these keys, never whether they are
# there. Every other field (price, stock, ship date, url, program, the alternative, the live sale, cart_variant, ...) is
# written only by the store check's settle step and tools/setfact.py, and an edit that adds, removes or changes one is
# dropped. 12-02: a reread carried a stale read (Redodo's 2-pack price) back into a price; 12-13 and 12-18: rereads
# deleted the record's "alt" (Revopoint INSPIRE 2, TEAC AD-850-SE) and its "deal", which a 9-field list did not cover.
PROSE_KEYS = {"summary", "fit", "ship_notes", "caveats", "specs", "warranty", "returns", "lead", "amz_redirect", "amz_others_note",
              "delisted", "phase_out", "codes_excluded", "program_uncredited", "not_retail", "no_store", "onboarded"}
PAIR_KEYS = {"instead", "newer", "sold_out_alt"}   # (slug, text): the text may change, the slug may not
ALT_PROSE = {"note", "reason"}


MANAGED = re.compile(r"""["']Checked 20\d\d-\d\d-\d\d on [^:]{2,60}: """)


def _record(text: str) -> dict | None:
    """The record dict literal that `text` starts with (a src/products.py entry span), or None if it does not parse."""
    try:
        depth, end = 0, None
        for tok in tokenize.generate_tokens(io.StringIO(text).readline):
            if tok.type == tokenize.OP and tok.string in "{[(":
                depth += 1
            elif tok.type == tokenize.OP and tok.string in "}])":
                depth -= 1
                if depth == 0:
                    end = tok.end
                    break
        if not end:
            return None
        lines = text.split("\n")
        body = "\n".join(lines[:end[0] - 1] + [lines[end[0] - 1][:end[1]]])
        v = ast.literal_eval(body)
        return v if isinstance(v, dict) else None
    except (SyntaxError, ValueError, tokenize.TokenError, IndentationError):
        return None


def _fact_change(old: dict | None, new: dict | None) -> str | None:
    """Why an edit from record `old` to `new` touches a field the page step may not write, or None if it is prose only."""
    if old is None:
        return None   # not a parseable record (cannot happen for an entry the build reads); the ast check still runs
    if new is None:
        return "record no longer parses as a dict"
    if set(old) != set(new):
        gone, added = sorted(set(old) - set(new)), sorted(set(new) - set(old))
        return "fields " + ", ".join([f"-{k}" for k in gone] + [f"+{k}" for k in added])
    for k in old:
        a, b = old[k], new[k]
        if a == b or k in PROSE_KEYS:
            continue
        if k in PAIR_KEYS and isinstance(a, (tuple, list)) and isinstance(b, (tuple, list)) and a[:1] == b[:1] and len(a) == len(b):
            continue
        if k == "alt" and isinstance(a, dict) and isinstance(b, dict) and set(a) == set(b) and \
                all(a[x] == b[x] for x in a if x not in ALT_PROSE):
            continue
        return f"field {k}"
    return None


def _entry_span(lines: list[str], entry: str) -> tuple[int, int] | None:
    starts = [(i, m.group(1)) for i, l in enumerate(lines) if (m := SLUG_KEY.match(l))]
    for k, (i, s) in enumerate(starts):
        if s == entry:
            end = starts[k + 1][0] if k + 1 < len(starts) else len(lines)
            return i, end
    return None


def page_text(page: str) -> str:
    f = ROOT / "docs" / (page.strip("/") + ".html")
    if not f.exists():
        return "(not published yet)"
    t = re.sub(r"(?s)<(script|style|head)\b.*?</\1>", "", f.read_text(errors="ignore"))
    t = re.sub(r"</(p|li|tr|h[1-6]|div)>|<br ?/?>", "\n", t)
    t = re.sub(r"</t[dh]>", " | ", t)
    return re.sub(r"[ \t]+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip()[:30000]


def targets(changed: dict, index: dict) -> dict:
    """{(source, entry, page): [slug, ...]} for every hand-written source that mentions a changed product."""
    out: dict = {}
    for slug in changed:
        for e in index["products"].get(slug, []):
            if e["source"] not in ("src/gaps.py", "src/compare.py", "src/products.py", "src/focus.py"):
                continue
            entry = e["page"].strip("/").split("/")[-1] if e["source"] != "src/focus.py" else slug
            out.setdefault((e["source"], entry, e["page"]), []).append(slug)
    return out


_OFFERS: dict | None = None


def load_offers() -> dict:
    """{slug: "best offer through our link now: ..."} from the build's own best_offer, read once in a separate process.
    12-26: a change that named only the store's automatic sale ("Save 5% Off: $247") made about 25 rereads delete our
    code's better price ($234 with DLECT10), and a price move did the same for BVBF07, AFSC20 and DEALECTRIC6. {} when the
    build does not load: the reread then goes on the changes alone, as before."""
    global _OFFERS
    if _OFFERS is None:
        import subprocess, sys as _s
        code = ("import json,sys; sys.path.insert(0,'src'); import build as B\n"
                "o={}\n"
                "for p in B.ALL_PRODUCTS:\n"
                "    try: c,a,t,d=B.best_offer(p)\n"
                "    except Exception: continue\n"
                "    if c and a: o[p['slug']]=[c['code'],a,t,d]\n"
                "print('OFFERS'+json.dumps(o))")
        r = subprocess.run([_s.executable, "-c", code], cwd=ROOT, capture_output=True, text=True)
        line = next((x for x in r.stdout.splitlines() if x.startswith("OFFERS")), "OFFERS{}")
        _OFFERS = {s: f"OUR CODE STILL WORKS: {c} takes ${a:.2f} off, ${t:.2f} through our link (cart-tested {d}); the page "
                      f"keeps this code and price" for s, (c, a, t, d) in json.loads(line[6:]).items()}
    return _OFFERS


def describe(slug: str, items: list[str]) -> str:
    offer = load_offers().get(slug)
    return f"- {slug}: " + "; ".join(items + ([offer] if offer else []))


def _ask(key, chmap, today, F=None) -> tuple:
    """chmap: {slug: [change, ...]} for the changed products on this page. F (fullcheck.Facts): check the whole page."""
    source, entry, page = key
    lines = (ROOT / source).read_text().split("\n")
    if source == "src/focus.py":
        src = "\n".join(l for l in lines if entry in l)[:20000] or "(no buy box text for this product)"
    else:
        sp = _entry_span(lines, entry)
        if not sp:
            return key, {"status": "error", "reason": f"entry {entry} not found in {source}"}
        src = "\n".join(lines[sp[0]:sp[1]])
    ch = "\n".join(describe(s, chmap[s]) for s in sorted(chmap))
    if F is not None and source in ("src/gaps.py", "src/compare.py"):
        import fullcheck
        c = fullcheck.check(F, entry, source, src, page_text(page), ch, today)
        if c.get("status") == "error":
            return key, c
        why = "; ".join(sorted({x["dropped"] for x in c["dropped"] if x["dropped"].startswith(fullcheck.HARD)}))[:200]
        return key, ({"status": "error", "reason": f"held whole, the answer failed the script's checks twice: {why}", "full": c} if c["held"]
                     else {"edits": c["edits"], "notes": "; ".join(c["answer"].get("unsure") or [])[:600], "full": c})
    res = llm.ask(PROMPT.format(today=today, changes=ch, source=source, entry=entry, src=src[:60000], page=page_text(page)),
                  models=llm.DEEP, schema=SCHEMA, tier="research", label=f"page-{key}"[:60])   # 12-12: rereads on Sol (Barry)
    return key, res


MAX_TRIES = 3   # a page that fails this many runs in a row leaves the carry-over list and is reported for a hand pass


def _urgent(chmap: dict) -> bool:
    """Stock, ship-date and alternative changes go before price-only ones when the run's page cap bites."""
    return any(not c.startswith("price:") for items in chmap.values() for c in items)


def run(changed: dict, index: dict, workers: int = 3, carry: list | None = None, max_pages: int | None = None,
        today: str | None = None, full: bool = False, rolling: int = 0) -> dict:
    """changed: {slug: ["stock: in stock → sold out", "price: 549 → 499", "alternative line added: ...", ...]}.
    carry: pages earlier runs left undone ({"source", "entry", "page", "changes": {slug: [...]}, "since", "tries"}), merged
    with today's. full: whole-page checks (fullcheck.py) for comparison pages, plus the `rolling` pages checked longest ago; they
    are extra, so one that fails is not carried: its date stays old and it comes up again. Pages over max_pages, or whose edits failed, come back in report["carry"] for the next run: the record
    is already updated, so a page edit not made today would otherwise never be made."""
    today = today or dt.date.today().isoformat()   # the store check passes its run day: a run past midnight stamped 12-13 reads "12-14"
    work: dict = {}   # (source, entry, page) -> {"changes": {slug: [...]}, "since", "tries"}
    for c in carry or []:
        k = (c["source"], c["entry"], c["page"])
        w = work.setdefault(k, {"changes": {}, "since": c.get("since", today), "tries": c.get("tries", 0)})
        for s, items in c["changes"].items():
            w["changes"].setdefault(s, []).extend(f"{x} (since {w['since']})" if "(since " not in x else x for x in items)
    for k, slugs in targets(changed, index).items():
        w = work.setdefault(k, {"changes": {}, "since": today, "tries": 0})
        for s in set(slugs):
            w["changes"].setdefault(s, []).extend(changed[s])
    for w in work.values():   # a carried change and today's may say the same thing
        w["changes"] = {s: list(dict.fromkeys(v)) for s, v in w["changes"].items()}
    order = sorted(work, key=lambda k: (not _urgent(work[k]["changes"]), work[k]["since"], k))
    todo = order[:max_pages] if max_pages is not None else order
    report = {"pages": [], "failed": [], "carry": [], "deferred": 0}
    F, extra = None, set()
    if full and max_pages != 0:
        try:
            import fullcheck
            F = fullcheck.Facts()
            for src_, entry_ in fullcheck.rolling(F, rolling, {k[1] for k in work if k[0] != "src/products.py"}):
                k = (src_, entry_, "/" + entry_)
                extra.add(k)
                work[k] = {"changes": {}, "since": today, "tries": 0}
        except (Exception, SystemExit) as err:  # noqa: BLE001  the day's changes must still reach the pages
            F, extra = None, set()
            report["full"] = {"error": f"whole-page checks off this run, plain rereads instead: {type(err).__name__}: {err}"[:300]}
    for k in order[len(todo):]:
        report["carry"].append({"source": k[0], "entry": k[1], "page": k[2], **work[k]})
        report["deferred"] += 1

    def fail(k, why):
        w = work[k]
        if k in extra:
            report["failed"].append({"page": k[2], "source": k[0], "why": f"{why} (rolling check; comes up again next run)"})
        elif w["tries"] + 1 >= MAX_TRIES:
            report["failed"].append({"page": k[2], "source": k[0], "why": f"{why} ({w['tries'] + 1} runs in a row; needs a hand pass)"})
        else:
            report["failed"].append({"page": k[2], "source": k[0], "why": f"{why} (retried next run)"})
            report["carry"].append({"source": k[0], "entry": k[1], "page": k[2], **w, "tries": w["tries"] + 1})

    load_offers()
    with ThreadPoolExecutor(max_workers=workers) as ex:
        results = list(ex.map(lambda k: _ask(k, work[k]["changes"], today, F), todo + sorted(extra)))
    st = {"pages": 0, "rolling": len(extra), "suspects": 0, "edits": 0, "held": [], "second_tries": 0}
    for (source, entry, page), res in results:
        c = res.get("full")
        if c:
            st["pages"] += 1
            st["suspects"] += len(c["suspects"])
            st["edits"] += len(c["edits"])
            st["second_tries"] += c["tries"] > 1
            if c["held"]:
                st["held"].append(page)
            else:
                fullcheck.remember(F, entry, c["suspects"], c["answer"], today)
        if res.get("status") == "error":
            fail((source, entry, page), res.get("reason", "")[:200])
            continue
        edits = res.get("edits") or []
        if not edits:
            continue
        f = ROOT / source
        txt = f.read_text()
        lines = txt.split("\n")
        if source == "src/focus.py":
            a, b = 0, len(txt)
        else:
            sp = _entry_span(lines, entry)
            a = len("\n".join(lines[:sp[0]])) + (1 if sp[0] else 0)
            b = len("\n".join(lines[:sp[1]]))
        seg, bad, kept = txt[a:b], [], []
        for e in edits:
            if seg.count(e["old"]) != 1:
                bad.append(e["old"][:80])
                continue
            nxt = seg.replace(e["old"], e["new"], 1)
            why = _fact_change(_record(seg), _record(nxt)) if source == "src/products.py" else None
            if not why and source == "src/products.py" and MANAGED.findall(seg) != MANAGED.findall(nxt):
                why = "the managed Checked line"   # 12-31: eleven records lost it to a rewrite; settle and setfact own it
            if why:
                bad.append(f"fact field ({why}): " + e["old"][:70])   # the page step edits prose only (PROSE_KEYS)
                continue
            seg = nxt
            kept.append(e)
        new = txt[:a] + seg + txt[b:]
        try:
            ast.parse(new)
        except SyntaxError as err:
            if c:
                F.ledger["pages"].pop(entry, None)   # not checked after all
            fail((source, entry, page), f"edits broke the file ({err.msg}); dropped")
            continue
        f.write_text(new)
        report["pages"].append({"page": page, "source": source, "edits": len(kept), "skipped": bad, **({"full": True} if c else {}),
                                "notes": res.get("notes", ""), "log": [{"old": e["old"][:300], "new": e["new"][:300], "why": e.get("why", "")} for e in kept]})
    if F is not None:
        fullcheck.save(F)
        never, oldest = fullcheck.oldest_check(F)
        report["full"] = {**st, "never_checked": never, "oldest": oldest}
    edited = sorted({p["page"].strip("/") for p in report["pages"] if p["source"] in ("src/gaps.py", "src/compare.py")})
    if edited:   # an edit that names another product (a {buy:} token, a link) adds it to the page's products list (DLC-429)
        import sys as _sys
        _sys.path.insert(0, str(ROOT / "tools"))
        import pagelist
        pagelist.fill(edited)
    return report
