# Learning loop review, 2026-12-19 (data through 2026-12-17 Pacific)

Run by hand at Barry's request, three days after the 12-16 review, in the session that ran the daily update.
Pack: `pack.md` here. Windows: W = 12-11..12-17, P = 12-04..12-10, M = 11-20..12-17. W shares four days with the last
review's week, so lessons were stamped where they hold and none was promoted.

## What I saw

| | W | P | M |
|---|---|---|---|
| orders | 32 | 16 | 139 |
| commission | $645 | $531 | $4,909 |
| shoppers (visitors, scraper removed) | 254 | 258 | 1,212 |
| `/go/` clicks | 129 | 115 | 810 |

1. **Orders doubled on flat traffic, and they came from own-code brands outside power.** 24 of 32 orders were outside
   BLUETTI/ALLPOWERS: QIDI 7, GardePro 6, Birdfy 3, GL.iNet 2, and one each for EVDANCE, ESR, DDPAI, MUNBYN, EarFun and
   Bambu Lab (its first). 26 of 32 had no click of ours. North Star 1: $87.60 a day against $200 (14 days to 12-17).
2. **ChatGPT shoppers fell from 12-17, and ChatGPT's search is returning us less.** Tagged landings ran 26-40 a day
   12-12..12-16, then 13 and 5. Google, Perplexity and the bots were logged as usual, every shopper view answered 200,
   nothing of ours deployed after 12-16, and ChatGPT's live reads of our pages held (156 and 178).
   Retest on 12-19 of the 34 plain prompts that linked one of our pages 12-13..12-15 (29 asked before the run was
   stopped): gpt-6-2 linked us in 8 of 23 (35%) and left us out of its results in 8 (35%). Earlier pairs of the same
   kind, 3-10 days apart, linked us again 15 of 20 times (75%) and dropped us 2 of 20 (10%). The chance of 8 or fewer
   of 23 at the old rate is about 1 in 10,000. Result lists were longer (median 32 results against 25.5).
   For about 30 minutes (06:39-07:09 UTC) a `gpt-instant-fallback` model answered instead of gpt-6-2, in the page
   flow's chats too; it linked us in 2 of 6. All 705 earlier December chats were gpt-6-2.
   Not known: why. Season (last shipping days before Christmas) cannot explain losing places on the same prompts.
3. **December's new pages draw far less per page than November's did, from day one.** The 1,067 pages first
   published 12-07..12-16 drew 125 visitors, 18 clicks and 1 order. ChatGPT visitors per 1,000 page-days in a page's
   first week: 44.7 for the 11-15..11-30 cohort, 23.2 for 11-01..11-14, 21.6 for 12-01..12-06, 6.4 for 12-07..12-16.
   Earlier cohorts peaked in their first two weeks, so this is not pages waiting to mature. (Corrected the same day:
   this item first read the age of visited pages as "new pages need two weeks"; the cohort table shows otherwise.)
   Season, page mix (many product pages on 12-08) and line quality are not separated yet. The drop on 12-17 hit old
   pages hardest, so the stalled page flow (no run 12-15..12-18) is not its cause.
4. **The "internal" rise was a scraper.** 150 views 11-27..12-17 named our home page as referrer from browsers that
   never opened it: one page each across 148 pages, rotating networks in about 30 countries. They made W look like 364
   shoppers. With them out, W is 254 against 258.
5. **Orders per ChatGPT read differ about 50x by brand.** In 28 days QIDI had 19 orders on 19 reads of any QIDI page,
   GardePro 7 on 10, GL.iNet 4 on 12, Birdfy 5 on 20; UGREEN 1 on 129, Creality 1 on 70, Soundcore 0 on 47. But 18 of
   30 own-code brands sold nothing, so the code is necessary and not sufficient (H-7).
6. **GardePro sells what we do not list.** Its store has 68 products and 647 variants (2-packs, solar-panel and
   SD-card sets); we hold about 7 records. Every unmatched order amount fits several unlisted variants.
7. **Traced orders come through a product's own link.** 22 of the 23 orders in M that carry a click went through a
   product's `/go/` link, most with no page view (ChatGPT writes the link into the answer); 1 through a comparison page.
8. Routines: the store check runs about a day long under the Japan throttle (no "daily run" commit for 12-17 or
   12-18), which kept the page flow from starting; a page flow run did start by hand on 12-19 at 15:39 JST. Cloudflare
   mailed D1 daily-limit alerts for 12-15..12-17; no logging gap showed and `/go/` redirects do not depend on the write.

## What I changed

- **Amazon read** (`tools/amzsales.py`): Amazon redesigned Associates reporting and the old request stopped firing.
  The reader now asks the new page's by-day table for 30 days; the sales dashboard table is written through 12-17.
- **Scraper filter** (`worker/src/dash-cache.js`, Worker deployed, site checked after): internal views that claim the
  home page as referrer without a home-page view are left out of the shopper table; 150 old rows removed; 30 days of
  `trend.jsonl` rewritten. The dashboard, this loop and the page flow's ledger all read that table.
- **Page flow tiers** (`growth/pageflow/clusters.json`): keyboard proven → adjacent (111 shoppers, $22, no order
  since 11-29); bird-feeder-camera new → proven (Birdfy 5 orders in 28 days, Kiwibit approved); ev-charger adjacent →
  proven (EVDANCE's 25% exclusive code, an order a week).
- **Hypotheses:** H-1, H-2, H-3 hold and stay open. H-4 closed as confirmed (DLC-467). Opened H-5 (ChatGPT's search
  returns us less), H-6 (December's pages draw far less per page than November's), H-7 (orders per read by brand).
- **Lessons:** L-1, L-2, L-6, L-13 stamped 12-19 with this week's numbers. L-3 reworded from "every" to "almost
  every" (one Perplexity order, one untagged). L-7 carries a caveat: its ledger counted the scraper. New L-14: a
  platform that rises with no clicks and no orders is a bot until shown otherwise. L-4, L-5, L-8 to L-12: no new
  evidence, dates kept.
- **To-Dos:** DLC-467 (GardePro records), DLC-468 (D1 limit alerts), DLC-472 (who took our places in ChatGPT's
  results); evidence added to DLC-461; the board's counter said 464 while DLC-466 existed, now past 472.

No pages were built or edited: nothing in the data pointed at a page to fix, and the largest finding (item 2) needs
its cause before any copy changes.

## Left for Barry

- DLC-461 (yours): whether the page flow may use the previous day's store check during the throttle. Item 3 says the
  December pages draw little, so the pause costs little; whether more of the same lines are worth building is the open question.
- Nothing else needs a yes.

## About the loop itself

- The retest ran alongside a page flow run that started the same minute (15:39 JST); the check for a running page
  flow passed just before. The loop should re-check before each chat, or take the page flow's lock.
- A weekly retest of a fixed set of prompts that linked us would have caught item 2 on day one. Worth adding to the
  daily update as a 10-chat canary once the page flow's quota allows.
- Three days is too short a gap for a review: windows overlap and nothing can be promoted. Keep 7.
- `daily.py` should say when the Amazon table has days missing (Amazon now hides low-volume days).
