# DLC-162 — Page scoreboard, week to 12-04, vs the 11-18 run (read 2026-12-04)

Ran `python3.12 tools/scoreboard.py --pages` at 02:27 PT: report `growth/scoreboard/2026-12-04.md` (window 11-26 10:27Z ..
12-04 10:27Z; Cloudflare fetch counts cover ~8 days, D1 landings and /go/ the whole window). No source errors in the
report. Note: no run was made for 11-25, so this compares two windows 16 days apart.

## Calls

| | 11-18 run | 12-04 run |
|---|---|---|
| reinvest clusters | 36 | 46 |
| too early | 49 | 13 |
| stop | 23 | 53 (95 pages) |

Most "too early" clusters have aged into a call: the 49 split roughly 10 to reinvest, the rest to stop.

## Leaders (outside fetches / ChatGPT landings / provenance /go/ clicks)

| Cluster | 11-18 | 12-04 |
|---|---|---|
| solar-kit · general | 15 / 37 / 27 (15 pages) | 14 / 10 / 16 (24 pages) |
| solar-kit · spec | 6 / 12 / 9 | 6 / 12 / 4 |
| power-station · general | 8 / 4 / 10 | 17 / 10 / 3 |
| power-station · spec | 5 / 3 / 0 | 14 / 8 / 2 |
| dash-cam · spec | (none) | 6 / 22 / 4 (13 pages, new 11-21) |
| dash-cam · general | 1 / 2 / 0 | 5 / 16 / 13 |
| portable-monitor · general | 1 / 7 / 2 | 10 / 19 / 9 |
| keyboard · general | 2 / 6 / 0 | 13 / 16 / 7 |
| keyboard · spec | (none) | 5 / 11 / 2 |
| projector · general | 1 / 7 / 6 | 7 / 4 / 1 |
| 3d-printer · general | 1 / 2 / 13 | 1 / 1 / 1 |
| nas · nas use case | 3 / 1 / 9 (23 pages) | 9 / 0 / 2 (23 pages) |

Product pages: solar kits still take the most /go/ (106) on 159 outside fetches, then 3D scanners 48, portable monitors
30, power stations 19, lithium batteries 18, headphones 18, dash cams 15.

New stop clusters of note: power-station · place / event (9 pages), lithium-battery · general (8), nas · spec (7),
inverter · general (5), mixed · place / event (4), solar-kit · nas use case (3), 3d-printer · spec and 3d-scanner · spec.

## Call

- **Landings moved from solar kits to the 11-21 clusters.** Dash cams, extenders and keyboards now lead on landings
  (22 + 16, 19 + 4, 16 + 11) and are labelled reinvest; solar-kit general fell from 37 landings to 10 (the 2000 Wh page,
  DLC-333). Solar and power still lead on /go/ through product pages.
- Reinvest is cheap to earn (any landing), so the label is weak; read it against sales: the new clusters have
  landings and clicks but no sale yet (DLC-290, DLC-348), while 3D printers / scanners sell (QIDI, 3DMakerpro) with
  few landings. Steer by sales and /go/ first, landings second.
- Stop the situation shapes for good: power-station place/event (9 pages) and NAS spec/appliance are now stop, which
  matches the 11-21 category read.

## Confounds and unknowns

- Window holds Black Friday / Cyber Monday and the gpt-6-2 change; the 11-18 window held neither.
- Clusters are scored by lead-product category and slug theme, so a cluster's page count changes as pages are added
  (solar-kit general 15 -> 24), and per-cluster totals are not per-page rates.
