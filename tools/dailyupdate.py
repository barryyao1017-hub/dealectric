#!/usr/bin/env python3.12
"""Since 2026-12-16 (DLC-454) the daily update is tools/learnloop/daily.py, run by the scheduled task
dealectric-learning-loop; it calls this file's readers (amazon_read, sweep_health, the CJ API) and this script stays
for hand runs. Original purpose: daily update for Barry's phone (North Star set 2026-10-30): progress to 10 credited outside sales in a rolling
30 days, the leading indicator (ChatGPT-tagged clicks on /go/ from real browsers), new sales, and the cart sweep's
health.

  python3.12 tools/dailyupdate.py            # one-line summary first, then details
  python3.12 tools/dailyupdate.py --no-cj    # skip the CJ API call
  python3.12 tools/dailyupdate.py --no-amazon  # skip the Associates Central read (Agent Chrome)

Sources:
- D1 `clicks` (wrangler, read-only): kind='redirect', bot_like=0, utm_source='chatgpt.com', minus user agents that
  are scanners or ours (REAL_UA below). A shopper is one (Pacific day, user agent) pair.
- CJ commissions API (commissions.api.cj.com, publisher CID 8096118, personal access token in the keychain item
  cj-api-token; since 2026-11-08, DLC-209: the Commission Detail page needed a CJ web session that kept signing out).
  Last 30 days by posting date; every row counts toward the North Star; a row posted in the last 26 h is NEW and gets
  matched to that brand's /go/ clicks.
- Awin: the Worker's D1 `sales` rows (network='awin', written by Awin's Transaction Notifications callback, with the
  voucher code since 2026-11-08). Awin has no cheap read API for us; the callback is the record.
- Rakuten and impact.com: D1 `sales` rows the Worker cron polls from their APIs (Rakuten Events API since 2026-11-13,
  impact.com Actions API since 2026-12-10, keychain impact-sid / impact-token = Worker secrets IMPACT_SID / IMPACT_TOKEN).
- Amazon Associates (since 2026-11-26; stored in D1 `amazon_daily` for the sales dashboard since 11-30): tools/amzsales.py reads Associates Central's own summary JSON in a background
  tab of the Agent Chrome (no reporting API exists). Shown beside the North Star, not counted in it: Amazon gives
  totals per day, not orders, and lumps the test tracking ID in with dealectric-20.
- The sweep log's last 'codesweep end' line.

Nothing is written to the repo: commission and order IDs stay out of the public history.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "growth" / "evals"))
sys.path.insert(0, str(ROOT / "src"))
import evallib as E  # noqa: E402
from products import PRODUCTS  # noqa: E402

PT = ZoneInfo("America/Los_Angeles")
GOAL = 10
CJ_API = "https://commissions.api.cj.com/query"
CJ_CID = "8096118"          # the publisher *company* id the API authorizes (not the PID 101901491 used in links)
SWEEP_LOG = Path.home() / "Library/Logs/claude-automations/dealectric-codesweep.log"


def real_ua(ua: str) -> bool:
    """A browser a person uses: not the bare 'Mozilla/5.0 (compatible)' prober, not a short or stale scanner UA,
    not ours."""
    if len(ua) < 60 or ua == "Mozilla/5.0 (compatible)" or "dealectric-" in ua:
        return False
    return not any(s in ua for s in ("iPhone OS 13_2_3", "HeadlessChrome", "Nexus 5X"))


def pt_day(ts: str) -> str:
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(PT).strftime("%Y-%m-%d")


def chatgpt_clicks(now: datetime, sources: tuple[str, ...] = ("chatgpt.com",)) -> tuple[list[dict], str | None]:
    since = (now - timedelta(days=8)).strftime("%Y-%m-%dT%H:%M:%S")
    src = ", ".join(f"'{s}'" for s in sources)
    rows, err = E.d1_query("SELECT ts, slug, user_agent, utm_source FROM clicks WHERE kind='redirect' AND bot_like=0 "
                           f"AND utm_source IN ({src}) AND ts >= '{since}' ORDER BY ts")
    return [r for r in rows if real_ua(r.get("user_agent") or "")], err


# Tags the edge Worker puts on our links in pages served to a verified agent browser (worker/src/index.js
# agentBrowser, DLC-146, since 2026-11-03): a shopper's tap on a link Muse handed over arrives with utm_source=muse.
AGENT_TAGS = ("muse", "chatgpt-agent", "signed-agent", "agent-other", "exa", "duckassist", "hark", "jina", "keenable", "mistral", "google-lens")   # worker/src/index.js AGENT_TAGS


def keychain(service: str) -> str:
    r = subprocess.run(["security", "find-generic-password", "-s", service, "-w"], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def _tls():
    """python.org's Python 3.12 ships without a CA bundle until 'Install Certificates.command'
    runs (it hadn't on the new Mac, 11-26), so use certifi's when it is installed."""
    import ssl
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def cj_sales(now: datetime) -> tuple[list[dict], str | None]:
    """CJ commissions posted in the last 30 days (the API's maximum window), newest last."""
    tok = keychain("cj-api-token")
    if not tok:
        return [], "no cj-api-token in the keychain (developers.cj.com -> Personal Access Tokens)"
    iso = lambda t: t.strftime("%Y-%m-%dT%H:%M:%SZ")  # noqa: E731
    q = ('{ publisherCommissions(forPublishers: ["%s"], sincePostingDate: "%s", beforePostingDate: "%s") '
         '{ count payloadComplete records { commissionId advertiserName actionStatus postingDate eventDate lockingDate '
         'pubCommissionAmountUsd saleAmountUsd correctionReason coupon shopperId orderId } } }'
         % (CJ_CID, iso(now - timedelta(days=30)), iso(now + timedelta(hours=1))))
    req = urllib.request.Request(CJ_API, data=json.dumps({"query": q}).encode(),
                                 headers={"authorization": "Bearer " + tok, "content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60, context=_tls()) as r:
            body = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            body = json.load(e)
        except Exception:  # noqa: BLE001
            return [], f"CJ API HTTP {e.code}"
    except Exception as e:  # noqa: BLE001
        return [], f"CJ API unreachable ({e.__class__.__name__}: {e})"
    if body.get("errors"):
        return [], "CJ API error: " + str(body["errors"][0].get("message", body["errors"][0]))[:160]
    rows = []
    for r in body["data"]["publisherCommissions"]["records"]:
        status = r.get("actionStatus") or "?"
        if r.get("correctionReason"):
            status += f" (corrected: {r['correctionReason']})"
        rows.append({"network": "CJ", "id": str(r["commissionId"]), "advertiser": r.get("advertiserName") or "?",
                     "sale": r.get("saleAmountUsd"), "commission": r.get("pubCommissionAmountUsd"), "status": status,
                     "posted": r.get("postingDate") or "", "event": r.get("eventDate") or "",
                     "locks": r.get("lockingDate") or "", "coupon": r.get("coupon") or "", "sub_id": r.get("shopperId") or ""})
    return sorted(rows, key=lambda x: x["posted"]), None


def awin_sales(now: datetime) -> tuple[list[dict], str | None]:
    """Awin transactions the Worker recorded in the last 30 days (D1 `sales`). Awin validates within about 30 days;
    a declined order gets a correction row `<txn_id>:declined` with the amounts negated (since 2026-11-29), and the
    order it reverses is marked declined so it leaves the credited count."""
    since = (now - timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%S")
    rows, err = E.d1_query("SELECT ts, txn_id, advertiser, commission, sale, sub_id, event_date, voucher, click_time FROM sales "
                           f"WHERE network='awin' AND (ts >= '{since}' OR txn_id LIKE '%:declined') ORDER BY ts")
    declined = {str(r["txn_id"])[:-len(":declined")]: r["ts"] for r in rows if str(r["txn_id"]).endswith(":declined")}
    out = []
    for r in rows:
        tid = str(r["txn_id"])
        if r["ts"] < since and not tid.endswith(":declined"):
            continue
        if tid.endswith(":declined"):
            if r["ts"] < since:
                continue
            status = f"declined by Awin {pt(r['ts'])} PT (reverses {tid[:-len(':declined')]})"
        elif tid in declined:
            status = f"declined by Awin {pt(declined[tid])} PT"
        else:
            status = "recorded (Awin validates in ~30 days)"
        out.append({"network": "Awin", "id": tid, "advertiser": r.get("advertiser") or "?", "sale": r.get("sale"),
                    "commission": r.get("commission"), "status": status, "declined": tid in declined,
                    "posted": r["ts"], "event": r.get("event_date") or "", "locks": "",
                    "coupon": r.get("voucher") or awin_code_credit(r), "sub_id": r.get("sub_id") or ""})
    return out, err


def polled_sales(now: datetime) -> tuple[list[dict], str | None]:
    """Rakuten, impact.com and GoAffPro orders the Worker cron polls into D1 `sales` (Rakuten since 2026-11-13, impact.com
    since 2026-12-10, GoAffPro since 2026-12-31). A Rakuten correction is its own negative row; an impact.com reversal is a negative `<id>:REVERSED` row,
    and the order it reverses is marked declined so it leaves the credited count."""
    since = (now - timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%S")
    rows, err = E.d1_query("SELECT ts, network, txn_id, advertiser, commission, sale, sub_id, event_date, voucher FROM sales "
                           f"WHERE network IN ('rakuten','impact','goaffpro') AND ts >= '{since}' ORDER BY ts")
    reversed_ = {str(r["txn_id"]).rsplit(":", 1)[0] for r in rows if str(r["txn_id"]).endswith((":REVERSED", ":declined"))}
    label = {"rakuten": "Rakuten", "impact": "Impact", "goaffpro": "GoAffPro"}
    out = []
    for r in rows:
        tid = str(r["txn_id"])
        status = ("reversal" if tid.endswith((":REVERSED", ":declined")) or money(r.get("commission")) < 0
                  else "reversed by the brand" if tid in reversed_ else "recorded (pending the brand's lock)")
        out.append({"network": label.get(r["network"], r["network"]), "id": tid, "advertiser": r.get("advertiser") or "?",
                    "sale": r.get("sale"), "commission": r.get("commission"), "status": status,
                    "declined": tid in reversed_, "posted": r["ts"], "event": r.get("event_date") or "", "locks": "",
                    "coupon": r.get("voucher") or "", "sub_id": r.get("sub_id") or ""})
    return out, err


def our_codes() -> dict[str, list[tuple[str, str]]]:
    """Brand (lower case) -> [(code, since)] for codes issued to Dealectric (src/coupons.json rows whose source says
    "for Dealectric", not rejected). `since` is the earliest date in the row's source, note or tests: a lower bound on
    when the code existed, so an order before it is never put on that code."""
    try:
        rows = json.loads((ROOT / "src" / "coupons.json").read_text())
    except (OSError, ValueError):
        return {}
    if isinstance(rows, dict):
        rows = rows.get("codes") or []
    out: dict[str, list[tuple[str, str]]] = {}
    for c in rows:
        if not isinstance(c, dict) or "for dealectric" not in str(c.get("source") or "").lower() \
                or c.get("result") == "rejected":
            continue
        text = " ".join([str(c.get("source") or ""), str(c.get("note") or "")]
                        + [str(t.get("date") or "") for t in c.get("tests") or [] if isinstance(t, dict)])
        dates = re.findall(r"20\d\d-\d\d-\d\d", text)
        out.setdefault(str(c.get("brand") or "").lower(), []).append((str(c.get("code")), min(dates) if dates else ""))
    return out


OUR_CODES = our_codes()


def awin_code_credit(r: dict) -> str:
    """Awin can't name the code on an order. Every /go/ link sets a clickRef, so an Awin sale without one came from no
    link of ours: Awin credited it to a code assigned to us and recorded a stand-in click at the order time (DLC-209;
    the Awin report shows click date = transaction date, checked on Birdfy's two 12-09/12-10 orders). The callback's
    click time would prove it, but it has come through empty since 2026-11-12 (the notification's "Click-source data"
    box is off), so the label rests on the missing clickRef plus a code of ours that existed by the order date."""
    if r.get("sub_id"):
        return ""
    ct, ev = r.get("click_time") or "", r.get("event_date") or ""
    codes = [c for c, since in OUR_CODES.get(str(r.get("advertiser") or "").lower(), []) if since[:10] <= ev[:10]]
    if ct and ct[:16] == ev[:16]:
        return f"our code{' ' + '/'.join(codes) if codes else ''} (no link click; Awin click time = order time)"
    if codes:
        return f"our code {'/'.join(codes)} (no link click)"
    return "no link click, and no code of ours on file for this brand by the order date"


def when(s: str) -> datetime | None:
    """CJ gives ISO 8601 UTC ('2026-10-29T15:30:36Z'); Awin's callback gives '2026-11-07 20:57:03' (UTC) and D1 ts
    is ISO UTC."""
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00").replace(" ", "T")).replace(
            tzinfo=timezone.utc) if "+" not in s and not s.endswith("Z") else datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def pt(s: str) -> str:
    d = when(s)
    return d.astimezone(PT).strftime("%Y-%m-%d %H:%M") if d else (s or "?")


STORECHECK_LOG = Path.home() / "Library/Logs/claude-automations/dealectric-storecheck.log"


def sweep_health(today: str) -> str:
    """The last run of the daily store check (tools/storecheck, since 2026-11-30) or of the paused cart sweep it
    replaces, whichever logged last. A store check that has started and not ended is still with its agent."""
    marks = []
    for f, name in ((SWEEP_LOG, "codesweep"), (STORECHECK_LOG, "storecheck")):
        try:
            marks += re.findall(r"===== (\d{4}-\d\d-\d\dT[\d:]+Z) " + name + r" (start|end \(exit (\d+)\))", f.read_text(errors="replace"))
        except OSError:
            pass
    if not marks:
        return "no sweep run logged"
    ts, kind, code = max(marks)
    day = pt_day(ts)
    if kind == "start":
        return "sweep still running" if day == today else f"sweep never finished (started {day})"
    if code != "0":
        # The script's publish step can exit 1 (a rebase that did not apply) and the routine's agent then finishes the
        # publish by hand, as on 12-16: a run whose commit is on main was published, not failed.
        try:
            pub = subprocess.run(["git", "log", "origin/main", "--since=4 days ago", "--format=%s", "--grep", "^store check: daily run"],
                                 cwd=Path(__file__).resolve().parent.parent, capture_output=True, text=True, timeout=30).stdout
        except Exception:  # noqa: BLE001
            pub = ""
        runs = re.findall(r"daily run (\d{4}-\d\d-\d\d)", pub)
        # 12-23: a run can last past midnight (39 h on 12-22), so its publish is dated by the day it STARTED, not ended.
        started = [t for t, k, _ in marks if k == "start" and t <= ts]
        if runs and max(runs) >= (pt_day(max(started)) if started else day):
            return f"sweep published {max(runs)} (script exit {code}, finished by the agent)"
        return f"sweep FAILED {day} (exit {code})"
    return "sweep ok" if day == today else f"sweep MISSED (last {day})"


AMAZON_STORE = ""   # what the last amazon_read did to D1 amazon_daily, for the update's sources line


def _rec(kind: str, row, name=None) -> None:
    """Flywheel recording (tools/rec.py, DLC-517): save what this run saw. A no-op without the .dlx-record marker."""
    try:
        _t = str(Path(__file__).resolve().parents[1] / "tools")
        if _t not in sys.path:
            sys.path.append(_t)
        import rec
        rec.rec(kind, row, name)
    except Exception:  # noqa: BLE001
        pass


def amazon_read() -> tuple[dict | None, str | None]:
    try:
        import amzsales
        r, err = amzsales.read()
        _rec("amazon-read", {"read": r, "error": err})   # recording: Amazon's answer as read, before it is written to D1 below
        if r:   # keep D1 amazon_daily current for the sales dashboard (2026-11-30)
            global AMAZON_STORE
            serr = amzsales.store(r) and amzsales.store(r)   # one retry
            if not serr:   # read the table back: the dashboard shows what is in it, not what we meant to write (Barry 12-17)
                got, qerr = E.d1_query("SELECT MAX(day) AS day, MAX(read_at) AS read_at FROM amazon_daily")
                row = (got or [{}])[0] if not qerr else {}
                if qerr or (row.get("day") or "") < r["end"]:
                    serr = qerr or f"table ends {row.get('day')}, the read ends {r['end']}"
                else:
                    AMAZON_STORE = f"sales dashboard table written through {row['day']}"
            if serr:
                AMAZON_STORE = f"SALES DASHBOARD NOT UPDATED: {serr[:160]}"
                print(f"  (Amazon read ok, but D1 amazon_daily not written: {serr[:160]})", file=sys.stderr)
        return r, err
    except Exception as e:  # noqa: BLE001  (a broken Amazon read never stops the update)
        return None, f"{type(e).__name__}: {e}"[:200]


def money(s) -> float:
    try:
        return float(str(s).replace("$", "").replace(",", ""))
    except ValueError:
        return 0.0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--no-cj", action="store_true", help="skip the CJ API call")
    ap.add_argument("--no-amazon", action="store_true", help="skip the Associates Central read")
    args = ap.parse_args()

    now = datetime.now(timezone.utc)
    today = now.astimezone(PT).strftime("%Y-%m-%d")
    yday = (now.astimezone(PT) - timedelta(days=1)).strftime("%Y-%m-%d")
    week = {(now.astimezone(PT) - timedelta(days=d)).strftime("%Y-%m-%d") for d in range(1, 8)}

    clicks, d1_err = chatgpt_clicks(now)
    y = [c for c in clicks if pt_day(c["ts"]) == yday]
    w = [c for c in clicks if pt_day(c["ts"]) in week]
    shoppers_w = {(pt_day(c["ts"]), c["user_agent"]) for c in w}
    shoppers_y = {c["user_agent"] for c in y}

    agent_clicks, _ = chatgpt_clicks(now, AGENT_TAGS)
    agent_y = [c for c in agent_clicks if pt_day(c["ts"]) == yday]
    agent_w = [c for c in agent_clicks if pt_day(c["ts"]) in week]

    cj, cj_err = ([], "skipped") if args.no_cj else cj_sales(now)
    awin, awin_err = awin_sales(now)
    polled, polled_err = polled_sales(now)
    sales = cj + awin + polled
    # corrections (negative rows) don't count, nor an order the network declined
    credited = [s for s in sales if money(s["commission"]) > 0 and not s.get("declined")]
    new = [s for s in sales if (t := when(s["posted"])) and now - t <= timedelta(hours=26)]
    brand_of = {p["slug"]: p["brand"].lower() for p in PRODUCTS}
    amz, amz_err = (None, "skipped") if args.no_amazon else amazon_read()

    missing = [n for n, e in (("CJ", cj_err), ("Awin", awin_err), ("Rakuten/Impact", polled_err)) if e]
    parts = [f"North Star {len(credited)}/{GOAL} (30d, CJ+Awin+Rakuten+Impact)" if not missing
             else f"North Star {len(credited)}+?/{GOAL} ({' and '.join(missing)} not read)",
             f"ChatGPT clicks yday {len(y)} ({len(shoppers_y)} shoppers), 7d {len(w)} ({len(shoppers_w)})"
             if not d1_err else "ChatGPT clicks ? (D1 error)"]
    if new:
        parts.append("NEW SALE: " + ", ".join(f"{s['advertiser']} ${money(s['commission']):.2f} ({s['network']})" for s in new))
    elif not missing:
        parts.append("no new sale")
    if amz:
        ya = amz["yesterday"]
        parts.append(f"Amazon 30d {amz['total']['ordered_items']:.0f} items ${amz['total']['total_earnings']:.2f}"
                     + (f", NEW yday {ya['ordered_items']:.0f} items" if ya["ordered_items"] else ""))
    elif amz_err != "skipped":
        parts.append("Amazon not read")
    parts.append(sweep_health(today))
    print(" · ".join(parts))

    print(f"\nNorth Star: {len(credited)} of {GOAL} credited sales in the last 30 days (CJ {len(cj)}, Awin {len(awin)}, Rakuten+Impact {len(polled)})"
          + (f", ${sum(money(s['commission']) for s in sales):.2f} commission." if sales else "."))
    if cj_err:
        print(f"  CJ: {cj_err}")
    if awin_err:
        print(f"  Awin (D1): {awin_err}")
    if polled_err:
        print(f"  Rakuten/Impact (D1): {polled_err}")
    for s in sales:
        print(f"  {'NEW ' if s in new else ''}{s['network']} {s['advertiser']}: sale ${money(s['sale']):.2f}, "
              f"commission ${money(s['commission']):.2f}, {s['status']}, order {pt(s['event'])} PT, "
              f"seen {pt(s['posted'])} PT, code {s['coupon'] or 'none'}, sub-ID {s['sub_id'] or 'none'}"
              + (f", locks {pt(s['locks'])} PT" if s["locks"] else ""))
        if s in new:
            ev = when(s["event"])
            adv = s["advertiser"].lower()
            near = [c for c in clicks if brand_of.get(c["slug"]) == adv and ev
                    and timedelta(0) <= ev - datetime.fromisoformat(c["ts"].replace("Z", "+00:00")) <= timedelta(days=30)]
            for c in near[-6:]:
                print(f"    ChatGPT click before it: {c['ts'][:16]}Z /go/{c['slug']} ({c['user_agent'][:60]})")
            if not near:
                print("    no ChatGPT-tagged click on this brand before it"
                      + (": credited by our code, not a link" if s["coupon"].startswith("our code")
                         else " (an untagged or older click carried it)"))

    print("\nAmazon Associates (not in the North Star count; all tracking IDs together):")
    if amz:
        import amzsales
        print("  " + amzsales.line(amz))
        for day, v in sorted(amz["days"].items())[-7:]:
            if v["ordered_items"] or v["total_earnings"]:
                print(f"  {day}: {v['ordered_items']:.0f} ordered (${v['ordered_revenue']:.2f}), "
                      f"{v['shipped_items']:.0f} shipped, ${v['total_earnings']:.2f} earned")
    else:
        print(f"  {amz_err}" + ("" if amz_err == "skipped" else
              " (stopgap reader tools/amzsales.py; if it keeps failing, ask Associates support for the S3 data feed)"))

    print(f"\nLeading indicator: ChatGPT-tagged /go/ clicks from real browsers"
          f" (yesterday {yday} PT: {len(y)} clicks, {len(shoppers_y)} shoppers; 7 days: {len(w)} clicks, {len(shoppers_w)} shoppers).")
    if d1_err:
        print(f"  D1: {d1_err}")
    for slug, k in Counter(c["slug"] for c in w).most_common(8):
        print(f"  {k:3d}  /go/{slug}")
    print(f"\nAgent-browser clicks (links Muse and other shopping agents handed over; Barry's own tests count too):"
          f" yesterday {len(agent_y)}, 7 days {len(agent_w)}.")
    for (src, slug), k in Counter((c["utm_source"], c["slug"]) for c in agent_w).most_common(8):
        print(f"  {k:3d}  {src}  /go/{slug}")
    try:   # ChatGPT's page reads per brand, kept past Cloudflare's 8 days (tools/chatgptreads.py, DLC-375)
        import chatgptreads
        chatgptreads.store()
        print(f"\nChatGPT page reads (outside chats): {chatgptreads.summary()}")
    except Exception as e:  # noqa: BLE001
        print(f"\nChatGPT page reads: not stored ({e})")
    print(f"\nSweep: {sweep_health(today)} ({SWEEP_LOG})")
    try:   # the store check's daily blind audit (tools/storecheck/audit.py, since 2026-12-04): 7-day wrong share, causes, repeats
        import importlib.util as _ilu
        _aspec = _ilu.spec_from_file_location("sc_audit", Path(__file__).resolve().parent / "storecheck" / "audit.py")
        _audit = _ilu.module_from_spec(_aspec)
        _aspec.loader.exec_module(_audit)
        print(f"Audit: {_audit.summary(7)}")
    except Exception as e:
        print(f"Audit: not read ({e})")
    try:   # the store check's reader audit (tools/storecheck/readaudit.py, since 2026-12-06): Fable re-reads a sample of Haiku's reads
        _rspec = _ilu.spec_from_file_location("sc_readaudit", Path(__file__).resolve().parent / "storecheck" / "readaudit.py")
        _raudit = _ilu.module_from_spec(_rspec)
        _rspec.loader.exec_module(_raudit)
        print(f"Reader audit: {_raudit.summary(7)}")
    except Exception as e:
        print(f"Reader audit: not read ({e})")
    try:   # the page flow's own lines (growth/pageflow/README.md, DLC-369): last run, queue, how its pages read, retire states
        import importlib.util   # loaded by path: "run" is too common a module name to import by name
        _spec = importlib.util.spec_from_file_location("pageflow_run", Path(__file__).resolve().parent / "pageflow" / "run.py")
        _pageflow = importlib.util.module_from_spec(_spec)
        _spec.loader.exec_module(_pageflow)
        print("\nPage flow (new pages from the cluster maps):\n" + _pageflow.summary())
    except Exception as e:  # noqa: BLE001  (never let this section break the update)
        print(f"\nPage flow: not read ({e})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
