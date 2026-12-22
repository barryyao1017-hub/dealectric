# 100-page guide test (Barry, 2026-12-22)

**Question.** Does a researched guide of 1,000+ original words get a product page re-read by OpenAI's crawler
(OAI-SearchBot)? The first test (DLC-475, 8 selling pages, 12-20) is too small, and a 12-22 check found 12 selling
product pages re-read 5-11 times a month at any length (QIDI Plus4: ~214 words), which points at ChatGPT demand rather
than text. Barry: test on 100 product pages that have never sold, so no page that works is touched.

**Pages.** `pairs.json`, fixed before any guide was written. From the product pages that are live, in stock, never
matched to a sale (sure or candidate) through 12-18, not a kit or bundle, first crawled before 11-22 and read by
OAI-SearchBot on at most one day in the last 30: 50 pairs, each within one category, same program type (Amazon or
network), ChatGPT-User opens within 2, closest page length; one pair per category. In each pair a coin flip
(`random.Random(20261222)`) picked the page that gets a guide; the other stays as it is.

Balance at assignment: median page words 502 guided / 522 unguided; ChatGPT-User opens in 30 days 22 / 24; 6 Amazon
pages in each arm; pages read by OAI-SearchBot on 2+ days ever 1 / 2.

**Treatment.** The same guide as DLC-475 (`../README.md`): research on the worker, draft on the worker, every sentence
fact-checked against opened sources, fixes applied, inserted into the record. No IndexNow push and no new internal
links, so both arms get the same crawl signals; guides name rivals in text only.

**Reading.** 14 and 28 days after the guides go live: OAI-SearchBot re-reads per page from
`growth/focus/crawls/fetches.jsonl` (refresh with storedcopy's refresh_crawls), guided vs unguided, pair by pair.
Success: guided pages re-read clearly more often than their unguided pair (at least 60% of guided re-read and a
difference that a paired sign test over 50 pairs calls real, p < 0.05). If not, text length is not what drives
re-reads and guides should not be extended to selling pages for that reason.

**Made 2026-12-22** (files per guided page in `<slug>/`): research, draft, fact-check of all 50 and fixes on Codex Sol
6.2 (`research.json`, `guide.json`, `verify.json`, `final.json`); sources Sol could not open were fetched in the Agent
Chrome and re-judged. Barry's model call: Codex for everything, Claude Opus 5.6 only if Codex ran out (it did not; no
Claude job ran). Sol's check found 459 problems (about 9 a guide; 26 cuts). Codex Astra 6.3 then re-checked 10 random
finished guides (`check10.json`): 5 substantive problems in about 670 sentences (1 wrong, 2 unsupported, 2
misattributed) plus 15 wording nits; Sol applied them (`final-before-astra.json` keeps the earlier text). By that rate
the 40 unchecked guides may hold about 20 substantive slips; the store check's page step rereads guide text like any
prose. Guides run 1,180-1,480 words with 18-40 sources each. Only the 50 guided pages changed in the build (their
sitemap lastmod moved, as any page edit moves it; the daily store check moves both arms' lastmod routinely).

## Wave 2 (Barry 12-22: "expand it to 100", i.e. 100 guided pages)

`pairs-wave2.json`, fixed before any wave-2 guide was written: 50 more pairs drawn the same way from the 243 pages left
after wave 1 (up to 3 pairs per category, round-robin), coin flip `random.Random(20261223)`. Balance: median page
words 517 guided / 502 unguided; ChatGPT-User opens in 30 days 33 / 31; 6 Amazon pairs. Same models and steps as wave 1;
Astra re-checks 10 random wave-2 guides. Wave 2 is read 14 and 28 days after it goes live and pooled with wave 1 by
pair (100 pairs in all).

**Wave 2 made 2026-12-22**, all on Codex (no Claude job): guides 1,161-1,432 words. Sol's check found 492 problems;
Astra's re-check of 10 found 6 substantive slips (3 unsupported, 3 misattributed, none wrong) plus wording nits,
all applied. Only the 50 wave-2 guided pages changed in the build; no unguided page of either wave changed.
