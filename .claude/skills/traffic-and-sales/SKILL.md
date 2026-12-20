---
name: traffic-and-sales
description: How to read Dealectric's shopper traffic and sales from every platform and network (D1 page views, /go/ clicks, landings, network sales, Amazon, MCP calls, feedback, ChatGPT's page reads), keep our own traffic out, match a sale to its product and page, and cut the numbers by platform, page, cluster, page type, brand and product. Use when asked how traffic or sales are doing, what sold or why, which pages, products, clusters or platforms work, before judging a page or a page type by its results, when reading or changing the daily update or the learning loop (tools/learnloop, growth/learnings), or before building a new report on traffic or sales.
---

# Traffic and sales

Most questions are already answered by the learning loop's files: read them before querying anything.

- **Today and the last days:** `growth/learnings/daily/<day>.md` (the daily update) and `growth/learnings/trend.jsonl`
  (one line per Pacific day, by platform, page, cluster, brand and product: visitors, views, clicks, sales,
  `commission_c` in cents; the day's sales with how each was matched). `python3.12 tools/learnloop/record.py` refreshes
  the last 7 days.
- **Windows and comparisons:** `python3.12 tools/learnloop/pack.py` (7 days, the 7 before, 28 days; every sale of 28
  days; new pages; the ledger by cluster and page type; what changed) → `growth/learnings/reviews/<day>/pack.md`.
- **What we have learned:** `growth/learnings/LEARNINGS.md` (lessons in force), `watch.json` (hypotheses collecting
  evidence), `actions.jsonl` (what the loop changed and what it expected).
- **What to build next** (since 12-20): `python3.12 tools/learnloop/leads.py` → `reviews/<day>/leads.md` (every sale
  and every drawing page as a lead, with the shape that worked), `demand.py demand|rivals` (what we lack), and
  `growth/pageflow/orders.json` (the orders the review gave the page flow, and what became of each).
- **Are we still in ChatGPT's search results:** `growth/learnings/canary/trend.jsonl` (the daily citation canary,
  `citecanary.py`; presence only, the app measures links).
- Code: `tools/learnloop/data.py` (every reader), `attribute.py` (sale → product), `record.py`, `daily.py`, `pack.py`,
  `leads.py`, `demand.py`, `citecanary.py`.

## Sources, and what each cannot see

| Source | Holds | Blind to |
|---|---|---|
| D1 `dash_hv` (cache of `pageviews`, bot_like = 0) | page views with `platform` (chatgpt, google, perplexity, bing, meta, internal...) and `visitor` (one browser, one Pacific day) | shoppers who never open our page (code typed from a ChatGPT answer) |
| D1 `dash_hc` (cache of `clicks`) | `/go/` clicks a person made, with page, platform, brand | orders; Amazon links (they skip `/go/`, Amazon policy) |
| D1 `landings` | page opens tagged `utm_source` (ChatGPT tags every link) | untagged visits |
| D1 `sales` | network orders: Awin (callback), CJ, Rakuten, impact.com; `sub_id` = `<slug>.<click_id>` when our link carried it; `voucher` | the product, when there is no sub-ID; Awin's click time (empty since 11-12) |
| D1 `amazon_daily` | Amazon Associates totals per day (`tools/amzsales.py --store`, run by the daily update) | products, pages, which tracking ID |
| D1 `mcp_calls`, `feedback` | agents calling the Dealectric connector; notes left on `/feedback` | |
| `growth/focus/crawls/chatgpt-reads.jsonl` | OpenAI's fetches of our pages (`tools/chatgptreads.py`) kept past Cloudflare's 8 days | whether a person saw the answer |
| Cloudflare (`tools/cf.py`, `tools/fetchwho.py`) | all requests, AI crawlers, verified assistant fetches | |
| Network dashboards | pending / locked / paid status, payouts | (read through the inbox routine or by hand) |

D1 is on the free tier: query the cached `dash_hv` / `dash_hc` tables and bounded date ranges, never full scans in a
loop (11-28 hit the daily read limit).

## Ours vs outside

Only outside shoppers count. Already removed: `bot_like` 1 (bots, scanners, link checkers, Google's networks) and 2
(Barry's own browsers, the `/self-exclude` cookie); `dash_hc` also drops our probes (`dlc_check`, `test-probe`,
`claude-check`), headless and stale user agents, and any browser opening 5+ offers in a day. Our own assistant chats are
in `growth/evals/footprint.jsonl`; `tools/fetchwho.py` splits assistant fetches into ours, outside and ambiguous. Every
row in D1 `sales` is an outside shopper's order.

## Matching a sale to a product (attribute.py)

`subid` (our link) > `price` (code-only order; the amount matches one product at that week's price, with or without the
brand's codes) > `price~` (within 1.5%) > `price+click` (same-priced products; the one clicked through us in the 14
days before) > `price?` (several fit, candidates listed) > `brand`. Code-only orders are most orders (ChatGPT shows our
code, the shopper types it), so page visits and clicks see only a fraction of what pages earn; judge a page by the
sales of the products and codes it carries, not by its clicks alone.

## Standard cuts

Platform; page (link it: `[slug](https://dealectric.com/<slug>)`); cluster and page type (`tools/pageflow/ledger.py`,
from `growth/pageflow/clusters.json` and the records' `ptype`); brand; product; code. Compare a window with the one
before and with the 28-day level, not with a single day: ~50 shoppers and ~5 orders a day is too few for one day to
mean anything. Seasonality is large (LEARNINGS.md L-13): compare against the site's own baseline, and against last year
when there is one.
