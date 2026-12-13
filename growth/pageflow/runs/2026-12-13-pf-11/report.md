# Page flow run 2026-12-13-pf-11

| Line | Type | Result | Page or reason |
|---|---|---|---|
| Is a $40 wired Hall effect keyboard worth buying if I can give up dedicated arrow keys? | product | failed | build:                                                              ^^^^^^^^^^^^^^^
  File "/Users/jiayiyao/Desktop/dealectric/.claude/worktrees/pageflow-2026-12-13/src/build.py", line 1049, in elsewhere
    return f"on {t['date']} on the {short_name(BY_SLUG[t['product']])}"
                         |

Queue after the run: 75 queued, 0 failed:real, 15 failed:ours, 69 failed:uncovered, 6 failed:demand, 14 skipped, 123 built

Retire rule (off: no page is retired yet), ledger of 2026-12-13:
- 3 pages are 45+ days old with no shopper visit, click or sale (first step for each: one rework)
- 0 reworked and waiting 30 days; 0 due to retire; 0 retired
- 0 more are at zero but OpenAI's crawler never fetched them (an indexing problem, not counted against the page)
- the growth guard allows 195 retirements now (one for every two pages added in the last 30 days)
- candidates by cluster: power-station 2, wireless-charger 1
