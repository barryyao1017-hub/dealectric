# Angles A (Normalise) and B (Derive): best portable power station for a travel trailer

All pages read 2026-12-30. US models, USD.
Tags: **[A]** normalise, **[B]** derive. **(raw)** = I read the PDF text itself. **(via fetch)** = quoted by the fetch tool from the opened page, not checked again in the raw text.
**PSG** = Power Station Geek (says its figures are its own bench tests; its provenance is less certain, so treat as a second-tier tester).

**Best findings for the page**
1. **[A] Starting current is what separates the stations on air conditioning, not running watts.** The makers' sheets put a 13,500 BTU rooftop compressor's locked-rotor current at 61-63 A. Divided by 120 V, a 2,400 W station's peak rating is only 30-40 A and a 3,600 W station's is 60 A. With a soft starter one owner measured 21.5-27.6 A, inside the peak rating of all eight candidates that publish one. No rival page I read states locked-rotor amps.
2. **[B] With an 8-10 cu ft 12 V fridge, no candidate runs the trailer for two full days without recharging.** The best is about 1.8 days. With a propane fridge, eight of the ten do, even with four hours a day of furnace fan.

## What do typical travel-trailer loads draw, in watts and Wh per day?

### Takeaway
A 13,500 BTU rooftop unit runs at 1,350-1,913 W depending on model and heat, and its compressor's locked-rotor current is 61-63 A. Without air conditioning, the fridge type decides the day: about 250 Wh/day of 12 V load with a propane fridge, about 1,000 with a 12 V fridge.

### Cited Findings

**[A] 13,500 BTU rooftop air conditioners (115 V)**

| Unit | Running watts, standard (95°F outside) | Running watts, desert (120°F outside) | Running amps | Compressor locked-rotor amps | Source |
|---|---|---|---|---|---|
| Coleman-Mach 10 (452X3*8XX) | 1,350 | 1,625 | 13.2-13.6 total | 63.0 | [Coleman-Mach data sheet](https://images.camperid.com/coleman/items/pdf/mach-10-data-sheet.pdf) (raw) |
| Coleman-Mach 8, 13,500 A/C | 1,599 | 1,913 | 15.3 | 63 | [Mach 8 product information](https://images.carid.com/coleman/items/pdf/mach-8-product-information.pdf) (raw) |
| Dometic Penguin II 13.5K (640315 series) | not in the manual | not in the manual | 12.5-12.6 compressor + 2.6-3.5 fan | 61.0-63.0 | [Dometic installation manual](https://www.dometic.com/externalassets/dometic-penguin-ii-13-5k_55897.pdf) (raw) |
| Dometic FreshJet 5 Series 13.5K (SKU 9620015924, $1,335.99) | not on the page | not on the page | 12.8 min, 19.71 max | not on the page | [Dometic US](https://www.dometic.com/en-us/product/dometic-freshjet-5-series-13-5k-4) (via fetch) |

- A smaller unit does not solve the start: the 9,200 BTU Mach 8 Cub runs at 1,270 W (1,550 desert) but still has 58.4 locked-rotor amps — [Coleman-Mach data sheet](https://cdn.shopify.com/s/files/1/0461/7758/3255/files/AIRXCLE00020_1_2_3.pdf) (raw)
- Dometic's general minimum generator for one Penguin II is 3.5 kW — [Dometic manual](https://www.dometic.com/externalassets/dometic-penguin-ii-13-5k_55897.pdf) (raw)
- Rival pages quote Dometic at 1,670 W (Brisk II) — [Powersized](https://powersized.com/best/rv/) — and 1,731 W (Penguin II) — [SolutionEnergy](https://solutionenergy.com/portable-power/rv/) (both via fetch). I could not open either Dometic source.

**[A] What a soft starter changes**
- Micro-Air EasyStart 364: "70% average reduction from LRA (locked-rotor)" (raw) — [spec sheet](https://citimarinestore.com/citiguide/wp-content/uploads/2024/01/Micro-Air-Easy-Start-364-ASY-364-X20-IP-Specification-Sheet.pdf)
- Owner measurement, Coleman Mach III 13.5K: 60 A peak before; 27.6, 21.5, 22.4, 25.3 and 25.0 A over five starts after (via fetch) — [ktmrfs, Good Sam forum, 2017-05-01](https://community.goodsam.com/t5/technical-issues/microair-easy-start-results/m-p/2586839). One owner, one unit.
- It does not lower running draw or extend runtime, and "doesn't guarantee that any particular power station will start the compressor" (via fetch) — [EcoFlow blog, 2026-10-29](https://www.ecoflow.com/us/blog/soft-start-for-rv-ac)

**[A] The other loads**

| Load | Stated draw | Wh/day used here | Source |
|---|---|---|---|
| 12 V compressor fridge, 8-10 cu ft | "around 900 watt-hrs per day" | **900** | [Mike Sokol, 2023-02-27](https://rvelectricity.substack.com/p/is-150-watts-of-solar-panels-enough) (via fetch) |
| Same class, Furrion FR86NF | 3.4 Ah at 75°F, 5.2 Ah at 95°F; 12 A max compressor | 3.4 × 12 × 24 = 979; 5.2 × 12 × 24 = **1,498 hot** | [etrailer](https://www.etrailer.com/p-FR86NF.html) (via fetch). The page does not print the time basis; I read it as per hour |
| Absorption fridge on propane | Ignition under 250 mA, humidity heater 240 mA, 12 V | 0.49 × 12 × 24 = **141** (ceiling) | [Norcold 8662/8682 manual](https://www.manualslib.com/manual/1076104/Norcold-8682.html?page=2) (via fetch) |
| Absorption fridge on 120 V | 300 W heater | 300 × 24 = 7,200 if always on | [Norcold Nx61 manual](https://www.manualslib.com/manual/1112530/Norcold-Nx61.html?page=46) (via fetch) |
| Furnace fan, 30,000 BTU Suburban SF-30FQ | 7.0 A at 12 V = 84 W | 84 × 4 h = **336** | [manuals.plus copy of the manual](https://manuals.plus/asin/B093CB7Z2V.pdf) (raw; third-party copy) |
| Water pump, Shurflo 4008 | 7.5 A max at 12 V = 90 W | 90 × 0.5 h = **45** | [Atlantic Pond Supply](https://www.atlanticpondsupply.com/shurflo/shurflo-4008-101-e65-3-0-revolution-water-pump-20140207133225) (via fetch) |
| LED ceiling light, Command | 0.26 A at 12 V = 3.1 W | 4 lights × 3.1 × 5 h = **62** | [etrailer](https://www.etrailer.com/question-313841.html) (via fetch) |
| Converter loss | 80% efficient (Progressive Dynamics PD9260) | divide 12 V loads by 0.80 | [High Sky RV Parts](https://highskyrvparts.com/progressive-dynamics-power-converter-pd9260-cv) (via fetch; retailer figure) |

### Inferences
- [A] The hours for the furnace (4), pump (0.5) and lights (5) are my assumptions. Print them beside the result.
- [B] Four load sets, in 12 V Wh per day:
  - **A, propane fridge, mild:** 141 + 45 + 62 = **248**
  - **B, propane fridge, cold nights:** 248 + 336 = **584**
  - **C, 12 V fridge, mild:** 900 + 45 + 62 = **1,007**
  - **C-hot, 12 V fridge at 95°F:** 1,498 + 45 + 62 = **1,605**
- [B] An absorption fridge left on 120 V can use up to 7,200 Wh/day, more than any single station here holds. It must be on propane when running from a power station.

### Gaps
- Dometic's running watts from Dometic's own page: the US Brisk II addresses returned 404, and the current Penguin II page lists no watts.
- Dometic DMC4101 measured use: rvtravel.com dropped the connection. Furrion's own site returned 429.
- Progressive Dynamics' own efficiency figure: its specification page did not load.
- Suburban's own service manual did not load fully, so no NT-20SEQ figure is given.

## What does each station offer once specs are on one basis?

### Takeaway
On AC energy actually delivered, idle draw and weight, the Jackery HomePower 3000 and BLUETTI Elite 300 lead for a trailer without air conditioning. Only the 3,600 W and larger models deliver a full 30 A through the RV outlet.

### Cited Findings

**[A] Normalised table.** Outlet amps = continuous watts ÷ 120. Peak amps = peak watts ÷ 120.

| Station (rated Wh) | RV outlet, usable amps | Peak W → amps | AC delivery | Idle, inverter on | Weight | Max solar | Source |
|---|---|---|---|---|---|---|---|
| Jackery HomePower 3000 (3,072) | 3,600 W, 30 A | 7,200 → 60 | not published; 85% assumed | 8 W | 59.5 lb | 1,000 W | [The Solar Lab](https://www.thesolarlab.com/review/jackery-homepower-3000-review); weight [SolutionEnergy](https://solutionenergy.com/portable-power/rv/) |
| Anker SOLIX F3000 (3,072) | 3,600 W, 30 A | 7,200 → 60 | 81% at 200 W, 91% at 1,800 W (Notebookcheck); 84% (The Solar Lab) | 20.5 W | 92 lb | 2,400 W | [The Solar Lab](https://www.thesolarlab.com/review/anker-f3000-review); [Notebookcheck, 2026-02-20](https://www.notebookcheck.net/Powerhouse-with-3-6-kW-and-3-kWh-Anker-Solix-F3000-review.1230949.0.html) (European unit); peak [Quiet Tech Report](https://quiettechreport.com/best-portable-power-stations-rv-air-conditioners/) |
| EcoFlow DELTA Pro 3 (4,096) | 4,000 W, outlet up to 30 A | 8,000 → 67 | 3,790 Wh, 93% (OutdoorGearLab); 89% at 3,650 W (The Solar Lab) | 0.91%/h = 37 W (PSG) | 113-114 lb | 2,600 W | [OutdoorGearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-delta-pro-3); [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-pro-3-review); [PSG](https://powerstationgeek.com/product-review/ecoflow-delta-pro-3-review/); outlet amps [Quiet Tech Report](https://quiettechreport.com/best-portable-power-stations-rv-air-conditioners/) |
| EcoFlow DELTA 3 Ultra Plus (3,072) | 3,600 W, 30 A | 7,200 → 60 | 85% | 24 W (22 W with the 30 A outlet off) | 74 lb | 1,600 W | [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-ultra-plus); peak [Powersized](https://powersized.com/best/rv/) |
| EcoFlow DELTA 3 Ultra (3,072) | 3,600 W, "genuine 30 amps" | none on the page read | 82% | 22 W | 72 lb | 800 W | [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-ultra) |
| BLUETTI Apex 300 (2,765) | 3,840 W, TT-30R 30 A | 7,680 "Lifting Power" → 64 | 2,390 Wh, 86% (StorageReview); 85% (The Solar Lab) | 20 W | 83.8 lb | 2,400 W | [StorageReview, 2026-11-09](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups); [The Solar Lab](https://www.thesolarlab.com/review/bluetti-apex-300) |
| BLUETTI Apex 200 (2,560) | 3,200 W, 26.7 A | no motor surge figure found | 90% | 12.8 W | 60 lb | 3,000 W | [The Solar Lab](https://www.thesolarlab.com/review/bluetti-apex-200) |
| BLUETTI Elite 300 (3,014) | 2,400 W, 20 A | 4,800 → 40 (PSG); 3,900 → 32.5 (The Solar Lab) | 2,760 Wh, 91% (PSG); 86% (The Solar Lab) | 15 W (both) | 58 lb | 1,200 W | [PSG](https://powerstationgeek.com/product-review/bluetti-elite-300-review/); [The Solar Lab](https://www.thesolarlab.com/review/bluetti-elite-300) |
| Anker SOLIX C2000 Gen 2 (2,048) | 2,400 W, 20 A ("not full 30A") | 4,000 → 33 (6,000 in short bursts, The Solar Lab) | 1,760 Wh, 86% (PSG); 89% (The Solar Lab) | 18 W (The Solar Lab); 8.4 W (PSG); 9 W advertised | 41.7 lb | 800 W | [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2); [PSG](https://powerstationgeek.com/product-review/anker-solix-c2000-gen-2-review/) (PSG figures from the sibling 12 V fridge notes, not reopened); 4,000 W peak and weight [SolutionEnergy](https://solutionenergy.com/portable-power/rv/) |
| BLUETTI AC200L (2,048) | 2,400 W, 20 A | 3,600 → 30 (SolutionEnergy: "not a motor surge rating"); 4,800 → 40 (PSG) | 1,830 Wh, 89% | 0.5%/h = 10 W | 61-62.4 lb | 1,200 W | [PSG](https://powerstationgeek.com/product-review/bluetti-ac200l-review/); [SolutionEnergy](https://solutionenergy.com/portable-power/rv/) |

All via fetch.

- **Availability flag:** OutdoorGearLab's page says EcoFlow discontinued the DELTA Pro 3 in December 2026 (via fetch) — [OutdoorGearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-delta-pro-3). A search found no other source for this. Check before recommending it.
- Our own brief has the HomePower 3000 sold out (read 2026-12-18) and the DELTA 3 Ultra sold out (read 2026-12-29).
- The DELTA 3 Max has no RV outlet (brief), and neither do the DELTA 3 Plus and Explorer 2000 v2 — [SolutionEnergy](https://solutionenergy.com/portable-power/rv/) (via fetch). All three need an adapter.

### Inferences
- [B] Usable Wh per lb: Elite 300 2,743 ÷ 58 = **47**; HomePower 3000 2,611 ÷ 59.5 = **44** (85% assumed); C2000 Gen 2 1,761 ÷ 41.7 = **42**; Apex 200 2,304 ÷ 60 = **38**; DELTA Pro 3 3,809 ÷ 113.5 = **34**; AC200L 1,823 ÷ 61 = **30**; Apex 300 2,378 ÷ 83.8 = **28**; F3000 at low load 2,488 ÷ 92 = **27**.
- [A] BLUETTI's "Lifting" figures are not comparable with a motor surge rating, so its peak amps are best-case.
- [A] The DELTA Pro 3 and Apex 300 are 120/240 V machines. I found no source saying whether the full peak is available on one 120 V leg.
- [A] The DELTA Pro 3's idle figure rests on one second-tier tester, and it costs 895 Wh/day (37.3 × 24). Name PSG if it is printed.

### Gaps
- HomePower 3000 measured efficiency: The Solar Lab gives none, PSG has no page at the expected address, and jackery.com returned 429.
- No source gives how long any station holds its peak rating.
- Prices are not in this file: use the brief's table for our products and the measurements_category notes for the rest.

## How long does each station run the air conditioner and the everyday loads, and which covers a weekend?

### Takeaway
Expect about 1.1 to 2.3 hours of continuous cooling at 1,599 W. A soft starter changes whether the compressor starts, not how long it runs. With a propane fridge most 2.5 kWh and larger stations cover a two-day weekend; with a 12 V fridge none does without solar or driving.

### Cited Findings
Inputs and links are in the two tables above. All figures here are arithmetic on them.

**[B] Will it start, and for how long?**
Hours = rated Wh × AC delivery % ÷ running watts. Start test: 63 A locked rotor without a soft starter, 27.6 A worst measured start with one, against peak amps.

| Station | Without soft starter | With soft starter | Hours at 1,350 W | Hours at 1,599 W | Hours at 1,913 W (desert) |
|---|---|---|---|---|---|
| DELTA Pro 3 | 67 A vs 63: margin | yes | 4,096 × 0.89 ÷ 1,350 = 2.7 | **2.3** | 1.9 |
| F3000 | 60 A vs 63: borderline | yes | 3,072 × 0.91 ÷ 1,350 = 2.1 | **1.7** | 1.5 |
| Elite 300 | 32.5-40 A vs 63: short | yes, 20 A outlet leaves little for other loads | 3,014 × 0.91 ÷ 1,350 = 2.0 | **1.7** | 1.4 |
| HomePower 3000 (85% assumed) | 60 A vs 63: borderline | yes | 3,072 × 0.85 ÷ 1,350 = 1.9 | **1.6** | 1.4 |
| DELTA 3 Ultra Plus | 60 A vs 63: borderline | yes | 3,072 × 0.85 ÷ 1,350 = 1.9 | **1.6** | 1.4 |
| DELTA 3 Ultra | no peak figure | no peak figure | 3,072 × 0.82 ÷ 1,350 = 1.9 | **1.6** | 1.3 |
| Apex 300 | 64 A "lifting" vs 63: borderline | yes | 2,765 × 0.86 ÷ 1,350 = 1.8 | **1.5** | 1.2 |
| Apex 200 | no motor surge figure | 26.7 A continuous vs 27.6: likely | 2,560 × 0.90 ÷ 1,350 = 1.7 | **1.4** | 1.2 |
| AC200L | 30-40 A vs 63: short | yes, thin margin at 30 A | 2,048 × 0.89 ÷ 1,350 = 1.4 | **1.1** | 1.0 |
| C2000 Gen 2 | 33 A vs 63: short | yes, thin margin | 2,048 × 0.86 ÷ 1,350 = 1.3 | **1.1** | 0.9 |

If the thermostat has the compressor on half the time, double the hours (an assumption; the fan would still run).

**[B] Days without hookups, trailer plugged into the station's AC outlet, inverter on all day**
Days = rated Wh ÷ (12 V load ÷ 0.80 converter ÷ AC delivery % + idle W × 24)

| Station | A: propane fridge, mild (248) | B: propane fridge, cold (584) | C: 12 V fridge (1,007) | C-hot (1,605) | Arithmetic for B |
|---|---|---|---|---|---|
| HomePower 3000 | 5.5 | **2.9** | **1.8** | 1.2 | 3,072 ÷ (584 ÷ 0.80 ÷ 0.85 + 8 × 24) |
| Elite 300 | 4.3 | **2.6** | **1.7** | 1.2 | 3,014 ÷ (584 ÷ 0.80 ÷ 0.91 + 15 × 24) |
| DELTA Pro 3 | 3.3 | **2.4** | **1.8** | 1.3 | 4,096 ÷ (584 ÷ 0.80 ÷ 0.93 + 37.3 × 24) |
| Apex 200 | 3.9 | **2.3** | **1.5** | 1.0 | 2,560 ÷ (584 ÷ 0.80 ÷ 0.90 + 12.8 × 24) |
| F3000 | 3.5 | **2.2** | **1.5** | 1.0 | 3,072 ÷ (584 ÷ 0.80 ÷ 0.81 + 20.5 × 24) |
| DELTA 3 Ultra | 3.4 | **2.2** | **1.5** | 1.0 | 3,072 ÷ (584 ÷ 0.80 ÷ 0.82 + 22 × 24) |
| DELTA 3 Ultra Plus | 3.3 | **2.1** | **1.5** | 1.0 | 3,072 ÷ (584 ÷ 0.80 ÷ 0.85 + 24 × 24) |
| Apex 300 | 3.3 | **2.1** | **1.4** | 1.0 | 2,765 ÷ (584 ÷ 0.80 ÷ 0.86 + 20 × 24) |
| AC200L | 3.5 | **1.9** | **1.2** | 0.8 | 2,048 ÷ (584 ÷ 0.80 ÷ 0.89 + 10.2 × 24) |
| C2000 Gen 2 | 2.6 at 18 W idle; 3.6 at 8.4 W | **1.6**; 2.0 | **1.1**; 1.2 | 0.7; 0.8 | 2,048 ÷ (584 ÷ 0.80 ÷ 0.86 + 18 × 24) |

**[B] Refill from solar**
Rule used: 300 Wh/day per 100 W of panel, the low end of Sokol's 300-400 — [Mike Sokol](https://rvelectricity.substack.com/p/is-150-watts-of-solar-panels-enough). So 400 W returns 1,200 Wh/day.

| Station | Days to refill from empty, 400 W, no loads | Load C, daily use | Days load C lasts with 400 W of solar |
|---|---|---|---|
| HomePower 3000 | 3,072 ÷ 1,200 = 2.6 | 1,673 Wh | 3,072 ÷ (1,673 − 1,200) = 6.5 |
| Elite 300 | 2.5 | 1,743 | 5.6 |
| Apex 200 | 2.1 | 1,706 | 5.1 |
| AC200L | 1.7 | 1,659 | 4.5 |
| DELTA Pro 3 | 3.4 | 2,249 | 3.9 |
| F3000 | 2.6 | 2,046 | 3.6 |
| C2000 Gen 2 (18 W) | 1.7 | 1,896 | 2.9 |

**[B] Refill from the tow vehicle**
- The factory 7-way plug will not do it. Its 12 V circuit "can only provide a maintenance charge to a trailer battery" (via fetch) — [etrailer, updated 2025-09-04](https://www.etrailer.com/question-238830.html)
- An 800 W alternator charger does: The Solar Lab saw EcoFlow's hold 800 W in a Jeep Wrangler with headlights, A/C and stereo on (via fetch) — [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-800w-alternator-charger-review). A second reviewer reports 780-795 W (via fetch; its times conflict with each other) — [BatterySkills](https://batteryskills.com/ef-ecoflow-800w-alternator-charger-review/)
- Driving hours at 800 W, losses not counted: 2 kWh stations 2,048 ÷ 800 = **2.6 h**; Apex 200 **3.2 h**; Apex 300 **3.5 h**; 3 kWh stations 3,072 ÷ 800 = **3.8 h**; DELTA Pro 3 **5.1 h**.
- From a 12 V socket at about 100 W ([SolutionEnergy](https://solutionenergy.com/portable-power/rv/), via fetch): 2,048 ÷ 100 = **20 h**; 3,072 ÷ 100 = **31 h**.

### Inferences
- [B] **Weekend answer (two full days, no recharge):**
  - Propane fridge, cold nights: HomePower 3000, Elite 300, DELTA Pro 3, Apex 200, F3000, DELTA 3 Ultra, DELTA 3 Ultra Plus and Apex 300 all pass. The AC200L and C2000 Gen 2 fall just short.
  - Propane fridge, mild: every station passes.
  - 12 V fridge: none passes. 400 W of solar or about three to four hours of driving with an 800 W charger closes the gap.
- [B] The DELTA Pro 3 holds 33% more than the HomePower 3000 but lasts about the same on load C (1.8 days each), because of PSG's 37 W idle figure.
- [B] One hour of cooling at 1,599 W costs as much battery as roughly one full day of load C (1,599 ÷ 0.86 = 1,859 Wh against 1,659-2,249 Wh).
- [A] "Borderline" is not "will fail". Locked-rotor amps are the worst-case instant, and nameplate peak ratings have no stated duration. Only a test settles it. Do not print "will start" or "won't start" for the 60 A group.

### Gaps
- **No timed or measured run of a 13,500 BTU rooftop unit on any of these stations was found.** All hours and start results are derived.
- Which alternator charger works with which station is not checked here (compatibility notes). Treat the 800 W hours as valid only where the maker sells a matching charger.
- Idle may be partly counted twice, since delivery tests already include some idle loss; days are slightly low.
- Model error: the 80% converter figure is one retailer's. At 90%, load B falls from 730 to 649 Wh at the outlet.

## Which of these facts do the cited rival pages NOT state?

### Takeaway
Basic air-conditioner hours, solar refill hours and a 12 V fridge budget already exist on rival pages. Not found on any I read: locked-rotor amps set against each station's peak, idle draw per station carried into trailer days, and the furnace fan.

### Cited Findings (all via fetch)
| Page | Already states | Does not state |
|---|---|---|
| [SolutionEnergy](https://solutionenergy.com/portable-power/rv/) (updated 2026-12-02) | Penguin II 1,731 W; about 1-2 h of cooling per station; soft start does not extend life; 300 Wh/day portable fridge; C2000 Gen 2 idle 9 W and 20 A outlet | Locked-rotor amps; idle for the others; whole-trailer days; solar hours |
| [Quiet Tech Report](https://quiettechreport.com/best-portable-power-stations-rv-air-conditioners/) (updated 2026-11-29) | 1.2-2.3 h at 1,500 W; soft start does not extend runtime | Any start figure; idle; daily Wh; days; recharge hours |
| [Powersized](https://powersized.com/best/rv/) (prices 2026-12-30) | Brisk II 1,670 W; 1-2.5 h nonstop, double at half cycling; 610 and 1,670 Wh day budgets; solar hours from 400 W; alternator times | Start watts for the air conditioner; locked-rotor amps; idle per station |
| [WattCrate](https://wattcrate.com/best-portable-power-station-for-30-amp-rv) (2026-08-24) | 1,300-1,800 W air conditioner; hours at 500 W | Peak watts; idle; cooling hours; days; recharge |
| [The Power Station Guide](https://thepowerstationguide.com/blog/best-portable-power-stations-rv-full-time) (2026-09-21) | Usable AC energy per day per station; idle for the C2000 Gen 2 (9 W) and Apex 300 (20 W); 800 W alternator adds 1.6 kWh in 2 h | Air-conditioner watts or hours; trailer days |
| [EmergencyEnergy](https://emergencyenergy.co/articles/rv-power-station/) (2026-09-20) | 1,500 W running, start "past 3,000W"; DELTA Pro 3 "two full days" on a mixed load | Locked-rotor amps; idle; daily Wh; alternator |
| [PowerLab Pro](https://powerlabpro.com/buying-guides/best-portable-power-station-for-rv/) (2026-06-25) | 1,200-1,500 W small air conditioners | Start watts; hours; days; idle |
| [WattSift](https://wattsift.com/power-stations/best/rv/), [RV Battery Hub](https://batrv.com/articles/portable-power-station-rv) | Station specs only | All of the above |

### Inferences
Strongest facts to put on the page, in order:
1. The start test in amps: 61-63 A locked rotor against 30-67 A peak, and 21.5-27.6 A with a soft starter.
2. Days per station with idle and converter loss included, split by fridge type (B: 1.6-2.9 days; C: 1.1-1.8).
3. A 9,200 BTU unit still has 58.4 locked-rotor amps, so downsizing does not avoid the soft starter.

Do not present cooling hours alone as new: three rivals have them.

### Gaps
- [Power Station Scout](https://powerstationscout.site/power-stations/best/rv/) (certificate error) and gearlab.space (address did not resolve) could not be read. TechRadar's list was not opened. Check them before claiming that no rival states a fact.
- WattSift's Canadian page was not opened.

## Unsourced

### Takeaway
These were looked for and left out of the tables.

### Gaps
- Dometic's own running watts for the Brisk II and Penguin II (404 or absent).
- HomePower 3000 efficiency, DC input volts and amps, and car-charging watts: they appeared only in search results; jackery.com returned 429 and manuals.plus 403.
- Peak watts for the DELTA 3 Ultra, and a motor surge rating for the Apex 200.
- Amps actually delivered by a 7-way plug while driving: etrailer calls it maintenance only and gives no measurement.
- Furrion's own consumption page (429), Dometic DMC4101 test (connection dropped), Shurflo's pressure-by-amps sheet (403).
- Independent confirmation that the DELTA Pro 3 is discontinued.
