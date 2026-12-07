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
- **Every idea passes the same gates** (`propose.py`): the line is real and sourced; one of ours is honestly top three and
  buyable; no page of ours covers it; search demand, then openness read from ChatGPT's own results; value orders the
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
- **Rival products** (Barry 12-07, same rule as `growth/pages/CHECKLIST.md`): a rival worth showing links the exact same
  item on Amazon US through our Associates tag (record `"asin"`, checked to be the same item) first; else the seller's own
  US page, a plain link with its dated price (record `url`, `tools/rivalcheck.py check`); a product nobody sells new in the
  US (`no_store`) is not on the page at all: no row, no pick. The build drops no_store rows and the page step rewrites
  the text around them; a new page never adds one. A `not_retail` rival (a subscription, a dealer quote, used, a
  factory option, separate parts) keeps an unlinked row and the text says how it is bought.
- **Publishing** needs `--publish` or `growth/pageflow/AUTOPUBLISH`; without it a run leaves drafts only.
- **Scheduled** as its own Claude task `dealectric-page-flow` (nightly 23:00, `--publish --model opus --until 04:15`),
  kept apart from the cart sweep and the daily update. Barry improves this workflow himself: don't change gates, scores,
  clusters or batch rules inside a scheduled run; report what looks wrong as a suggestion.
- **Retiring** (`retire.py`): 45+ days at zero and seen by OpenAI's crawler -> one rework -> 30 more days at zero -> a
  noindex page pointing to the nearest live page; at most one retired per two added; off until `growth/pageflow/RETIRE_ON`.

Commands: `python3.12 tools/pageflow/run.py daily [--publish] [--model opus] [--until HH:MM] [--pages N] [--cluster <id>]` runs it all
(`--pages N` caps a run by hand; without it the whole queue is built);
`ledger.py`, `ask.py`, `maps.py`, `propose.py`, `driver.py`, `retire.py` are its steps. To add a cluster, add it to
`growth/pageflow/clusters.json`; the next run builds its map.

Honest picks stay the rule: a page leads with the product that wins the line even when it is not ours, and a line where
none of ours is in the top three is not built (it is kept in the map as a note on which product or partner we lack).
