---
name: page-flow
description: How Dealectric adds new pages routinely (numbered "best" pages, feature-finder pages, product pages) from a decision map per cluster, and retires pages that never draw a shopper (tools/pageflow, growth/pageflow). Use when picking which pages to build next for any cluster, adding a cluster, running or debugging the page flow routine, reading its queue, ledger or report, deciding whether a page idea is worth building, or changing the retire rule.
---

# Page flow

The routine is written up in `growth/pageflow/README.md`. Read it before acting. Every page it builds meets the same
checklist as a hand-written one, `growth/pages/CHECKLIST.md` (records for every product, the page's products list). In short:

- **Start from the cluster's decision map**, never from a product or a situation. `growth/pageflow/maps/<cluster>.json`
  holds what buyers decide on (axes), the real breakpoints, the field (ours and rivals) and the lines: one question one
  page answers, with the honest top three and where ours place. `maps.py build <cluster>` researches it; a refresh every
  14 days picks up new reviews and releases.
- **Three page types, all drawn from lines**: numbered (a breakpoint on a number), finder (a yes/no feature few products
  have), product (a partner product with no record that places top three on a line, or a new release).
- **Every idea passes the same gates** (`propose.py`): the line is real and sourced; a product we can link (a record, a
  partner store product, or the exact item on amazon.com, Barry 12-08) is honestly top three and buyable; no page of ours covers it; search demand, then openness read from ChatGPT's own results; value orders the
  queue. A hunch is allowed but marked, and fails without demand. No quota: when nothing passes, nothing is built.
- **Traffic steers it** (`ledger.py`): visits a page by cluster and page type is the prior in each line's score, so a page
  type that reads zero in a cluster sinks there by itself. Steer on the share of new pages visited within 14 days and on
  sales, not on page count.
- **Building** reuses the research method (`tools/abpage.py` through `driver.py`): two plain ChatGPT chats per question,
  six angle agents, compose, verify, Amazon links, validation, pick check, fastloop check. The cluster's rules and the
  reason for each number come from the map, so nothing about a cluster is written in code.
- **No page cap** (Barry 11-29): a run builds every queued line, best score first, in batches of six that are each
  published before the next starts. It stops by itself when the queue is empty, research is out of usage, ChatGPT gives
  no full-model answer for a batch, `--until` passes or a push fails; unfinished lines go back to the queue.
- **Buy links open the product page, never the store's checkout** (Barry 2026-12-30): the checklist, "Links and
  disclosure". The build refuses a link or a sentence that breaks it.
- **Rival products** (a product of a brand we have no program with; Barry 12-07, cheapest-wins 12-08; details in `growth/pages/CHECKLIST.md`). Every page
  builder follows these, in this order:
  0. **Check `src/links.json` for the brand before treating a product as a rival** (Barry 12-08). A brand we
     have a program with is never a rival: its product gets a record of ours under the program and our `/go/` link,
     never Amazon, even when Amazon is cheaper (`tools/onboard.py BRAND --program P` makes its rival records ours).
     Only a product the program's store does not sell carries `"program_uncredited": "<date>: <why>"` and is
     shown as a rival. (12-08: Creality's Otter Lite and RaptorX got Amazon links though Creality is our CJ program.)
  1. **The cheapest wins.** If Amazon US sells the exact same item (model, variant, size, pack, kit; a colour
     variant counts), the rival record (or row) carries the listing's `"asin"`, confirmed by a same-item check
     (`tools/rivalamazon.py`). The row links Amazon through our Associates tag when Amazon's price today is below the
     seller's, the same, or within a small margin above it (5%; never under half: used or wrong), and
     the seller's page otherwise. The build re-decides this every day from both prices (`src/rivalrule.py`).
  2. **Else the seller's own US page**, a plain link (no `/go/`, no sponsored tag: we earn nothing) with its price and
     the date read: the record's `url`, confirmed buyable with `tools/rivalcheck.py check <slug>` (stamps `buy_ok`).
  3. **Bought another way** (`rivalcheck.py notretail <slug> --why "<how it is bought>"`): a subscription, a dealer or
     installer quote, the used market, a factory option, parts sold separately. The row stays, without a link, and the
     text says how it is bought and gives no store price it does not have; it may still be the pick.
  4. **Nobody sells it new in the US** (`rivalcheck.py nostore <slug> --why "..."`: discontinued, foreign-market only,
     gone from every store): left off the page entirely, no row, no pick, no mention. A new page never adds one; the
     build drops such rows on existing pages and the page step rewrites the text around them. It comes back if the
     weekly read finds it on sale again.
  The build refuses a rival record with none of `buy_ok`, `not_retail`, `no_store`, and a rival record, Amazon record or
  record-less row of a brand we have a program with (unless `program_uncredited`).
  In the page flow the writers get these in `tools/pageflow/driver.py` PRICE_RULES, and the links step
  (`growth/focus/open-pages/openpage.py links`) first makes a record of ours for any row of a program brand on the
  program's store (never an Amazon link), then finds and same-item-checks each rival row's Amazon listing and keeps it
  only when Amazon is the cheapest.
- **Publishing** needs `--publish` or `growth/pageflow/AUTOPUBLISH`; without it a run leaves drafts only.
- **Scheduled** as its own Claude task `dealectric-page-flow` (nightly 23:00, `--publish --model opus --until 04:15`),
  kept apart from the cart sweep and the daily update. Barry improves this workflow himself: don't change gates, scores,
  clusters or batch rules inside a page flow run; report what looks wrong as a suggestion. The exception is the learning
  loop's review (`dealectric-learning-loop`, DLC-454, Barry 12-16): it may change gates, scores and the retire rule
  from what shoppers did, logging each change in `growth/learnings/actions.jsonl`.
- **Orders from the learning loop** (Barry 12-20; README "Orders from the learning loop", `tools/pageflow/orders.py`):
  the loop decides what is built next from each week's traffic and sales and this flow is the only builder. Every run
  takes the open orders in first (`more`, `shape`, `coverage`, `cluster`, `rework`): ordered clusters are mapped that
  night with the order in the map prompt, ordered lines skip the "asked" evidence (our own sales are the evidence),
  score x3 and are picked first, and still pass every other gate. `python3.12 tools/pageflow/orders.py list` shows
  them and what became of each; a session that wants a page built adds an order or a map line, never a hand-made
  queue item.
- **Learnings** (`growth/learnings/LEARNINGS.md`, DLC-454): what our own traffic and sales have taught, refreshed by the
  weekly review. `maps.py` and the compose prompt carry it (`common.learnings_block()`); read it before choosing or
  writing a page by hand too.
- **Retiring** (`retire.py`, split 12-16): a comparison page 45+ days at zero and seen by OpenAI's crawler is held
  (cluster unmapped, cluster-wide drop, kit), reworked at the same URL when it answers a real map line or its nearest
  line has no page of ours (at most 4 a run), or retired at once (noindex page pointing to the live one) when no line
  fits or the line is answered elsewhere; still at zero 30 days after a rework: retired. Product pages are never retired
  for traffic. One comparison retired per two added. Off until `growth/pageflow/RETIRE_ON`.
- **Seasonal pages** (Barry 12-16, growth/seasonal/README.md): the store check files brands' sale events in
  `src/seasonal.json`; each run first adds event pages (`seasonpages.py`: 2+ of our brands on sale in a cluster, inside
  the 21-day lead, demand) and the retire rule ends them 7 days after the event (annual: dormant at the same URL until
  next year). Templated from the records, no model writes them.

Commands: `python3.12 tools/pageflow/run.py daily [--publish] [--model opus] [--until HH:MM] [--pages N] [--cluster <id>]` runs it all
(`--pages N` caps a run by hand; without it the whole queue is built);
`ledger.py`, `ask.py`, `maps.py`, `propose.py`, `driver.py`, `retire.py` are its steps. To add a cluster, add it to
`growth/pageflow/clusters.json`; the next run builds its map.

Honest picks stay the rule: a page leads with the product that wins the line even when it is not ours. Since 12-08
(Barry) Amazon counts as a way we link, so a line is built when any of its top three is a product we list or the exact
item on amazon.com; only a line none of whose top three can be bought through us is kept as a note.
