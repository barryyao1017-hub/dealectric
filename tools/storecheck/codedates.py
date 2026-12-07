#!/usr/bin/env python3.12
"""Every code named in a hand-written page carries its last cart-test pass date (Barry, 2026-12-07).

Generated text (product pages, brand code pages, tables, offers.json) prints each code's date at every build. The typed
text of src/gaps.py and src/compare.py pages (DLC-429 step 3) does not, so after the daily cart tests this step walks
every mention of a live code there and, once per sentence or table cell:
  - updates the date of a test phrase that already follows the code in that sentence ("last passed 2026-12-03",
    "accepted in BLUETTI's cart on 2026-12-01", "cart-tested 2026-12-02", ...), keeping its wording;
  - else adds the site's standard phrase after the code: "(tested daily in BLUETTI's cart, last passed 2026-12-07)".
The date is the code's latest passing cart test: on a product the sentence links (/go/<slug> or /products/<slug>/)
when there is one, on a kit for a kit phrase (src/kits-tested.json), else on any product. A code the store blocked
today keeps the date it last passed (Barry, 12-07); a refused code is retired by the store check as before. Source
lines (citations with their own read date), titles, descriptions and row model names are left alone. No model call.

    python3.12 tools/storecheck/codedates.py [--dry-run] [--verbose]
The store check runs it in `publish`, before the build.
"""
from __future__ import annotations

import ast
import html
import json
import re
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

DATE = r"\d{4}-\d{2}-\d{2}"
# where a sentence or cell ends
END = re.compile(r"(?<=[.!?])(?=\s+[A-Z(<\"“])|(?<=[.!?])(?=<)|</(?:li|td|th|p|h[1-6]|tr|ul|ol)>|<(?:br|li|p|tr|td|h[1-6])\b")
KIT = r"(?: on (?:this|these|the) kits?)?"
# test phrases already written after a code; group "d" is the date
PHRASES = [re.compile(p) for p in (
    rf"last passed(?: a cart test)?{KIT}(?: on)? (?P<d>{DATE})",
    rf"(?:last )?(?:cart-)?tested{KIT}(?: in [^;()<]{{1,40}}? cart)?(?: on)? (?P<d>{DATE})",
    rf"accepted(?: in [^;()<]{{1,40}}? cart| at checkout)?(?: on)? (?P<d>{DATE})",
    rf"cart accepted (?:it|them)(?: for both)? on (?P<d>{DATE})",
    rf"passed (?:in [^;()<]{{1,40}}? cart|a cart test{KIT}){KIT}(?: on)? (?P<d>{DATE})",
)]
SKIP_KEYS = {"slug", "products", "title", "h1", "desc", "description", "question", "sources", "url", "href", "flow",
             "ptype", "published", "checked", "updated", "model", "brand", "track", "kit", "asin", "image", "method"}


def live_codes():
    d = json.loads((ROOT / "src" / "coupons.json").read_text())
    out: dict[str, list] = {}
    for c in d["codes"]:
        if c.get("publish") and c.get("result") == "works" and not c.get("retired_at") and not c.get("withdrawn_at"):
            out.setdefault(c["code"], []).append(c)
    return out


def kit_passes():
    """{code: [(kit slug, variant product slugs, date)]} for kits whose cart test passed with the code."""
    f = ROOT / "src" / "kits-tested.json"
    out: dict[str, list] = {}
    for slug, t in (json.loads(f.read_text()) if f.exists() else {}).items():
        if t.get("pass") and t.get("code"):
            out.setdefault(t["code"], []).append((slug, set(t.get("variants") or {}), t["date"]))
    return out


def pass_date(c, slugs=()):
    ok = [t for t in c["tests"] if t["discount"] > 0]
    mine = [t["date"] for t in ok if t["product"] in slugs]
    return max(mine or [t["date"] for t in ok], default=None)


class Stamper:
    def __init__(self, B):
        self.B = B
        self.codes = live_codes()
        self.kits = kit_passes()
        brands = {p["brand"].lower() for p in B.ALL_PRODUCTS}
        self.brand_of = {p["slug"]: p["brand"] for p in B.ALL_PRODUCTS}
        self.hosts: dict[str, set] = {}
        for p in B.PRODUCTS:
            h = urllib.parse.urlsplit(p.get("url") or "").netloc.lower().removeprefix("www.")
            if h and "amazon." not in h:
                self.hosts.setdefault(p["brand"], set()).add(h)
        # a code that is also a word on the pages (FOPO is a brand) counts only after the word "code"
        self.wordlike = {k for k in self.codes if k.lower() in brands}
        alt = "|".join(re.escape(k) for k in sorted(self.codes, key=len, reverse=True))
        self.rx = re.compile(rf"(?<![A-Za-z0-9=/_-])(?:{alt})(?![A-Za-z0-9_-])")
        self.n = {"updated": 0, "added": 0, "current": 0, "ambiguous": 0}
        self.log: list[str] = []

    def entry(self, code, seg):
        """The coupons.json entry this mention means (a code string some brands share), or None if unclear."""
        cs = self.codes[code]
        if len(cs) == 1:
            return cs[0]
        low = html.unescape(seg).lower()
        linked = {self.brand_of[x] for x in re.findall(r"/(?:go|products)/([a-z0-9-]+)", seg) if x in self.brand_of}
        for hit in (lambda c: c["brand"] in linked,
                    lambda c: c["brand"].lower() in low,
                    lambda c: any(h in low for h in self.hosts.get(c["brand"], ()))):
            named = [c for c in cs if hit(c)]
            if len(named) == 1:
                return named[0]
        return None

    def date_for(self, c, seg, kitphrase):
        slugs = set(re.findall(r"/(?:go|products)/([a-z0-9-]+)", seg))
        if kitphrase or "kit" in seg.lower():
            ks = [d for k, var, d in self.kits.get(c["code"], []) if k in slugs or var & slugs or k in seg]
            if ks:
                return max(ks)
            if kitphrase:
                return None   # a kit's own date we cannot place: leave that phrase as written
        return pass_date(c, slugs)

    def text(self, s: str, where: str) -> str:
        out, pos, i = [], 0, 0
        while True:
            m = self.rx.search(s, i)
            if not m:
                break
            code = m.group(0)
            i = m.end()
            lt, gt = s.rfind("<", 0, m.start()), s.rfind(">", 0, m.start())
            if lt > gt:   # inside a tag (an href, an attribute)
                continue
            if code in self.wordlike and not re.search(r"(?i)codes?\W{0,3}(?:<code>|<strong>)?$", s[max(0, m.start() - 16):m.start()]):
                continue
            e = END.search(s, m.end())
            send = e.start() if e else len(s)
            start = max((x.end() for x in END.finditer(s, 0, m.start())), default=0)
            seg = s[start:send]
            # once per sentence: an earlier mention of the same code in this sentence already took the date
            if self.rx.pattern and re.search(rf"(?<![A-Za-z0-9=/_-]){re.escape(code)}(?![A-Za-z0-9_-])", s[start:m.start()]):
                continue
            c = self.entry(code, seg)
            if not c:
                self.n["ambiguous"] += 1
                continue
            # the stretch this mention owns: up to the next other code in the sentence
            nxt = self.rx.search(s, m.end(), send)
            own_end = nxt.start() if nxt and nxt.group(0) != code else send
            hit = None
            for rx in PHRASES:
                h = rx.search(s, m.end(), own_end)
                if h and (hit is None or h.start() < hit.start()):
                    hit = h
            if hit:
                new = self.date_for(c, seg, "kit" in hit.group(0))
                old = hit.group("d")
                if new and new > old:
                    out.append(s[pos:hit.start("d")] + new)
                    pos = hit.end("d")
                    self.n["updated"] += 1
                    self.log.append(f"{where}: {code} {old} -> {new}")
                else:
                    self.n["current"] += 1
                i = max(i, hit.end())
                continue
            new = self.date_for(c, seg, False)
            if not new:
                continue
            at = m.end()
            tail = re.match(r"(?:</(?:code|strong|b)>)*(?:\s+codes?\b(?:</(?:strong|b)>)?)?", s[at:])
            at += tail.end()
            how = "checked by hand" if c.get("hand_checked") else self.B.tested_word(new)
            phrase = f" ({how} in {html.escape(c['brand'], quote=False)}'s cart, last passed {new})"   # every field here is HTML
            out.append(s[pos:at] + phrase)
            pos = at
            i = at
            self.n["added"] += 1
            self.log.append(f"{where}: {code} + {new}")
        out.append(s[pos:])
        return "".join(out)

    def value(self, v, key, where):
        if key in SKIP_KEYS:
            return v
        if isinstance(v, str):
            return self.text(v, where) if self.rx.search(v) else v
        if isinstance(v, list):
            return [self.value(x, None, where) for x in v]
        if isinstance(v, tuple):
            return tuple(self.value(x, None, where) for x in v)
        if isinstance(v, dict):
            return {k: self.value(x, k, where) for k, x in v.items()}
        return v


def run(dry: bool) -> Stamper:
    """Passes until nothing changes (a stamp can settle the sentence a later mention is read against)."""
    import build as B
    st = Stamper(B)
    total = {k: 0 for k in st.n}
    for _ in range(3):
        st.n = {k: 0 for k in st.n}
        changed = one_pass(st, B, dry)
        for k in ("added", "updated"):
            total[k] += st.n[k]
        total["current"], total["ambiguous"] = st.n["current"], st.n["ambiguous"]
        if not changed or dry:
            break
    st.n = total
    return st


def one_pass(st: Stamper, B, dry: bool) -> bool:
    import pagelist
    live = {g["slug"] for g in B.GAP_PAGES + B.COMPARISONS if not g.get("retired")}
    changed = False
    for path in pagelist.SOURCES:
        text, ents = pagelist._entries(path)
        edits = []
        for slug, (e, keys) in ents.items():
            if slug not in live:
                continue
            for k, vn in zip(keys, e.values):
                if k in SKIP_KEYS:
                    continue
                v = ast.literal_eval(vn)
                nv = st.value(v, k, f"{slug}.{k}")
                if nv != v:
                    edits.append((pagelist._pos(text, vn.lineno, vn.col_offset), pagelist._pos(text, vn.end_lineno, vn.end_col_offset), repr(nv)))
        for a, b, s in sorted(edits, reverse=True):
            text = text[:a] + s + text[b:]
        if edits and not dry:
            ast.parse(text)
            (ROOT / path).write_text(text)
            changed = True
    return changed


def main(argv: list[str]) -> int:
    st = run("--dry-run" in argv)
    if "--verbose" in argv:
        print("\n".join(st.log))
    n = st.n
    print(f"codedates: {n['added']} dates added, {n['updated']} updated, {n['current']} already current, "
          f"{n['ambiguous']} mentions of a shared code with no brand in the sentence" + (" (dry run)" if "--dry-run" in argv else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
