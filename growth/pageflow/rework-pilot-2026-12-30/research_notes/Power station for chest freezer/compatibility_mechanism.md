# Compatibility and mechanism: will the station keep a chest freezer going for 3 days, and does solar help (angles C and D)

All sources read 2026-12-30 unless stated. US models only.
How each was read: **[text]** = I extracted the manual's PDF text and read the passage myself; **[fetch]** = read through a page-reading tool that returns quotes, so re-check the wording before printing it as a verbatim quote.
"Derived" lines are my arithmetic, not a maker's figure.

Short manual names used below:
- Jackery 5000 Plus manual (JAK-UM-V1.0) — https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf
- Apex 200 manual (V1.0, US) — https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf
- Elite 300 manual (US EN-FR) — https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf
- Apex 300 manual (V1.0, US) — https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf
- FridgePower manual (V2.0) — https://s4.bluettipower.com/bluetti_lgf/cms/2026/07/cbbeca58-7ce6-49f7-80a4-4f0f503fca6e.pdf
- F3800 Plus manual — https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf
- C2000 Gen 2 manual — https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf
- DELTA Pro 3 manual (US) — https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US
- TITAN 5000 Classic manual (US, printed 11/4/26) — https://satellitephonestore.com/uploads/documentation/7639/EcoFlow%20TITAN%205000%20Classic_User%20Manual.pdf
- DELTA Pro manual (original model) — https://www.webstaurantstore.com/documents/pdf/brochure/delta_pro_user_manual_en_.pdf

## Which stations ship with an AC eco/auto-off mode on, at what threshold and timer, and what do the manuals say about refrigerators and freezers?

### Takeaway
The makers split three ways. Jackery's Explorer 5000 Plus and BLUETTI's Apex 300 ship with a low-watt AC cut-off switched ON; BLUETTI's Apex 200, Elite 300 and FridgePower ship with it OFF; EcoFlow has an idle timeout that its own manuals say a refrigerator can trigger, and says to set it to "never". Anker's F3800 Plus and C2000 Gen 2 watch for a plug, not for watts, so a plugged-in freezer should not trip them.

### Cited Findings

**Table (angles C and D)**

| Station | AC auto-off as shipped | Threshold and timer | Maker's fridge wording | Source |
|---|---|---|---|---|
| Jackery Explorer 5000 Plus | ON | AC load ≤25 W, all outputs off after 12 h | None found in the extracted text | Jackery 5000 Plus manual, p. 9 [text] |
| BLUETTI Apex 300 | ON | Default 10 W AC, 4 h | Disable ECO for "small devices under 60W or critical appliances such as lights and refrigerators" | Apex 300 manual, §5.4 [text] |
| BLUETTI Apex 200 | OFF | If turned on: 10–40 W, 1–4 h, set in app | Disable ECO for "critical appliances such as lights and refrigerators" | Apex 200 manual, §5.4 [text] |
| BLUETTI Elite 300 | OFF | If turned on: 10–40 W, 1–4 h, set in app | Same sentence | Elite 300 manual, §5.4 [text] |
| BLUETTI FridgePower | OFF | If turned on: 10–40 W, 1–4 h, set in app | Same sentence | FridgePower manual, §6.4 [text] |
| EcoFlow DELTA Pro 3 | Has an idle AC timeout | Manual says only "a certain period" | A refrigerator may trigger it; set AC timeout to never | DELTA Pro 3 manual [fetch] |
| EcoFlow TITAN 5000 Classic | Has an idle AC timeout | "a certain duration" / "a certain period" | Same warning | TITAN 5000 Classic manual, safety item 15 [text] |
| EcoFlow DELTA 3 Ultra | Has an idle AC timeout | "a certain period" | Same warning | [DELTA 3 Ultra manual, CA edition](https://manuals.ecoflow.com/ca/product/delta-3-ultra?lang=en_US) [fetch] |
| EcoFlow DELTA 3 Ultra Plus | Has an idle AC timeout | Not quoted in what I read | Same warning | [DELTA 3 Ultra Plus manual, CA edition](https://manuals.ecoflow.com/ca/product/delta-3-ultra-plus?lang=en_US) [fetch] |
| EcoFlow DELTA Pro (original) | ON | AC off after 12 h without any load | Set AC output to "Always on" for a refrigerator holding medicine or valuables | DELTA Pro manual, p. 4 and safety item 19 [text] |
| Anker SOLIX F3800 Plus | Plug sensing, ON | AC button off after 15 min if no AC plug is detected | None found | F3800 Plus manual, p. 6 [text] |
| Anker SOLIX C2000 Gen 2 | Plug sensing, ON | Off if no plug detected for more than 15 min; can be disabled in Settings | None found | C2000 Gen 2 manual, p. 8 [text] |

- (C) Jackery's words: "the product turns the Energy Saving Mode on by default"; at or under the listed load "the device will automatically turn off all outputs after 12 hours". Listed AC value: ≤25 W — [Jackery 5000 Plus manual, p. 9](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf) [text]
- (C) To switch it off on the Jackery: "Long press the AC Button and Main Power Button until the Energy Saving Mode icon disappears" — [same manual, p. 9](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf) [text]
- (C) Apex 300: "AC-ECO and DC-ECO modes are enabled by default. The Apex 300 shuts off the AC or DC output after a period of low (default 4 hours with 10W for AC, 5W for DC) or no load." The ECO button on the unit turns it on or off — [Apex 300 manual, §5.4](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf) [text]
- (C) Apex 200: "AC-ECO and DC-ECO modes are disabled by default" — [Apex 200 manual, §5.4](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf) [text]
- (C) Elite 300 trap: pressing the AC power button is also listed as the way to "turn on/off AC-ECO and DC-ECO modes together", so check the ECO state in the app after setup — [Elite 300 manual, p. 16](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) [text]
- (D) EcoFlow's mechanism in its own words: "The AC output port of the power station will automatically turn off if the port is idle for a certain period. When the power station is connected to intermittent loads like refrigerators or air conditioners, this feature may be triggered." It then says to "set the power station's AC timeout interval to never in the EcoFlow app" — [TITAN 5000 Classic manual, safety item 15](https://satellitephonestore.com/uploads/documentation/7639/EcoFlow%20TITAN%205000%20Classic_User%20Manual.pdf) [text]; the same warning in the [DELTA Pro 3 US manual](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US) [fetch]
- (C) F3800 Plus: the whole unit also powers off after 12 h, but only "if the output buttons are turned off and no power loads are detected" — [F3800 Plus manual, p. 6](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf) [text]

**What happens if the battery runs flat and solar brings it back (angle D)**
- Apex 200 and Elite 300 save the AC on/off state at shutdown. Without grid power, it is restored "only after the battery reaches 5% and at least 30 minutes have passed since the unit turned off". So on solar alone the freezer can restart by itself — [Apex 200 manual, §5.8](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf); [Elite 300 manual, §9](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) [text]
- FridgePower has the same recovery feature, but the manual says "Enable this feature in the app" — [FridgePower manual, p. 15](https://s4.bluettipower.com/bluetti_lgf/cms/2026/07/cbbeca58-7ce6-49f7-80a4-4f0f503fca6e.pdf) [text]
- C2000 Gen 2: with Output Port Memory on, AC comes back once the battery reaches the lower charge limit plus 10% — [C2000 Gen 2 manual, p. 13](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf) [text]

**Duty cycle against idle draw (angle D)**
- Ken Jorgustin (Modern Survival Blog, 2026-01-30) measured running watts on his own chest freezers: Danby 7 cu ft 80 W, GE 10.6 cu ft 125 W, GE 15.7 cu ft 125 W, with the compressor on "about 38% of the time in my house" — [Modern Survival Blog](https://modernsurvivalblog.com/survival-kitchen/chest-freezer-power-outage) [fetch]
- ENERGY STAR: a certified chest freezer uses about 215 kWh (a year, alongside a $30-a-year cost) — [ENERGY STAR freezers](https://www.energystar.gov/products/freezers) [fetch]
- The Solar Lab measured the Apex 200's idle consumption at 12.8 W (page undated, © 2026) — [The Solar Lab](https://www.thesolarlab.com/review/bluetti-apex-200) [fetch]

### Inferences
- Derived: 80 W × 38% × 24 h = 0.73 kWh/day; 125 W × 38% × 24 h = 1.14 kWh/day. These bracket the 1 kWh/day our page assumes.
- Derived: 215 kWh ÷ 8,760 h = 24.5 W average. A certified chest freezer's average draw is about the same as Jackery's 25 W cut-off. This compares an average with a live threshold, so it shows how small the load is, not that the station will trip.
- The inverter's idle draw runs all 72 hours, while the compressor runs roughly 4 hours in 10. That is why a station with a high idle draw can spend more on itself than on the freezer.
- Do not overstate the auto-off risk. The timers need 4 or 12 unbroken hours under the threshold, and a freezer cycling at about 38% will normally restart well inside that. The likelier cases are a very cold garage, a convertible freezer set to refrigerator mode, or a low-watt variable-speed compressor. No source I read measured a chest freezer tripping any of these stations. Safe wording: the maker says to turn it off for a refrigerator, and it takes one setting.
- ECO is unavailable on BLUETTI units during AC charging, so a test at home on wall power will not reveal the problem; test on battery.

### Gaps
- EcoFlow's default timeout in hours for the DELTA Pro 3, DELTA 3 Ultra and TITAN 5000 Classic: their manuals give no number. The 12 h figure is the original DELTA Pro only.
- Nature's Generator L6000: no manual text found, so no auto-off, standby or idle statement. Its own site was not read, under the wave rule.
- Original Anker F3800: the support page would not connect. The figures above are for the F3800 Plus.
- TITAN 5000, TITAN 5000 Plus, DELTA 3 Max, Anker S2000 and S5000, Growatt HELIOS 3600: not opened, or the page timed out.

## Start surge of chest-freezer compressors against each station's surge rating

### Takeaway
Surge is not what decides between the 2,400 W and larger stations: the highest start figure found (about 1,860 W, a household refrigerator) is below every continuous rating here except the 1,800 W FridgePower, whose 3,600 W surge covers it. The useful warning is that BLUETTI's big "Power Lifting" numbers are for pure resistive loads only and must not be read as compressor surge.

### Cited Findings

**What a freezer needs at start (angles D and E)**
- GE Appliances: its upright and chest freezers have "approximately a 5 amp draw" at 115 V, and draw "approximately 2x the running amp draw" at start; the exact amps are on the rating plate — [GE Appliances support](https://products.geappliances.com/appliance/gea-support-search-content?contentId=19461) [fetch]
- BLUETTI's Elite 300 FAQ: "Some devices with motors or compressors may consume 2–4 times their rated power during startup, which could easily overload the Elite 300" — [Elite 300 manual, p. 22](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) [text]
- One freezer measured on a plot: inrush below 5 A for about 0.3 s, but it is a 1970s unit; a 1986 frost-free refrigerator on the same page peaked at about 13 A for half a second — [nooutage.com](https://www.nooutage.com/start.htm) [fetch]
- Household refrigerator, oscilloscope and current clamp, posted by AndrewW on 2024-12-08: 22 A peak for about 263 ms, which he converts to about 15.5 A RMS or 1,860 W, against 1.5 A running — [Victron Community](https://community.victronenergy.com/t/victron-inverter-size-for-low-running-amperage-but-high-inrush/14638) [fetch]
- Small refrigerator, forum poster Gdetrailer, 2013-07-20: about 9 A at 120 V at start against 0.9 A running — [Good Sam forum](https://community.goodsam.com/discussions/technicalissues/startup-inrush-of-2-7-cu-ft-refrigerator/604218) [fetch]
- Weak source, do not lead with it: a blog shows an "example data plate" for the Midea MFC07M2AWW 7 cu ft chest freezer with 1.5 A running and 8.3 A locked rotor, with no document behind it — [Eco Living Journey](https://eco-living-journey-v2.pages.dev/blog/what-is-lra-on-a-freezer/) [fetch]
- Frigidaire requires the freezer on its "own dedicated 115 Volt, 60 Hz., 15 Amp, AC only electrical outlet" and says "Do not use an extension cord or adapter plug" — [Frigidaire chest freezer manual A31283301, Dec 2025](https://frigidaire.bynder.com/m/6b3fbfcbdcdc0011/original/A31283301en-US-pdf.pdf) [text]

**What the stations give (angles A and C)**

| Station | Continuous AC at 120 V | Surge a compressor can use | Source |
|---|---|---|---|
| Jackery Explorer 5000 Plus | 3,600 W per outlet pair | 7,200 W per pair; 14,400 W total | Jackery 5000 Plus manual, p. 4–5 [text] |
| EcoFlow DELTA Pro 3 | 4,000 W | 8,000 W | DELTA Pro 3 manual [fetch] |
| EcoFlow DELTA 3 Ultra / Ultra Plus | 3,600 W | 7,200 W | [Ultra](https://manuals.ecoflow.com/ca/product/delta-3-ultra?lang=en_US), [Ultra Plus](https://manuals.ecoflow.com/ca/product/delta-3-ultra-plus?lang=en_US) manuals, US output line [fetch] |
| Anker SOLIX F3800 Plus | 2,400 W per 5-20R group | Stated as 80 A locked-rotor amps, not watts | F3800 Plus manual, p. 6, 15 [text] |
| BLUETTI FridgePower | 1,800 W | 3,600 W | FridgePower manual, §12 [text] |
| BLUETTI Apex 200 | 3,200 W | 3,360–3,840 W for 2 min; 3,840–4,800 W for 10 s; 4,800 W and up for 0.5 s | [Charged Reviews](https://chargedreviews.com/power-stations/bluetti-apex-200-us) and [DIY Solar Forum](https://diysolarforum.com/equipment/bluetti-apex-200-us/) listings [fetch] |
| BLUETTI Elite 300 | 2,400 W | No motor surge figure in the extracted manual text | Elite 300 manual [text] |

- (A) Power Lifting is not surge. Apex 200, 5,400 W: "This mode is only for pure resistive loads rated 3,200 W–5,400 W ... its actual output power is still 3,200 W" — [Apex 200 manual, §5.3](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf) [text]. Elite 300, 4,800 W: "only for pure resistive loads", actual output still 2,400 W — [Elite 300 manual, §5.3](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) [text]. Apex 300, 7,680 W: same limit — [Apex 300 manual, §5.3](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf) [text]
- (A) EcoFlow X-Boost works "by adjusting the voltage" and "does not support devices with voltage protection" — [DELTA 3 Ultra manual](https://manuals.ecoflow.com/ca/product/delta-3-ultra?lang=en_US) [fetch]
- (E) The Solar Lab says the Apex 200 "easily exceeded its advertised 3,600W surge" in its test — [The Solar Lab](https://www.thesolarlab.com/review/bluetti-apex-200) [fetch]. That 3,600 W does not match the tiers in the table; I did not resolve the difference.

### Inferences
- Derived from GE's rule: 5 A × 2 × 115 V = 1,150 W at start.
- Derived from the weak Midea plate: 8.3 A × 120 V = 996 W.
- The F3800 Plus's 80 A rating is about ten times that 8.3 A plate.
- For a freezer-only plan, inverter size above about 2,400 W buys nothing for the start; battery size and idle draw decide the three days. This agrees with ChatGPT's saved answer that very high inverter wattage is not needed.

### Gaps
- No primary nameplate photo or tech sheet with locked-rotor amps for a current US chest freezer. Two Embraco compressor datasheet links returned 404, and searches of Frigidaire, GE, Midea and Danby documents gave none.
- No named lab measurement of a current chest freezer's inrush. The best measurements are refrigerators, or a 1970s freezer.
- L6000 surge: a search result attributed 12,000 W peak to the maker's help page, which I did not open.

## Solar input: limits, connectors, charging while running the freezer, and panel pairings

### Takeaway
Yes, solar can refill the battery while the freezer runs, but two limits decide how much. Below about 30 V, BLUETTI and Anker inputs cap current at 8.2 A (roughly 230–246 W however many panels are attached), and no station here with a published charging range accepts a charge below 32°F, which matters in an unheated garage in a winter outage.

### Cited Findings

**Input limits (angle C)**

| Station | Solar input limits | Source |
|---|---|---|
| BLUETTI Apex 200, XT60 port | 12–60 V, 25 A, 1,000 W; only 8.2 A at 12–30 V unless High Current is on (then 8.2 A only at 12–16 V) | Apex 200 manual, p. 13 [text] |
| BLUETTI Apex 200, MC4 port | 60–280 V, 16 A, 2,000 W; panels in series, with an overcurrent device (OCPD) on the cable | Apex 200 manual, p. 13–14 [text] |
| BLUETTI Elite 300 | XT60, 12–60 V, 22 A, 1,200 W | Elite 300 manual, p. 13, 21 [text] |
| BLUETTI Apex 300 | 12–60 V, 20 A, 1,200 W; 8.2 A at 12–30 V in the normal setting | Apex 300 manual, p. 13 [text] |
| BLUETTI FridgePower | 12–60 V, 20 A, 1,000 W | FridgePower manual, p. 15 [text] |
| EcoFlow DELTA Pro 3, High-PV | 30–150 V, 15 A, 1,600 W; Solar to XT60 cable | DELTA Pro 3 manual [fetch] |
| EcoFlow DELTA Pro 3, Low-PV | 11–60 V, 20 A, 1,000 W; Solar to XT60i cable | DELTA Pro 3 manual [fetch] |
| EcoFlow DELTA 3 Ultra | 11–60 V, 18 A, 800 W | [CA manual](https://manuals.ecoflow.com/ca/product/delta-3-ultra?lang=en_US) [fetch] |
| EcoFlow DELTA 3 Ultra Plus | 11–60 V, 18 A, 800 W per port, 1,600 W total | [CA manual](https://manuals.ecoflow.com/ca/product/delta-3-ultra-plus?lang=en_US) [fetch] |
| EcoFlow TITAN 5000 Classic | 30–250 V, 16 A, 3,200 W; Solar to HP500 cable | TITAN 5000 Classic manual, p. 13, 22 [text] |
| Anker SOLIX F3800 Plus | Two inputs, each 11–165 V, 17 A, 1,600 W; over 165 V "will damage the product" | F3800 Plus manual, p. 4, 14 [text] |
| Anker SOLIX C2000 Gen 2 | XT60i, 11–28 V at 8.2 A, 28–60 V at 17 A, 800 W | C2000 Gen 2 manual, p. 15–16 [text] |
| Jackery Explorer 5000 Plus, Low-PV | Two DC 8 mm ports, 16–60 V, 10.5 A each, 1,200 W together | Jackery 5000 Plus manual, p. 4 [text] |
| Jackery Explorer 5000 Plus, High-PV | MC4, 135–450 V, 15 A; a separate High-PV switch must be on | Jackery 5000 Plus manual, p. 4, 14 [text] |
| Nature's Generator L6000 | Two inputs, each 12–60 V, 25 A, 1,200 W | [pv magazine, 2025-08-13](http://www.pv-magazine.com/2025/08/13/natures-generator-releases-6-8-kw-3-8-kwh-compact-home-backup-battery/) [fetch] |

**Panel pairings (angle C)**
- Jackery: each low-PV port takes "one 500W or three 200W solar panels" directly; more needs a separately sold connector. If both input types are used together, the panels must be the same type and number — [Jackery 5000 Plus manual, p. 13](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf) [text]
- Jackery SolarSaga 500 X: 48.5 V open circuit, 12.0 A at peak power, 500 W; it reaches the station through the DC8020 end of its charging cable — [SolarSaga 500 X manual](https://www.mrsolar.com/content/pdf/jackery/Jackery_SolarSaga_500_X.pdf) [text]
- BLUETTI PV350: 46.5 V open circuit, 9.2 A at peak power, 350 W. Its guide predates the Apex 200 and Elite 300 and does not list them — [PV350 guide](https://cdn.shopify.com/s/files/1/0331/8464/5253/files/BLUETTI_PV350_8d274419-8e11-4a93-af22-00962907d883-EN.pdf) [text]
- Elite 300: third-party panels are allowed at 12–60 V open circuit with MC4 connectors; "Avoid mixing different types" — [Elite 300 manual, p. 22](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) [text]
- C2000 Gen 2: several panels must be in parallel, at 60 V or less; the panels and the solar cable are sold separately — [C2000 Gen 2 manual, p. 7, 15](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf) [text]
- F3800 Plus: two solar charging cables are in the box; wiring panels in parallel needs Anker's separately sold connector — [F3800 Plus manual, p. 1, 5](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf) [text]

**Charging while powering the freezer (angle D)**
- Elite 300, in the maker's words: "Can it charge and discharge at the same time? Yes, the Elite 300 supports pass-through charging." — [Elite 300 manual, p. 22](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) [text]
- DELTA Pro 3: the manual describes recharging and discharging "simultaneously", in the passage about bypass mode (wall power) — [DELTA Pro 3 manual](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US) [fetch]
- FridgePower: connecting solar powers the unit on, "activates its outputs, and starts charging automatically". Its default charge limit is 90%, so raise it to 100% in the app before a storm — [FridgePower manual, p. 15](https://s4.bluettipower.com/bluetti_lgf/cms/2026/07/cbbeca58-7ce6-49f7-80a4-4f0f503fca6e.pdf) [text]
- Apex 200 tips: under 5% charge, recharge promptly; at 0%, power off and charge at least 30 minutes before restarting — [Apex 200 manual, p. 2](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf) [text]

**Temperature limits (angle D)**

| Station | Charging | Discharging | Source |
|---|---|---|---|
| Jackery 5000 Plus | 32–113°F | 5–113°F; output falls to 3,600 W at 5–14°F | Jackery 5000 Plus manual, p. 4, 12 [text] |
| EcoFlow DELTA Pro 3, DELTA 3 Ultra, Ultra Plus, TITAN 5000 Classic | 32–113°F | 14–113°F | Manuals above |
| BLUETTI Elite 300, FridgePower | 32–104°F | -4–104°F | Manuals above [text] |
| BLUETTI Apex 200 | 32–104°F | -4–104°F | [DIY Solar Forum listing](https://diysolarforum.com/equipment/bluetti-apex-200-us/) [fetch] |
| Anker F3800 Plus, C2000 Gen 2 | 32–104°F | -4–104°F | Manuals above [text] |

- F3800 Plus charging also slows when cold: AC plus solar is capped at 760 W with cells at 0–10°C and 2,000 W at 10–15°C, against 3,300 W when warm — [F3800 Plus manual, p. 3](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf) [text]

### Inferences
- Derived, the low-voltage trap: 30 V × 8.2 A = 246 W (Apex 200 XT60 and Apex 300, normal setting); 28 V × 8.2 A = 230 W (C2000 Gen 2). Several "12 V" panels in parallel hit that ceiling.
- Derived, Apex 200 with PV350 panels: one panel is 46.5 V, under the MC4 port's 60 V floor, so it belongs on XT60. Two in series are 93 V and fit MC4. On XT60 they must be parallel: two draw 18.4 A, inside 25 A.
- Derived, Elite 300 with PV350 panels: parallel only, because two in series would be 93 V against a 60 V limit. Two draw 18.4 A of the 22 A allowed; three would be 27.6 A.
- Derived, Jackery High-PV with SolarSaga 500 X: 135 ÷ 48.5 = 2.8, so three in series at minimum. One or two panels must use the Low-PV ports.
- Cold raises a panel's voltage (Jackery gives -0.26% per °C for the 500 X), so leave margin under the maximum on winter mornings.
- Cold garage: the battery can still run the freezer below 32°F, but it cannot take solar until it warms. Keeping the station indoors solves this, but Frigidaire says no extension cord for the freezer. The two instructions pull against each other, and the page should say so.

### Gaps
- An explicit "solar in while AC out" sentence for the Apex 200, Jackery 5000 Plus, F3800 Plus, C2000 Gen 2, TITAN 5000 Classic and L6000. Only the Elite 300 says it outright.
- EcoFlow 400 W panel electrical figures: the spec-sheet download was cut off and the retailer page returned 429. Search excerpts gave about 48 V open circuit, unopened.
- Current bundles sold on EcoFlow's, BLUETTI's and Anker's own stores: not read, under the wave rule.
- L6000 solar connector, charging temperature and minimum start voltage.

## How long a closed freezer holds without power (the baseline)

### Takeaway
Federal guidance is about 48 hours for a full, closed freezer and 24 hours half full, so a 72-hour outage outlasts it by a day or two. One current Frigidaire chest-freezer manual claims "at least 120 hours", which would cover the outage with no power station; another Frigidaire model says 36.

### Cited Findings
- (D) FDA: a full freezer "will keep the temperature for approximately 48 hours", 24 hours if half full (content current as of 2024-03-05) — [FDA](https://www.fda.gov/food/buy-store-serve-safe-food/food-and-water-safety-during-power-outages-and-floods) [fetch]
- (D) CDC: "48 hours in a full freezer, 24 hours in a half-full freezer" with doors closed (2025-11-24) — [CDC](https://www.cdc.gov/food-safety/foods/keep-food-safe-after-emergency.html) [fetch]
- (D) FDA on refreezing: "If the food still contains ice crystals or is 40° F or below, it is safe to refreeze or cook"; "You can't rely on appearance or odor" — [FDA](https://www.fda.gov/food/buy-store-serve-safe-food/food-and-water-safety-during-power-outages-and-floods) [fetch]
- (D) FDA on dry ice: "Fifty pounds of dry ice should keep an 18 cubic foot, fully stocked freezer cold for two days" — [FDA](https://www.fda.gov/food/buy-store-serve-safe-food/food-and-water-safety-during-power-outages-and-floods) [fetch]
- (C) Frigidaire manual A31283301 (December 2025): "keep the lid closed to ensure frozen foods stay frozen for at least 120 hours"; after that, 7 to 8 lb of dry ice every 24 hours. The PDF does not print which models it covers — [Frigidaire](https://frigidaire.bynder.com/m/6b3fbfcbdcdc0011/original/A31283301en-US-pdf.pdf) [text]
- (C) Frigidaire FFCS0762AW (manual A30932701, September 2025): same sentence, "at least 36 hours" — [FFCS0762AW manual](https://csr.thebrick.com/cdn/shop/files/FFCS0762AW-User-Manual-EN-FR.pdf) [text]

### Inferences
- Check the "Power failure" page of the freezer's own manual before buying anything: the maker's figure differs more than threefold inside one brand.
- Derived: 72 h minus 48 h = 24 h that a full, unopened freezer needs covered on the federal figure; 48 h if half full. A small station can be enough if the lid stays shut. This is my reading, not agency advice, and the food must still be 40°F or below or hold ice crystals.
- A cheap freezer thermometer settles it: FDA's test is 40°F or below when power returns.

### Gaps
- USDA's own wording: fsis.usda.gov and foodsafety.gov both returned 403 and were not retried. FDA and CDC give the same hours.
- Which Frigidaire models the 120-hour manual covers. Name the document number, not a model.

## Which of these the cited rival pages do not state

### Takeaway
Neither rival page I opened mentions auto-off modes, idle draw, compressor start, pass-through or food-hold time. The strongest unstated fact is the comparison across makers of who ships the AC cut-off on and who ships it off. EcoFlow's own refrigerator warning is not new to ChatGPT's results, because the DELTA Pro 3 manual is among them.

### Cited Findings
- Solar Waypoint's F3800 vs DELTA Pro 3 vs 5000 Plus page states solar voltage ranges and maximum currents. It does not mention idle draw, eco or auto-off modes, freezer start surge, locked-rotor amps, pass-through, food-safety hours or charging temperature — [Solar Waypoint](https://www.solarwaypoint.com/compare-power-stations/anker-solix-f3800-vs-ecoflow-delta-pro-3-vs-jackery-explorer-5000-plus/) [fetch]
- WattNerds' DELTA Pro 3 page (updated 2026-09-29) gives 8,000 W surge, 11–150 V solar, 2,600 W solar and about 55 hours on a full-size refrigerator. It does not mention idle draw, AC timeout, pass-through, solar amps or a freezer — [WattNerds](https://wattnerds.com/power-stations/ecoflow-delta-pro-3/) [fetch]
- The EcoFlow DELTA Pro 3 manual, which appears several times in ChatGPT's result list, does state the refrigerator timeout warning — [DELTA Pro 3 manual](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US) [fetch]
- Outside the result list, a chest-freezer buying guide (updated 2026-10-06) covers locked-rotor amps and surge but not auto-off, idle draw or solar while running. It lists BLUETTI's resistive-only 3,900 W beside other makers' surge ratings, labelled as resistive — [Eco Living Journey](https://ecoliving-journey.com/blog/best-solar-generator-chest-freezer-2026/) [fetch]
- ChatGPT's saved 2026-11-07 answer (in the brief) says to check start surge but does not mention auto-off, idle draw, low-voltage solar limits, charging below 32°F or the 48-hour baseline.

### Inferences
- Ranked by usefulness to the answer: (1) the auto-off defaults table with each maker's fridge sentence; (2) Frigidaire's 36 h against 120 h beside the federal 48 h; (3) no solar charging below 32°F; (4) the 8.2 A low-voltage cap; (5) Power Lifting is resistive-only.
- Our current page's table does not state any of these five.

### Gaps
- The cited EcoFlow and Anker product pages were not opened, because the wave rule keeps us off those stores. Whether they mention any of this is unchecked.

## Unsourced

### Takeaway
What was looked for and could not be read, so nobody spends time on it again without a new route.

### Cited Findings
- None. This section lists only misses.

### Inferences
- None.

### Gaps
- Refused, not retried: fsis.usda.gov (403), foodsafety.gov (403), forum.solar-electric.com (403), offgridstores.com (429), store.solarcellzusa.com (429). survivalistboards.com redirects automated readers to a paid gateway, which I did not follow.
- Did not answer or dropped the connection: pdf.lowes.com F3800 file, service.anker.com, service.ankersolix.com, manuals.ecoflow.com pages for the TITAN 5000 Classic (US) and DELTA 3 Max, electrek.co, menafn.com, frigidaire.com, ajmadison.com.
- Opened but the article body was cut off: three Jackery blog and FAQ pages.
- Not found: a named test of any of these stations running a chest freezer for 72 hours; a measured case of an eco mode cutting off a freezer; compressor cycle length in minutes for a named chest freezer.
