# Idle draw decides the cheapest 2 kWh station

**The Dabbsson 2000L is the cheapest roughly 2 kWh station for the energy you actually get that a US shopper can order without a stated wait: $649 for a measured 1,870 Wh, or $0.347 per usable Wh.** The main challenger is the Anker SOLIX S2000 at $749.99. It costs less per delivered Wh when the average load is small, but orders placed now ship in 6 to 8 weeks. The fact that separates them is the power each station uses just to keep its AC outlets on: about 26 W for the Dabbsson and about 6 W for the Anker. By our arithmetic the two cost the same per delivered Wh at an average load of **about 87 W** (76 to 108 W depending on which published tests are used). A refrigerator averages about 54 W, which falls on the Anker's side; draining the station within a day at higher loads falls on the Dabbsson's side. That break-even is modelled, not measured, and it appears on none of the rival pages the researchers could open. Two pages ChatGPT cited, GearJunkie and Popular Mechanics, could not be opened. The Dabbsson pick also needs a safety warning beside it: The Solar Lab measured 2,200 to 2,400 W at the wall when it charged while running a heavy load, and advised against the unit.

*Conventions.* Everything was read on 2026-12-30 unless a date is given. Prices are USD before tax. "Brief" means Dealectric's own store reads and cart tests of 12-28 to 12-30, not a new read. "TSL" is The Solar Lab. "PSR" is the [powerstations.reviews data file](https://powerstations.reviews/api/v1/latest.json). "Available" means the store's feed accepts orders; it does not rule out a pre-order notice on the product page. **[M]** marks a modelled figure.

## Which station to buy, and for whom

| Shopper | Pick | Price | Why | What they give up |
|---|---|---|---|---|
| Wants one now, at the lowest cost for tested energy | **Dabbsson 2000L** | $649 | Lowest cost per measured Wh, 2,200 W output | 26 W idle draw; should not be charged while running heavy loads |
| Runs a fridge, router or other small load for long stretches, or cycles daily, and can wait | **Anker SOLIX S2000** | $749.99 | Lowest cost per delivered Wh below about 87 W [M]; lowest cost per lifetime kWh | 1,500 W output, no 12 V socket, no expansion, 6 to 8 week wait |
| Needs over 2,200 W and the most measured energy, and can wait | **BLUETTI Elite 200 V2** | $901.55 with code DEALECTRIC (brief) | 1,988 Wh measured, 2,600 W, 6,000+ cycles to 80% | About $250 more than the Dabbsson; ships late January |
| Needs a TT-30 RV outlet or 1,200 W of solar now | **Growatt INFINITY 2000 PRO** | $799 | TT-30, 2,400 W, available | No named reviewer has measured its capacity or idle draw |

Three stations that can be ordered without a stated wait have both efficiency and idle draw measured: the Dabbsson 2000L, the EcoFlow DELTA 3 Max and the Jackery Explorer 2000 v2 (whose stock is disputed). Among them the Dabbsson stays cheapest per delivered Wh at every load modelled, from 30 to 500 W [M]. A shopper who needs a station this week does not have to work out the break-even.

**The lowest checkout price is a different product.** The ALLPOWERS R2500 V2 is $629.10 with DEALECTRIC10 (brief, cart test 12-29), but it holds 1,920 Wh and no independent capacity test was found. To match the Dabbsson per usable Wh it would have to deliver 629.10 ÷ (649 ÷ 1,870) = 1,813 Wh, or 94% of its rating. In CNET's test only the BLUETTI Elite 200 V2 did better than that. Call it the lowest price, not the best value.

## The deciding fact: a break-even near 87 W

Rated Wh is energy in the cells. The inverter loses some as heat and also draws power every hour it is on. TSL measured that idle draw at [26 W on the Dabbsson 2000L](https://www.thesolarlab.com/review/dabbsson-2000l) and [about 6 W on the Anker S2000](https://www.thesolarlab.com/review/anker-solix-s2000), the same 6 W [Anker states](https://www.ankersolix.com/s2000). Over 24 hours that is 26 × 24 = 624 Wh against 6 × 24 = 144 Wh.

**Method [M]:** delivered Wh = rated Wh × load ÷ (load ÷ efficiency + idle W). Efficiency and idle draw are TSL's: Dabbsson 93% and 26 W, S2000 91% and 6 W, [Elite 200 V2](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) 94% and 9.5 W.

| Average load [M] | Dabbsson 2000L, $649 | Anker S2000, $749.99 | Elite 200 V2, $901.55 with code |
|---|---|---|---|
| 50 W | 1,284 Wh, $0.51/Wh | **1,649 Wh, $0.45/Wh** | 1,654 Wh, $0.55/Wh |
| 54 W (fridge) | 1,316 Wh, $0.49/Wh | **1,661 Wh, $0.45/Wh** | 1,673 Wh, $0.54/Wh |
| 100 W | **1,534 Wh, $0.42/Wh** | 1,734 Wh, $0.43/Wh | 1,789 Wh, $0.50/Wh |
| 500 W | **1,817 Wh, $0.36/Wh** | 1,809 Wh, $0.41/Wh | 1,915 Wh, $0.47/Wh |

One line for the page: at 50 W the Dabbsson delivers 2,048 × 50 ÷ (50 ÷ 0.93 + 26) = 1,284 Wh. The 54 W fridge figure is TSL's [1,300 Wh a day](https://www.thesolarlab.com/review/anker-solix-s2000) ÷ 24.

**The researchers framed the same effect two ways.** One gave a load (about 87 W), the other a time: the S2000 becomes cheaper once AC has been on for about 14 hours. The time version combines different tests (CNET at 480 W for the Dabbsson, Notebookcheck at about 250 W for the Anker). Putting those same tests into the load formula gives about 107 W. Use the load version, worded as "roughly 85 to 110 W, by our arithmetic".

**The line moves with the S2000's price and idle draw.**

| If this changes | Break-even [M] |
|---|---|
| Base case: $749.99, 6 W idle | 87 W |
| S2000 idles at 8 W, from [Notebookcheck's](https://www.notebookcheck.net/2-kilowatt-hours-have-never-been-this-light-Anker-Solix-S2000-power-station-review.1418245.0.html) loss of just over 10% in 24 h | 76 W |
| S2000 idles at 2 W, from [ESS News'](https://www.ess-news.com/2026/05/19/anker-solix-s2000-review-2-kwh-power-station-built-for-the-long-haul/) 1% in 10 h | 108 W |
| S2000 back at $699.99, its November price | 147 W |
| S2000 back at its regular $999.99 | about 26 W |

The last row matters most. One researcher read the Anker offer as ending January 3 (PST). **At $999.99 the S2000 stops being the fridge pick**, so the page must be rechecked when the sale ends.

**How far to trust it.** CNET's fridge test offers a partial check, and the model is only accurate to about 10%. At 58 W it predicts 23.2 h for the Dabbsson (CNET measured 21.0), 29.1 h for the Elite 200 V2 (26.3) and 24.6 h for the Anker C2000 Gen 2 (27.4). The C2000 outlasted the Elite despite the higher TSL idle reading, so idle draw does not explain everything. CNET did not publish an S2000 fridge run in the pages read. The S2000's modelled lead at 54 W is about 8%, inside that error. State the direction and the approximate line, never a precise saving.

**What rival pages already say.** [Watt Power Station](https://wattpowerstation.com/guides/black-friday-portable-power-station-deals/) already publishes cost per usable Wh ($0.34 for the Dabbsson, prices of Nov 9) and [fridge hours per $100](https://wattpowerstation.com/guides/portable-power-station-for-refrigerator/), but its deal guide leaves out the S2000. The [powerstations.reviews test page](https://powerstations.reviews/power-station-test-results) publishes the idle draws but no cost by load. [Outage Ready HQ](https://outagereadyhq.com/best/black-friday-portable-power-station-deals/) gives only price per rated Wh. Usable-Wh cost and idle draw are therefore not new; **the break-even between the two cheapest tested stations is**, within the pages read. Page reads went through a summarising tool, so a line deep in a long page could have been missed.

## Every candidate at today's price

### Available to order today

| Model | Price (read 2026-12-30) | Rated Wh; output; weight | $ per rated Wh | Stock note | Why it loses |
|---|---|---|---|---|---|
| **Dabbsson 2000L** | [$649 at Dabbsson](https://www.dabbsson.com/products/2000l-portable-power-station); [$648 on Amazon](https://www.amazon.com/dp/B0DTTVWHBG) (see re-read list) | 2,048; 2,200 W; 41 lb | 649 ÷ 2,048 = $0.317 | Available; PSR in stock 12-28 | Overall pick; wall draw and idle draw are its faults |
| ALLPOWERS R2500 V2 | [$699](https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh); $629.10 with DEALECTRIC10 (brief, 12-29) | 1,920; 2,500 W; 63.93 lb (PSR) | 629.10 ÷ 1,920 = $0.328 | Available; PSR in stock 12-28 | No independent test; heaviest here |
| OUKITEL P2001 Plus | [$729](https://us.oukitel.com/products/oukitel-p2001-plus-portable-power-station) | 2,048; 2,400 W | 729 ÷ 2,048 = $0.356 | Available; the pre-order notice covers the PV400 panel only | No named test found |
| Dabbsson DBS2100 Pro | [$799](https://www.dabbsson.com/products/dbs2100pro-portable-solar-generator) | 2,150; 2,400 W; 54 lb | 799 ÷ 2,150 = $0.372 | Available; PSR in stock 12-28 | Shut down at 30% charge in [TSL's first run](https://www.thesolarlab.com/review/dabbsson-dsb2100-pro-power-station-review) |
| UDPOWER S2400 | [$799.99](https://udpwr.com/products/udpower-s2400-portable-power-station); page advertises UDPOWER20 for $20 off, not cart-tested | 2,083; 2,400 W; about 40.8 lb | 799.99 ÷ 2,083 = $0.384 | Available; dispatch typically within 24 h | $151 more than the Dabbsson, no test found |
| Growatt INFINITY 2000 PRO | [$799](https://us.growattstore.com/products/growatt-infinity-2000-pro-portable-power-station) | 2,048; 2,400 W; about 51 lb (brief) | 799 ÷ 2,048 = $0.390 | Available | Capacity and idle draw never independently measured |
| ALLWEI PPS2400 | [$879](https://www.allweipower.com/products/pps2400-portable-power-station-2048wh-2400w); $808.68 through our link (brief) | 2,048; 2,400 W | 808.68 ÷ 2,048 = $0.395 | Available | No test found; cycles rated to 70%, not 80% |
| Dabbsson DBS2300 Plus | [$899](https://www.dabbsson.com/products/dbs2300plus-portable-power-station) | 2,330; 2,200 W; 58.15 lb (PSR) | 899 ÷ 2,330 = $0.386 | Available; PSR in stock 12-28 | $250 more than the 2000L for 282 Wh more |
| EcoFlow DELTA 3 Max | **Disputed: [$899](https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh) or [$949](https://powersized.com/reviews/ecoflow-delta-3-max/)** | 2,048; 2,400 W; 44.8 lb | $0.439 or $0.463 | In stock (PowerSized, 12-30) | 79% efficient with about 27 W idle, both [TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-max) |
| Jackery Explorer 2000 v2 | [$999 at Jackery](https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station); [$999 on Amazon](https://www.amazon.com/dp/B0DFG2WDQH) | 2,042; 2,200 W; 39.5 lb | 999 ÷ 2,042 = $0.489 | **Disputed:** available in store feed; PSR said pre-order 12-29 | $350 more than the Dabbsson; 400 W solar |
| Jackery HomePower 2000 Plus v2 | [$1,199](https://www.jackery.com/products/jackery-homepower-2000-plus-v2) | 2,048; 2,400 W; 41.45 lb | 1,199 ÷ 2,048 = $0.585 | **Disputed**, same as above | You pay for expandability |

### Orders taken now, shipping later

| Model | Price (read 2026-12-30) | Rated Wh; output; weight | $ per rated Wh | Ship date | Why it loses |
|---|---|---|---|---|---|
| **Anker SOLIX S2000** | [$749.99](https://www.ankersolix.com/products/s2000-portable-power-station), regular $999.99 | 2,010; 1,500 W; 35.7 lb | 749.99 ÷ 2,010 = $0.373 | Orders from Dec 28: 6 to 8 weeks; brief records Feb 23, 2027 | 1,500 W and the wait |
| BLUETTI Elite 200 mini | [$849](https://www.bluettipower.com/products/elite-200-mini-portable-power-station); $806.55 with DEALECTRIC (brief) | 2,009.6; 1,500 W; 41.45 lb | 806.55 ÷ 2,009.6 = $0.401 | From Jan 18 | Costs and weighs more than the S2000; no test found |
| AFERIY P280 | [$899](https://www.aferiy.com/products/aferiy-p280-portable-power-station-2800w-2048wh) | 2,048; 2,800 W; 47.6 lb | 899 ÷ 2,048 = $0.439 | Pre-order, no date read | Up to 46 dB ([Notebookcheck](https://www.notebookcheck.net/Affordable-2-kWh-power-station-with-2-800-W-and-UPS-Aferiy-P280-in-practical-test.1226801.0.html)) |
| AFERIY P300 | [$899](https://www.aferiy.com/products/p300-portable-power-station-with-expandable-capacity-3000w-2048wh) | 2,048; 3,000 W; 47.6 lb | 899 ÷ 2,048 = $0.439 | Pre-order per PSR 12-28 | No test found |
| BLUETTI Elite 200 V2 | [$949](https://www.bluettipower.com/products/elite-200-v2-portable-power-station); $901.55 with DEALECTRIC (brief, cart test 12-28) | 2,073.6; 2,600 W; 53.4 lb | 901.55 ÷ 2,073.6 = $0.435 | Orders from Dec 27: late January | $250 to $300 more than the Dabbsson |
| BLUETTI FridgePower | [$999](https://www.bluettipower.com/products/fridgepower-battery-backup); $949.05 with DEALECTRIC (brief) | 2,016; 1,800 W; 43.43 lb | 949.05 ÷ 2,016 = $0.471 | Late March 2027 | 1,621 Wh measured by CNET |
| Anker SOLIX C2000 Gen 2 | [$999.99](https://www.ankersolix.com/products/c2000-gen2), regular $1,199.99 | 2,048; 2,400 W; 41.7 lb | 999.99 ÷ 2,048 = $0.488 | Orders from Dec 24: 5 to 13 weeks; brief records Feb 23, 2027 | $351 more than the Dabbsson, longest stated range |
| OUPES Mega 2 V2 | [$1,599](https://oupes.com/products/oupes-mega-2-v2-home-backup-portable-power-station-2500w-2048wh) | 2,048; 2,500 W; 42.7 lb | 1,599 ÷ 2,048 = $0.781 | Orderable in store feed; pre-order per PSR 12-28 | Priced far above the class |

### Sold out at the maker

Two of the five stations in ChatGPT's November answer can no longer be bought from their makers: the [Pecron E2400LFP](https://www.pecron.com/products/pecron-e2400lfp-portable-power-station-2400w-2048wh) ($649) and the [AFERIY P210](https://www.aferiy.com/products/aferiy-p210-portable-power-station-2400w-2048wh) ($749). Also unavailable are the [Pecron F2000LFP](https://www.pecron.com/products/pecron-f2000lfp-portable-power-station-2400w-1920wh) ($599) and the [ALLPOWERS R2500 Plus](https://iallpowers.com/products/allpowers-r2500-portable-home-backup-power-station-2500w-2016wh) ($759). PSR lists the DJI Power 2000, BLUETTI AC200L, EcoFlow DELTA 2 Max and DELTA 3 Max Plus, OUPES Mega 2 and Mega 2 Pro, and Zendure SuperBase Pro 2000 as sold out; those were not re-read at the makers. The FOSSiBOT F2400 is disputed (see the disagreements table).

## Measured energy, idle draw and what each costs

### Named measurements

CNET is the only source here that ran one method on several of these stations, so its column is the fairest comparison. Its figures come from its [best list dated 2026-12-04](https://www.cnet.com/home/yard-and-outdoors/best-portable-power-stations/) and its [fridge test of 2026-07-23](https://www.cnet.com/home/yard-and-outdoors/lab-data-portable-power-station-how-long-fridge-running-emergency-backup/). TSL reviews carry no test date.

| Model | CNET usable Wh, 480 W load | CNET fridge run | TSL efficiency; idle draw | Other named tests |
|---|---|---|---|---|
| Dabbsson 2000L | 1,870 (91.3% × 2,048) | 21.00 h | [about 93%; 26 W](https://www.thesolarlab.com/review/dabbsson-2000l) | |
| Anker S2000 | | | [91%; about 6 W](https://www.thesolarlab.com/review/anker-solix-s2000) | [Just over 1,900 Wh at about 250 W, Notebookcheck, 2026-10-07](https://www.notebookcheck.net/2-kilowatt-hours-have-never-been-this-light-Anker-Solix-S2000-power-station-review.1418245.0.html) (230 V unit); [average 1,893 Wh, Techtest, 2026-10-04](https://techtest.org/anker-solix-s2000-test-kompakte-2000-wh-powerstation-mit-extrem-effizientem-usv-modus/) |
| BLUETTI Elite 200 V2 | 1,988 (95.9%) | 26.32 h | [94%; 9.5 W, AC state not given](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) | [1,910 Wh, StorageReview, 2025-04-25](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review) |
| Anker C2000 Gen 2 | 1,812 (88.5%) | 27.40 h | [about 89%; about 18 W](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2) | [About 1,600 Wh at 200 W and 1,850 Wh at 1,800 W, Notebookcheck, 2026-02-24](https://www.notebookcheck.net/11-6-kg-lighter-than-its-predecessor-Powerstation-Anker-Solix-C2000-Gen-2-review.1233558.0.html) |
| BLUETTI FridgePower | 1,621 | 23.43 h | [about 81%; 16.8 W](https://www.thesolarlab.com/review/bluetti-fridgepower) | |
| Jackery Explorer 2000 v2 | | | [90%; about 17 W](https://www.thesolarlab.com/review/jackery-explorer-2000-v2-review) | [1,710 Wh, GearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/jackery-explorer-2000-v2) |
| Jackery HomePower 2000 Plus v2 | | | [about 89%; about 11 W](https://www.thesolarlab.com/review/jackery-homepower-2000-plus-v2) | |
| Dabbsson DBS2100 Pro | | | [82% at 2,150 W; idle not given](https://www.thesolarlab.com/review/dabbsson-dsb2100-pro-power-station-review) | |
| EcoFlow DELTA 3 Max | | | [79%; about 27 W](https://www.thesolarlab.com/review/ecoflow-delta-3-max) | |
| AFERIY P280 | | | | [About 1,740 Wh at 200 W, Notebookcheck, 2026-02-14](https://www.notebookcheck.net/Affordable-2-kWh-power-station-with-2-800-W-and-UPS-Aferiy-P280-in-practical-test.1226801.0.html) |
| Pecron E2400LFP | | | [75% at 2,275 W; 13.6 W](https://www.thesolarlab.com/review/pecron-e2400lfp-review) | |

No named capacity test was found for the Growatt INFINITY 2000 PRO, ALLPOWERS R2500 V2, OUKITEL P2001 Plus, UDPOWER S2400, ALLWEI PPS2400, BLUETTI Elite 200 mini, AFERIY P300 or OUPES Mega 2 V2.

### Cost per usable Wh = price ÷ delivered Wh

| Model | Arithmetic | $ per usable Wh | Basis |
|---|---|---|---|
| **Dabbsson 2000L** | 649 ÷ 1,870 | **$0.347** | Measured, CNET |
| Anker S2000 | 749.99 ÷ 1,900 | $0.395 | Measured, Notebookcheck |
| BLUETTI Elite 200 V2 | 901.55 ÷ 1,988 (949 list) | $0.453 ($0.477) | Measured, CNET |
| AFERIY P280 | 899 ÷ 1,740 | $0.517 | Measured, Notebookcheck |
| Anker C2000 Gen 2 | 999.99 ÷ 1,812 | $0.552 | Measured, CNET |
| Jackery Explorer 2000 v2 | 999 ÷ 1,710 | $0.584 | Measured, GearLab |
| BLUETTI FridgePower | 949.05 ÷ 1,621 (999 list) | $0.585 ($0.616) | Measured, CNET |
| Dabbsson DBS2100 Pro | 799 ÷ (2,150 × 0.82) | $0.453 [M] | Rated Wh × TSL efficiency |
| EcoFlow DELTA 3 Max | 899 or 949 ÷ (2,048 × 0.79) | $0.556 or $0.587 [M] | Rated Wh × TSL efficiency |
| Jackery HomePower 2000 Plus v2 | 1,199 ÷ (2,048 × 0.89) | $0.658 [M] | Rated Wh × TSL efficiency |

Testers used different loads, so only the CNET rows rank cleanly against each other. The C2000 Gen 2 shows why: the same reviewer got about 250 Wh more from it at 1,800 W than at 200 W.

### Cost per hour of CNET's fridge = price ÷ measured hours

The Dabbsson comes out at 649 ÷ 21.00 = **$30.90**, the Elite 200 V2 at 901.55 ÷ 26.32 = $34.25 with code, the C2000 Gen 2 at 999.99 ÷ 27.40 = $36.50, and the FridgePower at 949.05 ÷ 23.43 = $40.51 with code. The Dabbsson still wins, but its lead over the C2000 falls from 37% per usable Wh to 15% per fridge-hour. That is the measured version of the same lesson, and it needs no model.

### Cost per lifetime kWh, all to 80% capacity [M]

The formula is price ÷ (rated kWh × rated cycles to 80%). It uses makers' cycle ratings, ignores fade and leaves out recharging cost.

| Model | Arithmetic | $ per lifetime kWh | Cycle source |
|---|---|---|---|
| **Anker S2000** | 749.99 ÷ (2.010 × 6,000) | **$0.062** | [Anker](https://www.ankersolix.com/products/s2000-portable-power-station) |
| BLUETTI Elite 200 mini | 806.55 ÷ (2.0096 × 6,000) with code | $0.067 | [BLUETTI](https://www.bluettipower.com/products/elite-200-mini-portable-power-station) |
| BLUETTI Elite 200 V2 | 901.55 ÷ (2.0736 × 6,000) with code | $0.072 | [Newsshooter](https://www.newsshooter.com/2024/11/12/bluetti-elite-200-v2/) |
| Dabbsson 2000L | 649 ÷ (2.048 × 4,000) | $0.079 | [Dabbsson](https://www.dabbsson.com/products/2000l-portable-power-station) |
| Dabbsson DBS2100 Pro | 799 ÷ (2.150 × 4,500) | $0.083 | [Dabbsson](https://www.dabbsson.com/products/dbs2100pro-portable-solar-generator) |
| Anker C2000 Gen 2 | 999.99 ÷ (2.048 × 4,000) | $0.122 | [Anker](https://www.ankersolix.com/products/c2000-gen2) |
| UDPOWER S2400 | 799.99 ÷ (2.083 × 3,000) | $0.128 | [UDPOWER spec table](https://udpwr.com/collections/s-series/products/udpower-s2400-portable-power-station) |

This matters only to someone cycling daily: 4,000 full cycles is 4,000 ÷ 365 = 11 years. ALLWEI's 3,500 cycles run [to 70%](https://www.allweipower.com/products/pps2400-portable-power-station-2048wh-2400w), so they cannot be ranked here. Growatt works out at 799 ÷ (2.048 × 4,000) = $0.098 only if the brief's 80% end point holds.

## Limits that change the pick

| Model | Extra battery | Solar input | Output limits and outlets |
|---|---|---|---|
| Dabbsson 2000L | [No matching battery sold](https://www.dabbsson.com/products/dbs2000b-expandable-battery) | 800 W, 12 to 60 V, 20 A, XT60 ([manual](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/2000L_User_Manual_US.pdf?v=1749809673)) | 6 AC, no TT-30 listed; wall charging defaults to 700 W, 1,500 W set in the app |
| Anker S2000 | [No](https://www.ankersolix.com/products/s2000-portable-power-station) | 400 W, 11 to 60 V, 12.5 A, XT60i ([Anker](https://www.ankersolix.com/s2000)) | No 12 V port, so 12 V gear needs the inverter on; no TT-30 listed |
| BLUETTI Elite 200 V2 | [No](https://support.bluettipower.com/en-gb/products/elite-200-v2-portable-power-station) | 1,000 W, 12 to 60 V, 20 A, XT60 ([manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)); TSL reached 800 W | 3,900 W mode is for [resistive loads only](https://www.bluettipower.com/products/elite-200-v2-portable-power-station) |
| Growatt INFINITY 2000 PRO | To 6,144 Wh, but both batteries are unavailable today ([PRO](https://us.growattstore.com/products/infinity-2000-pro-extra-battery), [older](https://us.growattstore.com/products/infinity-2000-extra-battery)) | [1,200 W](https://us.growattstore.com/products/growatt-infinity-2000-pro-portable-power-station) | TT-30 |
| Anker C2000 Gen 2 | [Yes, to 4,096 Wh](https://www.ankersolix.com/products/c2000-gen2) | 800 W, 11 to 60 V, 17 A, XT60i ([manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)) | TT-30 limited to 20 A, 2,400 W; plugged in, 12 A continuous = 1,440 W |
| EcoFlow DELTA 3 Max | [No; the Max Plus is a different model](https://www.thesolarlab.com/review/ecoflow-delta-3-max) | 500 W, 11 to 60 V, 13 A, XT60i ([manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US)) | Plugged in, 13 A total = 1,560 W; idle timeout can cut off a fridge unless set to "never" |
| Dabbsson DBS2100 Pro | [Yes, one or two packs per station](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/DBS2100_Pro_User_Manual.pdf?v=1724309409) | 1,200 W, 12 to 60 V, 25 A | [TT-30](https://www.dabbsson.com/products/dbs2100pro-portable-solar-generator) |
| Jackery Explorer 2000 v2 | Not sourced; state neither way | 400 W over two ports, [200 W on one](https://www.jackery.com/es/blogs/jackery-faqs/explorer-2000-v2-basic-information) | 3 AC, no TT-30 listed |

**Makers' own runtime formulas make a useful second fact.** BLUETTI's [120 V manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf) multiplies capacity by 90% and then 85%, so 2,073.6 × 0.90 × 0.85 = 1,586 Wh before self-use, well under the 1,988 Wh CNET measured. [Jackery](https://www.jackery.com/blogs/emergency/refrigerator-blackout-survival-guide-how-to-size-set) uses 2,042 × 0.85 = 1,736 Wh, close to GearLab's 1,710. The formulas count different losses, so they cannot rank brands.

## What not to recommend, and why

**The Dabbsson as a plugged-in backup under heavy load.** TSL found it pulling [2,200 to 2,400 W from the wall](https://www.thesolarlab.com/review/dabbsson-2000l) while charging and running a load, called that a potential fire risk in older homes and judged the unit not worth the issues. powerstations.reviews marks it ["We'd skip it"](https://powerstations.reviews/power-station-test-results) for the same reason. The pick stands for a station that is charged first and then used, and the page should say so directly beside it. The 700 W default charging limit may reduce the problem, but nobody tested that, so do not present it as a fix.

**EcoFlow DELTA 3 Max as a value pick.** Even at $899 it costs about $0.56 per usable Wh [M] and has the highest idle draw measured here. **Anker C2000 Gen 2 and Jackery Explorer 2000 v2** cost about $350 more than the Dabbsson; both are sound but not the cheapest for what they deliver. The C2000's 27.4 fridge hours are the best of the four stations priced above. **Growatt, ALLPOWERS, OUKITEL, UDPOWER and ALLWEI** may be good value, but no named tester has shown what they deliver. **Dabbsson DBS2100 Pro** needs its first-run shutdown stated. **BLUETTI FridgePower** delivers the least measured energy of CNET's units with a published figure and ships in late March.

## Corrections to the current page

| Current page says | Correction |
|---|---|
| Growatt INFINITY 2000 PRO is best "for delivery in December" | December delivery is over, and nobody has measured this unit. Lead with the Dabbsson and the S2000; keep Growatt as the TT-30 and solar option |
| Title and H1 say "2000 watt" | The shopper asked about 2,000 watt **hours**. The S2000 is 2,010 Wh but only 1,500 W, so it does not fit a "2000 watt" heading |
| Dabbsson row has idle draw and efficiency but no price in its cells and no warning | Add $649, 1,870 Wh (CNET), $0.347 per usable Wh and TSL's wall-draw finding |
| EcoFlow DELTA 3 Max $949 (12-20) | Disputed today; re-read before printing |
| Jackery $999 on Amazon, last store price $1,129 | Jackery's own store also shows $999 today |
| S2000 and C2000 Gen 2 ship "Feb 23, 2027" | Anker's pages give ranges: 6 to 8 weeks for the S2000, 5 to 13 weeks for the C2000. Print the range beside any date |
| Elite 200 V2 has the lowest idle draw of "six" 2,000 W-plus stations TSL measured | 9.5 W is still the lowest found, but the count is out of date: TSL also lists the Jackery HomePower 2000 Plus v2 (about 11 W) and Pecron E2400LFP (13.6 W). Drop the number |
| Idle loss per day used as the measured ranking | Keep the column but add CNET's fridge hours: the C2000 (18 W) outlasted the Elite (9.5 W), so idle draw alone does not rank them |
| Growatt solar "12–60 V" | Could not be re-read today (HTTP 429) |

## Where the researchers disagree

| Point | Readings | Use for now |
|---|---|---|
| **EcoFlow DELTA 3 Max price** | $899 in the store feed on both the [single-model page](https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh) and the [series page](https://us.ecoflow.com/products/delta-3-max-series-portable-power-station); $949 at [PowerSized](https://powersized.com/reviews/ecoflow-delta-3-max/), 12-30 at 3:15 AM ET, and in our record of 12-28 | Unresolved. A cut later on 12-30 or a cheaper variant in the feed would both explain it. The ranking is the same either way |
| **FOSSiBOT F2400** | One note: $669 and orderable at [fossibot.com](https://www.fossibot.com/products/fossibot-f2400). Other note: $699 and unavailable at the [US store](https://us.fossibot.com/products/fossibot-f2400), US shipping from the first site unconfirmed | Leave out of the picks. Its tests are German, with the regional version not stated |
| **Anker S2000 sale end** | One note: ends Jan 3 PST. Other note: no end date on the page | Re-read; the fridge pick depends on it |
| **OUKITEL** | One note read $729 for the P2001 Plus; the other's store search returned no 2,048 Wh models | Re-read before listing |
| **Dabbsson 2000L usable Wh** | CNET 1,870; Watt Power Station's guide uses 1,887 | Use CNET's |
| **Dabbsson 2000L warranty** | [Policy page](https://www.dabbsson.com/pages/warranty-policy): 36 months plus 24 if registered. [Watt](https://wattpowerstation.com/power-stations/dabbsson-2000l/): 2 years on the manual's card, 5 on the product page | Quote the policy page, or omit |
| **DELTA 3 Max wall charge** | EcoFlow: 68 min to 80%. TSL: 68 min to 100% | Print EcoFlow's figure with attribution |
| **UDPOWER cycles** | 3,000 to 80% in the spec table; "4,000+" in the highlights of the same page | Use 3,000 to 80% |

## Re-read or leave out before publishing

| Item | Status |
|---|---|
| Dabbsson 2000L price and sale end | The [sale page](https://www.dabbsson.com/pages/new-year-sale) countdown ends 12-31, while a search summary said Dec 31 to Jan 8. Re-read on publishing day |
| Dabbsson 2000L on Amazon, $648 | One researcher recorded it; another found the listing blocked. OutletPicks showed $648 on 12-30. Re-read |
| Ship-date text at Dabbsson, Growatt, ALLPOWERS, ALLWEI, EcoFlow, Jackery | Product pages refused reads. Only the "available" flag is known, so do not print "ships now" from this report alone |
| Jackery stock | Store feed says available; PSR said pre-order on 12-29 |
| OUKITEL BP3000 at $599 | From [OutletPicks](https://www.outletpicks.com/categories/power-stations/2000wh-power-stations?show=67) only, third-party Amazon sellers; [OUKITEL's store](https://us.oukitel.com/products/oukitel-bp3000-portable-power-station) shows $999 and out of stock. If genuine it undercuts the Dabbsson on rated Wh. Check, or leave out |
| S2000 at $699.98 "with coupon" | Listed by PowerSized 12-29; the route was not found |
| EcoFlow code EFXMASAFF (about $47 off until 12-31) | Listed by [PowerSized](https://powersized.com/reviews/ecoflow-delta-3-max/), not cart-tested. Do not print |
| GearJunkie and Popular Mechanics | Both cited by ChatGPT, neither opened. Check by hand before writing "no other page states this" |
| S2000 delivered Wh on a US unit | Notebookcheck's unit was a 230 V version; no US delivered-Wh test found |
| Idle draw of the Growatt, ALLPOWERS, OUKITEL, FOSSiBOT, AFERIY P210 and DBS2100 Pro | No named measurement found |
| DELTA 3 Max cycle rating and delivered Wh | Not found; tests of the DELTA 3 Max **Plus** are a different model |
| Cycle end points for Jackery, OUKITEL and ALLPOWERS | Not confirmed; leave them out of any lifetime-cost ranking |
| Any test of these stations side by side under 100 W | None found. The break-even stays labelled as our arithmetic |

## Conclusion

"Cheapest for what you really get" has two answers because a 2 kWh station spends part of its battery on itself. The Dabbsson wins for energy used quickly and for anyone who needs a station now. The Anker wins for small loads left running, provided the shopper can wait until February and buys before the price returns to $999.99.

That makes the answer unusually sensitive to price: a $250 change in one product moves the break-even from about 87 W to about 26 W. The rebuilt page should print the formula with its date, so that a price change alters the answer openly instead of leaving a stale winner in place. The strongest later addition would be a real S2000 and Dabbsson run at about 50 W, because no source found has done it.
