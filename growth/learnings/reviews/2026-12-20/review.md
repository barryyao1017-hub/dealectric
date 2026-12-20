# Learning loop orders run, 2026-12-20 (data through 2026-12-18 Pacific)

Run by hand at Barry's request the day after the 12-19 review, to exercise the decision step built today (explore and
exploit through orders to the page flow). Same windows as 12-19 plus one day, so lessons were not re-judged and
`last_review` stays 12-19: the next full review (12-26) judges these orders' first results. Inputs here: `pack.md`,
`leads.md`, `demand.md`, `rivals.md`; the orders as written: `orders.json`; their state: `growth/pageflow/orders.json`.

## What the inputs showed

- **Leads** (28 days, 140 orders): 96 products and 21 brands. Every sale is in: 7 orders of QIDI, GardePro and Birdfy
  that fit no record are brand leads, and the sales several products fit are leads for each candidate.
  Solar kits carry it ($2,898, 62 orders; three BLUETTI kits sold 6 to 10 times each), then power stations ($794),
  QIDI ($617, 19 orders, nearly all code-only), GL.iNet ($164 from 9 visits), GardePro (5 orders this week, none the
  week before), Birdfy (5 this week).
- **Shape that worked** differs by cluster: solar-kit finder pages draw 8.3 visits a page against 4.3 for numbered;
  power-station numbered 1.5 against 0.3 for finder; 3d-printer's 23 numbered pages drew 2 visits in all.
  Site-wide, the 8 hand-built brand pages draw 4.4 visits a page and the 23 size pages 3.2, against 0.85 for the
  flow's 447 numbered pages and 0.87 for its 238 finder pages. Sales land on product links: 73 of the ledger's 74.
- **Demand read**: in the last week's page flow chats ChatGPT's searches without us name the market leader we do not
  sell (Bird Buddy, Bambu A1, EcoFlow Delta Pro 3, Furbo, Wyze) and add "review", "rtings", "official" or a price.
  We were in its results for 2 of 69 portable-monitor chats, 1 of 51 ev-charger, 1 of 33 3d-printer, 11 of 47
  bird-feeder-camera. Five products that sold sit in no cluster (Birdfy Cam 2 4K, MUNBYN RW941BP, three BLUETTI parts).
- **Rival read** (canary, 12-19): of 20 prompts that linked us a week ago, 18 answers did not link us and 11 had no
  page of ours in the results. What is linked instead is makers and stores (walmart.com, bestbuy.com, soundcore.com,
  birdfy.com, litime.com) and test sites (techtest.org, chargerlab.com), not other comparison sites.
  The page-against-page jobs were not run today (Fable's weekly usage is at 88%).
- **Canary, first reading**: 9 of 20 with us in the results, 2 linked (Codex CLI); the app on 11 of the same prompts:
  6 in results, 2 linked; the two agree on 7 of 11. Baseline builds from here.

## The week's split: 10 exploit, 6 explore (by order)

| Order | Kind | Cluster | Asks for | Why |
|---|---|---|---|---|
| O-1 | more | solar-kit | finder then numbered pages for the kits that sold | $2,898, 62 orders; finder 8.3 visits a page |
| O-2 | more | 3d-printer | pages for the QIDI models that sold, code price first | 19 orders, code-only |
| O-5 | more | trail-camera | pages for GardePro E5 2.0 and the hub sets | 5 orders this week |
| O-9 | more | power-station | numbered pages for the BLUETTI stations and bundles that sold | 19 orders; numbered 1.5 a page |
| O-10 | more | travel-router | pages for Beryl AX, Beryl 7, Slate AX | $164 from 9 visits |
| O-11 | more | 3d-scanner | numbered pages around Mole and Moose Lite | 4 linked orders, 43 clicks |
| O-12 | more | pet-camera | pages for Enabot's robot cameras | 2 orders on 8 visits |
| O-13 | more | ev-charger | dryer-outlet charging pages (EVDANCE) | an order a week since its code |
| O-15 | rework | power-bank | handover opening on a page with 18 visits, no click | paired test, H-12 |
| O-16 | rework | solar-kit | the same opening on the under-$300 kit page | H-12 |
| O-3 | coverage | 3d-printer | QIDI products we do not list | 3 of 19 orders unmatched, 8 records |
| O-6 | coverage | trail-camera | GardePro multi-packs and sets | 68 store products, 16 records |
| O-7 | coverage | bird-feeder-camera | Birdfy's unlisted products; Cam 2 4K on the map | 2 unmatched, 5 tied |
| O-4 | shape: brand-lineup | 3d-printer | one brand's lineup a page, 10+ pages | brand pages 4.4 visits a page (H-8) |
| O-8 | shape: alternative-to | bird-feeder-camera | "instead of <leader>, for <reason>", 10+ pages | searches name rivals (H-9) |
| O-14 | cluster | label-printer | map and build the category | MUNBYN sold with no cluster (H-11) |

Each explore order is an experiment in `watch.json` (H-8..H-12) with its budget, a kill date (2027-01-17, the cluster
01-24) and the result that graduates it.

## What I did not do, and what I would change

- No lesson was promoted or archived; no gate, score or tier was touched.
- Nine clusters hold orders and the flow maps four ordered clusters a night, so the last are mapped on the third night.
- The intake has no way to amend an existing cluster (Birdfy Cam 2 4K's category is in no cluster); O-7 asks the map
  to place it. If that fails, add an `amend` order kind.
- A shape order's `SHORT` note is written at the gate from lines, though one line becomes up to six pages; the count
  that matters is `orders.py progress` after the builds.
- The brand flow still writes `clusters.json` itself; one writer would be cleaner.
- Search Console queries are still unread (no reader); they would be the best demand source.
