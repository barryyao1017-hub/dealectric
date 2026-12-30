# Low-watt shutoff can end reptile heat

**If you need a station now for one enclosure on a heat mat, buy the Anker SOLIX C1000 Gen 2: $529.98 on Amazon, in stock on 2026-12-28.** It runs a 16 W mat for about 30 hours [D], and its auto-off looks for a plug, not for watts, so a small mat does not trip it. For 48 to 72 hours on a mat, or for several enclosures, the best buy is the Anker SOLIX S2000 at $749.99. It is on pre-order until February 23, 2027. The BLUETTI Elite 200 V2 ($901.55 with code) is nearly as good and ships about a month sooner, in late January. The fact that decides whether the heat stays on is the low-watt shutoff. Jackery's manual says the Explorer 1000 v2, which ChatGPT recommended for this question, ships set to turn off all outputs after 12 hours at 25 W or less. Zoo Med's heat mats draw 4, 8, 16 and 24 W. Once the shutoff is dealt with, the station's own idle draw decides how long the heat lasts, and it ranges from 6 W to 27 W among the stations of about 2 kWh. No station here of about 2 kWh or less runs a 100 W ceramic emitter nonstop for even 24 hours [D].

*Conventions.* Pages were read on 2026-12-30 US time unless another date is given (the notes log these reads as 12-31, on Tokyo time). **[D]** means calculated here. No named lab has published a timed run of a reptile heater on a power station, so no hour figure below is a test result, except the one keeper's run. "Record" means Dealectric's own daily store read or cart test. TSL is The Solar Lab, whose reviews are undated. PSR is powerstations.reviews, which collects other testers' figures ([test results](https://powerstations.reviews/power-station-test-results)) and store prices ([dataset](https://powerstations.reviews/api/v1/latest.json)). **[re-read]** means the wording or figure came through a page-reading tool or at second hand.

## Which station to buy, and for whom

| Shopper | Pick | Price and stock | Calculated hours [D] | What they give up |
|---|---|---|---|---|
| One enclosure on a mat, about 24 hours, needs it now | **Anker SOLIX C1000 Gen 2**, 1,024 Wh | $529.98 on Amazon, in stock (price file, 12-28). Anker's own store: $579.99, ships Feb 16, 2027 (record, 12-30) | 30 h at 16 W; 25 h with a 5 W thermostat added; 23 h at 24 W | Does not reach 48 h |
| One enclosure on a mat for 48 or 72 hours, or several enclosures, can wait | **Anker SOLIX S2000**, 2,010 Wh | $749.99, ships Feb 23, 2027 (record, 12-30) | 83 h at 16 W; 61 h at 24 W; 33 h at 50 W | Eight weeks; no 12 V port |
| The same, but wants it in January | **BLUETTI Elite 200 V2**, 2,073.6 Wh | $949; $901.55 with DEALECTRIC (cart test 12-28); ships late January 2027 (record, 12-30) | 75 h at 16 W; 57 h at 24 W; 32 h at 50 W | $151.56 more than the S2000; ECO mode ships on |
| Several enclosures or 48 hours, needs it now | **Two C1000 Gen 2, used one after the other** | 2 × $529.98 = $1,059.96 | 59 h at 16 W; 47 h at 24 W; 28 h at 50 W | Someone must swap them |
| 100 W emitter for 72 hours, can wait | **BLUETTI Apex 200 + B300K**, 5,324.8 Wh | $2,549; $2,421.55 with DEALECTRIC (cart test 12-28); ships early March 2027 (record, 12-28) | 76 h at half duty; 58 h at 70% | Price; TSL measured the Apex 200 without the battery |

**Why the C1000 Gen 2 beats the other stations that are in stock.** It costs less than the [Jackery Explorer 1000 v2 at $559](https://powerstations.reviews/api/v1/latest.json), idles lower and has no watt threshold. It outlasts the EcoFlow DELTA 3 Classic by about four hours on a 16 W mat for $19.98 more. That margin matters: with a 5 W thermostat added, the Classic drops to 22 hours and misses a full day [D].

**Two small stations beat one EcoFlow DELTA 3 Max.** The measurements notes favour the DELTA 3 Max for shoppers who need one now. This report does not. At $949 it idles at [about 27 W](https://www.thesolarlab.com/review/ecoflow-delta-3-max), more than a 24 W mat uses. Two C1000 Gen 2 units cost $110.96 more and run a 16 W mat for 59 hours against 38 [D]. Keep the spare switched off until the first is empty, or its idle draw is wasted. For two mat enclosures, giving each its own station also works, at about 30 hours each with a 16 W mat [D].

**Two cheaper options deserve a mention.** The page should name both, with their limits:

- **Pecron F1000LFP, $329, available** ([Pecron](https://www.pecron.com/products/pecron-f1000lfp-portable-power-station-1500w-960wh)). It calculates to about 26 hours on a 16 W mat [D]. TSL's 80% and 14 W were measured [on a 1,004 Wh version](https://powerstations.reviews/power-station-test-results), and the one now sold holds 960 Wh. Its manual was not read, so its auto-off behaviour is open. If that checks out, it is the value pick for one mat.
- **BLUETTI Elite 100 mini, $379.05 with code, ships Jan 19, 2027** (record, 12-28). It calculates to about 29 hours on a 16 W mat [D]. Its auto-off default was not read either.

## The deciding fact: a heat mat can look like "nothing plugged in"

**Jackery's manual gives the clearest rule.** Energy Saving Mode is on "by default". It applies when no device is connected or the connected device is at or below a set value, which the table gives as 25 W for AC. Then "the device will automatically turn off all outputs after 12 hours" ([Explorer 1000 v2 manual, page 4](https://www.mrsolar.com/content/pdf/jackery/jackery-1000-v2.pdf); I re-read the text for this report). The older Explorer 300, model JE-300E, applies the same 25 W line [after 6 hours](https://m.media-amazon.com/images/I/B1t+xaqA8bL.pdf).

**Set that against the heaters.** Zoo Med's under-tank mats are rated [4, 8, 16 and 24 W](https://zoomed.com/?p=1491) [re-read], and Exo Terra's are [4, 8, 16 and 25 W](https://exo-terra.com/products/heating/substrate-heaters/heat-mat-4w/) [re-read]. Every one is at or under Jackery's line.

**The thermostat changes the sum, and the notes missed this.** A thermostat adds [2 to 5 W](https://udpwr.com/blogs/portable-power-station-knowledge/reptile-tank-terrarium-power-outage-backup), by UDPOWER's figure. A 4, 8 or 16 W mat still totals 21 W or less. A 24 W mat totals 26 to 29 W while heating, just over the line, then drops to a few watts between cycles [D]. The manual does not say whether a heating cycle resets the timer. The page should make the firm claim for mats up to 16 W and call the 24 W mat borderline.

**BLUETTI's version is different.** The Elite 200 V2 ships with ECO on, and its manual says to disable it "when connecting small devices under 60W" ([manual V2.0, page 16](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)). Every mat listed above is under that. The app manual adds that heat does not return by itself: after a shutdown, "the AC power switch needs to be turned on again" ([page 17](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/996c1d0c-4ed7-4fbd-a24b-ccbbfd0b8c68.pdf)).

**One keeper's record shows both sides.** On ball-pythons.net, user Djanno ran a 16 W mat and a controller on a 360 Wh EcoFlow RIVER Plus for [19 hours, from 95% to 12%](https://ball-pythons.net/forums/showthread.php?p=2766371) (2021-11-29) [re-read]. That is 299 Wh ÷ 19 h = 15.7 W on average [D]. A year later the same keeper wrote that the station "just switched off AC power randomly in the middle of the night" (2022-11-23) [re-read]. The keeper names no cause, so the page must not blame auto-off. This is one person, one mat and an old model, with no temperatures reported.

### How new this is

**No rival page the researchers could open sets a named station's shutoff against a heater's watts.** That covers two of the three pages ChatGPT cited: [AnimalStart](https://www.animalstart.com/article/how-to-protect-your-reptiles-habitat-during-power-outages-using-smart-thermostats) and [Pets.co.uk](https://www.pets.co.uk/blog/reptile-vivarium-temperature-in-winter-heating-thermostats-and-power-cut-safety). It also covers BreedClarity, PetNovaWorld and a second AnimalStart page. None gives an idle draw either. The claim has three limits:

- **The third cited page, Jackery's Explorer 1000 v2 FAQ, refused the read.** It may state the 25 W rule itself. The page must not say "no cited page states this". What is new is matching the rule to mat wattages.
- **The general warning is not new.** [UDPOWER](https://udpwr.com/blogs/portable-power-station-knowledge/reptile-tank-terrarium-power-outage-backup) (2026-12-21) already says to disable ECO mode for thermostat-controlled heat. ChatGPT's saved results do not include it.
- **Idle figures are public, and our current page already uses them.** They set the ranking, but they are not the new fact.

## Settings that make the plan work

| Station | Auto-off as shipped | What to do |
|---|---|---|
| Anker SOLIX C1000 Gen 2 | On. Off if no plug is detected for over 15 min ([guide, p. 9](https://manuals.plus/anker-solix/c1000-gen-2-portable-power-station-manual.pdf), third-party copy) | Leave the thermostat plugged in |
| Anker SOLIX S2000 | On. Shuts down after 12 h if "all output ports remain inactive"; no watt figure ([Anker support](https://service.ankersolix.com/article-description/Why-does-Anker-SOLIX-S2000-shut-down-automatically), undated) [re-read] | Set the timer to Never in the Anker app |
| BLUETTI Elite 200 V2 | On. No factory number; the app manual recommends 20 W, 4 h | Turn AC-ECO off in settings or the app |
| BLUETTI Elite 100 V2 | **Manuals disagree:** on in [V2.1](https://s4.bluettipower.com/bluetti_lgf/support/2025/07/f530cba7-24cc-4d2f-a0d3-b3ce8ed81add.pdf), off in [V3.1](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/81a69e72-f8b6-41e9-a057-24a767ff28a5.pdf) and [V5.1](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf). Range 10-40 W, 1-4 h | Check that the ECO icon is off |
| BLUETTI Elite 30 V2 | On. No number; disable it for devices under 10 W ([manual, p. 16](https://s4.bluettipower.com/bluetti_lgf/support/2025/08/3310400e-57e7-4b62-b1fc-030bd780a06e.pdf)) | Turn AC-ECO off |
| BLUETTI AC180 | Default not stated. 15-30 W, 1-4 h ([manual, p. 13 and 19](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC180_User_Manual.pdf)) | Turn AC-ECO off |
| Jackery Explorer 1000 v2 | On. 25 W or less, 12 h, all outputs | Hold the AC and main power buttons until the Energy Saving icon disappears |
| EcoFlow DELTA 2 Max | On. 12 h "without any load" ([manual, p. 5](https://cdn.shopify.com/s/files/1/0922/0059/9919/files/EcoFlow_DELTA_2_Max_User_Manual.pdf)) | Set AC timeout to never in the app |
| EcoFlow DELTA 3 Max, DELTA 3 Classic | On. "A certain period", no number ([Max](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US), [Classic](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US)) [re-read] | Set AC timeout to never in the app |

**EcoFlow's rule is about no load, not low load.** Do not write that a small mat trips it. EcoFlow does say that intermittent loads may trigger the timeout (DELTA 2 Max manual, page 2).

**Test on battery, not on the wall.** BLUETTI says ECO "is not available when charging with AC power" (Elite 200 V2 manual, page 16), so a plugged-in trial hides the fault. The useful test is to unplug the station and run the real thermostat and heater past the timer: 4 hours at BLUETTI's recommended setting, 12 for Jackery.

**A blank output reading can be normal.** The C1000 Gen 2 screen does not show output [below 15 W](https://service.ankersolix.com/article-description/Why-is-the-output-power-not-being-displayed-on-Anker-SOLIX-C1000-Gen-2-s-LCD-screen) [re-read]. With a 4 or 8 W mat, check that the mat is warm.

**Thermostat type decides whether a cheap UPS is dangerous.** Spyder Robotics, which makes Herpstat, says a proportional thermostat needs a true sine wave. On a modified sine wave, its dimming part "typically will not turn off properly and stays stuck ON" ([Spyder Robotics](https://spyderrobotics.com/index.php?main_page=page&id=11&chapter=1)) [re-read]. That means too much heat, not too little. It says relay (on/off) thermostats will work on modified sine wave. Pure sine wave was confirmed in the manuals of the AC180 and DELTA 2 Max. For the picks above it still needs a line from each spec page.

**A dimming thermostat may also sit under a shutoff line for hours**, because it lowers power instead of switching off. No maker says this; it is an inference.

**Switchover time does not separate these stations.** Stated figures run from 10 to 30 ms, and a mat or emitter stays warm far longer than that (inference). Jackery and EcoFlow advise connecting one device, which fits one thermostat feeding the heaters. No maker of a current candidate was found saying it may stay plugged in permanently.

## Calculated runtimes, one line of arithmetic each

**Hours = usable Wh ÷ (average heater W + idle W).** All figures are calculated [D].

- C1000 Gen 2, 16 W mat: 1,024 × 0.86 = 881; 881 ÷ (16 + 13.8) = 29.6 h
- S2000, 16 W mat: 2,010 × 0.91 = 1,829; 1,829 ÷ (16 + 6) = 83.1 h
- Elite 200 V2, 24 W mat: 1,910 ÷ (24 + 9.5) = 57.0 h
- DELTA 3 Max, 24 W mat: 2,048 × 0.79 = 1,618; 1,618 ÷ (24 + 27) = 31.7 h
- Apex 200 + B300K, 100 W emitter at half duty: 5,324.8 × 0.90 = 4,792; 4,792 ÷ (50 + 12.8) = 76.3 h

| Station (usable Wh, idle W) | 8 W | 16 W | 16 W + 5 W thermostat | 24 W | 50 W | 70 W | 100 W |
|---|---|---|---|---|---|---|---|
| Anker S2000 (1,829, 6) | 130.7 | 83.1 | 67.7 | 61.0 | 32.7 | 24.1 | 17.3 |
| BLUETTI Elite 200 V2 (1,910, 9.5) | 109.1 | 74.9 | 62.6 | 57.0 | 32.1 | 24.0 | 17.4 |
| EcoFlow DELTA 2 Max (1,800, 13.6), owners only | 83.3 | 60.8 | 52.0 | 47.9 | 28.3 | 21.5 | 15.8 |
| EcoFlow DELTA 3 Max (1,618, 27) | 46.2 | 37.6 | 33.7 | 31.7 | 21.0 | 16.7 | 12.7 |
| BLUETTI Pioneer Na (774, 8.6) | 46.6 | 31.5 | 26.1 | 23.7 | 13.2 | 9.8 | 7.1 |
| **Anker C1000 Gen 2** (881, 13.8) | 40.4 | 29.6 | 25.3 | 23.3 | 13.8 | 10.5 | 7.7 |
| BLUETTI Elite 100 mini (860, 13.5) | 40.0 | 29.2 | 24.9 | 22.9 | 13.5 | 10.3 | 7.6 |
| BLUETTI Elite 100 V2 (890, 16) | 37.1 | 27.8 | 24.1 | 22.2 | 13.5 | 10.3 | 7.7 |
| EcoFlow DELTA 3 Classic (850, 17) | 34.0 | 25.8 | 22.4 | 20.7 | 12.7 | 9.8 | 7.3 |
| Jackery Explorer 1000 v2 (871, 18), 1,024 Wh version | 33.5 | 25.6 | 22.3 | 20.7 | 12.8 | 9.9 | 7.4 |
| Pecron F1000LFP (768, 14) | 34.9 | 25.6 | 21.9 | 20.2 | 12.0 | 9.1 | 6.7 |
| EcoFlow RIVER 260 Gen4 (204, 5.3) | 15.3 | 9.6 | 7.7 | 7.0 | 3.7 | 2.7 | 1.9 |
| BLUETTI Elite 30 V2 (260, 11) | 13.7 | 9.6 | 8.1 | 7.4 | 4.3 | 3.2 | 2.3 |

**What the columns mean.** 50 W is one 100 W emitter on half the time, or about two 24 W mats on nonstop. 70 W is that emitter in a cold room. 100 W is an emitter that never cycles off. Jackery's 871 Wh is GearLab's 910 Wh scaled from the older 1,070 Wh battery (910 × 1,024 ÷ 1,070).

### Which station covers 24, 48 and 72 hours

| Largest average load each can carry [D: usable Wh ÷ hours − idle] | 24 h | 48 h | 72 h |
|---|---|---|---|
| Anker S2000 | 70 W | 32 W | 19 W |
| BLUETTI Elite 200 V2 | 70 W | 30 W | 17 W |
| EcoFlow DELTA 3 Max | 40 W | 7 W | none |
| Anker C1000 Gen 2 | 23 W | 5 W | none |
| BLUETTI Apex 200 + B300K | 187 W | 87 W | 54 W |

**A 72-hour plan needs a 16 W load or a much bigger battery.** Among the stations of about 2 kWh, only the S2000 and Elite 200 V2 reach 72 hours on a 16 W mat. Add a 5 W thermostat and both fall short, at 68 and 63 hours. For three days they need the thermostat to cycle the mat off some of the time, or a recharge. The notes did not research recharging from a car, generator or solar panel.

**Plan on more than half duty.** The 50% figure is [AnimalStart's worked example](https://www.animalstart.com/article/reptile-controllers-with-backup-power-options-for-power-outages/). UDPOWER gives 65-75% for a room at 55-62°F, without a test. A simple heat-loss model agrees on direction: an emitter holding 88°F at half duty in a 72°F room needs 50 × (88 − 60) ÷ 16 = 88% once the room is at 60°F [D].

### How far to trust the hours

- **Light loads were not tested.** Capacity was mostly measured at 250 W or more. Real delivery at 16 to 50 W may be lower, so write "about".
- **BLUETTI's own formula is more cautious.** It gives the Elite 200 V2 2,073.6 × 0.9 × 0.85 ÷ (24 + 10) = 47 h on a 24 W mat, against 57 h from the testers' figures [D]. Do not mix the two methods in one table.
- **ChatGPT's saved answer leaves idle out.** It gives a 25 W mat 68 hours on a 2,000 Wh station (2026-11-08). With idle counted, the DELTA 3 Max gets about 31 and the S2000 about 59 [D].

## Every candidate, with its deciding figures

| Station | Usable Wh and tester | Idle, AC on, and tester | Switchover (maker) | Price and stock |
|---|---|---|---|---|
| Anker SOLIX S2000, 2,010 Wh | [91%, TSL](https://www.thesolarlab.com/review/anker-solix-s2000); [1,778-1,969, Techtest, 2026-10-04](https://techtest.org/anker-solix-s2000-test-kompakte-2000-wh-powerstation-mit-extrem-effizientem-usv-modus/) | 6 W, TSL (2 W with the inverter off); 2.5-2.8 W, Techtest | 10 ms (PSR dataset) | $749.99, ships Feb 23 (record, 12-30) |
| BLUETTI Elite 200 V2, 2,073.6 Wh | [1,910, StorageReview, 2025-04-25](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review); 94%, TSL | [9.5 W, TSL](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review), outputs not stated; about 10 W, BLUETTI manual p. 24 | 15 ms (manual p. 17) | $949; $901.55 with code; late January (record, 12-30) |
| Anker SOLIX C1000 Gen 2, 1,024 Wh | [86%, TSL](https://www.thesolarlab.com/review/anker-solix-c1000-gen-2); 890, GearLab (PSR); 907, The Technology Man (our page) | 13.8 W, TSL; 17 W, The Technology Man (our page) | 10 ms (guide p. 10) | $529.98 Amazon (12-28); $579.99 Anker, Feb 16 (record, 12-30) |
| EcoFlow DELTA 3 Max, 2,048 Wh | [79%, TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-max) | 27 W, TSL | 10 ms (PSR dataset); US manual gives none | $949, no pre-order note (record, 12-28); in stock (PSR, 12-28) |
| EcoFlow DELTA 3 Classic, 1,024 Wh | [83%, TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-classic) | 17 W, TSL | 10 ms (US manual) | $529; $510 at checkout through our link (record, 12-28); in stock (PSR, 12-28) |
| BLUETTI Pioneer Na, 900 Wh | [86%, TSL](https://www.thesolarlab.com/review/bluetti-pioneer-na) | 8.6 W, TSL | 20 ms (PSR dataset) | $699; $664.05 with code (record, 12-28); in stock (PSR, 12-28) |
| BLUETTI Elite 100 mini, 1,004.8 Wh | [860, Back2Gaming, 2026-11-09](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/); [97%, TSL](https://www.thesolarlab.com/review/bluetti-elite-100-mini) | 13.5 W, TSL | 10 ms (PSR dataset) | $399; $379.05 with code; Jan 19 (record, 12-28) |
| BLUETTI Elite 100 V2, 1,024 Wh | [890, GearLab, 2026-07-23](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/bluetti-elite-100-v2); [80%, TSL](https://www.thesolarlab.com/review/bluetti-elite-100-v2) | 16 W, TSL | 10 ms (V3.1 p. 17) | $549; $521.55 with code; Jan 20 (record, 12-28) |
| Jackery Explorer 1000 v2, 1,024 or 1,070 Wh | [910, GearLab, 2026-07-23](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/jackery-explorer-1000-v2), 1,070 Wh version | 18 W, Jackery's figure (PSR); PSR's results page also credits TSL | 20 ms (manual p. 4) | $559 at Jackery (PSR, 12-28) and Amazon (12-28), in stock |
| Pecron F1000LFP, 960 Wh | 80%, TSL, 1,004 Wh version (PSR) | 14 W, TSL (PSR) | 20 ms (PSR dataset) | [$329](https://www.pecron.com/products/pecron-f1000lfp-portable-power-station-1500w-960wh), available |
| BLUETTI Apex 200 + B300K, 5,324.8 Wh | [90%, TSL](https://www.thesolarlab.com/review/bluetti-apex-200), station alone | 12.8 W, TSL, station alone | 15 ms, Apex 200 (PSR dataset) | $2,549; $2,421.55 with code; early March (record, 12-28) |
| EcoFlow DELTA 2 Max, 2,048 Wh | 1,800, StorageReview (PSR) | [13.6 W, TSL](https://www.thesolarlab.com/review/ecoflow-delta-2-max-review) | 20 ms (manual p. 11) | Sold out at EcoFlow (PSR, 12-24) |
| BLUETTI AC180, 1,152 Wh | 950, GearLab (PSR); 1,030, StorageReview (PSR) | 15 W, BLUETTI manual p. 17 | 20 ms (manual) | Sold out (PSR, 12-28) |
| EcoFlow RIVER 2 Pro, 768 Wh | [600, GearLab, 2026-01-13](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-river-2-pro) | 20 W (PSR) | 30 ms (PSR dataset) | $389, ships late December (record, 12-28) |
| Dabbsson 600L, 768 Wh | 85%, TSL (PSR) | 14 W, TSL (PSR) | 15 ms (PSR dataset) | $332, in stock (PSR, 12-28) |
| EcoFlow RIVER 260 Gen4, 256 Wh | [79.6%, TSL](https://www.thesolarlab.com/review/ecoflow-river-260-gen4) | 5.3 W, TSL | 10 ms (PSR dataset) | $249, no pre-order note (record, 12-28) |
| BLUETTI Elite 30 V2, 288 Wh | [260, Zelpio, 2026-08-23](https://www.zelpio.com/blog/bluetti-elite-30-v2-review/); [231, The Technology Man, 2025-12-23](https://thetechnologyman.com/this-189-bluetti-elite-30-v2-power-station-is-better-than-i-expected/) | **Conflict:** 11 W, Zelpio; 19 W, The Technology Man | 10 ms (manual p. 17) | $299.99; $285 with code; early January (record, 12-30) |

## Not recommended, and why

- **Jackery Explorer 1000 v2.** It costs $29.02 more than the C1000 Gen 2, idles higher and needs its 25 W shutoff turned off. It works once that is done. Units now sold hold [1,024 Wh, not 1,070](https://powerstations.reviews/api/v1/latest.json).
- **EcoFlow DELTA 3 Max.** Its 27 W idle takes 53% of what the battery delivers on a 24 W mat [D: 27 ÷ 51]. It becomes reasonable when average load is well above 50 W and the shopper needs one box now.
- **EcoFlow DELTA 2 Max and BLUETTI AC180.** Both are sold out at the maker. Good advice for owners, not a purchase.
- **BLUETTI Elite 100 V2.** It costs $142.50 more than the Elite 100 mini with code and idles higher.
- **BLUETTI Pioneer Na.** It is $134.07 dearer than the C1000 Gen 2 for about two more hours on a 16 W mat. A search summary calls it discontinued; that was not checked.
- **Stations around 250 to 300 Wh** (RIVER 260 Gen4, Elite 30 V2, Jackery Explorer 300 v2). They cover an evening on a mat, not a day. ChatGPT showed the Explorer 300 v2 at $269; PSR has it at $299 (12-28).
- **Jackery Explorer 2000 v2**, $999, pre-order (PSR, 12-29). It idles at [17 W](https://powerstations.reviews/power-station-test-results) and costs $249 more than the S2000.
- **No idle or capacity test found, so no runtime is given:** BLUETTI Elite 200 mini ($806.55 with code, Jan 18), ALLPOWERS R2500 V2 ($629.10 with code), Growatt INFINITY 2000 PRO ($799), ALLWEI PPS2400 ($808.68 at checkout), all from records dated 12-28. The same goes for UDPOWER's [S1200, $399.99](https://udpwr.com/products/udpower-s1200-portable-power-station) and [S2400, $799.99](https://udpwr.com/products/udpower-s2400-portable-power-station), both available.
- **DC-only stations.** No maker's page with watts was found for a USB or 12 V reptile heater.

## Temperatures, only as the veterinary sources give them

| Species | Normal range, [LafeberVet](https://lafeber.com/vet/wp-content/uploads/Hosp-caging-Table-1-pdf-take-3.pdf) (file dated 2011) | Night low, LafeberVet | Preferred range, [Merck Veterinary Manual](https://www.merckvetmanual.com/multimedia/table/important-husbandry-requirements-for-selected-reptiles) [re-read] |
|---|---|---|---|
| Ball python | 80-85°F | 70-75°F | 77-86°F |
| Corn snake | 75-85°F | 65-72°F | 77-86°F |
| Boa constrictor | 80-90°F | 70-75°F | 82-88°F |
| Bearded dragon | 80-88°F | 60-70°F | 77-90°F |
| Leopard gecko | 70-80°F | low 70s°F | 77-86°F |
| Green iguana | 80-88°F | 70-75°F | 84-91°F |
| Veiled chameleon | 70-85°F | 60-65°F | not listed |

**The sources differ, most clearly on the leopard gecko.** LafeberVet's table is a reference for housing hospitalised animals. Its night lows are ordinary overnight figures, not survival limits. Print the numbers with the source named and send the reader to their own veterinarian for what their animal needs.

**No veterinary source gives a safe number of hours without heat.** PetNovaWorld and AnimalStart print hour figures without support, so the page should not repeat them. Whether a mat alone is enough heat is also a question for the vet, not for the runtime table.

**One dated account shows how fast a building cools.** Susan Donoghue, VMD, lost power at about 1 a.m. on 1994-02-11. About 15 hours in, indoor temperatures "were dropping below 55 F" ([Reptile & Amphibian Magazine, 1995](https://anapsid.org/winteremergency.html)) [re-read]. It is one building in one storm.

## Corrections to the current page

1. **Replace the lead.** It opens with the DELTA 2 Max, which is sold out at EcoFlow and whose Amazon listing now opens another model.
2. **Add the Anker S2000.** It is missing, and it has the lowest idle draw of the stations near 2 kWh.
3. **Add the shutoff table** with watts, hours and mat wattages.
4. **Fill the DELTA 2 Max switchover cell.** It says "No named test found"; the manual states 20 ms. Label it a maker's figure.
5. **Elite 30 V2:** 19 W is one tester's reading and another measured 11 W. Say about 5 to 7 hours on a 24 W mat, not "about 5".
6. **C1000 Gen 2:** add TSL's 13.8 W beside The Technology Man's 17 W. The 24 W mat result becomes about 22 to 23 hours.
7. **Jackery Explorer 1000 v2:** note the 1,024 Wh version, add the $559 price and the 25 W rule.
8. **DELTA 3 Max:** the $949 is dated 12-18; the newer record is 12-28.
9. **Elite 200 V2:** the row has no price. Add $901.55 with code and the late January ship date.
10. **Emitter column:** add a 70% case beside the 50% one.

## Re-read or source before publishing

**Could change a pick**
- **C1000 Gen 2 on Amazon:** the price and stock were read on 12-28. Re-read on the day of publishing.
- **C1000 Gen 2 plug rule:** the text comes from a third-party copy of Anker's guide. Anker's own [C2000 Gen 2 manual, page 8](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf), has the same sentence.
- **S2000:** Anker's page does not define "inactive" in watts. Check the manual for a low-load rule.
- **Pecron F1000LFP and Elite 100 mini:** auto-off behaviour not read. Either could become the value pick.
- **DELTA 3 Max price:** a sibling note has $899 (12-30) against $949 in the record (12-28).

**Quotes and figures that came through a page-reading tool**
- Zoo Med and Exo Terra mat watts; the EcoFlow DELTA 3 family's manual wording; Anker's 15 W display note and S2000 shutdown page.
- Spyder Robotics' "stuck ON" passage; Merck's table; Donoghue's article; the ball-pythons.net posts; every rival page.
- Techtest, StorageReview, GearLab, Zelpio, Back2Gaming and The Technology Man figures, plus TSL's Pioneer Na, Elite 100 mini, Elite 100 V2, DELTA 2 Max and RIVER 260 Gen4. TSL's S2000, C1000 Gen 2, Elite 200 V2, DELTA 3 Max, DELTA 3 Classic and Apex 200 figures were re-read in the page text for this report.

**Known only at second hand**
- Figures marked PSR, including the S2000's 10 ms and several stock states.
- The Jackery manual is a US dealer's copy with an Australian contact address. PSR's note on Jackery's US product page gives the same rule.

**Could not be sourced; leave out**
- Factory ECO watts and hours for the Elite 200 V2 and Elite 30 V2, and the DELTA 3 family's default hours. Search summaries gave 5 W and 2 hours for EcoFlow and 10 W and 1 hour for the Elite 30 V2; neither page was read.
- Any independent efficiency test at 10 to 50 W, any measured watts or duty cycle for a real enclosure, and any documented run of an emitter or heat lamp on a station.
- Petco's outage articles and Jackery's FAQ, which refused automated reads.
- BLUETTI's own blog post on reptiles in an outage, which was found but not opened. A search summary says it advises turning AC-ECO off, so do not claim nobody says so.

## Conclusion

The usual advice, "buy at least 1,000 Wh", answers the wrong question for a heat mat. A mat is one of the few loads small enough for a station to treat as nothing and for the station's own electronics to rival. That makes a $529.98 station that senses the plug a safer buy than a dearer one that senses watts, and it makes the shutoff setting the first thing to check on a station the reader already owns.

The heater choice then moves the hours more than the brand does. On the S2000, swapping a 16 W mat for a 100 W emitter at 70% duty cuts 83 hours to 24 [D]. The page should therefore ask for the heater's wattage before it names a station.
