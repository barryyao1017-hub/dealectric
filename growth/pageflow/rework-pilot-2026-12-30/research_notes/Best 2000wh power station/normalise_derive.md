# 2 kWh power stations made comparable: usable Wh, lifetime kWh and what each costs (angles A Normalise, B Derive)

Everything was read on 2026-12-30 unless a line says otherwise. US stores, USD, before tax. "Store search" means the price came from the maker's own Shopify search feed through `tools/storecheck.py search`; the product page itself often answered HTTP 429, so sale end dates and dispatch notes are missing for those stores. "Brief" means the project brief's product table (Dealectric's own store reads and cart tests of 12-28 to 12-30); it is not a new read.

## Rated Wh, usable Wh, cycles, output, warranty and weight for each station

### Takeaway
Box capacity is nearly the same everywhere (1,920 to 2,150 Wh). What differs is what comes out of the AC outlets (measured 1,512 to 1,988 Wh) and the cycle rating (3,000 to 6,000 cycles to 80%). The three lowest-priced stations on the makers' stores are not the longest-lived.

### Cited Findings

**Table A1. Maker specs (angle A)**

| Station | Rated Wh | Cycle rating and end point | AC output, continuous / surge | Warranty | Weight | Source |
|---|---|---|---|---|---|---|
| Dabbsson 2000L | 2,048 | 4,000 to over 80% | 2,200 W / 3,300 W Power-Boost mode (4,400 W surge per Fstoppers) | 36 months + 24 if registered | 41 lb | [Dabbsson store](https://www.dabbsson.com/products/2000l-portable-power-station) (store search), [warranty policy](https://www.dabbsson.com/pages/warranty-policy), [Fstoppers, Alex Coleman, 2025-07-05](https://fstoppers.com/lighting/dabbsson-2000l-power-station-review-pushing-down-price-and-weight-2-kwh-705158) |
| Dabbsson DBS2100 Pro | 2,150 | 4,500 to over 80% | 2,400 W / 3,600 W Power-Boost mode | 36 months + 24 if registered | not read | [Dabbsson store](https://www.dabbsson.com/products/dbs2100pro-portable-solar-generator) (store search), [warranty policy](https://www.dabbsson.com/pages/warranty-policy) |
| FOSSiBOT F2400 | 2,048 | 4,000+ to 80% | 2,400 W / 4,800 W | 5 years | about 48.5 lb | [FOSSiBOT store](https://www.fossibot.com/products/fossibot-f2400) (store search), [FOSSiBOT US blog](https://us.fossibot.com/blogs/news/fossibot-f2400-review-2048wh-home-backup-power-station-is-it-enough-for-your-home) |
| Anker SOLIX S2000 | 2,010 | 6,000 to 80%; 10,000 to 60% | 1,500 W / 3,000 W | 5 years | 35.7 lb | [Anker SOLIX US](https://www.ankersolix.com/products/s2000-portable-power-station) |
| Anker SOLIX C2000 Gen 2 | 2,048 | 4,000 to 80% | 2,400 W / 4,000 W | 5 years (as recorded by Watt Power Station) | 41.7 lb | [Anker SOLIX US](https://www.ankersolix.com/products/c2000-gen2), [Watt Power Station](https://wattpowerstation.com/power-stations/anker-solix-c2000-gen-2/) |
| BLUETTI Elite 200 V2 | 2,073.6 | 6,000+ to 80% | 2,600 W / 3,900 W Power Lifting, resistive loads only | 5 years | 53.4 lb | [BLUETTI US](https://www.bluettipower.com/products/elite-200-v2-portable-power-station) (output, warranty), [Newsshooter, 2024-11-12](https://www.newsshooter.com/2024/11/12/bluetti-elite-200-v2/) (cycles, weight) |
| BLUETTI Elite 200 mini | 2,009.6 | 6,000+ to at least 80% | 1,500 W / surge not on the page | length not on the page | not on the page | [BLUETTI US](https://www.bluettipower.com/products/elite-200-mini-portable-power-station) |
| UDPOWER S2400 | 2,083 | **3,000 to 80%** in the spec table; "4,000+" in the highlights of the same page | 2,400 W / 3,000 W | 5 years | about 40.8 lb | [UDPOWER US](https://udpwr.com/collections/s-series/products/udpower-s2400-portable-power-station) |
| ALLWEI PPS2400 | 2,048 | **3,500 to 70%** | 2,400 W / 4,800 W | 5 years (US) | not read | [ALLWEI US](https://www.allweipower.com/products/pps2400-portable-power-station-2048wh-2400w) (store search) |
| Growatt INFINITY 2000 PRO | 2,048 | 4,000+, end point not in the text I read (the brief records 80%) | 2,400 W / 3,400 W "Watt+" | not read | not read | [Growatt US](https://us.growattstore.com/products/growatt-infinity-2000-pro-portable-power-station) (store search) |
| OUKITEL P2001 Plus | 2,048 | over 3,500, no end point in the text I read | 2,400 W / 4,800 W | see Gaps | see Gaps | [OUKITEL US](https://us.oukitel.com/products/oukitel-p2001-plus-portable-power-station) (store search) |
| ALLPOWERS R2500 V2 | 1,920 | no cycle count in the text I read; the brief records 3,500+ with no end point | 2,500 W / 5,000 W peak | not read | not read | [ALLPOWERS US](https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh) (store search) |
| EcoFlow DELTA 3 Max | 2,048 | no cycle count on the pages I read; "10 years" instead | 2,400 W / 4,800 W | 3 years + 2 with app registration | 20.3 kg (44.8 lb) | [EcoFlow US](https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh) (store search) |
| Jackery Explorer 2000 v2 | 2,042 | 4,000 (claimed, as listed by OutdoorGearLab without an end point) | 2,200 W / 4,400 W | sources differ: 2 years (OutdoorGearLab), 3 + 2 if registered (Watt Power Station) | about 39.5 lb | [Jackery US](https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station) (store search), [OutdoorGearLab, 2025-11-03](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/jackery-explorer-2000-v2), [Watt Power Station](https://wattpowerstation.com/power-stations/jackery-explorer-2000-v2/) |
| Pecron E2400LFP | 2,048 | 3,500 to 80% (manual, as recorded by Watt Power Station) | 2,400 W | 2 years + 1 if registered | not read | [Pecron US](https://www.pecron.com/products/pecron-e2400lfp-portable-power-station-2400w-2048wh) (store search), [Watt Power Station](https://wattpowerstation.com/power-stations/pecron-e2400lfp/) |

**Table A2. Energy that actually came out, by named tester (angle A)**

| Station | Delivered Wh | Share of rated | Load | Who and when |
|---|---|---|---|---|
| BLUETTI Elite 200 V2 | 1,988 | 96% | 480 W AC | CNET, 2026-08-13, [as recorded by Watt Power Station](https://wattpowerstation.com/power-stations/bluetti-elite-200-v2/) |
| BLUETTI Elite 200 V2 | about 1,910 | 92% | not stated | [StorageReview, Dylan Dougherty, 2025-04-25](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review) |
| Anker SOLIX S2000 (230 V European unit) | just over 1,900 | about 95% | about 250 W AC | [Notebookcheck, Marcus Schwarten, 2026-10-07](https://www.notebookcheck.net/2-kilowatt-hours-have-never-been-this-light-Anker-Solix-S2000-power-station-review.1418245.0.html) |
| Dabbsson 2000L | 1,870 | 91% | 480 W AC | CNET, 2026-08-13, [as recorded by Watt Power Station](https://wattpowerstation.com/power-stations/dabbsson-2000l/) |
| Anker SOLIX C2000 Gen 2 | about 1,850 | about 90% | 1,800 W AC | [Notebookcheck, Marcus Schwarten, 2026-02-24](https://www.notebookcheck.net/11-6-kg-lighter-than-its-predecessor-Powerstation-Anker-Solix-C2000-Gen-2-review.1233558.0.html) |
| Anker SOLIX C2000 Gen 2 | 1,812 | 89% | 480 W AC | CNET, 2026-08-13, [as recorded by Watt Power Station](https://wattpowerstation.com/power-stations/anker-solix-c2000-gen-2/) |
| Anker SOLIX C2000 Gen 2 | about 1,600 | just under 79% | about 200 W AC | [Notebookcheck, same review](https://www.notebookcheck.net/11-6-kg-lighter-than-its-predecessor-Powerstation-Anker-Solix-C2000-Gen-2-review.1233558.0.html) |
| Jackery Explorer 2000 v2 | 1,710 | 84% | not stated | [OutdoorGearLab, RJ Spurrier, updated 2026-07-23](https://www.outdoorgearlab.com/topics/camping-and-hiking/best-power-station) |
| FOSSiBOT F2400 | 1,659 | 81% | not stated | [nextpit (German), Thomas Kern, 2023-12-19](https://www.nextpit.de/tests/fossibot-f2400-test) |
| FOSSiBOT F2400 | 1,512 on AC; 1,807 on USB-C | 74%; 88% | 100 W | [Techtest (German), Michael Barton, 2024-07-03](https://techtest.org/fossibot-f2400-p) |
| Pecron E2400LFP | about 1,536 | 75% | 2,275 W | [The Solar Lab](https://www.thesolarlab.com/review/pecron-e2400lfp-review): 40.5 min × 2,275 W. The first run overheated and stopped with about 15% left |

- EcoFlow DELTA 3 Max: no delivered-Wh test of the standard model turned up. The Solar Lab scored it 79% efficient, method not described — [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-max). Tests of the DELTA 3 Max **Plus**, a different model with the same 2,048 Wh rating, range widely: 1,898 Wh at 2 kW — [The Technology Man, 2026-01-28](https://thetechnologyman.com/ecoflow-delta-3-max-plus-a-clear-no-nonsense-review/); about 1,740 Wh — [Android Guys, Scott Webster, 2026-02-09](https://androidguys.com/featured/ecoflow-delta-3-max-plus-review); about 1,640 Wh — [StorageReview](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use).
- Dabbsson DBS2100 Pro: 82% efficient at a continuous 2,150 W; the first run shut down at 30% charge — [The Solar Lab](https://www.thesolarlab.com/review/dabbsson-dsb2100-pro-power-station-review).
- Anker states 88% efficiency for the S2000 at a 100 W load (internal test), against 78% for "mainstream" 2 kWh stations — [Anker SOLIX US](https://www.ankersolix.com/products/s2000-portable-power-station).
- BLUETTI's own runtime formula for the Elite 200 V2 assumes 90% depth of discharge and 85% inverter efficiency — [BLUETTI US](https://www.bluettipower.com/products/elite-200-v2-portable-power-station).

**Table A3. Idle draw with AC on and nothing plugged in**

| Station | Idle draw | Source |
|---|---|---|
| Anker SOLIX S2000 | about 6 W (6.1 W in a second article) | [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-s2000), [comparison](https://www.thesolarlab.com/review/delta-3-max-vs-anker-s2000); conflicts below |
| BLUETTI Elite 200 V2 | 9.5 W (the article does not say whether AC was on) | [The Solar Lab](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) |
| Pecron E2400LFP | about 13.6 W (98% to 82% in 24 h) | [The Solar Lab](https://www.thesolarlab.com/review/pecron-e2400lfp-review) |
| BLUETTI Elite 200 mini | 15 W standby (maker's figure) | [BLUETTI US](https://www.bluettipower.com/products/elite-200-mini-portable-power-station) |
| Jackery Explorer 2000 v2 | about 17 W | [The Solar Lab](https://www.thesolarlab.com/review/jackery-explorer-2000-v2-review) |
| Anker SOLIX C2000 Gen 2 | about 18 W | [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2) |
| Dabbsson 2000L | 26 W | [The Solar Lab](https://www.thesolarlab.com/review/dabbsson-2000l) |
| EcoFlow DELTA 3 Max | about 27 W | [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-max) |

- S2000 idle readings disagree. Notebookcheck saw "just over 10%" of charge gone in 24 h, which is over 200 Wh, or about 8 W — [Notebookcheck](https://www.notebookcheck.net/2-kilowatt-hours-have-never-been-this-light-Anker-Solix-S2000-power-station-review.1418245.0.html). ESS News saw 100% to 99% in 10 h, about 2 W — [ESS News, Andrew Riha, 2026-05-19](https://www.ess-news.com/2026/05/19/anker-solix-s2000-review-2-kwh-power-station-built-for-the-long-haul/).

### Inferences
- **Same station, different load, 250 Wh apart.** The C2000 Gen 2 gave about 1,600 Wh at 200 W and about 1,850 Wh at 1,800 W in one reviewer's hands. A usable-Wh figure needs its load beside it, and figures at different loads are not a clean ranking.
- **Cycle counts with different end points cannot be ranked directly.** ALLWEI's 3,500 is to 70%, so its count to 80% would be lower. Anker's 10,000 is to 60%; its comparable number is 6,000.
- UDPOWER contradicts itself on one page; the 3,000-to-80% spec line is the one with an end point.

### Gaps
- CNET's page could not be fetched, so its 480 W figures are second-hand through Watt Power Station.
- Watt Power Station lists "1,905 Wh" (Dabbsson 2000L), "1,838 Wh" (Jackery) and "1,823 Wh" (C2000 Gen 2) as Solar Lab capacity tests. In my reads, The Solar Lab gives 93%, 90% and 89% **efficiency** for these three and no delivered Wh. The figures match rated Wh × efficiency, so I left them out of Table A2.
- The FOSSiBOT tests are from German sites in 2023 and 2024, and the regional version is not stated. They may not match today's US unit.
- An unnamed blogger reports 1,850 Wh at about 480 W and 25.6 W idle for the F2400 — [There's A Trick For That, 2026-06-11](https://theres-a-trick-for-that-website.pages.dev/blog/why-i-m-torn-fossibot-f2400-honest-testing.html). No named author, so not used.
- No named delivered-Wh test found for: Elite 200 mini, Growatt INFINITY 2000 PRO, OUKITEL P2001 Plus, UDPOWER S2400, ALLPOWERS R2500 V2, ALLWEI PPS2400.
- Jackery's end point: search results described Jackery's page as saying 4,000 cycles to 70%+, but the page answered 429, so I could not confirm it.
- OUKITEL P2001 Plus: BatterySkills lists 3,500+ cycles to 80% and "typically" a 5-year warranty — [BatterySkills](https://batteryskills.com/oukitel-p2001-plus-200w-solar-panel-review/). That site presents maker data as testing, and I found no OUKITEL US warranty page.
- Dabbsson 2000L warranty: Dabbsson's policy page gives 36 + 24 months; Watt Power Station says the manual's warranty card gives 2 years. I did not open the manual.

## Today's US price, sale end and delivery

### Takeaway
On the makers' own US stores the cheapest 2 kWh station that can be ordered today is the Dabbsson 2000L at $649, then the FOSSiBOT F2400 at $669. EcoFlow's DELTA 3 Max is $899 today, lower than the $949 on our current page and in the brief.

### Cited Findings

| Station | Maker's US store, 2026-12-30 | Delivery or sale notes |
|---|---|---|
| Dabbsson 2000L | [$649](https://www.dabbsson.com/products/2000l-portable-power-station), orderable, no code | [New Year sale page](https://www.dabbsson.com/pages/new-year-sale) shows the same $649 (regular $849) and a countdown ending 2026-12-31 |
| Pecron E2400LFP | [$649](https://www.pecron.com/products/pecron-e2400lfp-portable-power-station-2400w-2048wh) | **Listed as unavailable** |
| FOSSiBOT F2400 | [$669](https://www.fossibot.com/products/fossibot-f2400), orderable | |
| ALLPOWERS R2500 V2 (1,920 Wh) | [$699](https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh), orderable | Brief: $629.10 with DEALECTRIC10, cart-tested 12-29 |
| OUKITEL P2001 Plus | [$729](https://us.oukitel.com/products/oukitel-p2001-plus-portable-power-station), orderable | The pre-order notice covers the PV400 panel only |
| AFERIY P210 | [$749](https://www.aferiy.com/products/aferiy-p210-portable-power-station-2400w-2048wh) | **Listed as unavailable** |
| Anker SOLIX S2000 | [$749.99](https://www.ankersolix.com/products/s2000-portable-power-station), regular $999.99 | Orders from Dec 28 ship in 6 to 8 weeks; the brief records Feb 23, 2027. No sale end date on the page |
| Growatt INFINITY 2000 PRO | [$799](https://us.growattstore.com/products/growatt-infinity-2000-pro-portable-power-station), orderable | |
| Dabbsson DBS2100 Pro (2,150 Wh) | [$799](https://www.dabbsson.com/products/dbs2100pro-portable-solar-generator), orderable | On the same New Year sale page |
| UDPOWER S2400 | [$799.99](https://udpwr.com/collections/s-series/products/udpower-s2400-portable-power-station) | The page advertises UDPOWER20 for $20 off ($779.99), not cart-tested; dispatch typically within 24 h |
| BLUETTI Elite 200 mini | [$849](https://www.bluettipower.com/products/elite-200-mini-portable-power-station) | Orders from Dec 13 ship from Jan 18. Brief: $806.55 with DEALECTRIC |
| ALLWEI PPS2400 | [$879](https://www.allweipower.com/products/pps2400-portable-power-station-2048wh-2400w), orderable | Brief: $808.68 at checkout through our link |
| EcoFlow DELTA 3 Max | [$899](https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh), orderable | **Brief and current page say $949** (read 12-28 and 12-20) |
| BLUETTI Elite 200 V2 | [$949](https://www.bluettipower.com/products/elite-200-v2-portable-power-station) | Orders from Dec 27 ship in late January. Brief: $901.55 with DEALECTRIC |
| BLUETTI FridgePower (2,016 Wh) | [$999](https://www.bluettipower.com/products/fridgepower-battery-backup) | Brief: $949.05 with DEALECTRIC, ships late March 2027 |
| Jackery Explorer 2000 v2 | [$999](https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station), "In stock" | [Amazon](https://www.amazon.com/dp/B0DFG2WDQH) also $999 today (`amzcheck.py`) |
| Anker SOLIX C2000 Gen 2 | $999.99 (brief, read 12-30; the [page](https://www.ankersolix.com/products/c2000-gen2) text I got had no price) | Orders from Dec 24 ship in 5 to 13 weeks; page countdown "4 days 19:19:32" |
| OUPES Mega 2 V2 | [$1,599](https://oupes.com/products/oupes-mega-2-v2-home-backup-portable-power-station-2500w-2048wh), orderable | |

- Lower Amazon price to check: OutletPicks lists OUKITEL's BP3000 (3,200 W, 2,048 Wh) at $599 from third-party sellers and the Dabbsson 2000L at $648, both timestamped Dec 30, 2026 — [OutletPicks](https://www.outletpicks.com/categories/power-stations/2000wh-power-stations?show=67). OUKITEL's own store lists the BP3000 at $999 and out of stock — [OUKITEL US](https://us.oukitel.com/products/oukitel-bp3000-portable-power-station).
- Past lows: Dabbsson 2000L $509, posted 2026-03-25 with an Amazon link — [Slickdeals](https://slickdeals.net/f/19344165-dabbsson-2048wh-portable-power-station-3300w-power-boost-2200w-ac-output-41lb); ECO-WORTHY 2,048 Wh $435 via AliExpress, posted 2026-05-03, expired — [Slickdeals](https://slickdeals.net/f/19486596-2048wh-eco-worthy-ps-2400w-4800w-peak-lifepo4-power-station-434-10-free-s-h).
- ECO-WORTHY's 2,048 Wh station is $759 on eco-worthy.com, but the listing text gives 230 V, 50 Hz outlets, so it is not shown as a US model — [ECO-WORTHY](https://www.eco-worthy.com/products/eco-worthy-2400w-portable-power-station-with-2048wh-lithium-battery).

### Inferences
- Of the two $649 stations in ChatGPT's November answer, only the Dabbsson can still be ordered from its maker today.

### Gaps
- "Orderable" is the store feed's availability flag. It does not rule out a pre-order; I could not read dispatch notices on the Dabbsson, FOSSiBOT, OUKITEL, ALLPOWERS, Growatt, ALLWEI, EcoFlow or Jackery product pages (429).
- No end date found for EcoFlow's $899 or FOSSiBOT's $669.
- The Dabbsson countdown ends 12-31, but a search summary of the same page described the sale as "Dec 31 - Jan 8". Reread it before printing an end date.
- Amazon blocked the read of the Dabbsson 2000L listing; the BP3000 listing was not opened.
- DJI Power 2000 and Segway Cube 2000: no current US store price obtained.

## Derived costs: per rated Wh, per usable Wh, per lifetime kWh, and the cheapest on each

### Takeaway
**The cheapest station changes with the question.** The Dabbsson 2000L is cheapest per rated Wh ($0.317) and per measured usable Wh ($0.347). The Anker S2000 is cheapest per lifetime kWh ($0.062 against $0.079) and also per Wh delivered when AC stays on for a full day ($0.42 against $0.48), because the Dabbsson uses 26 W doing nothing and the S2000 about 6 W.

### Cited Findings
Inputs are the sourced prices, ratings, tests and idle draws above. All results below are my arithmetic (angle B).

**Table B1. Cost per rated Wh = price ÷ rated Wh**

| Station | Arithmetic | $/rated Wh |
|---|---|---|
| Dabbsson 2000L | 649 ÷ 2,048 | **$0.317** |
| FOSSiBOT F2400 | 669 ÷ 2,048 | $0.327 |
| OUKITEL P2001 Plus | 729 ÷ 2,048 | $0.356 |
| ALLPOWERS R2500 V2 | 699 ÷ 1,920 (629.10 with code) | $0.364 ($0.328) |
| Dabbsson DBS2100 Pro | 799 ÷ 2,150 | $0.372 |
| Anker SOLIX S2000 | 749.99 ÷ 2,010 | $0.373 |
| UDPOWER S2400 | 799.99 ÷ 2,083 | $0.384 |
| Growatt INFINITY 2000 PRO | 799 ÷ 2,048 | $0.390 |
| BLUETTI Elite 200 mini | 849 ÷ 2,009.6 (806.55 with code) | $0.422 ($0.401) |
| ALLWEI PPS2400 | 879 ÷ 2,048 (808.68 through our link) | $0.429 ($0.395) |
| EcoFlow DELTA 3 Max | 899 ÷ 2,048 | $0.439 |
| BLUETTI Elite 200 V2 | 949 ÷ 2,073.6 (901.55 with code) | $0.458 ($0.435) |
| Anker SOLIX C2000 Gen 2 | 999.99 ÷ 2,048 | $0.488 |
| Jackery Explorer 2000 v2 | 999 ÷ 2,042 | $0.489 |
| BLUETTI FridgePower | 999 ÷ 2,016 (949.05 with code) | $0.496 ($0.471) |

**Table B2. Cost per usable Wh = price ÷ measured delivered Wh**

| Station | Arithmetic | $/usable Wh |
|---|---|---|
| Dabbsson 2000L | 649 ÷ 1,870 (CNET, 480 W) | **$0.347** |
| Anker SOLIX S2000 | 749.99 ÷ 1,900 (Notebookcheck, 250 W) | $0.395 |
| FOSSiBOT F2400 | 669 ÷ 1,659 (nextpit) | $0.403 |
| FOSSiBOT F2400, worst case | 669 ÷ 1,512 (Techtest, 100 W AC) | $0.442 |
| BLUETTI Elite 200 V2 | 949 ÷ 1,988 (CNET, 480 W); 901.55 ÷ 1,988 with code | $0.477; $0.453 |
| BLUETTI Elite 200 V2 | 949 ÷ 1,910 (StorageReview); 901.55 ÷ 1,910 with code | $0.497; $0.472 |
| Anker SOLIX C2000 Gen 2 | 999.99 ÷ 1,812 (CNET, 480 W) | $0.552 |
| Jackery Explorer 2000 v2 | 999 ÷ 1,710 (OutdoorGearLab) | $0.584 |

**Table B3. Cost per lifetime kWh, all to 80% capacity = price ÷ (rated kWh × cycles to 80%)**

| Station | Arithmetic | Lifetime kWh | $/lifetime kWh |
|---|---|---|---|
| Anker SOLIX S2000 | 749.99 ÷ (2.010 × 6,000) | 12,060 | **$0.062** |
| BLUETTI Elite 200 mini | 849 ÷ (2.0096 × 6,000); 806.55 with code | 12,058 | $0.070; $0.067 |
| BLUETTI Elite 200 V2 | 949 ÷ (2.0736 × 6,000); 901.55 with code | 12,442 | $0.076; $0.072 |
| Dabbsson 2000L | 649 ÷ (2.048 × 4,000) | 8,192 | $0.079 |
| FOSSiBOT F2400 | 669 ÷ (2.048 × 4,000) | 8,192 | $0.082 |
| Dabbsson DBS2100 Pro | 799 ÷ (2.150 × 4,500) | 9,675 | $0.083 |
| Anker SOLIX C2000 Gen 2 | 999.99 ÷ (2.048 × 4,000) | 8,192 | $0.122 |
| UDPOWER S2400 | 799.99 ÷ (2.083 × 3,000) | 6,249 | $0.128 |

- Same sum on measured usable Wh: S2000 749.99 ÷ (1.900 × 6,000) = **$0.066**; Elite 200 V2 with code 901.55 ÷ (1.910 × 6,000) = $0.079; Dabbsson 2000L 649 ÷ (1.870 × 4,000) = $0.087; FOSSiBOT F2400 669 ÷ (1.659 × 4,000) = $0.101; C2000 Gen 2 999.99 ÷ (1.812 × 4,000) = $0.138.

**Table B4. AC left on for 24 hours: price ÷ Wh still delivered**

Method: delivered Wh = measured Wh − idle W × (24 h − hours the test itself lasted). The test's own idle loss is already inside the measured figure.

| Station | Arithmetic | Wh delivered | $/Wh |
|---|---|---|---|
| Anker SOLIX S2000 | 1,900 − 6 × (24 − 7.6) | about 1,802 | **$0.416** |
| Dabbsson 2000L | 1,870 − 26 × (24 − 3.9) | about 1,347 | $0.482 |
| BLUETTI Elite 200 V2, with code | 1,988 − 9.5 × (24 − 4.1) | about 1,799 | $0.501 |
| Anker SOLIX C2000 Gen 2 | 1,812 − 18 × (24 − 3.8) | about 1,448 | $0.691 |

- Crossover: the S2000 becomes cheaper per delivered Wh than the Dabbsson once AC has been on for about **14 hours**. Using Anker's own 88% at 100 W (1,769 Wh) instead of Notebookcheck's figure, it is about 17 hours.

### Inferences
- **Direct answer.** Lowest price for a tested 2 kWh today: Dabbsson 2000L, $649. Best value for daily cycling or for a long outage with AC on: Anker S2000, $749.99.
- **What the S2000 buyer gives up:** 1,500 W continuous against 2,200 W on the Dabbsson, and a wait of 6 to 8 weeks. It does not help with an outage this month.
- **When lifetime cost matters.** 4,000 full cycles is about 11 years at one a day (4,000 ÷ 365); 6,000 is about 16. A buyer who uses the station a few times a year will not reach either number, so cost per usable Wh is the better measure for them.
- FOSSiBOT's F2400 is $20 more than the Dabbsson and trails it on tested usable Wh, but offers 2,400 W and a 5-year warranty with no registration step mentioned.
- With our codes (brief), the ranking on lifetime cost does not change: the S2000 with no code still beats the Elite 200 mini at $806.55.

### Gaps
- Table B2 mixes loads and testers, and the S2000 test used a 230 V unit. Only the CNET rows (Dabbsson, Elite 200 V2, C2000 Gen 2) share one tester and one load, and there the Dabbsson is cheapest.
- Table B4 is a model from two separate measurements per station, not a 24-hour test. With Notebookcheck's higher S2000 idle (about 8 W), the S2000 still wins at 24 h.
- Table B3 uses full rated Wh for every cycle. Real output fades toward 80%, which lowers lifetime kWh for all of them, and recharging electricity is not included.
- Left out of B3: ALLWEI (rated to 70%), Growatt, OUKITEL, ALLPOWERS and Jackery (no end point in what I read), EcoFlow DELTA 3 Max (no cycle count). If the brief's 80% end point for Growatt is right: 799 ÷ (2.048 × 4,000) = $0.098.
- Pecron E2400LFP and AFERIY P210 are left out of the rankings because their makers list them as unavailable.

## What the rival pages ChatGPT found already state, and what they leave out

### Takeaway
Cost per usable Wh is **already published** by Watt Power Station, so it is not new. In the pages I could read, none gives cost per lifetime kWh, and none adjusts cost for idle draw.

### Cited Findings

| Page | States | Does not state |
|---|---|---|
| [Watt Power Station, deals](https://wattpowerstation.com/guides/black-friday-portable-power-station-deals/) (cited; prices checked Nov 9) | Price, tested usable Wh and $/usable Wh: Dabbsson 2000L $0.34, Pecron $0.42, Elite 200 V2 $0.45, C2000 Gen 2 $0.55, Jackery $0.56 | Lifetime cost, cycles, warranty; the S2000 was not among the 1,900 to 2,300 Wh models I got from it |
| Watt Power Station model pages ([Dabbsson](https://wattpowerstation.com/power-stations/dabbsson-2000l/), [Elite 200 V2](https://wattpowerstation.com/power-stations/bluetti-elite-200-v2/)) | Cycle ratings, warranty, each test with its load | Lifetime cost |
| [Outage Ready HQ](https://outagereadyhq.com/best/black-friday-portable-power-station-deals/) (cited; prices Dec 8 to 9) | Prices: DELTA 3 Max $899, Jackery $999, S2000 $999.99 | Usable Wh, cycles, warranty, lifetime cost |
| [powerstations.reviews](https://powerstations.reviews/prices) (cited) | $/Wh, which appears to be on rated Wh; runtime after a 10% reserve | Lifetime cost. The part I got showed no 2 kWh rows |
| [PerUnitPrice](https://perunitprice.com/power-stations/2000wh-plus/) (updated Dec 30) | eBay US prices per rated kWh | Usable Wh, per-model cycles, lifetime cost |
| [OutletPicks](https://www.outletpicks.com/categories/power-stations/2000wh-power-stations?show=67) (Dec 30) | Amazon prices per rated Wh; median $0.56 | Usable Wh, cycles, lifetime cost |
| [Computing for Geeks](https://computingforgeeks.com/power-station-prices/) (Dec 22; not in ChatGPT's list) | Amazon prices per rated Wh; says the S2000 is not buyable there | Cycles, lifetime cost |

### Inferences
- **Strongest fact for the rebuilt page:** the $649 Dabbsson is the cheapest per usable Wh only if it is drained within about 14 hours; with AC on for a full day, the $749.99 S2000 delivers more energy per dollar. None of the pages in the table states this.
- **Second:** one table of cost per lifetime kWh with every rating held to 80%.
- Outage Ready HQ's S2000 price ($999.99) is $250 above today's Anker store price.

### Gaps
- **Two cited pages were not read:** GearJunkie (403) and Popular Mechanics (fetching blocked). "None states it" therefore covers only the pages in the table. PopSci, Electrek, PowerSized, Micro Center and BatteryTrackHub, which were in the results but not cited, were not opened either.
- Page reads came through a summarising fetch tool, so a figure lower down a long page could have been missed.

## Unsourced (looked for, not found)
- Cycle count for the EcoFlow DELTA 3 Max: EcoFlow US store text, EcoFlow South Africa spec page, StorageReview.
- Delivered-Wh test of the standard DELTA 3 Max, Elite 200 mini and Growatt INFINITY 2000 PRO by a named reviewer.
- Idle draw by a named tester for the FOSSiBOT F2400, and any idle figure for the OUKITEL P2001 Plus.
- Reviewer's test behind the "96.8% usable capacity" quote (Johnny's Weekends) on Anker's S2000 page.
