# Trolling motor with battery: compatibility (angle C) and mechanism (angle D)

Region: United States. All pages and manuals were opened on 2026-12-30 unless a line says "on file". "On file" means the fact comes from Dealectric's own product record (`src/products.py`), read on the date given, because this assignment may not read our brands' stores. Quotes from PDFs come from the extracted text (stray spaces removed). Quotes from web pages marked (WF) came through a page-reading tool, so re-check the wording before printing them inside quotation marks.

Source short names:
- **MK Riptide PD manual** = Minn Kota Riptide PowerDrive Owner's Manual, ©2023, hosted by Camping World: https://www.campingworld.com/on/demandware.static/-/Sites-CampingWorldAutobahn-Library/default/dw7d3d2627/manuals/Riptide_Powerdrive_Manual.pdf
- **MK Terrova QUEST manual** = Minn Kota Terrova QUEST Product Manual, ©2023, part 1 of 4, retailer-hosted copy: https://cdn.shopify.com/s/files/1/0191/7628/files/Terrova-QUEST-Product-Manual_1_4.pdf
- **MK Ultrex QUEST manual** = same host: https://cdn.shopify.com/s/files/1/0191/7628/files/Ultrex-QUEST-Product-Manual_1_4.pdf
- **MK wiring guide 2021** = Minn Kota "Battery & Wiring Installation", Rev. 1.19.2021, hosted by In-Depth Outdoors: https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf
- **MK service notes** = "Electricity Notes", 10 pages, undated, in what appears to be Minn Kota's service-provider library (the text says "the chart that we include in our manuals"): https://asplibrary.zendesk.com/hc/article_attachments/26103313439639
- **Garmin Force install** = Force Installation Instructions, February 2025: https://static.garmin.com/pumac/Force_Trolling_Motor_Install_Instructions_EN-US.pdf
- **Garmin Kraken manual** = Force Kraken Owner's Manual, November 2025: https://www8.garmin.com/manuals/webhelp/GUID-B3BCDA2E-E3B8-4864-840E-DA1DB2C5C670/EN-US/Force_Kraken_Trolling_Motor_OM_EN-US.pdf
- **Garmin Force Current manual** = Force Current Owner's Manual, July 2026: https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/Force_Current_OM_EN-US.pdf
- **Dakota manual** = Dakota Lithium user manual Ver 1.0, hosted by West Marine: https://www.westmarine.com/on/demandware.static/-/Sites-wm-master-catalog/default/dw61d7906a/images/legacy-pdf/Dakota_LithiumBatteries_User_Manual.pdf
- **Dakota chart** = Dakota Trolling Motor Lithium Battery Selection Guide: https://cdn.shopify.com/s/files/1/2407/4283/files/Trolling-Motor-Lithium-Battery-Selection-Guide-Dakota-Lithium-Batteries.pdf

## What do Minn Kota, MotorGuide, Garmin and Newport state about lithium batteries?

### Takeaway
**Best finding (C + D): lithium is allowed on many motors, but on a brushed motor you give up sustained full speed.** Minn Kota's manual puts the line at 85% speed. Newport puts it at 40 A, with full throttle under 5 minutes on its 55, 62 and 86 lb motors. Minn Kota's brushless QUEST and Garmin's Force manuals print no such speed limit. The reason is heat: lithium holds its voltage, so the motor never gets the cooling that a sagging lead-acid battery gives it.

### Cited Findings

**Minn Kota, brushed motors (C, D)**
- Permitted, with a speed limit: "Minn Kota trolling motors can run on Lithium Ion batteries. However, they are specifically designed to run on traditional lead acid batteries (flooded, AGM or GEL). Lithium Ion batteries maintain higher voltages for longer periods of time than lead acid. Therefore, running a Minn Kota trolling motor at speeds higher than 85% for a prolonged period could cause permanent damage to the motor." (p. 25) — [MK Riptide PD manual](https://www.campingworld.com/on/demandware.static/-/Sites-CampingWorldAutobahn-Library/default/dw7d3d2627/manuals/Riptide_Powerdrive_Manual.pdf)
- The physical reason: lithium batteries "start at a higher voltage and maintain that voltage to a deeper discharge level. When used to power a trolling motor that was designed to maximize its output when powered by Lead/Acid Batteries this will generate significantly more heat in the lower unit; to prevent damage to the lower unit you should limit the use of the motor to 85% speed." (p. 5) — [MK service notes](https://asplibrary.zendesk.com/hc/article_attachments/26103313439639)
- "The voltage a motor is rated at is the maximum voltage the lower unit is designed to operate at (running a 12 volt motor at 24 volts would result in a faster speed, but it would burn up very quickly...)" — [MK service notes](https://asplibrary.zendesk.com/hc/article_attachments/26103313439639)
- The older 2021 guide names lead-acid only: "A Minn Kota trolling motor will operate with any lead acid, deep cycle marine 12-volt battery/batteries." — [MK wiring guide 2021](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf)
- Warranty: the manual ties voided cover to wrong connections, not to lithium. Alternator chargers that join the trolling and cranking negatives "can damage connected electronics and the electrical system of your trolling motor, voiding your warranty." — [MK Riptide PD manual](https://www.campingworld.com/on/demandware.static/-/Sites-CampingWorldAutobahn-Library/default/dw7d3d2627/manuals/Riptide_Powerdrive_Manual.pdf)

**Minn Kota QUEST, brushless (C)**
- "QUEST series motors will operate with any deep cycle marine 12, 24 or 36-volt battery/batteries and have been optimized for use with LiFePO4 lithium-ion battery cells. Lithium-ion batteries maintain higher voltages for more extended periods than lead-acid batteries and will provide the best performance in powering the trolling motor." The battery section has no 85% limit. (p. 15) — [MK Terrova QUEST manual](https://cdn.shopify.com/s/files/1/0191/7628/files/Terrova-QUEST-Product-Manual_1_4.pdf); same statement in the [MK Ultrex QUEST manual](https://cdn.shopify.com/s/files/1/0191/7628/files/Ultrex-QUEST-Product-Manual_1_4.pdf)

**Newport (C, D). Newport's own pages disagree; the testing-based guide is the more useful one**
- Compatibility guide, from Newport's own AGM versus LiFePO4 testing: "we confidently support the use of lithium batteries across all our trolling motor models. However, special precautions should be taken for the 55lb, 62lb, and 86lb thrust motors, particularly under high current draw scenarios." — [Newport compatibility guide](https://newportvessels.com/blogs/blog/newport-12v-lithium-batteries-trolling-motor-compatibility-guide)
- "Operating under 40A is safe for all models. However, when exceeding 40A for prolonged periods, temperatures may reach levels that could impact performance and longevity." — [same guide](https://newportvessels.com/blogs/blog/newport-12v-lithium-batteries-trolling-motor-compatibility-guide)
- "The 55, 62, and 86lb thrust motors reach the critical temperature threshold only at full throttle. We strongly recommend limiting full-speed operation to short bursts of under 5 minutes to prevent overheating." — [same guide](https://newportvessels.com/blogs/blog/newport-12v-lithium-batteries-trolling-motor-compatibility-guide)
- Mechanism, as a maker's test result: "under constant load, lithium-powered motors exhibit a continuous increase in temperature over a day on the water, mostly when motors are operated within the top throttle range. In contrast, AGM-powered motors experience a gradual temperature drop due to voltage reduction over time." The page gives no temperatures in its text. — [same guide](https://newportvessels.com/blogs/blog/newport-12v-lithium-batteries-trolling-motor-compatibility-guide)
- Older page, still live, says the opposite: "Similar to all other trolling motor brands, we also advise against using lithium batteries with our products." It then allows a "12V" lithium battery "with an output rated less than 13.8V", and "24v" lithium batteries "with an output voltage below 25.6v". — [Newport lithium page](https://newportvessels.com/pages/lithium-batteries-with-trolling-motors)
- That page also says Newport's own 12 V lithium batteries "are safe to use with our trolling motors" and its 24 V one "is compatible with our 86lb thrust trolling motors or our NK180". — [Newport lithium page](https://newportvessels.com/pages/lithium-batteries-with-trolling-motors)
- March 6, 2023 article: "You can use a lithium battery with a battery management system or BMS with our motors." It advises against lithium without a BMS. (WF) — [Newport blog](https://newportvessels.com/blogs/trolling-motors/trolling-motors-with-lithium-batteries)
- FAQ: "Lead-Acid is preferred over Lithium." Two-year limited motor warranty; the FAQ names no lithium exclusion. — [Newport FAQ](https://newportvessels.com/blogs/faqs/trolling-motor-faqs)
- The motor's battery meter is "not for lithium battery system. You cannot trust the reading if the motor is powered by the lithium battery." — [Newport L Series manual](https://cdn.shopify.com/s/files/1/0520/3954/9089/files/owners-manual-L-series-electric-trolling-motor-newport-vessels.pdf)

**Garmin (C)**

| Motor | Battery bank | Input voltage range | Continuous amps | Breaker | Source |
|---|---|---|---|---|---|
| Force | 24 or 36 V | 20 to 45 V DC | 60 A | 60 A continuous, 42 V DC or greater; up to 90 A allowed in heat or on a shared circuit | [Force install](https://static.garmin.com/pumac/Force_Trolling_Motor_Install_Instructions_EN-US.pdf) |
| Force Kraken | Specs tabulated at 25.6 and 38.4 V | 20 to 45 V DC | 60 A | Same as Force | [Kraken manual](https://www8.garmin.com/manuals/webhelp/GUID-B3BCDA2E-E3B8-4864-840E-DA1DB2C5C670/EN-US/Force_Kraken_Trolling_Motor_OM_EN-US.pdf) |
| Force Current (kayak) | 12 or 24 V | 10 to 32 V DC | 40 A | 40 A continuous, 32 V DC or greater; up to 60 A allowed | [Force Current manual](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/Force_Current_OM_EN-US.pdf) |

- Force needs a "24 or 36 Vdc battery bank capable of supplying 60 A continuously." — [Force install](https://static.garmin.com/pumac/Force_Trolling_Motor_Install_Instructions_EN-US.pdf)
- Force Current: "Connecting the motor to other voltages may cause poor performance or product damage." — [Force Current manual](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/Force_Current_OM_EN-US.pdf)
- Force Current is set up for lithium from the factory: "By default, the battery level indicator is optimized for lithium iron phosphate batteries." — [Force Current manual](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/Force_Current_OM_EN-US.pdf)
- The Kraken is not: its indicators "are optimized for lead-acid batteries and may be inaccurate for other types of batteries such as lithium-ion." Its Battery Setup menu sets the battery type. — [Kraken manual](https://www8.garmin.com/manuals/webhelp/GUID-B3BCDA2E-E3B8-4864-840E-DA1DB2C5C670/EN-US/Force_Kraken_Trolling_Motor_OM_EN-US.pdf)
- Garmin software 3.10 "Changed the system voltage detection to better support lithium batteries", and 5.60 added an option to set battery chemistry. A used motor on old software should be updated first. (WF; no dates given per version) — [Garmin change history, product 010-02025-00](https://www8.garmin.com/support/ch.jsp?product=010-02025-00)

**MotorGuide (C)**
- The Xi5 manual says "Use 12-volt, deep cycle marine batteries." The battery page does not mention lithium. (WF) — [Xi5 manual, p. 16, ManualsDir](https://www.manualsdir.com/manuals/567898/motorguide-xi5.html?page=16)

**Built-in-battery motors, the other reading of the question (C)**
- ePropulsion eLite: integrated 378 Wh, 25.2 V lithium-ion pack. The page lists a "kLite/eLite Range Extension Kit for Third-Party Batteries (KL-AC01-00)" and an optional 12 V charger, with no kit specifications. (WF) — [ePropulsion eLite](https://www.epropulsion.com/products/electric-outboards/elite)
- Torqeedo Travel: 48 V nominal. The selector offers Travel Battery, Travel Battery XP or no battery, and the page says nothing about third-party batteries. A 12 V / 24 V cable charges it from the boat. (WF) — [Torqeedo Travel](https://www.torqeedo.com/us/products/outboards/travel/travel/M-1160-00.html)

### Inferences
- (D) One-sentence mechanism: a lead-acid battery protects a brushed motor by sagging, and a lithium battery does not, so the shopper has to provide the protection by easing off the throttle.
- (D) What easing off costs, using Garmin's own table as an illustration (a brushless motor; Garmin sets no 85% limit). Speed 17 of 20 is 85%. On 25.6 V the Kraken goes from 58.9 A and 90.0 lb to 37.5 A and 68.0 lb: 36% less current for 24% less thrust (1 − 37.5/58.9; 1 − 68/90). Do not present this as a Minn Kota figure.
- (C) Newport's older "below 25.6v" rule would exclude every 24 V LiFePO4 battery in our table, since all are 25.6 V nominal. The testing-based guide supports lithium on all models. The page should follow the guide, name the conflict in one line, and tell 86 lb owners to ask Newport.
- (C) A 36 V LiFePO4 pack must never go on a Force Current, whose limit is 32 V. A 48 V-class (51.2 V) pack is above the 45 V limit of the Force and Kraken.

### Gaps
- MotorGuide's current position could not be sourced. Its own site refused us (403). A search summary said its Tour Pro page and catalog list "Lithium-ion battery compatible", but nobody opened that page, so do not print it as read.
- No maker states a maximum voltage for Minn Kota motors in volts. The 85% limit is about speed.
- No maker page we opened says that using lithium voids the motor warranty, and none says that it does not.

## Which battery makers allow series wiring for 24/36 V, and how many? Which have a dedicated trolling-motor model?

### Takeaway
Many 12 V LiFePO4 batteries may be wired up to four in series, so three for 36 V is inside the limit. Single 36 V packs are the trap: Epoch forbids series wiring on both of its 36 V packs, and Redodo's manual warns that it can damage the BMS. Series wiring raises voltage only. It does not raise the amps.

### Cited Findings

**How the motor maker wires it (C)**
- 24 V: "Two 12-volt deep cycle batteries are required." 36 V: "Three 12-volt deep cycle batteries are required." "Improper wiring of 24/36/48-volt systems could cause battery explosion!" — [MK wiring guide 2021](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf)
- "Any damage caused by incorrect connections between battery systems will not be covered under warranty." — [MK Terrova QUEST manual](https://cdn.shopify.com/s/files/1/0191/7628/files/Terrova-QUEST-Product-Manual_1_4.pdf)

**What battery makers allow (C)**

| Battery | Series limit | Parallel limit | Trolling-motor model? | Source and date |
|---|---|---|---|---|
| Dakota Lithium 12 V | "Only a maximum of four 12V Dakota Lithium batteries should be wired in series (48V max)" | Matching batteries only | Yes, sold as trolling-motor batteries and sets | [Dakota manual](https://www.westmarine.com/on/demandware.static/-/Sites-wm-master-catalog/default/dw61d7906a/images/legacy-pdf/Dakota_LithiumBatteries_User_Manual.pdf) |
| Battle Born 12 V (standard) | "up to four batteries in series (48V maximum)" (WF) | — | — | [Battle Born](https://battlebornbatteries.com/batteries-in-series-vs-parallel) |
| Epoch 36 V 100Ah | "do not connect in series" (WF) | 4 | Yes | [Epoch](https://www.epochbatteries.com/products/36v-100ah-trolling-motor-battery) |
| Epoch 36 V 50Ah (Group 31) | "no series connections" (WF) | 4 | Yes | [Current Connected](https://www.currentconnected.com/product/epoch-36v-50ah-lithium-trolling-motor-battery-group-31) |
| Redodo 12V 50Ah Bluetooth | 4 | 4 | Yes, 30–70 lb | On file 2026-12-28, [Redodo](https://www.redodopower.com/products/12v-50ah-smart-bluetooth-lithium-battery?variant=41413734662234) |
| Redodo 12V 100Ah Group 24 Bluetooth | 4 | 4 | Rated for 30–70 lb | On file 2026-12-28, [Redodo](https://www.redodopower.com/products/12v-100ah-group-24-battery-with-bluetooth) |
| Redodo 24V 100Ah | 2 (4P2S) | 4 | Rated for 70–100 lb | On file 2026-12-28, [Redodo](https://www.redodopower.com/products/24v-100ah-lifepo4-battery?variant=41403266007130) |
| Redodo 36V 50Ah trolling | None: its manual warns series wiring can damage the BMS | 4, identical packs bought within one month | Yes | On file 2026-12-22, [Redodo manual copy](https://manuals.plus/redodo/ro-38-4v50ah-tm-trolling-motor-battery-manual) |
| LiTime 12V 100Ah Group 24 Bluetooth | 4 | 4 | Suits up to about 70 lb | On file 2026-12-28, [LiTime](https://www.litime.com/products/12v-100ah-group-24-smart-bluetooth?variant=44829355016412) |

- Match the batteries: "Never wire batteries with a different voltage or amp hour rating in series", and charge each one fully before joining them. — [Dakota manual](https://www.westmarine.com/on/demandware.static/-/Sites-wm-master-catalog/default/dw61d7906a/images/legacy-pdf/Dakota_LithiumBatteries_User_Manual.pdf)
- "if you wire two batteries in series it will increase the voltage but not the max continuous amp discharge or the capacity (Ah)." Two in parallel "will double the capacity (run time) and the max continuous amps." — [Dakota chart](https://cdn.shopify.com/s/files/1/2407/4283/files/Trolling-Motor-Lithium-Battery-Selection-Guide-Dakota-Lithium-Batteries.pdf)
- Dedicated trolling-motor models in our table (brief's table, 2026-12-28 to 12-30): Redodo 12V 50Ah Bluetooth, 12V 100Ah Trolling, 12V 120Ah Group 24, 24V 100Ah Group 31 and 36V 50Ah; LiTime 12V 50Ah TM, 12V 100Ah TM, 24V 50Ah TM, 24V 60Ah TM and 36V 50Ah; Timeusb 12V 50Ah and 24V 50Ah; WattCycle 12V 100Ah TM, 24V 50Ah and 24V 100Ah; Power Queen 24V 50Ah and 36V 50Ah. Each name links to its record in the brief.

### Inferences
- (C) Three 50 A batteries in series still deliver only 50 A. Three 12V 50Ah packs therefore make 36 V but still fall short of a 60 A motor.
- (C) For a 24 V motor drawing more than 50 A, choose a 100 A pack, or two 50 A packs in parallel. Adding batteries in series will not fix it.

### Gaps
- The series limits of the LiTime, Timeusb, WattCycle and Power Queen trolling-motor models are not in their records. They were not looked up, because this wave may not read those stores.
- RELiON's trolling FAQ refused us (403). Ionic and Norsk limits were not found on a maker's page.

## BMS continuous amps against each motor's maximum draw; breaker and wire; cold charging

### Takeaway
Match the battery's **continuous** amps to the motor's maximum draw at the same voltage. A 50 A battery covers Newport's 36 lb motor (about 29 A) easily and only just reaches Minn Kota's 50/55 lb maximum (50 A). It falls short of Newport's 55 lb (52 A), Minn Kota's 80 lb (56 A) and every 60 A QUEST, Force or Kraken. When it falls short, the BMS switches the battery off, usually at full power.

### Cited Findings

**Maximum draw, breaker and wire (C)**

| Motor | Volts | Max draw | Maker's breaker | Wire, 5 / 10 / 20 ft run | Source |
|---|---|---|---|---|---|
| Minn Kota 30 lb | 12 | 30 A | 50 A | 10 / 10 / 6 AWG | [MK wiring guide 2021](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf) |
| Minn Kota 40, 45 lb | 12 | 42 A | 50 A | 10 / 8 / 4 AWG | same |
| Minn Kota 50, 55 lb | 12 | 50 A | 60 A | 8 / 6 / 4 AWG | same |
| Minn Kota 70 lb | 24 | 42 A | 50 A | 10 / 10 / 8 AWG | same |
| Minn Kota 80 lb | 24 | 56 A | 60 A | 8 / 8 / 6 AWG | same |
| Minn Kota 101 lb | 36 | 46 A | 50 A | 8 / 8 / 8 AWG | same |
| Minn Kota 112 lb | 36 | 52 A | 60 A | 8 / 8 / 8 AWG | same |
| Riptide PowerDrive 55 lb | 12 | 50 A | **50 A** | 8 / 4 / 2 AWG | [MK Riptide PD manual](https://www.campingworld.com/on/demandware.static/-/Sites-CampingWorldAutobahn-Library/default/dw7d3d2627/manuals/Riptide_Powerdrive_Manual.pdf) |
| Riptide PowerDrive 70 lb | 24 | 42 A | 50 A | 8 / 8 / 6 AWG | same |
| QUEST at 24 V | 24 | 60 A | 60 A | 6 / 6 / 4 AWG | [MK Terrova QUEST manual](https://cdn.shopify.com/s/files/1/0191/7628/files/Terrova-QUEST-Product-Manual_1_4.pdf) |
| QUEST at 36 V | 36 | 60 A | 60 A | 6 / 6 / 6 AWG | same |
| Newport 36 lb | 12 | about 29 A (50 Ah ÷ 1.72 h) | 40 A | 8 AWG for extensions | [run times (WF)](https://newportvessels.com/blogs/learn/how-to-choose-the-right-trolling-motor-for-your-boat), [breakers (WF)](https://newportvessels.com/blogs/accessories/circuit-breaker-compatibility-and-installation), [L Series manual](https://cdn.shopify.com/s/files/1/0520/3954/9089/files/owners-manual-L-series-electric-trolling-motor-newport-vessels.pdf) |
| Newport 40 lb | 12 | 34 A (50 ÷ 1.47) | 50 A | same | same |
| Newport 46 lb | 12 | 40 A (50 ÷ 1.25) | 50 A | same | same |
| Newport 55 lb | 12 | 52 A (50 ÷ 0.96; also 624 W ÷ 12 V) | 50 A | same | same, and [Newport runtime page](https://newportvessels.com/blogs/learn/trolling-motor-calculate-motor-runtime-with-a-battery) |
| Newport 62 lb | 12 | 58 A (50 ÷ 0.86) | 60 A | same | same as 36 lb |
| Newport 86 lb | 24 | 48 A (50 ÷ 1.04; also 1,152 W ÷ 24 V) | 50 A | same | same, and [Newport runtime page](https://newportvessels.com/blogs/learn/trolling-motor-calculate-motor-runtime-with-a-battery) |

- **Breaker conflict:** for the same 55 lb, 50 A class, Minn Kota's 2021 guide says 60 A and its 2023 Riptide PowerDrive manual says 50 A. The later manual also calls for thicker wire, because it allows a 3% voltage drop instead of 5%. Tell readers to use their own motor's manual. — [2021 guide](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf); [2023 manual](https://www.campingworld.com/on/demandware.static/-/Sites-CampingWorldAutobahn-Library/default/dw7d3d2627/manuals/Riptide_Powerdrive_Manual.pdf)
- "Maximum Amp Draw values only occur intermittently during select conditions and should not be used as continuous amp load ratings." — [MK wiring guide 2021](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf)
- "Coast Guard requirements dictate that each ungrounded current-carrying conductor must be protected by a manually reset, trip-free circuit breaker or fuse." — [MK wiring guide 2021](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf)
- Newport: a manual-reset breaker within 72 in (1.8 m) of the battery. — [L Series manual](https://cdn.shopify.com/s/files/1/0520/3954/9089/files/owners-manual-L-series-electric-trolling-motor-newport-vessels.pdf). MotorGuide's Xi5 manual gives the same 72 in distance and says not to extend the supplied 10-gauge cables by more than 6 ft. (WF) — [Xi5 manual](https://www.manualsdir.com/manuals/567898/motorguide-xi5.html?page=16)

**Garmin's published current by speed setting (C; maker measurement to the ISO 13342 setup, ±5 A, ±5 lbf)**

| Motor and supply | Speed 20 | Speed 17 | Speed 10 | Speed 5 |
|---|---|---|---|---|
| Kraken, 25.6 V | 58.9 A, 90.0 lb | 37.5 A, 68.0 lb | 10.8 A, 29.7 lb | 3.1 A, 12.0 lb |
| Kraken, 38.4 V | 55.9 A, 114.7 lb | 27.2 A, 72.0 lb | 7.5 A, 30.7 lb | 1.9 A, 11.7 lb |
| Force Current, 12.8 V | 33.9 A, 36.8 lb | 23.7 A, 29.9 lb | 7.8 A, 13.8 lb | 2.8 A, 6.3 lb |
| Force Current, 25.6 V | 32.8 A, 56.0 lb | 21.2 A, 44.9 lb | 6.3 A, 19.9 lb | 1.8 A, 8.0 lb |

— [Kraken manual](https://www8.garmin.com/manuals/webhelp/GUID-B3BCDA2E-E3B8-4864-840E-DA1DB2C5C670/EN-US/Force_Kraken_Trolling_Motor_OM_EN-US.pdf); [Force Current manual](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/Force_Current_OM_EN-US.pdf)

**Why the battery cuts out (D)**
- "My trolling motor turns off when I am on the maximum power settings. This indicates that the battery is too small for the trolling motor. The maximum amp draw of the motor exceeds the maximum discharge ability of the battery." — [Dakota manual](https://www.westmarine.com/on/demandware.static/-/Sites-wm-master-catalog/default/dw61d7906a/images/legacy-pdf/Dakota_LithiumBatteries_User_Manual.pdf)
- "If a Lithium Battery stops providing power, it is often because the BMS detected a fault and shut off. Most BMS are turned back on by simply disconnecting all conductors from the terminal briefly, then reconnecting them." — [service-library training slides, p. 35](https://asplibrary.zendesk.com/hc/article_attachments/26104713898903)
- Continuous and surge are different ratings: "The continuous discharge rating is the current a battery can provide for an extended period under specified conditions." (WF) — [Epoch](https://www.epochbatteries.com/pages/why-your-lithium-battery-may-turn-off-under-heavy-load)

**Battery output (C)**

| Battery | Continuous | Timed or peak | Source |
|---|---|---|---|
| Redodo 12V 50Ah Bluetooth | Not given separately in the brief's table | 60 A for up to 30 min | Brief table, 2026-12-28 |
| Timeusb 12V 50Ah; LiTime 12V 50Ah TM | 50 A | 60 A for up to 30 min; 250 A for 1 s | Brief table, 2026-12-28 |
| Power Queen 12V 50Ah Classic | 50 A | 100 A for 5 s | Brief table, 2026-12-28 |
| Redodo 12V 120Ah Group 24 | 120 A | — | Brief table, 2026-12-28 |
| WattCycle 12V 100Ah TM | 120 A BMS (from its name) | — | Brief table, 2026-12-28 |
| LiTime, Timeusb, Power Queen 24V 50Ah | 50 A | 60 A for up to 30 min | Brief table, 2026-12-28 |
| LiTime 24V 60Ah TM | 60 A | 300 A for 1 s | Brief table, 2026-12-28 |
| Redodo 24V 100Ah; WattCycle 24V 100Ah | 100 A | — | Brief table, 2026-12-28 |
| Redodo 36V 50Ah; Power Queen 36V 50Ah | 50 A | 60 A for up to 30 min | Brief table, 2026-12-28 |
| LiTime 36V 50Ah | 50 A | — | Brief table, 2026-12-28 |
| LiTime 36V 100Ah; Power Queen 36V 100Ah | 100 A | — | Brief table, 2026-12-28 |
| Epoch 36V 50Ah, $749.00 | 100 A | 130 A for 10 s | (WF) [Current Connected](https://www.currentconnected.com/product/epoch-36v-50ah-lithium-trolling-motor-battery-group-31) |
| Epoch 36V 100Ah, $1,899 | 120 A (50 A recommended) | 200 A for up to 60 s | (WF) [Epoch](https://www.epochbatteries.com/products/36v-100ah-trolling-motor-battery) |

**Cold charging (C)**
- "Charging lithium iron phosphate batteries below 32°F not only makes your batteries unsafe, but it also will drastically and permanently reduce the capacity." They can be discharged below freezing. — [Dakota manual](https://www.westmarine.com/on/demandware.static/-/Sites-wm-master-catalog/default/dw61d7906a/images/legacy-pdf/Dakota_LithiumBatteries_User_Manual.pdf)
- Epoch 36V 50Ah: charging pauses below 32°F and resumes at 41°F; the pack is heated. (WF) — [Current Connected](https://www.currentconnected.com/product/epoch-36v-50ah-lithium-trolling-motor-battery-group-31)
- Redodo 36V 50Ah, LiTime 24V 50Ah TM, Power Queen 24V 50Ah and Timeusb 12V 50Ah: charging stops below 32°F and resumes at about 41°F. Brief table and records on file, 2026-12-28.
- **No protection:** the LiTime 12V 100Ah Group 31 Classic has no low-temperature protection, and LiTime says to charge it only above 32°F. Brief table, 2026-12-28.

### Inferences
Pairing verdicts, computed by comparing the two tables above:

| Motor (max draw) | 50 A pack | 60 A pack | 100 A or more |
|---|---|---|---|
| Newport 36 lb (29 A) | Yes | Yes | Yes |
| Minn Kota 45 lb (42 A), 70 lb at 24 V (42 A), 101 lb at 36 V (46 A) | Yes | Yes | Yes |
| Newport 86 lb at 24 V (48 A) | Yes on current; see Newport's 25.6 V note | Yes on current | Yes on current |
| Minn Kota 50/55 lb (50 A) | At the limit, no headroom | Yes | Yes |
| Newport 55 lb (52 A), Minn Kota 112 lb at 36 V (52 A) | Over the continuous rating; inside a 60 A / 30 min allowance where the maker gives one | Yes | Yes |
| Minn Kota 80 lb at 24 V (56 A), Newport 62 lb (58 A) | Over the continuous rating | Yes, little headroom | Yes |
| QUEST, Force, Kraken (60 A) | No | At the limit | Yes |
| Force Current (40 A) | Yes | Yes | Yes |

- (C + D) The two limits work together. On a brushed 55 lb motor, Newport's under-5-minutes rule is stricter than the battery's 60 A for 30 minutes, so the motor's heat limit is reached first.
- (C) The current page's lead pairing (Newport Kayak Series at $169.99 with a Redodo 12V 50Ah) depends on the thrust version. At 36 lb (29 A) it is comfortable. At 55 lb (52 A) it relies on the timed 60 A allowance. The page must name the thrust that $169.99 buys; this assignment could not confirm it.
- (C) Dakota's chart pairs an 80 lb, 56 A motor with two DL 54 batteries in series. The same document says continuous amps are "roughly" equal to amp-hours, that series wiring does not raise them, and that the motor's draw should be below the battery's. By its own rule that pair gives about 54 A. — [Dakota chart](https://cdn.shopify.com/s/files/1/2407/4283/files/Trolling-Motor-Lithium-Battery-Selection-Guide-Dakota-Lithium-Batteries.pdf)
- (C) A breaker protects the wiring and the motor. It does not stop a too-small battery's BMS from switching off, so both have to be sized.

### Gaps
- No independent bench test was found that logs a brushed motor's temperature on lithium against AGM. The only test is Newport's own, and its text gives no temperatures.
- Newport publishes a maximum-draw chart on its product pages, but those pages refused us (429). The draws above are derived from Newport's run times; the 52 A and 48 A figures also match worked examples on its runtime page.

## Which of these do the cited rival pages NOT state?

### Takeaway
None of the five rival pages we could open states the 85% limit, the 40 A or 5-minute limit, BMS amps against motor draw, breaker sizes or series limits. That includes both pages ChatGPT cited.

### Cited Findings

| Rival page | Lithium limit on the motor | BMS amps vs draw | Breaker size | Series wiring | What it does state |
|---|---|---|---|---|---|
| [ePropulsion eLite](https://www.epropulsion.com/products/electric-outboards/elite) (CITED) | No | No | No | No | 378 Wh, 25.2 V built-in pack; range-extension kit listed without specs |
| [Torqeedo Travel](https://www.torqeedo.com/us/products/outboards/travel/travel/M-1160-00.html) (CITED) | No | No | No | No | 48 V nominal; two own-brand batteries |
| [Spark Powered](https://sparkpowered.com/electric-outboard-motor), last checked Dec 8, 2026 | No | No | No | No | Electric outboard prices and range |
| [Trolling Motors Direct](https://trollingmotorsdirect.org/epropulsion-trolling-motor/), October 2026 | No | No | No | Only "24V or 36V battery bank" for the Kraken | Spirit 1.0 takes 39 to 60 V; Endura 30 draws up to 30 A |
| [EMO Electric FAQ](https://emoelectric.co/pages/faq) | No | No (mentions a BMS, no amps) | No | No | Sells 24 to 72 V lithium; "Use only your original charger" |

All five were read through the page-reading tool (WF) on 2026-12-30.

### Inferences
- The page can hold a fact none of these five states: which motors must not be run flat out on lithium, with each maker's own number, next to a motor-by-battery amp table.

### Gaps
- Not checked: [Yacht & Ocean](https://www.yachtandocean.com/gear/gear-electric-tender-guide/) returned 404 and the [device.report comparison chart](https://device.report/m/24f3fd62d16c6fc6f6ed17fe7c79494294a58b6b43c701f100a656a8505adfd3.pdf) refused us (403). The other Torqeedo URLs in ChatGPT's list were not opened. Say "none of the five we could open", not "no page".

### Unsourced (looked for, not usable)
- **Minn Kota help centre** ("Lithium Battery Selection and Recommendations", "Trolling Motor Power Considerations"): refused (403), not retried. Search summaries quote it as limiting speed to "85%, or Speed 8.5 or lower" and asking for enough continuous amps to cover the motor's maximum draw. The 85% figure is sourced above from the manual instead. "Speed 8.5" is not.
- **Minn Kota website** wiring guide, lithium blog and warranty pages: returned no text to the reading tool.
- **Defender** copies of Minn Kota manuals, **motorguide.com** (manuals and FAQ), **manuals.plus** (Tour Pro), **fcc.report**, **lowrance.com** and the Navico Ghost manual: 403.
- **trollingmotors.net** (Tour Pro 109) and Dakota's 36V 110Ah page: 429. The trollingmotors.net page was requested a second time later in the session and refused again.
- **Zoro** copies of Minn Kota manuals: connection reset. The 2024 Terrova manual download did not finish. A search summary shows the same "can run on Lithium-Ion" wording there; not opened.
- **Lowrance Ghost** (on file 2026-12-22 only): ships set to 24 V and must be set to 36 V in the pedal settings; the installation manual specifies a 50 A breaker at 36 V.
