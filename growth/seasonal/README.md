# Seasonal sales

Barry, 2026-12-16: shoppers ask assistants about sales around holidays and events ("after-Christmas power station
deals", "is BLUETTI having a Presidents' Day sale"), and our brands run them on their own stores and networks. The
store check finds them, the page flow builds pages for them, and the retire rule ends those pages after the event.
There's no new routine: each part is a step of a routine that already runs. Black Friday 2026 was the one-off version,
built by hand (`src/bfcm.json`, Barry 11-10). Its 13 pages drew about 10 shopper visits each, against a site average
under 1, and are now handled by the same retire rule.

## Data: `src/seasonal.json` (logic in `src/seasonal.py`)

- **events**: the shopping calendar. Each event has a name, the words a sale's name uses for it (`words`, a regex;
  `priority` decides ties: after-Christmas before Christmas), `recurring` (annual or once) and `cycles` (`"2026":
  {start, end}`, the usual window). Calendar dates checked on 2026-12-16 (US holidays computed; Lunar New Year
  2027 = Feb 6). Prime Day's dates are left empty until the brands publish them. `brand-sale` holds sales tied to no event
  (anniversary, flash, launch): they get sale lines, never an event page.
- **brands**: each brand's sale phases, `{id, event, cycle, name, headline, start, end, url, source, seen, first_seen}`.
  A phase's own dates win over the calendar window. A phase with no dates counts as running while it was seen in the last
  3 days. A banner that stops printing its dates keeps the ones on file until the end date passes. Phases that ended
  60+ days ago leave the file.
- **pages**: the event pages, `slug -> {event, cycle, noun, noun_plural, categories, cluster, created, gate, retired?}`.
  Black Friday 2026's pages are listed with `"legacy": "bfcm"` (rendered by the Black Friday code in `build.py`).

## Find: daily store check (`run.py seasonal`, then `seasonal-apply`; step 6b of the routine)

`tools/seasonal/harvest.py` reads three sources and writes `growth/seasonal/<day>/harvest.json`, nothing else:

| Source | How | Fields |
|---|---|---|
| CJ | link-search API (`tools/bfcm_offers.cj`) | promotion name, code, start, end |
| Awin | My Offers in a background Agent Chrome tab (`bfcm_offers.awin`) | the same |
| Brand store | the store check's Haiku readers record `store_sale` (the sale banner or sale page a US shopper sees) while reading each product, so finding sales costs no extra store visit. The newest readings of the last 3 days are used and each sale is dated by the day it was read, so a check that ends after midnight still refreshes them (12-24) | name, headline, start, end, url, announced |

A network promotion counts as a sale phase only when it has **no code** and either names an event or is a short sale
(45 days or less) with an end date. A code promotion ("Extra 10% off with XMAS10") is a code, not a sale a shopper
gets without it. Those codes are listed as NEW CODES so the agent can cart-test and onboard them (growth/codes/README.md).
Offers for other markets (EU, UK, FR, DE, CA, AU) are left out. Names are cleaned of any code (`seasonal.clean_name`):
a code appears on a page only where it passed a cart test. The agent works each CHECK flag (dates far from the event's
window, a banner with no end date, an event-like name filed as a plain brand sale), then `seasonal-apply` files the
phases.

## Build: daily rebuild and the page flow

- **Sale lines** (`build.brand_sale_line`): every comparison page, product page and brand codes page whose brands
  have a sale running (or starting within 7 days) gets one dated line under its table, naming the sale, its dates
  and the brand's sale page. It disappears by itself on the day the sale ends. A product whose record has its own live
  `deal` already says so beside its price and gets no extra line.
- **Event pages** (`tools/pageflow/seasonpages.py`, run at the start of every page-flow run): one page per event and
  cluster, when the event is within 21 days of its start (`LEAD_DAYS`; ChatGPT's stored copy needs a crawl) or running
  with 7+ days left, at least 2 of our brands in the cluster have a sale filed under it, and there is search demand for
  "<event> <noun> deals" (Google suggestions), or 3+ brands are on sale. Pages are templated from the records
  (`build.season_page`): brands on sale first, each product's best tested code and price after it, each brand's sale
  dates, codes per brand. Every figure comes from the data the daily rebuild refreshes, so a model never types one.
  The wording moves along by date (coming → on → ended). An annual event's earlier page (dormant, or a legacy Black
  Friday page) is revived at its old URL for the new cycle.

## Retire: the page flow's retire rule (`tools/pageflow/retire.py`)

An event page whose event ended more than 7 days ago (`GRACE_DAYS`) is due. An annual event's page goes **dormant**:
a noindex page at the same URL says when the event ended and when it is expected back, links to the cluster's live
page, and leaves the sitemap and every list. The page flow brings it back there next cycle. A one-off event's page is
**retired** the same way, for good. Event pages are outside the growth guard. Like the rest of the retire rule, nothing
happens until `growth/pageflow/RETIRE_ON` exists (Barry switches it on). Until then `retire.py report` shows what would
happen.

## Not built yet

- No event hub page for new events (the home page links each live event's pages instead). Black Friday's two hubs stay
  dormant until a hub is built for 2027.
- Brand-only sales (`brand-sale`) never get an event page, only sale lines.
