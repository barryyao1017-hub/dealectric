# Window air conditioners and power stations made comparable: real watts, usable Wh, hours, solar (angles A Normalise, B Derive)

All pages were read 2026-12-30 or 2026-12-31. US models. Prices and ship dates marked "brief" come from the project brief's own table (Dealectric's store reads and cart tests of 12-26 to 12-30); no store was read for these notes. "My arithmetic" marks every derived figure.

## What does each window unit really draw? (watts, CEER, start behaviour, by size)

### Takeaway
**The yellow label gives the right watts for a fixed-speed window AC and too few for an inverter one.** On Frigidaire's own sheets, BTU ÷ CEER lands within 1% of rated watts for fixed-speed units, but inverter units are rated 29% to 40% above it. The federal CEER method for inverter units averages in milder weather: only 8% of the weighting is the 95 °F test. On a hot afternoon, use the "Watts (Cool)" line, not the label.

### Cited Findings

**Table A1. Label watts against the rated watts (angle A).** Label watts = BTU ÷ CEER (my arithmetic).

| Window unit | Compressor | BTU | CEER | Label watts | Rated cooling watts / amps | Gap | Source |
|---|---|---|---|---|---|---|---|
| Frigidaire FFRA051WA1 / WAE | fixed (basis below) | 5,000 | 11.0 | 455 | 450 W / 4.6 A | -1% | [Frigidaire sheet, 07/23](https://static.pcrichard.com/docs/FFRA051WA1_Specifications-Sheet_01.pdf) |
| Frigidaire FHWC054WB1 | fixed (basis below) | 5,000 | 12.1 | 413 | 410 W / 4 A | -1% | [Frigidaire sheet, 10/22](https://static.pcrichard.com/docs/FHWC054WB1_Specifications-Sheet_01.pdf) |
| LG LW5016 (2016) | fixed (basis below) | 5,000 | 11.0 | 455 | 440 W / 4.1 A | -3% | [LG sheet](https://www.lg.com/us/support/products/documents/LW5016%20Spec%20Sheet.pdf) |
| LG LW8023HRSM (cools and heats) | fixed (basis below) | 7,600 | 11.3 | 673 | 670 W / 6.3 A | 0% | [LG sheet, 7/19/23](https://www.lg.com/us/support/products/documents/LW8023HRSM_spec_sheet.pdf) |
| Frigidaire FHWW102WCE | fixed (basis below) | 10,000 | 10.9 | 917 | 905 W / 9.4 A | -1% | [Frigidaire sheet, 08/22](https://frigidaire.bynder.com/m/1876bec6c968e966/original/FHWW102WC_EN-pdf.pdf) |
| Frigidaire Gallery GHWW085TE1 | **inverter** | 8,000 | 15 | 533 | **690 W** / 8.8 A | **+29%** | [Frigidaire sheet, 02/25](https://static.pcrichard.com/docs/GHWW085TE1_Specifications-Sheet_01.pdf) |
| Frigidaire Gallery GHWW105TE1 | **inverter** | 10,000 | 15.0 | 667 | **870 W** / 10.2 A | **+31%** | [Frigidaire sheet, 02/25](https://static.pcrichard.com/docs/GHWW105TE1_Specifications-Sheet_01.pdf) |
| Frigidaire Gallery GHWW125TE1 | **inverter** | 12,000 | 15.0 | 800 | **1,120 W** / 12 A | **+40%** | [Frigidaire sheet, 02/25](https://static.pcrichard.com/docs/GHWW125TE1_Specifications-Sheet_01.pdf) |
| Midea U MAW08V1QWT | **inverter** | 8,000 | 15 | 533 | **710 W** / 8.78 A | **+33%** | [The Gadgeteer, Kenneth Woodham, 2024-07-04](https://the-gadgeteer.com/2024/07/04/midea-8000-btu-u-shaped-air-conditioner-review-why-hasnt-someone-done-this-sooner/) (spec table, not a measurement) |

- "Fixed" basis: these sheets do not say "inverter" and list a plain or unnamed compressor. The LG sheets say "Rotary". The makers do not print "fixed-speed", so this is my reading.
- Exception: LG's 2019 inverter LW1019IVSM (9,500 BTU, CEER 13.8) lists 660 W, 4% under its label figure of 688 W, but also "Rated Amps 11.5". I did not use its watts — [LG sheet](https://www.lg.com/us/support/products/documents/LW1019IVSM.pdf)

**Table A2. Independent check: one hour at full blast on a watt meter.** GearLab ran each unit "at its highest power and fan speed settings for one hour" — [GearLab, Austin Palmer, updated 2026-03-26](https://www.techgearlab.com/topics/electronics/best-window-air-conditioner). Label watts and gap are my arithmetic.

| Unit | BTU / CEER | Label watts | Measured in 1 h | Gap |
|---|---|---|---|---|
| Midea MAW08HV1CWT (inverter) | 8,000 / 14.5 | 552 | 0.67 kWh | +21% |
| Windmill 8K with Whisper Tech | 8,000 / 15 | 533 | 0.72 kWh | +35% |
| LG LW1022FVSM (inverter) | 10,000 / 15 | 667 | 0.72 kWh | +8% |
| BLACK+DECKER BD08WT6 | 8,000 / 10.9 | 734 | 0.70 kWh | -5% |
| LG LW6017R | 6,000 / 11.3 | 531 | 0.42 kWh | -21% |
| Frigidaire FHWC054TE1 | 5,000 / 11 | 455 | 0.47 kWh | +3% |
| GE AWCS05BWA | 5,000 / 11 | 455 | 0.45 kWh | -1% |
| Midea MAW05M1BWT | 5,000 / 11 | 455 | 0.40 kWh | -12% |
| Frigidaire FFRA051WAE | 5,000 / 11 | 455 | 0.40 kWh | -12% |

- At full blast the 8,000 BTU inverter units used 0.67 to 0.72 kWh, against 0.70 for the CEER 10.9 BLACK+DECKER. An inverter saves nothing in that hour; the saving comes when it slows down. GearLab says inverter units may use less in real use than this test shows (same page).

**Why the label is low for inverter units (DOE test procedure, 86 FR 16446)**
- Inverter units are tested at 95, 92, 87 and 82 °F outdoors: full speed at the first two, then intermediate, then low — [DOE final rule, 2021-03-29](https://www.govinfo.gov/content/pkg/FR-2021-03-29/html/2021-05415.htm)
- Weights: "0.08 for test condition 1, 0.20 for test condition 2, 0.33 for test condition 3, and 0.39 for test condition 4" (same rule). So 72% of the weighting is at reduced compressor speed.
- The resulting adjustment is applied to an inverter unit's result "only at the high-temperature test condition to provide a comparison to the single-speed CEER metric" (same rule).
- Low speed is defined as 47 to 57 percent of full cooling capacity (same rule).
- The yearly kWh uses "750 annual operating hours in cooling mode" (same rule). Check: 8,000 ÷ 15 × 750 ÷ 1,000 = 400 kWh, which is what ENERGY STAR lists for the MAW08V1QWT — [ENERGY STAR data](https://data.energystar.gov/resource/5xn2-dv4h.csv)

**What is on sale now**
- All 633 room air conditioners in ENERGY STAR's certified list have a variable-speed compressor. Median CEER for 115 V window units: 14.4 at 5,000 BTU (24 listings), 15.0 at 8,000 (100), 15.0 at 10,000 (99), 15.0 at 12,000 (114) — [ENERGY STAR data](https://data.energystar.gov/resource/5xn2-dv4h.csv), my count
- Units made or imported from May 26, 2026 must reach CEER 13.1 (under 6,000 BTU), 13.7 (6,000 to 7,900) or 16.0 (8,000 to 19,900), for cooling-only units with louvered sides — [DOE final rule, 2023-05-26](https://www.govinfo.gov/content/pkg/FR-2023-05-26/html/2023-10287.htm)
- DOE modelled the 16.0 level on variable-speed compressors, and says the best single-speed compressor can reach the level below it (same rule).

**Start behaviour**
- BLUETTI's FAQ, as cited by StorageReview, warns that motor and compressor devices "can draw two to four times their rated power at startup" — [StorageReview, 2026-08-27](https://www.storagereview.com/review/bluetti-elite-300-review)
- Frigidaire lists "Low Voltage Start-up: Yes" on every sheet above, fixed and inverter, but no starting watts (sheets above).

### Inferences
- **Watts to plan on, compressor flat out:** 5,000 BTU fixed 450 W; 8,000 fixed 670 W, inverter 690 to 710 W; 10,000 fixed 905 W, inverter 870 W; 12,000 inverter 1,120 W. The 8,000 fixed figure is from a 7,600 BTU LG.
- **Wh per hour for an inverter at half cooling** = 0.5 × BTU ÷ CEER: 5,000 → 174; 8,000 → 267; 10,000 → 333; 12,000 → 400. This is my model: it applies the label's average efficiency at a load near DOE's low speed. It is not a measurement.
- **Worst-case start for a fixed-speed unit at 4×:** 450 × 4 = 1,800 W; 670 × 4 = 2,680 W; 905 × 4 = 3,620 W.
- A window AC of 8,000 BTU or more made since May 26, 2026 is almost certainly an inverter. Older stock can still be fixed-speed.

### Gaps
- No starting amps or locked-rotor figure found for any named window unit.
- No rated cooling watts found for a 5,000 BTU inverter unit, so its flat-out draw is unknown; 347 W (5,000 ÷ 14.4) is only its label average.
- No fixed-speed 12,000 BTU sheet was read.
- Midea's product page and the manual copy fetched gave no readable rated watts; the 710 W is second-hand.
- GE PWDV08 (695 W) and PWDV12 (1,060 W) appeared only in search results for A&J Madison, whose site returned 403 on another page; not used.
- An owner's meter readings for the 8,000 BTU Midea U (about 250 to 500 W) appeared only in search results; the DIY Solar Forum thread returned 403. RTINGS' power data did not appear in the text I got.
- No later DOE notice changing the May 26, 2026 date turned up, but I did not read the 2026 CFR text.

## Per station: usable Wh, output, surge, idle draw, solar input

### Takeaway
Stations with the same 2,048 Wh on the box deliver about 1,618 to 1,905 Wh from the AC outlets on one tester's efficiency figures. Idle draw runs from about 6 W to 27 W.

### Cited Findings

**Table A3.** Usable Wh = rated Wh × measured efficiency (my arithmetic), except the two marked "delivered", which are measured Wh.

| Station | Rated Wh | Efficiency | Usable Wh | Continuous / surge | Idle draw | Solar input | Source |
|---|---|---|---|---|---|---|---|
| Anker SOLIX S5000 | 5,024 | 91.4% | 4,592 | 4,500 W / 8,000 W (brief) | 8.8 W at 120 V, 13.7 W at 240 V | 3,000 W | [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-s5000) |
| EcoFlow DELTA Pro 3 | 4,096 | 93% | 3,790 delivered | 4,000 / 8,000 W | see Gaps | 2,600 W | [GearLab, Kenji Mowrey, 2026-01-13](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-delta-pro-3) |
| EcoFlow DELTA 3 Ultra Plus | 3,072 | ~85% | 2,610 delivered | 3,600 / 7,200 W | see Gaps | 1,600 W | [StorageReview, Dylan Dougherty, 2025-09-30](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) |
| BLUETTI Elite 300 | 3,014.4 | ~86% | 2,592 | 2,400 W / 3,900 W reached in test | ~15 W | 1,200 W | [The Solar Lab](https://www.thesolarlab.com/review/bluetti-elite-300) |
| EcoFlow DELTA 3 Ultra | 3,072 | ~82% | 2,519 | 3,600 W / no figure | ~22 W | 800 W | [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-ultra) |
| BLUETTI Apex 300 | 2,764.8 | ~85% | 2,350 | 3,800 W / no figure | ~20 W | 2,400 W | [The Solar Lab](https://www.thesolarlab.com/review/bluetti-apex-300) |
| BLUETTI Apex 200 | 2,560 | 90% | 2,304 | 3,200 W / over 3,600 W in test | 12.8 W | 3,000 W | [The Solar Lab](https://www.thesolarlab.com/review/bluetti-apex-200) |
| BLUETTI Elite 200 V2 | 2,073.6 | 94% | 1,949 | 2,600 W / held 3,000 W for over 2 min | 9.5 W | 1,000 W | [The Solar Lab](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) |
| Dabbsson 2000L | 2,048 | ~93% | 1,905 | 2,200 W / surge "wasn't great" | 26 W | 800 W | [The Solar Lab](https://www.thesolarlab.com/review/dabbsson-2000l) |
| Jackery Explorer 2000 v2 | 2,042 | 90% | 1,838 | 2,200 W / ~3,100 W short bursts | ~17 W | 400 W | [The Solar Lab](https://www.thesolarlab.com/review/jackery-explorer-2000-v2-review) |
| Anker SOLIX S2000 | 2,010 | 91% | 1,829 | 1,500 W / 3,000 W (brief) | ~6 W | 400 W | [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-s2000) |
| Anker SOLIX C2000 Gen 2 | 2,048 | ~89% | 1,823 | 2,400 W / up to 6,000 W short bursts | ~18 W | 800 W | [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2) |
| EcoFlow DELTA 3 Max | 2,048 | 79% | 1,618 | 2,400 W / no figure | ~27 W | 500 W | [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-max) |

- Elite 300 cross-check: StorageReview's meter showed 2.67 kWh delivered, 3% above the 2,592 Wh used here — [StorageReview](https://www.storagereview.com/review/bluetti-elite-300-review)
- BLUETTI's "Power Lifting" 4,800 W on the Elite 300 is for resistive loads only, so it is not start-up headroom for an AC (same StorageReview page).
- **Lower loads can deliver less.** The European C2000 Gen 2 gave about 1,600 Wh at 200 W and about 1,850 Wh at 1,800 W — [Notebookcheck, Marcus Schwarten, 2026-02-24](https://www.notebookcheck.net/11-6-kg-lighter-than-its-predecessor-Powerstation-Anker-Solix-C2000-Gen-2-review.1233558.0.html)
- The one air-conditioner run found: an S5000 (reported as a pre-release unit) ran a **portable** air conditioner at about 1 kW for more than four hours — [pv magazine USA, Andrew Riha, 2026-10-28](https://pv-magazine-usa.com/2026/10/28/anker-solix-s5000-deep-dive-review-5-kwh-on-wheels-tested-through-a-real-power-outage/). That article puts idle loss at roughly 10 W and delivered energy at 4.87 kWh per the app, above the 4,592 Wh used here.

**Price and shipping (brief)**

| Station | Price through our link | Ships |
|---|---|---|
| Anker SOLIX S5000 | $2,999.99 | pre-order, Apr 13, 2027 |
| EcoFlow DELTA 3 Ultra Plus | $1,699 | no pre-order flag |
| BLUETTI Elite 300 | $1,234.05 with code | pre-order, early Feb 2027 |
| BLUETTI Apex 200 | $1,329.05 with code | pre-order, early Mar 2027 |
| BLUETTI Elite 200 V2 | $901.55 with code | pre-order, late Jan 2027 |
| Anker SOLIX S2000 | $749.99 | pre-order, Feb 23, 2027 |
| Anker SOLIX C2000 Gen 2 | $999.99 | pre-order, Feb 23, 2027 |
| EcoFlow DELTA 3 Max | $949 | no pre-order flag |
| Growatt INFINITY 2000 PRO | $799 | no pre-order flag |

- The brief records the DELTA 3 Ultra as sold out at EcoFlow's US store (read 2026-12-29).
- GearLab says EcoFlow discontinued the DELTA Pro 3 in December 2026 (page above).

### Inferences
- With a fixed-speed AC that cycles, idle draw counts while the compressor rests. Over 8 h with 40% rest, 27 W costs 86 Wh and 6 W costs 19 Wh: small next to the compressor.
- Worst-case 4× start (previous section): a 5,000 BTU fixed unit at 1,800 W fits every surge figure in the table. A 10,000 BTU fixed unit at 3,620 W exceeds the figures shown for the Elite 200 V2, Jackery 2000 v2 and S2000.

### Gaps
- Growatt INFINITY 2000 PRO: no named efficiency, idle or delivered-Wh test. At 79 to 94% (the range above) it would give 1,618 to 1,925 Wh.
- EcoFlow TITAN 5000 line: BackupPowerHub had found no independent review as of 2026-11-18; its 4,265 Wh usable is a calculation — [BackupPowerHub](https://backuppowerhub.com/?p=14257)
- No idle figure from an opened review for the DELTA Pro 3 or DELTA 3 Ultra Plus.
- Most Solar Lab pages show no author, date or test load, and some do not say whether the AC outlets were on for the idle reading.

## Hours of cooling per pairing, and which station lasts a night (8 h)

### Takeaway
**With the compressor flat out, no 2 or 3 kWh station here lasts a night on any window unit.** With the compressor working about half the time, the 2.5 to 3 kWh stations get through 8 hours on a 5,000 BTU fixed unit or an 8,000 BTU inverter; the 2 kWh stations fall 1 to 2 hours short. A 12,000 BTU inverter needs 4 to 5 kWh even at half load.

### Cited Findings
Inputs are the sourced figures above; every result is my arithmetic (angle B).

**Table B1. Compressor flat out: hours = usable Wh ÷ rated watts**

| Station | 5,000 fixed, 450 W | 8,000 fixed, 670 W | 8,000 inverter, 710 W | 10,000 fixed, 905 W | 10,000 inverter, 870 W | 12,000 inverter, 1,120 W |
|---|---|---|---|---|---|---|
| Anker SOLIX S5000 | 10.2 | 6.9 | 6.5 | 5.1 | 5.3 | 4.1 |
| EcoFlow DELTA Pro 3 | 8.4 | 5.7 | 5.3 | 4.2 | 4.4 | 3.4 |
| EcoFlow DELTA 3 Ultra Plus | 5.8 | 3.9 | 3.7 | 2.9 | 3.0 | 2.3 |
| BLUETTI Elite 300 | 5.8 | 3.9 | 3.7 | 2.9 | 3.0 | 2.3 |
| EcoFlow DELTA 3 Ultra | 5.6 | 3.8 | 3.5 | 2.8 | 2.9 | 2.2 |
| BLUETTI Apex 300 | 5.2 | 3.5 | 3.3 | 2.6 | 2.7 | 2.1 |
| BLUETTI Apex 200 | 5.1 | 3.4 | 3.2 | 2.5 | 2.6 | 2.1 |
| BLUETTI Elite 200 V2 | 4.3 | 2.9 | 2.7 | 2.2 | 2.2 | 1.7 |
| Dabbsson 2000L | 4.2 | 2.8 | 2.7 | 2.1 | 2.2 | 1.7 |
| Jackery Explorer 2000 v2 | 4.1 | 2.7 | 2.6 | 2.0 | 2.1 | 1.6 |
| Anker SOLIX S2000 | 4.1 | 2.7 | 2.6 | 2.0 | 2.1 | 1.6 |
| Anker SOLIX C2000 Gen 2 | 4.1 | 2.7 | 2.6 | 2.0 | 2.1 | 1.6 |
| EcoFlow DELTA 3 Max | 3.6 | 2.4 | 2.3 | 1.8 | 1.9 | 1.4 |

Example: Elite 300 on a 5,000 BTU unit = 2,592 ÷ 450 = 5.8 h.

**Table B2. A night's sleep. Bold = 8 h or more.**
- Average watts allowed for 8 h = usable Wh ÷ 8.
- Fixed-speed, compressor on 60% of the time: hours = rated Wh ÷ (0.6 × watts ÷ efficiency + 0.4 × idle watts).
- Inverter at half cooling: hours = usable Wh ÷ (0.5 × BTU ÷ CEER).

| Station | Average watts allowed | 5,000 fixed, 60% | 8,000 fixed, 60% | 10,000 fixed, 60% | 5,000 inverter, half | 8,000 inverter, half | 10,000 inverter, half | 12,000 inverter, half |
|---|---|---|---|---|---|---|---|---|
| Anker SOLIX S5000 | 574 W | **16.8** | **11.3** | **8.4** | **26.4** | **17.2** | **13.8** | **11.5** |
| EcoFlow DELTA Pro 3 (idle left out) | 474 W | **14.0** | **9.4** | 7.0 | **21.8** | **14.2** | **11.4** | **9.5** |
| EcoFlow DELTA 3 Ultra Plus (idle left out) | 326 W | **9.7** | 6.5 | 4.8 | **15.0** | **9.8** | 7.8 | 6.5 |
| BLUETTI Elite 300 | 324 W | **9.4** | 6.4 | 4.7 | **14.9** | **9.7** | 7.8 | 6.5 |
| EcoFlow DELTA 3 Ultra | 315 W | **9.1** | 6.2 | 4.6 | **14.5** | **9.4** | 7.6 | 6.3 |
| BLUETTI Apex 300 | 294 W | **8.5** | 5.7 | 4.3 | **13.5** | **8.8** | 7.1 | 5.9 |
| BLUETTI Apex 200 | 288 W | **8.4** | 5.7 | 4.2 | **13.3** | **8.6** | 6.9 | 5.8 |
| BLUETTI Elite 200 V2 | 244 W | 7.1 | 4.8 | 3.6 | **11.2** | 7.3 | 5.8 | 4.9 |
| Dabbsson 2000L | 238 W | 6.8 | 4.6 | 3.4 | **11.0** | 7.1 | 5.7 | 4.8 |
| Jackery Explorer 2000 v2 | 230 W | 6.7 | 4.5 | 3.3 | **10.6** | 6.9 | 5.5 | 4.6 |
| Anker SOLIX S2000 | 229 W | 6.7 | 4.5 | 3.4 | **10.5** | 6.9 | 5.5 | 4.6 |
| Anker SOLIX C2000 Gen 2 | 228 W | 6.6 | 4.5 | 3.3 | **10.5** | 6.8 | 5.5 | 4.6 |
| EcoFlow DELTA 3 Max | 202 W | 5.8 | 3.9 | 2.9 | **9.3** | 6.1 | 4.9 | 4.0 |

Example: Elite 300 on an 8,000 BTU inverter at half cooling = 2,592 ÷ 267 = 9.7 h.

### Inferences
- The 60% duty is an assumption. BuyerSheet uses 60%, StationHours 70%, and Lights On Lab says 70 to 90% in a heat wave (links in the last section).
- The "average watts allowed" column assumes the least about the weather: if a plug-in meter shows the AC averaging under that number, the station lasts 8 hours.
- C2000 Gen 2 at half load may do worse than shown: with Notebookcheck's 1,600 Wh at 200 W, 1,600 ÷ 267 = 6.0 h, not 6.8 h.
- The 5,000 BTU inverter column is the weakest, because no rated watts were found for such a unit.

### Gaps
- No named reviewer's timed run of a **window** air conditioner on any of these stations turned up.
- The fan can keep running while a fixed-speed compressor rests. No fan-only watts were found, so the 60% columns are slightly optimistic.

## Solar watts needed to run through an afternoon (noon to 6 pm)

### Takeaway
A panel averages well under half its rating from noon to 6 pm. Starting with a full battery, a 2 kWh station needs roughly 330 to 560 W of panels to run a 5,000 BTU unit flat out for six hours, and more panel than it accepts for a 10,000 or 12,000 BTU unit.

### Cited Findings
- PVWatts, 1 kW of fixed panels facing south at 30° tilt with 14% losses, average DC output in July from 12 to 18 h local standard time: Atlanta 405 W, Dallas 455 W, New York 377 W — [NREL PVWatts v8 API](https://developer.nlr.gov/api/pvwatts/v8.json), my averages of its hourly output. Atlanta's worst July afternoon gave 970 Wh per kW, its best 3,256 Wh.
- Two 400 W Anker panels peaked at 680 W, 85% of rating, on a sunny October day — [pv magazine USA](https://pv-magazine-usa.com/2026/10/28/anker-solix-s5000-deep-dive-review-5-kwh-on-wheels-tested-through-a-real-power-outage/)

**Table B3. Panels alone, no help from the battery (Atlanta, 90% station efficiency, my arithmetic): panel watts = AC watts ÷ 0.90 ÷ 0.405**

| Window unit | Arithmetic | Panel watts |
|---|---|---|
| 5,000 fixed | 450 ÷ 0.90 ÷ 0.405 | 1,235 |
| 8,000 inverter at label average | 533 ÷ 0.90 ÷ 0.405 | 1,463 |
| 8,000 inverter flat out (Frigidaire, 690 W) | 690 ÷ 0.90 ÷ 0.405 | 1,893 |
| 10,000 inverter flat out | 870 ÷ 0.90 ÷ 0.405 | 2,387 |
| 12,000 inverter flat out | 1,120 ÷ 0.90 ÷ 0.405 | 3,073 |

**Table B4. Panel watts to add to a full battery for six hours: (6 × AC watts − usable Wh) ÷ efficiency ÷ (6 × 0.405).** "Over" = more panel than the station's rated solar input.

| Station | Solar input | 5,000 fixed, 450 W | 8,000 inverter, label 533 W | 8,000 inverter, 710 W | 10,000 inverter, 870 W | 12,000 inverter, 1,120 W |
|---|---|---|---|---|---|---|
| Anker SOLIX S5000 | 3,000 W | 0 | 0 | 0 | 283 | 958 |
| EcoFlow DELTA Pro 3 | 2,600 W | 0 | 0 | 209 | 636 | 1,303 |
| EcoFlow DELTA 3 Ultra Plus | 1,600 W | 44 | 286 | 799 | 1,264 | 1,991 (over) |
| BLUETTI Elite 300 | 1,200 W | 51 | 291 | 798 | 1,257 (over) | 1,975 (over) |
| EcoFlow DELTA 3 Ultra | 800 W | 91 | 342 | 874 (over) | 1,355 (over) | 2,108 (over) |
| BLUETTI Apex 300 | 2,400 W | 169 | 411 | 925 | 1,389 | 2,116 |
| BLUETTI Apex 200 | 3,000 W | 181 | 410 | 894 | 1,333 | 2,019 |
| BLUETTI Elite 200 V2 | 1,000 W | 329 | 548 | 1,012 (over) | 1,432 (over) | 2,089 (over) |
| Dabbsson 2000L | 800 W | 352 | 573 | 1,042 (over) | 1,467 (over) | 2,131 (over) |
| Jackery Explorer 2000 v2 | 400 W | 394 | 623 (over) | 1,108 (over) | 1,547 (over) | 2,232 (over) |
| Anker SOLIX S2000 | 400 W | 394 | 620 (over) | 1,099 (over) | 1,533 (over) | 2,212 (over) |
| Anker SOLIX C2000 Gen 2 | 800 W | 406 | 637 | 1,127 (over) | 1,571 (over) | 2,264 (over) |
| EcoFlow DELTA 3 Max | 500 W | 564 (over) | 824 (over) | 1,376 (over) | 1,876 (over) | 2,658 (over) |

### Inferences
- The battery ends the afternoon empty in Table B4. Cooling that night too needs the Table B3 panel size plus the refill.
- Solar input is the limit most shoppers would miss: the S2000 and Jackery 2000 v2 accept 400 W.

### Gaps
- The figures are for tilted, unshaded, fixed panels in an average July. I found no measured afternoon average for portable panels lying flat or partly shaded.
- The Solar Lab reports the DELTA 3 Ultra smoked when a 1,000 W array was connected ([review](https://www.thesolarlab.com/review/ecoflow-delta-3-ultra)), so an oversized array should not be suggested without the station's voltage and current limits.

## What the cited rival pages do not state

### Takeaway
**None of the rival pages I read explains that an inverter unit's CEER watts understate its hot-day draw, or shows it across sizes.** GeneratorChecker comes closest, for one Midea model. HomePowerFacts makes the mistake: its 5,000 BTU hours rest on 347 W, the label average.

### Cited Findings

| Page | AC watts used | Duty | Station idle draw | Named AC models | CEER | Solar for an AC |
|---|---|---|---|---|---|---|
| [StationHours, 5,000 BTU](https://stationhours.com/best-power-station-for-window-ac/) | 450 W | 70% (315 W) | not stated | none | not stated | about 800 W of panels per typical day |
| [StationHours, DELTA 2 Max](https://stationhours.com/ecoflow-delta-2-max/window-ac-8000-btu/) | 700 W, 8,000 BTU | 70% (490 W) | not stated | none | not stated | refill times only |
| [BuyerSheet](https://buyersheet.com/power-stations/best/window-ac/) (reviewed 2026-12-30) | 700 W, 8,000 BTU | 60% (420 W) | not stated | none | not stated | not stated |
| [RuntimeMath](https://runtimemath.com/can-a-power-station-run-a-window-air-conditioner) (2026-12-08) | 450 / 661 / 826 W | nonstop | **yes, in the formula** | Frigidaire FFRA051WA1, Friedrich Kühl | says CEER is "close" to EER | links to another guide |
| [Lights On Lab](https://www.lightsonlab.com/blog/can-a-power-station-run-a-window-air-conditioner/) (2026-11-01) | ranges for 5,000 to 12,000 BTU | 50 to 90% | not stated | none | not stated | 800 to 1,200 W for a small unit at midday |
| [HomePowerFacts](https://homepowerfacts.com/can-it-run/window-ac/) (2026-10-18) | **347 W = 5,000 ÷ 14.4** | nonstop | not stated | none | yes, used as running watts | links to another page |
| [HowLongWillItRun](https://howlongwillitrun.com/appliances/window-ac-5000/) (2026-08-29) | 500 W | 70% | not stated | none | not stated | not stated |
| [GeneratorChecker](https://generatorchecker.com/guides/window-ac-on-power-station/) (data 2026-09-25) | Midea 710 W, Frigidaire FHWC084WB1 670 W | nonstop and about half | not stated | Midea MAW08V1QWT, Frigidaire FHWC084WB1 | **yes: 533 W average, "not the sizing figure"** | 400 W example |
| [PowerOutlast](https://poweroutlast.com/best-portable-power-station-for-air-conditioner/) (2026-09-10) | 1,000 W example | not stated | not stated | none | not stated | 700 W example |

- HomePowerFacts gives the Elite 200 V2 5.4 h and the C2000 Gen 2 4.6 h on a 5,000 BTU unit (page above). At the 450 W a fixed-speed Frigidaire is rated for, Table B1 gives 4.3 h and 4.1 h.

### Inferences
Not stated on any rival page in the table:
1. Label watts against rated watts for inverter units at 8,000, 10,000 and 12,000 BTU (+29%, +31%, +40%), with DOE's weighting as the reason.
2. The May 26, 2026 rule and what it means for which compressor a new 8,000 BTU or larger unit has.
3. A per-station "average watts allowed for 8 hours" figure.
4. Panel watts needed per station and per AC size, checked against each station's solar input limit.
5. Hours built on each station's own measured efficiency. Most use a flat 70 to 85%; HomePowerFacts uses independent test figures where it has them.

### Gaps
- Not opened: StationHours' portable-AC page, HomePowerFacts' portable-AC page, WattCrate's RV page and the DELTA 2 Max manual (other questions or other researchers).
- Solar Gen Review also appears to use 347 W for a 5,000 BTU unit (search result only; the page returned 429).
- The rival pages were read through a summarising fetch tool, so "not stated" means it did not appear in that reading.

## Unsourced
- Starting watts or locked-rotor amps for any named window unit.
- Lowest running watts of any inverter window unit, from a maker or a lab.
- Rated cooling watts for a 5,000 BTU inverter unit, and for the current CEER 16.0 units from Midea, GE and Frigidaire.
- Refused pages, not retried: A&J Madison (403), device.report (403), DIY Solar Forum (403), Skoolie.net (403), Appliance Standards Awareness Project (403), Solar Gen Review (429).
