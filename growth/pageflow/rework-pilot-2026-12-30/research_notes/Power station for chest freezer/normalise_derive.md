# Power station for a chest freezer, 3 days: normalised specs (angle A) and derived days (angle B)

All pages read 2026-12-30 unless a line says otherwise. US models, USD. "Brief table" = our own daily store reads, dated in the brief; no brand store was opened. Everything marked **[B]** is my arithmetic from the cited inputs.

**What the page can say that the cited rivals do not**
1. **[B]** For a labelled 7 cu ft freezer (685 Wh a day), most stations spend 30-67% of the battery on their own inverter, not the freezer. Battery size alone ranks them wrongly: Jackery's 5,040 Wh lasts about 2.1 days, Anker's 5,024 Wh S5000 about 5.1.
2. **[B]** The formula matches two published fridge run-downs to within about 5% (check below).
3. The yellow label is not a hot-garage figure. The federal test multiplies a chest freezer's measured use by 0.7. Undone, a 250 kWh/yr freezer is about 978 Wh a day at 90 °F.
4. **[B]** 400 W of panels in an average December turns a 2.2-2.6 day station into about 6-12 days, if its idle draw is low. The same panels take the F3800 Plus only from 0.9 to 1.2 days.

## What do 5, 7, 10 and 15 cu ft chest freezers use per day, and what is their start surge?

### Takeaway
Current EnergyGuide labels put manual-defrost chest freezers at 218-313 kWh a year, or about 0.6-0.86 kWh a day from 5 to 16 cu ft. Size matters less than expected: labelled 10 cu ft models use slightly less than 7 cu ft ones. ChatGPT's 1 kWh a day suits a hot garage or an older 15 cu ft unit. Start surge is well under 1 kW on the evidence found, so battery and idle draw decide this, not inverter size.

### Cited Findings
**[A] EnergyGuide labels (read from the label image); Wh/day = kWh/yr x 1000 / 365 [B]**

| Freezer (all manual-defrost chest) | Label kWh/yr | Wh/day |
|---|---|---|
| Midea MRC05M5CWW, 5.1 cu ft | [218](https://midea.com/content/dam/midea-aem/us/freezer/chest-freezers/energy-guides/Midea-MRC05M5CWW-UR-BD146-DQ.pdf) | 597 |
| GE FCM7ST, 7.0 cu ft | [250](https://static.pcrichard.com/docs/FCM7STWW_Energy_Guide.pdf) | 685 |
| RCA RFRF710, 7.1 cu ft | [247](https://pdf.lowes.com/productdocuments/99e17f8e-a728-4d2d-857d-af8053d89e7b/69001418.pdf) | 677 |
| Lowe's HCM9CW, 8.8 cu ft | [220](https://pdf.lowes.com/productdocuments/91a05a31-eee2-4949-8c08-f1adff992432/65810937.pdf) | 603 |
| Curtis RFRF1049-B, 10.0 cu ft | [233](https://pdf.lowes.com/productdocuments/0e3e7c67-ffca-461d-bef5-e7e6434f4681/69001412.pdf) | 638 |
| Midea MC102SWAR0RC1, 10.2 cu ft | [238](https://www.midea.com/content/dam/midea-aem/ca-fr/support/manuals-downloads/MC102SWAR0RC1%20Energy%20Guide.pdf) | 652 |
| Transform SR KLFC015MWD0, 14.8 cu ft | [292](https://pdf.lowes.com/productdocuments/8d5d3a1f-95e2-4d56-8b0f-46e355993c57/17716698.pdf) | 800 |
| Frigidaire FFCH16M5QW, 15.6 cu ft (ENERGY STAR) | [275](https://frigidaire.bynder.com/m/3443878b07678648/original/FFCH16M5Q_EG-pdf.pdf) | 753 |
| Amana AZC5216LW, 16.0 cu ft | [313](https://static.pcrichard.com/docs/AZC5216LW_Energy-Guide_01.pdf) | 858 |
| Whirlpool EH150, 14.8 cu ft, older label (2007 electricity rate) | [394](https://pdf.lowes.com/energyguides/058822011483.pdf) | 1,079 |

- [A] Why 10 can beat 7: federal limits (made since 2014-09-15) are 9.25AV + 136.8 kWh/yr for compact chest freezers and 7.29AV + 107.8 for full-size ones (AV = adjusted volume) — [10 CFR 430.32](https://www.law.cornell.edu/cfr/text/10/430.32)
- [A] The label test runs at 90 °F, then applies "0.7 for chest freezers and 0.85 for upright freezers" to adjust for average household usage: ET = EP x 1440 x K / T — [10 CFR 430 Subpt. B App. B, FindLaw copy, an older edition](https://codes.findlaw.com/cfr/title-10-energy/cfr-pt-10-430-subpt-b-app-b/)
- [A] DOE says testing at 90 °F with the door shut stands in for a 72 °F room with door openings — [Federal Register, 2021-10-12](https://www.govinfo.gov/content/pkg/FR-2021-10-12/html/2021-21663.htm)

**Start surge**
- [A] Danfoss B60C5BL, a 1/8 hp R600a low-back-pressure compressor (evaporating -35 to -15 °C): locked-rotor 7.24 A; 78 W input, 1.30 A — [Danfoss datasheet](https://lightcommercialrefrigeration.danfoss.com/pdf/danfoss_B60C5BL_R600a_115_60.pdf). **[B]** 7.24 A x 115 V = 833 VA
- [A] Midea MFC07M2AWW 7 cu ft data plate, as quoted by a blogger: 1.5 A running, 8.3 A LRA — [Ethan Reynolds, 2026-03-22](https://eco-living-journey-v2.pages.dev/blog/what-is-lra-on-a-freezer/). **[B]** 8.3 x 115 = 955 VA. Secondary source; the plate itself was not seen.
- [A] Measured start of a 1970s freezer (5.0 A nameplate): under 5 A for about 0.3 s. A 1986 refrigerator: about 13 A for about 0.5 s — [No Outage](https://www.nooutage.com/start.htm)

### Inferences
- **[B]** Undoing the 0.7 factor: 685 / 0.7 = 978 Wh/day for the 7 cu ft GE at 90 °F with the lid shut; 800 / 0.7 = 1,143 for the 14.8 cu ft. Read the "1,000 Wh/day" column below as "7 cu ft in a hot garage".
- Every station below is rated at 1,500 W continuous or more, above the roughly 830-955 VA locked-rotor figures.

### Gaps
- No named, dated kWh/day measurement of a modern chest freezer was opened. Forum figures (0.76 kWh/day for a 7 cu ft) appeared only in a search summary; the forum returned 403 and was not retried. Do not print them.
- energystar.gov and its dataset did not answer.

## Per station: usable Wh, AC idle draw, continuous and surge watts, max solar input

### Takeaway
Measured idle draw runs from 6 W to 112 W, a far wider spread than delivered energy (81-94% of rated in the figures used here). Makers' own idle figures can mislead: Anker's 9 W for the C2000 Gen 2 was measured at about 18 W with the AC outlets on.

### Cited Findings
TSL = The Solar Lab. PSR = [powerstations.reviews results table](https://powerstations.reviews/power-station-test-results) (updated 2026-12-25), which collects other testers' figures.

| Station | Rated Wh | Share delivered on AC | Idle, AC on | Continuous / surge W | Solar max W | Price and availability (brief table) |
|---|---|---|---|---|---|---|
| Anker SOLIX S5000 | 5,024 | [91.4%, TSL](https://www.thesolarlab.com/review/anker-solix-s5000); 97% Popular Mechanics via PSR | [8.8 W at 120 V; 13.7 W at 240 V](https://www.thesolarlab.com/review/anker-solix-s5000) | 4,500 / 8,000 | 3,000 | $2,999.99, ships Apr 13, 2027 |
| BLUETTI Apex 200 | 2,560 | [90%, TSL](https://www.thesolarlab.com/review/bluetti-apex-200) | [12.8 W](https://www.thesolarlab.com/review/bluetti-apex-200) | 3,200 / over 3,600 in TSL's test | 3,000 | $1,329.05 with code, ships early March 2027 |
| Apex 200 + B300K | 5,324.8 | as Apex 200 | as Apex 200 (kit not tested) | 3,200 | 3,000 | $2,421.55 with code, ships early March 2027 |
| EcoFlow DELTA 3800 Gen4 | 3,763 | [3.37 kWh, 89.6%, pv magazine](https://pv-magazine-usa.com/2026/12/02/ecoflow-delta-3800-gen4-review-a-compact-powerful-no-nonsense-portable-power-station/); [3,625 Wh, Digital Trends](https://digitaltrends.com/home/ecoflow-delta-3800-and-3000-gen4-review) | [14 W, EcoFlow's rating](https://digitaltrends.com/home/ecoflow-delta-3800-and-3000-gen4-review) | 3,600 / 7,200 | 2,000 | Not in brief table; [$1,899, "Sold out on store"](https://backuppowerhub.com/ecoflow-delta-3800-gen4-review/) |
| EcoFlow DELTA 3000 Gen4 | 3,072 | [84%, TSL](https://www.thesolarlab.com/review/ecoflow-delta-3000-gen4) | [12.4 W (EcoFlow says 14)](https://www.thesolarlab.com/review/ecoflow-delta-3000-gen4) | 3,600 / about 5,000 in TSL's test | 1,000 | $1,499, ships Jan 31, 2027 |
| EcoFlow DELTA 3 Ultra Plus | 3,072 | [85%, TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-ultra-plus) | [22 W with the 30 A outlet off, 24 W with it on](https://www.thesolarlab.com/review/ecoflow-delta-3-ultra-plus) | 3,600 | 1,600 | $1,699 (12-30), no pre-order note |
| EcoFlow DELTA 3 Ultra | 3,072 | [82%, TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-ultra) | [22 W](https://www.thesolarlab.com/review/ecoflow-delta-3-ultra) | 3,600 | 800 | Sold out (our current page, 12-29) |
| BLUETTI Elite 300 | 3,014 | [86%, TSL](https://www.thesolarlab.com/review/bluetti-elite-300) | [15 W](https://www.thesolarlab.com/review/bluetti-elite-300) | 2,400 / 3,900 in TSL's test | 1,200 | $1,234.05 with code, ships early Feb 2027 |
| BLUETTI Apex 300 | 2,765 | [85%, TSL](https://www.thesolarlab.com/review/bluetti-apex-300) | [about 20 W](https://www.thesolarlab.com/review/bluetti-apex-300) | 3,800 | 2,400 | Amazon record, no price |
| BLUETTI FridgePower | 2,016 | [81%, TSL](https://www.thesolarlab.com/review/bluetti-fridgepower) | [16.8 W](https://www.thesolarlab.com/review/bluetti-fridgepower) | 1,800 / 3,600 | 1,000 | $949.05 with code; + BC200 (4,032 Wh) $1,709.05; ships late March 2027 |
| BLUETTI Elite 200 V2 | 2,073.6 | [94%, TSL](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) | [9.5 W](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) | 2,600 / 3,000 for over 2 min in TSL's test | 1,000 | $901.55 with code, ships late Jan 2027 |
| Anker SOLIX S2000 | 2,010 | 91% TSL via PSR | [about 6 W](https://www.thesolarlab.com/review/anker-solix-s2000) | 1,500 / 3,000 | 400 | $749.99, ships Feb 23, 2027 |
| Pecron E3800 | 3,840 | [84%, TSL](https://www.thesolarlab.com/review/pecron-e3800) | [21 W](https://www.thesolarlab.com/review/pecron-e3800) | 4,200 / about 5,400 in TSL's test | 3,000 | Not priced |
| EcoFlow DELTA Pro 3 | 4,096 | [89%, TSL](https://www.thesolarlab.com/review/ecoflow-delta-pro-3-review); [3,790 Wh, GearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-delta-pro-3) | 49 W, HOBOTECH via PSR | 4,000 / 8,000 | [2,600](https://wattnerds.com/power-stations/ecoflow-delta-pro-3/) | Sold out (our current page) |
| Jackery Explorer 5000 Plus | 5,040 | 4,440 Wh, HOBOTECH via PSR | [58 W, TSL](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review) | 7,200 / 9,500 for 20-30 s in TSL's test | 4,000 (TSL) | Amazon record, no price |
| Anker SOLIX F3800 Plus | 3,840 | [83%, Zelpio](https://www.zelpio.com/blog/anker-solix-f3800-plus-review/) | [about 112 W, Zelpio, 2026-08-23](https://www.zelpio.com/blog/anker-solix-f3800-plus-review/) | 6,000 / cut out near 7,200 (Zelpio) | 3,200 | Not in brief table |
| EcoFlow TITAN 5000 Classic | 5,017 | No test found | No figure found | 4,000 | 3,200 | $2,399 (12-28), no pre-order note |
| Nature's Generator L6000 / + Power Pod | 3,840 / 7,680 | No test found | No figure found | 6,000 | 2,400 | $2,280 / $3,705 with code, no pre-order note |

Blank-source watts and solar figures come from the brief table or the linked TSL review's spec list.

- [A] Conflicts to keep in view:
  - F3800 family idle: 112 W on the Plus (Zelpio), [80 W on the original F3800](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review) (TSL), 70 W for the original in PSR's table.
  - S5000: TSL's other article gives [8.5 W and 96%](https://www.thesolarlab.com/review/anker-s2000-s5000-e10). ESS News saw about 10 W, as quoted by [Backup Power Hub](https://backuppowerhub.com/compare/anker-solix-s5000-vs-ecoflow-titan-5000-plus/).
- [A] C2000 Gen 2: Anker's 9 W covers only the screen and USB ports; with AC on, about 18 W — [TSL](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2)
- [A] The TITAN 5000 Classic manual says AC outlets turn off by themselves when idle, names refrigerators as a load that can trigger it, and says to set the AC timeout to "never" in the app — [manual copy](https://satellitephonestore.com/uploads/documentation/7639/EcoFlow%20TITAN%205000%20Classic_User%20Manual.pdf)

### Gaps
- No idle or delivery test found for the TITAN 5000 Classic or the L6000, the two larger units in the brief table with no pre-order note.
- F3800 Plus idle after Anker's software update: the article describing it returned 403.
- Our current page credits 40-50 W for the DELTA Pro 3 to The Solar Lab. I did not find that figure on the TSL pages I opened.

## Derived: days per station per freezer size, with and without idle loss

### Takeaway
**[B]** Of the stations with a measured or rated idle figure, these reach 3 days on battery with a 7 cu ft freezer: S5000 (5.1), Apex 200 + B300K (4.8), DELTA 3800 Gen4 (3.3) and, only just, FridgePower + BC200 (3.0). All four are pre-order or sold out. Units with no pre-order note need solar (DELTA 3 Ultra Plus) or have no idle test (TITAN 5000 Classic, L6000).

### Cited Findings
Formula: **days = rated Wh x share delivered / (freezer Wh per day + idle W x 24)**. Inputs are in the two tables above.
Example, S5000 with a 7 cu ft freezer: 5,024 x 0.914 / (685 + 8.8 x 24) = 4,592 / 896 = 5.1 days.

**Days with idle included; the last two columns are for the 7 cu ft freezer**

| Station | 5 cu ft (597) | 7 cu ft (685) | 10 cu ft (638) | 15 cu ft (800) | 1,000 Wh/day | 7 cu ft, idle ignored | Share of battery lost to idle |
|---|---|---|---|---|---|---|---|
| Anker S5000 | 5.7 | **5.1** | 5.4 | 4.5 | 3.8 | 6.7 | 24% |
| Apex 200 + B300K | 5.3 | **4.8** | 5.1 | 4.3 | 3.7 | 7.0 | 31% |
| DELTA 3800 Gen4 (3.37 kWh, 14 W rated) | 3.6 | **3.3** | 3.5 | 3.0 | 2.5 | 4.9 | 33% |
| FridgePower + BC200 | 3.3 | **3.0** | 3.1 | 2.7 | 2.3 | 4.8 | 37% |
| Pecron E3800 | 2.9 | 2.7 | 2.8 | 2.5 | 2.1 | 4.7 | 42% |
| DELTA 3000 Gen4 | 2.9 | 2.6 | 2.8 | 2.4 | 2.0 | 3.8 | 30% |
| Elite 300 | 2.7 | 2.5 | 2.6 | 2.2 | 1.9 | 3.8 | 34% |
| Apex 200 | 2.5 | 2.3 | 2.4 | 2.1 | 1.8 | 3.4 | 31% |
| Anker S2000 | 2.5 | 2.2 | 2.3 | 1.9 | 1.6 | 2.7 | 17% |
| DELTA 3 Ultra Plus | 2.3 | 2.2 | 2.2 | 2.0 | 1.7 | 3.8 | 44% |
| Elite 200 V2 | 2.4 | 2.1 | 2.2 | 1.9 | 1.6 | 2.8 | 25% |
| Jackery 5000 Plus | 2.2 | 2.1 | 2.2 | 2.0 | 1.9 | 6.5 | 67% |
| DELTA 3 Ultra | 2.2 | 2.1 | 2.2 | 1.9 | 1.6 | 3.7 | 44% |
| Apex 300 | 2.2 | 2.0 | 2.1 | 1.8 | 1.6 | 3.4 | 41% |
| DELTA Pro 3 | 2.1 | 2.0 | 2.0 | 1.8 | 1.7 | 5.3 | 63% |
| FridgePower alone | 1.6 | 1.5 | 1.6 | 1.4 | 1.2 | 2.4 | 37% |
| F3800 Plus | 1.0 | 0.9 | 1.0 | 0.9 | 0.9 | 4.7 | 80% |

**Check of the formula against published run-downs**
- S5000: TSL's roughly 1,300 Wh/day kitchen fridge ran [3 days 24 minutes](https://www.thesolarlab.com/review/anker-solix-s5000) = 72.4 h. Formula: 4,592 / (54.2 + 8.8) = 72.9 h.
- DELTA 3000 Gen4: the same daily load ran [about 37 h](https://www.thesolarlab.com/review/ecoflow-delta-3000-gen4). Formula: 2,580 / (54.2 + 12.4) = 38.7 h.
- The one real freezer run found: Ian Bell's outdoor freezer ran [4 days 2 h 46 min](https://digitaltrends.com/home/ecoflow-delta-3800-and-3000-gen4-review) on a DELTA 3800 Gen4 (Digital Trends, 2026-11-22). Freezer type, size and air temperature are not given, and the article still has unfilled placeholders where the temperature and settings belong. **[B]** It implies 3,372 / 98.8 - 14 = about 20 W average, or 480 Wh/day.

**Largest idle draw that still makes 3 days** = (usable Wh / 3 - freezer Wh/day) / 24, for units with no idle test, assuming 85% delivery

| Station | 7 cu ft | 15 cu ft | 1,000 Wh/day |
|---|---|---|---|
| L6000 + Power Pod (6,528 Wh) | 62 W | 57 W | 49 W |
| TITAN 5000 Classic (4,264 Wh) | 31 W | 26 W | 18 W |
| L6000 alone (3,264 Wh) | 17 W | 12 W | 4 W |

### Inferences
- L6000 + Power Pod is the safest unit with no pre-order note: it makes 3 days with a 7 cu ft freezer unless its idle exceeds 62 W. Only the F3800 family exceeds that in the table above; PSR's range across all stations is 5-75 W.
- TITAN 5000 Classic is a maybe. It passes at 31 W or less, and its idle is unknown.
- The formula slightly double-counts idle, because discharge tests already contain some. Quote days to one decimal, as "about".
- Kits (Apex 200 + B300K, FridgePower + BC200) use the base unit's idle and delivery. Any draw by the added battery is not included.

### Gaps
- No chest-freezer run-down with a stated size and temperature found for any station.

## Derived: panel watts for break-even at 3-5 peak sun hours

### Takeaway
**[B]** Solar helps, and a low-idle station needs about half the panels. A 7 cu ft freezer breaks even at about 300-380 W of panels with 4 sun hours on the low-idle stations, 650-740 W on the DELTA Pro 3 or Jackery, and 1,270 W on the F3800 Plus.

### Cited Findings
- [B input] A 400 W panel, by state, from PVWatts v8 (south-facing, 20° tilt, 14.08% losses). December / June kWh a day: Florida 1.19 / 1.68; Texas 1.11 / 1.79; New York 0.82 / 1.83; Illinois 0.74 / 1.94; Washington 0.43 / 1.74 — [GreenCalculus](https://greencalculus.com/guides/how-much-electricity-does-a-solar-panel-produce/)
- **[B]** Median of that page's 51 rows (50 states and DC): 0.92 kWh a day in December, 1.89 in June (1.9 used below).

Formula: **panel W = (freezer Wh/day + idle x 24) / share delivered / (sun hours x 0.8)**. The 0.8 for panel losses is my assumption; ChatGPT's saved answer used 0.75.
Example, Elite 300: (685 + 360) / 0.86 / (4 x 0.8) = 380 W.

| Station, 7 cu ft freezer | Wh needed per day | 3 h | 4 h | 5 h | Days with no sun | Days with 400 W, median December | Days with 200 W, median December |
|---|---|---|---|---|---|---|---|
| S2000 (solar capped at 400 W) | 911 | 380 | 285 | 228 | 2.2 | no limit, just | 4.5 |
| Elite 200 V2 | 971 | 405 | 304 | 243 | 2.1 | 40 | 4.1 |
| S5000 | 981 | 409 | 306 | 245 | 5.1 | 83 | 9.7 |
| Apex 200 | 1,102 | 459 | 345 | 276 | 2.3 | 14 | 4.0 |
| DELTA 3800 Gen4 | 1,140 | 475 | 356 | 285 | 3.3 | 17 | 5.5 |
| DELTA 3000 Gen4 | 1,170 | 487 | 366 | 292 | 2.6 | 12 | 4.3 |
| Elite 300 | 1,215 | 506 | 380 | 304 | 2.5 | 10 | 4.0 |
| Apex 300 | 1,371 | 571 | 428 | 343 | 2.0 | 6.1 | 3.0 |
| DELTA 3 Ultra Plus | 1,427 | 595 | 446 | 357 | 2.2 | **6.1** | 3.2 |
| DELTA Pro 3 | 2,091 | 871 | 653 | 523 | 2.0 | 3.5 | 2.5 |
| Jackery 5000 Plus | 2,358 | 982 | 737 | 589 | 2.1 | 3.5 | 2.7 |
| F3800 Plus | 4,064 | 1,693 | 1,270 | 1,016 | 0.9 | 1.2 | 1.1 |

Days with solar = rated Wh / (Wh needed per day - panel Wh per day). Example, DELTA 3 Ultra Plus: 3,072 / (1,427 - 920) = 6.1.

- In a median June, 400 W (1,900 Wh/day) covers every station above except the DELTA Pro 3 (21 days), Jackery (11) and F3800 Plus (1.8).

### Inferences
- **Best measured answer with no pre-order note:** DELTA 3 Ultra Plus ($1,699, 12-30) with a 7 cu ft freezer lasts about 2.2 days alone, about 3.2 with 200 W of panels and about 6 with 400 W, in a median-state December. These are averages; a storm outage can bring days with almost no sun.
- In Washington in December, 400 W gives 430 Wh a day: 3,072 / (1,427 - 430) = 3.1 days for the same station.

### Gaps
- NREL's PVWatts API could not be reached, so the solar figures rest on GreenCalculus's PVWatts runs.
- Panel prices and voltage matching were not checked (compatibility researcher).

## Which of these do the cited rival pages NOT state?

### Takeaway
Neither cited or listed rival page I could read gives an idle figure or chest-freezer days. One uncited rival gives chest-freezer days but leaves idle draw out of the sum.

### Cited Findings
- [Solar Waypoint three-way](https://www.solarwaypoint.com/compare-power-stations/anker-solix-f3800-vs-ecoflow-delta-pro-3-vs-jackery-explorer-5000-plus/): peak output and solar input only. No idle draw, usable Wh, freezer kWh or freezer days. It lists Jackery's solar maximum as 5,200 W, against TSL's 4,000 W.
- [WattNerds, DELTA Pro 3](https://wattnerds.com/power-stations/ecoflow-delta-pro-3/) (specs updated 2026-09-29): "about 55 hours on a full-size refrigerator". No idle draw, usable Wh or chest freezer.
- [Backup Power Hub, S5000 vs TITAN 5000 Plus](https://backuppowerhub.com/compare/anker-solix-s5000-vs-ecoflow-titan-5000-plus/) (not cited by ChatGPT): chest freezer at 30 W, "about 5.9 days" for both, from capacity x 0.85 / watts. It quotes the S5000's idle but does not subtract it. **[B]** With 8.8 W idle its own inputs give 4,270 / (720 + 211) = 4.6 days.
- [Ethan Reynolds' freezer guide](https://eco-living-journey-v2.pages.dev/blog/how-many-watts-chest-freezer/) (not cited; updated 2026-10-05): kWh/day ranges by freezer size and runtimes for three 1-2 kWh stations with a flat 15% loss. No idle draw, no solar days.
- [powerstations.reviews](https://powerstations.reviews/power-station-test-results) (not cited): publishes idle and delivery by tester, so **those raw figures are not new**. Its run-down tables cover kitchen refrigerators only.
- ChatGPT's saved answer (2026-11-07) used 85% efficiency and no idle draw: 3.5 days for the DELTA Pro 3, 3.3 for the F3800 Plus and 4.3 for the Jackery at 1 kWh/day. **[B]** With idle: 1.7, 0.9 and 1.9.

### Inferences
Not found on any page read: days by labelled freezer size with idle subtracted, the check against real run-downs, the 0.7 label factor applied to a hot garage, the idle ceiling for untested stations, and December days with 200 or 400 W of panels.

### Gaps
- The EcoFlow and Anker pages ChatGPT cited were not opened (brief rule: no reads of our brands' stores), so I cannot say what they state about idle draw or freezers.

## Unsourced
- Idle draw and delivered Wh for the TITAN 5000 Classic, L6000 and L6000 Power Pod: searched reviews and the TITAN manual.
- Surge rating for the TITAN 5000 Classic and L6000.
- A named kWh/day measurement of a current chest freezer; a measured start surge for a current US model.
- Refused or unreachable: forum.solar-electric.com (403), the Yahoo article on the F3800 update (403), energystar.gov (timeout), NREL PVWatts API, the Cornell and eCFR copies of Appendix B.
