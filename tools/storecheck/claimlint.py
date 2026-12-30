#!/usr/bin/env python3.12
"""Claim lint: find sentences on built pages whose price or stock no longer matches the product records (audit 12-04).

The 12-03 fact check and the 12-04 blind audit found the same kinds of leftover errors again and again: a hand-written
sentence, table cell or Sources line still quoting a product's old price ("$879" after it went to $899), calling a
sold-out product "in stock" or an in-stock one "sold out", calling a "ships within 7–13 weeks" product a "pre-order",
and figures for products we hold no record of, dated weeks back. The page step only rereads pages whose products changed
today and fixes the sentence the change points at; this lint reads the whole built page and lists every sentence that
contradicts today's records, so the agent can fix each one (or confirm it is right).

It reads docs/<page>.html (build first) and src/ records; it changes nothing.

    python3.12 tools/storecheck/claimlint.py [--pages slug,slug | --file pages.txt | --today-changed] [--days 14] [--json]

Each finding: page, kind (stock / price / preorder / stale / unnamed / relative / pick / double / seller), the sentence, and what the record says.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
sys.path.insert(0, str(ROOT / "src"))

SOLD = re.compile(r"\b(sold out|out of stock|currently unavailable|unavailable on amazon|unavailable at|not available to buy)\b", re.I)
# a sentence about another listing, a restock or a past state is not a claim about the record's own listing today
ASIDE = re.compile(r"\b(second|another|other sellers?|third-party|once|back in stock|wait|restock|was|were|had been|until|no longer|not a pre-?order|close match|alternative)\b", re.I)
ANYDATE = re.compile(r"\b(20\d\d-\d\d-\d\d)\b")
INSTOCK = re.compile(r"\b(in stock|ships now|available now|ships immediately|ready to ship)\b", re.I)
PRE = re.compile(r"\bpre-?orders?\b", re.I)
MONEY = re.compile(r"\$\s?([\d,]+(?:\.\d\d)?)")
DATED = re.compile(r"\b(?:read|checked|on|as of)\s+(20\d\d-\d\d-\d\d)\b")
ARITH = re.compile(r"[÷×=]|\bper\b|¢|\bless than\b|\bmore than\b|\bsaves?\b|\bdifference\b|\btotal\b|\bwas\b|\bregular\b|"
                   r"\bcompare\b|\blist\b|\bBlack Friday\b|\bsale\b|\bfrom \$|→|\ba year\b|\bkWh\b|\bover \$|\bunder \$|\bbudget\b|\bcode\b|\bmore\b|\bless\b|\bunder\b|\bover\b", re.I)
# tokens that name a spec, not a product
GENERIC = re.compile(r"(?i)\d+-(?:port|outlet|pack|bay|in-\d+)|v\d+|gen\d+|lifepo4|ddr\d|ip\d\d|usb[\w-]*|pcie\w*|wi-?fi\w*|qi\d\w*|[45]g|lte\w*|\d+k|\d+p|"
                     r"\d+(?:\.\d+)?(?:wh|w|mah|ah|v|a|tb|gb|mm|in|ft|lb|kw|kwh|hz|mp|l)")
MONTHS = {m: i + 1 for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}
# "Four weeks from Nov. 27 is Dec. 25": a wait counted from a past read date goes stale the next day (audit 12-04)
RELATIVE = re.compile(r"\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|twelve)\s+(?:weeks?|days?|months?)\s+(?:from|after)\s+"
                      r"(?:(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})|(20\d\d-\d\d-\d\d))", re.I)
BLOCK = re.compile(r"<(p|li|td|th|h1|h2|h3|span class=\"alt\")[^>]*>(.*?)</(?:p|li|td|th|h1|h2|h3|span)>", re.S | re.I)


def text_blocks(page_html: str) -> list[str]:
    """Sentences of the page's text. A table row is one block, its cells joined by " | ", because a price or stock
    cell names no product: the row's first cell does (the live 12-03 pages said "$999.99 (pre-order, ships Mar 4)" in
    the S2000 row's price cell)."""
    page_html = re.sub(r"<script.*?</script>|<style.*?</style>", "", page_html, flags=re.S)
    clean = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()
    out = []
    for m in re.finditer(r"<tr[^>]*>(.*?)</tr>", page_html, re.S | re.I):
        cells = [clean(c) for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", m.group(1), re.S | re.I)]
        if any(cells):
            out.append(" | ".join(cells))
    page_html = re.sub(r"<tr[^>]*>.*?</tr>", "", page_html, flags=re.S | re.I)
    for m in BLOCK.finditer(page_html):
        t = clean(m.group(2))
        if t:
            out.extend(s.strip() for s in re.split(r"(?<=[a-z0-9)\]])\.\s+(?=[A-Z])", t) if s.strip())
    return out


def name_patterns(products: list[dict]) -> list[tuple[re.Pattern, dict]]:
    """A pattern per record that names it in prose: its model, or its name without the brand when the model is short."""
    pats = []
    for p in products:
        model = re.sub(r"\s*\(.*?\)", "", p.get("model") or "").strip()
        if len(re.sub(r"[^A-Za-z0-9]", "", model)) < 3 or not re.search(r"\d", model):
            continue   # "Plus", "Mini": too common to pin a sentence on
        # a variant word or a "+ kit part" right after the model names another product ("DELTA 3" in "DELTA 3 Max",
        # "Elite 100 V2" in "Elite 100 V2 + 200 W"), so the match stops there
        for tok in set(re.findall(r"[A-Za-z]*[A-Za-z][A-Za-z0-9+-]*\d[A-Za-z0-9+-]*|[A-Za-z0-9-]*\d[A-Za-z][A-Za-z0-9+-]*", model)):
            # a distinctive model token on its own ("S2000", "DS925+", "TS-464"): prose often drops the series name
            if len(tok) >= 4 and tok.lower() != model.lower() and not GENERIC.fullmatch(tok):
                pats.append((re.compile(r"(?<![A-Za-z0-9])" + re.escape(tok)
                                        + r"(?![A-Za-z0-9+])(?![\s-]*(?:\+|&|Max|Plus|Pro|Ultra|Mini|Air|Lite|SE|Combo|Kit|V\d|Gen\b|\d))", re.I), p))
        pats.append((re.compile(r"(?<![A-Za-z0-9])" + re.escape(model).replace(r"\ ", r"[\s-]?")
                                + r"(?![A-Za-z0-9+])(?![\s-]*(?:\+|&|Max|Plus|Pro|Ultra|Mini|Air|Lite|SE|Combo|Kit|V\d|Gen\b|\d))", re.I), p))
    return pats


def known_prices(p: dict, B) -> set[float]:
    vals = {p.get("price"), p.get("list_price"), p.get("amz_others_from")}
    try:
        c, _, after, _ = B.best_offer(p)
        vals.add(after)
    except Exception:
        pass
    if p.get("asin"):
        vals.add((B.AMZ_PRICES.get(p["asin"]) or {}).get("price") if hasattr(B, "AMZ_PRICES") else None)
    d = p.get("deal") or {}
    vals |= {d.get("regular"), d.get("auto_total")}
    return {round(float(v), 2) for v in vals if v is not None}


def record_lint(prods: list[dict], days: int, today: dt.date) -> list[dict]:
    """Typed kit-against-parts sums in a record that rest on part prices older than `days` (blind audit 12-28: 50 kits
    compared themselves with November's part prices). Use the record's "parts" field instead. Sold-out kits count too: their
    pages stay up, and 24 BLUETTI Apex 300 kits kept a $1,499 station in their sums for a month after it went to $1,699
    (Barry 2026-12-30). The build writes no comparison while a kit is sold out."""
    out = []
    for p in prods:
        if p.get("track_only"):
            continue
        for text in [p.get("summary") or "", *(p.get("caveats") or [])]:
            for sent in re.split(r"(?<=[.])\s+(?=[A-Z$])", text):
                old = [d for d in re.findall(r"20\d\d-\d\d-\d\d", sent) if (today - dt.date.fromisoformat(d)).days > days]
                if old and "$" in sent and re.search(r"separate|bought apart|\bparts\b", sent, re.I) and re.search(r"total|came to|come to|equals|cost|less|more|save", sent, re.I):
                    out.append({"page": p["slug"], "kind": "oldparts", "product": p["slug"], "says": sent[:300],
                                "record": f"part prices read {min(old)}; use the record's parts field"})
    return out


def lint(pages: list[str], days: int = 14) -> list[dict]:
    import build as B   # the generator's own view of every record: stock read, Amazon price, best offer
    today = dt.date.today()
    prods = [p for p in B.PRODUCTS + B.TRACKED if p.get("slug")]   # rival records too (DLC-429)
    pats = name_patterns(prods)
    amz = json.loads((ROOT / "src" / "amazon_prices.json").read_text())["asins"]
    out = record_lint(prods, days, today)
    # a listing whose price read worked again is back (the note is stale, not the link)
    gone = {p["asin"]: p for p in prods if p.get("amz_redirect") and p.get("asin") and p["asin"] not in amz}
    for page in pages:
        f = DOCS / f"{page}.html"
        if f.exists() and page not in {p["slug"] for p in gone.values()}:   # a typed link to a listing that now opens another product
            raw = f.read_text()
            for a, p in gone.items():
                near = [raw[max(0, m.start() - 900):m.end() + 500] for m in re.finditer(rf"/dp/{a}", raw)]
                if not page.endswith("discount-codes") and any(not re.search(r"now opens|opened|sold out|former|previously", x, re.I) for x in near):
                    out.append({"page": page, "kind": "redirect", "product": p["slug"], "says": f"links amazon.com/dp/{a}",
                                "record": f"that listing now opens {p['amz_redirect']}"})
        if not f.exists():
            continue
        prev_said = False
        prev_one = None   # the one product the previous sentence named, for "It is sold out." (audit 12-04)
        for sent in text_blocks(f.read_text()):
            hits = []   # (start, end, record); a match inside a longer one ("DELTA 3" in "DELTA 3 Max") is dropped
            for pat, p in pats:
                for m in pat.finditer(sent):
                    hits.append((m.start(), m.end(), p))
            named = {}
            for a, b, p in hits:
                if not any(a2 <= a and b <= b2 and (b2 - a2) > (b - a) for a2, b2, _ in hits):
                    named[p["slug"]] = p
            if not named and prev_one and re.match(r"(It|Its|It's|This one|The unit|The station)\b", sent):
                named = {prev_one["slug"]: prev_one}
            prev_one = next(iter(named.values())) if len(named) == 1 else (None if " | " in sent else prev_one if not named else None)
            # one product named: its stock and price words must agree with its record
            if len(named) == 1:
                p = next(iter(named.values()))
                ins, pre, lead = B.in_stock(p), B.preorder(p), B.lead(p) if hasattr(B, "lead") else None
                # an Amazon record's claims are about its Amazon listing: a sentence that never says Amazon is about
                # another seller (the maker's store, a second listing) and is left to the reader
                aside = ASIDE.search(sent) or (bool(p.get("asin")) and not re.search(r"amazon", sent, re.I))
                if SOLD.search(sent) and not ins and p.get("amz_others_from") and not re.search(r"not sold by amazon|other sellers|third-party", sent, re.I):
                    out.append({"page": page, "kind": "stock", "product": p["slug"], "says": sent[:300],
                                "record": f"not sold by Amazon itself; other sellers on Amazon from ${p['amz_others_from']:,.2f}"})
                if SOLD.search(sent) and ins and not pre and not aside:
                    out.append({"page": page, "kind": "stock", "product": p["slug"], "says": sent[:300], "record": "in stock"})
                if INSTOCK.search(sent) and not ins and not SOLD.search(sent) and not aside:
                    out.append({"page": page, "kind": "stock", "product": p["slug"], "says": sent[:300], "record": "sold out"})
                if PRE.search(sent) and (lead or (ins and not pre)) and not re.search(r"no longer|not a pre-?order|ended", sent, re.I):
                    out.append({"page": page, "kind": "preorder", "product": p["slug"], "says": sent[:300],
                                "record": f"not a pre-order: {lead}" if lead else "in stock, not a pre-order"})
                # prices: only undated ones, or ones dated on or after the record's last read (older dated
                # figures are the stale check's business); arithmetic, ranges and history lines are skipped
                dates = ANYDATE.findall(sent)
                fresh = not dates or max(dates) >= str(p.get("verified") or "")
                history = len(set(dates)) > 1 or "through this link" in sent
                if fresh and not history and not aside and not ARITH.search(sent):
                    ok = known_prices(p, B) | {round(float((amz.get(p.get("asin") or "") or {}).get("price") or 0), 2)}
                    ok.discard(0.0)
                    # only the figures in the clause that names the product: "the Kobra is $899 and the K2 Plus
                    # Combo is $1,099" checks $1,099 against the K2 Plus Combo, not $899
                    clause = sent
                    for pat_, q_ in pats:
                        if q_ is p:
                            mm = pat_.search(sent)
                            if mm:
                                end = re.search(r";|\.\s|,? and (?:the |a |an )|, (?:the |while |against )", sent[mm.end():])
                                clause = sent[mm.start(): mm.end() + (end.start() if end else len(sent))]
                            break
                    for m in MONEY.finditer(clause):
                        v = round(float(m.group(1).replace(",", "")), 2)
                        if v >= 20 and ok and not any(abs(v - k) < 0.011 for k in ok):
                            out.append({"page": page, "kind": "price", "product": p["slug"], "says": sent[:300],
                                        "record": "known prices " + ", ".join(f"${k:,.2f}" for k in sorted(ok) if k)})
                            break
            if re.search(r"\b(?:the|a|an|take the|buy the)\s+\$[\d,.]+:\s+https?://", sent, re.I):
                out.append({"page": page, "kind": "unnamed", "product": "-", "says": sent[:300],
                            "record": "a buy link stands where the product's name should be"})
            # a dollar figure whose own read date (the first date after it, before the next figure or cell) is more
            # than `days` old: re-read it, or say plainly that it is a past price
            for m in MONEY.finditer(sent):
                nxt = MONEY.search(sent, m.end())
                span = sent[m.end(): min(nxt.start() if nxt else len(sent), m.end() + 120)].split(" | ")[0]
                dm = ANYDATE.search(span)
                if not dm or re.search(r"\b(was|were|then|ended|until|before|earlier|on sale)\b", span[:dm.start()], re.I):
                    continue
                d = dt.date.fromisoformat(dm.group(1))
                if (today - d).days > days:
                    out.append({"page": page, "kind": "stale", "product": ",".join(named) or "-", "says": sent[:300],
                                "record": f"{m.group(0)} read {dm.group(1)}, {(today - d).days} days ago"})
                    break
            for m in RELATIVE.finditer(sent):
                if m.group(3):
                    d = dt.date.fromisoformat(m.group(3))
                else:
                    mo, dy = MONTHS[m.group(1).lower()[:3]], int(m.group(2))
                    d = dt.date(today.year if mo <= today.month else today.year - 1, mo, dy)
                if (today - d).days > 3:
                    out.append({"page": page, "kind": "relative", "product": "-", "says": sent[:300],
                                "record": f"a wait counted from {d}, {(today - d).days} days ago: count from today or give the store's date"})
            # the same Amazon status said twice in one cell or sentence, with the same figure (audit 12-04: a typed
            # "not sold by Amazon.com (read …; other sellers from $517.49)" left in front of a {buy:} token that now
            # writes the same status itself)
            for cell in sent.split(" | "):
                figs = [re.search(r"\$[\d,.]+\d", cell[m.end(): m.end() + 90]) for m in re.finditer(
                    r"not sold by Amazon\.com|unavailable on Amazon|sold out on Amazon", cell, re.I)]
                figs = [f.group(0) for f in figs if f]
                # a stock status with its read date said twice ("unavailable on Amazon when read on 12-03: … (sold out
                # when read on 12-03 …)"), or a typed "It was sold out …" after a token that already said it (audit 12-04 r4)
                said = re.findall(r"(?:sold out|unavailable)(?:[^.|;(]|\.(?=\S)){0,60}?(?:read|read on|checked)\s+20\d\d-\d\d-\d\d", cell, re.I)
                if len(figs) != len(set(figs)) or len(said) > 1 or (prev_said and re.match(r"It (?:was|is) (?:sold out|unavailable)", cell)):
                    out.append({"page": page, "kind": "double", "product": "-", "says": cell[:300],
                                "record": "the same stock status twice: drop the typed one and let the {buy:}/{price:} token say it"})
            prev_said = bool(re.search(r"(?:sold out|unavailable)(?:[^.|;(]|\.(?=\S)){0,60}?(?:read|read on|checked)\s+20\d\d-\d\d-\d\d", sent, re.I))
        # a product name said twice in a row inside one cell or paragraph ("QIDI Q2 QIDI Q2 ($449 …)", "Anker SOLIX SOLIX
        # S2000"): a typed name in front of a {buy:} token that names the product itself (audit 12-04 r4)
        for blk in re.split(r"</?(?:td|th|p|li|h[1-6]|div|tr|table|ul|ol|nav|header|footer|section)[^>]*>", f.read_text()):
            t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", blk)))
            for m in re.finditer(r"\b([A-Z][A-Za-z0-9+-]*(?: [A-Za-z0-9+-]+){0,3}) \1\b|\b([A-Z][A-Za-z]+) ([A-Z][A-Za-z]+) \3\b", t):
                w = m.group(1) or m.group(3)
                if re.search(r"[A-Za-z]\d|\d[A-Za-z]|[A-Z]{3,}", w) and " + " not in w and "›" not in t[max(0, m.start() - 3): m.start()] \
                        and not re.match(r" (?:Pro|Plus|Max|Ultra|Mini|Lite)\b", t[m.end():]) and '"keywords"' not in t:
                    out.append({"page": page, "kind": "double", "product": "-", "says": t[max(0, m.start() - 60): m.end() + 60],
                                "record": f"\"{w}\" twice in a row: drop the typed name before the {{buy:}} token"})
        # the header's "Pick:" must be the product the short answer recommends (audit 12-04: Pick Kasa EP40 over a
        # short answer that picks the Hughes PWD30EPOW)
        full = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", f.read_text())))
        pm, am = re.search(r"· Pick: (.{3,120}?)(?::|,| · |\(|Short answer|$)", full), re.search(r"Short answer\.(.*?)(?:</p>|$)", re.sub(r"\s+", " ", html.unescape(re.sub(r"<(?!/p>)[^>]+>", " ", f.read_text()))))
        if pm and am:
            toks = [t for t in re.findall(r"[A-Za-z0-9+.-]*\d[A-Za-z0-9+.-]*|[A-Z][A-Za-z]{2,}", pm.group(1))
                    if not GENERIC.fullmatch(t.strip(".-")) and t.lower() not in {"pick", "with", "the", "and", "kit", "solar", "panel", "portable", "power", "station"}]
            model = [t for t in toks if re.search(r"\d", t)]   # a model number names the product; brand words alone do not
            toks = model or toks
            if toks and not any(re.search(r"(?<![A-Za-z0-9])" + re.escape(t) + r"(?![A-Za-z0-9])", am.group(1), re.I) for t in toks):
                out.append({"page": page, "kind": "pick", "product": "-", "says": "Pick: " + pm.group(1)[:120],
                            "record": "the short answer never names the header's pick: " + am.group(1)[:160]})
    out += seller_mismatch(pages)
    return out


STORE = re.compile(r"(?:\bat|\bon|\bfrom) ((?:[A-Z][\w&'.-]*)(?: [A-Z][\w&'.-]*){0,3})(?:'s)? (?:US |online )?(?:store|cart|shop|site)\b"
                   r"|\(((?:[A-Z0-9][\w&'.-]*)(?: [A-Z][\w&'.-]*){0,3}),? (?:read |)20\d\d-")


NONSTORE = {"soundguys", "energysage", "notebookcheck", "thechargeport", "engadget", "cleanenergyreviews", "rtings",
            "outdoorgearlab", "thesolarlab", "dashcamtalk", "nascompares"}   # quoted list prices from reviews, not stores


def seller_mismatch(pages: list[str]) -> list[dict]:
    """A row whose price cell names one store while its link goes to another (audit 12-04 r6: RV Upgrade Store cart
    prices on rows linking powerwatchdog.com/shop). Names a store only by its own words; "maker" and "Amazon" rows
    linked to the maker's site or Amazon pass."""
    import gaps as G
    from urllib.parse import urlparse
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    out = []
    want = set(pages)
    for g in getattr(G, "GAP_PAGES", []):
        if g.get("slug") not in want:
            continue
        for r in g.get("rows", []):
            url = r.get("url") or ""
            if not url or not r.get("cells"):
                continue
            host = urlparse(url).netloc.lower()
            core = norm(re.sub(r"^(www|us|store|shop|ca|eu)\.", "", host).rsplit(".", 1)[0])
            cell = " ".join(str(v) for v in r["cells"].values() if "$" in str(v))
            # audit 12-04 r7: "$539.99 on Amazon for the N95 / 8 GB version" on a row linking terra-master.com, and "$639.00 on
            # a second Amazon listing" on one linking qnap.com: an Amazon price needs the row's asin (its Buy on Amazon link)
            if re.search(r"\$[\d,.]+[^.;]{0,60}\b(?:on|at) (?:a second )?Amazon\b|\bAmazon(?:\.com)?,? (?:20\d\d-|read|checked)", cell) \
                    and not r.get("asin") and "amazon." not in host \
                    and not (r.get("seller") and norm(r["seller"]) in norm(cell)):   # "$379.99 at Micro-Tools …; $469.99 on Amazon" on a Micro-Tools row
                out.append({"page": g["slug"], "kind": "seller", "product": r.get("model", "-")[:60], "says": cell[:300],
                            "record": f"an Amazon price on a row that links {host} and has no asin: add the listing's asin"})
                continue
            for m in STORE.finditer(cell):
                name = (m.group(1) or m.group(2) or "").strip()
                n = norm(re.sub(r"'s$|\b(US|Store|Shop|Official)\b", "", name))
                if not n or len(n) < 3 or n in {"maker", "brand", "amazon", "walmart"} and n in core:
                    continue
                if n == "amazon" and r.get("asin"):   # the row carries its Buy on Amazon link
                    continue
                if n in NONSTORE or n in {"maker", "brand"} or (r.get("seller") and (n in norm(r["seller"]) or norm(r["seller"]) in n)) or n in core or core in n or norm(r.get("brand", "")) in n and norm(r.get("brand", "")) and norm(r.get("brand", ""))[:5] in core:
                    continue
                out.append({"page": g["slug"], "kind": "seller", "product": r.get("model", "-")[:60], "says": cell[:300],
                            "record": f"price names {name!r} but the row links {host}: link the store whose price it quotes"})
                break
    return out


def main(argv: list[str]) -> int:
    pages: list[str] = []
    if "--pages" in argv:
        pages = argv[argv.index("--pages") + 1].split(",")
    elif "--file" in argv:
        pages = [l.strip() for l in Path(argv[argv.index("--file") + 1]).read_text().split() if l.strip()]
    elif "--today-changed" in argv:   # the pages the store check's page step touched today
        day = dt.date.today().isoformat()
        st = json.loads((ROOT / "growth" / "storecheck" / day / "state.json").read_text())
        pages = sorted({x["page"].strip("/") for x in (st.get("pages") or {}).get("pages", [])})
    days = int(argv[argv.index("--days") + 1]) if "--days" in argv else 14
    global DOCS
    if "--html-dir" in argv:   # saved copies of live pages (an audit's snapshots), for checking what the lint catches
        DOCS = Path(argv[argv.index("--html-dir") + 1])
        pages = pages or sorted(f.stem for f in DOCS.glob("*.html"))
    res = lint(pages, days)
    if "--json" in argv:
        print(json.dumps(res, indent=1, ensure_ascii=False))
    else:
        for r in res:
            print(f"{r['page']} | {r['kind']} | {r['product']} | {r['record']}\n    {r['says']}")
        kinds = {}
        for r in res:
            kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
        print(f"{len(res)} findings on {len(pages)} pages: " + ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
