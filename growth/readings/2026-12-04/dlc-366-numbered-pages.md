# DLC-366 — The 23 numbered pages of 11-26/27: visits, /go/ and Amazon clicks (read 2026-12-04)

Sources: D1 `dash_hv` (ChatGPT shopper visitors), `dash_hc` (shopper /go/ clicks), `amazon_daily`. Pages: the 13
numbered pages of 11-26 and the 10 power-station pages of 11-27 (gap records with run `numbered-1126`). Window
11-26..12-03: 8 days for the first batch, 7 for the second.

| Group | Pages | ChatGPT visitors | Per page | Pages visited | /go/ clicks |
|---|---|---|---|---|---|
| New, 11-26 (power banks, dash cams, extenders, keyboards) | 13 | 6 | 0.46 | 5 | 3 |
| New, 11-27 power stations | 10 | 2 | 0.20 | 2 | 0 |
| Older numbered pages, non-power, same 8 days | 94 | 54 | 0.57 | 35 | 6 |
| Older numbered power-station + kit pages, same 8 days | 31 | 23 | 0.74 | 10 | 0 |
| (of which power-station pages only) | 9 | 8 | 0.89 | | |

Visited new pages: [best-65-percent-low-profile-mechanical-keyboard](https://dealectric.com/best-65-percent-low-profile-mechanical-keyboard) 2,
[best-power-station-under-300](https://dealectric.com/best-power-station-under-300) 2, and 1 each on
[best-10000mah-power-bank-with-built-in-cable](https://dealectric.com/best-10000mah-power-bank-with-built-in-cable),
[best-40000mah-power-bank-for-laptop](https://dealectric.com/best-40000mah-power-bank-for-laptop) (1 click, AOHi),
[best-3-channel-dash-cam-under-100](https://dealectric.com/best-3-channel-dash-cam-under-100),
[lightest-laptop-screen-extender-under-2-lb](https://dealectric.com/lightest-laptop-screen-extender-under-2-lb) (2 clicks, Duex Plus DS),
[best-tmr-keyboard-under-100](https://dealectric.com/best-tmr-keyboard-under-100),
[best-power-station-under-200](https://dealectric.com/best-power-station-under-200),
[best-1000wh-power-station-under-400](https://dealectric.com/best-1000wh-power-station-under-400). 16 of 23 had no
ChatGPT visitor; none of the 23 has a link sale.

## Call

- **Below baseline, clearly for power stations.** The 1.88 and 3.25 baselines are lifetime visits per page since
  10-28, so the fair comparison is the older numbered pages over the same 8 days: 0.57 (non-power) and 0.89
  (power-station) per page. The new pages draw 0.46 and 0.20. The 11-26 batch is near its siblings; the 11-27
  power-station batch is well under (2 visitors on 10 pages, no click), despite opening the week of Cyber Monday.
- No sign yet that numbered power-station pages repeat the 3.25 of the older ones. Hold further power-station numbered
  pages until these show visits.

## Confounds and unknowns

- One week is short; the older pages' baselines took weeks to accumulate. Several picks changed or expired inside the
  window (Nature's Generator L6000 deal to 11-29, BLUETTI/EcoFlow sales to 11-30, Anker S2000 deal to 12-01), and many
  power-station pages were edited 12-03/04 (DLC-408/416).
- Not checked: whether OAI-SearchBot has fetched each page (storedcopy) and the plain gpt-6-2 chat per page query. A page
  absent from OpenAI's stored copy would explain zero visits, so that is the next check before judging the page type.
- **Amazon clicks per page cannot be read.** Amazon links are plain tagged links (no /go/), and Associates Central gives
  one total per day for every tracking ID. Site-wide Amazon clicks 11-26..12-02: 8, 15, 6, 14, 19, 13, 114 (the 114 on
  12-02 is an outlier with no explanation in D1; possibly test-tag or our own traffic, not verified).
