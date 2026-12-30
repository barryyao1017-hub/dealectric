# Compatibility and mechanism: what decides whether a power station keeps reptile heat on (angles C and D)

All sources read 2026-12-31 unless stated. US market.
How each was read: **[text]** = I extracted the PDF text (or looked at the page image) and read the passage myself. **[fetch]** = read through a page-reading tool that returns short quotes, so re-check the wording before printing it as a verbatim quote. "Derived" = my arithmetic, not a maker's figure. Page numbers are PDF pages.

Short names used below:
- Jackery 1000 v2 manual (JE-1000D; US dealer's copy with an Australian contact address): https://www.mrsolar.com/content/pdf/jackery/jackery-1000-v2.pdf
- Jackery 300 manual (model JE-300E, 291.84 Wh LiFePO4, 120 V, US phone number; titled "Explorer 300", **not** "300 v2"): https://m.media-amazon.com/images/I/B1t+xaqA8bL.pdf
- Elite 200 V2 manual V2.0 (120 V): https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf
- Elite 200 V2 manual V4.0 (EU edition, May 2026, used only as a cross-check): https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/05/Elite_200_V2_User_Manual_EU_EN-DE-NEW-1780129368905-8e7c.pdf
- Elite 200 V2 app manual V1.0: https://s4.bluettipower.com/bluetti_lgf/support/2025/05/996c1d0c-4ed7-4fbd-a24b-ccbbfd0b8c68.pdf
- Elite 100 V2 manual V2.1: https://s4.bluettipower.com/bluetti_lgf/support/2025/07/f530cba7-24cc-4d2f-a0d3-b3ce8ed81add.pdf
- Elite 100 V2 manual V3.1: https://s4.bluettipower.com/bluetti_lgf/support/2026/05/81a69e72-f8b6-41e9-a057-24a767ff28a5.pdf
- Elite 100 V2 manual V5.1: https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf
- Elite 30 V2 manual V1.0: https://s4.bluettipower.com/bluetti_lgf/support/2025/08/3310400e-57e7-4b62-b1fc-030bd780a06e.pdf
- AC180 manual: https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC180_User_Manual.pdf
- DELTA 2 Max manual: https://cdn.shopify.com/s/files/1/0922/0059/9919/files/EcoFlow_DELTA_2_Max_User_Manual.pdf
- C1000 Gen 2 guide (manuals.plus reformatted copy of Anker's guide): https://manuals.plus/anker-solix/c1000-gen-2-portable-power-station-manual.pdf
- C2000 Gen 2 manual: https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf

## Which stations ship with AC auto-off on, at what watt threshold and timer, and how is it turned off?

### Takeaway
**Best finding (D):** a Jackery Explorer 1000 v2 ships set to switch every output off after 12 hours at 25 W or less, and the largest Zoo Med heat mat is 24 W. A single mat never gets above that line, so on factory settings the manual's rule cuts the heat at hour 12, with battery left. BLUETTI's Elite 200 V2 and Elite 30 V2 also ship with auto-off on. Anker's C1000 Gen 2 and C2000 Gen 2 look for a plug, not for watts, so a small mat does not trip them.

### Cited Findings

**Table (angles C and D)**

| Station | Auto-off as shipped | Threshold and timer | How to stop it | Source |
|---|---|---|---|---|
| Jackery Explorer 1000 v2 | ON | AC ≤25 W, 12 h, turns off all outputs | Hold AC button + main power button until the Energy Saving icon disappears | Jackery 1000 v2 manual p. 4 [text] |
| Jackery Explorer 300 (JE-300E) | ON | AC ≤25 W, 6 h | Hold AC button + main power button 3 s | Jackery 300 manual p. 8, 10 [text] |
| BLUETTI Elite 200 V2 | ON | Manual gives no number. App manual recommends 20 W, 4 h | AC power button in settings, or the app | Elite 200 V2 manual V2.0 p. 16; app manual p. 17 [text] |
| BLUETTI Elite 30 V2 | ON (manual V1.0) | No number in the manual | AC power button in settings, or the app | Elite 30 V2 manual p. 16 [text] |
| BLUETTI Elite 100 V2 | **Depends on manual version**: ON in V2.1, OFF in V3.1 and V5.1 | V3.1 and V5.1: 10-40 W, 1-4 h, set in app | App | Elite 100 V2 manuals, p. 16 of each [text] |
| BLUETTI AC180 | Manual does not state the default | 15-30 W, 1, 2, 3 or 4 h | DC power button in Setting mode, or the app | AC180 manual p. 13, 19 [text] |
| EcoFlow DELTA 2 Max | ON | 12 h "without any load" | App: AC timeout to never | DELTA 2 Max manual p. 2, 5 [text] |
| EcoFlow DELTA 3 Max | ON | "a certain period", no number | App: AC timeout to "never" | [US manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US) [fetch] |
| EcoFlow DELTA 3, DELTA 3 Plus, DELTA 3 Classic, RIVER 3 | ON | "a certain period", no number | Same | [DELTA 3](https://manuals.ecoflow.com/us/product/delta-3?lang=en_US), [DELTA 3 Plus](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US), [DELTA 3 Classic](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US), [RIVER 3](https://manuals.ecoflow.com/us/product/river-3?lang=en_US) US manuals [fetch] |
| Anker SOLIX C1000 Gen 2 | ON, plug sensing | Off if no plug is detected for more than 15 min | Leave the thermostat plugged in | C1000 Gen 2 guide p. 9 [text of a third-party copy] |
| Anker SOLIX C2000 Gen 2 | ON, plug sensing | Same, 15 min; can be disabled in Settings | Leave the plug in, or disable | C2000 Gen 2 manual p. 8 [text] |

**The load side: heat mats sit under these thresholds (D)**
- Zoo Med ReptiTherm under-tank heaters: Mini RH-7 4 W, Small RH-4 8 W (10-20 gal), Medium RH-5 16 W (30-40 gal), Large RH-6 24 W — [Zoo Med](https://zoomed.com/?p=1491) [fetch]

**The makers' own words**
- (D) Jackery 1000 v2: Energy Saving Mode is on "by default. This occurs when no device is connected or the connected device is less than or equal to a certain value"; then "the device will automatically turn off all outputs after 12 hours." The table under it lists AC Output ≤25 W — [Jackery 1000 v2 manual, p. 4](https://www.mrsolar.com/content/pdf/jackery/jackery-1000-v2.pdf) [text]
- (D) Jackery 300 (JE-300E): "If no device is connected or the connected device's power consumption is below a certain threshold (AC output ≤ 25W ...) for 6 hours, the product will automatically turn off the outputs." With the mode disabled it "will not automatically turn off the AC or DC output" — [Jackery 300 manual, p. 10](https://m.media-amazon.com/images/I/B1t+xaqA8bL.pdf) [text]
- (C) Elite 200 V2: "AC-ECO and DC-ECO modes are enabled by default. The Elite 200 V2 shuts off the AC or DC output after a period of low or no load." Also: "Disable the ECO mode when connecting small devices under 60W or critical appliances such as lights and refrigerators." — [V2.0, p. 16](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf) [text]. The May 2026 EU edition (V4.0) still says enabled by default — [V4.0, p. 16](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/05/Elite_200_V2_User_Manual_EU_EN-DE-NEW-1780129368905-8e7c.pdf) [text]
- (D) What the timer measures, and that heat does not come back by itself: if output is "continuously less than the set power" for the set time, AC "will automatically shut down; when the AC power device is reconnected, the AC power switch needs to be turned on again." "It is recommended to set it to 4 hours, 20W." — [Elite 200 V2 app manual, p. 17](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/996c1d0c-4ed7-4fbd-a24b-ccbbfd0b8c68.pdf) [text]
- (C) Elite 30 V2: enabled by default; disable it for "small devices under 10W or critical appliances such as lights" — [p. 16](https://s4.bluettipower.com/bluetti_lgf/support/2025/08/3310400e-57e7-4b62-b1fc-030bd780a06e.pdf) [text]
- (C) Elite 100 V2 changed between manual versions. V2.1: "enabled by default" — [V2.1, p. 16](https://s4.bluettipower.com/bluetti_lgf/support/2025/07/f530cba7-24cc-4d2f-a0d3-b3ce8ed81add.pdf) [text]. V3.1 and V5.1: "disabled by default" — [V3.1, p. 16](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/81a69e72-f8b6-41e9-a057-24a767ff28a5.pdf), [V5.1, p. 16](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf) [text]
- (D) A test on wall power will not reveal the problem on BLUETTI units: "AC-ECO mode is not available when charging with AC power" — [Elite 200 V2 V2.0, p. 16](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf) [text]
- (D) EcoFlow DELTA 2 Max: "After 12 hours without any load for the AC output ports, the AC Power Button will shut down automatically" (p. 5). Intermittent loads "like refrigerators or air conditioners" may trigger the timeout; for critical uses "set the power station's AC timeout interval to never in the EcoFlow app" (p. 2) — [DELTA 2 Max manual](https://cdn.shopify.com/s/files/1/0922/0059/9919/files/EcoFlow_DELTA_2_Max_User_Manual.pdf) [text]
- (D) EcoFlow DELTA 3 and DELTA 3 Plus: an output that was "automatically turned off due to its standby time" is not restored — [DELTA 3](https://manuals.ecoflow.com/us/product/delta-3?lang=en_US), [DELTA 3 Plus](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US) [fetch]
- (C) Anker C2000 Gen 2: the AC ports "can intelligently identify whether a plug is inserted" and turn off "if no plug is detected for more than 15 minutes" — [p. 8](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf) [text]. Same sentence for the C1000 Gen 2 — [p. 9](https://manuals.plus/anker-solix/c1000-gen-2-portable-power-station-manual.pdf) [text]
- (C) Anker C1000 Gen 2 display quirk: the screen "will not display output power when the AC output is below 15W" — [Anker support](https://service.ankersolix.com/article-description/Why-is-the-output-power-not-being-displayed-on-Anker-SOLIX-C1000-Gen-2-s-LCD-screen) [fetch]

**Idle draw against the load (D, in the makers' own formulas)**
- BLUETTI counts the station's own draw in runtime: "Battery Capacity x DoD x η ÷ (Load + ... Self-consumption)". Self-consumption: Elite 200 V2 about 10 W, 90% DoD, over 85% efficient ([p. 24](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)); Elite 100 V2 about 10 W, 90% DoD, over 90% ([V3.1, p. 23](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/81a69e72-f8b6-41e9-a057-24a767ff28a5.pdf)); Elite 30 V2 about 9 W, 95% DoD, over 90% ([p. 22](https://s4.bluettipower.com/bluetti_lgf/support/2025/08/3310400e-57e7-4b62-b1fc-030bd780a06e.pdf)); AC180 about 15 W, 90% DoD, over 85% ([p. 17](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC180_User_Manual.pdf)) [text]

### Inferences
- Derived, mat against threshold: 4, 8, 16 and 24 W are all ≤25 W, so every single Zoo Med mat is inside Jackery's window even when it is on. At BLUETTI's recommended 20 W / 4 h, the 8 W and 16 W mats are always inside it; the 24 W mat goes over 20 W while it is on.
- Two loads together can clear the line: 24 W mat + 8 W mat = 32 W while both are on. A thermostat's own draw also adds a few watts.
- A 50-150 W emitter on an on/off thermostat is a lower risk, because each "on" period goes above the threshold and the timers need unbroken low load (BLUETTI's word is "continuously"). Neither Jackery nor EcoFlow says in words that the timer resets, so do not state that for them.
- A dimming thermostat is different: it lowers power instead of switching off, so a warm enclosure can hold an emitter at a steady low wattage. That could sit under the threshold for hours. No maker says this; it follows from the two manuals.
- EcoFlow's 12-hour rule is worded "without any load", not "low load". Do not say a plugged-in 8 W mat trips it. Safe wording: the maker says intermittent loads may trigger it and says to set "never".
- Derived with BLUETTI's own formula, idle draw can exceed the heater: an 8 W mat on the Elite 200 V2 runs 2,073.6 × 0.9 × 0.85 ÷ (8 + 10) = 88 h, not the 198 h you get by ignoring the station's 10 W. A 24 W mat: ÷ (24 + 10) = 47 h. AC180 with a 24 W mat: 1,152 × 0.9 × 0.85 ÷ (24 + 15) = 23 h. Elite 100 V2: 1,024 × 0.9 × 0.9 ÷ 34 = 24 h. Elite 30 V2: 288 × 0.95 × 0.9 ÷ 33 = 7.5 h. These use maker figures and a mat that never cycles; the page's current numbers use measured idle and delivered energy, so do not mix the two sets.
- Setup line for the page: turn the mode off, unplug the station from the wall, and leave it on battery past the timer (4, 6 or 12 hours) with the real thermostat attached. That is the only home test that shows the fault.

### Gaps
- No named person or lab was found who recorded a heat mat being cut off by one of these stations. The finding rests on the makers' rules plus the mats' wattage. Say "the manual says", not "it will".
- Factory watt and hour values for ECO on the Elite 200 V2 and Elite 30 V2: the manuals give none. A forum search excerpt gave 10 W / 1 h for the Elite 30 V2, but the thread now redirects and was not read, so do not use it.
- EcoFlow's default in hours for the DELTA 3 family. A 12-hour default for the DELTA 2 Max app setting also appears on [manualslib.tech](https://www.manualslib.tech/answers/1477573/prevent-ac-outlets-automatically-turning-off-delta-2-max.html), a third-party answer page.
- Which manual version ships in a US Elite 100 V2 box today. Safe wording: "check that the ECO icon is off".
- Whether JE-300E is the Explorer 300 v2 that ChatGPT showed. Capacity is close (291.84 Wh against 288 Wh) but no source I read ties the names together.

## What is each station's switchover time, and may it stay plugged in permanently?

### Takeaway
Every candidate with a stated figure switches in 10 to 20 ms, which a heater will not notice (my inference). The real risks are a setting that turns AC off, and the makers' advice to run one device at a time. No maker of a current candidate was found saying in plain words that it may stay plugged in forever.

### Cited Findings

| Station | Switchover (maker) | Maker's conditions | Source |
|---|---|---|---|
| BLUETTI Elite 200 V2 | 15 ms | Not for data servers or workstations | Manual V2.0 p. 17 [text] |
| BLUETTI Elite 100 V2 | 10 ms | Same | Manual V3.1 p. 17 [text] |
| BLUETTI Elite 30 V2 | 10 ms | Same | Manual p. 17 [text] |
| BLUETTI AC180 | ≤20 ms | Turn Grid Enhancement mode off, or switchover "takes longer" | Manual p. 11, 13 [text] |
| Anker SOLIX C1000 Gen 2 | 10 ms | None in the UPS section | Guide p. 10, 20 [text, third-party copy] |
| Anker SOLIX C2000 Gen 2 | within 10 ms | None in the UPS section | Manual p. 9 [text] |
| Jackery Explorer 1000 v2 | within 20 ms | One device only; test several times | Manual p. 4 [text] |
| EcoFlow DELTA 2 Max | within 20 ms | One device at a time; test first | Manual p. 11 [text] |
| EcoFlow DELTA 3, 3 Plus, 3 Classic | 10 ms | Needs more grid input than it delivers to the loads | US manuals linked above [fetch] |
| EcoFlow RIVER 3 | within 20 ms (within 10 ms on the "10 ms UPS" version) | One device under 300 W | [US manual](https://manuals.ecoflow.com/us/product/river-3?lang=en_US) [fetch] |
| EcoFlow DELTA 3 Max | Manual gives no number | Draw more from the grid than it delivers | [US manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US) [fetch] |

- (C) This fills a blank on our current page, which says "No named test found" for the DELTA 2 Max: "In case of a sudden blackout, the product can automatically switch to battery-powered supply mode within 20ms" — [DELTA 2 Max manual, p. 11](https://cdn.shopify.com/s/files/1/0922/0059/9919/files/EcoFlow_DELTA_2_Max_User_Manual.pdf) [text]. It is a maker's figure, not a test.
- (C) Pass-through: "Can it charge and discharge at the same time? Yes" for the Elite 200 V2 ([p. 24](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)), Elite 100 V2 ([V3.1, p. 23](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/81a69e72-f8b6-41e9-a057-24a767ff28a5.pdf)), and the Elite 30 V2 and AC180 manuals [text]
- (D) After a flat battery: the Elite 200 V2 remembers that AC was on and turns it back on when grid power returns and the battery is above 5%. BLUETTI's own example is a refrigerator — [p. 20](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf) [text]
- (D) The C1000 Gen 2 does this only with Output Port Memory switched on in the app, once the battery reaches the lower charge limit plus 10% — [guide, p. 14](https://manuals.plus/anker-solix/c1000-gen-2-portable-power-station-manual.pdf) [text]
- (C) Upkeep while it waits: BLUETTI says fully cycle the Elite 200 V2 every 6 months and the Elite 100 V2 every 3 months — manuals above [text]
- (C) Jackery 300 (JE-300E): "Do not leave the battery charging unattended for long periods" — [Jackery 300 manual, safety section](https://m.media-amazon.com/images/I/B1t+xaqA8bL.pdf) [text]. I found no UPS mention in its extracted text.
- EcoFlow on the original DELTA only: it is "possible to leave EcoFlow DELTA plugged in at all times", quoted by [itechguides, 2026-11-23](https://www.itechguides.com/portable-power-station-always-plugged-in-safe-use-rules-by-model/) [fetch]; I did not open EcoFlow's page. That article says it is not a rule for every station.

### Inferences
- A mat or ceramic emitter holds its heat for far longer than 20 ms, so switchover speed should not rank these stations for this question. No maker says this about heaters.
- "One device" on Jackery and EcoFlow means one thermostat feeding the heaters fits the wording better than several separate plugs.
- BLUETTI's Standard UPS mode and pass-through wording describe continuous use, but do not turn that into "BLUETTI says you can leave it plugged in forever".

### Gaps
- A maker's sentence allowing permanent connection for the DELTA 2 Max, DELTA 3 Max, Elite 200 V2, C1000 Gen 2 or Jackery 1000 v2.
- Elite 200 mini, Elite 100 mini, Elite 30 mini, Anker S2000, ALLPOWERS P1800, R2500 V2 and S2000 Pro, FOSSiBOT, GEYOTO, Growatt and ALLWEI: no manual with ECO and UPS text was read. Leave their auto-off cells out of any table.

## What do thermostat makers say about inverters and generators?

### Takeaway
Only Spyder Robotics (Herpstat) was found answering it directly: a proportional thermostat needs a true sine wave. On a modified sine wave its dimming part can stick **on**, which is an overheating risk, not a no-heat risk. Zoo Med, Exo Terra and Inkbird documents that I read say nothing about inverters.

### Cited Findings
- (D) Spyder Robotics: "Most proportional" thermostats "use a Triac to control the AC output"; "A modified sinewave typically will not work with the components that proportional thermostat use to dim power"; and "in my testing the triac typically will not turn off properly and stays stuck ON once its triggered." — [Spyder Robotics support](https://spyderrobotics.com/index.php?main_page=page&id=11&chapter=1) [fetch]
- (C) Same page: for a proportional thermostat "the backup system must produce a "True" or "Pure" sine wave". It says most computer UPS units and 12 V DC to 120 V AC inverters are modified sine wave; those "will work with relay based non-proportional thermostats". For generators it recommends only "pure sine wave inverter based generators that are compatible with sensitive electronics like laptops" — [Spyder Robotics support](https://spyderrobotics.com/index.php?main_page=page&id=11&chapter=1) [fetch]
- (C) Stations whose documents say pure sine wave: AC180 ("1800W pure sine wave inverter", [manual](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC180_User_Manual.pdf)), DELTA 2 Max ("Pure Sine Wave, 2,400W total", [manual p. 12](https://cdn.shopify.com/s/files/1/0922/0059/9919/files/EcoFlow_DELTA_2_Max_User_Manual.pdf)), Jackery 300 JE-300E ([manual](https://m.media-amazon.com/images/I/B1t+xaqA8bL.pdf)) [text]
- (C) Zoo Med ReptiTemp Dimming Thermostat RT-600P: "Use only with a 120 V, 60 Hz. grounded outlet"; 600 W maximum resistive load. After a power failure "the programmed settings will resume once power is restored", kept by a button cell battery. No inverter or generator statement — [Zoo Med instructions](https://zoomed.com/wp-content/uploads/RT-600P_Dimming-Thermostat_Instrct_24.pdf) [text]
- (C) Zoo Med does recommend backup power for a heated product: its ReptiBator incubator should be plugged into an "Uninterruptable Power Supply" to keep working in a power failure — [ReptiBator manual, manualsdir copy](https://www.manualsdir.com/manuals/409990/zoo-med-ri-10_reptibator.html) [fetch]
- (C) Exo Terra 600W Thermostat (PT2454, North America): on/off, dimming and pulse proportional modes, up to 600 W. Plugged in untouched it starts in **Dimming Mode, 86°F day and 77°F night**, clock at 12:00 AM. No inverter, generator or outage statement in the extracted text — [Exo Terra manual](https://exo-terra.com/wp-content/uploads/PT2454_Thermostat_NA.pdf) [text]
- (C) Exo Terra on modes: on/off turns equipment "completely on or off"; dimming "vary the intensity"; pulse "use pulses of power" — [Exo Terra](https://exo-terra.com/explore/academy/heating/on-off-dimming-or-pulse-proportional/) [fetch]
- (C) Inkbird ITC-308 and ITC-306T are on/off controllers with 10 A relays. ITC-308 input: 120 V AC, 60 Hz, 10 A / 1,200 W max. The ITC-306T keeps its timer chip alive more than 20 days without power. No inverter statement in the pages I read — [ITC-308](https://www.inkbird.com/cdn/shop/files/ITC-308_user_manual_english.pdf), [ITC-306T](https://www.inkbird.com/cdn/shop/files/ITC-306T_user_manual_english.pdf) [text, read from page images]

**Pairing by thermostat type (C)**

| Thermostat type | Examples | Pure sine wave station | Modified sine wave UPS or car inverter |
|---|---|---|---|
| Proportional (dimming or pulse) | Herpstat | Meets Spyder's stated condition | Spyder: typically will not work; can stick on |
| On/off relay | Inkbird ITC-308, ITC-306T | Works per Spyder's general statement on relay types | Spyder: relay types will work |

### Inferences
- Spyder's warning is about proportional thermostats in general. Applying it to Zoo Med's and Exo Terra's dimmers is reasonable but is Spyder's view, not theirs.
- A cheap computer UPS or car inverter is the worst choice with a dimming thermostat, because the fault is full heat with no control.
- For someone who wants the simplest backup, an on/off relay thermostat is the least fussy about power quality.
- Check the thermostat's settings after any gap in power. Zoo Med states that its settings come back; for Exo Terra I found no such statement.

### Gaps
- No thermostat maker was found naming a specific power station brand as tested or compatible.
- Herpstat's product manuals were not read; the statement comes from the maker's support page.
- Pure sine wave wording was not confirmed in the manual text of the Elite 200 V2, Elite 100 V2, Elite 30 V2, Jackery 1000 v2 or C2000 Gen 2. It is likely on their product pages, which the wave rule keeps us off. The brief's table states it for the DELTA 3 and Jackery 1000 v2.
- Vivarium Electronics, Habistat and Microclimate: no statement found.

## What temperatures are safe, and how long can common species tolerate a drop?

### Takeaway
Veterinary tables put night lows for common pets at about 60-75°F, so holding that range at night is a sourced target. No veterinary or society source gave a number of hours; anyone printing one is guessing.

### Cited Findings

| Species | Normal range (LafeberVet) | Night low (LafeberVet) | Preferred range (Merck) |
|---|---|---|---|
| Ball python | 80-85°F | 70-75°F | 77-86°F |
| Corn snake | 75-85°F | 65-72°F | 77-86°F |
| Boa constrictor | 80-90°F | 70-75°F | 82-88°F |
| Bearded dragon | 80-88°F | 60-70°F | 77-90°F |
| Leopard gecko | 70-80°F | low 70s°F | 77-86°F |
| Green iguana | 80-88°F | 70-75°F | 84-91°F |
| Veiled chameleon | 70-85°F | 60-65°F | not listed |
| Russian tortoise | 78-85°F | 60-75°F | not checked |

- (D) Table sources: [LafeberVet Table 1, file dated 2011](https://lafeber.com/vet/wp-content/uploads/Hosp-caging-Table-1-pdf-take-3.pdf) [text]; [Merck Veterinary Manual](https://www.merckvetmanual.com/multimedia/table/important-husbandry-requirements-for-selected-reptiles) [fetch]
- (D) Merck: at night "these temperatures should fall by 5°C" (9°F) — [Merck table](https://www.merckvetmanual.com/multimedia/table/important-husbandry-requirements-for-selected-reptiles) [fetch]
- (D) Merck pet-owner edition: "Reptiles become inactive at lower temperatures"; "Temperature extremes and fast changes of temperature should be avoided" — [Merck](https://merckvetmanual.com/all-other-pets/reptiles/providing-a-home-for-a-reptile) [fetch]
- (D) How fast a real reptile room cooled, by a veterinarian: Susan Donoghue, VMD, lost power about 1 a.m. on 1994-02-11. About 15 hours in, inside temperatures "were dropping below 55 F"; at 25 hours the reptile room "began to drop below 50 F". Animals moved out were "alive but had cold bodies and stiff limbs" — [Reptile & Amphibian Magazine, Jan/Feb 1995, hosted by Anapsid.org](https://anapsid.org/winteremergency.html) [fetch]
- (D) Harm seen after days, reported by a store specialist, not a vet: in Nashville's 2026 winter storm, Jeremy Britton of Aquatic Critters described breathing problems, with runny eyes and fluid in some bearded dragons, after three or four days in cold homes. Indoor temperatures had fallen to the 40s and 50s — [WPLN, 2026-02-26](https://wpln.org/post/pet-owners-with-reptiles-take-new-precautions-after-unique-power-outage-challenges/) [fetch]
- Weak, conflicting hour figures; do not print as fact:
  - PetNovaWorld (2026-10-14): 12 h for tropical species in a mild room, 6-8 h in a cold one — [PetNovaWorld](https://petnovaworld.com/reptile-power-outage-plan-how-to-keep-your-tank-warm-without-electricity/) [fetch]
  - AnimalStart: "even a few hours below 70°F can be fatal" for tropical species — [AnimalStart](https://www.animalstart.com/article/how-to-protect-your-reptiles-habitat-during-power-outages-using-smart-thermostats) [fetch]. This sits badly with LafeberVet, whose night low for a panther chameleon is 65-70°F.
- Pets.co.uk says plainly: "There is no reliable universal number of hours." — [Pets.co.uk, 2026-08-11](https://www.pets.co.uk/blog/reptile-vivarium-temperature-in-winter-heating-thermostats-and-power-cut-safety) [fetch]

### Inferences
- A useful goal is to hold the species' night low, not its basking temperature. That can mean running only the mat or emitter and leaving lamps off, which stretches the battery.
- The night low is a normal overnight figure, not a survival limit. Going under it for an evening is not shown to be harmful by any source here, and it is not shown to be safe either.
- Donoghue's record: that building was about 15 hours into the outage when it dropped below 55°F. It is one building in one winter storm, so use it as an example only.

### Gaps
- Hours tolerated per species from a veterinary or herpetological society source: searched, none found. AVMA and ARAV pages did not come up with any such figure.
- LafeberVet's table is a hospital-caging reference from about 2011 and disagrees with Merck on the leopard gecko (70-80°F against 77-86°F).
- New Jersey's state reptile disaster sheet was opened and gives no temperatures: https://www.nj.gov/agriculture/animalemergency/documents/reptileduring.pdf

## Which of these do the cited rival pages NOT state?

### Takeaway
None of the five pages from ChatGPT's result list that I could open mentions auto-off, a watt threshold or idle draw. One page outside that list, UDPWR's (2026-12-21), already gives the general eco-mode and sine-wave warnings. So the new fact must be the **named model, its watts and hours, set against real mat wattages**, not "turn off eco mode" by itself.

### Cited Findings

| Page | Auto-off / eco | Watt threshold by model | Idle draw | Sine wave | Switchover figure |
|---|---|---|---|---|---|
| [AnimalStart, smart thermostats](https://www.animalstart.com/article/how-to-protect-your-reptiles-habitat-during-power-outages-using-smart-thermostats) (ChatGPT cited) | no | no | no | Suggests a pure sine inverter, no reason tied to thermostat type | no |
| [Pets.co.uk](https://www.pets.co.uk/blog/reptile-vivarium-temperature-in-winter-heating-thermostats-and-power-cut-safety) (ChatGPT cited) | no | no | no | no | Only "verify ... automatic transfer behaviour" |
| [AnimalStart, controllers](https://www.animalstart.com/article/reptile-controllers-with-backup-power-options-for-power-outages/) | no | no | no | Recommends pure sine UPS units | Says a UPS has "zero transfer time" |
| [BreedClarity](https://breedclarity.com/en-gb/reptiles/guides/reptile-care-during-power-outage/) | no | no | no | no | no |
| [PetNovaWorld](https://petnovaworld.com/reptile-power-outage-plan-how-to-keep-your-tank-warm-without-electricity/) | no | no | no | no | no |
| [UDPWR](https://udpwr.com/blogs/portable-power-station-knowledge/reptile-tank-terrarium-power-outage-backup) (not in ChatGPT's saved results) | **Yes**: "Always disable ECO / auto-off mode during outage protection" | Only a general "below ~10W-20W" | Yes, in general terms | **Yes**, for dimming and proportional thermostats | Its own models only |
| [Exotic Feeders](https://exoticfeeders.com/blogs/guides/power-outage-reptile-plan) (not in the saved results) | no | no | no | no | no |

- All rows [fetch]. "No" means the page-reading tool found no mention.
- ChatGPT's three saved answers (in the brief) do not mention auto-off, thermostat type or sine wave. One mentions "additional standby consumption" without a figure.

### Inferences
- Ranked by what is new and useful: (1) Jackery's ≤25 W / 12 h rule against a 24 W largest Zoo Med mat; (2) the model-by-model table of who ships auto-off on, including the Elite 100 V2 manuals that disagree; (3) Anker's plug sensing, which makes watts irrelevant; (4) Spyder Robotics' stuck-on warning; (5) BLUETTI's own formula showing the station using more than an 8 W mat; (6) LafeberVet night lows as the target.
- Items 1, 2, 3 and 5 are on none of the seven pages above. Item 4 appears on UDPWR only as "erratic" behaviour, without the stuck-on point or a thermostat maker's name.
- The makers' manuals are public and some appeared in ChatGPT's results: the DELTA 2 Max manual states its own timeout. What no page read here does is join the manuals to heat mats.

### Gaps
- Both Petco pages: one refused (403), and the other was not tried because the site refuses automated reads.
- The two Furry Critter product pages were not opened.
- Our current page already tells shoppers to turn off ECO and auto-off, per its description in the brief. I did not open it, so I cannot say which thresholds it lists.

## Unsourced

### Takeaway
What was looked for and could not be read, so nobody repeats it without a new route.

### Cited Findings
- None. This section lists only misses.

### Inferences
- None.

### Gaps
- Refused (403), not retried: petco.com, faq.jackery.com (Explorer 1000 v2 basic information), rover.com, manualsfile.com (Elite 30 V2 manual V3.0), one manuals.plus page (C1000 FAQ), solartown.com (DELTA 2 app manual).
- Did not connect, timed out or redirected elsewhere: ball-pythons.net threads on proportional thermostats and generators, images.thdstatic.com (DELTA 3 Max PDF), Anker's C1000 Gen 2 PDF on media-amazon, community.bluettipower.com, pethealthnetwork.com, bangordailynews.com.
- Opened, but the article body was missing: Jackery's "How to Disable Jackery Auto Shut Down" and "Which Jackery Products Have UPS Mode"; Anker's original C1000 guide.
- Original Anker C1000 (not Gen 2): search excerpts describe an Anker FAQ rule of no plug plus under 15 W, off within 15 minutes, and no shut-off while a device is plugged in. The page itself was not read, so treat it as a lead only.
- Our brands' own stores were not read, per the wave rule.
