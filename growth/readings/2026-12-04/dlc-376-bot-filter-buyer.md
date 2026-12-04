# DLC-376 — Why the Gmail-referred Mole click was stored as a bot, and how many buyers the filters hide (read 2026-12-04)

## The click

D1 `clicks` id 18430, 2026-11-27T17:29:26Z, `/go/3dmakerpro-mole-3d-scanner`, click d94ce3da09: referrer
`https://mail.google.com/`, `utm_source=chatgpt.com`, Windows Chrome 157 with Sec-CH-UA sent, US, ASN 11426 (Charter),
stored `bot_like = 1`. A 3DMakerpro order (Awin) followed on sub-ID `3dmakerpro-mole-3d-scanner.d94ce3da09`.

## The rule that fired

`worker/src/index.js`, click insert (around line 337): `bot_like = 1` when
`botLike(...) || forgedChrome(...) || SEARCH_REFERRER.test(referer)`. Checked one by one against this row:

- `looksLikeBot(ua)`: no (ordinary Chrome agent). `SCANNER_ASNS` / `HOSTING_ASNS`: 11426 is in neither.
  `FORGED_REFERRER` (path-less referrer): no, it has the trailing slash. `forgedChrome`: no, `ch_ua` was sent.
- Burst (`flagBurst`, 5+ offers in 60 s) runs after the insert and only touches rows still at 0, so it is not what set this one.
- **`SEARCH_REFERRER = /^https?:\/\/([a-z0-9-]+\.)*(google|bing|duckduckgo|yahoo|yandex|baidu)\.[a-z.]+\/?$/i`: yes.**
  Its `([a-z0-9-]+\.)*` accepts any subdomain, so `https://mail.google.com/` reads as a search-results referrer. Gmail
  sends exactly that origin-only referrer, so every click on a /go/ link a shopper emailed to themselves (here, a
  ChatGPT answer forwarded or saved to Gmail) is stored as a bot. Same for mail.yahoo.com and news.google.com.

Proposed minimal fix (not applied): limit the rule to the search hosts.

    const SEARCH_REFERRER = /^https?:\/\/(www\.|search\.)?(google|bing|duckduckgo|yahoo|yandex|baidu)\.[a-z.]+\/?$/i;

Checked in node: still matches www.google.com, www.google.co.uk, www.bing.com, duckduckgo.com, search.yahoo.com; no
longer matches mail.google.com, mail.yahoo.com, news.google.com. Then re-judge the stored row
(`UPDATE clicks SET bot_like = 0 WHERE click_id = 'd94ce3da09'`) and any other `bot_like = 1` click whose referrer is a
mail host, and rebuild `dash_hc` for those days.

## How many bot-flagged clicks have a sale

All 29 distinct sale sub-IDs in D1 `sales` (every link sale since 10-29) matched a click: 28 stored `bot_like = 0`,
**1 stored `bot_like = 1` (this one)**, none 3. (`bot_like = 4` exists only in `pageviews`.) So the Worker's bot flag
has hidden exactly one buyer.

## The bigger leak: the dashboard's shopper-click filter

The dashboard's `hc` definition (`worker/src/dash-cache.js`, and the same SQL in the dashboard queries) drops every click
from a "browser" that opened 5+ different offers in a Pacific day, keyed by **user agent + country only**. iPhone
Safari's frozen agent string (iOS 18_7, Version 27.2) and Android's reduced agent ("Linux; Android 10; K") are shared
by thousands of shoppers, so on busy days unrelated people pool into one key and all their clicks are dropped.

- Since 11-01: 335 of 967 tagged `bot_like = 0` shopper clicks are missing from `dash_hc` because of it (317 of them
  ChatGPT-tagged); 319 of the 335 stay under 5 offers once the network (ASN) is added to the key. Worst days: 11-30
  (70 dropped), 11-15 (43), 11-27 (33).
- Of the 29 link-sale clicks, **11 are not in `dash_hc`**: 9 dropped by this day-burst pooling (8 ChatGPT-tagged, 1 a
  hop from our own Mole page), 1 by the Worker's `SEARCH_REFERRER` (above), 1 (Creality, 12-03 21:07 PT) an untagged
  click with no referrer, which the `hc` rule treats as a crawler. So the dashboard's click counts, clicks-per-visitor
  and click-to-sale ratios are understated by about a third, and more on busy days.

Proposed minimal fix (not applied): add `IFNULL(asn, 0)` to the `burst` CTE's key and its join in `REFRESH_HC`
(and the dashboard's copies), matching the Worker's own 60-second rule, then rebuild `dash_hc` from 10-27 as
worker/README.md describes. One real buyer (sub-ID on the S2000 Pro + SF200 kit, 11-19) opened 6 different offers on
one network that day, so even an ASN-keyed day rule drops the odd heavy researcher; a higher threshold (8+) or the
Worker's 60-second window would avoid that.

## Unknowns

- How many clicks before 11-01 the same rules hid (not read, to keep D1 reads small).
- Whether any Gmail-referred clicks without a sale exist (not counted; a referrer LIKE scan of all clicks was avoided).
