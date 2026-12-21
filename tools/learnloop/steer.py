#!/usr/bin/env python3.12
"""Barry's steering notes to the learning loop's review (Barry 2026-12-21): growth/learnings/STEERING.md.

    python3.12 tools/learnloop/steer.py add H-14 "power and solar first; at least 5 chats a search"   # target: L-n, H-n, O-n or loop
    python3.12 tools/learnloop/steer.py list [--all]
    python3.12 tools/learnloop/steer.py answer S-1 "<what the review did, or why not>" [--ready]     # the review, every review
    python3.12 tools/learnloop/steer.py close S-1 ["<why>"]                                         # Barry only

A note stays open until Barry closes it. The review reads every open note before anything else, acts on it, answers it
here (dated, under the note) and in its review.md; --ready marks a note it thinks is done, for Barry to close. The
daily update shows how many notes are open and how many the last review answered.
"""
from __future__ import annotations

import datetime as _dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
F = ROOT / "growth/learnings/STEERING.md"
HEAD = """# Steering notes for the learning loop

Barry's instructions to the review, each aimed at a lesson (L-n), a hypothesis or experiment (H-n), an order (O-n) or
the loop itself. The review reads every open note first, acts on it, and answers it under the note and in its
review.md. Only Barry closes a note. Add, answer and close with `tools/learnloop/steer.py` (or edit by hand in the
same format). Rules: growth/learnings/README.md "Steering".
"""
NOTE = re.compile(r"^## (S-\d+) · (\d{4}-\d{2}-\d{2}) · (open|ready|closed) · on (\S+)\s*$", re.M)


def today() -> str:
    return _dt.date.today().isoformat()


def load() -> list[dict]:
    t = F.read_text() if F.exists() else HEAD
    ms = list(NOTE.finditer(t))
    out = []
    for i, m in enumerate(ms):
        body = t[m.end(): ms[i + 1].start() if i + 1 < len(ms) else len(t)].strip("\n")
        out.append({"id": m.group(1), "day": m.group(2), "status": m.group(3), "target": m.group(4), "body": body})
    return out


def save(notes: list[dict]) -> None:
    F.write_text(HEAD + "".join(f"\n## {n['id']} · {n['day']} · {n['status']} · on {n['target']}\n\n{n['body'].strip()}\n" for n in notes))


def find(notes: list[dict], sid: str) -> dict:
    n = next((x for x in notes if x["id"] == sid), None)
    if not n:
        raise SystemExit(f"no note {sid}")
    return n


def line() -> str:
    """For the daily update."""
    notes = load()
    op = [n for n in notes if n["status"] != "closed"]
    unanswered = [n["id"] for n in op if "**Review " not in n["body"]]
    ready = [n["id"] for n in notes if n["status"] == "ready"]
    if not notes:
        return "no notes"
    return (f"{len(op)} open" + (f" ({', '.join(unanswered)} not yet answered by a review)" if unanswered else "")
            + (f"; ready for you to close: {', '.join(ready)}" if ready else ""))


def main() -> int:
    a = sys.argv[1:]
    cmd = a[0] if a else "list"
    notes = load()
    if cmd == "add":
        target, text = a[1], a[2]
        if not re.fullmatch(r"(L|H|O)-\d+|loop", target):
            raise SystemExit("target is L-n, H-n, O-n or loop")
        n = max([int(x["id"][2:]) for x in notes] or [0]) + 1
        notes.append({"id": f"S-{n}", "day": today(), "status": "open", "target": target, "body": f"**Barry:** {text.strip()}"})
        save(notes)
        print(f"S-{n} added on {target}")
    elif cmd == "answer":
        n = find(notes, a[1])
        n["body"] = n["body"].rstrip() + f"\n\n**Review {today()}:** {a[2].strip()}"
        if "--ready" in a and n["status"] == "open":
            n["status"] = "ready"
        save(notes)
        print(f"{n['id']} answered" + (" (ready to close)" if n["status"] == "ready" else ""))
    elif cmd == "close":
        n = find(notes, a[1])
        n["status"] = "closed"
        n["body"] = n["body"].rstrip() + f"\n\n**Closed {today()}**" + (f": {a[2].strip()}" if len(a) > 2 else "")
        save(notes)
        print(f"{n['id']} closed")
    elif cmd == "list":
        for n in notes:
            if n["status"] != "closed" or "--all" in a:
                print(f"{n['id']} · {n['day']} · {n['status']} · on {n['target']}\n  " + n["body"].replace("\n", "\n  ") + "\n")
        print(line())
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
