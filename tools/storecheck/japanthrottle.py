"""TEMPORARY (Japan trip, Barry 2026-12-16): fewer store pages open at once while the Mac is in Japan.

Each daily store check knocked the trip's internet over (the relay log showed "Network is unreachable" from the first
minute of the 12-15 and 12-16 runs): about 13 store pages loaded at once through the US exit proxy, each pulling in
dozens of connections. While this is on, every pool of Agent Chrome tabs or reader agents in the store check is capped:
script tabs (run.py reads, rowlinks.py) at 1 with a 6 s pause between reads, agents (agentread, judge, readaudit,
codeaudit) at 1, and those agent stages run with no time limit (Barry 12-16), so every product still gets its agent read.

Kill switch: off by itself from 2026-12-30 (the Mac's local date; Barry leaves Japan that day), and the one-time
scheduled task `dealectric-japan-throttle-off` (12-30 04:00) reverts the commit that added it, so the store check is
back exactly as it was on 12-16. To switch it off earlier, set DLX_JAPAN_THROTTLE=off in the environment.
"""
from __future__ import annotations

import datetime as dt
import os

UNTIL = dt.date(2026, 12, 30)   # first day it no longer applies
TABS, AGENTS = 1, 1
PAUSE = 6   # seconds between script reads (12-16 11:40: 1 tab + 3 agents still dropped the trip's internet)


def on() -> bool:
    return dt.date.today() < UNTIL and os.environ.get("DLX_JAPAN_THROTTLE", "").lower() not in ("off", "0", "no")


def tabs(n: int) -> int:
    return min(n, TABS) if on() else n


def agents(n: int) -> int:
    return min(n, AGENTS) if on() else n


def limit(seconds: int):
    """No time limit on the agent stages while the pools are 1 agent each (Barry 12-16): they finish, however long."""
    return None if on() else seconds


def pause() -> float:
    return PAUSE if on() else 0


def line() -> str:
    return f"Japan throttle on until {UNTIL}: at most {TABS} script tab ({PAUSE} s apart) and {AGENTS} agent per pool" if on() else ""


if __name__ == "__main__":
    print(line() or "Japan throttle off")
