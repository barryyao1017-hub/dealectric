# Learning loop (DLC-454, Barry 2026-12-16)

One place where Dealectric learns from what shoppers do and acts on it. It replaced the daily report task
(`dealectric-daily-report`, retired 12-16) and answers DLC-374. Skill: `.claude/skills/traffic-and-sales/`.

## How it runs

One scheduled task, `dealectric-learning-loop`, every morning at 10:30 local (after the store check and the inbox), on
Claude Fable 5.2:

1. **Daily update** (every day, cheap): `python3.12 tools/learnloop/daily.py`. It reads every sales and traffic source
   (Amazon in the Agent Chrome, ChatGPT's page reads, D1), rewrites the last 7 days of `trend.jsonl`, appends each open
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
3. **Every action is logged** in `actions.jsonl` with the data behind it, the effect it expects and the date to judge
   it (14 days or more for a page: OpenAI has to recrawl it). The next review judges the actions that are due.

Everything that builds pages reads `LEARNINGS.md`: the page flow (map research, angle and compose prompts) and
hand-written pages (the `hand-written-pages` skill).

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
