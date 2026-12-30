# Measurements and whole category: power station to keep reptile heat on in a power outage (angles E and F)

All pages read 2026-12-31 unless a line says otherwise. US market, USD. Figures were read through a page-reading tool, so quote marks are short and wording should be rechecked before printing as a quote. "TSL" = The Solar Lab (its reviews carry no publication date, only © 2026). "PSR" = powerstations.reviews, an aggregator that names the tester for each figure. "Brief" = the "we link" table in our research brief, with its read date.

## Documented keeper tests: has anyone actually heated an enclosure from a power station?

### Takeaway
Yes, one, and none of the outage pages I could open mentions it. A ball python keeper ran a heat mat and controller from a 360 Wh EcoFlow RIVER Plus for 19 hours, using 83% of the battery. A year later the same keeper reported that the station had switched its AC output off in the middle of the night.

### Cited Findings
- **[E] Keeper test, posted 2021-11-29.** User "Djanno": EcoFlow RIVER Plus (360 Wh) powering a Raspberry Pi controller and a heat mat, unplugged from the wall. It ran 19 hours and fell from 95% to 12%, about 4.4% an hour. The station showed about 3 W with only the Pi running and about 16 W with the mat on. The keeper says the display's estimate of almost 24 h was optimistic. The heat lamp was left out, and no temperatures were reported. — [ball-pythons.net, "Power outages?", post #16](https://ball-pythons.net/forums/showthread.php?p=2766371)
- **[E] The setup, posted 2021-11-22.** 16 W heat mat, 75 W heat lamp, Raspberry Pi controller. The keeper planned about 20 W of backup by dropping the lamp. — [same thread, post #13](https://ball-pythons.net/forums/showthread.php?p=2766371)
- **[E] Follow-up after a real outage, posted 2022-11-23.** The vivarium ran fine during the outage, but later the station "just switched off AC power randomly in the middle of the night for no apparent reason". The keeper also says EcoFlow sent several replacements before one worked. No setting is named as cause or fix. — [same thread, post #19](https://ball-pythons.net/forums/showthread.php?p=2766371)

### Inferences
- [B/E] 360 Wh × 0.83 = 299 Wh over 19 h = **15.7 W average taken from the battery**, controller, mat and the station's own losses together. At that rate a full charge lasts 360 / 15.7 = 22.9 h.
- The overnight shutoff looks like an idle timeout or a faulty unit. The keeper does not say, so neither should we.
- The RIVER Plus is an old model. Use it as proof of the method, not as a pick.

### Gaps
- One keeper, one test, a mat only. I found no documented test of a ceramic heat emitter or heat lamp on a power station.
- No keeper test reported enclosure temperatures while on battery.

## Named measurements of idle draw and low-load efficiency

### Takeaway
Named testers put idle draw with the AC on between about 3 W and 27 W. With the inputs in the runtime table below, that is 18% to 53% of what the battery supplies on a 24 W mat. Where testers state a load for their capacity tests, it is about 250 W or more, so I found no published "usable Wh" figure that was measured at a reptile-heater load.

### Cited Findings

**Idle draw (AC on, nothing plugged in) and energy delivered, by tester [E]**

| Station (rated Wh) | Idle, tester | Delivered or efficiency, tester |
|---|---|---|
| Anker SOLIX S2000 (2,010) | [about 6 W, TSL](https://www.thesolarlab.com/review/anker-solix-s2000); [2.5-2.8 W, Michael Barton, Techtest, 2026-10-04](https://techtest.org/anker-solix-s2000-test-kompakte-2000-wh-powerstation-mit-extrem-effizientem-usv-modus/); [just over 10% of charge a day, Marcus Schwarten, Notebookcheck, 2026-10-07](https://www.notebookcheck.net/2-kilowatt-hours-have-never-been-this-light-Anker-Solix-S2000-power-station-review.1418245.0.html) | Just over 1,900 Wh at about 250 W (Notebookcheck, EU 230 V unit); 1,778-1,969 Wh depending on load (Techtest); 91% (TSL) |
| BLUETTI Elite 200 V2 (2,073.6) | [9.5 W, TSL](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) (page does not say which outputs were on) | 94% (TSL); [1,910 Wh, StorageReview via PSR](https://powerstations.reviews/power-station-test-results) |
| EcoFlow DELTA 2 Max (2,048) | [13.6 W, inverter on, TSL](https://www.thesolarlab.com/review/ecoflow-delta-2-max-review) | 86% (TSL); [1,800 Wh, StorageReview via PSR](https://powerstations.reviews/power-station-test-results) |
| EcoFlow DELTA 3 Max (2,048) | [about 27 W, inverter on, TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-max) | 79% (TSL) |
| Jackery Explorer 2000 v2 (2,042) | [17 W, PSR list](https://powerstations.reviews/power-station-test-results) | [1,710 Wh, GearLab via PSR](https://powerstations.reviews/power-station-test-results) |
| BLUETTI Elite 100 mini (1,004.8) | [13.5 W, TSL](https://www.thesolarlab.com/review/bluetti-elite-100-mini) | 97% (TSL, load not stated) |
| DJI Power 1000 Mini (1,008) | **Conflict:** [10 W, TSL](https://www.thesolarlab.com/review/dji-power-1000-mini); [about 15 W over 16 h, The Technology Man, 2026-05-07](https://thetechnologyman.com/dji-power-1000-mini-full-review-small-but-seriously-capable/) | **Conflict:** 95% (TSL); 810 Wh, 80%, at 700 W (The Technology Man) |
| Anker SOLIX C1000 Gen 2 (1,024) | [about 13.8 W, inverter on, TSL](https://www.thesolarlab.com/review/anker-solix-c1000-gen-2) | 86% (TSL); [890 Wh, GearLab via PSR](https://powerstations.reviews/power-station-test-results) |
| BLUETTI Elite 100 V2 (1,024) | [about 16 W, inverter on, TSL](https://www.thesolarlab.com/review/bluetti-elite-100-v2) | 80% (TSL); [890 Wh, GearLab via PSR](https://powerstations.reviews/power-station-test-results) |
| Jackery Explorer 1000 v2 (1,070; see version note below) | [18 W, Jackery's own figure, PSR list](https://powerstations.reviews/power-station-test-results); no independent reading found | [910 Wh, GearLab, 2026-07-23](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/jackery-explorer-1000-v2) |
| BLUETTI AC180 (1,152) | [15 W, BLUETTI's own figure, PSR list](https://powerstations.reviews/power-station-test-results) | [950 Wh, GearLab via PSR](https://powerstations.reviews/power-station-test-results) |
| BLUETTI Pioneer Na (900) | [8.6 W, inverter on, TSL](https://www.thesolarlab.com/review/bluetti-pioneer-na) | about 86% (TSL) |
| EcoFlow DELTA 3 Classic (1,024) | [17 W, TSL via PSR](https://powerstations.reviews/power-station-test-results) | [83%, TSL via PSR](https://powerstations.reviews/power-station-test-results) |
| EcoFlow RIVER 2 Pro (768) | [20 W, PSR list](https://powerstations.reviews/power-station-test-results); GearLab's own page gives no idle figure | [600 Wh in the text, 620 Wh in the table, GearLab, 2026-01-13](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-river-2-pro) |
| EcoFlow RIVER 260 Gen4 (256) | [5.3 W, inverter on, TSL](https://www.thesolarlab.com/review/ecoflow-river-260-gen4) | 79.6% (TSL) |
| BLUETTI Elite 30 V2 (288) | [about 19 W: 100% to 19% in 12 h, AC on, Eco off, The Technology Man, 2025-12-23](https://thetechnologyman.com/this-189-bluetti-elite-30-v2-power-station-is-better-than-i-expected/) | 231 Wh on AC, 80% (same) |

**What load the efficiency tests used**
- GearLab drains each unit at about 80% of its rated maximum output. Its method page mentions no idle or low-load test. — [GearLab, how we test](https://www.outdoorgearlab.com/topics/camping-and-hiking/best-power-station/how-we-test)
- Techtest says the S2000's AC outlets are more efficient at higher loads than at very low ones; it gives no figure at 50 W or 100 W. — [Techtest, 2026-10-04](https://techtest.org/anker-solix-s2000-test-kompakte-2000-wh-powerstation-mit-extrem-effizientem-usv-modus/)
- The one independent light-load reading found: 77% on AC from a 403 Wh BLUETTI AC60 running a laptop, a monitor and a speaker. The wattage is not stated. The reviewer adds that for loads under 100 W "the efficiency can be quite low for large stations". — [Michael Breitung, Fstoppers, 2023-10-11](https://fstoppers.com/reviews/power-station-photographers-review-bluetti-ac60-642395)
- **Maker claim, not a test:** Anker states 88% at 100 W and 96% at 400 W for its S Series, against "below 80%" at 100 W as typical for the industry. No method or test date is given. — [Anker press release, 2026-08-06](https://www.wboc.com/online_features/press_releases/anker-solix-publishes-first-multi-load-efficiency-data-for-portable-power/article_9954593f-1631-58b4-9900-3e87404c673f.html); [Digital Trends, 2026-08-07, attributes the same figures to Anker](https://www.digitaltrends.com/cool-tech/anker-just-exposed-a-big-problem-with-portable-power-stations/)

**Auto-off**
- **Jackery Explorer 1000 v2:** the AC outlets switch off after 12 hours at 25 W or less, unless Energy Saving Mode is turned off. — [PSR dataset note, dated 2026-12-29](https://powerstations.reviews/api/v1/latest.json), citing Jackery's product page. Secondhand; confirm in the manual.
- **BLUETTI Elite 30 V2:** with Eco on, the outputs shut down when not in use. — [The Technology Man](https://thetechnologyman.com/this-189-bluetti-elite-30-v2-power-station-is-better-than-i-expected/)
- **DJI Power 1000 Mini:** by default the AC turns off when no load is attached. The tester had to disable Timeouts in the app to measure overnight. — [The Technology Man](https://thetechnologyman.com/dji-power-1000-mini-full-review-small-but-seriously-capable/)
- **AFERIY P010:** Eco mode can shut the station down at loads below 8 W. — [PSR dataset note](https://powerstations.reviews/api/v1/latest.json)

### Inferences
- **[D/E] A 24 W heat mat sits under Jackery's 25 W line.** On that rule, the outlets would switch off after 12 hours with the mat working normally, thermostat or not. This is the sharpest finding for this shopper, if the manual confirms it.
- **[B] Runtime = delivered Wh / (heater W + idle W).** Estimates, not tests. "100 W cycling" means a 100 W emitter on half the time (50 W average). Delivered Wh were measured at higher loads, so real runtimes at mat loads may be shorter.

| Station | Inputs | 16 W | 24 W mat | 100 W cycling | 100 W nonstop | Idle share at 24 W |
|---|---|---|---|---|---|---|
| Anker S2000 | 1,900 / 6 | 86 h | 63 h | 34 h | 18 h | 20% |
| BLUETTI Elite 200 V2 | 1,910 / 9.5 | 75 h | 57 h | 32 h | 17 h | 28% |
| EcoFlow DELTA 2 Max | 1,800 / 13.6 | 61 h | 48 h | 28 h | 16 h | 36% |
| Jackery Explorer 2000 v2 | 1,710 / 17 | 52 h | 42 h | 26 h | 15 h | 41% |
| EcoFlow DELTA 3 Max | 1,618 / 27 | 38 h | 32 h | 21 h | 13 h | 53% |
| BLUETTI Elite 100 mini | 975 / 13.5 | 33 h | 26 h | 15 h | 8.6 h | 36% |
| BLUETTI Pioneer Na | 774 / 8.6 | 31 h | 24 h | 13 h | 7.1 h | 26% |
| Anker C1000 Gen 2 | 890 / 13.8 | 30 h | 24 h | 14 h | 7.8 h | 37% |
| BLUETTI Elite 100 V2 | 890 / 16 | 28 h | 22 h | 13 h | 7.7 h | 40% |
| Jackery Explorer 1000 v2 | 910 / 18 | 27 h | 22 h | 13 h | 7.7 h | 43% |
| EcoFlow DELTA 3 Classic | 850 / 17 | 26 h | 21 h | 13 h | 7.3 h | 41% |
| DJI Power 1000 Mini | 810 / 15 (lower reading) | 26 h | 21 h | 12 h | 7.0 h | 38% |
| EcoFlow RIVER 2 Pro | 600 / 20 | 17 h | 14 h | 8.6 h | 5.0 h | 45% |
| EcoFlow RIVER 260 Gen4 | 204 / 5.3 | 9.6 h | 7.0 h | 3.7 h | 1.9 h | 18% |
| BLUETTI Elite 30 V2 | 231 / 19 | 6.6 h | 5.4 h | 3.3 h | 1.9 h | 44% |

- On the mat, the DELTA 3 Max lasts about 32 h, only 6 h more than the half-size Elite 100 mini (26 h). Idle draw cancels most of its extra battery.
- The smaller RIVER 260 Gen4 outlasts the larger Elite 30 V2 on a mat, for the same reason.
- S2000 at Notebookcheck's drain (10% of 2,010 Wh over 24 h = about 8 W): 1,900 / 32 = 59 h on the mat. Say "about 59 to 63 h".
- Our current page uses 907 Wh and 17 W (The Technology Man) for the C1000 Gen 2, and 1,030 Wh (StorageReview) for the AC180. TSL's 13.8 W and GearLab's 950 Wh differ, so name the tester beside each.

### Gaps
- No independent delivered-Wh test at 16-100 W for any US candidate.
- PSR shows several testers per model and I took its first-listed figure. Where the table says "via PSR", I did not open the original test.

## Which models do ChatGPT, its cards, the rival pages and our table name?

### Takeaway
ChatGPT named seven stations across its three chats and showed no catalog cards. The reptile pages name almost none: one mentions Jackery and Goal Zero as brands only, and UDPOWER lists its own five models.

### Cited Findings
- [F] **ChatGPT, three chats, 2026-11-07 and 11-08 (from the brief):** BLUETTI Elite 200 V2 $899, EcoFlow DELTA 3 Max $879 and Jackery Explorer 300 v2 $269 (all at Best Buy); BLUETTI AC180 $499, then $899; Anker SOLIX C1000 $449.99; EcoFlow DELTA 2 Max $1,199, then $1,049; Jackery "Solar Generator 1000 v2" $699. It also searched for the EcoFlow DELTA 2. Catalog cards: none.
- [F] ChatGPT's runtimes in all three chats use a flat 85% and mention standby draw only as "additional", without a figure (from the brief).
- [F] **AnimalStart (cited):** Jackery and Goal Zero, no models. — [AnimalStart](https://www.animalstart.com/article/how-to-protect-your-reptiles-habitat-during-power-outages-using-smart-thermostats)
- [F] **UDPOWER guide (not in ChatGPT's results):** C200, C400, C600, S1200, S2400. — [UDPOWER, 2026-12-21](https://udpwr.com/blogs/portable-power-station-knowledge/reptile-tank-terrarium-power-outage-backup)
- [F] **BackupCalc (in the results, not cited):** 31 models from RIVER 3 to Explorer 5000 Plus. — [BackupCalc](https://backupcalc.com/power-stations/)
- [F] **Our current page:** DELTA 2 Max, Elite 200 V2, DELTA 3 Max, AC180, C1000 Gen 2, Explorer 1000 v2, Elite 100 V2, Elite 30 V2 (brief).

### Inferences
- Candidates missing from our page that the measurements favour: Anker S2000 (lowest idle at 2 kWh), BLUETTI Pioneer Na (8.6 W, no pre-order flag), BLUETTI Elite 100 mini and EcoFlow RIVER 260 Gen4.

### Gaps
- None for the ChatGPT answers. The other spec-list pages in its results (powermatchlab, campingsolar, willitrunpower and similar) were not opened; none was cited.

## Prices, stock and the one reason each loses

### Takeaway
The two best-measured stations for a mat are both on pre-order: the Elite 200 V2 until late January and the S2000 until Feb 23, 2027. Of the 2 kWh stations with no pre-order flag, the DELTA 3 Max at $949 is the one ChatGPT names, and it has the worst idle draw here.

### Cited Findings
Prices for our brands come from the brief's table with its read date; their stores were not read. "PSR data" is the [PSR dataset](https://powerstations.reviews/api/v1/latest.json) of maker-store prices, with its check date.

| Station | Price | Stock | Why it loses |
|---|---|---|---|
| BLUETTI Elite 200 V2 | $949; $901.55 with our code (brief, 12-30; code tested 12-28) | Pre-order, late January 2027 | Cannot arrive for an outage this month |
| Anker SOLIX S2000 | $749.99 (brief, 12-30) | Pre-order, Feb 23, 2027 | Longest wait of the picks |
| EcoFlow DELTA 3 Max | $949 (brief, 12-28) | No pre-order flag in brief; in stock (PSR data, 12-28) | 27 W idle: more than a 24 W mat uses |
| EcoFlow DELTA 2 Max | No price found | Sold out (PSR data, 12-24) | Not for sale at the maker |
| Jackery Explorer 2000 v2 | $999 (PSR data, 12-29) | Pre-order (PSR data, 12-29) | Costs more than the DELTA 3 Max and is not shipping |
| BLUETTI Elite 200 mini | $849; $806.55 with our code (brief, 12-28) | Pre-order, Jan 18, 2027 | No independent idle test found |
| BLUETTI Pioneer Na | $699; $664.05 with our code (brief, 12-28; code tested 12-29) | No pre-order flag in brief; in stock (PSR data, 12-28) | Most expensive per Wh of the 1 kWh group (900 Wh) |
| BLUETTI Elite 100 mini | $399; $379.05 with our code (brief, 12-28) | Pre-order, Jan 19, 2027 | Pre-order; 700 W AC limit (no issue for heat) |
| BLUETTI Elite 100 V2 | $549; $521.55 with our code (brief, 12-28) | Pre-order, Jan 20, 2027 | $150 more than the mini, with higher idle |
| Anker SOLIX C1000 Gen 2 | $579.99 at Anker (brief, 12-30); $529.98 on Amazon (our price file, 12-28) | Anker: pre-order, Feb 16, 2027. Amazon: in stock 12-28 | About a day on a mat, no more |
| EcoFlow DELTA 3 Classic | $529; $510 at checkout through our link (brief, 12-28) | No pre-order flag in brief; in stock (PSR data, 12-28) | 17 W idle |
| Jackery Explorer 1000 v2 | $559 (PSR data, 12-28); $559 on Amazon (our price file, 12-28) | In stock at both | 25 W / 12 h auto-off, 18 W idle |
| Jackery Explorer 300 v2 | $299 (PSR data, 12-28); ChatGPT showed $269 at Best Buy | In stock (PSR data) | 288 Wh; Jackery lists 10 W idle (PSR data) |
| EcoFlow RIVER 2 Pro | $389 (brief, 12-28) | Pre-order, late December 2026 | 20 W idle on a 768 Wh battery |
| EcoFlow RIVER 260 Gen4 | $249 (brief, 12-28) | No pre-order flag in brief; in stock (PSR data, 12-28) | About 7 h on a mat, under 2 h on a 100 W emitter |
| BLUETTI Elite 30 V2 | $299.99; $285 with our code (brief, 12-30; code tested 12-29) | Pre-order, early January 2027 (Light Gray) | About 5 h on a mat |
| BLUETTI AC180 | Last $549 (our page, 12-24) | Sold out (PSR data, 12-28) | Not for sale at the maker |
| Anker SOLIX C1000 (first generation) | None listed (PSR data, 12-19) | Not stated | No current maker price |
| ALLPOWERS R2500 V2 (1,920 Wh) | $699; $629.10 with our code (brief, 12-28; code tested 12-29) | No pre-order flag in brief | No idle or capacity test found; neither ChatGPT nor the reptile pages name it |
| Growatt INFINITY 2000 PRO (2,048 Wh) | $799 (brief, 12-28) | No pre-order flag in brief | Same |
| ALLWEI PPS2400 (2,048 Wh) | $879; $808.68 at checkout through our link (brief, 12-28) | No pre-order flag in brief | Same |
| UDPOWER S1200 (1,190 Wh) | [$399.99](https://udpwr.com/products/udpower-s1200-portable-power-station) (store read 12-31) | Available | No independent idle or capacity test found |
| UDPOWER S2400 (2,083 Wh) | [$799.99](https://udpwr.com/products/udpower-s2400-portable-power-station) (store read 12-31) | Available | Same |
| Pecron E1000LFP (1,024 Wh) | [$399](https://www.pecron.com/products/pecron-e1000lfp-portable-power-station-2000w-1024wh) (store read 12-31) | Shown unavailable | Unavailable; [18 W idle, TSL via PSR](https://powerstations.reviews/power-station-test-results) |
| Pecron F1000LFP (960 Wh) | $329 (PSR data, 12-28) | In stock | [80%, 14 W idle, TSL via PSR](https://powerstations.reviews/power-station-test-results) |
| Dabbsson 600L (768 Wh) | $332 (PSR data, 12-28) | In stock | [85%, 14 W idle, TSL via PSR](https://powerstations.reviews/power-station-test-results); smaller battery |
| Goal Zero Yeti 700 (677 Wh) | $699.95 (PSR data, 12-28) | In stock | Highest price per Wh here; no idle figure listed |
| DJI Power 1000 Mini | No current US price; TSL paid about $470 at review | Not stated | Two testers disagree on idle and delivery |

- **Version trap:** Jackery now sells a black Explorer 1000 v2 with 1,024 Wh; earlier stock under the same name holds 1,070 Wh. — [PSR dataset note](https://powerstations.reviews/api/v1/latest.json). GearLab's 910 Wh was measured on the 1,070 Wh version.

### Inferences
- **For a keeper who needs one now:** the DELTA 3 Max has the longest estimated run of the stations named by ChatGPT that carry no pre-order flag. On a mat, the Pioneer Na gives about 24 h against its 32 h, for about $285 less with our code ($949 − $664.05).
- **For a keeper who can wait:** the S2000 is $200 cheaper than the Elite 200 V2 at list price, with a longer estimate at every load above.

### Gaps
- Best Buy's page for the Explorer 300 v2 timed out, so ChatGPT's $269 is not confirmed.
- PSR's "in stock" is a third party's reading of the maker's store.

## Cited rival pages: what each states, its date, what it leaves out

### Takeaway
No reptile page I could open gives a station's idle draw or a keeper's test. UDPOWER, which ChatGPT did not retrieve, already covers ECO mode and says idle draw matters most at 15-20 W, but it gives no figures and leaves idle out of its runtimes.

### Cited Findings

| Page | Date | States | Leaves out |
|---|---|---|---|
| [AnimalStart, smart thermostats](https://www.animalstart.com/article/how-to-protect-your-reptiles-habitat-during-power-outages-using-smart-thermostats) (cited) | 2025-08-25 in ChatGPT's results; none seen on page | 100 W heater about 5 h on 500 Wh; 600 VA UPS runs thermostat and router 4-6 h; Jackery and Goal Zero as brands | Losses (500 / 100 = 5 h exactly), idle draw, auto-off, models, prices |
| [Pets.co.uk](https://www.pets.co.uk/blog/reptile-vivarium-temperature-in-winter-heating-thermostats-and-power-cut-safety) (cited; UK) | 2026-08-11 | Runtime = usable Wh / connected watts; warns of inverter losses and thermostat cycling; "no single safe outage time for every reptile" | Any runtime, station, wattage, idle draw or auto-off |
| Jackery FAQ, Explorer 1000 v2 (cited) | 2026-08-20 in ChatGPT's results | Refused (403), not read | n/a |
| [AnimalStart, controllers with backup](https://www.animalstart.com/article/reptile-controllers-with-backup-power-options-for-power-outages/) | 2025-05-25, updated 2026-07-14 | 10 W thermostat + 100 W emitter at 50% = about 60 W; 1-2 kWh runs one heater "several hours" | Power stations by name, idle draw, auto-off |
| [BreedClarity](https://breedclarity.com/en-gb/reptiles/guides/reptile-care-during-power-outage/) | 2026-07-12 | A station works only if output, surge, capacity and certification match | All numbers |
| [PetNovaWorld](https://petnovaworld.com/reptile-power-outage-plan-how-to-keep-your-tank-warm-without-electricity/) | 2026-10-14 | 500-1,000 Wh runs a 25-50 W mat 10-20 h; tropical setups have about 12 h in a mild room, 6-8 h in a cold one | Models, prices, idle draw, auto-off, any source for the hours |
| [Furry Critter, frog-eyed gecko](https://www.furrycritter.com/pages/products_gear/reptiles/frog_eyed_gecko_tech.htm) | None | A modest UPS runs an emitter and thermostat 1-3 h | Power stations entirely |
| [BackupCalc](https://backupcalc.com/power-stations/) | Reviewed 2026-10-26 | Fridge (60 W) and CPAP (35 W) runtimes for 31 models | Idle draw, its efficiency assumption, auto-off, reptiles |
| [UDPOWER](https://udpwr.com/blogs/portable-power-station-knowledge/reptile-tank-terrarium-power-outage-backup) (not in the results) | 2026-12-21 | Mat 4-24 W, emitter 60-150 W; 20 W load for 53.6 h on 1,190 Wh at 90%; ECO can cut a cycling thermostat; "disable ECO / auto-off mode" | Idle draw in its math (it says so), any test, any other brand |

### Inferences
- BackupCalc's hours match a flat 85% (1,024 × 0.85 / 60 = 14.5 h). It therefore gives the DELTA 3 Max and DELTA 2 Max identical runtimes, though their idle draws differ by 13 W.
- **What is new against the pages I opened:** the keeper's 19-hour test, the overnight AC shutoff, named idle figures applied to heater loads, and Jackery's 25 W line against a 24 W mat. ECO mode as a warning is not new, because UDPOWER has it. The raw idle figures are not new either, because PSR publishes them.

### Gaps
**Unsourced (looked for, not usable)**
- **Petco**, both articles: the main one returned 403. I did not retry it or use Petco's alternate hosts, so I cannot say what it states about backup power.
- **Jackery FAQ** (403): the 18 W standby and the 25 W / 12 h rule rest on PSR's reading of Jackery. Confirm in the manual before publishing.
- **Android Authority on Anker OptiSave** (403): a search summary says Anker's own data shows about 69% at 10 W for the S2000, 36% for the DELTA 2 Max and 32% for the DELTA 3 Max. Page not opened and the data is a competitor's. Do not print.
- **BLUETTI community post on the Elite 30 V2:** a search summary gives 9.1 W standby and an Eco cutoff under 10 W after one hour. The page would not load. It conflicts with The Technology Man's 19 W.
- **MorphMarket "Power outage" thread:** 403. May hold more keeper reports.
- **BLUETTI's blog post on keeping reptiles warm in an outage:** found in search, not opened, because it sits on one of our brands' store sites. A search summary says it advises turning AC-ECO off for thermostat-controlled heat, so do not claim nobody says this.
- **Furry Critter, short-tailed python page:** not opened.
