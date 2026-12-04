# DLC-333 — Did ChatGPT visits to US power/solar pages come back after 11-23? (read 2026-12-04)

Sources: D1 `dash_hv` (shopper page views, bot_like=0, platform `chatgpt`); shopper /go/ clicks from `dash_hc` **plus
319 tagged shopper clicks the dashboard's day-level burst filter drops** (see "Click counts" below and the DLC-376
reading); `sales` (Awin dated by alert time, CJ by event date, Pacific days, reversals netted). Visitors = distinct
(day, user agent, country, ASN), summed over days. "Power" = page whose lead product is a solar kit, power station,
panel, expansion battery or inverter, or whose slug names solar/generator/power-station/BLUETTI/ALLPOWERS/EcoFlow/
Jackery/Anker SOLIX/kWh. It reproduces the row's 11-16..20 visitor figures within ±3 a day (US power 20, 25, 23, 14, 4
here vs 23, 25, 25, 15, 4).

## Weekly

| Week (PT) | ChatGPT visitors | US power | US other | non-US | B+A /go/ clicks | of which ALLPOWERS | BLUETTI sales (by link) | ALLPOWERS sales | All sales |
|---|---|---|---|---|---|---|---|---|---|
| 11-12..18 | 213 | 111 | 61 | 50 | 263 | 178 | 18 (1) | 7 | 26 |
| 11-19..25 | 186 | 55 | 57 | 76 | 151 | 88 | 18 (1) | 6 | 26 |
| 11-26..12-02 | 280 | 77 | 117 | 96 | 128 | 69 | 44 (1) | 7 | 69 |
| 12-03 | 22 | 3 | 12 | 8 | 8 | 3 | 1 | 0 | 2 |

## Daily (11-16..12-03)

| Day | GPT visitors | US power | US other | non-US | /go/ all | B+A /go/ | ALLPOWERS /go/ | Sales all | BLUETTI | ALLPOWERS |
|---|---|---|---|---|---|---|---|---|---|---|
| 11-16 | 35 | 20 | 8 | 9 | 37 | 36 | 22 | 4 | 4 | 0 |
| 11-17 | 36 | 25 | 8 | 4 | 43 | 37 | 23 | 4 | 4 | 0 |
| 11-18 | 40 | 23 | 11 | 8 | 45 | 44 | 25 | 8 | 4 | 4 |
| 11-19 | 29 | 14 | 7 | 8 | 33 | 32 | 24 | 8 | 6 | 2 |
| 11-20 | 18 | 4 | 5 | 9 | 20 | 10 | 6 | 3 | 1 | 2 |
| 11-21 | 27 | 9 | 8 | 10 | 47 | 42 | 28 | 6 | 4 | 1 |
| 11-22 | 27 | 7 | 9 | 12 | 33 | 17 | 10 | 2 | 0 | 1 |
| 11-23 | 32 | 7 | 11 | 14 | 26 | 18 | 9 | 2 | 2 | 0 |
| 11-24 | 24 | 8 | 9 | 8 | 31 | 21 | 7 | 2 | 2 | 0 |
| 11-25 | 29 | 6 | 8 | 15 | 17 | 11 | 4 | 3 | 3 | 0 |
| 11-26 | 36 | 8 | 16 | 13 | 38 | 9 | 6 | 3 | 2 | 0 |
| 11-27 (BF) | 53 | 17 | 29 | 10 | 76 | 26 | 19 | 21 | 12 | 4 (net of one reversal) |
| 11-28 | 25 | 7 | 7 | 11 | 32 | 16 | 2 | 5 | 2 | 1 |
| 11-29 | 47 | 8 | 22 | 19 | 50 | 12 | 6 | 8 | 4 | 1 |
| 11-30 (CM) | 66 | 25 | 29 | 15 | 97 | 58 | 33 | 27 | 22 | 1 |
| 12-01 | 30 | 8 | 8 | 15 | 34 | 5 | 2 | 2 | 0 | 0 |
| 12-02 | 23 | 4 | 6 | 13 | 39 | 2 | 1 | 3 | 2 | 0 |
| 12-03 | 22 | 3 | 12 | 8 | 14 | 8 | 3 | 2 | 1 | 0 |

## Where the US power visits went (distinct visitors per week)

| Page | 11-12..18 | 11-19..25 | 11-26..12-02 |
|---|---|---|---|
| [best-2000wh-solar-generator-kit-with-panels](https://dealectric.com/best-2000wh-solar-generator-kit-with-panels) | 34 | 3 | 4 |
| [black-friday-power-station-deals](https://dealectric.com/black-friday-power-station-deals) | 16 | 7 | 16 |
| [solar-generator-with-panels-included](https://dealectric.com/solar-generator-with-panels-included) | 8 | 1 | 4 |
| [best-solar-generator-kit-under-500](https://dealectric.com/best-solar-generator-kit-under-500) | 8 | 2 | 2 |
| [anker-solix-c2000-gen-2-400w-solar-kit](https://dealectric.com/anker-solix-c2000-gen-2-400w-solar-kit) (retired 12-01) | 0 | 4 | 9 |

## Call

- **No, US power/solar visits did not come back.** US power visitors were 3-9 a day on every day 11-20..12-03 except
  Black Friday (17) and Cyber Monday (25), against 20-25 on 11-16..18. Almost all of the loss is one page: the
  2000 Wh kit page went from 34 visitors a week to 3-4 and stayed there after the 11-21 price refresh.
- Total ChatGPT visitors recovered and rose (280 in the BF/CM week), but the gain is US non-power and non-US pages
  (BF hubs, 3D printers, the 11-21 clusters), which carry few B+A clicks.
- BLUETTI + ALLPOWERS buy clicks fell by half (263 -> 151 -> 128 a week, with Cyber Monday alone 58) and in December
  are 2-8 a day. ChatGPT hands out the ALLPOWERS kit links far less (178 -> 88 -> 69).
- Sales did not follow: BLUETTI 18 -> 18 -> 44 and ALLPOWERS 7 -> 6 -> 7 a week, nearly all by code with no click
  (BLUETTI by link: 1 a week). The click drop does not show in sales, and sales are no evidence the page came back.

## Click counts: a correction that applies to every dashboard click figure

The dashboard's `hc` definition (and so `dash_hc`) drops every click from a browser that opened 5+ different offers in a
Pacific day, keyed on user agent + country only. iPhone Safari's frozen agent string (iOS 18_7, Version 27.2) and
Android's reduced agent ("Linux; Android 10; K") are shared by thousands of US shoppers, so on a busy day they pool into
one "browser" and all are dropped. Since 11-01 that removed 335 of 967 tagged shopper clicks; 319 of them stay under 5
offers once the network (ASN) is added to the key, as the Worker's own 60-second burst rule does. Those 319 are added
back here. Using `dash_hc` alone, the B+A weekly clicks read 149, 99, 50, 5: the same direction, a steeper fall.

## Confounds and unknowns

- Black Friday / Cyber Monday (11-27..11-30) inflate week 3; 12-01..03 are back to 22-30 visitors a day.
- gpt-6-2 (~11-26) and the 12-03/04 page edits (DLC-408, 416, 418) are inside or after the window.
- Not read: whether the 2000 Wh page is still retrieved and cited in plain chats today (11-20: yes), or its last
  OAI-SearchBot fetch. One plain-chat check of that page is the cheapest next step.
- Code-credited sales cannot be tied to a page.
