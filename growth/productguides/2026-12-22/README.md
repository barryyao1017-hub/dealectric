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
