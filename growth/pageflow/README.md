# Page flow: the routine that adds pages (DLC-369, Barry 2026-11-27)

Barry's brief: a routine that keeps adding numbered pages, product pages and feature-finder pages, so the site keeps
growing, without inventing pages for the sake of pages. Signals he named: new reviews, discussion and releases; our own
research; ChatGPT's multiple-choice questions; the agent's own low-hanging ideas; recent traffic; what worked against
what did not. It must fit any product and cluster mix: the page types are fixed, the content follows the cluster. Pages
that never get traffic are decommissioned, while the site still expands.

Code: `tools/pageflow/`. Data: this folder.

## Where it starts: one decision map per cluster

Not from products (a product does not say which number matters) and not from situations (our weakest shape). A cluster
is one buying decision: the categories in `src/products.py` whose products compete for the same shopper
(`clusters.json`). Its map (`maps/<cluster>.json`, built by `maps.py`) holds:

- **axes**: what buyers decide on, ranked, each with the reviewer or source that shows it;
- **breakpoints**: the values on each axis where something real changes (a device limit, a standard, a rule, a price
  tier people search), each with its source;
- **field**: the products that lead, ours and rivals, with today's price and how each can be bought through us;
- **lines**: one question one page answers, with the honest top three and where ours place;
- **rules**: the paragraph the page researchers get (definitions, deciding figures, traps);
- **news** and **pages_to_fix**: what changed, and which of our pages rest on a number that is not a line.

All three page types come from lines:

| Page type | A line of this kind |
|---|---|
| numbered | a breakpoint on a number, alone or crossed with one more figure ("best 100 W charger", "2000 Wh under $600") |
| finder | a yes/no feature few products have and some shoppers need ("which power bank has a built-in cable") |
| product | a product of a brand we link, with no record yet, that wins or places top three on a line, or a new release |

Nothing about a cluster is written in code. `driver.py` takes the cluster rules, the reason for each number and the
research leads from the map, so the same driver serves chargers, dash cams or whatever the next map describes.

## How the six channels feed it

| Channel | Where it enters |
|---|---|
| New reviews, discussion, releases | the map agent searches for what is new since the last map (`news`); a changed winner or a new line shows up on refresh (every 14 days per cluster) |
| Our research | the map agent gets the earlier map, our pages and their titles; page research is kept in the research library (`tools/research_library.py`) |
| ChatGPT's choices | `ask.py`: three broad prompts per cluster, two plain chats each; the questions it asks back, their options and the figures it sorts its picks by go to `options/<cluster>.json` and into the map prompt |
| Agent hunches | the map agent may add a line on its own judgement, marked `hunch`; it needs the same sources and, unlike a sourced line, fails without search demand |
| Recent traffic | `ledger.py`: shopper visits, clicks and sales per page since 10-28, by cluster, page type and line |
| What worked, what did not | the ledger's score per (cluster, page type), shrunk toward the site-wide rate of that type, is the prior in every line's score |

## Gates (`propose.py`): no page for the sake of a page

In order; the first that fails is recorded on the line with its reason. A run in which nothing passes builds nothing.

1. **real**: the breakpoint or feature is sourced, and there is evidence shoppers ask it (or it is marked a hunch).
2. **ours**: a product we can link is honestly in the line's top three, and it can be bought: a live record, a product
   on an approved program's store, or the exact item on amazon.com through our Associates tag (Barry 12-08: the brands
   we cover are not a limit; brands with no program earn through Amazon). Among near-ties the map prefers a partner
   product (code, higher commission). Product lines stay for partner brands. A line fails here only when none of its top
   three can be linked at all.
3. **uncovered**: no page of ours answers it already (the map's `covered_by`, and a title match against the ledger).
4. **demand and openness**: search suggestions complete the question (keystroke depth, `growth/evals/gapmine.py`); then,
   in the build's `keep` step, ChatGPT's own results for the question are read, and a line they already answer exactly
   is dropped before any research is paid for (Barry's "opening = demand x (1 - coverage)").
5. **value**: never fails a line, it orders the queue (ticket, cart-tested code, own program against Amazon).

Score = prior x demand x value x rank. The build budget across clusters is split 70 / 20 / 10 between proven, adjacent
and new clusters (`tier` in `clusters.json`).

**Duplicate products** (Barry, 2026-12-29; `gappage.same_product`, shared by gap, A/B, kit and page flow drafts): a new
product record is refused when its store page is already on file, unless it is clearly another version: both links name
an option and the options differ, the price differs, or the sizes differ. It reads `src/products.py` from disk for every
draft, so it also sees records added earlier in the same run. The page then names the existing record.

## One run (`run.py daily`)

Only on a day the daily store check published (Barry 12-06): `daily` first looks for the "store check: daily run
<today>" commit on main and, without it, starts nothing and exits 4. Pages are built from the product records the
store check refreshed that morning, so the flow no longer re-reads our products itself.

    sense    ledger -> ask (when the choices are 30+ days old) -> map for the cluster that is due -> gates -> queue ->
             queued lines checked again against today's pages (a page published since covers its line)
    build    every queued line, best score first, in batches of six; each batch is its own run <date>-pf-<nn>:
             plan -> product records (one researched record per product line) -> 2 plain ChatGPT chats
             per question -> harvest -> openness gate -> research (six angle agents, compose, verify: tools/abpage.py)
             -> Amazon links -> apply (validation, pick check, fastloop check, build, local commit) -> close (results
             back to the queue and the map) -> publish (merge main, rebuild, push, Worker deploy when the link map
             changed, IndexNow) -> next batch
             Pipeline (Barry 12-12; on whenever the worker is on, or DLX_PF_PIPELINE=1): no batches. Each line is its own
             run <date>-pf-NN and moves through three lanes that run at once: a chats lane (plan one line, its chats,
             harvest, openness gate; the only ChatGPT user), a research pool (DLX_PF_RESEARCH lines at once, default 8;
             products' records are researched here and inserted at publish), and a publisher (every DLX_PF_PUBLISH_MIN
             minutes, default 60, or DLX_PF_PUBLISH_N researched lines, default 15: apply, close, one merge/build/push,
             IndexNow for the previous turn's pages). Research depth is unchanged. Queue writes hold growth/pageflow/queue.lock.
    retire   advance the retire states (below)

**No page cap** (Barry, 2026-11-29: "as many as possible as long as we are handling the retiring process correctly").
A run works the whole queue down. What bounds it is what is scarce, and each is a stop the run makes by itself:

| Stop | What happens to the lines not finished |
|---|---|
| the queue is empty | nothing is left |
| research is out of usage on every model | back to the queue for the next run; the pages already drafted are still applied and published |
| ChatGPT is signed out in the Agent Chrome (checked before every batch's chats), or gave no full-model answer for a whole batch (quota used up) | back to the queue |
| `--until HH:MM`: no batch starts after it | never planned, still queued |
| a push failed | the batch's commits stay in the run's worktree; nothing more is built on top |
| `--pages N` | a cap for a run by hand only |

Because each batch is published before the next starts, a stop leaves the finished pages live. A line that two runs
leave unfinished for no known reason becomes `failed:build` and is not tried again. One routine run at a time (a lock in
the shared git dir), and the plain chats wait while the daily cart sweep is using the Agent Chrome.

`--publish`, or the file `growth/pageflow/AUTOPUBLISH`, lets a run apply and push. Without it a run stops after research:
drafts only. `--model opus` keeps every research call (maps, records, six angles, compose, verify, the re-read's
rewrites) on Opus 5.6 high (since 12-22); without it the tools' own order applies (Fable, then Opus when Fable is out). Every run
appends a line to `log.jsonl`; each batch writes `runs/<run>/report.md`.

**Scheduled** (since 2026-11-29): the Claude scheduled task `dealectric-page-flow-w` (named `dealectric-page-flow` until that
original was folded into the worker version's prompt and deleted on 2026-12-30), nightly at 23:00, separate from the
cart sweep and the daily update (Barry: its own task, so it can be questioned and improved by itself). It runs
`run.py daily --publish --model opus --until 04:15` in a fresh worktree `pageflow-<date>`, supervises it, verifies the
new pages and sends one push notification. The night hours keep its usage and its ChatGPT chats away from the day's
sessions, and the last batch is done before the 06:37 sweep. A night with nothing queued and no map due builds nothing.

**Learning loop** (DLC-454, since 2026-12-16): the scheduled task `dealectric-learning-loop` reviews shopper traffic and
sales every week (`growth/learnings/README.md`). Its lessons, `growth/learnings/LEARNINGS.md`, go into the map prompt
(`maps.py`) and the compose prompt (`driver.py`) through `common.learnings_block()`. It may still tune this flow's
gates, scores, tiers and retire rule (logged in `growth/learnings/actions.jsonl`), but since 2026-12-20 everything it
wants built, reworked or mapped comes in as an order (next section): it never edits pages, records, `clusters.json` or
the queue itself.

## Orders from the learning loop (`orders.py`, `orders.json`; Barry 2026-12-20)

One job, one owner: the loop decides what to build from each week's traffic and sales, this flow is the only builder.
The loop's review writes orders (`orders.py add`); every run's `sense` takes them in before anything else.
One second writer since 2026-12-25: the daily inbox writes a `coverage` order (or a `cluster` order carrying `brand`)
for a linked program or held code with no product record (`growth/inbox/README.md`, steps 3 and 4). Those orders
pass the same gates, so they may build nothing:

| Kind | What the loop asks | What this flow does |
|---|---|---|
| `more` (exploit) | more pages for products or brands that sold, or around pages that drew, in the shape that worked | the cluster's map is rebuilt with the order and its leads in the prompt; the lines the map agent adds for it carry the order's id |
| `shape` (explore) | a page shape the maps do not hold, at least 10 pages, no upper limit | the same, with `ptype: "shape"` and the shape's name; the page is written to the order's brief (`TYPE_RULES["shape"]`) |
| `coverage` (explore) | products we do not list from a brand that sells | the same, as product lines; the flow researches the records as for any product line |
| `cluster` (explore) | a category to map and build | added to `clusters.json`; its map is built like any cluster with none |
| `rework` | a copy change or paired test on a live page | queued as a rework of the page on its own map line, same URL (the retire rule's path), with the brief; works whether or not `RETIRE_ON` exists |

- A cluster with an open order is mapped that run whatever its map's age, up to `DLX_PF_ORDER_MAPS` (default 4) ordered
  clusters a run, before the clusters that are merely due.
- **Search orders** (kind `search`, Barry 2026-12-21): one exact question the loop's own harvest found open
  (`tools/learnloop/harvest.py`, experiments H-14 and H-15).
  - In `sense`, it is gated like a line of its cluster: sourced, ours honestly in the top three, not covered. There is no demand gate, because the harvest is its evidence.
  - It is queued at the top with the line inside the queue item, so a map rebuild can't drop it.
  - The build marks the seed `fixed`. The six angles run on the question, the probe list is skipped, and the page is written on that question alone, if the openness check at build time still finds it open.
  - The order's brief reaches the researchers and the writer. It carries ChatGPT's own search words, the gap, what the slot holders get wrong, the honest picks and the exemplar.
- **The gates still decide.** An ordered line needs its sources and an honest top three like any line. What changes:
  our own traffic and sales count as its evidence that shoppers ask it (no "asked" or search-suggestion requirement),
  its score is multiplied by `ORDER_BOOST` (3), and `pick` takes ordered lines first, ahead of the 70 / 20 / 10 tier split.
- The order's brief travels with the line (`order_brief`) into the research rules, the probe list (angle-first: the
  probe questions stay inside what the order asks for, so one ordered line can become up to six pages) and the page
  writer. The gap record's `flow` carries `order` (and `shape`), which the ledger reads: pages show their order, and an
  ordered shape is its own page type (`shape:<name>`) in the scores.
- Each order's `result` says what became of it: lines the map found, how many were queued, what the gates refused and
  why, pages built, and `SHORT` when a shape got fewer lines or pages than its floor. `run.py` recounts every order at
  the end of a run (`orders.py progress`), and the loop's pack prints them. States: open, taken, done, failed, cancelled.
- Not through here yet: the brand flow still adds its clusters to `clusters.json` itself (Mondays). Routing those
  through `cluster` orders would give the file one writer.

By hand:

    python3.12 tools/pageflow/ledger.py build | scores | cluster <id>
    python3.12 tools/pageflow/ask.py run <cluster>
    python3.12 tools/pageflow/maps.py build <cluster> [--force] | show <cluster>
    python3.12 tools/pageflow/propose.py gate <cluster> | queue | pick <n>
    python3.12 tools/pageflow/driver.py plan|products|fresh|chats|chatcount|harvest|keep|research|links|apply|close|status <run>
    python3.12 tools/pageflow/run.py daily [--publish] [--model opus] [--until HH:MM] [--pages N] [--batch 6] [--clusters 1] [--cluster <id>]
    python3.12 tools/pageflow/retire.py report

Costs: a map is one research agent (about 70 tool calls, plan usage). A page is 2 ChatGPT chats, 6 angle agents, a
compose and a verify agent; a batch of six takes 60 to 90 minutes. The ChatGPT account's quota (about 300 chats) and the
plan's usage are shared with the other tools, which is why the run stops itself on either. After a backlog is built,
supply is the limit: lines only appear when a map refresh (every 14 days a cluster, one map a run) finds something new,
or a cluster, product or partner is added.

## Angle-first pages (Barry 2026-12-13; `angles.py`, on by default, `DLX_PF_ANGLE_FIRST=0` switches back)

The old flow was one question, six angles, one page: five researched angles were thrown away (in 81 of 99 researched
pages, five or six angles scored standout 2-3). Now a queued line is a **seed topic**. The research comes first and the
questions are chosen afterwards, from what ChatGPT's own search shows is weakest:

1. **Seed chat**: one plain ChatGPT chat on the line's question. Its cited rival pages are what the angles compare against.
   The openness gate does not drop a seed: an answered seed can still have open side questions.
2. **Six angles** (`angles <run>`): the same six angle agents (Codex Sol), unchanged.
3. **Probe list** (`probes <run>`, Codex Astra): from the six reports, the seed chat and our pages in the cluster, a list
   of `DLX_PF_PROBES` (default 8) shopper questions, each answered by one angle's sourced finding (standout 2+), each
   one a different search ChatGPT would run, none answered by a page of ours, and each with a product we link as an
   honest pick.
4. **Probe chats**: one plain ChatGPT chat per probe (the Pro plan's quota is used here). From each the harvest keeps
   what ChatGPT actually searched (the words its index is queried with), the pages it got and cited, its catalog
   cards and whether it quoted prices.
5. **Pick** (`pick <run>`): each probe gets a weakness score from its chat: 0.5 x (1 - coverage by dedicated cited pages)
   + 0.25 if no catalog cards + 0.25 if no prices in the answer. A probe whose results hold a page of ours, or whose
   coverage is 0.6+, is dropped. Probes whose ChatGPT searches overlap (word Jaccard 0.5+) count as one search; the
   weaker-results one stays. At most one page per lead angle, so at most six per seed (`DLX_PF_PAGES_PER_SEED`).
   The seed's own question stays a candidate when it is open (it passed the demand gate); its page takes an angle
   none of its sibling pages leads with. Probe folders carry the run (`<seed>-1213p02-q03`) so a later run never
   reuses a draft written for another question.
6. **One page per pick**: compose and verify run once per picked question, in its own folder, with the seed's six angle
   reports copied in. The angle is fixed (the probe's), the title, H1 and first sentence use ChatGPT's own search words
   from the probe chat, and the sibling questions are named so the pages do not overlap. Then links, apply, publish as
   before. The gap record's `flow` carries `family` (the seed folder) so the ledger can compare angle types.

Costs per seed: 1 + 8 ChatGPT chats, 6 angle agents, 1 probe agent, and per picked page 1 compose + 1 verify.
The chats lane (one ChatGPT tab, about 1.6 min a chat) is the bottleneck; its stop rules are unchanged.
Not built yet: links between sibling pages (the renderer has no related-pages block).
First test, run 2026-12-13-pf-02 (multicolor 3D printers under $400): 8 probes, 5 pages from one seed's research.

## Adding a cluster

Add it to `clusters.json` (name, noun, the categories of `src/products.py`, tier, three broad shopper prompts). The next
`sense` builds its map. Nothing else changes.

## Retire rule (`retire.py`; split and seasonal trigger, Barry 2026-12-16)

- **Candidate**: a comparison page (gap or comparison; never a product, codes or site page) live 45 days or more with no
  shopper visit, click or sale, which OpenAI's crawler has fetched at least once. A page the crawler never fetched has an
  indexing problem and is listed apart. Product pages are never candidates: a product leaves the site only when nobody
  sells it (catalog rules), because its record feeds every comparison page that names it, offers.json and the connector.
- **Hold**: its cluster has no map (no way to tell a bad page from an unmet question; judged once mapped), every page of
  its cluster drew nobody in the last 28 days (a demand drop, not a page problem), or it is a kit page.
- **Rework**: the page answers a line on its cluster's map, or the map flags it (pages_to_fix) and a line fits, or its
  nearest line (title likeness 0.3+) has no page of ours: rebuilt on that line by the driver's research method, same
  URL, new title, h1 and opening in ChatGPT's search words (`abpage.REWORK`), at most 4 queued a run (`REWORK_PER_RUN`).
  Still at zero 30 days after the rework: retired.
- **Retire**: the cluster is mapped but no line fits the page, or its nearest line is answered by another page of ours:
  retired at once. The record gets `"retired": {date, to, why}` and its URL keeps a short "no longer kept up" page linking
  the live one, noindex and out of the sitemap and every list (gaps.py and compare.py alike).
- **Event pages** (`src/seasonal.json`, growth/seasonal/README.md): due 7 days after their event ends; an annual
  event's page goes dormant at its URL until next year's sale revives it, a one-off's is retired. Black Friday 2026's 13
  pages are the first.
- **Growth guard**: at most one comparison page retired for every two added in the trailing 30 days, least-visited
  clusters first. Event pages are outside it.
- **Switch**: nothing is reworked or retired until `growth/pageflow/RETIRE_ON` exists (Barry switches it on; the plan
  was the 28-day readings of the flow's own pages, DLC-371, 12-25). `retire.py report` shows the plan for each page and
  why; every run's `run.py daily` calls `retire.act` before it plans, so reworks it queues are built the same night.
- Dry run on 12-16: 5 pages at 45+ days (1 rework, 4 retire), 13 Black Friday pages due; 161 more comparison pages
  reach 45 days at zero within two weeks.

## What is steered on

Not page count. The readings that matter: the share of new pages with a shopper visit within 14 days (`v14` in the
ledger), visits a page by cluster and page type, clicks and sales. A cluster whose pages of one type keep reading zero
gets a lower prior by itself, and its lines sink in the queue.

## Pilot, 2026-11-27: USB-C chargers (run `2026-11-27-pf-usb-c-charger`)

Barry picked the cluster. Before the run its 35 pages had drawn 12 shopper visits and no click since 10-28, so this is
a test of the method on a weak cluster, and under the 11-13 value rule (ticket under $150) it would rank last.

- **Choices** (6 plain chats): ChatGPT asks which device is charged (5 of 6 chats), sorts picks by watts (30 / 45 / 65-67 /
  100 / 100+), by what the laptop port keeps with a phone plugged in, by PPS, ports and price.
- **Map** (one agent, 11 minutes, 70 tool calls): 9 axes, 25 products, 12 lines. What it found that we had not built on:
  Apple's 60 W tier for iPhone 18 Pro needs AVS, the Galaxy S26 Ultra needs PPS at 20 V / 3 A, the 16-inch MacBook Pro
  fast charges only at 140 W, and "retractable cable" and "display" are the searched features. Eight news items; six of
  our pages flagged; four record prices a sale had overtaken.
- **Gates**: 9 lines queued, 2 covered by our pages, 1 hunch failed on demand (no search suggestion).
- **Store re-read**: 6 record prices corrected (Black Friday), 8 existing pages edited to match.
- **Openness**: all 7 comparison questions open in ChatGPT's own results (coverage 0 to 0.38).
- **Built and published** (f7509fd7; Worker deployed; IndexNow 12 URLs): 3 numbered pages, 4 feature-finder pages, 2
  product records from product lines, 3 more records the page research added. Two pages lead with a rival we link only
  through Amazon (Samsung's 60 W adapter, Apple's 40 W adapter) and one with an Amazon record (Anker Nano Charger Neo).
  The iPhone page reports that ChargerLAB measured 42.3 W, not 60 W.
- **Time**: about 11 minutes for the map, 15 for 14 chats, 8 for two records, 3 for the re-read, about 40 for the research
  (Fable ran out of usage part-way; Opus 5.5 took over), 4 for the gates and builds.
- **Reading**: DLC-371, 14 days (12-11) and 28 days (12-25).

The same day the other six clusters got their choices, maps and gates: 43 lines queued in all, 33 already covered, 23
rejected because none of the products we link is in the top three (portable monitors by price, most Hall effect
keyboard lines, EcoFlow's new stations), 4 hunches without demand.

## Open ends

- ChatGPT's shopping-research quiz (the literal multiple-choice screen) is not captured: its composer menu does not open
  from a background tab. The choices are read from plain chats instead, which give the questions it asks back and the
  figures it sorts by.
- Clusters are added by hand (`clusters.json`): the routine deepens the clusters it knows and never adds one. 436 of 763
  product records sat in 88 categories with no map on 2026-11-29. Barry (11-29): fine for now. On 12-08 (Barry: maps for
  the new brands and codes) 13 clusters were added: LiFePO4 batteries, 3D printers, trail cameras, EV chargers, 12V
  coolers, diesel heaters, wireless chargers, headphones, projectors, security cameras, flashlights, bird feeder cameras,
  pet cameras.
- The retired-page stub for comparison pages is in `src/build.py` (`retired_compare_page`, a `retired` flag on the
  record); no record carries the flag, and `RETIRE_ON` waits for the 28-day readings.
