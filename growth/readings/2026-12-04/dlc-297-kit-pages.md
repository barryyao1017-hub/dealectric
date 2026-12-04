# DLC-297 — The 52 kit pages of 11-17 and the 13 kit comparison pages, in the logs (read 2026-12-04)

Window: 11-17 (build) to 12-03, Pacific days. Sources: D1 `dash_hv` (ChatGPT shopper visitors per page), `dash_hc`
(shopper /go/ clicks; a click is credited to the page it was made from, or to the product itself when ChatGPT handed the
/go/ link out in its answer), `sales` with a sub-ID (link sales; code-credited sales carry no page and are left out).
Groups: 12 ALLPOWERS kits (`allpowers_kits_1117.py`), 40 BLUETTI kits (commit 23afb3e3), the 13 `kits-1117` comparison
pages, and the 20 solar-kit records that existed on 11-16 (the row says 19; the 11-16 `products.py` has 20 unretired).

Click counts here are `dash_hc` plus the tagged shopper clicks its day-level burst filter wrongly drops (shared iPhone/Android agent strings pooled across shoppers; 319 clicks since 11-01, explained in dlc-333 and dlc-376 readings).

## By group, 11-17..12-03

| Group | Pages | ChatGPT visitors | Pages with any visit | /go/ clicks (all ChatGPT) | Link sales |
|---|---|---|---|---|---|
| New ALLPOWERS kits | 12 | 5 | 4 | 30 | 2 (S2000 Pro + SF200 $663, plus a $183 order on the same sub-ID) |
| New BLUETTI kits | 40 | 8 | 6 | 94 | 2 (Elite 100 mini + 100 W $504 on 11-19; Elite 300 + 2x200 W $664 on 11-30) |
| Older kits (20) | 20 | 9 | 5 | 137 | 2 (R2500 V2 + SP037 $1,964 and $913, both 11-18) |
| Kit comparison pages | 13 | 27 | 8 | 1 | 0 |
| [best-solar-generator-kit-under-500](https://dealectric.com/best-solar-generator-kit-under-500) (reference) | 1 | 5 | 1 | 0 | 0 |
| [best-2000wh-solar-generator-kit-with-panels](https://dealectric.com/best-2000wh-solar-generator-kit-with-panels) | 1 | 17 | 1 | 1 | 0 |
| [solar-generator-with-panels-included](https://dealectric.com/solar-generator-with-panels-included) | 1 | 10 | 1 | 2 | 0 |

New kits drawing clicks (per-page counts from dash_hc alone, so lower than the group totals above): [bluetti-elite-100-mini-100w-solar-kit](https://dealectric.com/bluetti-elite-100-mini-100w-solar-kit) 17,
[bluetti-elite-100-v2-200w-solar-kit](https://dealectric.com/bluetti-elite-100-v2-200w-solar-kit) 14,
[bluetti-elite-300-2x200w-solar-kit](https://dealectric.com/bluetti-elite-300-2x200w-solar-kit) 9,
[bluetti-elite-100-mini-200w-solar-kit](https://dealectric.com/bluetti-elite-100-mini-200w-solar-kit) 8,
[bluetti-elite-100-v2-100w-solar-kit](https://dealectric.com/bluetti-elite-100-v2-100w-solar-kit) 6,
[allpowers-s2000-pro-sf200-solar-kit](https://dealectric.com/allpowers-s2000-pro-sf200-solar-kit) 5. 34 of the 52 drew
no click and no visit. Nearly every kit click is ChatGPT handing the /go/ link out in its answer (kit pages get almost no
visits), and they stop in December: new kits' clicks were 66 (11-17..23), 55 (11-24..30), 3 (12-01..03); older kits 75, 57, 5.

Comparison pages: [best-1000wh-solar-generator-kit-with-solar-panels](https://dealectric.com/best-1000wh-solar-generator-kit-with-solar-panels) 8 visitors,
[best-solar-generator-kit-under-700](https://dealectric.com/best-solar-generator-kit-under-700) 5 (the only click),
[best-solar-generator-kit-under-2000](https://dealectric.com/best-solar-generator-kit-under-2000) 4,
[best-2000-watt-solar-generator-with-solar-panels-included](https://dealectric.com/best-2000-watt-solar-generator-with-solar-panels-included) 4,
[best-solar-generator-kit-under-1500](https://dealectric.com/best-solar-generator-kit-under-1500) 3, three pages 1 each, five pages 0.

## Call

- **The 40 BLUETTI kits earn clicks; the 12 ALLPOWERS kits barely, and the 13 comparison pages not at all.** The new
  BLUETTI kits drew 94 ChatGPT buy clicks in 17 days against 137 for the 20 older kits (2.4 vs 6.9 per page),
  concentrated in five Elite 100 mini / Elite 100 V2 / Elite 300 kits, with 2 link sales. ALLPOWERS kits: 30 clicks,
  2 sales on one page.
- The comparison pages reach visits (27 across 13 pages, 2.1 per page) but not clicks (1). The under-500 page's 27 visits
  and 15 clicks in its first two weeks is far ahead: none of the 13 behaves like it. under-500 itself drew 5 visits and
  0 clicks in this window, so the reference page has also faded.
- Since 12-01 kit clicks are near zero across all groups (see DLC-333): whatever ChatGPT was doing with kit /go/ links
  stopped around the end of November.

## Confounds and unknowns

- Black Friday / Cyber Monday sit in the middle of the window, and BLUETTI sales are almost all code-credited with no
  click, so kit pages' share of BLUETTI's 80 sales since 11-17 cannot be read.
- Many BLUETTI kits are pre-orders (32 of 40 at build; Apex 300 family sold out 11-21), which caps clicks on those pages.
- Not done here: the in-chat half of the reading (12 questions x 2 plain chats, retrieval and citation) and the sweep
  run-time check; the daily store check has replaced the sweep since 11-30, so the second is moot.
- gpt-6-2 (~11-26) and the 12-03/04 page edits are inside or after the window.
