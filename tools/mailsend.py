#!/usr/bin/env python3.12
"""Send Dealectric's outward mail with clean links (DLC-459).

Why: the Gmail connector rewrites every link in a body it sends into a google.com/url?q=... redirect. This script
sends the same mail as barry@dealectric.com straight through Resend's SMTP relay (DKIM/SPF/DMARC pass for
dealectric.com, as with the Gmail alias), then files a copy in Gmail's Sent Mail over IMAP, so it sits in the brand's
thread and "is the newest message ours?" keeps working. The copy never touches INBOX, so the wakeup daemon ignores it.
(Gmail's own SMTP server does not relay an alias through Resend: tested 12-16, it sent unsigned for dealectric.com.)

    python3.12 tools/mailsend.py send --subject "..." --body body.html --to someone@brand.com [--cc ...]
    python3.12 tools/mailsend.py send --reply-to <gmail message id> --body body.html [--to ...] [--cc ...]
    python3.12 tools/mailsend.py status [--days 2]      # delivery state of our recent sends (bounces), from Resend
    add --dry-run to `send` to write the .eml and print it without sending.

--body is an HTML fragment: the message only (paragraphs with explicit <a href> anchors), ending with the sign-off
"Thanks,<br>Barry". The script appends the Dealectric signature (growth/outreach/signature/signature.html) and, for a
reply, the quoted message under "On <date>, <sender> wrote:", the way Gmail does. It also writes the plain-text part.
A reply takes its subject, threading headers and default recipient (Reply-To, else From) from the Gmail message,
read over IMAP by its Gmail id (the hex id the connector shows).

Refuses: a recipient in dead_addresses.json, a body with a google.com/url link, more than DAILY_CAP sends today
(Resend's free plan takes 100 a day across everything barry@ sends). Every send is logged to growth/inbox/sent.jsonl.

Credentials: the Gmail app password (IMAP: read the message answered, file the Sent copy) is the agent-vault mailbox
item (Bitwarden, the same lookup the wakeup daemon uses); the relay uses the keychain item resend-smtp-send, `status`
uses resend-api-admin. Neither is ever printed.
"""
from __future__ import annotations

import argparse
import email
import email.policy
import html
import imaplib
import json
import os
import re
import smtplib
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from email.utils import formataddr, format_datetime, getaddresses, make_msgid, parsedate_to_datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
SENT_LOG = ROOT / "growth/inbox/sent.jsonl"
SIGNATURE = ROOT / "growth/outreach/signature/signature.html"
# The code-ask folder is not in git: it lives only in the main checkout.
DEAD = [ROOT / "growth/outreach/2026-11-28-code-asks/dead_addresses.json",
        Path.home() / "Desktop/dealectric/growth/outreach/2026-11-28-code-asks/dead_addresses.json"]

ACCOUNT = "barrryyao@gmail.com"
FROM_ADDR = "barry@dealectric.com"
FROM_NAME = "Barry Yao | Dealectric"
BW_ITEM = "bd501b6e-54cf-46ae-955d-b4e6007c4055"   # agent-vault's mailbox item (Gmail app password)
DAILY_CAP = 90
PACIFIC = ZoneInfo("America/Los_Angeles")   # quote headers in the time zone Barry writes from


# ---------- credentials ----------

def _app_password() -> str:
    if os.environ.get("WAKEUP_GMAIL_APP_PASSWORD"):
        return os.environ["WAKEUP_GMAIL_APP_PASSWORD"]
    r = subprocess.run(["security", "find-generic-password", "-s", "wakeup-gmail", "-a", ACCOUNT, "-w"],
                       capture_output=True, text=True)
    if r.returncode == 0 and r.stdout.strip():
        return r.stdout.strip()
    session = os.environ.get("BW_SESSION")
    if not session:
        cfg = json.loads((Path.home() / ".claude.json").read_text())
        session = (((cfg.get("mcpServers") or {}).get("agent-vault") or {}).get("env") or {}).get("BW_SESSION")
    if not session:
        sys.exit("mailsend: no BW_SESSION (agent-vault's env in ~/.claude.json) to read the Gmail app password")
    r = subprocess.run(["bw", "get", "password", BW_ITEM], capture_output=True, text=True, timeout=60,
                       env={**os.environ, "BW_SESSION": session, "BW_NOINTERACTION": "true"})
    if r.returncode != 0 or not r.stdout.strip():
        sys.exit("mailsend: could not read the Gmail app password from Bitwarden (vault locked? run `bw sync`)")
    return r.stdout.strip()


def _resend_key() -> str:
    r = subprocess.run(["security", "find-generic-password", "-s", "resend-api-admin", "-w"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("mailsend: keychain item resend-api-admin missing")
    return r.stdout.strip()


# ---------- the message we reply to ----------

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


def fetch_original(gmail_id: str, pw: str) -> email.message.EmailMessage:
    """The Gmail message with this hex id (X-GM-MSGID), parsed."""
    m = imaplib.IMAP4_SSL("imap.gmail.com")
    try:
        m.login(ACCOUNT, pw)
        m.select('"[Gmail]/All Mail"', readonly=True)
        typ, data = m.uid("search", None, "X-GM-MSGID", str(int(gmail_id, 16)))
        uids = data[0].split() if typ == "OK" and data and data[0] else []
        if not uids:
            sys.exit(f"mailsend: Gmail message {gmail_id} not found in All Mail")
        typ, data = m.uid("fetch", uids[0], "(BODY.PEEK[])")
        raw = next(p[1] for p in data if isinstance(p, tuple))
    finally:
        try:
            m.logout()
        except Exception:
            pass
    _rec("mail-read", {"gmail_id": gmail_id, "raw": raw.decode("utf-8", "replace")}, name=f"answered-{gmail_id}")   # private: the mail being answered
    return email.message_from_bytes(raw, policy=email.policy.default)


def _body_inner(html_doc: str) -> str:
    s = re.sub(r"(?is)<(script|style|head)\b.*?</\1>", "", html_doc)
    b = re.search(r"(?is)<body[^>]*>(.*)</body>", s)
    return (b.group(1) if b else s).strip()


def quote_block(orig) -> str:
    part = orig.get_body(preferencelist=("html", "plain"))
    content = part.get_content() if part else ""
    if part is not None and part.get_content_subtype() == "html":
        inner = _body_inner(content)
    else:
        inner = html.escape(content).replace("\n", "<br>\n")
    try:
        when = parsedate_to_datetime(orig["Date"]).astimezone(PACIFIC).strftime("%a, %b %-d, %Y at %-I:%M %p")
    except Exception:
        when = orig.get("Date", "")
    name, addr = getaddresses([orig.get("From", "")])[0]
    who = (f"{html.escape(name)} &lt;<a href=\"mailto:{addr}\">{addr}</a>&gt;" if name
           else f"<a href=\"mailto:{addr}\">{addr}</a>")
    return ('<div class="gmail_quote"><div dir="ltr" class="gmail_attr">'
            f"On {html.escape(when)}, {who} wrote:<br></div>"
            '<blockquote class="gmail_quote" style="margin:0px 0px 0px 0.8ex;border-left:1px solid rgb(204,204,204);'
            f'padding-left:1ex">{inner}</blockquote></div>')


def quote_text(orig) -> str:
    part = orig.get_body(preferencelist=("plain", "html"))
    content = part.get_content() if part else ""
    if part is not None and part.get_content_subtype() == "html":
        content = html_to_text(_body_inner(content))
    name, addr = getaddresses([orig.get("From", "")])[0]
    head = f"On {orig.get('Date', '')}, {name + ' ' if name else ''}<{addr}> wrote:"
    return head + "\n" + "\n".join("> " + ln for ln in content.strip().splitlines())


# ---------- body ----------

def html_to_text(s: str) -> str:
    def anchor(m):
        url, text = m.group(1), re.sub(r"<[^>]+>", "", m.group(2)).strip()
        if url.startswith("mailto:"):
            return text
        return url if text in (url, url.replace("https://", "")) else f"{text} ({url})"
    s = re.sub(r'(?is)<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', anchor, s)
    s = re.sub(r"(?i)<br\s*/?>", "\n", s)
    s = re.sub(r"(?i)</(p|div|tr|li|h\d)>", "\n", s)
    s = re.sub(r"(?i)<li[^>]*>", "- ", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace("\xa0", " ")
    lines = [ln.strip() for ln in s.splitlines()]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


SIG_TEXT = "Barry Yao\nFounder, Dealectric\nProduct research for AI shopping assistants\ndealectric.com"


def build(args, pw: str | None) -> tuple[EmailMessage, dict]:
    body = Path(args.body).read_text()
    if "google.com/url" in body:
        sys.exit("mailsend: the body contains a google.com/url link; write the real URL")
    if re.search(r"(?i)<html|<body", body):
        body = _body_inner(body)
    orig = fetch_original(args.reply_to, pw) if args.reply_to else None

    to = list(args.to or [])
    if orig is not None and not to:
        to = [a for _, a in getaddresses([orig.get("Reply-To") or orig.get("From", "")]) if a]
    if not to:
        sys.exit("mailsend: no recipient (--to, or --reply-to a message with a From)")
    cc = list(args.cc or [])
    dead = {}
    for p in DEAD:
        if p.exists():
            dead.update({k.lower(): v for k, v in json.loads(p.read_text()).items()})
            break
    bad = [a for a in to + cc if a.lower() in dead]
    if bad:
        sys.exit(f"mailsend: dead address(es) {bad}: see dead_addresses.json")

    subject = args.subject
    if orig is not None and not subject:
        subject = orig.get("Subject", "")
        if not re.match(r"(?i)^\s*re:", subject):
            subject = "Re: " + subject
    if not subject:
        sys.exit("mailsend: no subject")

    sig = SIGNATURE.read_text().strip()
    html_part = f'<div dir="ltr">{body}<br>{sig}</div>'
    text_part = html_to_text(body) + "\n\n--\n" + SIG_TEXT
    if orig is not None:
        html_part += "<br>" + quote_block(orig)
        text_part += "\n\n" + quote_text(orig)

    msg = EmailMessage()
    msg["From"] = formataddr((FROM_NAME, FROM_ADDR))
    msg["To"] = ", ".join(to)
    if cc:
        msg["Cc"] = ", ".join(cc)
    msg["Subject"] = subject
    msg["Date"] = format_datetime(datetime.now().astimezone())
    msg["Message-ID"] = make_msgid(domain="dealectric.com")
    if orig is not None and orig.get("Message-ID"):
        refs = (orig.get("References") or "").split()
        mid = orig["Message-ID"].strip()
        msg["In-Reply-To"] = mid
        msg["References"] = " ".join(refs + ([mid] if mid not in refs else []))
    msg.set_content(text_part)
    msg.add_alternative(f"<html><body>{html_part}</body></html>", subtype="html")
    meta = {"to": to, "cc": cc, "subject": subject, "message_id": msg["Message-ID"],
            "reply_to_gmail_id": args.reply_to, "brand": args.brand, "kind": args.kind}
    return msg, meta


def relay(msg: EmailMessage, rcpts: list[str]) -> tuple[str, str]:
    """Send through Resend's SMTP relay (DKIM d=dealectric.com). Resend hands the mail to Amazon SES, which replaces
    our Message-ID with its own. Returns (Resend id, the Message-ID the recipient sees), so the Sent copy carries the
    same id and brand replies thread with it."""
    r = subprocess.run(["security", "find-generic-password", "-s", "resend-smtp-send", "-w"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("mailsend: keychain item resend-smtp-send missing")
    with smtplib.SMTP("smtp.resend.com", 587, timeout=60) as s:
        s.starttls()
        s.login("resend", r.stdout.strip())
        code, resp = s.mail(FROM_ADDR)
        if code != 250:
            sys.exit(f"mailsend: MAIL FROM refused: {code} {resp!r}")
        for a in rcpts:
            code, resp = s.rcpt(a)
            if code not in (250, 251):
                sys.exit(f"mailsend: recipient {a} refused: {code} {resp!r}")
        code, resp = s.data(bytes(msg))
    text = resp.decode(errors="replace").strip()
    if code != 250:
        sys.exit(f"mailsend: DATA refused: {code} {text}")
    # The 250 reply is Resend's email id; its API gives the Message-ID SES put on the mail (needed by the Sent copy).
    m = re.search(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", text)
    for _ in range(10):
        if not m:
            break
        try:
            mid = _resend(f"/emails/{m.group(0)}").get("message_id")
        except Exception:
            mid = None
        if mid:
            return m.group(0), mid
        time.sleep(2)
    print(f"mailsend: warning: no Message-ID from Resend for {text!r}; the Sent copy keeps ours", file=sys.stderr)
    return (m.group(0) if m else text), msg["Message-ID"]


def file_in_sent(msg: EmailMessage, pw: str) -> None:
    """Put the sent message in Gmail's Sent Mail (read), so it sits in the brand's thread as ours."""
    m = imaplib.IMAP4_SSL("imap.gmail.com")
    try:
        m.login(ACCOUNT, pw)
        typ, data = m.append('"[Gmail]/Sent Mail"', "(\\Seen)", imaplib.Time2Internaldate(datetime.now().astimezone()),
                             bytes(msg))
        if typ != "OK":
            print(f"mailsend: warning: Sent copy not filed: {data!r}", file=sys.stderr)
    finally:
        try:
            m.logout()
        except Exception:
            pass


def _sent_today() -> int:
    if not SENT_LOG.exists():
        return 0
    today = datetime.now().astimezone().date().isoformat()
    return sum(1 for ln in SENT_LOG.read_text().splitlines() if ln.strip() and json.loads(ln)["ts"][:10] == today)


def cmd_send(args) -> None:
    pw = None if (args.dry_run and not args.reply_to) else _app_password()
    msg, meta = build(args, pw)
    if args.dry_run:
        out = Path(args.out or "/tmp/mailsend-dryrun.eml")
        out.write_bytes(bytes(msg))
        print(json.dumps({"dry_run": True, "eml": str(out), **meta}, indent=1))
        return
    n = _sent_today()
    if n >= DAILY_CAP:
        sys.exit(f"mailsend: {n} sends today, cap {DAILY_CAP} (Resend free plan: 100/day); send the rest tomorrow")
    pw = pw or _app_password()
    # recording (private): the message and an "about to send" line BEFORE the send. The log below is written only after
    # the Sent copy is filed, so a failure there used to leave a sent mail with no trace on this Mac.
    _rec("mail-out", {**meta, "eml": bytes(msg).decode("utf-8", "replace")}, name=f"out-{datetime.now():%H%M%S}")
    _rec("mail-intent", meta)
    meta["resend_id"], mid = relay(msg, meta["to"] + meta["cc"])
    _rec("mail-relayed", {**meta, "message_id": mid})
    if mid != msg["Message-ID"]:
        msg.replace_header("Message-ID", mid)
    meta["message_id"] = mid
    file_in_sent(msg, pw)
    rec = {"ts": datetime.now().astimezone().isoformat(timespec="seconds"), **meta}
    SENT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with SENT_LOG.open("a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print(json.dumps({"sent": True, **rec}, indent=1))


# ---------- delivery status ----------

def _resend(path: str) -> dict:
    req = urllib.request.Request("https://api.resend.com" + path,
                                 headers={"Authorization": f"Bearer {_resend_key()}", "User-Agent": "mailsend/1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def cmd_status(args) -> None:
    """Resend's log of recent sends with their last event. Bounces never reach Gmail (Resend owns the return path),
    so this is the only place a bounce shows."""
    since = datetime.now(timezone.utc) - timedelta(days=args.days)
    rows, after = [], None
    for _ in range(20):
        page = _resend("/emails?limit=100" + (f"&after={after}" if after else ""))
        data = page.get("data") or []
        for e in data:
            ts = datetime.fromisoformat(e["created_at"].replace(" ", "T").replace("+00", "+00:00"))
            if ts < since:
                break
            rows.append(e)
        else:
            if page.get("has_more") and data:
                after = data[-1]["id"]
                continue
        break
    ours = {}
    if SENT_LOG.exists():
        for ln in SENT_LOG.read_text().splitlines():
            if ln.strip():
                r = json.loads(ln)
                ours[(r["subject"], tuple(sorted(a.lower() for a in r["to"])))] = r
    out = []
    for e in rows:
        key = (e.get("subject", ""), tuple(sorted(a.lower() for a in e.get("to") or [])))
        r = ours.get(key)
        out.append({"created_at": e["created_at"], "to": e.get("to"), "subject": e.get("subject"),
                    "last_event": e.get("last_event"), "brand": (r or {}).get("brand"),
                    "via": "mailsend" if r else "other"})
    bad = [o for o in out if o["last_event"] in ("bounced", "complained", "failed", "suppressed")]
    _rec("mail-status", {"days": args.days, "rows": out})   # recording (private): Resend's bounce report as read
    print(json.dumps({"days": args.days, "sends": len(out), "problems": bad,
                      "by_event": {k: sum(1 for o in out if o["last_event"] == k)
                                   for k in sorted({o["last_event"] for o in out})},
                      "rows": out if args.all else None}, indent=1, ensure_ascii=False))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("send")
    s.add_argument("--to", action="append")
    s.add_argument("--cc", action="append")
    s.add_argument("--subject")
    s.add_argument("--body", required=True, help="HTML fragment file: the message and sign-off only")
    s.add_argument("--reply-to", help="Gmail message id (hex) being answered")
    s.add_argument("--brand", help="for the log")
    s.add_argument("--kind", help="for the log: reply, code-ask, follow-up, match-request, ...")
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--out", help="dry-run .eml path")
    st = sub.add_parser("status")
    st.add_argument("--days", type=float, default=2)
    st.add_argument("--all", action="store_true", help="list every send, not just problems")
    args = ap.parse_args()
    {"send": cmd_send, "status": cmd_status}[args.cmd](args)


if __name__ == "__main__":
    main()
