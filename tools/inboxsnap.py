#!/usr/bin/env python3.12
"""Save the mail the daily inbox is about to work on, as it stands, BEFORE the agent classifies anything (flywheel
recording, card 2, DLC-517). Until now a run kept only ids, senders and the action taken: a rerun could not see what the
run read.

    python3.12 tools/inboxsnap.py [--query "newer_than:3d -from:me"] [--limit 200] [--no-spam]

Read-only: the mailbox is opened with readonly=True and every body is fetched with BODY.PEEK, so nothing is marked as
read, labelled, moved or answered. PRIVATE: it writes only to the run's recording folder outside the repo
(tools/recorder.py); it prints counts, never content. When this checkout is not recording it does not open the mailbox
at all.

What it saves: the search (query, message ids), every matching message with the other messages of its thread
(mail/<id>.json: headers and the raw message), and for Spam only sender, subject and date (the README's rule: Spam's
bodies are read only for brands we wrote to, and that is the agent's call).
"""
from __future__ import annotations

import email
import email.policy
import imaplib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
MAX_BYTES = 3_000_000   # a message larger than this is saved without its raw body (attachments are never the point)


def opt(k, default=None):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else default


def _ids(m, uid: bytes) -> tuple[str, str]:
    typ, data = m.uid("fetch", uid, "(X-GM-MSGID X-GM-THRID)")
    s = (data[0] if isinstance(data[0], bytes) else data[0][0]).decode() if typ == "OK" and data and data[0] else ""
    a, b = re.search(r"X-GM-MSGID (\d+)", s), re.search(r"X-GM-THRID (\d+)", s)
    return (format(int(a.group(1)), "x") if a else "", format(int(b.group(1)), "x") if b else "")


def _message(m, uid: bytes, headers_only: bool = False) -> dict:
    typ, data = m.uid("fetch", uid, "(RFC822.SIZE BODY.PEEK[HEADER])" if headers_only else "(RFC822.SIZE)")
    head = b" ".join(p[0] if isinstance(p, tuple) else p for p in data if p).decode("utf-8", "replace")
    size = int((re.search(r"RFC822\.SIZE (\d+)", head) or [0, 0])[1])
    raw = None
    if headers_only:
        raw = next((p[1] for p in data if isinstance(p, tuple)), b"")
    elif size <= MAX_BYTES:
        typ, data = m.uid("fetch", uid, "(BODY.PEEK[])")
        raw = next((p[1] for p in data if isinstance(p, tuple)), b"")
    else:
        typ, data = m.uid("fetch", uid, "(BODY.PEEK[HEADER])")
        raw = next((p[1] for p in data if isinstance(p, tuple)), b"")
    msg = email.message_from_bytes(raw or b"", policy=email.policy.default)
    out = {"from": str(msg.get("From") or ""), "to": str(msg.get("To") or ""), "subject": str(msg.get("Subject") or ""),
           "date": str(msg.get("Date") or ""), "message_id": str(msg.get("Message-ID") or ""), "bytes": size}
    if not headers_only:
        out["raw"] = (raw or b"").decode("utf-8", "replace")
        out["truncated_to_headers"] = size > MAX_BYTES
    return out


def main() -> int:
    import rec
    if not rec.on():
        print("inboxsnap: this run is not recording; the mailbox was not opened")
        return 0
    import mailsend as MS
    query = opt("--query") or "newer_than:3d -from:me"
    limit = int(opt("--limit") or 200)
    m = imaplib.IMAP4_SSL("imap.gmail.com")
    saved, threads, spam = 0, set(), 0
    try:
        m.login(MS.ACCOUNT, MS._app_password())
        m.select('"[Gmail]/All Mail"', readonly=True)
        typ, data = m.uid("search", None, "X-GM-RAW", '"' + query.replace('"', "") + '"')
        uids = (data[0].split() if typ == "OK" and data and data[0] else [])[-limit:]
        found, seen = [], set()
        for u in uids:
            gid, tid = _ids(m, u)
            found.append({"gmail_id": gid, "thread_id": tid})
            threads.add(tid)
        rec.rec("mail-search", {"query": query, "limit": limit, "found": found})
        for tid in sorted(t for t in threads if t):
            typ, data = m.uid("search", None, "X-GM-THRID", str(int(tid, 16)))
            for u in (data[0].split() if typ == "OK" and data and data[0] else [])[-40:]:   # a thread's last 40 messages
                if u in seen:
                    continue
                seen.add(u)
                gid, _ = _ids(m, u)
                if rec.rec("mail", {"gmail_id": gid, "thread_id": tid, **_message(m, u)}, name=gid or f"uid-{u.decode()}"):
                    saved += 1
        if "--no-spam" not in sys.argv:
            typ, _d = m.select('"[Gmail]/Spam"', readonly=True)
            if typ == "OK":
                typ, data = m.uid("search", None, "ALL")
                rows = [_message(m, u, headers_only=True) for u in (data[0].split() if typ == "OK" and data and data[0] else [])[-300:]]
                spam = len(rows)
                rec.rec("mail-spam", {"rows": rows})
    finally:
        try:
            m.logout()
        except Exception:  # noqa: BLE001
            pass
    print(f"inboxsnap: {len(threads)} threads, {saved} messages saved to the private recording; Spam listed: {spam} (read-only, nothing marked)")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except SystemExit:
        raise
    except Exception as e:  # noqa: BLE001 - a snapshot that fails must not stop the inbox
        print(f"inboxsnap: could not snapshot the mailbox ({type(e).__name__}: {str(e)[:200]}); the run goes on without it")
        raise SystemExit(0)
