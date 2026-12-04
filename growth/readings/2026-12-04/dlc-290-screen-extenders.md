# DLC-290 — Laptop screen extender cluster, 11-19..12-02 vs the 11-11..17 baseline (read 2026-12-04)

Same three queries as the baseline (growth/focus/monitors/README.md: raw D1 `clicks` / `landings` / `sales`, bot_like=0,
UTC days), cross-checked against `dash_hc` / `dash_hv` (the dashboard's stricter shopper filters). The cluster now
includes the 11-21 extender pages of run clusters-1121 (DLC-348); the landings query's `%extender%` pattern picks them up.

Click counts here are `dash_hc` plus the tagged shopper clicks its day-level burst filter wrongly drops (shared iPhone/Android agent strings pooled across shoppers; 319 clicks since 11-01, explained in dlc-333 and dlc-376 readings).

| Week (UTC) | ChatGPT /go/ clicks (raw query) | distinct clickers (dash_hc) | ChatGPT landings on cluster pages | ChatGPT visitors (dash_hv) | Sales |
|---|---|---|---|---|---|
| Baseline 11-11..17 | 7 (all Duex Float 2 Pro) | 4 | 10 | 9 | 1 (Duex Float 2 Pro, $336.98, 11-15) |
| 11-19..25 | 9 (Trio 3 Pro 2, FOPO S1 2, S11, S7, Float, Max DS, Plus DS 1 each) | 9 | 25 | 21 | 0 |
| 11-26..12-02 | 21 (FOPO S7 16, S11 3, S1 1, Trio 3 Pro 1) | 15 | 27 | 18 | 0 |

Notes on the clicks: 5 of the FOPO S7 clicks are one iPhone within 25 s on 12-01 (one shopper); S7 drew ~9 distinct
browsers, nearly all ChatGPT answer links straight to /go/. Perplexity also handed out FOPO links in week 2 (10 clicks,
but 7 of them one browser on the S11). Pages landed on are spread thin: 2-4 landings each on
[best-laptop-screen-extender](https://dealectric.com/best-laptop-screen-extender),
[best-portable-monitor-above-laptop-screen](https://dealectric.com/best-portable-monitor-above-laptop-screen),
[best-triple-laptop-screen-extender](https://dealectric.com/best-triple-laptop-screen-extender),
[best-triple-screen-laptop-extender-for-macbook-air](https://dealectric.com/best-triple-screen-laptop-extender-for-macbook-air),
[best-laptop-screen-extender-without-drivers](https://dealectric.com/best-laptop-screen-extender-without-drivers) and the
under-$400 / under-$600 triple pages.

## Call

- **Traffic grew, sales did not.** Landings roughly 2.5x the baseline week (25, 27 vs 10) and clicks 1.3x then 3x
  (9, 21 vs 7; distinct clickers 9, 15 vs 4), but zero Mobile Pixels or FOPO sales in 14 days, against 1 in the
  baseline week. With ~24 distinct clickers and a ~5% link conversion seen elsewhere, 0-2 sales is the expected range,
  so this is not yet evidence that the cluster fails, only that it has not paid.
- Clicks moved from Mobile Pixels (Duex Float 2 Pro) to FOPO, mostly the S7 (a ~$180 product with code), which lowers
  the ticket per sale.

## Confounds and unknowns

- Black Friday / Cyber Monday (week 2) and the gpt-6-2 change (~11-26) are inside the window; no BF-specific
  extender deal page exists, so BF probably adds little here, but it cannot be separated.
- FOPO is on Awin (mid 42800 in src/links.json), whose sale callback writes every commission to D1; D1 has no FOPO row,
  so there is no FOPO sale, by link or by code. Mobile Pixels is on CJ (synced by the cron): no sale since 11-15.
- Not done: the in-chat half (ChatGPT rank and citation of the six pages on the harvest questions).
