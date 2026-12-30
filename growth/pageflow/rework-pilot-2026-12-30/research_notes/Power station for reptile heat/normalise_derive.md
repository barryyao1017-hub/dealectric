# Angles A (Normalise) and B (Derive): power station to keep reptile heat on in a power outage

Pages read 2026-12-31 unless a line says otherwise. US models, USD.
Tags: **[A]** normalise, **[B]** derive. **(raw)** = I read the page or manual text itself. Every other linked figure came through the fetch tool's quotes from the opened page.

**Short names**
- **TSL** = The Solar Lab. Its reviews show no date (footer © 2026). "Idle" is its reading with the inverter on and nothing plugged in, unless noted.
- **PSR** = [powerstations.reviews test results](https://powerstations.reviews/power-station-test-results), updated 2026-12-25 (raw). It collects other testers' figures and names each tester.
- **TTM** = The Technology Man.

**Best finding for the page**
At heat-mat watts, the station's own idle draw decides the runtime more than its battery size. ChatGPT's saved answer gives a 25 W mat 68 hours on a 2,000 Wh station, because it leaves idle out. With measured inputs, a 2,048 Wh EcoFlow DELTA 3 Max gives about 31 hours. An Anker SOLIX S2000 with a slightly smaller battery gives about 59.

| | Arithmetic for 25 W average | Hours |
|---|---|---|
| ChatGPT, saved 2026-11-08 | 2,000 × 0.85 ÷ 25 | 68 |
| EcoFlow DELTA 3 Max | 2,048 × 0.79 ÷ (25 + 27) | 31 |
| Anker SOLIX S2000 | 2,010 × 0.91 ÷ (25 + 6) | 59 |

## What do popular reptile heat products draw, and how many Wh per day under a thermostat?

### Takeaway
Mats are 4-25 W, deep heat projectors 50 or 80 W, radiant panels 40-120 W, ceramic emitters 60-150 W. A 16 W mat on all day needs 384 Wh; a 100 W emitter at half duty needs 1,200 Wh. Duty rises in a cold house, so a duty cycle seen on a normal day is too low for a winter outage.

### Cited Findings

**[A] Rated watts**

| Product | Watts | Maker's size guidance | Source |
|---|---|---|---|
| Zoo Med ReptiTherm Under Tank Heater | 4, 8, 16, 24 | 4 W: 1-5 gal; 8 W: 10-20 gal; 16 W: 30-40 gal; 24 W: not given on the page text I got | [Zoo Med](https://zoomed.com/?p=1491) |
| Exo Terra Heat Mat | 4, 8, 16, 25 | not read | [Exo Terra](https://exo-terra.com/products/heating/substrate-heaters/heat-mat-4w/) |
| Zoo Med ReptiCare Ceramic Heat Emitter | 60, 100, 150 (CE-60, CE-100, CE-150) | 10-20, 30-40, 50-100 gal | [Zoo Med](https://zoomed.com/?p=1503) |
| Fluker's Ceramic Heat Emitter | 60, 100, 150 | not read | [Josh's Frogs](https://joshsfrogs.com/sp/fluker-s-ceramic-heat-emmiter-100-watt-fluk26006) (retailer; $20.89 for the 100 W) |
| Arcadia Deep Heat Projector | 50, 80 | not read | [Arcadia](https://www.arcadiareptile.com/heating/deep-heat-projector/) |
| Vivarium Electronics radiant heat panel | 40, 80, 120 | 40 W: 2×4 ft cage, 12 in tall or less, room 75°F+; 80 W: room below 74°F or a taller cage; 120 W: 2×6 ft or larger, or a cool room | [Reptile Basics FAQ](https://www.reptilebasics.com/radiant-faq) |

**[A] Thermostats and duty cycles that sources state**
- Zoo Med recommends its ReptiTemp 500R thermostat with the ceramic emitter (raw) — [use and care sheet](https://image.chewy.com/is/content/catalog/127711_UseAndCareInstructions._V1498330543_.pdf)
- Arcadia: the projector "should be used with a thermostat"; a dimming one gives more accurate control — [Arcadia](https://www.arcadiareptile.com/heating/deep-heat-projector/)
- Reptile Basics recommends a proportional thermostat (VE-200 or VE-300) for its panels — [FAQ](https://www.reptilebasics.com/radiant-faq)
- 50% duty is one rival's worked example: a 100 W emitter averages 50 W, plus 10 W for the thermostat — [Animal Start, updated 2026-07-14](https://www.animalstart.com/article/reptile-controllers-with-backup-power-options-for-power-outages/)
- 65-75% duty in a 55-62°F room, and 2-5 W for the thermostat, are UDPOWER's figures. It sells power stations and gives no test — [UDPOWER blog, updated 2026-12-21](https://udpwr.com/blogs/portable-power-station-knowledge/reptile-tank-terrarium-power-outage-backup)
- One keeper's proportional thermostat held a panel at 65-90% power, with off periods of up to 8 minutes. The room was 62°F at 3 am — [CALM Pythons, ball-pythons.net, 2018-02-17](https://ball-pythons.net/forums/showthread.php?p=2594984). An anecdote, not a test.

**[B] Wh per day = rated watts × duty × 24**

| Heater | 100% | 70% | 50% |
|---|---|---|---|
| 8 W mat | 192 | 134 | 96 |
| 16 W mat | 384 | 269 | 192 |
| 24 W mat | 576 | 403 | 288 |
| 50 W projector | 1,200 | 840 | 600 |
| 80 W projector or panel | 1,920 | 1,344 | 960 |
| 60 W emitter | 1,440 | 1,008 | 720 |
| 100 W emitter | 2,400 | 1,680 | 1,200 |
| 150 W emitter | 3,600 | 2,520 | 1,800 |

### Inferences
- **[B] Duty in a cooling house.** Assume heat loss follows the gap between the set temperature and the room. An emitter holding 88°F at 50% duty in a 72°F room then needs:
  - 65°F room: 50 × (88 − 65) ÷ (88 − 72) = 72%
  - 60°F room: 50 × (88 − 60) ÷ 16 = 88%
  - 56°F room: 50 × (88 − 56) ÷ 16 = 100%, so it never switches off. Colder than that, it can no longer hold 88°F.
  - This is a simplified model. Basking-surface heat will not follow it exactly. It lands somewhat above UDPOWER's 65-75%.
- Plan an outage on 70-100% duty, not 50%. Covering the enclosure lowers the gap the heater has to fill.

### Gaps
- **Measured watts or duty cycle per enclosure:** three searches found no watt-meter log. The duty figures above are examples or claims.
- **Basking bulbs:** no maker's page opened, so no basking-bulb wattage is stated here.
- **Zoo Med, Exo Terra and Arcadia pages** do not state a voltage in the text I read.
- Retailer pages for the Arcadia and VE products (Biodude, ReptiChip, Talis, Dubia Roaches) answered 429 and were not retried.

## Per station: usable Wh, AC idle draw, and will the AC output stay on at low watts?

### Takeaway
Idle draw runs from about 5 W to 27 W across these stations, up to three times a 9 W average load. The BLUETTI Elite 200 V2 ships with its low-load shutoff **on**, and its manual says to turn it off for devices under 60 W. That covers every heat mat listed above.

### Cited Findings

**[A] Inputs used for the runtimes.** Prices and stock come from the brief's table (read 2026-12-28 to 12-30), link price first.

| Station (rated Wh) | Usable Wh on AC | Idle, AC on | Price and stock |
|---|---|---|---|
| EcoFlow RIVER 260 Gen4 (256) | 204 = 79.6% ([TSL](https://www.thesolarlab.com/review/ecoflow-river-260-gen4)) | 5.3 W (TSL) | $249; no pre-order note |
| BLUETTI Elite 30 V2 (288) | 260 ([Zelpio, 2026-08-23](https://www.zelpio.com/blog/bluetti-elite-30-v2-review/)); 231 ([TTM, 2025-12-23](https://thetechnologyman.com/this-189-bluetti-elite-30-v2-power-station-is-better-than-i-expected/)) | 11 W (Zelpio: 136 Wh in 12 h); 19 W (TTM: 100% to 19% in 12 h). **Conflict** | $285 with code; ships early Jan 2027 |
| Anker SOLIX C300, AC model (288) | 230 ([GearLab, 2026-07-23](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/anker-solix-c300)); 214 at low AC load, 271.7 best case ([Techtest, 2024-11-26](https://techtest.org/anker-solix-c300-test-kleine-powerstation-mit-grosser-leistung-und-140w-usb-c-ports/)) | 12.6 W (Techtest) | not in the brief table |
| BLUETTI Pioneer Na (900, sodium-ion) | 774 = 86% ([TSL](https://www.thesolarlab.com/review/bluetti-pioneer-na)) | 8.6 W (TSL) | $664.05 with code; no pre-order note |
| BLUETTI Elite 100 mini (1,004.8) | about 860 ([Back2Gaming, 2026-11-09](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/)); 975 = 97% ([TSL](https://www.thesolarlab.com/review/bluetti-elite-100-mini)) | 13.5 W (TSL) | $379.05 with code; ships Jan 19 |
| BLUETTI Elite 100 V2 (1,024) | 890 ([GearLab, 2026-07-23](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/bluetti-elite-100-v2)); TSL measured only 80% | 16 W ([TSL](https://www.thesolarlab.com/review/bluetti-elite-100-v2)) | $521.55 with code; ships Jan 20 |
| Anker SOLIX C1000 Gen 2 (1,024) | 881 = 86% ([TSL](https://www.thesolarlab.com/review/anker-solix-c1000-gen-2)) | 13.8 W (TSL) | $579.99; ships Feb 16 |
| EcoFlow DELTA 3 Classic (1,024) | 850 = 83% ([TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-classic)) | 17 W (TSL) | $510 at checkout; no pre-order note |
| Anker SOLIX S2000 (2,010) | 1,829 = 91% ([TSL](https://www.thesolarlab.com/review/anker-solix-s2000)); 1,778-1,969 by load ([Techtest, 2026-10-04](https://techtest.org/anker-solix-s2000-test-kompakte-2000-wh-powerstation-mit-extrem-effizientem-usv-modus/)) | 6 W (TSL); 2.5-2.8 W (Techtest). TSL used, the cautious one | $749.99; ships Feb 23 |
| BLUETTI Elite 200 V2 (2,073.6) | 1,910 ([StorageReview, 2025-04-25](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review)) | 9.5 W ([TSL](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review); page does not say whether AC was on). BLUETTI's manual: "about 10W" (raw) | $901.55 with code; ships late Jan |
| EcoFlow DELTA 2 Max (2,048) | 1,800 (StorageReview, via PSR) | 13.6 W ([TSL](https://www.thesolarlab.com/review/ecoflow-delta-2-max-review)) | no price; not in the brief table |
| EcoFlow DELTA 3 Max (2,048) | 1,618 = 79% ([TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-max)) | 27 W (TSL) | $949; no pre-order note |

- Two more, both figures via PSR: EcoFlow RIVER 2 Pro, 600 Wh (GearLab) and 20 W (TSL); Jackery Explorer 1000 v2, 910 Wh (GearLab, earlier version) and 18 W (Jackery's own figure).

**[A] Will the AC output switch itself off under a small heater?**

| Station | What the manual says | Default | Source |
|---|---|---|---|
| BLUETTI Elite 200 V2 | ECO "shuts off the AC or DC output after a period of low or no load". "Disable the ECO mode when connecting small devices under 60W or critical appliances" (raw) | **ON** | [US manual, pp. 16-17](https://s4.bluettipower.com/bluetti/purchasePageBiz/2024/11/Elite%C2%A0200%C2%A0V2%C2%A0User%20Manual%20US%20EN-1731395730059-2589.pdf) |
| BLUETTI Elite 100 V2 | AC-ECO threshold 10-40 W, timer 1-4 h, set in the app; disable it for small devices (raw) | **OFF** | [US manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/05/Elite%C2%A0100%C2%A0V2%C2%A0User%20Manual%20US%20EN-FR-compressed-1778644662971-cfcb.pdf) |
| EcoFlow RIVER 260 Gen4 | AC sockets are "automatically disabled if they remain idle for a certain period"; set the AC timeout to Never in the app | On; no watts or hours given | [RIVER Gen4 manual, CA edition](https://manuals.ecoflow.com/ca/product/river-gen4-portable-power-station?lang=en_US) |
| EcoFlow DELTA 3 Max | AC "will automatically turn off if the port is idle for a certain period"; set it to "never" for continuous power | On; no watts or hours given | [DELTA 3 Max manual, CA edition](https://manuals.ecoflow.com/ca/product/delta-3-max?lang=en_US) |

**[A] DC and USB: do they avoid the inverter loss?**
- Only partly on the one small station tested both ways. The Elite 30 V2's DC side idled at 7 W (Zelpio) or about 11 W (TTM), against 11 W or 19 W on AC. It delivered 274 Wh on DC (Zelpio) or 244 Wh (TTM). Sources in the table above.
- The RIVER 260 Gen4 has no built-in car socket. Its 12.6 V, 10 A outlet needs EcoFlow's optional USB-C adapter — [manual](https://manuals.ecoflow.com/ca/product/river-gen4-portable-power-station?lang=en_US)
- The Anker S2000 has no 12 V port — [Techtest](https://techtest.org/anker-solix-s2000-test-kompakte-2000-wh-powerstation-mit-extrem-effizientem-usv-modus/)

### Inferences
- [A] A mat on an on/off thermostat drops to the thermostat's own few watts between cycles. An ECO cutoff set at 10-40 W can read that as "no load". The output cuts only if the low load lasts the whole timer.
- [A] A 4 W or 8 W mat sits under the Elite 100 V2's lowest threshold (10 W) even while heating, so ECO must stay off.
- [B] Small stations are a poor fit for a reason the battery size hides. The Elite 30 V2 and C300 use more on idle in 24 h (272-466 Wh and 302 Wh) than they can deliver (231-260 Wh and 230 Wh).

### Gaps
- **EcoFlow's exact cutoff:** a search summary of EcoFlow's Canadian RIVER Gen4 support page says AC turns off below 5 W for 2 hours. I did not open it (brand-site rule). If confirmed, a 4 W mat alone would trip it. Confirm before printing.
- **Elite 100 mini, Pioneer Na, S2000, C1000 Gen 2, DELTA 3 Classic:** auto-off defaults not read.
- **USB or 12 V reptile heaters:** searches showed marketplace listings for 5 V USB pads, but no maker's page with watts. The Amazon listing I tried returned 503. So no DC-only setup (EcoFlow TRAIL 200 DC, Anker C300 DC, FOSSiBOT FDC300) can be recommended for reptile heat on this evidence.
- **Efficiency at 10-50 W:** no independent test found. Android Authority reports Anker's own light-load comparison with the DELTA 2 Max and DELTA 3 Max, but the page returned 403, so its figures are left out.
- **No measured idle draw found** for the brief table's other low-cost units with no pre-order note (ALLPOWERS P1800, GEYOTO N1000, Tenergy T320 and T600, ALLWEI PPS600). I did not search each one by name.

## Derived: hours per setup, and which station covers 24, 48 and 72 hours

### Takeaway
A 1 kWh station covers 24 hours of a 16 W mat but not 48. For 48 or 72 hours of that mat you need a 2 kWh station with low idle: the Anker S2000 or BLUETTI Elite 200 V2, both pre-order. No single station here runs a 100 W emitter flat out for 24 hours.

### Cited Findings

**[B] Formula: hours = usable Wh ÷ (average heater W + idle W).** Inputs and links are in the table above.
Example: Elite 200 V2 with a 16 W mat = 1,910 ÷ (16 + 9.5) = 74.9 h.

| Station | 8 W | 16 W | 24 W | 50 W | 70 W | 100 W | 140 W |
|---|---|---|---|---|---|---|---|
| RIVER 260 Gen4 | 15.3 | 9.6 | 7.0 | 3.7 | 2.7 | 1.9 | 1.4 |
| Elite 30 V2, Zelpio inputs | 13.4 | 9.5 | 7.4 | 4.2 | 3.2 | 2.3 | 1.7 |
| Elite 30 V2, TTM inputs | 8.4 | 6.5 | 5.3 | 3.3 | 2.6 | 1.9 | 1.4 |
| Anker C300 (230 Wh, 12.6 W) | 11.2 | 8.0 | 6.3 | 3.7 | 2.8 | 2.0 | 1.5 |
| Pioneer Na | 46.6 | 31.5 | 23.7 | 13.2 | 9.8 | 7.1 | 5.2 |
| Elite 100 mini (860 Wh) | 40.0 | 29.2 | 22.9 | 13.5 | 10.3 | 7.6 | 5.6 |
| Elite 100 V2 | 37.1 | 27.8 | 22.2 | 13.5 | 10.3 | 7.7 | 5.7 |
| C1000 Gen 2 | 40.4 | 29.6 | 23.3 | 13.8 | 10.5 | 7.7 | 5.7 |
| DELTA 3 Classic | 34.0 | 25.8 | 20.7 | 12.7 | 9.8 | 7.3 | 5.4 |
| Anker S2000 | 130.6 | 83.1 | 61.0 | 32.7 | 24.1 | 17.3 | 12.5 |
| Elite 200 V2 | 109.1 | 74.9 | 57.0 | 32.1 | 24.0 | 17.4 | 12.8 |
| DELTA 2 Max | 83.3 | 60.8 | 47.9 | 28.3 | 21.5 | 15.8 | 11.7 |
| DELTA 3 Max | 46.2 | 37.6 | 31.7 | 21.0 | 16.7 | 12.7 | 9.7 |

What the columns stand for (average watts, thermostat's own draw not included):
- **8, 16, 24 W:** one mat on continuously.
- **50 W:** one 100 W emitter at 50%, or four 24 W mats at about 50%.
- **70 W:** one 100 W emitter at 70%, the cold-room case.
- **100 W:** one 100 W emitter that never cycles off, or two at 50%.
- **140 W:** two enclosures, each with a 100 W emitter at 70%.

**[B] Share of the battery lost to idle = idle ÷ (heater + idle)**

| Station | 8 W | 16 W | 24 W | 50 W | 100 W |
|---|---|---|---|---|---|
| Anker S2000 (6 W) | 43% | 27% | 20% | 11% | 6% |
| Elite 200 V2 (9.5 W) | 54% | 37% | 28% | 16% | 9% |
| C1000 Gen 2 (13.8 W) | 63% | 46% | 37% | 22% | 12% |
| DELTA 3 Classic (17 W) | 68% | 52% | 41% | 25% | 15% |
| DELTA 3 Max (27 W) | 77% | 63% | 53% | 35% | 21% |

**[B] Which station covers it**

| Average heater load | 24 hours | 48 hours | 72 hours |
|---|---|---|---|
| 8 W | Every 1 kWh station listed (34-47 h) | S2000, Elite 200 V2, DELTA 2 Max | S2000, Elite 200 V2, DELTA 2 Max |
| 16 W | Every 1 kWh station listed (26-32 h) | S2000, Elite 200 V2, DELTA 2 Max | S2000 (83 h), Elite 200 V2 (75 h, little spare) |
| 24 W | The 2 kWh stations; 1 kWh units stop at 21-24 h | S2000, Elite 200 V2 | None |
| 50 W | S2000, Elite 200 V2, DELTA 2 Max; not DELTA 3 Max (21 h) | None | None |
| 70 W | S2000 and Elite 200 V2, only just | None | None |
| 100 W and up | None | None | None |

**[B] Units with no pre-order note in the brief table**
- 24 h of a 16 W mat: DELTA 3 Classic (25.8 h, $510), Pioneer Na (31.5 h, $664.05) or DELTA 3 Max (37.6 h, $949).
- The $949 DELTA 3 Max adds only 11.8 h over the $510 Classic at 16 W, despite twice the rated battery.
- 48 h of a 16 W mat: no single one. Two DELTA 3 Classics run **one after the other**: 2 × 25.8 = 51.6 h for 2 × $510 = $1,020.
- Run both at once with the mat on one, and the second station's idle draw is wasted. Keep the spare switched off until the first is empty.

**[B] Largest average heater load each can carry = usable Wh ÷ hours − idle W**

| Station | 24 h | 48 h | 72 h |
|---|---|---|---|
| Anker S2000 | 70 W | 32 W | 19 W |
| Elite 200 V2 | 70 W | 30 W | 17 W |
| DELTA 2 Max | 61 W | 24 W | 11 W |
| DELTA 3 Max | 40 W | 7 W | none |
| Pioneer Na | 24 W | 8 W | 2 W |
| C1000 Gen 2 | 23 W | 5 W | none |
| DELTA 3 Classic | 18 W | 1 W | none |
| RIVER 260 Gen4 | 3 W | none | none |

**[B] Cost per usable Wh:** Elite 100 mini 379.05 ÷ 860 = $0.44; S2000 749.99 ÷ 1,829 = $0.41; Elite 200 V2 901.55 ÷ 1,910 = $0.47; DELTA 3 Max 949 ÷ 1,618 = $0.59; DELTA 3 Classic 510 ÷ 850 = $0.60; Pioneer Na 664.05 ÷ 774 = $0.86; RIVER 260 Gen4 249 ÷ 204 = $1.22.

### Inferences
- [B] The heater choice moves runtime more than the station choice. On an Elite 200 V2, a 16 W mat runs 75 h and a 100 W emitter at 70% runs 24 h. Whether a mat alone is enough heat is a care question these sums do not answer.
- [B] Add 2-10 W for the thermostat (range from UDPOWER and Animal Start). On a DELTA 3 Classic with a 16 W mat, 5 W more cuts 25.8 h to 850 ÷ 38 = 22.4 h, which is under a day.
- These are calculations, not timed runs. Usable Wh was mostly measured at higher loads and may already include a little idle, so the formula may count some of it twice. Quote hours as "about".
- One check disagrees. GearLab says the C300 runs 20 W of LED lights "for over 12 hours"; the formula gives 230 ÷ 32.6 = 7.1 h. The page does not say whether GearLab timed that run.

### Gaps
- No timed run of any power station on a reptile heater was found, from a named tester or a keeper.
- **How fast a house cools in an outage:** RMI's "Hours of Safety in Cold Weather" models this, but its [summary page](https://rmi.org/insight/hours-of-safety-in-cold-weather) gives no hours, and a hosted copy of the brief returned 403.
- DELTA 3 Max price: a sibling note (12V fridge) records $899 on 2026-12-30 from a store-search tool; the brief's table says $949 (12-28). I used the brief.
- Pioneer Na: a search summary says Backup Power Hub calls it discontinued. The brief's table lists it at $699 with no pre-order note. Not checked further.

## Which of these do the cited rival pages not state?

### Takeaway
None of the five ChatGPT-listed rival pages I could read gives an idle draw, an auto-off setting or a runtime for a named station. UDPOWER's blog, which is not in ChatGPT's saved results, comes closest but leaves idle draw out of its sums.

### Cited Findings

| Page | What it states | What it leaves out |
|---|---|---|
| [Animal Start, smart thermostats](https://www.animalstart.com/article/how-to-protect-your-reptiles-habitat-during-power-outages-using-smart-thermostats) (cited; no date on page) | "A 100W heater can run for about 5 hours on a 500Wh battery"; names Jackery and Goal Zero without models | Idle draw, duty cycle, auto-off |
| [Pets.co.uk](https://www.pets.co.uk/blog/reptile-vivarium-temperature-in-winter-heating-thermostats-and-power-cut-safety) (cited; 2026-08-11) | Formula only: usable Wh ÷ connected watts; UK temperature guidance | Any watts, Wh, runtime, idle draw |
| [Animal Start, backup controllers](https://www.animalstart.com/article/reptile-controllers-with-backup-power-options-for-power-outages/) (updated 2026-07-14) | 50% duty example: 60 W for 2 h = 120 Wh; UPS sizes | Power stations, idle draw |
| [PetNova World](https://petnovaworld.com/reptile-power-outage-plan-how-to-keep-your-tank-warm-without-electricity/) (2026-10-14) | "500-1000 Wh" runs a 25-50 W mat 10-20 hours | Named stations, idle draw, duty cycle |
| [BreedClarity](https://breedclarity.com/en-gb/reptiles/guides/reptile-care-during-power-outage/) (2026-07-12) | General advice; match output and capacity to the heater | All figures |

Not in ChatGPT's results, but on the same question:
- [UDPOWER](https://udpwr.com/blogs/portable-power-station-knowledge/reptile-tank-terrarium-power-outage-backup) (2026-12-21) has runtimes for its own stations at 90% efficiency (16 W mat plus 4 W thermostat: 53.6 h on 1,190 Wh). It warns that ECO mode can cut the output between thermostat cycles, so **that general warning is not new**. It says idle draw is excluded and hits 15-20 W mats hardest, but gives no idle figure.
- [Exotic Feeders](https://exoticfeeders.com/blogs/guides/power-outage-reptile-plan) (2026-11-05): 1,000 Wh × 0.85 gives a mat averaging 10 W about 85 h and an emitter averaging 50 W about 17 h. No idle draw.
- **[B]** Exotic Feeders' 10 W case on a DELTA 3 Classic, with idle counted: 850 ÷ (10 + 17) = 31.5 h, against 85 h.
- [Emergency Pet Prep](https://emergencypetprep.com/best-portable-power-stations-pets/) (updated 2026-11-01): one mixed 111 W load on three named stations. No idle draw.

### Inferences
- Not found on any rival page I read:
  1. Reptile-heater hours for named stations with measured idle subtracted.
  2. The share of the battery lost to idle at mat watts.
  3. The largest heater load each station carries for 24, 48 and 72 hours.
  4. BLUETTI's own "under 60W" ECO instruction, with ECO on by default on the Elite 200 V2.
  5. The duty-cycle rise as the house cools, worked by formula.
- Our current page already counts idle for eight stations, so item 1 is new against rivals but not against us. Items 2 to 5 are not in the page copy the brief shows.
- **Correction for our current page:** it leads with the DELTA 2 Max, whose Amazon listing now opens another model. It gives the Elite 30 V2 19 W idle; a second tester (Zelpio) measured 11 W.

### Gaps
- Petco's article returned 403 and was not retried, so I cannot say what the top-ranked result states. Its three other listed addresses were not tried.
- The two Furry Critter Network pages were not opened.
