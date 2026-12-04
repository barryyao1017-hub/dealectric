# DLC-397 (D1 side) — Anker SOLIX /go/ clicks 11-22..12-03 and Rakuten sales rows (read 2026-12-04)

Source: D1 `dash_hc` (shopper /go/ clicks, bot_like=0 plus the dashboard's filters) plus 6 tagged clicks its day-level burst filter wrongly drops (see the DLC-376 reading), Anker SOLIX slugs (all on Rakuten),
Pacific days; `sales` where network = 'rakuten'.

| Day | Clicks | Distinct browsers | From |
|---|---|---|---|
| 11-22 | 3 | 1 | ChatGPT |
| 11-23 | 2 | 2 | ChatGPT |
| 11-24 | 2 | 1 | ChatGPT |
| 11-25 | 0 | | |
| 11-26 | 2 | 2 | ChatGPT |
| 11-27 | 11 | 3+ | ChatGPT |
| 11-28 | 4 | 3 | ChatGPT |
| 11-29 | 4 | 3 | ChatGPT, Perplexity |
| 11-30 | 2 | 1+ | ChatGPT |
| 12-01..12-03 | 0 | | |
| **Total** | **30** | **~17 browser-days** | |

By product (dash_hc alone, 24 clicks): C2000 Gen 2 + 400 W kit 13, F3000 + BP3000 + 400 W kit 5, S5000 + 2x400 W kit 3, S2000 + PS400 kit 1,
E10 power module 1 (plus 1 OSCAL click credited to an Anker page).

Rakuten rows in D1 `sales`: **0, ever.**

## Call

- **30 clicks from ~17 shoppers and no Rakuten sale; the clicks stopped on 12-01** because the four kits that drew them
  were retired on 12-01 (commit 79db94c4): Anker's US store returned "Not Found" for the C2000 Gen 2 + 400 W kit on
  11-30 and 12-01, and the S5000 kit stopped being sold as a kit. So some of these shoppers may have landed on a dead or
  sold-out store page, which would explain zero orders as well as chance does.
- At a ~5% link conversion, 0 from ~17 shoppers is still within chance (about a 42% probability), so D1 alone cannot
  say Rakuten tracking is broken.

## Unknowns (not D1)

- Rakuten's own click count for Anker SOLIX over the same days (publisher dashboard) and a test click to see the `u1`
  value arrive: not done here; that is the rest of DLC-397.
- When exactly each kit page started returning Not Found at Anker.
