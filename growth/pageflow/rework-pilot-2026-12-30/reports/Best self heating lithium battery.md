# Match the heater to your amps

**The best self-heating 12 V battery for most US buyers is the Renogy Core Mini 12V 100Ah DuoHeat: $356.99 at Renogy on 2026-12-30, or $329.99 in the cart when last checked on 2026-12-28.** It is the only 100Ah model here with a named, timed, multi-run freeze test: [11 to 20 minutes to get above 32°F](https://freedominacan1957.blogspot.com/2025/11/winter-adventures-made-easy-how-self.html). It only works if the charging source delivers [more than 10 A to each battery](https://eu.renogy.com/cdn/shop/files/12V_100Ah_Self-Heating_Mini_Battery_UM.pdf). **For small solar, or the lowest price at low risk, buy the BLUETTI B1210 ($249), whose manual asks for a [charging current above 1 A](https://www.manualslib.de/manual/1464555/Bluetti-B1210.html?page=17).** The deciding fact is that start current. It runs from 0.5 A to 15 A across the category, and a source below it leaves the battery too cold to charge and unable to heat itself. No page ChatGPT cited gives it for more than two models. The Epoch 105Ah, our current first pick, has the lowest figure (0.5 A), but that switches the heater on without promising a useful warm-up, and at $549 it costs $300 more than the BLUETTI.

*Dates: every figure was read on 2026-12-30 unless marked. **†** = Dealectric's product record or cart test, 2026-12-28 to 12-30, not reopened in this research. **‡** = an earlier project read on the date shown. "In stock" is the store's own availability flag.*

## The start current decides whether the plan works

Charging a lithium iron phosphate cell below freezing deposits metallic lithium on the anode, and that plating [is irreversible](https://www.practical-sailor.com/systems-propulsion/electrical/lfp-battery-temperature-limits/). The battery management system therefore blocks charging at about 32°F. In most heated packs it then sends the charger's current to a heating pad until the cells are warm enough. Practical Sailor describes the trap: a small source, "say, from a solar array", may not activate the heater, so the battery is [locked out](https://www.practical-sailor.com/systems-propulsion/electrical/lfp-battery-temperature-limits/).

One tester watched it happen. Marc Mansson ran a Vatrer 12V 300Ah on a 100 W portable panel giving about 5 A, and [the heater stayed off and charging stayed blocked all afternoon](https://thegardenhabit.com/vatrer-300ah-review/) (2026-10-29). He puts a 200 W panel at roughly 11 A at peak, "the floor, not a comfortable margin".

| Minimum to start the heater | Models | Source |
|---|---|---|
| **0.5 A** | Epoch 12V 105Ah Essential Heated | [Epoch manual V02](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458) |
| **Above 1 A** | BLUETTI B1210 (stated as the condition for charging at -4 to 32°F) | [manual p. 17](https://www.manualslib.de/manual/1464555/Bluetti-B1210.html?page=17), [second copy](https://cdn.shopify.com/s/files/1/0699/1026/6153/files/B1210_User_Manual.pdf) |
| **Above 4 A per battery** | Renogy Pro 12V 100Ah | [Renogy store feed](https://www.renogy.com/products/12v-100ah-pro-smart-lithium-iron-phosphate-battery-w-bluetooth-self-heating-function) |
| **10 A** | LiThink 100Ah Group 24 | [LiThink store feed](https://lithink.com/products/12v-100ah-group-24-lifepo4-battery) |
| **10 A** | LiTime LiHeat Group 24, Regular mode | [CompareFoundry](https://comparefoundry.com/technology/12v-lifepo4-batteries/guides/capacity-bms-limits-cold-charging-and-us-packages); [LiTime](https://www.litime.com/products/12v-100ah-group-24-bluetooth-self-heating-battery)† |
| **10 A** | Power Queen Dual-Mode Group 24, automatic mode | [Power Queen release](https://hullside.co/2026/11/27/power-queen-self-heating-group-24-marine-lithium-battery/) |
| **10 A** | Power Queen Group 31 | [Power Queen](https://ipowerqueen.com/products/products-power-queen-12v-100ah-self-heating-lifepo4-battery)‡ 12-19 |
| **Above 10 A per battery** | Renogy Core Mini 100Ah DuoHeat | [Renogy manual, EU-hosted](https://eu.renogy.com/cdn/shop/files/12V_100Ah_Self-Heating_Mini_Battery_UM.pdf) |
| **Above 10 A** | Vatrer 12V 300Ah | [Vatrer manual p. 11](https://cdn.shopify.com/s/files/1/0591/7523/9838/files/Vatrer_12V_300Ah_Self-Heating_Lithium_Battery.pdf?v=1793761370) |
| **15 A (disputed, see below)** | Redodo 100Ah Self-Heating | [Redodo spec table](https://www.redodopower.com/products/self-heating-redodo-12v-100ah-lithium-battery)‡ 12-19; [Off Grid Ninja](https://offgridninja.com/blog/best-100ah-lifepo4-batteries) |
| **15 A, plus 0.8 V above battery voltage** | Renogy Reserve Mini Smart 200/314Ah | [Renogy manual](https://cdn.shopify.com/s/files/1/0631/0137/0483/files/RBT-L12200-C1-G1_12.8V_200_314Ah_Mini_Smart_Battery__UM_A0.pdf?v=1791618183) |
| **No charger minimum: runs from its own cells** | Battle Born BB10012H | [Battle Born heating guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf) |

**Is this new?** Among the pages ChatGPT cited, [CompareFoundry](https://comparefoundry.com/technology/12v-lifepo4-batteries/guides/capacity-bms-limits-cold-charging-and-us-packages) has LiTime's 10 A and Renogy Pro's 4 A, and [BatteryTrail](https://www.batterytrail.com/posts/lifepo4-rv-battery-spec-database/) has only Renogy's. [Gear Ranking](https://www.gearranking.com/12v-batteries/self-heating/) tells readers to check for a minimum current but gives none, and [BoondockMaps](https://boondockmaps.com/rv-power/best-lithium-batteries/) gives none. Two cautions apply. These pages were read through a summarising tool, so check Gear Ranking and CompareFoundry by eye before writing "no one else says this". Our current page also already prints three of these figures (Epoch, Renogy, LiTime), so what the rebuild adds is the full ladder, the lockout and the warm-up evidence.

Off Grid Ninja, which was not in ChatGPT's results, already states [Redodo's 15 A and the small-panel problem](https://offgridninja.com/blog/best-100ah-lifepo4-batteries).

## DuoHeat wins on speed, BLUETTI on small solar

**More than 10 A available (20 A charger, DC-to-DC charger, or about 400 W of solar): Renogy DuoHeat.** Shari Galiardi and David Hutchison timed four freeze-thaw runs at [11 to 20 minutes to pass 32°F](https://freedominacan1957.blogspot.com/2025/11/winter-adventures-made-easy-how-self.html), using a 400 W solar suitcase and/or a 20 A charger. The same testers' Renogy Pro 100Ah took [64 minutes from 14.7°F to 39°F](https://www.renogy.com/blogs/user-story/renogy-pro-battery-extreme-testing-review) on a 20 A charger. The end points differ and the DuoHeat start temperatures are not given, so the page should print both ends and avoid a "3 to 6 times faster" claim. It should also disclose that Renogy supplied the Pro, that the Pro test sits on Renogy's blog, and that the DuoHeat post carries Renogy affiliate links.

**Small solar, or an unknown charging current: BLUETTI B1210.** A 100 W panel at full rating gives about 6.9 A, which clears BLUETTI, Epoch and Renogy Pro and misses every 10 A and 15 A pack. BLUETTI is the cheapest of those three by $300 or more. The evidence is thinner than for DuoHeat: BLUETTI publishes no heater wattage or warm-up time, its US store states no minimum current, and no named reviewer has cold-tested the B1210. If a US BLUETTI document confirms the 1 A figure for the heater itself, the B1210 has a fair claim to the top spot for anyone who does not need fast warm-up.

**Small solar and the clearest paperwork: Epoch 105Ah.** Its manual says the heater uses the charger only, ["never the battery's stored energy"](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458). The 11-year warranty is weaker than it sounds, because [years 4 to 11 are only 40% off a replacement](https://www.epochbatteries.com/products/12v-105ah-heated-bluetooth-lifepo4).

**Warming the battery before a charger is connected: Power Queen Dual-Mode Group 24 ($272.15).** Its app preheats from the cells [above 20% charge](https://hullside.co/2026/11/27/power-queen-self-heating-group-24-marine-lithium-battery/), and it undercuts LiTime's similar LiHeat by $138.

**Cheapest pack on a 10 A or larger charger: Power Queen Group 31 or LiThink Group 24.** Power Queen is $239.84 with our code. LiThink is $249.99 with a 150 A limit. Redodo is a few dollars less at $234, but should not hold the budget slot until its 10 A versus 15 A conflict is settled.

**Around 300Ah: BLUETTI B1232 ($499), or WattCycle 314Ah Mini ($419.99) on price.** Ray at Love Your RV [tested the B1232's heating and tore it down, giving it "high marks"](https://www.loveyourrv.com/bluetti-b1232-lifepo4-battery-review-314ah-with-self-heating/) on a free sample, with no figure in the text. It is limited to 140 A continuous. WattCycle is cheaper and rated for 200 A†, but no source gives its heater's start current.

*Commission note for the writer: Renogy, BLUETTI, Power Queen, LiThink, Redodo, LiTime, Vatrer, WattCycle and Sun Gold Power are program brands. Epoch, Battle Born, SOK, Dakota and Enjoybot are not. Moving first place from Epoch to Renogy moves it to a brand that pays us, so the page should show the reason beside the pick.*

## Sixteen 100Ah candidates, priced on December 30

Rated energy is 1,280 Wh (12.8 V × 100 Ah) except Epoch at 1,344 Wh. Link prices come from the brief.

| Model | Store price and stock, 12-30 | Our link price† | Store price per Wh | Why it loses, or wins |
|---|---|---|---|---|
| **[Renogy Core Mini DuoHeat](https://www.renogy.com/products/duoheat-tech-core-mini-12v-100ah-lithium-iron-phosphate-battery)** | $356.99, in stock | $329.99, automatic cart discount | 356.99 ÷ 1,280 = $0.279 | **Best overall.** Needs more than 10 A per battery |
| **[BLUETTI B1210](https://www.bluettipower.com/products/lifepo4-lithium-batteries)** | $249.00, available, 2-5 business days | $236.55, DEALECTRIC | 249 ÷ 1,280 = $0.195 | **Best for small solar and value.** No heater wattage published |
| [LiThink Group 24, 150 A](https://www.lithink.com/products/12v-100ah-group-24-lifepo4-battery) | $249.99, in stock | $249.99, no code | 249.99 ÷ 1,280 = $0.195 | Maker's warm-up is 70-90 min from 14°F |
| [Power Queen Group 31](https://ipowerqueen.com/products/products-power-queen-12v-100ah-self-heating-lifepo4-battery) | $255.14, in stock | $239.84, PQ6% | 255.14 ÷ 1,280 = $0.199 | Needs 10 A; charging waits for 50°F† |
| [Redodo Self-Heating](https://www.redodopower.com/products/self-heating-redodo-12v-100ah-lithium-battery) | $259.99, in stock | $234.00, DLECT10 | 259.99 ÷ 1,280 = $0.203 | Start current disputed, possibly the highest here |
| [Power Queen Dual-Mode Group 24](https://ipowerqueen.com/products/12v-100ah-dual-mode-self-heating-group24-lifepo4-battery) | $272.15, in stock | $255.83, PQ6% | 272.15 ÷ 1,280 = $0.213 | **Best for app preheat**, which spends stored charge |
| [Enjoybot Group 24](https://www.enjoybot.com/products/12v-100ah-group24-lifepo4-lithium-battery-self-heating) | $289.00, in stock | none | 289 ÷ 1,280 = $0.226 | No heater power or minimum current stated |
| [Sun Gold Power 100Ah](https://sungoldpower.com/products/12v-100ah-lifepo4-deep-cycle-lithium-battery-bluetooth-self-heating) | $295.00, in stock | $295.00, no code | 295 ÷ 1,280 = $0.230 | No heater power or minimum current stated |
| [Vatrer Group 24 heated](https://vatrerpower.com/products/12v-100ah-self-heating-lithium-battery) | $299.99 (list $369.99), in stock | $285.00, DEALECTRIC5 | 299.99 ÷ 1,280 = $0.234 | No minimum current stated for the 100Ah |
| [SOK SK12V100H](https://sokbattery.com/12v-battery.html) | $369.00 (regular $630), add to cart shown | none | 369 ÷ 1,280 = $0.288 | SOK's documents disagree on heater power, 60 W or 40 W |
| [Renogy Reserve Mini Smart 100Ah](https://www.renogy.com/products/reserve-mini-smart-12v-100ah-lifepo4-battery) | $399.99, in stock | not in brief | 399.99 ÷ 1,280 = $0.312 | Dearer than DuoHeat, no named test found |
| [LiTime LiHeat Group 24](https://www.litime.com/products/12v-100ah-group-24-bluetooth-self-heating-battery) | $409.99, in stock | $369.00, DEALECTRIC8 | 409.99 ÷ 1,280 = $0.320 | Same idea as Power Queen Dual-Mode for $138 more |
| [Epoch 105Ah Essential](https://www.epochbatteries.com/products/12v-105ah-heated-bluetooth-lifepo4) | $549.00, in stock | none | 549 ÷ 1,344 = $0.408 | $300 more than BLUETTI; no wattage or warm-up time |
| [Renogy Pro 100Ah](https://www.renogy.com/products/12v-100ah-pro-smart-lithium-iron-phosphate-battery-w-bluetooth-self-heating-function) | **$579.99 here; $629.99 on [the 100/200Ah page](https://www.renogy.com/products/pro-renogy-12v-100ah-200ah-smart-lifepo4-battery-w-bluetooth-self-heating)**, in stock | $569.99, automatic cart discount | 579.99 ÷ 1,280 = $0.453 | Slower than Renogy's cheaper DuoHeat; [no series wiring](https://www.batterytrail.com/posts/lifepo4-rv-battery-spec-database/) |
| [Dakota Lithium Group 24](https://dakotalithium.com/products/12v-100ah-lifepo4-deep-cycle-battery-group-24) | $599.00 (list $699), in stock | none | 599 ÷ 1,280 = $0.468 | [Its FAQ](https://dakotalithium.com/faq/will-cold-weather-affect-my-battery/) gives no heater temperature, watts or power source |
| [Battle Born BB10012H kit](https://battlebornbatteries.com/products/100ah-12v-lifepo4-heated-battery-kit) | $999.00 (regular $1,149), in stock | none | 999 ÷ 1,280 = $0.780 | Highest price, and heats from its own charge |

### Heater behavior on one basis

| Model | Heater on / off | Cells charge again | Heater power | Weight | Cycle claim |
|---|---|---|---|---|---|
| [Renogy DuoHeat](https://eu.renogy.com/cdn/shop/files/12V_100Ah_Self-Heating_Mini_Battery_UM.pdf) | below 41°F / above 50°F | 41°F | 110 W | 21.38 lb | 5,000 at 80% depth |
| [BLUETTI B1210](https://cdn.shopify.com/s/files/1/0699/1026/6153/files/B1210_User_Manual.pdf) | below 32°F, holds near 77°F† | above 36°F | not published | 24.25 lb | 6,000 to **70%** capacity |
| [LiThink Group 24](https://lithink.com/products/12v-100ah-group-24-lifepo4-battery) | start point not given / 50°F† | 41°F | 8 A, about 102 W | 22.7 lb | 4,000+, no depth given |
| [Power Queen Group 31](https://www.ipowerqueen.com/products/products-power-queen-12v-100ah-self-heating-lifepo4-battery) | below 41°F / 50°F† | 50°F† | 100 W | omitted | 4,000+ at 100% depth |
| [Power Queen Dual-Mode](https://hullside.co/2026/11/27/power-queen-self-heating-group-24-marine-lithium-battery/) | 41°F / 50°F | 50°F | omitted | omitted | omitted |
| [Redodo](https://www.redodopower.com/products/self-heating-redodo-12v-100ah-lithium-battery) | below 32°F / 41°F | above 41°F | **100 W total, two pads** | 23.32 lb | 4,000 at 100% depth |
| [Sun Gold Power 12 V series](https://cdn.shopify.com/s/files/1/0323/4090/2025/files/12V24V_LiFePO4_BatteryInstruction-20260717.pdf) | 33.8°F / 42.8°F | above 41°F | omitted | omitted | omitted |
| [SOK SK12V100H](https://cdn.shopify.com/s/files/1/0510/6148/9855/files/SK12V100H_SK12V206H.pdf) | below 32°F / omitted | 41°F | 60 W, or [40 W in its FAQ](https://cdn.shopify.com/s/files/1/0510/2800/0922/files/SOK_FAQ_8b44b7a1-9e28-418d-a1f9-04e484e8b8a9.pdf) | 28.2 lb ([27 lb at a dealer](https://invertersrus.com/product/sok-sk12v100h/)) | 4,000-8,000, no depth given |
| [LiTime LiHeat](https://www.litime.com/products/12v-100ah-group-24-bluetooth-self-heating-battery) | -4 to 41°F / 50°F† | 50°F† | 100 W† | 22.71 lb† | 4,000+ at 100% depth |
| [Epoch 105Ah](https://cdn.shopify.com/s/files/1/0251/0484/2798/files/Epoch_12105A-H_User_Manual_Letter-3-1.pdf?v=1790661458) | 32°F / 41°F | 41°F | not published | [22 lb](https://cdn.shopify.com/s/files/1/0592/6269/7526/files/12105A-H_User_Manual.pdf) | over 4,000 at 80% depth |
| [Renogy Pro 100Ah](https://www.renogy.com/products/12v-100ah-pro-smart-lithium-iron-phosphate-battery-w-bluetooth-self-heating-function) | below 41°F / above 50°F | [charging at 39°F in a test](https://www.renogy.com/blogs/user-story/renogy-pro-battery-extreme-testing-review) | omitted | [26.9 lb](https://www.batterytrail.com/posts/lifepo4-rv-battery-spec-database/) | 5,000 at 80% depth |
| [Battle Born](https://battlebornbatteries.com/cdn/shop/files/BB10012_Data_Sheet.pdf) | [35°F / 45°F](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf) | about 25°F | 28 W | 31 lb | 3,000-5,000, no depth given |

"Omitted" means the figure is listed in the last section and should be left off the page. Vatrer's 100Ah pages refused access. The 32°F, 41°F and "more than 10 A" figures are from the [300Ah manual](https://cdn.shopify.com/s/files/1/0591/7523/9838/files/Vatrer_12V_300Ah_Self-Heating_Lithium_Battery.pdf?v=1793761370) and must not be moved to the 100Ah. Cycle claims do not share a basis: BLUETTI's 6,000 runs to 70% capacity, so it reads higher than claims measured to 80%.

### Larger batteries, if the page covers them

| Model | Store price, 12-30 | Our link price† | Price per kWh | Heater minimum |
|---|---|---|---|---|
| [WattCycle 314Ah Mini self-heating](https://www.wattcycle.com/products/wattcycle-12v-314ah-mini-self-heating-bluetooth-lifepo4-battery) | $419.99, in stock | $419.99 | 419.99 ÷ 4.019 = $104 | omitted |
| [BLUETTI B1232 314Ah](https://www.bluettipower.com/products/bluetti-b1232-lifepo-battery-12-8-v-314-ah) | $499.00, in stock | $474.05 | 499 ÷ 4.019 = $124 | omitted |
| [LiThink 334Ah Mini Pro](https://www.lithink.com/products/12v-334ah-mini-pro-lifepo4-battery) | $599.99, in stock | $599.99 | 599.99 ÷ 4.275 = $140 | [10 A](https://cdn.shopify.com/s/files/1/0672/3665/9266/files/12V_334Ah_mini_pro_manual.pdf.pdf?v=1779935391) |
| [Vatrer 300Ah](https://vatrerpower.com/products/vatrer-12v-300ah-bluetooth-lifepo4-lithium-battery-with-self-heating-200a-bms-supports-low-temp-charging-4-f-5000-cycles-2560w-power) | $629.99 (list $999.99), in stock | $598.50 | 629.99 ÷ 3.84 = $164 | [above 10 A](https://cdn.shopify.com/s/files/1/0591/7523/9838/files/Vatrer_12V_300Ah_Self-Heating_Lithium_Battery.pdf?v=1793761370) |
| [LiTime LiHeat 320Ah Mini](https://www.litime.com/products/12v-320ah-mini-smart-self-heating-lithium-battery) | $859.99, in stock | $774.00 | 859.99 ÷ 4.096 = $210 | [15 A](https://cdn.shopify.com/s/files/1/0667/7220/5788/files/LiTime_12.8V_320Ah_Smart_Self_Heating_Battery_-_User_Manual_b3c1c65d-5f53-4339-9f3f-e7c5ad0dbab4.pdf?v=1769672851)‡ 12-13 |
| [Renogy Reserve Mini 200Ah](https://www.renogy.com/products/reserve-mini-smart-12v-200ah-300ah-lifepo4-battery) | $749.99, in stock | $649.99 | 749.99 ÷ 2.56 = $293 | [15 A](https://cdn.shopify.com/s/files/1/0631/0137/0483/files/RBT-L12200-C1-G1_12.8V_200_314Ah_Mini_Smart_Battery__UM_A0.pdf?v=1791618183) |
| [Epoch 300Ah Essential](https://www.epochbatteries.com/products/12v-300ah-group-31-lithium-battery) | $1,249.00, in stock | none | 1,249 ÷ 3.84 = $325 | omitted |

## Warming up costs hours, or a third of the battery

The arithmetic separates three designs that all sell as "self-heating". Charger-only packs spend nothing while parked. Dual-mode packs can spend 9% to 20% of a charge on one deep-cold preheat. Battle Born's heater can drain the battery while it sits. Its data sheet lists [31.87 Ah per 24 hours at 15°F and 23.72 Ah at 20°F](https://battlebornbatteries.com/cdn/shop/files/BB10012_Data_Sheet.pdf), and its guide says to [always disconnect the heater for storage](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf). **This drain is the best second fact for the page**: it is a maker's figure, and no rival page read states it.

| Figure | Arithmetic | Result | Basis |
|---|---|---|---|
| Battle Born heater, one day at 15°F | 31.87 Ah × 12.8 V | 408 Wh, 32% of 1,280 Wh | [Maker data](https://battlebornbatteries.com/cdn/shop/files/BB10012_Data_Sheet.pdf) |
| Battle Born, full to empty at 15°F, no load | 100 Ah ÷ 31.87 Ah per day | 3.1 days | Maker data |
| Battle Born at 0°F, uninsulated | 1.8 A × 48 h | 86 Ah | [Maker's current and "roughly 48 hours"](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf) |
| LiTime, -4°F to 50°F | 100 W × 100 to 150 min ÷ 60 | 167 to 250 Wh | [Maker claim](https://www.litime.com/products/12v-100ah-group-24-bluetooth-self-heating-battery)† |
| LiTime, share of battery if heated from the cells | 167 to 250 ÷ 1,280 | 13% to 20% | Maker claim† |
| LiThink, -4°F to 50°F | 8 A × 12.8 V × 100 to 150 min ÷ 60 | 171 to 256 Wh | [Maker claim](https://lithink.com/products/12v-100ah-group-24-lifepo4-battery) |
| Power Queen preheat from -4°F | 100 W × 70 to 100 min ÷ 60 | 117 to 167 Wh, 9% to 13% | [Time from the marine Group 24](https://www.ipowerqueen.com/products/power-queen-12v-100ah-group24-dual-purpose-marine-lithium-battery), watts from the Group 31 |
| LiTime cost per Wh left after one worst-case preheat | 409.99 ÷ (1,280 − 250) | $0.398 | Maker claim† |
| Source power for a 10 A minimum | 10 A × 14.4 V | 144 W at the battery | Arithmetic |
| 100 W panel, best case | 100 W ÷ 14.4 V | 6.9 A (Mansson saw about 5 A) | [Observed figure](https://thegardenhabit.com/vatrer-300ah-review/) |
| Two DuoHeat packs in parallel | 2 × more than 10 A | more than 20 A | [Per-battery rule](https://eu.renogy.com/cdn/shop/files/12V_100Ah_Self-Heating_Mini_Battery_UM.pdf) |
| Epoch heater power at 0.5 A | 0.5 A × 14.4 V | 7.2 W | Arithmetic |
| Epoch, -4°F to 41°F at 0.5 A, ignoring heat loss | 65 Wh ÷ 7.2 W | about 9 h at best | **Our estimate** |
| Current to hold 41°F in -4°F air | 1.2 W/°C × 25°C ÷ 14.4 V | about 2.1 A | **Our estimate** |
| Lifetime cost, DuoHeat | 356.99 ÷ (1.28 kWh × 80% × 5,000) | $0.070 per kWh | Maker cycle claim |
| Lifetime cost, Power Queen Group 31 | 255.14 ÷ (1.28 kWh × 4,000) | $0.050 per kWh | Maker cycle claim |
| Lifetime cost, Epoch | 549 ÷ (1.344 kWh × 80% × 4,000) | $0.128 per kWh | Maker cycle claim |

The two estimates explain why Epoch should lose the top spot. The 65 Wh uses a [measured specific heat of 932.5 J/kg/K for a LiFePO4 cell](https://www.mdpi.com/1996-1073/11/5/1243) applied to a 10 kg battery. The loss rate of 1.2 W/°C is inferred from Battle Born's daily draw. At 7 W an uninsulated battery would settle only about 11°F above the air, so in deep cold it would never reach Epoch's 41°F restart. **Print "0.5 A switches the heater on", never "0.5 A warms the battery".** The same limit applies to BLUETTI near 1 A. Both need several amps to be useful in deep cold, which a 100 W panel in good sun can supply.

### Named cold tests

| Battery | Tester and date | Result |
|---|---|---|
| Renogy DuoHeat 100Ah | [Shari Galiardi and David Hutchison](https://freedominacan1957.blogspot.com/2025/11/winter-adventures-made-easy-how-self.html), 2025-11-03 | 11-20 min to pass 32°F, four runs |
| Renogy Pro 100Ah | [Same testers, Renogy blog](https://www.renogy.com/blogs/user-story/renogy-pro-battery-extreme-testing-review), 2024-06-06 | 14.7°F to 39°F in 64 min, then 38 min to 51°F |
| Vatrer 300Ah | [Marc Mansson](https://thegardenhabit.com/vatrer-300ah-review/), 2026-10-29 | About 21°F to 41°F in about 45 min on 30 A; never started at about 5 A |
| Renogy Pro S1 120Ah | [Jason Eddy, Renogy beta tester](https://www.renogy.com/blogs/user-story/renogy-pro-s1-battery-cold-weather-test-report), 2025-11-10 | 34°F to 41°F in 12 min at about 35.5 A |
| RELiBATT 100Ah (2022 model, context only) | [Ray, Love Your RV](https://www.loveyourrv.com/relibatt-lithium-battery-review-self-heating-for-low-temp-charging/), 2022-05-11 | 14°F to 41°F in about 30 min |

Do not rank these against each other, because starting points, sources and sensor positions differ. No named cold test was found for the Epoch 105Ah, BLUETTI B1210, Redodo, LiTime LiHeat, Power Queen, LiThink, Vatrer 100Ah or Battle Born. [Techtest's 107.7 Ah Redodo result](https://techtest.org/?p=67612) is for the unheated battery and must not be attached to the heated one.

## What the current page gets wrong

| Current page | Correction |
|---|---|
| Best pick is Epoch because its heater starts on 0.5 A | Lead with DuoHeat (above 10 A) and BLUETTI (small solar). Keep 0.5 A as a switch-on figure with the 7 W caveat |
| DuoHeat is absent | Add it: our record is `renogy-core-mini-12v-100ah-duoheat` |
| Battle Born needs "a connected charge source" | The [2025 guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf) describes it running about 48 hours with "no external charging". The maker's [academy article](https://battlebornbatteries.com/blogs/academy/how-battle-born-heated-batteries-work-the-battle-born-educational-series) says it starts when a charge source is present. Show both. It also needs a [heat-enable jumper fitted](https://battlebornbatteries.com/blogs/academy/how-to-wire-integrated-battery-heating-and-heat-enable-the-battle-born-educational-series) |
| Redodo has "two 100 W heating pads" | 100 W in total across two pads |
| Redodo shows no minimum current | Add it once 10 A or 15 A is settled. Until then, drop it as the budget pick |
| BLUETTI "gives no minimum current" | True of the US store, but the [B1210 manual](https://www.manualslib.de/manual/1464555/Bluetti-B1210.html?page=17) says above 1 A |
| Renogy Pro's 4 A credited to BatteryTrail and CompareFoundry | Credit [Renogy's own listing](https://www.renogy.com/products/12v-100ah-pro-smart-lithium-iron-phosphate-battery-w-bluetooth-self-heating-function) |
| Renogy Pro at $629.99 | The linked URL's feed gives $579.99. Confirm the variant and cart |
| LiTime row gives only the heating range | Add that charging waits for 50°F†. LiTime describes Energy-efficient mode as [balancing charger and battery power](https://www.litime.com/pages/liheat_dual-heating-tech), not cells alone |
| Epoch price dated 2026-11-21 with a Black Friday code | $549, read 2026-12-30. Drop the expired offer |
| Title names Redodo, Vatrer and LiTime | None of the three is a recommended pick |

Two smaller points. ChatGPT's $368.99 LiTime card in the 2026-11-08 chat (saved in the brief) named a Group 24 battery without "self heating"; [the heated model is $409.99](https://www.litime.com/products/12v-100ah-group-24-bluetooth-self-heating-battery), so the page should say which LiTime has the heater. Our catalog also holds two records each for the Power Queen Group 31, the Vatrer 300Ah and the WattCycle 314Ah heated battery, so use one of each.

### Where the researchers disagree

| Point | Versions | How this report treats it |
|---|---|---|
| Redodo minimum current | 15 A (store spec table 12-19, Off Grid Ninja 12-30) or about 10 A (our record 12-28) | Unresolved. 15 A has better support |
| Which fact leads | Start current, DuoHeat timing, or Battle Born drain | Start current, because it applies to every buyer |
| Epoch's rank | First on low trigger, or behind DuoHeat on speed and price | Behind. The trigger is not a warm-up rate |
| Epoch manual | One copy states 0.5 A; [another copy](https://cdn.shopify.com/s/files/1/0592/6269/7526/files/12105A-H_User_Manual.pdf) gives no trigger | Use V02 (September 2026). [Current Connected](https://www.currentconnected.com/product/12v-105ah-group-24-heated-bluetooth-lifepo4-battery) agrees |
| Battle Born draw | 28 W on the data sheet; 1.8 A, about 23 W, in the guide | Print the 24-hour Ah figures instead |
| Vatrer 300Ah minimum | Above 10 A in the manual; above 5 A and above 10 A in the product FAQ‡ (12-13) | Above 10 A, supported by Mansson's failed 5 A test |
| LiTime warm-up from -4°F | 100-150 min†, or [150 and 70-100 min in one LiTime post](https://www.litime.com/blogs/compare-batteries/litime-self-heating-vs-low-temperature-protection-series) | 100-150 min, labelled a maker claim |

## Figures to re-read or leave off

The brand stores rate-limited this machine or refused it, so several figures rest on store feeds, records or earlier reads.

**Re-read before publishing**

| Figure | Why |
|---|---|
| Redodo minimum current | Decides whether it can be the budget pick |
| BLUETTI "above 1 A" | From a manual on a German site and an unattributed copy. Ask whether it is the heater's own minimum |
| BLUETTI B1210 continuous discharge current | Not captured, and needed for anyone running an inverter |
| DuoHeat manual figures | From Renogy's EU-hosted manual for RBT12100LFP-H. Match it to the US variant |
| DuoHeat $329.99 cart price | Last read 12-28 |
| Renogy Pro price | $579.99 or $629.99 by URL, $569.99 in the cart (12-28) |
| Power Queen Group 31 minimum and 50°F restart | Read 12-19 and 12-28 |
| LiTime 10 A, 20%, 100 W and 50°F | Read 12-28; the 10 A and 20% figures also at CompareFoundry 12-30 |
| All codes and link prices | Not re-tested here. Redodo's automatic 5% offer ends 2027-01-04 |

**No usable source, so leave it off the page**

| Looked for | Where |
|---|---|
| Heater wattage for Epoch 105Ah, BLUETTI B1210, Vatrer 100Ah and Renogy Pro 100Ah | Manuals, stores and search (Renogy gives 85 W for the 200Ah only) |
| Warm-up time for Epoch, BLUETTI B1210, Redodo and Vatrer 100Ah | Manuals, stores and search |
| Minimum current for Vatrer 100Ah, Sun Gold Power, SOK, Enjoybot, Dakota and WattCycle's heated packs | Manuals and store pages |
| Power Queen weights; heater watts for the Dual-Mode | Store feed |
| Battle Born draw at 25°F | The sheet prints 20.79 Ah, but its own cycle times give 24 ÷ (3.19 + 7.75) × 6.71 = 14.7 Ah. Do not print it |
| Snippet-only figures: Vatrer 90 W, Redodo about 150 min, DuoHeat "about 60 minutes from -22°F" | Seen only in search results |
| Whether other brands' minimum is per battery in a parallel bank | Only Renogy states it |

## Conclusion

"Self-heating" describes a feature that depends on the charger as much as on the battery. The useful question for a shopper is how many amps will reach the battery on a cold morning, and the answer picks the product: above 10 A buy DuoHeat, below it buy BLUETTI, and with nothing connected use a dual-mode pack. The page can open with that question and stay correct even as prices move.

The weakest link is independent evidence. Among the 100Ah models on sale here, only Renogy's have timed tests, and those testers have ties to Renogy. One cold test of a B1210 on a 100 W panel would settle whether the $249 battery deserves first place, and no rival page read has run one.
