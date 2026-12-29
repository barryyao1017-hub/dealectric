# Learning loop (DLC-454, Barry 2026-12-16)

One place where Dealectric learns from what shoppers do and acts on it. It replaced the daily report task
(`dealectric-daily-report`, retired 12-16) and answers DLC-374. Skill: `.claude/skills/traffic-and-sales/`.

## How it runs

One scheduled task, `dealectric-learning-loop`, every morning at 10:30 local (after the store check and the inbox), on
Claude Fable 5.2:

1. **Daily update** (every day, cheap): `python3.12 tools/learnloop/daily.py`. It reads every sales and traffic source
   (Amazon in the Agent Chrome, ChatGPT's page reads, D1), rewrites the last 14 days of `trend.jsonl` (the North Star's window; 7 until 12-30, DLC-515: a network takes an order back days later, and `tools/salesnet.py` nets every network's corrections out of the orders; a correction for an older day is flagged, since that day is no longer rebuilt), appends each open
   hypothesis's evidence in `watch.json`, flags events and writes `daily/<day>.md`. The task pushes the headline to
   Barry's phone and commits the files. On a day with no review due, it stops there.
   Amazon's sales reach the Sales Dashboard through this run (Barry 12-17): the Amazon read writes D1 `amazon_daily`,
   which the dashboard's queries read live, then reads the table back. The update's "Amazon read" line says through
   which day the table is written; when the write fails it is the first flag and the run fixes it
   (`python3.12 tools/amzsales.py --store`).
2. **Review** (every `review_every_days` in `state.json`, 7 to start; Barry stretches it to 14 or 21 if Fable usage runs
   short): `python3.12 tools/learnloop/pack.py` writes `reviews/<day>/pack.md` (exact tables for 7 and 28 days and
   the week before, what every routine and session changed, actions due for a check). The agent then reads the context
   the task lists (about 350k tokens), opens any raw source it needs, and acts. It has full autonomy over the site and
   the pipeline (Barry 12-16): new pages, reworks, retirements, gates, scores, clusters, records, copy. The project's
   standing rules still hold (CLAUDE.md conventions: honest picks, network or brand codes only, `setfact.py`, the build
   lock), and outward steps keep the consent rules (program applications, brand mail beyond code asks, money).
   Since 2026-12-20 the review acts on pages, records and clusters **only through orders to the page flow** (below):
   one job, one owner.
3. **Every action is logged** in `actions.jsonl` with the data behind it, the effect it expects and the date to judge
   it (14 days or more for a page: OpenAI has to recrawl it). The next review judges the actions that are due.

Everything that builds pages reads `LEARNINGS.md`: the page flow (map research, angle and compose prompts) and
hand-written pages (the `hand-written-pages` skill).

## Explore and exploit: orders to the page flow (Barry 2026-12-20)

Until 12-20 the loop could only reweight what the site already had, and in two reviews it changed four things. Barry:
react to each week's traffic and sales with a high level of autonomy, exploit what worked, explore on a quota, and keep
each job in one workflow. So:

- **One job, one owner.** The loop measures, keeps the lessons and decides what to build. The page flow is the only
  workflow that builds, reworks and publishes pages, writes their product records and maps clusters. The loop never
  edits `src/` pages, records, `clusters.json` or the queue; it writes **orders** with
  `python3.12 tools/pageflow/orders.py add --file <json>` (kinds and fields in that file's docstring), and the next
  page flow run takes them in (`growth/pageflow/README.md`, "Orders from the learning loop"). Code asks stay with the
  inbox routine, new brands and their clusters with the brand flow, prices, stock and codes with the store check.
- **Exploit** (most of a week's orders; the loop states the split, about 70 / 30 to start): `leads.py` turns the 28-day
  sales and the ledger into leads. **No sale is left out**: a sale matched to one product is a lead for it, a sale
  several products fit is a lead for every candidate (split between them), a brand-only sale is a brand lead; a miss
  costs less than a missed opportunity (Barry). Pages starting to draw (14 days old or less with a shopper) and pages
  that keep drawing are leads too. Each product lead names the shape that worked for it, from its own pages' visits,
  else its cluster's best type, else the site-wide lesson; most orders are code-only, so that is an inference and the
  file says what it rests on. Order kind `more`.
- **Explore** (the rest): a page shape the maps do not hold (`shape`: at least 10 pages, no upper limit, the loop sizes
  the batch from the evidence), a new category (`cluster`), products we do not list from a brand that sells
  (`coverage`), and copy changes or paired tests on live pages, for the buy-link handover (`rework`).
- **Own-code brands** (Barry 2026-12-29; `codebrands.py`, run by `leads.py`). The leads follow sales, so a brand whose
  Dealectric-only code had not sold yet got no orders: on 12-29, 13 of the 44 code brands had none. Standing rule, every
  review: each brand with a working, published exclusive code in `src/coupons.json` must have its code page live and
  printing the code, and a `coverage` order, open or done. `code-brands.md` in the review's folder lists every code
  brand with its records, pages, orders and what it lacks; the review queues `code-orders-draft.json` (one coverage
  order per brand that lacks one; no brand is skipped for being deep already, Barry 12-29) and says in
  review.md what it queued and what the earlier ones built. These orders are outside the exploit / explore split and
  judged as experiment H-18. A code brand whose products sit in no cluster waits on H-17 (a `cluster` order per held
  code): until that graduates the review lists those brands and orders a cluster only where the evidence supports one.
  A code brand with no records is the inbox's (its coverage order). Per-product code pages (shape `code-check`, H-16)
  spread to every code brand only if H-16 graduates.
- **Two inputs that show what we lack** (`demand.py`): the demand read (ChatGPT's own searches where we were absent,
  connector calls that returned nothing, feedback notes, products that sold in no cluster) and the rival read (who is
  linked on the canary's prompts where we no longer are; `--deep N` has the worker compare page against page).
- **Experiments are hypotheses.** An explore order gets a `watch.json` entry with `"kind": "experiment"`, `orders`
  (the order ids), `budget`, `kill_on` (a date) and `graduate_if` (the result that moves the shape into the maps or
  the lessons), beside the usual `track`. The pack marks the ones that are due; a killed one stays in the file with
  the reason, so it is not tried blind again. Pages an order produced carry its id in the ledger (`order`), and an
  ordered shape gets its own page type there (`shape:<name>`), so its visits are read like any other type's.
- **Nothing honest is bent.** An order says where to look and what shape to try. The flow's gates still decide: sourced,
  one of ours honestly in the top three, not covered, codes only when cart-tested. An order the map agent cannot fill
  honestly comes back `failed` or `SHORT` with the reason, which is a result.

## Steering (Barry 2026-12-21)

`STEERING.md` holds Barry's notes to the review, each aimed at a lesson (L-n), a hypothesis or experiment (H-n), an
order (O-n) or the loop itself.
- The review reads every open note before anything else and acts on it.
- It answers each under the note (`tools/learnloop/steer.py answer`) and in review.md's "Steering" section. It may mark a note `ready`.
- Only Barry closes a note (`steer.py close`).
- Barry adds notes by telling any session or with `steer.py add <target> "<text>"`.
- The daily update's "Steering" line shows how many are open and which no review has answered yet.

## The harvest experiments (H-14, H-15; Barry 2026-12-21)

The page flow's two chats per question are too few to find open searches. So for H-14 (reinforce what works) and
H-15 (the unseen catalog), the loop runs its own ChatGPT harvest:
- **Review day:** the review picks candidates with the full picture (`harvest/CONTEXT.md`) and starts the harvest. Each candidate is asked in 4 chats, detached, in its own worktree.
- **The following daily runs:** they score the finished searches and turn the open ones into `search` orders, which the page flow builds on directly.
- **Re-checks:** at each review, re-asking the built pages' searches gives the experiments their "in ChatGPT's results" evidence.

Every lesson and hypothesis gets a line in review.md saying what it means for the queue and which orders it produced.
How-to: `harvest/README.md`.

## Citation canary (`citecanary.py`, in the daily update since 2026-12-20)

20 fixed plain prompts that linked us 12-13..12-15, asked every morning through the Codex CLI with live web search
(about 10 minutes, no browser). The number is how many have a page of ours in the search results, read against its own
trailing week; a fall to 60% of that mean is the day's first flag. On 12-20 the CLI agreed with the ChatGPT app on
"in the results" for 21 of 29 prompts and on "linked" no better than chance, so citation and buy-link rates stay with
the app. Until `calibrate_until` in `canary/prompts.json` the first 10 prompts are also asked in the app each morning
(when no page flow run holds the chats); the review decides from those pairs whether the CLI's number can be trusted,
and moves the canary to the app if not. Do not swap prompts or the pinned model casually: it resets the baseline.

## Code and gap flags (`daily.py`, since 2026-12-25)

Three flags in the daily update's "Flags" section, computed from `trend.jsonl`, `src/coupons.json` and the files in
`daily/` alone (no D1, no state file). Replay them on history: `python3.12 tools/learnloop/daily.py --replay-flags 30`.

- **code order outside the code's scope**: a no-click order (so credited through our code) whose matched product, or
  one of its candidates, is outside the brand's Dealectric-only code as our pages show it (`slugs`, `categories`,
  `excluded`). The cart took the code where we say it does not apply: cart-test the product and widen the scope. The
  match is by amount, so the line says when the amount also fits a product that does carry the code. History:
  GL.iNet 12-09, 12-22, 12-23; Birdfy, QIDI, 3DMakerpro and GardePro too.
- **code brand gone quiet**: a brand with a live Dealectric-only code had 3 or more code-credited orders inside 10 days
  and then none for 7. It fires once per quiet spell, on the day the spell reaches 7 days or in the first update after
  it when updates were missed. It is a prompt to check, not a verdict: the code's cart state, the store's price, stock
  and URL moves, its delivery promise against the next holiday, and the network's transaction list (pending and
  declined). History: GardePro on 12-23 only; GL.iNet's 6-day gap 12-16..12-21 ended one day short of it. A network
  that posts orders days late (CJ) can set it off early.
- **daily update missing**: the Pacific days between the last written `daily/<day>.md` and this one that have no file
  (12-19..12-21 would have shown in the 12-22 update). It can only speak in the next update that does run.

The Code Tracker's code rows carry `days_since_order` beside `last_order` for the standing view.

## Files

| File | What it is | Who writes it |
|---|---|---|
| `LEARNINGS.md` | The lessons in force, at most ~60 lines | the review |
| `archive.md` | Retired lessons, with why and when; a lesson can come back with new evidence | the review |
| `watch.json` | Open hypotheses: a claim, what to track (`dim`/`key`/`measure`), the evidence collected each day | the review opens and closes them; `record.py` appends evidence |
| `trend.jsonl` | One line per Pacific day: by platform, page, cluster, brand and product, the non-zero visitors, views, clicks, sales and commission (cents, `commission_c`); the day's sales with how each was matched to a product; Amazon totals; agent calls; feedback | `record.py` |
| `daily/<day>.md` | The daily update | `daily.py` |
| `reviews/<day>/pack.md`, `review.md` | The review's input tables and its own write-up | `pack.py`, the review |
| `actions.jsonl` | `{day, action, why, data, expect, check_on, result}`; `result` filled when judged | the review |
| `state.json` | `review_every_days`, `last_review` | the review |
| `STEERING.md` | Barry's notes to the review and the review's answers | Barry adds and closes; the review answers (`steer.py`) |
| `harvest/` | The loop's ChatGPT harvest: context, site-kind labels, one folder per batch (candidates, status, scores, report) | `harvest.py`, the agent |
| `reviews/<day>/leads.md`, `leads.json`, `orders-draft.json` | Every sale and every drawing page as a lead; a draft exploit order per cluster | `leads.py` |
| `reviews/<day>/demand.md`, `rivals.md` | What was asked for that we do not serve; who is linked where we no longer are | `demand.py` |
| `reviews/<day>/feedback-notes.md` (git-ignored) | The text of the notes left on `/feedback`. The privacy page promises it is never published, so `demand.md` and `trend.jsonl` carry counts by kind only; never quote it in a committed file (DLC-514) | `demand.py` |
| `canary/prompts.json`, `<day>.json`, `trend.jsonl` | The canary's fixed prompts, each day's reading per prompt, one line a day | `citecanary.py` |
| `growth/pageflow/orders.json` | The orders and what became of each (lines, queued, built pages, what the gates refused) | the review adds; the page flow updates |
| `cache/` | Price history for sale matching (git-ignored is fine; rebuilt from git) | `attribute.py` |

No order or commission ids anywhere here: the repo is public.

## How a sale is matched to a product (`attribute.py`)

`subid` (our link's sub-ID names the product, the click names the page and platform) > `price` (code-only order whose
amount matches one product at that week's price, with or without the brand's codes; `price~` = within 1.5%) >
`price+click` (several products at that price; the one a shopper clicked through us in the 14 days before) >
`price?` (several fit; candidates listed) > `brand` (nothing fits: baskets, shipping). Over 10-16..12-15 about 80% of
sales resolved to one product. Awin's callback has sent no click time since 2026-11-12, so a code-only Awin order
can't be tied to a click by time.

## Keeping lessons fresh

- **Promotion:** a hypothesis becomes a `trial` lesson when it holds at two reviews in a row with enough behind it (as
  a guide: 3+ sales or 30+ visitors on the thing it is about); `trial` becomes `confirmed` after two more.
- **Re-earn:** every review re-tests every lesson against the current windows and stamps `last` when it holds.
- **Decay:** `confirmed` with no confirmation for 30 days drops to `trial`; `trial` with none for 60 days is archived.
  A lesson the data contradicts is archived at once, with the contradicting numbers.
- **Seasons:** a lesson learned inside a season (Black Friday, December trough, Prime Day) carries `season:` and an end
  date. It retires when the season ends and comes back for re-testing when the season returns.
- **Cap:** past ~60 lines, the stalest, thinnest lesson goes to the archive first.
- Each lesson line: `- **L-n** [status · since YYYY-MM-DD · last YYYY-MM-DD · season: none|<name> to YYYY-MM-DD] text. Evidence: numbers and where they came from.`

The first 13 lessons were moved here on 2026-12-16 from the evidence notes in Claude's local memory (what-sells, the
post-Cyber Monday drop, kit size/budget pages, page-building lessons, the where-to-buy price check, the BLUETTI/ALLPOWERS
handover harvest, catalog-card binding) as `trial`. The first review re-tests each.
