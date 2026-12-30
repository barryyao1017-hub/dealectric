# Power station as a gaming PC UPS: normalised specs (angle A) and derived numbers (angle B)

Region: United States, 120 V. Read date is 2026-12-30 unless a line says otherwise.

How each figure was obtained:
- **[opened]**: I opened the page or PDF on 2026-12-30. PDFs were read as extracted text.
- **[table]**: price or spec from the brief's "we link" table, with that table's read date. The brands' own stores were not read, as instructed.
- **[library]**: read by an earlier Dealectric page run (2026-11-17 or 2026-12-09) from the maker's store and **not re-opened today**, because the stores are off limits. Some of those reads went through a text proxy after the store returned 429. Re-check before printing.
- **[record]**: from our product record (`src/products.py`), not re-opened.

Best finding, in one line: Intel's current ATX design guide only *requires* a PSU to keep its power-good signal up for more than 11 ms after AC loss (more than 16 ms is a recommendation, at 80% load). So a station rated 10 ms clears the required minimum by about 1 ms, a 15 ms station clears only the recommended value, and a 20 ms station clears neither.

## ATX power supply hold-up time against each switchover time (angles A and B)

### Takeaway
The number to beat is not the "16-17 ms" usually quoted. Since the ATX 3.1-era guide (revision 2.1a, November 2023), 17 ms is only recommended, at 80% load. The requirement is 12 ms at full load, and the power-good signal may drop after 11 ms. Real 850 W gaming units measure 14.1 to 16.5 ms to power-good loss.

### Cited Findings
- **Required hold-up: 12 ms at 100% load. Recommended: 17 ms at 80% load** (T5 + T6, section 4.2.9, Table 4-8). Condition: loss of input at the low end of nominal, 115 VAC / 47 Hz. [opened] — [Intel ATX Version 3 Multi Rail Design Guide, 336521 rev 2.1a, Nov 2023](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- **AC loss to PWR_OK (T5): more than 11 ms required, more than 16 ms recommended** (Table 4-10). The required value applies at both full and light load; the recommended value is defined at 80% of full load. [opened] — [Intel 336521 rev 2.1a](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- PWR_OK inactive to DC loss (T6): more than 1 ms. So 11 + 1 = 12 ms. [opened] — [Intel 336521 rev 2.1a](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- The guide's revision history says the earlier version had one required level only: 17 ms at 100% load. [opened] — [Intel 336521 rev 2.1a](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- Measured, XPG KYBER 850: hold-up 15.8 ms, AC loss to PWR_OK 14.1 ms (Cybenetics, tested 2023-08-23; the page does not say which input voltage or load the hold-up figure used). [opened] — [Cybenetics report 2224](https://www.cybenetics.com/evaluations/psus/2224/)
- Measured, Cooler Master Elite Gold 850W (ATX 3.1): hold-up 15.6 ms; the reviewer says that is under the 17 ms he wants (crmaris, published 2026-10-19). [opened] — [HWBusters](https://hwbusters.com/psus/cooler-master-elite-gold-850w-atx-v3-1-psu-review/11/)
- Measured, Gigabyte AE850PM PG5 850W (ATX 3.1): hold-up 20.2 ms at full load, AC loss to PWR_OK 16.5 ms (published 2026-07-21). [opened] — [HWBusters](https://hwbusters.com/psus/gigabyte-ae850pm-pg5-850w-atx-v3-1-psu-review/6/)
- Measured, Thermaltake AX 3200W (ATX 3.1): hold-up 16.9 ms at full load, AC loss to PWR_OK 14.3 ms (published 2026-09-20). [opened] — [HWBusters](https://hwbusters.com/psus/thermaltake-ax-3200w-atx-v3-1-psu-review/6/)

### Inferences
Margin = PSU window minus switchover time. The three windows: 11 ms (Intel required), 14.1 ms (XPG KYBER 850, measured), 16 ms (Intel recommended, at 80% load or less).

| Switchover | vs 11 ms | vs 14.1 ms | vs 16 ms | Which stations |
|---|---|---|---|---|
| 8 ms measured | +3 | +6.1 | +8 | DELTA 3 Plus ("just over 8"), Elite 300 |
| 10 ms rated | +1 | +4.1 | +6 | C1000 Gen 2, Elite 100 V2, DELTA 3, DELTA 3 Classic, DELTA 3 Max, Elite 100 mini, Elite 200 mini, FOSSiBOT F1800 |
| 15 ms rated | -4 | -0.9 | +1 | Elite 200 V2, Apex 200, ALLPOWERS R2500 V2 |
| 20 ms rated | -9 | -5.9 | -4 | AC180, Jackery 1000 v2 / 2000 v2, ALLPOWERS P1800, OUPES Mega 1 Lite |

- PSU sizing to stay at or under the 80% load point where the 16 ms recommendation is defined: load ÷ 0.8. 300 ÷ 0.8 = 375 W; 500 ÷ 0.8 = 625 W; 800 ÷ 0.8 = 1,000 W. An 850 W unit at 500 W runs at 500 ÷ 850 = 59%. (The PSU rating is DC output, wall draw is a little higher, so this is slightly conservative.) A 15 ms station is a gamble that depends on this headroom; a 10 ms one is not.
- The margins describe a spec minimum, not a prediction. A PSU that beats the minimum rides through longer gaps, which is why StorageReview's workstation survived a 38.5 ms gap.

### Gaps
- No source gives hold-up at a gaming load (300 to 500 W) for a named 850 W PSU. Published hold-up figures are at full load or do not state the load.

## Per station: switchover, UPS or EPS name, sensitive-equipment wording, pass-through limit, inverter watts, usable Wh (angle A)

### Takeaway
Makers use "UPS", "EPS" and "Device Backup" for the same feature: a relay that hands over to the battery. The milliseconds are the only useful label. The two brands whose manuals I could read in full, BLUETTI and Jackery, both tell buyers in the manual not to connect workstations, even where the feature is sold as UPS backup.

### Table

| Station | Rated switchover | Measured (StorageReview) | Maker's name for it | Manual on sensitive equipment | Pass-through limit | Inverter | Usable AC Wh (who measured) |
|---|---|---|---|---|---|---|---|
| EcoFlow DELTA 3 Plus | 10 ms | just over 8 ms | "standby UPS" | No server or workstation exclusion | Not stated | 1,800 W | 910 (StorageReview) |
| EcoFlow DELTA 3 | 10 ms | none | UPS | see Gaps | see Gaps | 1,800 W | 870 (OutdoorGearLab) |
| EcoFlow DELTA 3 Classic | 10 ms | none | "10ms Auto-Switch" | see Gaps | see Gaps | 1,800 W | about 850 (from 83% efficiency, The Solar Lab) |
| Anker SOLIX C1000 Gen 2 | 10 ms | none | UPS, on all AC outlets | None in the user guide I read | 1,800 W [library] | 2,000 W | 890 (OutdoorGearLab) |
| BLUETTI Elite 100 V2 | 10 ms or less | none | UPS | Excludes data servers and workstations | 1,800 W, charging + bypass | 1,800 W | 890 (OutdoorGearLab) |
| BLUETTI Elite 200 V2 | 15 ms or less | not timed | UPS | Excludes data servers and workstations | 1,800 W, charging + bypass | 2,600 W | 1,910 (StorageReview) |
| BLUETTI Elite 300 | 10 ms or less | 8 ms out, 8.25 ms back | UPS | Excludes them (per StorageReview) | 1,800 W bypass | 2,400 W | 2,670 (StorageReview) |
| BLUETTI Elite 100 mini | under 10 ms | none | UPS | see Gaps | see Gaps | 700 W | about 860 (Back2Gaming, 220 V unit) |
| Jackery Explorer 1000 v2 | 20 ms | none | "EPS" | Excludes data servers and workstations | 1,500 W [library] | 1,500 W | see Gaps |
| Jackery Explorer 1000 Plus | 20 ms | none | "EPS" | Excludes data servers and workstations | 12 A = 1,440 W | 2,000 W | see Gaps |
| Jackery Explorer 2000 Plus | 20 ms | 8.7 ms | "EPS" | Excludes data servers and workstations | 12 A = 1,440 W | 3,000 W | see Gaps |

### Cited Findings

EcoFlow
- DELTA 3 Plus US manual: describes the unit as a standby UPS with a 10 ms transfer time. It names no server, workstation or 0 ms exclusion. The station must take in more grid power than it hands to the load, so it can keep its battery charged. [opened] — [EcoFlow US manual, DELTA 3 Plus](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US)
- Same manual: X-Boost (above the 1,800 W rating) is unavailable in bypass mode and is not for devices with voltage protection. It is not usable headroom for a PC. [opened] — [EcoFlow US manual, DELTA 3 Plus](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US)
- DELTA 3 Plus: transfer measured at just over 8 ms against a rating under 10 ms, with a workstation attached (load not stated); 910 Wh delivered (Dylan Dougherty, 2025-01-02). [opened] — [StorageReview](https://www.storagereview.com/review/ecoflow-delta-3-plus-review)
- DELTA 3: 870 Wh measured output (2026-07-23). [opened] — [OutdoorGearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-delta-3)
- DELTA 3 Classic: about 17 W idle draw and about 83% inverter efficiency (undated, © 2026). [opened] — [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-classic)
- DELTA 3 Max Plus manual: does not call the feature UPS; the section is titled "Automatic Power Switching: Device Backup" and gives no milliseconds. US bypass output is listed as 3,000 W total, but the US bypass input is 15 A at 100-120 V, and 15 A × 120 V = 1,800 W. [opened] — [EcoFlow DELTA 3 Max Plus manual, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/8c/8c6c1de9-c662-482a-9fdb-55e51223121c.pdf)
- RIVER 3 Plus: transfer measured at 9 ms against a rating under 10 ms (2025-02-12). Its 600 W output is too small for a high-end PC. [opened] — [StorageReview](https://www.storagereview.com/review/ecoflow-river-3-plus-review-compa)

Anker
- C1000 Gen 2 user guide: all AC outlets support UPS, switching within 10 ms. The guide has no exclusion wording. [opened] — [Anker C1000 Gen 2 user guide, hosted by Amazon](https://m.media-amazon.com/images/I/61cygJ8e2gL.pdf)
- C1000 Gen 2: AC bypass 1,800 W max against a 2,000 W inverter. [library, 2026-12-09] — [Anker SOLIX US](https://www.ankersolix.com/products/c1000-gen2)
- C1000 Gen 2: 890 Wh measured of 1,024 Wh (2026-07-23). [opened] — [OutdoorGearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/anker-solix-c1000-gen-2)
- C1000 Gen 2, conflicting capacity: 850 Wh at about 250 W, on the 230 V European version. [opened] — [Notebookcheck](https://www.notebookcheck.net/Lighter-stronger-and-faster-but-Anker-Solix-C1000-Gen-2-power-station-review.1190194.0.html)
- C1000 Gen 2: about 13.8 W idle draw with the inverter on, about 86% efficiency (undated, © 2026). [opened] — [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-c1000-gen-2)

BLUETTI
- Elite 100 V2 US manual: switches within 10 ms; says the UPS feature is not for data servers or workstations that need a high-performance UPS, and disclaims liability. AC input 1,800 W max for charging and bypass together. Self-consumption about 10 W. [opened] — [BLUETTI Elite 100 V2 manual (120 V)](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf)
- Elite 100 V2: 890 Wh measured of 1,024 Wh (2026-07-23). [opened] — [OutdoorGearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/bluetti-elite-100-v2)
- Elite 100 V2: about 16 W idle draw with the inverter on (against BLUETTI's own "about 10 W") and about 80% inverter efficiency. [opened] — [The Solar Lab](https://www.thesolarlab.com/review/bluetti-elite-100-v2)
- Elite 200 V2 manual V2.0 (120 V, 2,600 W): switches within 15 ms; same workstation exclusion; 1,800 W max charging plus bypass; self-consumption about 10 W. [opened] — [BLUETTI Elite 200 V2 manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)
- Elite 200 V2: 1,910 Wh delivered. StorageReview ran its UPS test at 986 W to 1.1 kW and published no measured milliseconds, only the 15 ms rating (2025-04-25). [opened] — [StorageReview](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review)
- Elite 300: 8 ms to battery and 8.25 ms back to grid, measured with a workstation attached; rated 10 ms or less; bypass 1,800 W max; 2,670 Wh delivered. StorageReview also reports that the manual excludes data servers and workstations (Dylan Bryan, 2026-08-27). [opened] — [StorageReview](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box)
- Elite 100 mini, the only gaming-PC test found: a desktop averaging 528 W with 599 W peaks stayed on when the plug was pulled, and the unit delivered about 860 Wh. **This was the 220 V Philippine model, not the US one**, and no milliseconds were published (BossMac Suba, 2026-11-09). [opened] — [Back2Gaming](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/)
- Elite 30 V2, a trap: bypass is 980 W but the inverter is 600 W. A 600 to 980 W PC runs on grid power, then overloads the station when the grid drops. [library, 2026-12-09] — [BLUETTI US](https://www.bluettipower.com/products/elite-30-v2-portable-power-station)
- Elite 400: 6 ms to battery and 14.8 ms back at about 740 W, against a 15 ms rating; 3,070 Wh delivered; $1,399 at review (2026-11-02). Not in our link table. [opened] — [StorageReview](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels)
- Apex 300: 16 ms measured in 120 V mode at about 100 W and again at about 700 W. BLUETTI's 0 ms claim covers two front outlets in 240 V mode, which was not tested (Kevin OBrien, 2026-11-09). [opened] — [StorageReview](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)

Jackery
- Explorer 1000 Plus US manual: calls it EPS, switches within 20 ms, describes it as a non-professional UPS function without 0 ms switching, says not to connect data servers or workstations, and advises testing first and connecting one device. Bypass 12 A max at 100-120 V; inverter 2,000 W. [opened] — [Jackery Explorer 1000 Plus manual, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/39/398d333f-e729-4db0-bd1c-97ee735b61bf.pdf)
- Explorer 2000 Plus manual (120 V): same EPS wording, 20 ms and exclusion. Bypass 12 A max at 120 V; output 3,000 W. [opened] — [Jackery Explorer 2000 Plus manual, hosted by Home Depot](https://images.thdstatic.com/catalog/pdfImages/29/294b06bd-196e-4a98-882e-8b6dfd01b283.pdf)
- Explorer 1000 v2 (JE-1000D): same EPS wording, 20 ms and exclusion. The copy I opened is the European edition. [opened] — [Jackery Explorer 1000 v2 manual](https://hampshiregenerators.co.uk/wp-content/uploads/2025/02/Jackery-Explorer-1000-v2-User-Manual.pdf)
- Explorer 1000 v2 US page: bypass 1,500 W, under 20 ms. [library, 2026-12-09] — [Jackery US](https://www.jackery.com/products/jackery-explorer-1000-v2)
- Explorer 2000 v2: under 20 ms, 2,200 W, $999. [library, 2026-11-17] — [Jackery US](https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station)
- Explorer 5000 Plus: 0 ms online UPS mode, under 20 ms backup mode; about 58 W idle measured by The Solar Lab. [record] — [Amazon listing in our record](https://www.amazon.com/dp/B0DFGLG35L)

Rated and measured times can disagree in both directions (one rig, Tyan EPYC workstation at idle, logged every 125 µs, Kevin OBrien, 2023-10-27)
- Slower than rated: EcoFlow DELTA 2 about 38.5 ms (rated under 30); Anker SOLIX F2000 about 27.4 ms (rated 20). [opened] — [StorageReview roundup](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)
- Faster than rated: BLUETTI AC60 about 13.8 ms and UGREEN PowerRoam 1200 about 15.3 ms (both rated under 20). [opened] — [StorageReview roundup](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)
- Jackery Explorer 2000 Plus 8.7 ms, against 20 ms in its manual. [opened] — [StorageReview roundup](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)
- Reference: a real UPS on the same rig, the Eaton 5PX G2, took 8.6 ms (rated under 10). [opened] — [StorageReview roundup](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)

Other stations we link, ratings only [record]
- FOSSiBOT F1800: 10 ms or less, 1,800 W — [FOSSiBOT US](https://us.fossibot.com/products/fossibot-f1800?variant=52274071929154)
- ALLPOWERS P1800: 20 ms, 1,800 W — [ALLPOWERS](https://iallpowers.com/products/allpowers-p1800-portable-power-station-1024wh-1800w)
- ALLPOWERS R2500 V2: 15 ms, 2,500 W — [ALLPOWERS](https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=48261423005849)
- BLUETTI Apex 200: 15 ms or less, UPS off by default and switched on in the app; the manual excludes servers — [BLUETTI US](https://www.bluettipower.com/products/apex-200-expandable-power-station)
- BLUETTI Elite 200 mini: 10 ms, 1,500 W, 15 W standby — [BLUETTI US](https://www.bluettipower.com/products/elite-200-mini-portable-power-station)
- ALLWEI PPS2400: 1,800 W limit in UPS bypass against a 2,400 W inverter — [ALLWEI](https://www.allweipower.com/products/pps2400-portable-power-station-2048wh-2400w)
- OUPES Mega 1 Lite: 20 ms — [Amazon listing in our record](https://www.amazon.com/dp/B0GTQ7BHVL)
- Growatt INFINITY 2000 PRO, **conflict**: the record says under 20 ms, while a library read of 2026-12-09 shows "<15ms EPS" — [Growatt store page in our record](https://us.growattstore.com/products/growatt-infinity-2000-pro-portable-power-station)

Output waveform
- Pure sine is stated in the link table for the DELTA 3, DELTA 3 Plus and FOSSiBOT F1800. [table] The conventional units below are also sine wave.

### Inferences
- **Usable watts as a gaming PC UPS = the smaller of the pass-through limit and the inverter rating.** Elite 200 V2: min(1,800, 2,600) = 1,800 W. Elite 300: min(1,800, 2,400) = 1,800 W. C1000 Gen 2: min(1,800, 2,000) = 1,800 W. Jackery 2000 Plus: min(1,440, 3,000) = 1,440 W. Elite 30 V2: min(980, 600) = 600 W. All but the last leave room for an 800 W PC.
- On BLUETTI models the 1,800 W covers charging and load together. With a PC at 800 W, up to 1,800 - 800 = 1,000 W is left for recharging.
- A bigger inverter does not buy a bigger UPS: these limits come from a 15 A, 120 V wall inlet (15 × 120 = 1,800 W).
- "Workstation" is the manuals' word. None of the manuals I read mentions a gaming PC by name, so the fair wording is that the maker excludes workstations and takes no responsibility, not that it bans gaming PCs.

### Gaps
- DELTA 3, DELTA 3 Classic and DELTA 3 Max: US manuals not opened, so exclusion wording and bypass limits are open. EcoFlow gives no bypass watt limit in the DELTA 3 Plus manual.
- Elite 100 mini and Elite 200 mini: no manual found with a bypass limit or exclusion wording.
- Elite 300 US manual: too large for the fetch tool, so its exclusion rests on StorageReview.
- Idle draw, looked for and not sourced: DELTA 3 Plus, Elite 200 V2 (measured), Elite 300, Jackery 1000 v2 and 2000 v2.
- Usable Wh, looked for and not sourced: Jackery 1000 v2 and 2000 v2, FOSSiBOT F1800.
- FOSSiBOT F3600 Pro manual: opened, but the PDF has no text layer. The record's 1,500 W bypass figure was not re-verified.
- The DELTA Pro 3 manual on Home Depot is marked as a beta prototype draft. Not used.

## Minutes of runtime at 300 W, 500 W and 800 W (angle B)

### Takeaway
A 1 kWh station with a 10 ms switch runs a 500 W gaming PC for about 1 hour 45 minutes. A $240 conventional UPS runs it for 10 minutes.

### Cited Findings
- Usable Wh inputs are the measured figures cited in the section above.
- BLUETTI's own runtime formula: capacity × 90% depth of discharge × inverter efficiency ÷ (load + about 10 W self-consumption), with efficiency "over 90%" for the Elite 100 V2 and "over 85%" for the Elite 200 V2. [opened] — [Elite 100 V2 manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf), [Elite 200 V2 manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)
- A real gaming desktop averaged 528 W with 599 W peaks over 30 minutes, so 500 W is a fair middle case. [opened] — [Back2Gaming](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/)

### Inferences
Formula: usable Wh ÷ load × 60 = minutes.

| Station | Usable Wh | 300 W | 500 W | 800 W |
|---|---|---|---|---|
| DELTA 3 Plus | 910 | 910 ÷ 300 × 60 = 182 | 910 ÷ 500 × 60 = 109 | 910 ÷ 800 × 60 = 68 |
| C1000 Gen 2 | 890 | 890 ÷ 300 × 60 = 178 | 890 ÷ 500 × 60 = 107 | 890 ÷ 800 × 60 = 67 |
| Elite 100 V2 | 890 | 890 ÷ 300 × 60 = 178 | 890 ÷ 500 × 60 = 107 | 890 ÷ 800 × 60 = 67 |
| DELTA 3 | 870 | 870 ÷ 300 × 60 = 174 | 870 ÷ 500 × 60 = 104 | 870 ÷ 800 × 60 = 65 |
| DELTA 3 Classic (1,024 × 0.83) | 850 | 850 ÷ 300 × 60 = 170 | 850 ÷ 500 × 60 = 102 | 850 ÷ 800 × 60 = 64 |
| Elite 100 mini (220 V unit's Wh) | 860 | 860 ÷ 300 × 60 = 172 | 860 ÷ 500 × 60 = 103 | Exceeds its 700 W inverter |
| Elite 200 V2 | 1,910 | 1,910 ÷ 300 × 60 = 382 | 1,910 ÷ 500 × 60 = 229 | 1,910 ÷ 800 × 60 = 143 |
| Elite 300 | 2,670 | 2,670 ÷ 300 × 60 = 534 | 2,670 ÷ 500 × 60 = 320 | 2,670 ÷ 800 × 60 = 200 |

- Cross-check with BLUETTI's formula, Elite 100 V2 at 500 W: 1,024 × 0.9 × 0.9 ÷ 510 × 60 = 98 minutes, against 107 from the measured Wh.
- Same check, Elite 200 V2 at 500 W: 2,073.6 × 0.9 × 0.85 ÷ 510 × 60 = 187 minutes, against 229 from StorageReview's Wh. The maker's formula is the cautious figure, so "3 to 3.8 hours" is the honest range.
- These assume a full battery at the moment of the outage.

### Gaps
- The Wh tests do not state a 300, 500 or 800 W load (OutdoorGearLab used a light-bar load bank or kitchen appliances; StorageReview gives no load), so real minutes will shift a little by load.
- Whole-system wall draw for RTX 50-series PCs: the pages I tried refused (Seasonic and HotHardware, 403), so 300 W and 800 W are the brief's loads, not sourced ones.

## Cost per minute of backup against APC and CyberPower (angle B)

### Takeaway
At 500 W a power station costs about $4 to $7 per minute of runtime, against about $24 for a line-interactive UPS and about $111 for an online one. But the UPS is still the cheaper purchase ($240, against $379 for the 700 W Elite 100 mini and $510 and up for the 1,800 W stations costed here) if ten minutes to save and shut down is all the buyer needs.

### Cited Findings

Conventional UPS
- CyberPower CP1500PFCLCD (1,500 VA / 1,000 W, sine wave): **4 ms transfer, 10 minutes at half load (500 W), 2.5 minutes at full load (1,000 W), $239.95**. [opened] — [AvaDirect](https://www.avadirect.com/PFC-Sinewave-CP1500PFCLCD-1500-VA-1000-W-Sine-Wave-Tower-UPS/Product/4314891)
- CP1500PFCLCD on Amazon: $239.95 (`tools/amzcheck.py`). [opened] — [Amazon B00429N19W](https://www.amazon.com/dp/B00429N19W)
- APC Back-UPS Pro BR1500MS2 (1,500 VA / 900 W, line-interactive, sine wave): 8 ms typical, 10 ms maximum transfer; the sheet lists extendable run time as 0. [opened] — [APC data sheet, hosted by Abt](https://content.abt.com/documents/158109/apc-surge-protector-BR1500MS2-spec-sheet.pdf)
- BR1500MS2 runtime from APC's calculator, second-hand: 12 min 43 s at 450 W, 3 min 12 s at 900 W. Price $299.99 on Amazon (page updated December 2026). [opened] — [SmartHomeCompared](https://smarthomecompared.com/ups/apc-back-ups-pro-br1500ms2)
- BR1500MS2, conflicting second-hand figures: 14.5 minutes at 450 W and 4.1 at 900 W from catalog specs; 21 minutes at 335 W from APC's brochure; $305.99 at Newegg on 2026-12-06. [opened] — [TechFuel](https://techfuelhq.com/reviews/apc-back-ups-pro-br1500ms2-review-2026/)
- CyberPower OL1500RTXL2U/N (1,500 VA / 1,350 W, online double conversion, sine wave): **0 ms transfer**; 42 minutes at 200 W, 16 at 500 W, 10 at 700 W, 6.3 at 1,000 W; takes the BP36V60ART2U battery module. [opened] — [CyberPower Smart App Online data sheet, hosted by Accu-Tech](https://www.accu-tech.com/hubfs/Smart%20App%20Online%20UPS%20Series.pdf?hsLang=en)
- OL1500RTXL2UN price: $1,775.95. [opened] — [AvaDirect](https://www.avadirect.com/Smart-App-Online-OL1500RTXL2UN-1500-VA-1350-W-125V-Black-Sine-Wave-3U-Rackmount-Tower-UPS/Product/10449574)

Station prices [table]: DELTA 3 Plus $719; DELTA 3 $629; Elite 100 V2 $549 ($521.55 link); Elite 100 mini $399 ($379.05 link); Elite 300 $1,299 ($1,234.05 link); DELTA 3 Classic $529 ($510 link), all read 2026-12-28. C1000 Gen 2 $579.99 and Elite 200 V2 $949 ($901.55 link), read 2026-12-30.

### Inferences
Formula: price ÷ minutes at 500 W. The link price is used where a code or automatic discount applies.

| Unit | Arithmetic | $ per minute at 500 W | Switchover |
|---|---|---|---|
| BLUETTI Elite 100 mini | 379.05 ÷ 103 | $3.68 | under 10 ms rated |
| BLUETTI Elite 300 | 1,234.05 ÷ 320 | $3.86 | 8 ms measured |
| BLUETTI Elite 200 V2 | 901.55 ÷ 229 | $3.94 | 15 ms rated |
| BLUETTI Elite 100 V2 | 521.55 ÷ 107 | $4.87 | 10 ms rated |
| EcoFlow DELTA 3 Classic | 510 ÷ 102 | $5.00 | 10 ms rated |
| Anker SOLIX C1000 Gen 2 | 579.99 ÷ 107 | $5.42 | 10 ms rated |
| EcoFlow DELTA 3 | 629 ÷ 104 | $6.05 | 10 ms rated |
| EcoFlow DELTA 3 Plus | 719 ÷ 109 | $6.60 | just over 8 ms measured |
| APC BR1500MS2 (at 450 W, not 500) | 299.99 ÷ 12.7 | $23.62 | 8 ms typical, 10 ms max |
| CyberPower CP1500PFCLCD | 239.95 ÷ 10 | $24.00 | 4 ms |
| CyberPower OL1500RTXL2UN (online) | 1,775.95 ÷ 16 | $111.00 | 0 ms |

- **Same runtime, side by side:** 107 minutes at 500 W is one $521.55 Elite 100 V2, or 107 ÷ 10 = 10.7 CP1500PFCLCD units, 10.7 × $239.95 = $2,567. That is illustrative only: the units cannot be chained, and the BR1500MS2 takes no external battery.
- **What the UPS buys instead:** the CP1500PFCLCD's 4 ms leaves 11 - 4 = 7 ms against Intel's required minimum, where a 10 ms station leaves 1 ms.
- **Decision line:** ten minutes to save and shut down points to the $239.95 UPS. Playing or working through an outage points to a station rated 10 ms or less.
- **Idle cost:** the measured 13.8 to 17 W inverter-on draw, if it ran all year, is 13.8 × 8.76 = 121 kWh to 17 × 8.76 = 149 kWh. Those readings were taken on battery with no load; draw while passing grid power through was not measured.

### Gaps
- No opened page gave a price for the BP36V60ART2U battery module (CDW and Staples returned 403; Dell and CyberPower timed out), so an online UPS with matched runtime could not be priced. A search result showed $908.95 at CDW and a $1,055 list price. Do not print these.
- The APC runtimes are second-hand. APC's product page showed no runtime table, and Schneider's data sheet server returned 403.
- No runtimes at 300 W or 800 W were published for the CP1500PFCLCD or BR1500MS2, so none are given.
- Refused and not retried: CyberPower US (405), B&H, Newegg, Adorama, SHI, Full Compass, REI, manuals.plus, device.report, San Tan Solar (403), Jackery US and GOLDENMATE (429).

## What the rival pages do not state

### Takeaway
The brief lists no cited rival pages (ChatGPT's saved results were empty). The closest rival I found, ComputingForGeeks (updated 2026-12-29), already covers rated against measured switchover and the ATX 3.1 12 ms / 17 ms change. It does not have the power-good minimum, the pass-through limits, runtime at gaming loads, or cost per minute.

### Cited Findings
- ComputingForGeeks states: ATX 3.1 hold-up of about 12 ms at full load and 17 ms recommended at 80%; rated and measured switchover for several stations; the CP1500PFCLCD at 4 ms; idle draw of about 15 W (AC180) and 17 W (DELTA 3 Classic); the workstation exclusion for the BLUETTI Elite 30 V2 and Jackery 1000 v2. Its runtimes are for 53, 55 and 120 W homelab loads. [opened] — [ComputingForGeeks](https://computingforgeeks.com/power-station-vs-ups-homelab/)
- StorageReview's 2023 roundup states measured times and a 16 ms desktop minimum. It gives no runtimes, pass-through limits or prices per minute, and does not use the word EPS. [opened] — [StorageReview roundup](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)
- ChatGPT's saved answer (2026-11-07) labels its switchover times illustrative, gives no hold-up figure, and works one runtime example: 1,024 Wh at 600 W, 1 h 27 min. (Source: the brief.)

### Inferences
Facts neither rival page states, strongest first:
1. Intel requires only more than 11 ms to power-good loss, so a 10 ms station has 1 ms of guaranteed margin. ComputingForGeeks gives the 12 ms rail figure, not the 11 ms signal figure.
2. The usable UPS wattage is the pass-through limit, often lower than the inverter rating: Jackery 2000 Plus 1,440 W against 3,000 W; Elite 200 V2 1,800 W against 2,600 W.
3. Minutes at 300, 500 and 800 W from measured, not rated, Wh.
4. Cost per minute: about $4 to $7 for stations, $24 for line-interactive, $111 for online.
5. The same feature is called UPS (BLUETTI, Anker, EcoFlow DELTA 3 Plus), EPS (Jackery) and Device Backup (EcoFlow DELTA 3 Max Plus).

### Gaps
- Only two rival pages were read in full. Anker's gaming-PC UPS article and EcoFlow's UPS articles appear in search for this question but sit on our brands' sites, so I did not open them. Another agent should confirm they lack points 1 to 4.
