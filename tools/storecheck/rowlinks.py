"""Check the links typed into comparison-table rows that have no product record (Barry, 2026-12-04).

A row with a record gets its link from the catalog, and tools/linkcheck.py checks that link every day. A row typed
straight into a page in src/gaps.py (a rival model, a maker we have no program with) carries its own `url` and,
for Amazon, its own `asin`, and nothing re-read them: on 12-04 the golf page's vívoactive 5 row linked Garmin's
Forerunner 265 page, and the H2D row linked another store than the one whose price it quoted.

For every distinct typed URL this opens the page in a background Agent Chrome tab (stores answer plain clients with
429s and bot walls) and judges:
  BROKEN    the store answers 4xx/5xx or a "not found" page
  DELISTED  it lands on the store's home, a collection or a search page
  MISMATCH  the page it lands on does not name the row's model (every model number of the row's name, and at least
            half of its other words, must appear in the landed title, heading or URL)
  MOVED     it lands on another host or path that still names the model (update the row's url; not a shopper problem)
  UNANSWERED a bot wall or no page after the wait (never counted as a finding)
For rows with an `asin`, it compares the row's model with the Amazon title tools/amzprice.py read today
(src/amazon_prices.json "title"); a listing that redirects to another ASIN is amzprice's own flag.

No traffic of ours is created: dealectric.com is never opened, an Amazon URL is opened without its tag (no Associates
click), and affiliate-network URLs are never followed.

    python3.12 tools/storecheck/rowlinks.py [--date D] [--tabs 3] [--limit N] [--url U]
        writes growth/codes/<D>-rowlinks.json (rows, findings, summary_line) and prints one line per finding
"""
from __future__ import annotations

import datetime as dt
import json
import queue
import re
import sys
import threading
import time
import unicodedata
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))

OUT_DIR = ROOT / "growth" / "codes"
AMZ = ROOT / "src" / "amazon_prices.json"
CONFIRMED = ROOT / "growth" / "storecheck" / "rowlinks-ok.json"   # {url or asin: why a flag was checked and is right}
AFFILIATE = re.compile(r"(^|\.)(tkqlhce|anrdoezrs|dpbolvw|jdoqocy|kqzyfj|qksrv|emjcd|awin1|awin|zenaps|linksynergy|dealectric)\.(com|net)$", re.I)
LISTING = re.compile(r"^(/[a-z]{2}(-[a-z]{2})?)?(/(collections?|search|pages|shop|category|categories|catalog|catalogsearch)(/[^/]*)?)?/?$", re.I)
NOT_FOUND = re.compile(r"\b404\b|page not found|not be found|no longer available|doesn.t exist|does not exist|product not found|page you requested", re.I)
CHALLENGE = re.compile(r"just a moment|attention required|access denied|captcha|are you a robot|verify you are human|pardon our interruption|robot check", re.I)
# a tier word names another model of the same number (U3000 vs U3000 Pro); other words of a long row name are left out once
# a model number matched, since stores title pages with their own wording
TIER = {"pro", "max", "plus", "ultra", "mini", "lite", "air", "se", "gen", "xl", "elite", "expansion"}
HOST_GAP = 5.0          # seconds between two page opens on one host
LOAD_WAIT = 25.0
STOP = {"the", "and", "with", "for", "new", "edition", "version", "kit", "set", "bundle", "only", "alone",
        "black", "white", "gray", "grey", "silver", "blue", "green", "red", "pink", "purple", "beige", "x", "in", "of", "one",
        "a", "an", "inch", "in.", "us", "usa", "wh", "w", "mah", "qt", "ft", "gb", "tb", "mm", "front", "rear",
        "station", "power", "portable", "solar", "panel", "battery", "charger", "wireless", "smart", "camera"}

JS_READ = r"""(() => {
  const q = s => { const e = document.querySelector(s); return e ? (e.content || e.innerText || '').trim().slice(0, 200) : ''; };
  const nav = performance.getEntriesByType('navigation')[0] || {};
  return {href: location.href, title: document.title.slice(0, 200), og: q('meta[property="og:title"]'),
          h1: q('h1'), status: nav.responseStatus || 0, ready: document.readyState,
          body: (document.body ? document.body.innerText : '').slice(0, 600)};
})()"""


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)   # 20,000 -> 20000
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def num_forms(n: str) -> list[str]:
    m = re.fullmatch(r"(\d+)k", n)   # "20K" names the 20000 mAh model
    return [n, m.group(1) + "000"] if m else [n]


def tokens(model: str) -> tuple[list[str], list[str]]:
    """(model numbers, other words) of the row's model name; a parenthesis is a variant note, left out."""
    main = re.sub(r"\([^)]*\)", " ", model or "")
    ws = [w for w in norm(main).split() if w not in STOP]
    nums = [w for w in ws if re.search(r"\d", w) and not re.fullmatch(r"\d{1,2}", w) or re.fullmatch(r"[a-z]?\d+[a-z]*", w)]
    return list(dict.fromkeys(nums)), list(dict.fromkeys(w for w in ws if w not in nums and len(w) > 2))


def names_model(model: str, hay: str) -> tuple[bool, str]:
    h = " " + norm(hay) + " "
    flat = h.replace(" ", "")
    nums, words = tokens(model)
    got_n = [n for n in nums if any(re.search(rf"(?<![0-9a-z]){f}(?![0-9])", h) or (len(f) >= 3 and f in flat) for f in num_forms(n))]
    got_w = [w for w in words if f" {w} " in h or (len(w) >= 4 and w in flat)]
    # the model number is the identity: none of the row's model numbers on the landed page is a mismatch; one of them
    # (a size or SKU suffix left off the title) is not
    if nums and not got_n:
        return False, f"missing {', '.join(nums)}"
    if got_n:
        miss_t = [w for w in words if w in TIER and w not in got_w]
        return (False, f"missing {', '.join(miss_t)}") if miss_t else (True, "")
    if words and len(got_w) * 2 < len(words):
        return False, f"missing {', '.join(w for w in words if w not in got_w)}"
    return True, ""


def strip_tag(url: str) -> str:
    u = urlsplit(url)
    if "amazon." not in (u.hostname or ""):
        return url
    q = [(k, v) for k, v in parse_qsl(u.query, keep_blank_values=True) if k not in ("tag", "linkCode", "ascsubtag")]
    return urlunsplit((u.scheme, u.netloc, u.path, urlencode(q), ""))


def collect() -> tuple[dict, dict]:
    import gaps as G
    urls: dict[str, dict] = {}
    asins: dict[str, dict] = {}
    for g in G.GAP_PAGES:
        for r in g.get("rows", []):
            if r.get("slug") or r.get("kit"):
                continue
            name = f'{r.get("brand", "")} {r.get("model", "")}'.strip()
            if r.get("url"):
                e = urls.setdefault(r["url"], {"url": r["url"], "brand": r.get("brand", ""), "model": r.get("model", ""), "name": name, "pages": []})
                e["pages"].append(g["slug"])
            if r.get("asin"):
                e = asins.setdefault(r["asin"], {"asin": r["asin"], "brand": r.get("brand", ""), "model": r.get("model", ""), "name": name, "pages": []})
                e["pages"].append(g["slug"])
    return urls, asins


def judge(e: dict, r: dict) -> tuple[str, str]:
    if r.get("error"):
        return "unanswered", r["error"]
    if (r.get("href") or "").startswith("chrome-error:"):   # 12-12: a network or proxy failure, not the store delisting it
        return "unanswered", f"the browser could not load it ({r.get('href')})"
    text = " ".join(str(r.get(k) or "") for k in ("title", "h1", "body"))
    if CHALLENGE.search(r.get("title") or "") or (not r.get("h1") and CHALLENGE.search(text)):
        return "unanswered", f"bot wall ({(r.get('title') or '')[:60]})"
    if (r.get("status") or 0) >= 400:
        return "broken", f"HTTP {r['status']}"
    if NOT_FOUND.search(" ".join(str(r.get(k) or "") for k in ("title", "h1"))):
        return "broken", f"not-found page ({(r.get('title') or r.get('h1') or '')[:80]})"
    a, b = urlsplit(e["url"]), urlsplit(r.get("href") or "")
    if LISTING.match(b.path or "/") and not LISTING.match(a.path or "/"):
        return "delisted", f"lands on {r.get('href')}"
    hay = " ".join([r.get("title") or "", r.get("og") or "", r.get("h1") or "", (b.path or "").replace("-", " ").replace("_", " ")])
    ok, why = names_model(e["model"], hay)
    if not ok:
        return "mismatch", f"{why}; landed {r.get('href')} titled {(r.get('title') or r.get('h1') or '')[:90]!r}"
    if (a.hostname or "").removeprefix("www.") != (b.hostname or "").removeprefix("www.") or a.path.rstrip("/") != b.path.rstrip("/"):
        return "moved", f"now {r.get('href')}"
    return "ok", ""


def read_pages(entries: list[dict], n_tabs: int) -> dict[str, dict]:
    import codesweep as C
    if not C.browser_ok():
        raise SystemExit("no browser on localhost:9222")
    by_host: dict[str, list[dict]] = {}
    for e in entries:
        by_host.setdefault(urlsplit(e["url"]).hostname or "", []).append(e)
    work: queue.Queue = queue.Queue()
    while any(by_host.values()):   # round-robin over hosts
        for h in list(by_host):
            if by_host[h]:
                work.put(by_host[h].pop(0))
    last: dict[str, float] = {}
    lock = threading.Lock()
    out: dict[str, dict] = {}
    done = [0]

    def worker():
        tab = None
        while True:
            try:
                e = work.get_nowait()
            except queue.Empty:
                break
            host = urlsplit(e["url"]).hostname or ""
            with lock:
                wait = last.get(host, 0) + HOST_GAP - time.monotonic()
                last[host] = time.monotonic() + max(0, wait)
            if wait > 0:
                time.sleep(wait)
            r: dict = {}
            try:
                if tab is None:
                    tab = C.Tab("about:blank")
                tab.call("Page.navigate", url=strip_tag(e["url"]))
                end = time.monotonic() + LOAD_WAIT
                time.sleep(3)
                while time.monotonic() < end:
                    try:
                        r = tab.eval(JS_READ) or {}
                    except Exception:  # noqa: BLE001  (between documents)
                        r = {}
                    if r.get("ready") == "complete" and (r.get("title") or r.get("h1")):
                        time.sleep(1.5)   # a client-rendered store sets its title late
                        r = tab.eval(JS_READ) or r
                        break
                    time.sleep(1.5)
                if not r:
                    r = {"error": "no page after the wait"}
            except Exception as ex:  # noqa: BLE001
                r = {"error": f"{type(ex).__name__}: {str(ex)[:120]}"}
                try:
                    tab and tab.close()
                except Exception:  # noqa: BLE001
                    pass
                tab = None
            with lock:
                out[e["url"]] = r
                done[0] += 1
                if done[0] % 50 == 0:
                    print(f"  read {done[0]}/{len(entries)}", flush=True)
        if tab:
            tab.close()

    ts = [threading.Thread(target=worker) for _ in range(n_tabs)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    return out


def summary_line(rows: list[dict]) -> str:
    c: dict[str, list[str]] = {}
    for r in rows:
        c.setdefault(r["verdict"], []).append(r.get("url") or r.get("asin"))
    parts = [f"{len(c.get('ok', []))} ok"]
    for k in ("broken", "delisted", "mismatch", "moved", "unanswered", "no title"):
        if c.get(k):
            parts.append(f"{len(c[k])} {k}")
    return "row links: " + ", ".join(parts)


def main(argv: list[str]) -> int:
    opt = lambda n, d=None: argv[argv.index(n) + 1] if n in argv else d  # noqa: E731
    day = opt("--date") or dt.datetime.now(dt.timezone.utc).date().isoformat()
    urls, asins = collect()
    entries = [e for e in urls.values() if not AFFILIATE.search(urlsplit(e["url"]).hostname or "")]
    if opt("--url"):
        entries = [e for e in entries if e["url"] == opt("--url")]
    if opt("--limit"):
        entries = entries[: int(opt("--limit"))]
    print(f"rowlinks {day}: {len(entries)} typed URLs, {len(asins)} typed ASINs", flush=True)
    t0 = time.monotonic()
    import japanthrottle as JT  # TEMPORARY Japan trip, off 12-30 (japanthrottle.py)
    reads = read_pages(entries, JT.tabs(int(opt("--tabs", 3))))
    rows = []
    for e in entries:
        r = reads.get(e["url"], {"error": "not read"})
        v, why = judge(e, r)
        rows.append({"url": e["url"], "name": e["name"], "pages": sorted(set(e["pages"])), "verdict": v, "detail": why,
                     "landed": r.get("href"), "title": (r.get("title") or "")[:120]})
    amz = json.loads(AMZ.read_text()).get("asins", {}) if AMZ.exists() else {}
    if not opt("--url"):
        for a, e in asins.items():
            t = (amz.get(a) or {}).get("title")
            if not t:
                v, why = "no title", "amzprice read no title today (no price, a redirect, or before titles were kept)"
            else:
                ok, why = names_model(e["model"], t)
                v, why = ("ok", "") if ok else ("mismatch", f"{why}; Amazon title {t[:90]!r}")
            rows.append({"asin": a, "name": e["name"], "pages": sorted(set(e["pages"])), "verdict": v, "detail": why})
    ok = json.loads(CONFIRMED.read_text()) if CONFIRMED.exists() else {}
    for r in rows:   # a flag the agent read at the store and confirmed right stays quiet while the link is unchanged
        k = r.get("url") or r.get("asin")
        if r["verdict"] == "mismatch" and k in ok:
            r["verdict"], r["detail"] = "ok", f"confirmed: {ok[k]}"
    findings = [r for r in rows if r["verdict"] in ("broken", "delisted", "mismatch", "moved")]
    line = summary_line(rows)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"{day}-rowlinks.json"
    if not opt("--url") and not opt("--limit"):
        out.write_text(json.dumps({"date": day, "summary_line": line, "rows": rows, "findings": findings}, indent=1, ensure_ascii=False) + "\n")
    for f in findings:
        print(f"{f['verdict'].upper():9} {f.get('url') or 'amazon ' + f['asin']}  [{f['name']}] {f['detail']}  pages: {', '.join(f['pages'][:4])}")
    print(f"{line} ({(time.monotonic() - t0) / 60:.0f} min)" + ("" if opt("--url") or opt("--limit") else f" -> {out.relative_to(ROOT)}"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
