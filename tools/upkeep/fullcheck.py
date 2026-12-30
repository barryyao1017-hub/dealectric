#!/usr/bin/env python3.12
"""Whole-page check for the page rereads (Barry 2026-12-30, DLC-520/521; on in the daily store check since 2026-12-30). pages.run(full=True)
uses it for every comparison page it rereads and adds the pages that have waited longest (`rolling`). Off: --no-full, or the file
growth/stock/FULLCHECK_OFF.

Why: a reread (pages.py) is told what changed today and may only correct those products, so an old price of any other
product on the page survives every reread. The Apex 300 stayed at $1,499 for a month on a page reread 11 times.

What a whole-page check adds to the reread's prompt:
- a FACT SHEET: today's store price, price with our code, stock and ship note of every product the page lists, with the
  prices it had before (from the git history of src/products.py);
- SUSPECTS: each figure on the page that is an old price of a listed product (or an old price less today's code), and what
  claimlint says about the page. They are pointers: the model fixes the wrong ones and names the ones that are right.
A suspect confirmed as right on two days is remembered (growth/stock/fullcheck.json) and not raised again until its sentence or the
product's record changes.

    python3.12 tools/upkeep/fullcheck.py suspects <page slug>...            print the sheet and the suspects
    python3.12 tools/upkeep/fullcheck.py trial --list pages.json --out DIR  ask the model, write its edits to DIR, change nothing
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "upkeep"), str(ROOT / "tools" / "storecheck"), str(ROOT / "src")]
import llm  # noqa: E402
import pages as G  # noqa: E402

LEDGER = ROOT / "growth" / "stock" / "fullcheck.json"   # {"pages": {page: date}, "confirmed": {key: {...}}}
MONEY = re.compile(r"\$\s?(\d[\d,]*(?:\.\d\d)?)")
RECORD = re.compile(r"""(?m)^\{["']slug["']\s*:\s*["']([a-z0-9-]+)["']""")
PRICE = re.compile(r"""["']price["']\s*:\s*([\d.]+)""")


def past_prices(root: Path = ROOT) -> dict:
    """{slug: [[first day, price], ...]}: each price a record has held, from the last commit of every day."""
    log = subprocess.run(["git", "log", "--format=%h %ad", "--date=short", "--", "src/products.py"], cwd=root, capture_output=True, text=True).stdout
    day: dict = {}
    for line in log.split("\n"):
        if line:
            h, d = line.split()
            day.setdefault(d, h)   # newest first: the day's last commit

    def read(it):
        t = subprocess.run(["git", "show", f"{it[1]}:src/products.py"], cwd=root, capture_output=True, text=True).stdout
        at = [(m.start(), m.group(1)) for m in RECORD.finditer(t)] + [(len(t), "")]
        return it[0], {s: float(m.group(1)) for (a, s), (b, _) in zip(at, at[1:]) if (m := PRICE.search(t, a, b))}
    out: dict = {}
    with ThreadPoolExecutor(6) as ex:
        for d, rec in ex.map(read, sorted(day.items())):
            for s, v in rec.items():
                h = out.setdefault(s, [])
                if not h or h[-1][1] != v:
                    h.append([d, v])
    return out


class Facts:
    """The build's own view of every record, read once."""

    def __init__(self):
        import build as B
        self.B, self.past = B, past_prices()
        self.rec = {p["slug"]: p for p in B.ALL_PRODUCTS}
        idx = json.loads((ROOT / "growth" / "stock" / "page-index.json").read_text())["products"]
        self.on: dict = {}   # page slug -> its products
        for s, es in idx.items():
            for e in es:
                if e["source"] in ("src/gaps.py", "src/compare.py"):
                    self.on.setdefault(e["page"].strip("/").split("/")[-1], set()).add(s)
        import claimlint
        self.names = {}   # slug -> patterns that name it in prose
        for pat, p in claimlint.name_patterns(list(self.rec.values())):
            self.names.setdefault(p["slug"], []).append(pat)
        self.ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {"pages": {}, "confirmed": {}}

    def retired(self, page: str) -> bool:
        return page in {g["slug"] for g in self.B.GAP_PAGES + self.B.COMPARISONS if g.get("retired")}

    def settled(self, key: str) -> bool:
        """Two separate checks called this figure right. One is not enough: trial 4 excused a wrong $1,499 as an old snapshot, and
        remembering that would have hidden it for good."""
        return (self.ledger["confirmed"].get(key) or {}).get("times", 0) >= 2

    def code(self, p):
        if p.get("track_only"):
            return None, None, None
        try:
            c, _sv, after, day = self.B.best_offer(p)
            return c, after, day
        except Exception:  # noqa: BLE001
            return None, None, None

    def line(self, slug: str) -> str:
        p, B = self.rec[slug], self.B
        price = p.get("price")
        c, after, day = self.code(p)
        out = [f"{slug} | {p['name'][:110]}"]
        host = re.sub(r"^www\.", "", urlsplit(p.get("url") or "").netloc) or f"{p['brand']}'s store"
        if p.get("not_retail") or p.get("no_store"):   # trial 3: a Powerwall estimate from energysage.com became "Tesla's price"
            return "- " + " | ".join(out + [f"NOT SOLD AT A STORE PRICE ({p.get('not_retail') or p.get('no_store')}): never give it one, leave what the page says"])
        if price is None:
            a = B.amz_price(p["asin"]) if p.get("asin") else None
            out.append(f"Amazon listing, today's price {a}" if a else "no price on record")
        else:
            out.append(f"${price:,.2f} at {host} (read {B.verified_on(p)})")
        if p.get("list_price"):
            out.append(f"regular price ${p['list_price']:,.2f}")
        d = p.get("deal") or {}
        if d.get("auto_total") is not None:
            out.append(f"${d['auto_total']:,.2f} was the cart total on {B.verified_on(p)} after an automatic discount, which may have ended")
        if c:   # the build's own figure, with no test date: the date is often another product's test (trial 1 misquoted it)
            out.append(f"${after:,.2f} through our link with code {c['code']}")
        out.append("SOLD OUT: its price is the last listed one" if p.get("in_stock") is False else f"pre-order, ships {p['preorder']}" if p.get("preorder")
                   else f"ships later: {p['lead']}" if p.get("lead") else "in stock")
        old = [f"${v:,.2f} from {d0}" for d0, v in self.past.get(slug, []) if v != price][-4:]
        if old:
            out.append("OLD prices, no longer true: " + ", ".join(old))
        return "- " + " | ".join(out)

    def known(self, slug: str) -> set:
        p = self.rec[slug]
        d = p.get("deal") or {}
        vals = [p.get("price"), p.get("list_price"), self.code(p)[1], d.get("auto_total"), d.get("regular"), p.get("amz_others_from"),
                (self.B.AMZ_PRICES.get(p.get("asin")) or {}).get("price")]
        return {round(float(v), 2) for v in vals if v is not None}

    def old(self, slug: str) -> dict:
        """{old figure: what it was}: past prices, and past prices less today's code."""
        p = self.rec[slug]
        c = self.code(p)[0]
        out: dict = {}
        for d0, v in self.past.get(slug, []):
            out[round(v, 2)] = f"the price from {d0}"
            if c and c.get("type") == "percent":
                out.setdefault(round(v * (1 - c["value"] / 100), 2), f"the price from {d0} less code {c['code']}")
        return {v: w for v, w in out.items() if v not in self.known(slug)}


def sentences(text: str) -> list[tuple[str, str]]:
    """(sentence, its line) of the published text; a table row stays one piece, so its figures keep the product's name."""
    out = []
    for line in text.split("\n"):
        line = line.strip(" |")
        out += [(line, line)] if " | " in line else [
            (s, line) for s in re.split(r"(?<=[a-z0-9)\]])[.;]\s+(?=[A-Z$(])", line) if s.strip()]
    return out


def suspects(F: Facts, page: str, text: str, lint: list[dict] | None = None, all_: bool = False) -> list[dict]:
    slugs = sorted(s for s in F.on.get(page, ()) if s in F.rec)
    now = set().union(*(F.known(s) for s in slugs)) if slugs else set()
    olds = {s: F.old(s) for s in slugs}
    out, seen = [], set()
    for sent, line in sentences(text):
        for m in MONEY.finditer(sent):
            v = round(float(m.group(1).replace(",", "")), 2)
            if v < 10:
                continue
            who = [s for s in slugs if v in olds[s]]
            if v in now:   # another listed product costs this today: only a line that names the moved product is suspicious
                who = [s for s in who if any(p.search(line) for p in F.names.get(s, []))]
            if not who:
                continue
            k = hashlib.sha1("|".join([page, sent, f"{v}"] + [f"{s}={F.rec[s].get('price')}" for s in who]).encode()).hexdigest()[:16]
            if k in seen or (F.settled(k) and not all_):
                continue
            seen.add(k)
            i = m.start()
            out.append({"key": k, "figure": v, "text": sent[max(0, i - 160):i + 120], "also_current": v in now,
                        "why": "; ".join(f"{olds[s][v]} of {s}, now ${F.rec[s]['price']:,.2f}" if F.rec[s].get("price") else f"{olds[s][v]} of {s}" for s in who[:3])})
    for f in lint or []:
        k = hashlib.sha1(f"{page}|{f['kind']}|{f['says']}|{f['record']}".encode()).hexdigest()[:16]
        if f["kind"] in ("price", "stock", "preorder") and k not in seen and (all_ or not F.settled(k)):
            seen.add(k)
            out.append({"key": k, "figure": None, "text": f["says"][:280], "also_current": False, "why": f"{f['product']}: record says {f['record']}"})
    return out


SECTION = """
## WHOLE-PAGE CHECK: this overrides "don't touch other products' facts"
Check every product on this page, not only the changed ones. The fact sheet is today's truth for each listed product at its
own brand's store:

{sheet}

Figures and words a script finds suspicious. It cannot read context, so many are right as they stand:
{sus}

Most pages need no edit at all. Only these three things are errors here:
1. A PRICE of a listed product at its own brand's store, or through our link, that is older than the sheet and is given as its
   price (undated, "last listed at", or with an old read date, in the text, a table cell or a Sources line). Put the sheet's
   figure with the sheet's read date. For a sold-out product write "last listed at $X".
2. A FIGURE OR CONCLUSION THAT RESTS ON ONE: a sum, difference, price per Wh, ranking, "cheaper", "over budget", advice. Redo the
   arithmetic and turn the conclusion when it turns. Keep to the kind of price the page
   compares: code price with code price, store price with store price.
3. A FALSE STOCK STATE: the text offers a product as in stock, orderable or shipping now and the sheet says SOLD OUT, or says
   sold out and the sheet says in stock; or says in stock and the sheet says pre-order (write "pre-order", keep the ship date); or a
   ship date that has passed.

A past comparison the page still uses to recommend, reject or rank a product ("not recommended: on 18 November it cost $151 more than
its parts") is not history: redo it at the sheet's prices, and turn or cut the advice that rested on it.

These are right, leave them exactly as they are:
- history that says it is history: the newer price or a past-tense word stands beside it. An old read date alone is not history: a
  Sources line or cell "X: $1,499 (read 2026-11-18)" for a listed product still gives its price, so it gets today's ("it was $X during the November sale", "$Y on 2026-11-21, now $Z", "earlier store prices were");
- a figure or stock state the page read LATER than the sheet did (compare the read dates): the page is newer, leave it;
- a store's own shipping words ("ships within 6-8 weeks", "ships starting early March") until the date they give has passed, even when
  the sheet names a day; the sheet's day is often worked out from such words;
- a store's listed price. Never bring in an automatic cart discount as a product's price where the text does not already quote the
  cart: such sales end without notice. A regular or list price; another seller's price (Amazon, Best Buy, Home Depot, a dealer, an installed cost); an accessory,
  variant, bundle or product the sheet does not list; a figure that only happens to equal an old price;
- every date a code was tested, and every read date beside a figure that is still right. The sheet's code prices are current: never
  remove one that agrees with it, and never write a test date for one you change (say "with code X", without a date);
- a sentence that is true but could say more. Do not add a status, a price, a code, a date or a product to it.

An edit that only adds or refreshes a date, adds "pre-order" or "last listed", or rewords a true sentence is itself an error.
Keep each edit to the words that are wrong and keep the sentence's shape, its product names and its row labels. When one figure
changes, change it everywhere on the page, Sources included, so no two places disagree. Touch only shopper text, never fields like
"updated" or "checked". Never use a figure that is neither in the sheet nor on the page, except one you worked out: then give the
sum in "calc". When you cannot tell, leave the text and say so in "unsure".
"""
RETURN = """Return JSON: {{"edits": [{{"old": "<exact text copied from the SOURCE, unique within it>", "new": "<replacement>",
"why": "<short>", "calc": ["<each dollar figure in new that you worked out, as plain arithmetic: 1699 + 2*949 = 3597>"]}}], "kept": [{{"n": <suspect number left as it is>, "why": "<short>"}}], "unsure": ["<what you could not
settle>"], "notes": ""}}. Every suspect is either fixed by an edit or listed in "kept"."""
EDIT = {"type": "object", "properties": {**G.SCHEMA["properties"]["edits"]["items"]["properties"], "calc": {"type": "array", "items": {"type": "string"}}},
        "required": ["old", "new"]}
SCHEMA = {"type": "object", "properties": {"edits": {"type": "array", "items": EDIT}, "notes": {"type": "string"},
          "unsure": {"type": "array", "items": {"type": "string"}},
          "kept": {"type": "array", "items": {"type": "object", "properties": {"n": {"type": "integer"}, "why": {"type": "string"}}, "required": ["n"]}}},
          "required": ["edits", "kept"]}

# An edit whose added and removed words are all of these, with the same figures, says nothing new (trial 1: half of the edits).
# Anything else goes through: trial 4 dropped "every row except the Jackery 2000 v2" -> "every row" on a page where the Jackery's
# price had just been corrected, which would have left the page contradicting itself.
NOISE = set("read checked on at as of the a an is are was were and or it its in by to for with from this that price store last listed current "
            "pre-order pre-orders preorder also still now date shown standalone which be been".split())


def _sum_ok(line: str) -> float | None:
    """The result of "1699 + 2*949 = 3597" when it holds to the cent (or to the digits given), else None."""
    line = re.sub(r"\bround\s*(?=\()", "", line.replace("≈", "="))
    left, _, right = line.replace(",", "").replace("$", "").replace("×", "*").replace("÷", "/").replace("−", "-").partition("=")
    if not right or not re.fullmatch(r"[\d.\s+*/()-]+", left) or not (m := re.match(r"\s*(-?\d+(?:\.\d+)?)", right)):
        return None
    try:
        v = eval(left, {"__builtins__": {}})   # noqa: S307  digits and + - * / ( ) only
    except (SyntaxError, ZeroDivisionError, TypeError):
        return None
    digits = len(m.group(1).partition(".")[2])
    return abs(float(m.group(1))) if abs(v - float(m.group(1))) <= max(0.011, 0.51 * 10 ** -digits) else None


def re_nums(s: str) -> list[float]:
    """Every number in the day's changes ("price: 549.0 → 499.0" has no dollar sign)."""
    return [round(float(x.replace(",", "")), 3) for x in re.findall(r"\d[\d,]*(?:\.\d+)?", s)]


def judge(e: dict, src: str, text: str, allowed: set, changes: str = "") -> str | None:
    """Why the script drops an edit, or None. The model's word is not enough for either rule (trial 1, 2026-12-30: half of its
    edits only re-dated or reworded true sentences)."""
    old, new = e["old"], e["new"]
    fig = lambda s: sorted(round(float(x.replace(",", "")), 3) for x in re.findall(r"\$\s?(\d[\d,]*(?:\.\d+)?)", s))  # noqa: E731
    a, b = fig(old), fig(new)
    words = lambda s: Counter(re.findall(r"[a-z0-9$%.×+'-]*[a-z0-9]", re.sub(r"\b20\d\d-\d\d-\d\d\b", " ", re.sub(r"<[^>]+>", " ", s)).lower()))  # noqa: E731
    wa, wb = words(old), words(new)
    if set(a) == set(b) and not (set((wa - wb) + (wb - wa)) - NOISE):
        return "only a date, a status label or wording"
    if re.match(r"\s*[\"']?(updated|checked|published)\b", old):
        return "a page field"
    dates = lambda s: set(re.findall(r"(?:tested|passed|accepted)[^.;()]{0,60}?(20\d\d-\d\d-\d\d)", s))  # noqa: E731
    odd_day = dates(new) - dates(old) - dates(changes)
    if odd_day:
        return f"a code-test date the text did not have: {sorted(odd_day)}"
    worked = {round(v, 3) for v in map(_sum_ok, e.get("calc") or []) if v is not None}
    have = allowed | set(fig(src)) | set(fig(text)) | set(fig(changes)) | set(re_nums(changes)) | worked
    odd = [v for v in b if v not in a and not any(abs(v - h) < 0.006 for h in have)]
    return f"figure with no source and no sum that holds: {odd[:3]}" if odd else None


def prompt(F: Facts, page: str, source: str, src: str, text: str, sus: list[dict], changes: str, today: str) -> str:
    sheet = "\n".join(F.line(s) for s in sorted(F.on.get(page, ())) if s in F.rec)
    lines = "\n".join(f"{i}. \"…{x['text']}…\": {'$' + format(x['figure'], ',.2f') + ' is ' if x['figure'] else ''}{x['why']}"
                      + (" (also a current price of another listed product)" if x["also_current"] else "") for i, x in enumerate(sus, 1)) or "(none)"
    t = G.PROMPT
    a, b = t.index("- If nothing on the page depends on the changes, return no edits."), t.index("SOURCE ({source}")
    section = SECTION.replace("{sheet}", sheet.replace("{", "{{").replace("}", "}}")).replace("{sus}", lines.replace("{", "{{").replace("}", "}}"))
    t = t[:a] + section + "\n" + RETURN + "\n\n" + t[b:]
    return t.format(today=today, changes=changes or "(nothing changed today: this is the page's periodic whole-page check)", source=source,
                    entry=page, src=src[:60000], page=text)


HARD = ("figure with", "does not match", "a code-test date")   # an edit refused for these leaves the page half corrected if the others go in


def apply(src: str, edits: list[dict], text: str = "", allowed: set | None = None, changes: str = "") -> tuple[str, list[dict], list[dict]]:
    """The page's source with the edits that pass judge() and match exactly once, as pages.run applies them."""
    kept, bad, src0 = [], [], src
    for e in edits:
        why = judge(e, src0, text, allowed or set(), changes)
        if why:
            bad.append({**e, "dropped": why})
        elif src.count(e["old"]) == 1:
            src = src.replace(e["old"], e["new"], 1)
            kept.append(e)
        else:
            bad.append({**e, "dropped": "does not match the source exactly once"})
    return src, kept, bad


def remember(F: Facts, page: str, sus: list[dict], res: dict, day: str) -> None:
    for k in res.get("kept") or []:
        if 1 <= k["n"] <= len(sus):
            key = sus[k["n"] - 1]["key"]
            was = F.ledger["confirmed"].get(key) or {}
            if was.get("day") != day:
                F.ledger["confirmed"][key] = {"page": page, "why": k.get("why", "")[:160], "day": day, "times": was.get("times", 0) + 1}
    now = {s["key"] for s in sus} | {k for k in F.ledger["confirmed"] if F.settled(k)}
    for k in [k for k, v in F.ledger["confirmed"].items() if v["page"] == page and k not in now]:
        del F.ledger["confirmed"][k]   # its sentence or the product's price changed
    F.ledger["pages"][page] = day


def check(F: Facts, page: str, source: str, src: str, text: str, changes: str, today: str, lint: list[dict] | None = None) -> dict:
    """Ask for one page; {"edits" that passed, "dropped", "suspects", "answer", "tries", "held", "after"}. A page whose answer keeps an
    edit the script refuses for its figures or its match is held whole: half of a correction makes a page contradict itself."""
    sus = suspects(F, page, text, lint)
    allowed = set().union(*(F.known(s) for s in F.on.get(page, ()) if s in F.rec)) if F.on.get(page) else set()
    ask = prompt(F, page, source, src, text, sus, changes, today)
    for tries in (1, 2):
        res = llm.ask(ask, models=llm.DEEP, schema=SCHEMA, tier="research", label=f"page-full{tries if tries > 1 else ''}-{page}"[:60])
        if res.get("status") == "error":
            return {"status": "error", "reason": res.get("reason", ""), "suspects": sus, "edits": [], "dropped": [], "answer": res, "tries": tries, "held": False, "after": src}
        after, kept, bad = apply(src, res.get("edits") or [], text, allowed, changes)
        hard = [e for e in bad if e["dropped"].startswith(HARD)]
        if not hard:
            break
        ask += ("\n\nYour answer had these edits refused by a script (see \"dropped\"). Answer again in full, every edit included, with them "
                "corrected: \"old\" copied exactly and found once in the SOURCE, and every dollar figure you worked out given in \"calc\" as plain "
                "arithmetic that holds:\n" + json.dumps([{k: e.get(k) for k in ("old", "new", "calc", "dropped")} for e in hard], ensure_ascii=False)[:12000])
    return {"suspects": sus, "edits": [] if hard else kept, "dropped": bad, "answer": res, "tries": tries, "held": bool(hard), "after": src if hard else after}


def rolling(F: Facts, n: int, skip: set) -> list[tuple[str, str]]:
    """[(source, page)]: the n pages whose last whole-page check is oldest, never-checked pages with the most suspects first."""
    if n <= 0:
        return []
    where = {}
    for f in ("src/gaps.py", "src/compare.py"):
        for line in (ROOT / f).read_text().split("\n"):
            if m := G.SLUG_KEY.match(line):
                where.setdefault(m.group(1), f)
    live = [p for p in F.on if p in where and p not in skip and (ROOT / "docs" / f"{p}.html").exists() and not F.retired(p)]
    count = {p: len(suspects(F, p, G.page_text(p))) for p in live}   # about 3 seconds for the whole site
    return [(where[p], p) for p in sorted(live, key=lambda p: (F.ledger["pages"].get(p, ""), -count[p], p))[:n]]


def save(F: Facts) -> None:
    LEDGER.write_text(json.dumps({"pages": dict(sorted(F.ledger["pages"].items())), "confirmed": dict(sorted(F.ledger["confirmed"].items()))},
                                 indent=1, ensure_ascii=False) + "\n")


def oldest_check(F: Facts) -> tuple[int, str]:
    """(pages never checked whole, the oldest check date among the rest)."""
    B = F.B
    live = [g["slug"] for g in B.GAP_PAGES + B.COMPARISONS if not g.get("retired")]
    days = [F.ledger["pages"].get(p) for p in live]
    return sum(d is None for d in days), min((d for d in days if d), default="")


def entry_source(page: str, rev: str | None = None) -> tuple[str, str]:
    """(source file, the page's entry), from this checkout or from a commit."""
    for f in ("src/gaps.py", "src/compare.py"):
        t = subprocess.run(["git", "show", f"{rev}:{f}"], cwd=ROOT, capture_output=True, text=True).stdout if rev else (ROOT / f).read_text()
        lines = t.split("\n")
        sp = G._entry_span(lines, page)
        if sp:
            return f, "\n".join(lines[sp[0]:sp[1]])
    raise KeyError(page)


def published(page: str, rev: str | None = None) -> str:
    if not rev:
        return G.page_text(page)
    raw = subprocess.run(["git", "show", f"{rev}:docs/{page}.html"], cwd=ROOT, capture_output=True, text=True).stdout
    tmp = ROOT / "docs" / f".fullcheck-{page}.html"
    tmp.write_text(raw)
    try:
        return G.page_text(f".fullcheck-{page}")
    finally:
        tmp.unlink()


def trial(items: list[dict], out: Path, today: str, workers: int) -> None:
    """items: [{"page", "rev": commit or null}]. Writes <out>/<page>.json with the suspects, the answer and the result."""
    import claimlint
    F = Facts()
    out.mkdir(parents=True, exist_ok=True)
    live = [i["page"] for i in items if not i.get("rev")]
    lint: dict = {}
    for f in claimlint.lint(live) if live else []:
        lint.setdefault(f["page"], []).append(f)

    def one(it):
        page, rev = it["page"], it.get("rev")
        source, src = entry_source(page, rev)
        text = published(page, rev)
        c = check(F, page, source, src, text, it.get("changes", ""), today, lint.get(page))
        sus, res, kept, bad, tries, held, new = (c[k] for k in ("suspects", "answer", "edits", "dropped", "tries", "held", "after"))
        (out / f"{page}.json").write_text(json.dumps({**it, "source": source, "suspects": sus, "answer": res, "applied": kept, "dropped": bad, "tries": tries, "held": held,
                                                      "before": src, "after": new}, indent=1, ensure_ascii=False))
        print(f"{page}: {len(sus)} suspects, {len(kept)} edits, {len(bad)} dropped, {len(res.get('kept') or [])} kept"
              + (", second try" if tries == 2 else "") + (", HELD" if held else "")
              + (f", ERROR {res.get('reason', '')[:120]}" if res.get("status") == "error" else ""), flush=True)
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(one, items))


def main() -> int:
    a = sys.argv[1:]
    opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d  # noqa: E731
    if a[:1] == ["suspects"]:
        F = Facts()
        for page in a[1:]:
            print(f"## {page}")
            print("\n".join(F.line(s) for s in sorted(F.on.get(page, ()))))
            for i, x in enumerate(suspects(F, page, published(page)), 1):
                print(f"{i}. {x['figure']} | {x['why']} | …{x['text']}…")
        return 0
    if a[:1] == ["trial"]:
        trial(json.loads(Path(opt("--list")).read_text()), Path(opt("--out")), opt("--today") or __import__("datetime").date.today().isoformat(), int(opt("--workers", "8")))
        return 0
    raise SystemExit(__doc__)


if __name__ == "__main__":
    sys.exit(main())
