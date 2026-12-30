# Power station as a gaming-PC UPS: named measurements (angle E) and the whole category, priced (angle F)

All pages were read 2026-12-30 unless a row says otherwise. Quotes are as returned by the page-reading tool, so check a quote against the live page before printing it word for word. "Table" means the "we link" table in the brief, which is read daily; no brand store was opened with a price tool.

## Oscilloscope or real-PC switchover tests by named reviewers (angle E)

### Takeaway
**Best finding: the test shoppers ask about has been done.** Three 2026 tests cut wall power to a computer drawing 528-740 W, and it kept running each time: StorageReview on the BLUETTI Elite 400 (about 740 W) and Apex 300 (about 700 W), and Back2Gaming on a gaming desktop behind the Elite 100 Mini (528 W average). A fourth, on YouTube via The Cool Down, had a gaming workstation at about 600 W on the Elite 100 Mini. None of the rival pages I could open states any of these.

**Second finding: the usual UPS is not clearly faster.** Custom PC Review measured the CyberPower CP1500PFCLCD's transfer at about 8-11 ms against its 4 ms rating. StorageReview measured several power stations at 6-9 ms.

### Cited Findings

**Real computer under load, wall power cut**

| Station | Who, date | Load | Switchover | Did it stay on? |
|---|---|---|---|---|
| BLUETTI Elite 400 | Dylan Bryan, StorageReview, 2026-11-02 | Dell T2 workstation, benchmark, about 740 W, through a Quarch power analyzer | 6 ms to battery, 14.8 ms back to wall (rated 15 ms) | Yes: "no disruption to the workstation" in either transition, two cycles |
| BLUETTI Apex 300, 120 V mode | Kevin OBrien, StorageReview, 2026-11-09 | Dell Pro Precision 9 T2, about 100 W idle and about 700 W benchmark | 16 ms at both loads (20 ms mode) | Yes: "rode through both transitions in both tests" |
| BLUETTI Elite 100 Mini | BossMac Suba, Back2Gaming, 2026-11-09, updated 11-15 | Gaming desktop, 528 W average over 30 min, peaks to 599 W, active-PFC supply | No ms figure; rated under 10 ms; capture showed "no visible dropout" | Yes: "rode through without a restart" |
| BLUETTI Elite 100 Mini | YouTube creator There's A Trick For That, reported by Vivian Tran, The Cool Down, 2026-09-06 | Gaming workstation, about 600 W, triple-monitor 4K setup | No ms figure | Yes: "Still running, no problem" |
| BLUETTI Elite 200 V2 | Dylan Dougherty, StorageReview, 2025-04-25 | Rack of servers and switches, 986 W to 1.1 kW (not a PC) | Not measured; rated 15 ms | Yes: "no reboots, instability, or other anomalies" |

- Elite 400 row — [StorageReview Elite 400](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels)
- Apex 300 row — [StorageReview Apex 300](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- Elite 100 Mini desktop row — [Back2Gaming](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/). **This was the 220-240 V Philippine version** (output read 237.4 V on battery), not the US 120 V unit.
- Elite 100 Mini workstation row — [The Cool Down](https://www.thecooldown.com/green-tech/bluetti-elite-100-mini-backup-battery-review/), which links [the video](https://www.youtube.com/watch?v=yVwxhb1Tua0). I did not watch the video. The Cool Down also says the unit shut down at 900 W in a separate load check.
- Elite 200 V2 row — [StorageReview Elite 200 V2](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review)
- Back2Gaming measured 860 Wh usable from the Elite 100 Mini and works that out to about 1 h 40 m at the 528 W game load. The 30-minute session took it from 100% to 72%. It did not test the 700 W trip point — [Back2Gaming](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/)

**Measured switchover, side by side (wall to battery)**

| Unit | Rated | Measured | Load in the test | Stayed on? | Source |
|---|---|---|---|---|---|
| BLUETTI Elite 400 | 15 ms | 6 ms | about 740 W | Yes | [StorageReview, 2026-11-02](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels) |
| EcoFlow DELTA 3 Max Plus | under 10 ms | 8 ms | Workstation, watts not given | Not stated | [StorageReview, 2025-09-30](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) |
| BLUETTI Elite 300 | 10 ms or less | 8 ms (8.25 ms back) | Workstation, about 100 W | Not stated outright | [StorageReview, 2026-08-27](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box) |
| EcoFlow DELTA 3 Plus | under 10 ms | just over 8 ms | Workstation, watts not given | Not stated | [StorageReview, 2025-01-02](https://www.storagereview.com/review/ecoflow-delta-3-plus-review) |
| EcoFlow DELTA 3 Ultra Plus | under 10 ms | 8.25 ms | Workstation, watts not given | Not stated | [StorageReview, 2025-09-30](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) |
| Jackery Explorer 2000 Plus | none listed | 8.7 ms | EPYC workstation, idle | Not stated for this unit | [StorageReview, 2023-10-27](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) |
| EcoFlow RIVER 3 Plus | under 10 ms | 9 ms | Workstation, watts not given | Not stated | [StorageReview, 2025-02-12](https://www.storagereview.com/review/ecoflow-river-3-plus-review-compa) |
| Anker SOLIX F3800 | 20 ms | 13 ms (14 ms back) | Lenovo ThinkStation P520, watts not given | Implied, not stated ("took them in stride") | [StorageReview, 2024-06-21](https://www.storagereview.com/review/anker-solix-f3800-do-we-really-need-gas-generators) |
| BLUETTI AC60 | under 20 ms | about 13.8 ms; 14.875 ms in an earlier test | EPYC workstation, idle; earlier load not given | Yes in the 2023-10 test | [StorageReview, 2023-10-27](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups); [StorageReview, 2023-03-24](https://www.storagereview.com/review/bluetti-ac60-portable-power-station-review) |
| BLUETTI AC70 | under 20 ms | about 14 ms | EPYC workstation, idle | Not stated for this unit | [StorageReview, 2023-10-27](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) |
| UGREEN PowerRoam 1200 | under 20 ms | about 15.3 ms | EPYC workstation, idle | Not stated for this unit | same page |
| BLUETTI Apex 300 (120 V mode) | 20 ms | 16 ms | about 100 W and about 700 W | Yes | [StorageReview, 2026-11-09](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups) |
| Anker SOLIX F2000 | 20 ms | about 27.4 ms (**slower than its rating**) | EPYC workstation, idle | Not stated for this unit | [StorageReview, 2023-10-27](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) |
| EcoFlow DELTA 2 | under 30 ms | about 38.5 ms (**slower than its rating**) | EPYC workstation, idle | Yes, "but just barely" | same page |
| *Conventional:* Eaton 5PX G2 | under 10 ms | 8.6 ms | EPYC workstation, idle | Not stated | same page |
| *Conventional:* CyberPower CP1500PFCLCD | 4 ms | about 8-11 ms (**slower than its rating**) | Not given | Not stated | [Custom PC Review, Sam Chen, 2017-04-30](https://www.custompcreview.com/?p=41209) |

- StorageReview's method: a Quarch mains power analysis module sits between the station and the computer, and incoming power is removed. The 2023 roundup logged at 125 µs — [StorageReview roundup](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)
- The CyberPower range covers two models together (CP1500 PFC LCD and CP1500 AVR LCD), and the page does not describe its equipment or load. It is also nine years old — [Custom PC Review](https://www.custompcreview.com/?p=41209)
- StorageReview says of units in the 13-16 ms range: "you should test your devices first before relying on it in an outage situation." It calls 38.5 ms "really pushing it for computer power supplies," and says its workstation's supply is "incredibly overbuilt" — [StorageReview roundup](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)
- **Maker caution to print beside the good results:** StorageReview reports that BLUETTI's manual says the UPS function is not intended for data servers or workstations that require a high-performance UPS. It says so for both the Elite 300 and the Elite 400 — [Elite 300](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box); [Elite 400](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels)
- Even after the Apex 300 passed, StorageReview calls a dedicated online UPS "the conservative choice" where an interrupted shutdown would be costly — [Apex 300](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- The AFERIY P180Pro kept two mini PCs running when the mains plug was pulled. Its 10 ms figure has no instrument named, so treat it as a rating — [igor'sLAB, Tim Kutzner, 2026-08-20](https://www.igorslab.de/en/aferiy-p180pro-power-station-review/)
- LANOC's Anker SOLIX C2000 Gen 2 review "took over power immediately" with a refrigerator; no PC and no ms figure — [LANOC](https://lanoc.org/review/other/anker-solix-c2000-gen-2?start=3)

**Measured usable energy, for the runtime column**

| Unit | Rated | Delivered | Source |
|---|---|---|---|
| BLUETTI Elite 400 | 3,840 Wh | 3,070 Wh | [StorageReview](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels) |
| BLUETTI Elite 300 | 3,014 Wh | 2,670 Wh | [StorageReview](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box) |
| EcoFlow DELTA 3 Ultra Plus | 3,072 Wh | 2,610 Wh | [StorageReview](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) |
| BLUETTI Elite 200 V2 | 2,073.6 Wh | 1,910 Wh | [StorageReview](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review) |
| EcoFlow DELTA 3 Max Plus | 2,048 Wh | 1,640 Wh | [StorageReview](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) |
| BLUETTI AC180 | 1,152 Wh (brief) | 1,030 Wh at 350 W | [StorageReview, 2023-05-26](https://www.storagereview.com/review/bluetti-ac180-portable-power-station-review) |
| EcoFlow DELTA 3 Plus | 1,024 Wh | 910 Wh | [StorageReview](https://www.storagereview.com/review/ecoflow-delta-3-plus-review) |
| BLUETTI Elite 100 Mini | 1,004.8 Wh | 860 Wh (230 V-region unit) | [Back2Gaming](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/) |

### Inferences
- On the one station tested at two loads (Apex 300), load did not change the switchover: 16 ms at 100 W and at 700 W. What load changes is how long the PC's own supply can wait. Do not extend this to other models.
- The Apex 300 result (16 ms, PC stayed on at about 700 W) shows that our page's 14.1 ms window belongs to the one PSU tested. A slower switchover is a risk, not a certain reboot. The page should not present a negative margin as a failure.
- Ratings mislead in both directions: the Elite 400 (rated 15, measured 6) and F3800 (rated 20, measured 13) beat theirs; the F2000, DELTA 2 and CP1500PFCLCD missed theirs. This supports ranking measured units above rated-only ones.
- Most StorageReview figures came from an idle or lightly loaded computer. Only the Elite 400 and Apex 300 have both a measured time and a gaming-size load.

### Gaps
- I found no measured switchover for the Anker SOLIX C1000 Gen 2, C2000 Gen 2 or S2000, BLUETTI Elite 100 V2, Elite 200 V2 or AC180, EcoFlow DELTA 3 or DELTA 3 Classic, or Jackery Explorer 1000 v2 or 2000 v2. StorageReview's AC180, Elite 200 V2 and [DELTA 2 Max](https://www.storagereview.com/review/ecoflow-delta-2-max-portable-power-station-review) reviews give ratings only.
- I found no test naming the GPU, and none of a US 120 V gaming desktop with a published ms figure. The StorageReview machines are workstations.
- **Do not use without the original:** an unnamed-author page credits Hobotech with C1000 (first generation) 18-22 ms, AC180 22-24 ms, DELTA 2 32-38 ms at 1 kW, DELTA Pro 3 14-18 ms and Explorer 1000 v2 19-26 ms — [WhatPowerFor, 2026-05-11](https://whatpowerfor.pages.dev/guides/ups-switchover-explained/). I did not find Hobotech's own figures.
- A BLUETTI forum thread titled "Elite 30v2 UPS switching time increases above certain load?" could matter for load dependence, but the forum page would not load.

## Every model named, priced, with the one reason it loses (angle F)

### Takeaway
**At a gaming-size load, no US-priced station we link has both a measured switchover and a documented loaded PC test.** The EcoFlow DELTA 3 Plus ($719, no ship delay in the table) has the measured time. The BLUETTI Elite 100 mini ($379.05 with our code, ships Jan 19, 2027) has the two gaming-PC tests, but only 700 W of output.

### Cited Findings

**Who names what**
- ChatGPT's saved answer names no model. It showed no catalog cards, and at the end asks about "EcoFlow, Anker SOLIX, Bluetti, Jackery, etc." It advises 10 ms or less, at least 1,000 W, and a dedicated UPS as "the safer choice" (source: brief, chat pl-050, 2026-11-07).
- Our current table names eight: DELTA 3 Plus, Elite 300, C1000 Gen 2, Elite 100 V2, DELTA 3 Classic, Elite 200 V2, Jackery Explorer 2000 v2, AC180 (source: brief).
- Rival pages add UDPOWER S1200 and S2400, OUPES Mega 1, ALLPOWERS S2000 Pro, ALLWEI PPS1200-3, Growatt INFINITY 2000, Segway Cube 2000, OSCAL PowerMax 1800 SE and 6000, several Jackery models, RIVER 3 Plus and Elite 30 V2 (sources in the rival-page section).

**Stations in our "we link" table (price and ship date from the brief, with its read date)**

| Station | Price | Stock / ship date | Switchover evidence | The one reason it loses |
|---|---|---|---|---|
| EcoFlow DELTA 3 Plus | $719.00 (12-28) | No ship date in the table; in stock 12-24 per our current page | Just over 8 ms measured | 1,024 Wh: 1.8 h at 500 W (910 ÷ 500) |
| BLUETTI Elite 100 mini | $399.00; $379.05 with DEALECTRIC (12-28) | Ships Jan 19, 2027 | Two PC tests, no ms | 700 W total output; a flagship PC plus monitor can exceed it |
| BLUETTI Elite 300 | $1,299.00; $1,234.05 with DEALECTRIC (12-28/29) | Ships early Feb 2027 | 8 ms measured at about 100 W | Price and wait |
| EcoFlow DELTA 3 Ultra Plus | $1,699.00 (12-30) | No ship date in the table | 8.25 ms measured | Highest price here |
| BLUETTI Elite 200 V2 | $949.00; $901.55 with DEALECTRIC (12-30/28) | Ships late Jan 2027 | 15 ms rated; carried a 1 kW server rack | Slowest rating of the new BLUETTIs, never measured |
| Anker SOLIX C1000 Gen 2 | $579.99 (12-30) | Ships Feb 16, 2027 | Under 10 ms rated | Seven-week wait and no independent figure |
| BLUETTI Elite 100 V2 | $549.00; $521.55 with DEALECTRIC (12-28) | Ships Jan 20, 2027 | 10 ms rated | No independent figure |
| EcoFlow DELTA 3 Classic | $529.00; $510.00 in cart (12-28) | No ship date in the table | 10 ms rated | No independent figure; EcoFlow itself allows only 2 ms of margin at full load |
| EcoFlow DELTA 3 | $629.00 (12-28) | Ships mid-Jan 2027 | None found | Costs more than the Classic, with no measurement |
| EcoFlow DELTA 3 Max | $949.00 (12-28) | No ship date in the table | Under 10 ms rated | The measured unit is the Max **Plus**, a different model |
| Anker SOLIX S2000 | $749.99 (12-30) | Ships Feb 23, 2027 | None found | 1,500 W and an eight-week wait |
| Anker SOLIX C2000 Gen 2 | $999.99 (12-30) | Ships Feb 23, 2027 | Fridge test only | Wait, and no PC test |
| ALLPOWERS S2000 Pro | $664.05; $597.65 with DEALECTRIC10 (12-28) | No ship date in the table | Under 15 ms, per a rival page | NMC battery, slower rating |
| BLUETTI Elite 30 V2 | $299.99; $285.00 with DEALECTRIC (12-30/29) | Ships early Jan 2027 (Light Gray) | 10 ms or less, per a rival page | 288 Wh: minutes, not hours, at gaming load |
| Jackery Explorer 2000 v2 | $999 on Amazon (12-24, our current page) | Not read | Under 20 ms rated | Slowest rating among current models |
| BLUETTI AC180 | Last $549 (12-24, our current page) | Sold out, no date (12-26) | 20 ms rated | Not for sale |

- EcoFlow's own blog calls the DELTA 3 Classic a "standby UPS with a 10 ms transfer time" and lists the DELTA 3 Max as "Under 10 ms". It says a 10 ms gap leaves 2 ms against Intel's 12 ms full-load minimum, and "Neither unit is a zero-gap UPS" — [EcoFlow blog, 2026-12-21](https://www.ecoflow.com/us/blog/pure-sine-wave-battery-backup)
- ALLPOWERS S2000 Pro rating — [Voltage Basics](https://voltagebasics.com/5-best-portable-power-station-for-people-who-need-a-ups-for-their-computer/). Elite 30 V2 rating — [Power Station Advisor](https://powerstationadvisor.com/can-a-power-station-run-a-gaming-pc/)

**Tested stations not in the table's price list**

| Station | Price and where read | The one reason it loses |
|---|---|---|
| BLUETTI Elite 400 | $1,399 at review, 2026-11-02 ([StorageReview](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels)); needs a current price | Best evidence of all, but far more battery and money than a PC needs |
| BLUETTI Apex 300 | $1,499 at review, list $1,699, 2026-11-09 ([StorageReview](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)); needs a current price | 16 ms, the slowest of the 2026 tests |
| UDPOWER S1200 | $399.99 as shown on [UDPOWER's page](https://udpwr.com/blogs/portable-power-station-knowledge/gaming-pc-backup-power) | Under 10 ms is a maker claim only |
| UDPOWER S2400 | $799.99, same page | Maker claim only |
| OSCAL PowerMax 1800 SE | $479.98 on [Eco Solar Kits](https://ecosolarkits.com/blogs/guides/can-a-power-station-run-a-gaming-pc) | 10 ms rated, no test found |
| Jackery HomePower 1000 v2 | $649, same page | Under 10 ms rated, no test found |
| Jackery Explorer 1000 v2 | $559, same page | That page says no switchover is published |

**Conventional UPS units a gamer would buy instead**

| UPS | Price today | Output | Transfer time | Runtime | The one reason it loses |
|---|---|---|---|---|---|
| CyberPower CP1500PFCLCD | $239.95 at Amazon and AVADirect (AVADirect ships in 3-5 days) | 1,500 VA / 1,000 W, sine wave | 4 ms rated; about 8-11 ms measured by Custom PC Review | 10 min at half load, 2.5 min at full | Minutes of runtime |
| APC Back-UPS Pro Gaming BGM1500B | $284.61 at Amazon | 1,500 VA / 900 W, sine wave | Not on a page I opened | Not on a page I opened | Minutes of runtime, less output than the CyberPower |
| APC Back-UPS Pro BR1500MS2 | $339.99 at Markertek, in stock | 1,500 VA / 900 W, sine wave | 8 ms typical, 10 ms maximum | About 17 min at 280 W (Pura Vida) | Costs $100 more than the CyberPower for 100 W less |
| GoldenMate 1000VA/800W lithium | Not read | 800 W | Not found | About 28 min at about 435 W while gaming (GamingTrend) | No sourced price or transfer time |

- CP1500PFCLCD — [Amazon](https://www.amazon.com/dp/B00429N19W); [AVADirect](https://www.avadirect.com/PFC-Sinewave-CP1500PFCLCD-1500-VA-1000-W-Sine-Wave-Tower-UPS/Product/4314891), whose title says 900 W while its spec table says 1,000 W; [Custom PC Review](https://www.custompcreview.com/?p=41209)
- BGM1500B — [Amazon](https://www.amazon.com/dp/B0C4R5JK74); output and waveform from [Schneider's BGM1500-US page](https://www.se.com/us/en/product/BGM1500-US). Dell lists the white BGM1500-US at $413.27, limited stock — [Dell](https://dell.com/en-us/shop/apc-back-ups-pro-for-gaming-1500va-900w-tower-120v-10x-nema-5-15r-outlets-rgb-lights-pure-sine-wave-arctic-white/apd/ad019211/power-cooling-data-center-infrastructure)
- BR1500MS2 — [Markertek](https://www.markertek.com/product/apc-br1500ms2/apc-br1500ms2-back-ups-pro-1500va-sinewave-power-supply-10-outlets-2-usb-charging-ports-avr-lcd); runtime from [Pura Vida by Brandt, 2026-06-19](https://www.puravidabybrandt.com/?p=74926)
- Pura Vida reports the CP1500PFCLCD running a Ryzen 9 / RTX 4070 PC for 6 min 40 s at 480 W — [same page](https://www.puravidabybrandt.com/?p=74926)
- GoldenMate — [GamingTrend, Joe Morgan, 2026-02-16](https://gamingtrend.com/reviews/goldenmate-1000va-800w-8-outlet-ups-review/), RTX 2080 tower with two monitors; the 800 W rating is in the review's title

### Inferences
- Runtime is the honest reason to choose a station. At about 480-500 W: CP1500PFCLCD 6 min 40 s (Pura Vida, one test) against 1.8 h for the DELTA 3 Plus (910 Wh ÷ 500 W). The price gap is $479.05 ($719.00 − $239.95).
- The Elite 100 mini is the closest on price to a UPS: $139.10 more than the CP1500PFCLCD ($379.05 − $239.95), for about 1.7 h at 500 W (860 ÷ 500, from the 230 V-region unit).
- If a safe shutdown is all the shopper needs, the CP1500PFCLCD is the cheaper answer, and the page should say so.

### Gaps
- Amazon prices came from the project's `amzcheck.py`, which takes the first price on the listing. Seller and stock were not read. It sends a browser user agent by default. The BR1500MS2 listing (B08GRY1W93) came back blocked and was not retried.
- No current price for the Elite 400 or Apex 300: neither is priced in the table, and brand stores were off limits. An Apex 300 commit in this repo (70d7e1bf9) says $1,699.
- No price read for the DELTA 3 Max Plus, RIVER 3 Plus, F3800, F2000, Explorer 2000 Plus, DELTA 2, AC60, AC70 or PowerRoam 1200. They are here for their measurements.
- OUPES Mega 1, ALLWEI PPS1200-3, Growatt INFINITY 2000 and Segway Cube 2000 are named by Voltage Basics without prices; I did not price them.

## Rival pages: what each states, its date, what it leaves out

### Takeaway
**The brief's list of pages ChatGPT found is empty**, so there are no "cited rival pages" on record. These are pages my own searches returned for the question. Only ComputingForGeeks collects measured switchover times, and none I could open reports a loaded PC surviving a power cut.

### Cited Findings

| Page | Date | What it states | What it leaves out |
|---|---|---|---|
| [ComputingForGeeks, Power Station vs UPS for a Homelab](https://computingforgeeks.com/power-station-vs-ups-homelab/) (Valentine Cheronoh) | Updated 2026-12-29 | **The strongest rival.** StorageReview's figures for seven units, including DELTA 3 Plus and RIVER 3 Plus; PSU hold-up from Intel, Seasonic and Hwbusters; says it found no independent C1000 Gen 2 figure | Elite 300, Elite 400 and Apex 300 results; any PC staying on or dropping; the CyberPower measured at 8-11 ms (gives only the 4 ms rating) |
| [StorageReview roundup](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) (Kevin OBrien) | 2023-10-27 | Seven units measured on one workstation | Any current model, prices, a loaded test (the PC was idle) |
| [EcoFlow, UPS for Gaming PC](https://www.ecoflow.com/us/blog/ups-for-gaming-pc) | 2026-07-03 | DELTA 3 Classic, 10 ms, 1,800 W; gaming PC wattage ranges | PSU hold-up, capacity, price, any test |
| [UDPOWER, gaming PC backup power](https://udpwr.com/blogs/portable-power-station-knowledge/gaming-pc-backup-power) (Zachary William) | 2026-08-14 | S1200 and S2400 with prices; calculated runtimes from 250 W to 1,000 W | PSU hold-up, any test, any rival station's switchover |
| [Eco Solar Kits](https://ecosolarkits.com/blogs/guides/can-a-power-station-run-a-gaming-pc) (Serhii Dovzhenko) | 2026-12-26 | Eight priced stations with rated switchover | Hold-up in ms, any test; it sells every pick |
| [Power Station Advisor](https://powerstationadvisor.com/can-a-power-station-run-a-gaming-pc/) (PSA Team) | Shows 2026-12-08 and 2026-03-01 | 10 ms or less advised; "roughly 10 to 20 milliseconds" of PSU ride-through, unsourced | Prices, any switchover test |
| [Voltage Basics](https://voltagebasics.com/5-best-portable-power-station-for-people-who-need-a-ups-for-their-computer/) (Emma Louise) | Shows 2026-10-16 and 2026-08-31 | Five picks; says they are judged from listed specs, not hands-on testing | Prices, switchover for three of the five, hold-up |
| [Lexave Brew, best UPS for gaming PC](https://lexavebrew.com/best-ups-for-gaming-pc/) (Julian Mercer) | 2026-04-20 | Eight conventional UPS units | Transfer times, prices, any power station |

### Inferences
- Facts I did not see on any rival page I opened: the loaded-PC results (Elite 400 at 740 W, Apex 300 at 700 W, Elite 100 Mini at 528 W), and the CyberPower's measured 8-11 ms next to stations at 6-9 ms. StorageReview's own reviews state the first set one model at a time.

### Gaps
**Unsourced (looked for, could not read)**
- Refused, not retried: LTT Labs "UPS considerations" (403), AppleInsider DELTA 3 Ultra Plus (403; a search summary says its UPS test with a workstation worked), Android Authority C1000 Gen 2 (403), inkl copy of TechRadar's Elite 100 V2 review (403), TechPowerUp CTECHi ST2000 (403), B&H, Newegg, CDW, SHI, Micro Center, Adorama and Atlas RFID (403), CyberPower's site (405 on one address, a timeout on another), Altex and Creation Networks (429).
- Timed out or failed on both tries: Anker SOLIX "best power station gaming PC UPS", TechRadar Elite 100 V2 (a search summary says it tested the 10 ms claim), PC Gamer's UPS guide (one copy loaded with no article text), Apollo Maniacs RIVER 3 Plus with an RTX 3060 PC, ARRL's October 2025 CyberPower and APC review, Trusted Reviews C1000 (error 530; a search summary says its PC and NAS stayed on).
- Failed on one try: Staples, Walmart, Best Buy, and a second Anker blog ("can I use a power station as a UPS"). Growatt's gaming UPS page redirects to its store, so I did not open it.
