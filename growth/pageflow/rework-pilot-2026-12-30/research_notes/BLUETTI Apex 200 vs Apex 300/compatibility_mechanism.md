# Compatibility and mechanism: BLUETTI Apex 200 vs Apex 300 for home backup (angles C and D)

All sources read 2026-12-31 (US models). Manual page numbers are the printed English pages. Method: the BLUETTI manuals are over the web reader's size limit, so their text was extracted directly from the maker's PDFs; quotes are BLUETTI's words. Diagrams were not viewed, only their text labels. Figures marked "arithmetic" are mine.

**Strongest findings for the page, in order**
1. **C/D. Two Apex 200s give 6,000 W and so do three.** The third station adds battery, not power. None of the three rival comparison pages read says this. Three Apex 300s give 11,520 W.
2. **C. An Apex 200 can plug into an Apex 300's system as an extra battery (one unit only).** BLUETTI documents this; one launch article says BLUETTI does not. None of the three rival comparison pages read mentions it.
3. **D. Switching a single Apex 300 to 240 V halves what any one 120 V leg can carry: 1,920 W, and its TT-30 drops from 30 A to 16 A.** One rival (BackupPowerHub) has the 1,920 W pair limit; none of the three has the TT-30 drop.
4. **C. BLUETTI's whole-home panel (AT1) manual names the Apex 300 and never the Apex 200**, and allows only one storage model per AT1. None of the three rivals read mentions AT1.

Rival pages read for the comparison: [BLUETTI blog, 2026-11-05](https://www.bluettipower.com/blogs/buying-guide/apex-200-vs-apex-300), [BackupPowerHub, updated 2026-11-14](https://backuppowerhub.com/compare/bluetti-apex-200-vs-apex-300/), [BestEcoSolar, 2026-11-18](https://bestecosolar.com/bluetti-apex-200-vs-apex-300-the-ultimate-2026-comparison/). The other pages ChatGPT cited are BLUETTI store product pages, which this wave's rules say not to read, so "no rival states it" covers these three only.

## 120 V versus 120/240 V: what does each model output alone and in parallel, and what accessory is needed?

### Takeaway
The Apex 300 makes 120/240 V from one unit. The Apex 200 is 120 V only, and pairing does not change that. With Hub A1, two or three Apex 200s are both rated at 6,000 W, while two or three Apex 300s give 7,680 W or 11,520 W.

### Cited Findings

**One unit (C)**

| | Apex 200 | Apex 300, selector at 120 V | Apex 300, selector at 240 V |
|---|---|---|---|
| Total AC output | 3,200 W; 3,600 W with an expansion battery | 3,840 W | 3,840 W |
| 120 V household outlets | 3 × NEMA 5-20R, 20 A each | 4 × NEMA 5-20R, 20 A each | 16 A each, "Every Two Ports: 1920W Max." |
| TT-30R | 3,200 W (3,600 W with expansion) | 120 V, 30 A, 3,600 W | 120 V, **16 A** |
| 14-50R on battery | none listed | 120 V, 32 A | 120/240 V, **16 A** |
| 14-50R in bypass (grid present) | none listed | 120 V, 50 A | 120/240 V, 50 A |

- Apex 200 column: spec table, pp. 28-29. — [Apex 200 User Manual V1.0](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- Apex 300 columns: spec table, p. 27. — [Apex 300 User Manual V3.1, US](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- "TT-30 can only output 16A Max. when the AC output voltage is switched to 240V" (p. 16). — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- Changing between 120 V and 240 V cuts off the AC output (p. 12). — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- In 240 V mode the four front outlets stay live at 120 V, so one unit feeds both voltages together. — [StorageReview](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- Every AC output in the Apex 200 spec table is listed at 120 V (p. 28). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)

**Two or three units through Hub A1 (C)**

| Units on Hub A1 | Apex 200 output | Apex 300 output |
|---|---|---|
| 2 | "up to 6,000 W" | "up to 7,680W" |
| 3 | "up to 6,000 W" | "up to 11,520W" |

- Apex 200 rows: "Two-Unit Setup: Supports up to 6,000 W ... and 66,560 Wh" (p. 25); "Three-Unit Setup: Supports up to 6,000 W ... and 99,840 Wh" (p. 26). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- Apex 300 rows: 7,680 W and 38,707.2 Wh with 12 B300K; 11,520 W and 58,060.8 Wh with 18 B300K (p. 23). — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- The Apex 300's voltage switch "is unavailable in parallel mode, where the output is set to 240V by default" (p. 12). — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- Hub A1 spec: 50 A max; input power "6 kW (120 V)/12 kW (240 V)" (p. 13). — [Hub A1 User Manual V1.2](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/40edaf24-4679-452a-8cc6-f66841660f76.pdf)
- "linking two Apex 200s doesn't get you 240V either" (Blair Witkowski). — [Tech Writer EDC](https://techwriteredc.com/bluetti-apex-200-review/)
- Parallel Apex 200s: "6,000W and 99.84kWh (120V only)" (TJ Donegan, 2026-11-05). — [Reviewed](https://www.reviewed.com/tech/content/bluetti-apex-200-power-station-review)

**Joining the two models (C)**
- "The connected Apex 200 or Apex 300 unit functions as an expansion battery and adds capacity through the expansion battery port" (p. 25). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- Limits: "Only one additional Apex 200 or Apex 300 unit can be connected, with up to 5 battery packs in total." BLUETTI lists Apex 200 + Apex 300 at 7,440 W and 5,324.8 Wh, or 19,148.8 Wh with five B300K (p. 25). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- The outputs stay separate: "the inverter outputs don't combine when you connect an Apex 200 and Apex 300"; state of charge averages out. — [The Solar Lab](https://www.thesolarlab.com/review/bluetti-apex-200)
- Conflict: Station Arena (updated 2026-11-04) says BLUETTI's documentation does not cover cabling an Apex 200 to an Apex 300. The manual above does. — [Station Arena](https://stationarena.com/new-releases/bluetti-apex-200)

### Inferences
- **(D) Why the Apex 200 stops at 6,000 W:** 120 V × 50 A = 6,000 W, which matches Hub A1's own 120 V rating. Three units could otherwise make 3 × 3,200 = 9,600 W. BLUETTI does not state this reason, so word it as "matches", not "because BLUETTI says".
- 7,440 W is 3,600 + 3,840, the two stations' separate outputs added together. It is not one 7,440 W supply.
- An Apex 200 owner who later needs 240 V can add an Apex 300 and still use the Apex 200's battery. The 240 V output is then the Apex 300's own 3,840 W.

### Gaps
- What Hub A1's L14-30R and 14-50R sockets carry when Apex 200s feed them is not stated in either manual. The Hub A1 manual on BLUETTI's support site (V1.2, © 2025) never names the Apex 200.
- No manual line says outright "two Apex 200s cannot make 240 V". The support is the 120 V-only spec table plus the two reviewers above.

## Which expansion batteries fit, how many per model, what are the mixing rules, and what happens to 240 V when one unit empties?

### Takeaway
Both take up to six packs, and both take B300K and B500K. BLUETTI advises against mixing models on either one. No BLUETTI document read says what happens to the output when one of several parallel units runs empty.

### Cited Findings

| (C) | Apex 200 | Apex 300 |
|---|---|---|
| Packs named in its own manual | B300 Pro, B300K, B500 Pro, B500K | B300K; also "compatible with both B300 and B300S" |
| Maximum per station | 6 packs, 33,280 Wh | 6 × B300K, 19,353.6 Wh |
| Mixing rule | "Mixing different battery models is not recommended" | B300 and B300S: "mixing them is not recommended" |
| Battery port limits | 55 A charge, 75 A discharge | 90 A |

- Apex 200 column: pp. 24 and 29. — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- Apex 300 column: pp. 22 and 27. — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- B500K on the Apex 300 is documented in the battery's manual, which shows up to six and uses the CA90 cable (pp. 7, 10). — [B500K User Manual V1.3](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/B500K_User_Manual_EN_c1854220-5d35-4d21-b363-3987b231837c.pdf?v=1762844377)
- The flyer gives a lower limit for one pack: "Up to 6 x B300K, 6 x B300S, 4 x B300". — [Apex 300 US flyer V1.0, retailer copy](https://ussolarsupplier.com/cdn/shop/files/APEX_Spec_1.pdf)
- One B300K is 2,764.8 Wh and 65.04 lb (p. 16). — [B300K User Manual V1.0](https://cdn.shopify.com/s/files/1/0550/5620/3836/files/B300K_User_Manual_US-AU_EN_CA90.pdf?v=1753413502)
- One B500K is 5,120 Wh and 99.21 lb (p. 15). — [B500K manual](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/B500K_User_Manual_EN_c1854220-5d35-4d21-b363-3987b231837c.pdf?v=1762844377)
- An expansion battery raises Apex 200 output from 3,200 W to 3,600 W (p. 28). The Apex 300 manual lists 3,840 W with no higher figure for added packs; packs raise only its combined AC + DC charging, from 3,840 W to 6,240 W (p. 27). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf), [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- After a full drain, each station restores its saved outlet settings at 5% charge if grid power is present. Without grid power it also needs at least 30 minutes since shutdown (Apex 200 p. 20, Apex 300 p. 26). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf), [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)

### Inferences
- Batteries do not decide this choice: both accept the two current packs, six each. Adding packs to either lengthens runtime but never adds 240 V to an Apex 200.
- (D) Each Apex 300 makes both legs itself (StorageReview: "two inverters, one per line"). So 240 V does not depend on a partner unit, unlike systems that pair two 120 V stations. This says nothing about how Hub A1 reacts when one unit empties.

### Gaps
- Behaviour when one parallel unit empties: not in the Apex 200, Apex 300 or Hub A1 manuals. A BLUETTI community thread on three units shutting off together turned up in search, but the forum now redirects to a page that would not load. Do not claim either outcome.
- "Mixing" between B300K and B500K on an Apex 300 is not addressed by name in its manual.

## Which home-integration accessories exist, and what does each manual say about them?

### Takeaway
BLUETTI's documented panel route is built around the Apex 300: Hub A1 to a sub-panel, or Hub A1 plus AT1 for whole-home backup. The Apex 200 is documented with Hub A1 for parallel output only. No BLUETTI document read shows an Apex 200 wired to a home panel.

### Cited Findings

| Accessory (C) | What it is | Apex 300 | Apex 200 |
|---|---|---|---|
| Hub A1 Parallel Box | Joins stations; has L14-30R (30 A) and 14-50R (50 A) outlets | 1 to 3 units | 2 or 3 units, per the Apex 200 manual |
| AT1 Smart Distribution Panel | 120/240 V panel with automatic grid switching | Named and wired, 1 to 3 units through Hub A1 | Not named |
| Hub D1 DC Power Hub | 700 W of 12/24 V and USB output | Named | Not named; the Apex 200 has USB and 12 V ports built in |

- **Hub A1, sub-panel wiring:** the main panel's TT-30 or 14-50 outlet feeds Hub A1, and Hub A1's 14-50R feeds the sub-panel's "SS2-50P port". It "can operate in backup UPS mode" (p. 11). — [Hub A1 manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/40edaf24-4679-452a-8cc6-f66841660f76.pdf)
- **Hub A1, 120 V feed:** it "supports a single-phase 120VAC input on the L1 connector. Any other connection will trigger a phase loss error" (p. 13). — [Hub A1 manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/40edaf24-4679-452a-8cc6-f66841660f76.pdf)
- **Hub A1, protection:** it "does not have a built-in GFCI", so one must be installed to local rules (p. 6); input wiring needs a breaker rated 50 A or higher (p. 12). — [Hub A1 manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/40edaf24-4679-452a-8cc6-f66841660f76.pdf)
- **AT1 ratings:** 120/240 V; grid and backup ports 160 A continuous (200 A max breaker); generator port 64 A continuous (80 A max breaker) (p. 52). — [AT1 User Manual V2.2](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/0a3ea0ff-7aac-487d-8ca7-f2005e7423a0.pdf)
- **AT1 compatibility:** storage named is "EnergyPro 13K, EnergyPro 6K, Apex 300" (p. 28), with diagrams for one, two and three Apex 300s through Hub A1 (pp. 46-48). — [AT1 manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/0a3ea0ff-7aac-487d-8ca7-f2005e7423a0.pdf)
- **AT1 exclusion:** "Only connect the ESS of the same model to a single AT1" (p. 32). ESS is BLUETTI's term for the storage unit. — [AT1 manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/0a3ea0ff-7aac-487d-8ca7-f2005e7423a0.pdf)
- **AT1 siting:** breakers are "provided and installed by a licensed electrician" (p. 15); do not install it "in occupied residential or living spaces" (p. 19), or within 500 m of the coast (p. 22). — [AT1 manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/0a3ea0ff-7aac-487d-8ca7-f2005e7423a0.pdf)
- **AT1 generator:** it can start a generator by itself when the battery falls below the set limit (p. 10). — [AT1 manual](https://s4.bluettipower.com/bluetti_lgf/support/2026/02/0a3ea0ff-7aac-487d-8ca7-f2005e7423a0.pdf)
- **Hub D1 compatibility:** "Apex 300 portable power station", "B300 and B300K expansion batteries" and "Future models with 48V/90A P090D ports" (p. 9). — [Hub D1 User Manual](https://cdn.shopify.com/s/files/1/0550/5620/3836/files/Hub_D1_User_Manual_EN-FR_2.pdf?v=1753413997)
- **The Apex 200's battery port** is listed as P090A (p. 29). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- **Transfer switch:** "A portable power station's outlets are not the same as an installed transfer switch." — [BLUETTI blog](https://www.bluettipower.com/blogs/buying-guide/apex-200-vs-apex-300)
- **Backfeed warning, Apex 200:** "This unit is for off-grid use only. Do not connect its AC outlets to the grid" (p. 2). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)

### Inferences
- Panel power with the grid on differs far more than battery output. The Apex 300's P050A input takes up to 12,000 W at 240 V or 6,000 W at 120 V, charging plus bypass. The Apex 200's takes 3,200 W, or 3,600 W with an expansion battery, at 120 V and 30 A (manual pp. 27 and 28).
- Hub A1 and AT1 manuals are © 2025 and the Apex 200 manual is © 2026. The missing Apex 200 may mean "not updated" as much as "not supported". Say "BLUETTI's AT1 manual names only the Apex 300 of the two", not "the Apex 200 cannot work with AT1".

### Gaps
- **Home Integration Kit (single, $699) and Home Backup Kit:** no Apex-specific manual found. BLUETTI's support page for "home-integration-kit" links a July 2021 Sub Panel manual (V2.1) that covers only the EP500, EP500 Pro and AC300. The "Compatible Models: Apex300" line on our current page comes from the store page, which this wave does not read. — [Sub Panel manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/ffd7693d-ca9d-4b7f-be0e-d9c231043d90.pdf)
- Our record lists a 2× Apex 200 + Hub A1 + Home Backup Kit bundle ($6,299, read 2026-12-28). No manual for that wiring was found, so its panel voltage is unsourced. Electrek's sponsored launch post tells buyers to "confirm the compatible transfer equipment, supported circuits, voltage, and output for the exact bundle". — [Electrek, sponsored, 2026-11-04](https://electrek.co/2026/11/04/bluetti-apex-200-backs-up-your-home-and-powers-your-rv/)
- AT1's current for Apex 300s appears to be 50 A continuous with a 62.5 A breaker (p. 30), but the table's columns did not extract cleanly. Check by eye before using.
- Neither station's manual gives instructions for a third-party inlet box or manual transfer switch.

## UPS switchover, generator input, EV-charger input: what works, and what does BLUETTI exclude?

### Takeaway
BLUETTI rates the Apex 200 at 15 ms or less. The Apex 300 takes 20 ms, except two outlets that reach 0 ms only in 240 V mode on the 15 A cord. Both manuals exclude data servers and workstations; the Apex 200's also excludes medical equipment.

### Cited Findings
- **(C) Apex 200:** switchover "≤ 15 ms" (p. 29). UPS modes are set in the app (pp. 17, 21). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- UPS mode is off by default on the Apex 200. — [BLUETTI blog](https://www.bluettipower.com/blogs/buying-guide/apex-200-vs-apex-300)
- **(C) Apex 300:** at 120 V, all outlets are 20 ms (p. 19). For 0 ms: "set the voltage to 240V and connect to the grid via the 15A AC input. Then, plug essential loads into the two left AC outlets" (p. 21). — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- **(D) Why only those two:** on a 120 V feed in 240 V mode, the unit generates the second line itself. The two left outlets ride on that line and switch with no gap; the two right outlets are fed from the wall through bypass. On a 240 V feed both inverters run in bypass and every outlet sees the delay. — [StorageReview](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- **Measured:** 16 ms utility-to-battery on an Apex 300 in 120 V mode, at about 100 W and again at about 700 W, with a Quarch power analyzer. StorageReview did not capture the 0 ms path. — [StorageReview](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- **Exclusion, both models:** "Not for devices like data servers or workstations that require high-performance UPS" (Apex 200 p. 23, Apex 300 p. 21). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf), [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- **Exclusion, Apex 200:** "not intended for applications requiring high levels of power reliability and safety", naming medical equipment (p. 7). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- **Generator, both:** pure sine wave with matching voltage and frequency, and enough output for the charging draw. BLUETTI recommends Grid Self-Adaption mode (Apex 200 p. 15, Apex 300 p. 14). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf), [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)
- **Small generator, Apex 200:** lower "Max. Grid Input Current" in the app if the generator cannot cover the charging draw (p. 15). Changing that setting needs a password from BLUETTI Support (p. 19), so get it before an outage. — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- **EV charging station as input:** the Apex 300 manual documents it with an optional cable (p. 15). The Apex 200 manual's charging section covers wall, solar, lead-acid battery, car and generator only (pp. 12-15). — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf), [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- **Charging inputs, Apex 200:** never use the 15 A input and the P050A port together (p. 12). — [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)
- **Charging inputs, Apex 300, conflict:** the manual says the standard cable and the 50 A cable "cannot be connected simultaneously" (p. 25). StorageReview says the 50 A cord can be connected alongside the standard one. Follow the manual. — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf), [StorageReview](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- **ECO mode:** on by default on the Apex 300, shutting AC off after 4 hours under 10 W (p. 18); off by default on the Apex 200 (p. 18). Both manuals say to disable it for refrigerators. — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf), [Apex 200 manual](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/5f5a4b06-226d-4493-8bb9-8fce43730a84.pdf)

### Inferences
- BLUETTI's blog lists the Apex 300 as "0ms UPS Response Time" with no condition. An Apex 300 feeding a panel through its 50 A port cannot use the 0 ms path, because that path needs the 15 A cord and two front outlets.

### Gaps
- No independent switchover measurement for the Apex 200. The reviews read repeat BLUETTI's 15 ms.
- Switchover through Hub A1 with Apex 200s: a search summary mentioned 20 ms, but no page opened states it. Do not use.
- AT1's transfer time is not in its specification table.

## Mechanism: why can a 120 V-only unit not feed a 240 V well pump, dryer or split-phase panel?

### Takeaway
(D) A 240 V load connects across two 120 V lines that are 180 degrees out of phase. The Apex 200 makes only 120 V, so there is no second line to connect to. The Apex 300 has one inverter per line, which is why one unit is enough, and also why each line gets only half its power.

### Cited Findings
- North American homes get "two 120 V AC lines that are 180 degrees out of phase with each other". Ovens, dryers and water heaters use 240 V circuits "connected between the two 120 V lines". — [Wikipedia, Split-phase electric power](https://en.wikipedia.org/wiki/Split-phase_electric_power)
- The Apex 300 has "two inverters, one per line", which make both 120 V legs and the 240 V between them. — [StorageReview](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- "The 3,840 W rating is best understood as two ~1,920 W 120V legs" and heavy single-circuit loads "must stay within one leg's limit unless you balance across both circuits" (2026-12-01). — [BLUETTI RV guide](https://www.bluettipower.com/blogs/buying-guide/building-ultimate-rv-power-system-apex-300)
- Real example: Franklin Electric's 1 hp two-wire well pump (10FRD1P4-2W230) is 230 V single-phase, tolerance -10% / +10%, 10.4 A at service factor. — [Franklin Electric](https://www.franklinwater.com/products/submersible-well-pumps/residential-duty-submersible-well-pumps/3200-series-4-inch-submersible-well-pumps/fps-3200-series-submersible-well-pump/fps-3200-2-wire-thermoplastic-sku-collection/96211020)
- Startup caution: motors and compressors "may start at 2-4 times their rated power, which could easily overload the Apex 300" (p. 29). — [Apex 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20%20Manual%20US%20EN-FR-1764555919287-cde9.pdf)

### Inferences
- That pump accepts 207 to 253 V (230 V ± 10%), so 120 V is far outside its range.
- Running load: 230 V × 10.4 A = 2,392 VA, inside one Apex 300's 3,840 W. At 2 to 4 times on startup it is 4,784 to 9,568 VA, above that rating. "Has 240 V" does not prove "starts this pump".
- **The trade-off neither the BLUETTI blog nor BestEcoSolar explains:** on battery, one Apex 200 can put 3,200 W on a single 120 V line. One Apex 300 in 240 V mode can put 1,920 W (120 V × 16 A) on each. For a panel with only 120 V circuits, the Apex 300 should stay at 120 V, where its full 3,840 W is available. For any 240 V circuit it must switch, and heavy 120 V circuits then need splitting between the two lines.
- Three parallel Apex 300s give 11,520 W, so 5,760 W per line if split evenly. BLUETTI does not print a per-line figure for the parallel setup.

### Gaps
- No standards-body or utility page on split-phase could be opened (All About Circuits refused with a 403; Leviton's PDF is gone). Wikipedia is the only source for the general principle.
- What the Apex 300 does when one line exceeds 1,920 W (shut down, or only that pair) is not documented in the manual. A forum thread on Apex 300 problems refused access.
- The pump's locked-rotor current is not on Franklin's product page, so the startup range above uses BLUETTI's general 2-4 times.

## Which of these do the cited rival pages NOT state?

### Takeaway
The third-unit ceiling, the Apex 200-to-Apex 300 battery link, the TT-30 drop and the AT1 gap are absent from all three comparison pages read. BackupPowerHub already covers the 1,920 W pair limit, the battery-mixing advice and the 0 ms conditions.

### Cited Findings

| Fact (angle) | BLUETTI blog | BackupPowerHub | BestEcoSolar |
|---|---|---|---|
| Two Apex 200s = three Apex 200s = 6,000 W (C/D) | No; gives 6,000 W for three units only | No; gives 6,000 W for up to three | No |
| Apex 200 links to one Apex 300 through the battery port (C) | No | No | No |
| TT-30 falls to 16 A in 240 V mode (C/D) | No | No | No |
| AT1 panel (C) | No | No | No |
| 16 A per outlet, 1,920 W per pair in 240 V mode (D) | No | **Yes** | No |
| Do not mix battery models (C) | No | **Yes** | No |
| 0 ms needs 240 V mode and the 15 A input (C/D) | No; lists 0 ms without conditions | **Yes** | Partly; omits the 15 A input |

- Page checks: [BLUETTI blog](https://www.bluettipower.com/blogs/buying-guide/apex-200-vs-apex-300), [BackupPowerHub](https://backuppowerhub.com/compare/bluetti-apex-200-vs-apex-300/), [BestEcoSolar](https://bestecosolar.com/bluetti-apex-200-vs-apex-300-the-ultimate-2026-comparison/)
- Station Arena, a launch article and not a comparison page, comes closest on the first row: "two or three" Apex 200s for up to 6,000 W. It does not point out that the third adds no output. — [Station Arena](https://stationarena.com/new-releases/bluetti-apex-200)

### Inferences
- Lead candidate: "Two Apex 200s are rated at 6,000 W, and so are three; a third adds battery, not power. Three Apex 300s reach 11,520 W." It is sourced to two BLUETTI manuals and changes what a buyer should plan to add.

### Gaps
- The checks were made by asking a reading tool about each fact, not by reading raw page text. Recheck the lead candidate before printing "no other page says this".
- BLUETTI's product pages, the other pages ChatGPT cited, were not read. Any of them may state these facts.

## Unsourced and refused (for the record)

### Takeaway
These were looked for and could not be sourced. None is used above as a fact.

### Cited Findings
- None.

### Inferences
- None.

### Gaps
- Refused with a 403 and not retried: manuals.plus (Hub A1), diysolarforum.com, allaboutcircuits.com.
- BLUETTI's community forum: old thread links redirect to a new forum that showed only a "Network unavailable" message.
- Not found: an Apex 200 wiring guide for a home panel, an Apex-specific Home Integration Kit manual, and any test of an Apex 200 or Apex 300 feeding a house panel.
