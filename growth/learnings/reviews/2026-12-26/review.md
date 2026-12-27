# Learning loop review, 2026-12-27 (data through 2026-12-25 Pacific)

The review was due on 12-26; no run happened that day, so this one ran on 12-27 with the daily update.
Inputs here: `pack.md`, `leads.md`, `demand.md`, `rivals.md`; the orders as written: `orders.json`; their state:
`growth/pageflow/orders.json`. Windows: W = 12-19..12-25, P = 12-12..12-18, M = 11-28..12-25.

## Steering

No open notes (`steer.py list`: none).

## What I saw

| | W | P | M |
|---|---|---|---|
| orders | 37 | 33 | 137 |
| commission | $869 | $676 | $3,936 |
| shoppers (visitors) | 209 | 261 | 1,093 |
| ChatGPT shoppers | 62 | 150 | 625 |
| `/go/` clicks | 75 | 106 | 626 |
| ChatGPT's live reads of our pages | 1,847 | 1,252 | 4,800 |

North Star 1: $112.75 a day against $200 (14 days to 12-25).

1. **Orders rose while ChatGPT shoppers fell by more than half.** 33 of 37 orders had no click. ChatGPT sent 8.9
   shoppers a day against 26.8 in the three weeks before, yet it read our pages more (1,847 reads against 1,252).
   The shopper sees the code in the answer and types it; our page is read by the assistant, not opened by the person.
2. **The page behind those orders is the brand's code page.** ChatGPT read
   [gl-inet-discount-codes](https://dealectric.com/gl-inet-discount-codes) once in P and 17 times in W; GL.iNet went
   from 2 orders to 11, across ten different products. [qidi-discount-codes](https://dealectric.com/qidi-discount-codes)
   was read 14 and 17 times; QIDI sold 5 and 5. Code pages without an own code are read and do not sell: Creality's
   13 reads, 0 orders; Bambu Lab's 14 reads, 1 order of $5.58.
3. **34 of 37 orders were at brands with a Dealectric code**: GL.iNet 11, QIDI 5, BLUETTI 4, Enabot 4, ALLPOWERS 2,
   EVDANCE 2, 3DMakerpro 2, GardePro 1, Birdfy 1, Redodo 1, Vantrue 1 (its first, on the day its code AFECTRIC went
   live). Without one: UGREEN 2, Bambu Lab 1. 31 of 37 were outside BLUETTI and ALLPOWERS.
4. **Last week's orders were built fast and have no shopper reading yet.** 13 of 16 orders became 271 comparison
   pages and 20+ product records in two runs (12-21: 211 pages; 12-22: 117). 234 of the 271 were fetched by
   OAI-SearchBot by 12-26. In their first 4 to 5 days they drew 9 shopper visits and 0 clicks, about 7 per 1,000
   page-days, the level of the weak 12-07..12-16 cohort. ChatGPT read 39 of them 72 times.
5. **By shape, ChatGPT read the brand-lineup pages most.** Reads a page in the first five days: brand-lineup 0.64
   (44 pages), pet-camera finder 0.41 (34), new numbered and finder pages overall 0.18 (307), alternative-to 0.15 (53),
   solar-kit 0 (15).
6. **The brands ordered for moved unevenly.** W against P: GL.iNet 11 (2), Enabot 4 (1), EVDANCE 2 (1), 3DMakerpro
   2 (0); QIDI 5 (5); BLUETTI 4 (7), GardePro 1 (5), Birdfy 1 (5). Four up, one flat, three down. GL.iNet's run began
   on 12-22, the day its 33 new pages and its coverage went live, and before its code was widened store-wide (12-25).
   I cannot separate the pages from chance at these counts.
7. **ChatGPT's search still returns us far less (H-5).** In the page flow's own chats of the week a page of ours was
   in the results in 5 of 119 bird-feeder chats, 2 of 108 3D-printer chats and 1 of 81 travel-router chats. The
   canary's 20 prompts, all with us in mid-December, had us in 9, 12 and 10. What is linked instead is makers' own
   product pages and manuals (birdfy.com, litime.com, nitecore.com PDFs, soundcore.com) and stores (walmart.com,
   bhphotovideo.com). The three page-against-page reads say the same thing each time: the maker's page puts the
   shopper's words (winter, no subscription) in headings and FAQs and carries primary documents; our product pages
   open on the coupon. These are leads from worker jobs, not measurements.
8. **Routines.** The store check ran about every second day and its page edits were a day late on 12-25; the page
   flow did not run 12-23..12-26 (no same-day store check, DLC-495) and built 17 pages on 12-27. Its queue holds 15
   lines, so its capacity is free. The inbox put about 15 new codes live in the week (among them Vantrue, WOSPORTS, Rexing, Autel, Vatrer, OneOdio,
   ANYKING, AlorAir, LiTime) and GL.iNet's and LiTime's codes now apply store-wide; 11 coverage orders written for
   held codes (O-25..O-35) are still open.

## What I concluded

- Visits and clicks no longer measure what the pages earn. For an own-code brand the readings that lead orders are
  ChatGPT's reads of the brand's code page and of its pages, and the orders themselves.
- The exploit orders are worth repeating where the brand's orders rose, in the shapes ChatGPT read most (brand
  lineup, finder inside one brand), and kept small where nothing was read (solar kits, in the winter trough).
- The supply side is now the bottleneck for sales: about 15 new codes this week, most on brands with one to five
  records and no comparison page.

## Lessons and hypotheses: what each means for the queue

| | Verdict | What it means for what is built next | Orders this week |
|---|---|---|---|
| L-1 code-only orders | holds, confirmed (33 of 37) | judge orders by brand sales and ChatGPT reads, not visits | all `more` orders are sized by sales |
| L-2 own code earns | holds, confirmed (34 of 37) | build for own-code brands first | O-36..O-39, O-42..O-44, O-47..O-53, O-55, O-56 |
| L-3 traced orders come from ChatGPT | not re-earned (1 of 4 this week) | none; too few traced orders | none: nothing to build from it |
| L-4 numbered pages strongest | no new evidence | numbered where the cluster's ledger says so | O-39, O-41..O-44 use numbered |
| L-5 cluster beats page type | no new evidence | already in the ledger prior | none: applied by the score |
| L-6 visited clusters lack own codes | holds | build in a visited cluster only where an own code now exists | O-44 (dash-cam, Vantrue's new code) |
| L-7 first 14 days predict | re-tested, holds (31% against 90%) | read ordered pages at 14 days, not before | none: it sets 2027-01-05 as the reading date for O-1..O-13 |
| L-8 the flow's score did not predict visits | no new evidence | orders go ahead of the score | all orders (they are picked first) |
| L-9 handover opening | no new evidence | the reworks carry it | O-45, O-46 |
| L-10 carded products | no new evidence | lead with the code on carded brands | O-49 (code-check) |
| L-11 crawler re-reads original text | no new evidence (DLC-475 reads 01-03) | researched pages over templates | O-49 gives sold products a researched page |
| L-12 demand first | no new evidence | harvest questions need a source that shoppers ask them | harvest batch 2026-12-27 |
| L-13 winter trough in power | holds (solar 4 orders against 7) | keep solar and power orders small until March | O-40, O-41 (small) |
| L-14 a platform rising without clicks is a bot | holds (internal 24 a week) | none | none: a measurement rule |
| L-15 the code page is behind code-only orders (new, was H-1) | trial | pages for the shopper who has chosen the brand | O-37, O-47, O-48, O-49 |
| L-16 coverage for brands with 3+ orders (new, was H-10) | trial, thin | list what selling brands' stores sell | O-50..O-53 |
| L-17 winter orders sit outside power (new, was H-2) | trial, seasonal | travel-router, 3d-printer, pet-camera, ev-charger first | O-36..O-39 |
| H-5 ChatGPT's search returns us less | holds, not recovered | find weak searches by harvest | harvest batch 2026-12-27 |
| H-6 December pages draw less | holds; same cause as H-5 until shown otherwise | none of its own | none: H-14 is its test |
| H-7 orders per read differ by brand | holds | own-code brands that are never read need pages | H-15 harvest targets (20 brands) |
| H-8 brand-lineup shape | early: 0.64 reads a page against 0.18 | extend to two more clusters | O-37, O-47, O-48 |
| H-9 alternative-to shape | early, weak: 0.15 reads a page | no more until its 14-day reading | none: waiting for 2027-01-05 |
| H-11 a sale outside every cluster marks a category | open | a second case (GL.iNet Flint 2) | O-54 |
| H-12 handover opening on visited pages | no evidence: O-15 failed to build | retry, plus a second page | O-45, O-46 |
| H-13 runs after a code launch | open: runs fade (Birdfy, GardePro) and restart (GL.iNet) | none of its own | none: it is read from the brands' orders |
| H-14 reinforce by harvest | starting | search orders from the batch | none yet: the next daily runs write them |
| H-15 the unseen catalog | starting | search orders from the batch | none yet |
| H-16 code-check pages (new) | opened | one researched code-and-price page per product that sold | O-49 |
| H-17 clusters for held codes (new) | opened | TESSAN and AlorAir get clusters | O-55, O-56 |

Closed: H-1 (now L-15), H-2 (now L-17), H-3 (into L-6), H-10 (graduated to L-16 on its second arm: a newly listed
product sold; its first arm, unmatched orders under 1 in 10, is not met at 3 of 8).

The canary: on the paired days the CLI and the app agreed on "in the results" for 13 of 20, 6 of 10 and 8 of 10
prompts (27 of 40, 68%). Calibration runs to 2027-01-03; the next review decides. Today's reading, 10 of 20, is
inside its range, so there is no flag.

## The week's split: 11 exploit, 10 explore

Moved from 10 / 6 toward explore. The flow's queue is empty, so explore orders take nothing from exploit ones, and
the week's strongest signals are shapes and categories the maps lack.

| Order | Kind | Cluster | Asks for | Why |
|---|---|---|---|---|
| O-36 | more | travel-router | pages for the GL.iNet models that sold and last week's pages miss (cellular, under $50, which model for which network) | 11 orders against 2 |
| O-37 | more (brand-lineup) | 3d-printer | QIDI combos against printers alone, Q3D against Q2 and Plus5 | 22 orders in 28 days; lineup pages read most |
| O-38 | more | pet-camera | which Enabot for which home; moving against fixed cameras | 4 orders against 1 |
| O-39 | more | ev-charger | the EVDANCE NACS and 10-30 versions, charge time by amps | 2 orders on 12-25, exclusive 25% code |
| O-40 | more | solar-kit | only the four kits that sold this week | $1,907 in 28 days, but last week's 15 pages unread |
| O-41 | more | power-station | Apex 200, Elite 100 V2 with its car charger | 2 orders ($101) |
| O-42 | more | 3d-scanner | the Seal, which sold with no page naming it | 2 orders on 12-22 |
| O-43 | more | lithium-battery | Redodo 24 V 50 Ah with charger | its first sale ($337) |
| O-44 | more | dash-cam | Vantrue and DDPAI picks with their code price | Vantrue's first order the day its code went live |
| O-45 | rework | power-bank | handover opening on [best-20000mah-power-bank-under-50](https://dealectric.com/best-20000mah-power-bank-under-50) | O-15 failed to build twice |
| O-46 | rework | power-bank | the same on [power-bank-with-built-in-wall-plug](https://dealectric.com/power-bank-with-built-in-wall-plug) | 7 visits, no click |
| O-47 | shape: brand-lineup | travel-router | GL.iNet's lineup, 10+ pages | ten GL.iNet products sold; H-8 |
| O-48 | shape: brand-lineup | ev-charger | EVDANCE by outlet and plug, then Autel Energy and Lectron, 10+ pages | H-8 in a second cluster |
| O-49 | shape: code-check | 3d-printer | one page per product: is there a working code, lowest price today; 10+ pages | H-16; wrong if read no more than product pages by 01-24 |
| O-50 | coverage | travel-router | GL.iNet products we do not list | 15 orders, 20 records |
| O-51 | coverage | pet-camera | Enabot | 6 orders, 11 records |
| O-52 | coverage | ev-charger | EVDANCE | 4 orders, 12 records |
| O-53 | coverage | 3d-scanner | 3DMakerpro | 5 orders, 11 records |
| O-54 | cluster | home-router | map the category | Flint 2 sold twice in no cluster; H-11 |
| O-55 | cluster | travel-adapter | map the category | TESSAN's own code, 7 adapters in no cluster; H-17 |
| O-56 | cluster | dehumidifier | map the category | AlorAir's exclusive 23% code, live 12-27; H-17 |

Not ordered, and why: trail-camera and bird-feeder-camera (GardePro and Birdfy fell to 1 order each; last week's 88
pages for them are five days old and their leads are unchanged, so a second order would rebuild the same map);
keyboard, usb-c-charger and headphones leads (one $2 order between them; L-6); NAS (the UGREEN DXP2800 sold once
through its code page, but our 52 NAS pages draw almost nobody and DLC-282 is Barry's open call on NAS pages).

## What last week's orders produced

- Built (271 comparison pages, 13 orders): O-1 solar-kit 15, O-2 3d-printer 14, O-3 QIDI coverage 5 pages and 14
  records, O-4 brand-lineup 44, O-5 trail-camera 15, O-6 GardePro 3 two-pack records, O-7 Birdfy 5 pages and 2
  records, O-8 alternative-to 53, O-9 power-station 17, O-10 travel-router 33, O-11 3d-scanner 23, O-12 pet-camera
  34, O-13 ev-charger 12. Examples: [best-qidi-3d-printer-under-750-for-abs-asa-nylon](https://dealectric.com/best-qidi-3d-printer-under-750-for-abs-asa-nylon),
  [print-two-materials-from-two-spools-without-ams](https://dealectric.com/print-two-materials-from-two-spools-without-ams) (11 ChatGPT reads),
  [pet-camera-robot-auto-answer-video-calls](https://dealectric.com/pet-camera-robot-auto-answer-video-calls),
  [travel-router-microsd-slot-wifi-file-sharing](https://dealectric.com/travel-router-microsd-slot-wifi-file-sharing),
  [24-amp-ev-charger-four-prong-dryer-outlet](https://dealectric.com/24-amp-ev-charger-four-prong-dryer-outlet),
  [qidi-q3d-combo](https://dealectric.com/qidi-q3d-combo) (sold the day it was listed).
- Refused by the gates: 8 coverage lines (QIDI's Q2C sold out; Birdfy models with no orderable US listing or
  conflicting specs; a GardePro set), 4 lineup lines (Phrozen, Nova3D and BIQU had nothing buyable in the US), 2
  power-station lines (no honest third 1 kWh station under $400), 2 pet-camera lines.
- Failed: O-15 (the power bank rework was left unfinished by two runs). O-16 (solar rework) was built.
- O-14 (label-printer cluster) is in `clusters.json`; no map-built page yet.
- One line became up to six pages, and some sets are close to each other (three pages on 5 GHz Wi-Fi for bird
  feeders, two on a pet camera dock's floor clearance). The coverage gate let them through.

## The harvest (H-14, H-15)

First batch, `2026-12-27` (`growth/learnings/harvest/2026-12-27/`). No batch had run since the harvest was built on 12-21.

- Targets: 21 for H-14 (the eleven brand groups that sold, and ten searches we lost from the index-shift run and
  the canary) and 20 for H-15 (own-code brands whose products no shopper saw in 28 days, three products each).
- The worker drafted 72 questions, each with the thread where shoppers ask it. I dropped 3 that fit a spec sheet
  more than a need and added 6 of my own: the product-level code question for six products that sell ("Is there a
  discount code for the QIDI Q2 3D printer right now?"). Those six are a measurement for L-15 and H-16, marked
  `measure_only`, not candidates for an order. 75 searches: 41 for H-14, 34 for H-15, 300 chats.
- **The chats have not started.** At 11:47 a page flow build was running by hand in `pageflow-2026-12-27`
  (`driver.py apply 2026-12-27-pf-16`) and holds the ChatGPT lock. A detached retry starts the chats as soon as it
  lets go and gives up at 20:30; the next daily run resumes the batch either way (STEP 1, 3c).
- Products with no honest question: 39 for H-14 and 13 for H-15
  (`no-honest-question.jsonl`). For the sellers the reason is nearly always "our pages already cover its buyers'
  questions" (Beryl 7, Slate 7, Opal, Plus5, Plus4, the Q2 and Plus5 combos, three Enabot models, two EVDANCE
  chargers): last week's 271 pages used up the precise questions around what sells, which is why this week's
  exploit orders ask for the lineup and code shapes rather than more of the same. H-15 finding: wuben-lightok-x1, anyking-a6-14-inch-laptop-screen-extender, lumintop-edc15-14500-kit, natures-generator-l3600-power-pod-4x440w, litime-48v-100ah-bluetooth-golf-cart-battery-2c-plus-litime-58, autel-ac-lite-home-50a-hardwired-j1772, vantrue-nexus-5s-512gb-bundle, vantrue-s1-pro-max-4k-4k, ddpai-z90-master-2ch-4g, ddpai-z90-master, meike-85mm-f1-8-pro-sony-e, meike-85mm-f1-8-pro-nikon-z, aohi-starship-40k-with-140-w-magcube-pro-gan-plus-3-port.
- No re-check was run: no page has been built from a search order yet.
- Site kinds: no batch report yet. The rival read still shows makers' pages and manuals holding our old slots, so
  the H-5 change has not passed.

## What I changed

- 21 orders (above); experiments H-16 and H-17 opened; H-8, H-11 and H-12 carry their new orders.
- Lessons: L-1 and L-2 confirmed; L-15, L-16, L-17 added as trial; L-7's caveat lifted; L-3 left unstamped.
- No gate, score, tier or prompt was changed this week. The tiers already match the money (travel-router,
  3d-printer, ev-charger proven; pet-camera is still "new" and its orders run ahead of the tier split anyway).
- `actions.jsonl`: results written for the Amazon reader (worked) and the 12-20 orders; three actions logged.

## Left for Barry

- DLC-495 / DLC-461: the page flow skipped four nights (12-23..12-26) because no store check finished the same
  day. With 32 orders open, each skipped night now costs about 100 pages. Your call on the gate.
- DLC-282: a UGREEN NAS sold through its code page; I did not order NAS pages while that row is open.
- Nothing else needs a yes.

## About the loop itself

These are on the To-Dos board as DLC-504.


- The pack should print ChatGPT reads per page by order and page type beside visits; I computed them by hand, and
  they were the only early signal for 271 pages.
- The daily update should show reads of brand code pages beside brand orders (L-15), and flag a code page whose
  reads jump.
- `harvest.py lost` and the pack read `growth/focus/crawls/fetches.jsonl`, which is current only in the main
  checkout (uncommitted there); the worktree's copy ends on 11-26. I read the main checkout's file for the crawl
  counts.
- Orders still cannot amend a cluster: Birdfy Cam 2 4K (4 orders, category camera-accessory) is in no cluster a
  second week.
- An order's failed lines carry a reason only in the map's note; `failed:build` carries none. O-15 looked like a
  refusal until I opened the queue.
- The review was a day late because no session ran on 12-26. The daily update's "missing update" flag did not
  print for it.
