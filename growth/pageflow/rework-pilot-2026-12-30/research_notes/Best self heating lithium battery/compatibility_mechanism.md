# Compatibility (angle C) and Mechanism (angle D): self-heating 12 V LiFePO4 batteries

How to read the dates: "read 2026-12-30" means I opened that source today. "Project read 12-13 / 12-19 / 12-27" means an earlier Dealectric research run opened it on that date (saved in `growth/focus/ab/`) and I could not reopen it today, because the brand stores (Redodo, LiTime, Power Queen, LiThink, Renogy) returned HTTP 429 and Vatrer 403. Some 12-19 store reads went through a text-reader proxy. Recheck those before publishing.

## Mechanism: why is charging blocked below 32°F, and what does the BMS do at each threshold?

### Takeaway
Charging below freezing plates metallic lithium on the anode, which is permanent, so the BMS shuts the charge path at about 32°F. In most heated packs the BMS then sends the charger's current to a heating pad and gives the cells nothing until about 41°F or 50°F. If the charger can't supply the pad's start current, the pack is locked out: too cold to charge, too little current to heat.

### Cited Findings
**The reason (angle D)**
- Below freezing the ions "cannot fully embed into the anode" and are deposited as metallic lithium; plating "is irreversible" and causes permanent capacity loss. It can also grow structures that puncture the separator. Stephen Burnage, 2026-08-17, read 2026-12-30 — [Practical Sailor](https://www.practical-sailor.com/systems-propulsion/electrical/lfp-battery-temperature-limits/)
- LiTime: "charging below freezing significantly increases lithium plating risk"; a 0 A reading is "often the BMS actively refusing the charge", not a dead battery. Read 2026-12-30 — [LiTime](https://www.litime.com/blogs/news/battery-dies-in-cold-weather)
- Epoch: at 0°C the cut-off "disables charging and incoming charge current is directed to the internal heating pads"; the cells never accept charge while any reading is below 0°C. Manual rev V02, Sept 2026, read 2026-12-30 — [Epoch 12105A-H manual](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458)

**The lockout (angle D, the deciding fact)**
- If the source is small, "say, from a solar array", its current "may be deemed insufficient by the BMS to activate the heater", so the battery is "locked out": too cold to charge, without the current to engage the heater. Read 2026-12-30 — [Practical Sailor](https://www.practical-sailor.com/systems-propulsion/electrical/lfp-battery-temperature-limits/)
- Observed on a Vatrer 12V 300Ah: with only a 100 W portable panel giving about 5 A, "the heater stayed off, the cells stayed below freezing, and the BMS correctly blocked charging all afternoon." Marc Mansson, 2026-10-29, read 2026-12-30 — [The Garden Habit](https://thegardenhabit.com/vatrer-300ah-review/)

**Thresholds, by model (angle C)**

| Model | Charging stops | Heater on | Heater off | Cells charge again | Source, read |
|---|---|---|---|---|---|
| Epoch 12105A-H | 32°F | 32°F | 41°F | 41°F | [manual](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458), 12-30 |
| Battle Born BB10012H | about 25°F | about 35°F | about 45°F | above about 25°F | [guide Rev 002](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf), [wiring article](https://battlebornbatteries.com/blogs/academy/how-to-wire-integrated-battery-heating-and-heat-enable-the-battle-born-educational-series), 12-30 |
| Redodo 12V 100Ah Self-Heating | 32°F | 32°F | 41°F | 41°F | [store listing](https://www.redodopower.com/products/self-heating-redodo-12v-100ah-lithium-battery), 12-30 |
| Vatrer 12V 300Ah Self-Heating | 32°F | 32°F | 41°F | 41°F | [manual p. 11-12](https://cdn.shopify.com/s/files/1/0591/7523/9838/files/Vatrer_12V_300Ah_Self-Heating_Lithium_Battery.pdf?v=1793761370), 12-30 |
| Power Queen Dual-Mode Group 24 | not in the sources opened | 41°F | 50°F | 50°F | [Power Queen release at Hullside](https://hullside.co/2026/11/27/power-queen-self-heating-group-24-marine-lithium-battery/), 12-30 |
| LiThink 12V 334Ah Mini Pro | 32°F | below 41°F, charger on | 50°F | 41°F, while still heating | [manual p. 9](https://cdn.shopify.com/s/files/1/0672/3665/9266/files/12V_334Ah_mini_pro_manual.pdf.pdf?v=1779935391), 12-30 |
| Renogy Reserve Mini Smart 200/314Ah | 32°F (200Ah), 35.6°F (314Ah) | 41°F | 50°F | 37.4°F | [manual](https://cdn.shopify.com/s/files/1/0631/0137/0483/files/RBT-L12200-C1-G1_12.8V_200_314Ah_Mini_Smart_Battery__UM_A0.pdf?v=1791618183), 12-30 |
| Renogy Core 300Ah (RBT12300LFPSH) | 32°F | 32°F | 59°F | 41°F | [manual](https://www.renogy.com/cdn/shop/files/12.8V_20300Ah_20Core_20Series_20Battery_20UM.pdf?v=10050231059145037935), 12-30 |
| Sun Gold Power 12 V series | low-temp protection | 33.8°F | 42.8°F | above 41°F | [manual](https://cdn.shopify.com/s/files/1/0323/4090/2025/files/12V24V_LiFePO4_BatteryInstruction-20260717.pdf), 12-30 |

- Renogy Reserve's manual contradicts itself on restart: its BMS table (p. 16) recovers charging at 37.4°F, while its spec note says the heater takes the pack to 32°F "before charging starts". Read 2026-12-30 — [Renogy manual](https://cdn.shopify.com/s/files/1/0631/0137/0483/files/RBT-L12200-C1-G1_12.8V_200_314Ah_Mini_Smart_Battery__UM_A0.pdf?v=1791618183)
- One LFP cell datasheet (REPT 280) limits charging to 0.1C, up to 80% charge, between 0 and 10°C. The author notes these are his own bank's cells, not those in the heated packs here. frater secessus, 2024-11-23, read 2026-12-30 — [mousetrap.net](https://mouse.mousetrap.net/blog/2024-11-23-backchannel--charging-rates-and-self-heating-batteries-.html)

### Inferences
- A heated pack reading 0 A on a cold morning is normal while it warms. It is a fault sign only if the source is above the heater's start current and nothing changes after an hour or two.

### Gaps
- No maker states what cells are inside its pack, so the 0.1C limit cannot be applied to any listed model.

## Per model: what powers the heater, and what current must arrive before it starts?

### Takeaway
There are three designs. Charger-only (Epoch, Redodo, Vatrer, Renogy, LiThink, Power Queen Group 31, BLUETTI) needs anywhere from 0.5 A to 15 A. Dual-mode (LiTime LiHeat, Power Queen Dual-Mode) needs 10-15 A automatically, or preheats from its own charge by app above 20%. Battle Born always heats from its own cells, and its current guide describes it running with no charger at all.

### Cited Findings
**Start current (angle C). "Watts" is my arithmetic: amps x 14.4 V at the battery.**

| Model | Heater power | Minimum to start | Watts at battery | Source, read |
|---|---|---|---|---|
| Epoch 12V 105Ah Essential Heated | Charger only, "never the battery's stored energy" | 0.5 A | 7 W | [manual](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458), 12-30 |
| BLUETTI B1210 | "With a steady power input" | above 1 A for charging at -4 to 32°F | 14 W | [B1210 manual p. 17](https://www.manualslib.de/manual/1464555/Bluetti-B1210.html?page=17) and [US store](https://www.bluettipower.com/products/lifepo4-lithium-batteries), 12-30 |
| Renogy Pro 12V 100Ah (RBT12100LFP-BT-US) | Charger | above 4 A per battery | 58 W | [BatteryTrail](https://www.batterytrail.com/posts/lifepo4-rv-battery-spec-database/) and [CompareFoundry](https://comparefoundry.com/technology/12v-lifepo4-batteries/guides/capacity-bms-limits-cold-charging-and-us-packages), 12-30 |
| Renogy Pro 12V 200Ah | Charger | above 6 A per battery | 86 W | [Renogy manual](https://www.renogy.com/content/RBT12200LFP-BT-US/UM%2012V%20200Ah%20Pro%20Series%20Battery%20User%20Manual%20A0.pdf#page=4), project read 12-27 |
| LiTime LiHeat 12V 100Ah Group 24 | Charger (Regular), or own cells above 20% charge | 10 A in Regular mode | 144 W | [CompareFoundry](https://comparefoundry.com/technology/12v-lifepo4-batteries/guides/capacity-bms-limits-cold-charging-and-us-packages), 12-30 |
| Power Queen 12V 100Ah Dual-Mode Group 24 | Charger (auto), or own cells above 20% charge | 10 A in auto mode | 144 W | [Power Queen release at Hullside](https://hullside.co/2026/11/27/power-queen-self-heating-group-24-marine-lithium-battery/), 12-30 |
| Power Queen 12V 100Ah Self-Heating Group 31 | Charger only | 10 A | 144 W | [Power Queen](https://ipowerqueen.com/products/products-power-queen-12v-100ah-self-heating-lifepo4-battery), project read 12-19 |
| LiThink 12V 100Ah Group 24 | Charger | 10 A | 144 W | [LiThink](https://lithink.com/products/12v-100ah-group-24-lifepo4-battery), project read 12-19 |
| LiThink 12V 334Ah Mini Pro | Charger | 10 A | 144 W | [manual p. 7](https://cdn.shopify.com/s/files/1/0672/3665/9266/files/12V_334Ah_mini_pro_manual.pdf.pdf?v=1779935391), 12-30 |
| Vatrer 12V 300Ah Self-Heating | Charger: "the current of charging will provide electricity for the heating film" | more than 10 A | over 144 W | [manual p. 11](https://cdn.shopify.com/s/files/1/0591/7523/9838/files/Vatrer_12V_300Ah_Self-Heating_Lithium_Battery.pdf?v=1793761370), 12-30 |
| Renogy Core 300Ah | Charger | more than 10 A per battery | over 144 W | [manual](https://www.renogy.com/cdn/shop/files/12.8V_20300Ah_20Core_20Series_20Battery_20UM.pdf?v=10050231059145037935), 12-30 |
| Redodo 12V 100Ah Self-Heating | Charger | 15 A | 216 W | [Redodo spec table](https://www.redodopower.com/products/self-heating-redodo-12v-100ah-lithium-battery), project read 12-19; same figure at [Off Grid Ninja](https://offgridninja.com/blog/best-100ah-lifepo4-batteries), 12-30 |
| Renogy Reserve Mini Smart 200/314Ah | Charger | 15 A, and charge voltage at least 0.8 V above battery voltage | 216 W | [manual](https://cdn.shopify.com/s/files/1/0631/0137/0483/files/RBT-L12200-C1-G1_12.8V_200_314Ah_Mini_Smart_Battery__UM_A0.pdf?v=1791618183), 12-30 |
| LiTime LiHeat 12V 320Ah Mini | Charger, or own cells by app | 15 A | 216 W | [LiTime manual](https://cdn.shopify.com/s/files/1/0667/7220/5788/files/LiTime_12.8V_320Ah_Smart_Self_Heating_Battery_-_User_Manual_b3c1c65d-5f53-4339-9f3f-e7c5ad0dbab4.pdf?v=1769672851), project read 12-13 |
| Battle Born BB10012H | Its own cells, always | no amp minimum given | n/a | [guide Rev 002, p. 6 and 16](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf), 12-30 |

**Battle Born: the maker contradicts itself on whether a charger is needed (angle D)**
- Guide Rev 002 (2025-07-22): the heater uses "about 1.8 amps"; at 0°F, uninsulated, "with no external loads and no external charging", that gives "roughly 48 hours" before low-voltage disconnect. It "will continue to operate until the battery disconnects for low-voltage cutoff". Read 2026-12-30 — [Battle Born guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf)
- Its academy article says the heater starts at about 35°F when "a charge source is present", drawing "around 28 watts" from the battery itself. Read 2026-12-30 — [Battle Born article](https://battlebornbatteries.com/blogs/academy/how-battle-born-heated-batteries-work-the-battle-born-educational-series)
- Guide, in capitals: "ALWAYS DISCONNECT THE HEATER WHEN STORING THE BATTERY." Warm-up after a long freeze is 2 to 4 hours — [Battle Born guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf)
- The heater does nothing until a jumper joins the heat-enable post to the positive terminal: "will not activate unless the heat-enable circuit is connected." Read 2026-12-30 — [Battle Born wiring article](https://battlebornbatteries.com/blogs/academy/how-to-wire-integrated-battery-heating-and-heat-enable-the-battle-born-educational-series)
- Heater draw is internal, so an external shunt monitor will not record it and needs recalibrating — [Battle Born guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf)

**App control of the heater (angle C)**
- LiTime LiHeat: the app toggles Regular Mode (charger only) and Energy-efficient Mode, where the BMS balances charger and battery power; it also starts remote preheating. LiTime recommends the second mode "when charger output is limited". Read 2026-12-30 — [LiTime LiHeat](https://www.litime.com/pages/liheat_dual-heating-tech)
- Power Queen Dual-Mode: app preheat above 20% charge "without first connecting a charger" — [Hullside](https://hullside.co/2026/11/27/power-queen-self-heating-group-24-marine-lithium-battery/)
- Battle Born: a wired rocker switch, not an app — [Battle Born guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf)
- Epoch: Bluetooth shows status and may show "little or no charge current" while warming; the manual describes no heater control. It "does not warm the battery during discharge or storage" — [Epoch manual](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458)

**Conflicting figures to handle with care**
- Vatrer 300Ah: the manual says more than 10 A, but the US product FAQ gives both more than 5 A and more than 10 A (project read 12-13). The Garden Habit test at about 5 A supports the higher figure — [Vatrer product page](https://www.vatrerpower.com/products/vatrer-12v-300ah-bluetooth-lifepo4-lithium-battery-with-self-heating-200a-bms-supports-low-temp-charging-4-f-5000-cycles-2560w-power), [The Garden Habit](https://thegardenhabit.com/vatrer-300ah-review/)
- LiThink 334Ah: the table requires 10 A, but the warm-up times (70-90 min from 14°F, 100-150 min from -4°F) are quoted at 8 A — [LiThink manual](https://cdn.shopify.com/s/files/1/0672/3665/9266/files/12V_334Ah_mini_pro_manual.pdf.pdf?v=1779935391)

### Inferences
- Battle Born: 1.8 A x 48 h = 86 Ah, so an unplugged pack at 0°F spends most of its 100 Ah keeping itself warm. 1.8 A x 12.8 V = 23 W, below the 28 W in the article.
- Epoch's 0.5 A is a start condition, not a promise of fast warming. The pads only get what arrives: 0.5 A x 14.4 V = 7 W, against 80-117 W heaters elsewhere. Epoch gives no warm-up time at 0.5 A. The page should say "starts at 0.5 A", never "warms up on 0.5 A".
- Dual-mode packs are the only listed ones that can be warmed by app before a weak source is connected. Makers do not say that a source under 10 A can then charge them, though that follows from the cells being warm.

### Gaps
- LiTime Group 24's 10 A and 20% figures come from CompareFoundry; LiTime's page returned 429. A search summary of LiTime's listing also showed 10 A, but I did not open it.
- Renogy Pro 100Ah's 4 A is from two rival pages; Renogy's FAQ loaded without its body.
- BLUETTI's "above 1 A" is from a B1210 manual on a German manual site. The US store gives no minimum. The manual ties it to charging temperature, not explicitly to the heater.
- No start current was found for Vatrer 12V 100Ah Group 24, Sun Gold Power 12V 100Ah or WattCycle's heated packs. WattCycle's V2.8 manual lists "Self-Heating: Support" with no trigger, current or power source: [WattCycle manual](https://cdn.shopify.com/s/files/1/0812/7420/8552/files/WattCycle_12V_Series_Battery_User_Manual_-_V2.8_-_2026.12.09_1.pdf?v=1796824208).

## Compatibility: does it heat from solar, a DC-DC charger or shore power, and does heating work in a bank?

### Takeaway
No maker opened says its heater needs shore power. Any lithium-profile source works if it delivers the start current, so the limit is amps, not source type. In parallel, Renogy requires the minimum for each battery, so two packs double it. Renogy Pro cannot go in series at all.

### Cited Findings
**Solar and alternator (angle C)**
- Epoch accepts an AC charger, converter, inverter charger, solar controller or DC-to-DC charger set for LiFePO4; for alternators, "use a DC-to-DC charger". If a charger has its own temperature sensor, set its limits to 32-131°F unless it has approved cold-charge logic — [Epoch manual](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458)
- Vatrer 300Ah: solar through an MPPT controller, a 14.6 V charger, or an inverter-charger are the three listed methods — [Vatrer manual p. 5-6](https://cdn.shopify.com/s/files/1/0591/7523/9838/files/Vatrer_12V_300Ah_Self-Heating_Lithium_Battery.pdf?v=1793761370)
- LiThink 334Ah: solar, or an alternator through a DC-to-DC charger — [LiThink manual](https://cdn.shopify.com/s/files/1/0672/3665/9266/files/12V_334Ah_mini_pro_manual.pdf.pdf?v=1779935391)
- Power Queen Group 31: LiFePO4 charger, solar and generator. Read 2026-12-30 via the store search feed — [Power Queen](https://ipowerqueen.com/products/products-power-queen-12v-100ah-self-heating-lifepo4-battery)
- Mansson on the Vatrer: a 200 W panel gives "roughly 11A at peak — that is the floor, not a comfortable margin" — [The Garden Habit](https://thegardenhabit.com/vatrer-300ah-review/)
- Michael Barton on a Vatrer 12V 100Ah: heating may need 10-20 A, "which can be challenging to supply using solar alone". 2026-02-02, read 2026-12-30 — [Charge-Test](https://charge-test.com/vatrer-power-12v-100ah-lifepo4-battery-review-bluetooth-app-self-heating-at-a-budget-price/)
- One owner reports a Victron SmartSolar controller "works just fine" with self-heating batteries; the first pack to warm takes charge only at the rate of the other's heater draw until both are warm. clifwlkr, 2023-11-28, brand not named — [Victron Community](https://communityarchive.victronenergy.com/questions/222534/self-heating-batteries-and-victron-smart-solar-cha.html)

**Named cold tests (angle D support)**
- Renogy 12V 200Ah on a 40 A alternator charger: 0 A at first, about 30 minutes from about -2°C to 5°C, then 20-30 A. Shane Monks O'Byrne, year not shown, read 2026-12-30 — [The Van Conversion](https://www.thevanconversion.com/post/renogy-self-heating-lithium-battery)
- Renogy Core Mini 100Ah DuoHeat: 11-20 minutes to pass 32°F in four freeze-thaw tests, using a 400 W solar suitcase and/or a 20 A charger that supplied the ">10A" needed. Their Renogy Pro 100Ah packs took just over an hour the year before. Read 2026-12-30 — [Freedom in a Can](https://freedominacan1957.blogspot.com/2025/11/winter-adventures-made-easy-how-self.html)
- Vatrer 300Ah on a 30 A charger: cells from -6°C to 5°C in about 45 minutes. The review also reports about 4 A into the cells during heating, which conflicts with the manual's "heating, but no charging" — [The Garden Habit](https://thegardenhabit.com/vatrer-300ah-review/)
- Renogy's own rates: 11°C per hour at 80 W (Reserve 200Ah), 13°C per hour at 140 W (Reserve 314Ah) — [Reserve manual](https://cdn.shopify.com/s/files/1/0631/0137/0483/files/RBT-L12200-C1-G1_12.8V_200_314Ah_Mini_Smart_Battery__UM_A0.pdf?v=1791618183); 5°C per hour at 90 W (Core 300Ah) — [Core manual](https://www.renogy.com/cdn/shop/files/12.8V_20300Ah_20Core_20Series_20Battery_20UM.pdf?v=10050231059145037935)

**Banks (angle C)**

| Model | Maximum bank | Heating rule or exclusion | Source |
|---|---|---|---|
| Epoch 12105A-H | 4S4P | Matched 12105A-H packs only | [manual](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458) |
| Renogy Pro 100Ah | 8 in parallel, no series | above 4 A per battery | [BatteryTrail](https://www.batterytrail.com/posts/lifepo4-rv-battery-spec-database/) |
| Renogy Core 300Ah | 4S4P in features; "8 in parallel or 4 in series" in wiring section | above 10 A "for each battery in the parallel battery bank" | [manual](https://www.renogy.com/cdn/shop/files/12.8V_20300Ah_20Core_20Series_20Battery_20UM.pdf?v=10050231059145037935) |
| Renogy Reserve Mini Smart | 4S / 8P | no per-battery wording | [manual](https://cdn.shopify.com/s/files/1/0631/0137/0483/files/RBT-L12200-C1-G1_12.8V_200_314Ah_Mini_Smart_Battery__UM_A0.pdf?v=1791618183) |
| Battle Born BB10012H | 12, 24 and 48 V diagrams | Daisy-chain the heat-enable posts; "always enable from the highest voltage" | [guide p. 11](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf) |
| LiTime LiHeat Group 24 | 4P4S | none seen in the feed | [LiTime](https://www.litime.com/products/12v-100ah-group-24-bluetooth-self-heating-battery), store feed 12-30 |
| Power Queen Dual-Mode Group 24 | 4S4P | none seen in the feed | [Power Queen](https://ipowerqueen.com/products/12v-100ah-dual-mode-self-heating-group24-lifepo4-battery), store feed 12-30 |
| Redodo Self-Heating | 4P4S | Redodo does not recommend mixing battery types, such as heated with low-temp-cutoff packs | [Redodo](https://www.redodopower.com/products/self-heating-redodo-12v-100ah-lithium-battery), project read 12-19 |
| Vatrer 300Ah | 4 in series, 4 in parallel | FAQ advises against mixing heated and non-heated packs (project read 12-13) | [manual p. 8](https://cdn.shopify.com/s/files/1/0591/7523/9838/files/Vatrer_12V_300Ah_Self-Heating_Lithium_Battery.pdf?v=1793761370) |
| LiThink 334Ah | 4S4P | Same capacity, BMS and brand | [manual p. 16](https://cdn.shopify.com/s/files/1/0672/3665/9266/files/12V_334Ah_mini_pro_manual.pdf.pdf?v=1779935391) |
| BLUETTI | up to 24 in parallel; over 8 needs optional Edocks | page covers the B-series, not only the B1210 | [BLUETTI](https://www.bluettipower.com/products/lifepo4-lithium-batteries) |

- Battle Born warns that heated packs in 24, 36 and 48 V banks "can sometimes drift out of balance quicker" than in 12 V, needing balancing more often than yearly — [guide p. 8](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf)

### Inferences
- Two Renogy Pro 100Ah packs in parallel need more than 8 A in total, and two Core 300Ah packs more than 20 A, assuming the current splits evenly.
- A 10 A charger falls short of Redodo's 15 A and, read strictly, of Vatrer 300Ah's "more than 10 A".
- At 14.4 V, a 100 W panel at full rating gives about 6.9 A. That clears Epoch, BLUETTI and Renogy Pro 100Ah, and misses every 10 A and 15 A pack.
- A solar controller with its own low-temperature cut-off could block the current the heater needs. Epoch's sensor instruction points the same way, but no maker states it as a heater failure.

### Gaps
- Only Renogy ties the start current to each battery in a parallel bank. The others do not say whether their figure is per battery.
- No maker page opened describes how heating behaves in a series string.
- LiTime's own DC-DC and solar wording for the Group 24 LiHeat was not opened (429).

## Which of these do the cited rival pages NOT state?

### Takeaway
All four pages ChatGPT cited opened today. None gives a heater start current for Epoch, Redodo, Vatrer, Power Queen, LiThink or BLUETTI, none describes Battle Born's self-powered heater, and none explains the small-solar lockout. Two of them already have Renogy's 4 A, and one has LiTime's 10 A.

### Cited Findings
- **Gear Ranking (cited):** no model has a power source or amps. It tells readers to check "whether heating needs a minimum charge current", and says to skip the Renogy Pro for a 24 V or 48 V series bank — [Gear Ranking](https://www.gearranking.com/12v-batteries/self-heating/)
- **BatteryTrail (cited):** Renogy Pro only: more than 4 A per battery, charger-powered, parallel up to 8. For Battle Born it says just "Heated model available" — [BatteryTrail](https://www.batterytrail.com/posts/lifepo4-rv-battery-spec-database/)
- **CompareFoundry (cited):** LiTime 10 A in Regular mode and battery power above 20% charge; Renogy above 4 A. Nothing on how Battle Born's heater works — [CompareFoundry](https://comparefoundry.com/technology/12v-lifepo4-batteries/guides/capacity-bms-limits-cold-charging-and-us-packages)
- **BoondockMaps (cited):** Epoch "heats itself so it can keep charging, down to -4F" and a freezing morning "does not cost you the day's solar harvest"; no power source, amps or wiring — [BoondockMaps](https://boondockmaps.com/rv-power/best-lithium-batteries/)
- **Stuff VS Things (in results, not cited):** says heating uses the charge current; no per-model amps on this page — [Stuff VS Things](https://stuffvsthings.com/answers/which-lifepo4-batteries-charge-below-freezing/)
- **Off Grid Ninja (not in this question's results):** already states Redodo's 15 A and that a small panel on a cloudy morning "may not be enough to start it" — [Off Grid Ninja](https://offgridninja.com/blog/best-100ah-lifepo4-batteries)

### Inferences
- **Best new fact for the page:** the start-current ladder in one table: Epoch 0.5 A, BLUETTI above 1 A, Renogy Pro 100Ah above 4 A, LiTime / Power Queen / LiThink 10 A, Redodo 15 A, with Battle Born running from its own cells. No cited page has more than two of these.
- **Second:** Battle Born's roughly 48 hours of heat at 0°F with no charger, its 1.8 A draw, and its instruction to disconnect the heater in storage. No cited page states any of it.
- **Third:** the observed failure, a 100 W panel at about 5 A that never started a Vatrer 300Ah heater. No cited page has a cold test.
- **Corrections our current page needs:**
  1. Battle Born "a connected charge source" is contradicted by the maker's own 2025 guide. Show both statements.
  2. Redodo is shown without its 15 A minimum, the highest in the table. That matters because it is the budget pick.
  3. Redodo "two 100 W heating pads" is wrong. The listing says "100W dual heating pads", and our product record says 100 W total.
  4. BLUETTI "gives no minimum current" is true of the US store, but the B1210 manual gives above 1 A.
  5. The Epoch claim holds, with the caveat that 0.5 A starts the heater and may warm it very slowly.

### Gaps
- Four other pages in ChatGPT's results that may cover heaters (the second BatteryTrail and Stuff VS Things pages, SunEnergyTechnology, WalkingSolar) were not opened.
- WebFetch returns a small model's extraction of a page, so "not stated" for the rival pages rests on that extraction, not on a full read of each page.

### Unsourced (looked for, left out)
- Warm-up time or heater watts for the Epoch 12105A-H: neither is in the manual sections I read.
- Any named heater test of the Epoch 105Ah, Battle Born BB10012H, LiTime LiHeat Group 24 or Redodo Self-Heating.
- Timeusb: the store feed returned no answer, so no heated Timeusb model was checked.
- Renogy Core Mini DuoHeat's 10 A minimum in Renogy's own words: the EU manual was too large to fetch and the US page returned 429. The figure above is the testers'.
