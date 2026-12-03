# Daily store check

Barry, 2026-11-29/30: one routine visits each store once a day and an agent deals with what it finds. It replaces the
two routines that each visited every store daily, the cart sweep (`tools/codesweep.py`, launchd 06:37) and the catalog
upkeep (`tools/upkeep/run.py`, 10:04). Both are **paused, not deleted**, while the merged run is watched for a few days
(trial from 2026-11-30); their code stays, and this routine calls it.

Why: the 11-29 sweep tested everything and then lost the day on a git clash with nobody there; a programmatic code
retirement leaves hand-written "with code" prices on pages; and two routines meant two visits and two publishes a day.
The rule (Barry): **scripts only read the stores and write down what they answered; an agent with the context decides
what the answers mean**, retries what failed, retires codes, has every affected page reread, and publishes once.

## The run

The Claude scheduled task `dealectric-daily-store-check` (05:00 daily; prompt in
`~/.claude/scheduled-tasks/dealectric-daily-store-check/SKILL.md`) works in a fresh worktree of origin/main and calls
`tools/storecheck/run.py`:

| Step | Who | What |
|---|---|---|
| `check` | script | Reads every product in Agent Chrome tabs (stock, ship date, price, where the link lands), then cart-tests the codes (order below), Amazon prices alongside, then the kit carts and the link check. Results only: nothing in a record, a code or a page changes. |
| `status` | script | What the stores answered and what needs the agent. |
| `retry` | agent | Second pass on failed reads and unanswered cart checks (after a wait when a store was limiting). |
| `retest BRAND CODE` | agent | Confirms a refusal: the control code, then the code again on products it last passed on. |
| `settle` | script, then agent review | Reads become record changes (`tools/upkeep` classify + apply); cart answers are recorded (`codes.py`, never retiring a code); alternatives researched; every product whose facts changed is listed. The agent checks the flagged items (a price move of 30%+, a moved or delisted listing) before going on. |
| `retire BRAND CODE --reason` | agent | The decommission. The products that showed the code join the page reread. |
| `pages` | script (one model call per page) + agent review | Whole-page reread of every page naming a product whose stock, ship date, price, alternative **or code** changed. The agent then greps for any retired code still named in hand-written text. |
| `publish` | script | One build, commit, push (rebase and rebuild if main moved), Worker deploy when the link map changed, IndexNow, /go/ check, report. |
| code tracker | script, then agent | After a published run: `tools/codetracker.py` rebuilds the code rows (state, end date, last check, orders by code) and the agent uploads them to the Dealectric Code Tracker dashboard (`growth/codes/tracker/README.md`). It reads only, and a failure here never fails the run. |

Files: reads `growth/stock/<day>/reads.jsonl` (the link check reads them too), cart rows
`growth/codes/<day>-checks.jsonl`, the run's state and report `growth/storecheck/<day>/state.json` and `REPORT.md`,
record and page detail `growth/stock/<day>/CHANGES.md` (the upkeep's format). The daily update reads the start and end
lines in `~/Library/Logs/claude-automations/dealectric-storecheck.log`.

## Changes made outside the run (`src/facts.py`, `tools/setfact.py`, since 2026-12-03)

The page reread used to start only from this run's own settle step, so a record fixed by hand in another session
updated the generated prices and left every hand-written sentence quoting the old figure (the iDock M10, 12-02). Now:
a fact changed by hand goes through `tools/setfact.py`, which edits the record and rereads the pages at once; and every
build compares the records with `growth/stock/facts.json` and queues the pages of any product whose price, stock, ship
date or code moved, whoever moved it. The `pages` step marks the products it handled in the snapshot so the publish
build does not queue them twice; what the publish build finds is left in the queue for the next run's `pages`. The page
step's edits to a record may not change its price, stock, ship date, url or program (`pages.py` drops such an edit).

## Check order (`plan.py`)

Every live code is still tested on every product it applies to, every day, because each product page says "tested
daily, last passed <date>" and that date has to stay true. The order within a store puts first what matters most, so
it is answered before a store starts limiting:

1. products with a buy-link click or a sale in the last 30 days, on the code their buy line shows;
2. pairs never tested, and products whose store price moved;
3. pairs the cart refused at their last test;
4. pairs left unanswered at the last run;
5. the other codes on the products in 1;
6. everything else, the pair tested longest ago first.

Trims: a product the read just found unavailable is not cart-checked; a pair on a code's `excluded` list is re-tested
weekly, not daily; a store with a `budget` in `stores.json` (ALLPOWERS, the one store that really limits us: 8 of 514
checks on 11-29) gets that many checks a day from the top of the order, so only its tail rotates, and every code keeps
at least one check a day. Raise or add a budget only for a store that limits us for days.

The made-up control code runs when a store is new and every 30 days (`stores.json` `control_rejected`), not daily. A
store whose control is *accepted* has that day's answers dropped; an unanswered control discards nothing.

Cart calls and reads all run inside Agent Chrome tabs. Requests outside the browser are refused by the stores (the
8 stores that went untested for weeks until 11-29, DLC-392).

## Codes: what the script records and what the agent decides (`codes.py`)

- Accepted on at least one product: every answer is recorded. A product it was refused on stops showing it at the build
  (as before). A pair refused at two tests running joins the code's `excluded` list in `src/coupons.json`
  (`{slug, since, reason}`); an accept takes it off.
- Refused on every product, no check unanswered: a strike (`fail_streak`). The answers are held back, the pages keep the
  last passing date, and the code is a **candidate**. The agent re-tests it. Accepted on the re-test: a blip, settle
  again. Refused again with two strikes running, or past its end date: `retire`. Refused again on a first strike with
  nothing else saying it ended: left for tomorrow.
- Refused on some, unanswered on others: nothing changes that day.
- No answer at all for 3 days running: listed for the agent to find out why (that is how DLC-392 would have surfaced).
- **Code ask**: only when a code issued to Dealectric alone (`exclusive`) stops before its agreed end date. The agent
  drafts the email for Barry and never sends it. A code that ended on its date is left alone.

## Trial and the legacy jobs

Paused 2026-11-30: `launchctl disable gui/501/com.jiayiyao.dealectric.codesweep` (and booted out), and the scheduled
task `dealectric-weekly-upkeep` switched off. To go back: `launchctl enable gui/501/com.jiayiyao.dealectric.codesweep &&
launchctl bootstrap gui/501 ~/Library/LaunchAgents/com.jiayiyao.dealectric.codesweep.plist`, switch the upkeep task on,
and switch `dealectric-daily-store-check` off. Never run a legacy job and the store check on the same day. Gap mining,
which the sweep's shell script ran after it, is off with it (the page flow replaced it).
