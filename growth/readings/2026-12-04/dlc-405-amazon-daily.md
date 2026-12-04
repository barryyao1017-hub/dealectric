# DLC-405 — Does D1 amazon_daily get a fresh read every morning since 12-01? (read 2026-12-04 02:30 PT)

D1 `amazon_daily`: 25 rows, days 11-03 and 11-09..12-02. Every row carries the same `read_at`, 2026-12-04T07:14:50Z
(12-03 23:14 PT), because each read rewrites the last 30 days. So D1 keeps only the latest read: it cannot show
whether reads happened on the mornings of 12-01, 12-02 and 12-03.

What can be said:
- The data is current to 12-02 as of last night (newest day 12-02; 12-03 not yet in Amazon's report at 23:14 PT).
- The scheduled task `dealectric-daily-report` (07:43, which ran `tools/dailyupdate.py` and so the Amazon read) is
  marked deleted in the scheduler; its last run was 11-28 (stopped). No other scheduled task runs `dailyupdate.py` or
  `amzsales.py` (checked every SKILL.md under ~/.claude/scheduled-tasks). The 12-03 23:14 PT read came from some
  session run by hand, not from a morning schedule.
- Memory notes Barry asked on 11-28 for the daily report to be replaced by a routine; no replacement is scheduled.

## Call

**No: nothing keeps Amazon current every morning.** The figures are fresh today only because a session ran the read
last night. Unless a routine takes over the Amazon read (the store check at 05:07, or the page flow at 23:00, could
call `tools/amzsales.py --store`), the dashboard's Amazon numbers will go stale. Decision for Barry: which routine owns
the Amazon read (and the rest of the daily update) now that the daily-report task is gone.

## Unknowns

- Which session made the 12-03 23:14 PT read, and whether reads happened 12-01/12-02 (D1 cannot say; I did not trawl
  the session transcripts).
- 12-02 shows 114 Amazon clicks against 1-19 on other days: unexplained (Amazon lumps the test tag dealectrictest-20 in).
