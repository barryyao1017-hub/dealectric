"""Seasonal sales (Barry, 2026-12-16; growth/seasonal/README.md): the brands' own sale events, the shopping events they
belong to, and the event pages built from them. One file, src/seasonal.json, holds all three:

  events  the shopping calendar: each event's name, the words a sale's name uses for it, whether it comes back every year
          and its cycles ({"2026": {"start", "end"}}). A cycle's dates are the usual window; a brand's own phase dates win.
  brands  each brand's sale phases as its US store or affiliate network published them: {event, cycle, name, headline,
          start, end, url, code, source, seen, first_seen}. The daily store check writes them (tools/seasonal/harvest.py).
  pages   the event pages (slug -> {event, cycle, title words, categories, created, retired?}); the page flow adds them
          (tools/pageflow/seasonpages.py) and the retire rule ends them (tools/pageflow/retire.py). Black Friday 2026's pages
          are listed with "legacy": "bfcm" (rendered by build.py's Black Friday code, retired by the same rule).

Everything here is pure: dates in, states out. build.py renders from it, so a daily rebuild moves every page and sale line
along with the calendar (a sale line drops off the day its sale ends) without hand edits.
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import os
import re

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "seasonal.json")
LEAD_DAYS = 21          # an event page goes up this many days before its cycle starts (ChatGPT's stored copy needs a crawl)
GRACE_DAYS = 7          # after the event ends, its pages stay (as "ended") this long before the retire rule takes them
SALE_LINE_AHEAD = 7     # a coming sale shows on pages this many days before it starts


def today() -> str:
    return _dt.date.today().isoformat()


def load() -> dict:
    try:
        with open(PATH, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"events": {}, "brands": {}, "pages": {}}


def save(d: dict) -> None:
    with open(PATH, "w", encoding="utf-8") as f:
        f.write(json.dumps(d, indent=1, ensure_ascii=False) + "\n")


def add_days(day: str, n: int) -> str:
    return (_dt.date.fromisoformat(day) + _dt.timedelta(days=n)).isoformat()


def days_between(a: str, b: str) -> int:
    return (_dt.date.fromisoformat(b) - _dt.date.fromisoformat(a)).days


# ---------------------------------------------------------------- events

def classify(text: str, d: dict | None = None) -> str:
    """The event a sale belongs to, from its name or headline ('Holiday Sale' -> christmas); 'brand-sale' when none fits."""
    d = d or load()
    t = (text or "").lower()
    for eid, e in sorted(d["events"].items(), key=lambda x: x[1].get("priority", 50)):
        if e.get("words") and re.search(e["words"], t):
            return eid
    return "brand-sale"


def cycle_for(eid: str, day: str, d: dict | None = None) -> str | None:
    """The cycle (year key) a sale on `day` belongs to: the one whose window, widened by the lead and grace days, holds it;
    else the next one to come."""
    d = d or load()
    cyc = (d["events"].get(eid) or {}).get("cycles") or {}
    best = None
    for k, c in sorted(cyc.items()):
        s, e = c.get("start"), c.get("end")
        if s and e and add_days(s, -45) <= day <= add_days(e, GRACE_DAYS):
            return k
        if s and s >= day and best is None:
            best = k
    if best is None and eid == "brand-sale":
        return day[:4]
    return best or (sorted(cyc)[-1] if cyc else day[:4])


def phase_state(ph: dict, day: str | None = None) -> str:
    """coming / on / ended, from the phase's own dates (the brand's published ones)."""
    day = day or today()
    s, e = ph.get("start"), ph.get("end")
    if e and e < day:
        return "ended"
    if s and s > day:
        return "coming"
    if not (s or e) and ph.get("announced"):
        return "coming"
    if not (s or e) and ph.get("seen") and days_between(ph["seen"], day) > 3:
        return "ended"   # an undated sale nobody has seen for days is treated as over
    return "on"


def phases(brand: str, d: dict | None = None, event: str | None = None, cycle: str | None = None) -> list[dict]:
    d = d or load()
    out = [p for p in d["brands"].get(brand, []) if (event is None or p["event"] == event) and (cycle is None or p.get("cycle") == cycle)]
    return sorted(out, key=lambda p: (p.get("start") or "", p.get("name", "")))


def live_phases(brand: str, d: dict | None = None, day: str | None = None) -> list[dict]:
    """The brand's sales running today or starting within SALE_LINE_AHEAD days: what a page's sale line names."""
    day = day or today()
    out = []
    for p in phases(brand, d):
        st = phase_state(p, day)
        if st == "on" or (st == "coming" and p.get("start") and p["start"] <= add_days(day, SALE_LINE_AHEAD)):
            out.append(p)
    return out


def window(eid: str, cyc: str, d: dict | None = None) -> tuple[str | None, str | None]:
    """The event cycle's dates: the calendar window, stretched to cover every brand phase filed under it."""
    d = d or load()
    c = ((d["events"].get(eid) or {}).get("cycles") or {}).get(cyc) or {}
    s, e = c.get("start"), c.get("end")
    for ph in (p for ps in d["brands"].values() for p in ps if p["event"] == eid and p.get("cycle") == cyc):
        if ph.get("start") and (not s or ph["start"] < s):
            s = ph["start"]
        if ph.get("end") and (not e or ph["end"] > e):
            e = ph["end"]
    return s, e


def event_state(eid: str, cyc: str, d: dict | None = None, day: str | None = None) -> str:
    """lead (inside LEAD_DAYS before the start) / coming / on / ended / over (past the grace days) / unknown (no dates)."""
    day = day or today()
    s, e = window(eid, cyc, d)
    if not (s and e):
        return "unknown"
    if day < s:
        return "lead" if day >= add_days(s, -LEAD_DAYS) else "coming"
    if day <= e:
        return "on"
    return "ended" if day <= add_days(e, GRACE_DAYS) else "over"


def phase_id(brand: str, eid: str, cyc: str, name: str) -> str:
    return hashlib.sha1(f"{brand}|{eid}|{cyc}|{re.sub(r'[^a-z0-9]+', ' ', name.lower()).strip()}".encode()).hexdigest()[:10]


# ---------------------------------------------------------------- pages

def live_pages(d: dict | None = None) -> dict:
    d = d or load()
    return {s: p for s, p in d["pages"].items() if not p.get("retired")}


def page_state(slug: str, d: dict | None = None, day: str | None = None) -> str:
    d = d or load()
    p = d["pages"].get(slug)
    if not p:
        return "unknown"
    if p.get("retired"):
        return "dormant" if p["retired"].get("mode") == "dormant" else "retired"
    return event_state(p["event"], p["cycle"], d, day)


_CODEISH = re.compile(r"\b(?=[A-Z0-9]*\d)(?=[A-Z0-9]*[A-Z])[A-Z0-9]{4,}\b")
_NOISE = re.compile(r"\((?:all|global|us|usa)[^)]*\)|-\s*all markets|\ball regions\b|\bshop now\b|<link>.*?</link>", re.I)


def clean_name(name: str, code: str = "") -> str:
    """A sale's public name without any code in it ('December Deals 12% OFF - AFFAP12 (All Regions)' -> 'December Deals
    12% OFF'): a code is printed only where it passed a cart test, so a sale line never carries one."""
    t = _NOISE.sub(" ", name or "")
    if code:
        t = re.sub(re.escape(code), " ", t, flags=re.I)
    t = re.sub(r"\b(?:with\s+)?(?:promo\s+|coupon\s+|discount\s+)?code\s*[:\-]?\s*", " ", t, flags=re.I)
    t = _CODEISH.sub(" ", t)
    t = re.sub(r"\s+", " ", t)
    return re.sub(r"^[\s\-–—:|,]+|[\s\-–—:|,]+$", "", t)


def short_date(day: str) -> str:
    x = _dt.date.fromisoformat(day)
    return f"{x.strftime('%b')} {x.day}"


def span(ph: dict) -> str:
    s, e = ph.get("start"), ph.get("end")
    if s and e:
        return short_date(s) if s == e else f"{short_date(s)}–{short_date(e) if s[:7] != e[:7] else short_date(e).split()[1]}"
    if e:
        return f"until {short_date(e)}"
    if s:
        return f"from {short_date(s)}"
    return "no end date given"
