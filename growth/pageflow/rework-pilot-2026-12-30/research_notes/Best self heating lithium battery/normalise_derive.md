# Best self-heating lithium battery: Normalise (A) and Derive (B)

All reads are dated 2026-12-30 unless a line says otherwise. US stores, USD.

**How to read the source labels**
- **[opened]**: I opened the page, PDF or the store's own product feed today and saw the figure.
- **[feed]**: opened today through the store's public product feed (`tools/storecheck.py` / `search/suggest.json`), because the HTML product pages answered HTTP 429. The link is the product page the feed belongs to.
- **[record]**: from Dealectric's own product record, read from the maker's page on 2026-12-28. I could not re-open the page today. Re-check before printing as "read today".
- **[snippet only]**: seen only in a search summary. Not usable as a page fact until someone opens it.

## Per model: how does each heater behave, on one basis?

### Takeaway
The "self-heating" label covers three designs: heat from the charger only, heat from charger or cells (LiTime, Power Queen dual-mode), and heat from the cells whenever it is cold (Battle Born). The real split is heater power and when charging restarts: 28 W to 110 W, and 25°F to 50°F.

### Cited Findings

**Angle A. Heater table (12 V, about 100 Ah)**

| Model | Heater on / off | Heater power | Charger current needed | Powered by | Charge cutoff / restart | Weight |
|---|---|---|---|---|---|---|
| LiTime LiHeat G24 | -4 to 41°F / 50°F [record] | 100 W [record] | 10 A in Regular mode [record] | Charger; or cells above 20% charge [record] | 32°F / charging starts at 50°F [record] | 22.71 lb [record] |
| Power Queen G24 dual-mode | below 41°F [feed] / 50°F [record] | not on the feed | 10 A [record] | Charger; app preheat from cells above 20% [record] | starts at 50°F [record] | see Gaps |
| Power Queen G31 | below 41°F [feed] / 50°F [record] | 100 W [feed] | 10 A [record] | Charger [record] | starts at 50°F [record] | see Gaps |
| LiThink G24 | see note / 50°F [record] | 8 A heating current [feed] | 10 A [feed] | Charger [record] | 32°F / 41°F [feed] | 22.7 lb [feed] |
| Redodo 100Ah | below 32°F / 41°F [feed] | 100 W, two pads [feed] | about 10 A [record] | Charger [record] | 32°F / above 41°F [feed] | 23.32 lb [feed] |
| Renogy Core Mini 100Ah DuoHeat | below 41°F / above 50°F [opened, EU manual] | 110 W [opened, EU manual] | above 10 A per battery [opened, EU manual] | Charge current [opened, EU manual] | 32°F / 41°F [opened, EU manual] | 21.38 lb [opened, EU manual] |
| Renogy Pro 100Ah | below 41°F / above 50°F [feed] | not on the 100Ah feed | above 4 A per battery [feed] | Charge current [feed] | see Gaps | see Gaps |
| Epoch 105Ah Essential | below 32°F / 41°F [opened, retailer] | not published | 0.5 A [opened, retailer] | Charger only [opened, retailer] | 32°F / 41°F [opened, retailer] | 22 lb [opened, manual] |
| Battle Born BB10012H | about 35°F / about 45°F [opened] | 28 W (data sheet); about 1.8 A (guide) [opened] | none: runs off the cells once the jumper is fitted [opened] | Its own cells [opened] | charges from 25°F up [opened] | 31 lb [opened] |
| SOK SK12V100H | below 32°F while charging [opened] | 60 W / 4 A (spec sheet); 40 W (FAQ) [opened] | not stated | Charger, not battery [opened] | restarts at 41°F [opened] | 28.2 lb [opened] |
| BLUETTI B1210 | below 32°F, holds near 77°F [record] | not published | above 1 A [opened, manual] | Charger connected [opened, manual] | below 30°F / above 36°F [opened, manual] | 24.25 lb [opened, manual] |

LiThink note: the Group 24 feed says only "in cold conditions" for the start point.

Sources for the table:
- LiTime LiHeat 12V 100Ah G24: dual mode, 4,000+ cycles at 100% DoD, $409.99 [feed] — [LiTime product page](https://www.litime.com/products/12v-100ah-group-24-bluetooth-self-heating-battery). Heater watts, 10 A, 20% and 50°F are [record] for the same URL.
- LiTime "Regular Mode: The heating system draws power only from the external charger"; Energy-efficient mode uses charger and battery; switches to charging at about 10°C (50°F) [opened] — [LiTime LiHeat page](https://www.litime.com/pages/liheat_dual-heating-tech)
- Power Queen dual-mode: automatic heating below 41°F or manual app preheat, $272.15 [feed] — [Power Queen G24](https://www.ipowerqueen.com/products/12v-100ah-dual-mode-self-heating-group24-lifepo4-battery)
- Power Queen G31: "100W Heated Lithium Pad", heating below 41°F, 30 to 100 minutes, over 4,000 cycles at 100% DoD, $255.14 [feed] — [Power Queen G31](https://www.ipowerqueen.com/products/products-power-queen-12v-100ah-self-heating-lifepo4-battery)
- LiThink G24: 10 A minimum, 8 A heating current, 32°F stop, 41°F restart, 150 A BMS, 4,000+ cycles (no DoD given), $249.99 [feed] — [LiThink G24](https://lithink.com/products/12v-100ah-group-24-lifepo4-battery)
- Redodo: 100 W dual pads, on below 32°F, off at 41°F, discharge stops below -4°F, 100 A BMS, 4,000 cycles at 100% DoD, $259.99 [feed] — [Redodo self-heating](https://www.redodopower.com/products/self-heating-redodo-12v-100ah-lithium-battery)
- Renogy Core Mini heated, model RBT12100LFP-H: 110 W, above 10 A, on below 41°F, off above 50°F, discharge from -4°F, 5,000 cycles at 80% DoD [opened]. This is the EU-hosted manual; the US product page returned 429 — [Renogy manual PDF](https://eu.renogy.com/cdn/shop/files/12V_100Ah_Self-Heating_Mini_Battery_UM.pdf)
- Renogy Pro 100Ah: "stable charge current greater than 4A for each battery", on below 41°F, off above 50°F, 5,000 cycles at 80% DoD [feed] — [Renogy Pro 100Ah](https://www.renogy.com/products/12v-100ah-pro-smart-lithium-iron-phosphate-battery-w-bluetooth-self-heating-function)
- Epoch: "Below 32°F (0°C), the BMS pauses charging and sends the charger's current to internal heating pads"; charging resumes at 41°F; 0.5 A from the charger; "never draws on stored energy"; 4,000 cycles, 11-year warranty, $549 [opened, retailer] — [Current Connected](https://www.currentconnected.com/product/12v-105ah-group-24-heated-bluetooth-lifepo4-battery)
- Epoch manual: 105 A max discharge, 100 A max charge, 1.34 kWh, over 4,000 cycles at 80% DoD. It names the heater but gives no watts, trigger or time [opened] — [Epoch 12105A-H manual](https://cdn.shopify.com/s/files/1/0592/6269/7526/files/12105A-H_User_Manual.pdf)
- Battle Born data sheet: 28 W continuous draw when enabled, charge range 25°F to 135°F, discharge from -4°F, 100 A continuous, 3,000 to 5,000 cycles, 31 lb [opened] — [BB10012 data sheet](https://battlebornbatteries.com/cdn/shop/files/BB10012_Data_Sheet.pdf)
- Battle Born heating guide Rev 002 (2025-07-22): on below about 35°F, off above about 45°F, about 1.8 A, "All of the power used for the internal heating function is within the battery" [opened] — [Heating guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf)
- SOK spec sheet: 60 W pad, 4 A, charging recovers at 41°F, 12V systems only, 7-year warranty, "4000-8000 cycles" with no DoD [opened] — [SOK H-series sheet](https://cdn.shopify.com/s/files/1/0510/6148/9855/files/SK12V100H_SK12V206H.pdf)
- SOK FAQ (a dealer copy): 100Ah packs draw 40 W; "The heating pad gets power from the charger, not the battery" [opened]. **Conflicts with the 60 W sheet** — [SOK FAQ PDF](https://cdn.shopify.com/s/files/1/0510/2800/0922/files/SOK_FAQ_8b44b7a1-9e28-418d-a1f9-04e484e8b8a9.pdf)
- BLUETTI B1210 manual: charging at -4°F needs "a charger connected and charging current above 1 A"; cell protection below 30°F, recovery above 36°F; 6,000 cycles to **70%** capacity at 0.5C [opened] — [B1210 manual](https://cdn.shopify.com/s/files/1/0699/1026/6153/files/B1210_User_Manual.pdf)

**Other named models**
- WattCycle 12V 100Ah 1200CCA (a cranking model): heats below 32°F until 41°F, over 6,000 cycles at 80% DoD, $399.99 [feed] — [WattCycle](https://www.wattcycle.com/products/wattcycle-12v-100ah-1200cca-marine-cranking-battery-with-bluetooth)
- Ampere Time 12V 100Ah self-heating: out of stock; its page sends buyers to LiTime. On at -20 to 5°C, off at 10°C [feed] — [Ampere Time](https://amperetime.com/products/ampere-time-12v-100ah-lithium-battery-with-self-heating-low-temperature-charging-20-c)
- Dakota: its cold-weather FAQ gives no heater temperature, watts or power source [opened] — [Dakota FAQ](https://dakotalithium.com/faq/will-cold-weather-affect-my-battery/)

**Angle A. Cycle claims do not share a basis**
- At 80% DoD: Renogy Pro and Core Mini 5,000; Epoch over 4,000 (sources above). LiTime 6,000 at 80% DoD and 4,000 at 100% DoD, stated for its 12V 100Ah range [feed] — [LiTime 100Ah range](https://www.litime.com/products/12v-100ah-batteries)
- At 100% DoD: LiTime, Power Queen G31 and Redodo 4,000 (sources above).
- BLUETTI's 6,000 runs to 70% remaining capacity, not 80%, so it reads higher than the others. LiThink and SOK give no DoD, and Battle Born's sheet does not tie its 3,000 to 5,000 to one.

### Inferences
- The makers that wait for 50°F (LiTime, Power Queen) heat 9°F further than those that restart at 41°F (Redodo, Epoch, SOK).
- **Correction for our current page:** it says Battle Born needs "a connected charge source". The maker's guide says the heater runs off the cells once the jumper is fitted, with no charger mentioned as a condition. It also says to disconnect the heater for storage.

### Gaps
- Epoch, BLUETTI: no heater wattage in the manuals I opened. Renogy Pro 100Ah: none on its feed; Renogy gives 85 W for the 200Ah model.
- Vatrer: every page returned 403. A 90 W pad, on at 32°F and off at 41°F, are [snippet only].
- Timeusb: search found no self-heating 100Ah model; its store feed returned 404.
- Power Queen weights, Renogy Pro charge cutoff and weight: not on the pages I could open.
- Per-model warranty beyond Epoch (11 years), SOK (7), Battle Born (10, store feed) was not re-read today. Our records show 5 years for LiTime, Power Queen, Redodo and BLUETTI.

## Derived: what does warming from -4°F cost in minutes and Wh?

### Takeaway
A 100 W heater takes about 1¼ to 2½ hours and 117 to 256 Wh to go from -4°F to 50°F, by the makers' own times. That is 9% to 20% of a 100Ah battery each time if it comes from the cells. Battle Born publishes a daily figure: 31.87 Ah at 15°F, about a third of the battery per day.

### Cited Findings

**Makers' stated times**
- LiThink G24: 100 to 150 min from -4°F, 70 to 90 min from 14°F, at 8 A heating current [feed] — [LiThink G24](https://lithink.com/products/12v-100ah-group-24-lifepo4-battery)
- LiTime LiHeat G24: 100 to 150 min from -4°F, 70 to 90 min from 14°F [record, 2026-12-28]. LiTime's blog contradicts itself on its self-heating series: about 150 min in one place and 70 to 100 min in another, both from -4°F [opened] — [LiTime comparison post](https://www.litime.com/blogs/compare-batteries/litime-self-heating-vs-low-temperature-protection-series)
- Power Queen: 70 to 100 min at -4°F, 30 to 60 min at 14°F, stated on its G24 dual-purpose marine model [feed] — [Power Queen marine G24](https://www.ipowerqueen.com/products/power-queen-12v-100ah-group24-dual-purpose-marine-lithium-battery). The same -4°F time is in our record for the dual-mode G24.
- Battle Born: 2 to 4 hours before a cold-soaked battery accepts a charge [opened] — [Heating guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf)
- Renogy Pro **200Ah**: about 8°C per hour at 85 W (6 A) [feed] — [Renogy Pro 200Ah](https://www.renogy.com/products/12v-200ah-pro-smart-lithium-iron-phosphate-battery-w-bluetooth-self-heating-function)
- RELiON LT series: about 1 to 1½ hours, taking 5 to 15 A from the charger [opened, distributor] — [Del City blog](https://blog.delcity.net/relions-lithium-batteries-for-cold-weather-performance)

**Battle Born's published heater draw (the strongest data here)**
- At 15°F: 5.01 h on, 2.92 h off, 10.53 Ah per cycle, **31.87 Ah per 24 h**. At 20°F: **23.72 Ah per 24 h** [opened] — [BB10012 data sheet, page 4](https://battlebornbatteries.com/cdn/shop/files/BB10012_Data_Sheet.pdf)
- At 0°F with no insulation the heater runs continuously, about 48 hours to low-voltage disconnect with no load or charging [opened] — [Heating guide](https://battlebornbatteries.com/wp-content/uploads/2022/10/Integrated-Heating-Instruction-Guide_Rev002_7.22.25-compressed.pdf)
- **Do not print the 25°F figure (20.79 Ah).** It does not match its own row: 24 ÷ (3.19 + 7.75) × 6.71 = 14.7 Ah. The 15°F and 20°F rows do check out.

**Named hands-on test**
- Shari Galiardi, Freedom in a Can, 2025-11-03, Renogy DuoHeat: four freeze-thaw runs took 11 to 20 min to pass 32°F. Start temperatures are not given, and the post carries Renogy affiliate links [opened] — [Freedom in a Can](https://freedominacan1957.blogspot.com/2025/11/winter-adventures-made-easy-how-self.html)

**Angle B. Arithmetic, one line each (makers' inputs only)**

| Figure | Arithmetic | Result |
|---|---|---|
| LiTime G24, -4°F to 50°F | 100 W × 100 to 150 min ÷ 60 | 167 to 250 Wh |
| LiThink G24, -4°F to 50°F | 8 A × 12.8 V × 100 to 150 min ÷ 60 | 171 to 256 Wh |
| Power Queen 100 W, -4°F | 100 W × 70 to 100 min ÷ 60 | 117 to 167 Wh |
| Share of a 1,280 Wh battery, preheating from cells (LiTime) | 167 to 250 ÷ 1,280 | 13% to 20% per warm-up |
| Share, Power Queen app preheat | 117 to 167 ÷ 1,280 | 9% to 13% per warm-up |
| Renogy Pro 200Ah, -4°F to 50°F | 30°C ÷ 8°C per hour; × 85 W | 3.75 h; 319 Wh |
| LiTime, -4°F to full on a 20 A charger | 100 to 150 min + about 5 h charge [record] | about 6.7 to 7.5 h |
| Battle Born, one day at 15°F | 31.87 Ah × 12.8 V | 408 Wh, 32% of the battery |
| Battle Born, full to empty at 15°F, no load | 100 Ah ÷ 31.87 Ah per day | 3.1 days |
| Charger power for a 10 A minimum | 10 A × 13.6 V (assumed charge voltage) | about 136 W reaching the battery |

### Inferences

**The 0.5 A minimum that leads our current page does not mean Epoch warms up on 0.5 A.** These are my estimates, not maker figures.
- 0.5 A × 14.2 V (Epoch's charge voltage) = 7.1 W.
- Heat needed, ignoring losses: 10 kg × 932.5 J/kg/K × 25°C ÷ 3,600 = 65 Wh, so 65 ÷ 7.1 = about 9 hours at best.
- Battle Born's data implies an uninsulated 100Ah battery loses about 1.2 W per °C: 31.87 Ah × 12.8 V ÷ 24 h = 17 W holding about 40°F in 15°F air, a 13.9°C gap.
- So 7.1 W holds a battery only about 6°C (11°F) above the air. At -4°F it would not reach 41°F. Holding 41°F in -4°F air takes about 30 W, or 2.1 A at 14.2 V.
- Suggested wording: "0.5 A is enough to switch the heater on, not to warm the battery in deep cold". Epoch publishes no heater wattage, so its speed on a larger charger cannot be ranked.

**Why I trust the method**
- Specific heat 932.5 ± 78.0 J/kg/K was measured on a 19.5 Ah LiFePO4 pouch cell by Neupane et al., 2018 [opened] — [Energies 11(5), 1243](https://www.mdpi.com/1996-1073/11/5/1243). I applied it to whole battery weight, which is an approximation.
- It predicts 2.1 h (no losses) to 3.6 h (with losses) for Battle Born to go from -4°F to 25°F at 28 W. The maker says 2 to 4 h.
- It predicts 27 W to hold 40°F in 0°F air. The maker says its 28 W heater runs continuously there.

**Estimates where the maker gives no time (label as estimates)**
- Redodo, -4°F to 41°F at 100 W: at least 49 min. The same method gives 60 min for LiTime, whose own figure is 100 to 150 min, so expect Redodo to take well over 49 min too.
- SOK, -4°F to 41°F: at least 1.9 h at 60 W, 3.8 h at 40 W. The conflict between SOK's documents doubles the answer.

**What this means for a buyer**
- Battery left cold and unattended without a charger: charger-powered heaters use nothing; Battle Born's drains it in about 3 days at 15°F unless switched off.
- Weak winter solar: check the minimum current first. Under 10 A, LiTime (Regular mode), LiThink and Redodo do not heat. LiTime and Power Queen dual-mode can use the cells instead, above 20% charge.

### Gaps
- No independent cold-chamber test with heater watts, start temperature and minutes turned up for any of these models.
- Redodo: about 150 min from -4°F to 50°F is [snippet only], from a Redodo buying guide I could not open.
- Renogy DuoHeat: "ready to charge from -22°F in about 60 minutes" is [snippet only]; the US page returned 429.
- A Renogy Pro S1 cold test (85 W heater, 1.1°C to 5.2°C in 12 min) is [snippet only]; the page body would not load.
- RELiON's "approximately 1 hour at 10 A" data sheet is [snippet only]; the PDF returned 403.

## Derived: cost per usable Wh at today's US price

### Takeaway
On one basis (price ÷ rated Wh), LiThink and BLUETTI are cheapest at about $0.195 per Wh, Redodo and Power Queen G31 about $0.20, and Battle Born $0.78, four times as much.

### Cited Findings

Prices are the maker's store price before codes, read today except where marked. Rated Wh is 1,280 except Epoch at 1,344. Lifetime cost = price ÷ (Wh × DoD × cycles).

| Model | Price | $ per Wh | Lifetime $ per kWh | Cycle basis |
|---|---|---|---|---|
| BLUETTI B1210 | $249.00 | 249 ÷ 1,280 = $0.195 | not comparable | 6,000 to 70% capacity |
| LiThink G24 | $249.99 | 249.99 ÷ 1,280 = $0.195 | not comparable | 4,000, no DoD |
| Power Queen G31 | $255.14 | 255.14 ÷ 1,280 = $0.199 | 255.14 ÷ 5,120 = $0.050 | 4,000 at 100% |
| Redodo | $259.99 | 259.99 ÷ 1,280 = $0.203 | 259.99 ÷ 5,120 = $0.051 | 4,000 at 100% |
| Power Queen G24 dual-mode | $272.15 | 272.15 ÷ 1,280 = $0.213 | not on its feed | - |
| Vatrer G24 heated | $299.99 (brief, 12-28) | 299.99 ÷ 1,280 = $0.234 | cycles not opened | - |
| Renogy Core Mini DuoHeat | $356.99 | 356.99 ÷ 1,280 = $0.279 | 356.99 ÷ 5,120 = $0.070 | 5,000 at 80% |
| SOK SK12V100H | $369.00 (retailer) | 369 ÷ 1,280 = $0.288 | not comparable | 4,000 to 8,000, no DoD |
| LiTime LiHeat G24 | $409.99 | 409.99 ÷ 1,280 = $0.320 | 409.99 ÷ 5,120 = $0.080 | 4,000 at 100% |
| Epoch 105Ah | $549.00 | 549 ÷ 1,344 = $0.408 | 549 ÷ 4,301 = $0.128 | 4,000 at 80% |
| Renogy Pro 100Ah | $579.99 (see conflict) | 579.99 ÷ 1,280 = $0.453 | 579.99 ÷ 5,120 = $0.113 | 5,000 at 80% |
| Battle Born BB10012H kit | $999.00 | 999 ÷ 1,280 = $0.780 | not comparable | 3,000 to 5,000, no DoD |

- Price sources: the product links above, plus [BLUETTI](https://www.bluettipower.com/products/lifepo4-lithium-batteries), [Renogy DuoHeat](https://www.renogy.com/products/duoheat-tech-core-mini-12v-100ah-lithium-iron-phosphate-battery), [Battle Born kit](https://battlebornbatteries.com/products/100ah-12v-lifepo4-heated-battery-kit), [SOK at Inverters R Us](https://invertersrus.com/product/sok-sk12v100h/) and [Epoch's store, $549 in stock](https://www.epochbatteries.com/products/12v-105ah-heated-bluetooth-lifepo4).
- Also priced today [feed]: Renogy Reserve Mini Smart 100Ah self-heating, $399.99 ($0.312 per Wh) — [Renogy](https://www.renogy.com/products/reserve-mini-smart-12v-100ah-lifepo4-battery)

### Inferences
- "Usable" here means 100% of rated Wh. Preheating from the cells takes 13% to 20% of a LiTime battery each time, so on a day with one -4°F preheat its price per remaining Wh rises from $0.320 to 409.99 ÷ (1,280 − 250) = $0.398 in the worst case.
- Lifetime cost is a maker-claim comparison, not a measured one.

### Gaps
- **Renogy Pro price conflict:** its feed shows $579.99 today; the brief says $629.99 with $569.99 in the cart. The feed may show the lowest variant. Check the cart before printing.
- No cart or code was tested in this research; use the brief's dated link prices for those.

## What do the cited rival pages not state?

### Takeaway
None of the five rival pages I read gives heater watts, warm-up minutes or warm-up Wh for any model. That is the open ground, and Battle Born's 31.87 Ah per day at 15°F is the single best fact in it.

### Cited Findings
- **GearRanking** (cited): 13 models with price, Ah, continuous amps, warranty and $/Wh. No heater watts, temperatures, minimum current, warm-up time, power source or cycles — [GearRanking](https://www.gearranking.com/12v-batteries/self-heating/). It **already prints $/Wh**, so plain $/Wh is not new.
- **BatteryTrail** (cited): has Renogy's 4 A minimum and its -4 to 41°F heater range. No watts, minutes or Wh — [BatteryTrail](https://www.batterytrail.com/posts/lifepo4-rv-battery-spec-database/)
- **CompareFoundry** (cited): has LiTime's 10 A and 20% charge rule, and Renogy's 4 A. No watts, minutes, Wh or prices — [CompareFoundry](https://comparefoundry.com/technology/12v-lifepo4-batteries/guides/capacity-bms-limits-cold-charging-and-us-packages)
- **BoondockMaps** (cited): says Epoch has internal heating and charges to -4°F. No heater figures — [BoondockMaps](https://boondockmaps.com/rv-power/best-lithium-batteries/)
- **Stuff VS Things** (in results, not cited): labels 39 of 83 products self-heating. No heater figures — [Stuff VS Things](https://stuffvsthings.com/answers/which-lifepo4-batteries-charge-below-freezing/)

### Inferences
Facts none of the five states, in the order I would use them:
1. Battle Born's heater uses 31.87 Ah a day at 15°F, so a full battery with no load lasts about 3 days (maker's data, simple arithmetic).
2. Warm-up from -4°F takes 100 to 150 min and 167 to 256 Wh on LiTime and LiThink (maker's time × heater power).
3. Preheating from the cells costs 13% to 20% of a LiTime battery per warm-up.
4. Epoch's 0.5 A is a switch-on threshold, not a warm-up rate (our estimate; label it so).
5. Heater power side by side: 28 W Battle Born, 40 or 60 W SOK, 100 W Redodo, LiTime and Power Queen G31, 110 W Renogy DuoHeat.

### Gaps
- These reads came through a page-reading tool that summarises; a figure inside an image or script on a rival page could have been missed.
- The other results in the brief's list (for example WalkingSolar, SolarKitHQ, Decked Out RV) were not read.

## Unsourced

### Takeaway
The biggest hole is independent measurement: every heater time and wattage here is a maker's claim.

### Cited Findings
- None. This section lists what was looked for and not found.

### Inferences
- Before publishing, re-open the LiTime, Power Queen, Redodo, Renogy US and Vatrer product pages. This Mac was rate-limited (HTTP 429) on Shopify pages for the whole session, and Vatrer refused with 403.

### Gaps
- Epoch heater wattage: looked in the manual, Epoch's page, Current Connected and search.
- BLUETTI B1210 heater wattage and warm-up time: looked in the manual and search.
- Dakota heater temperatures, watts and power source: looked in the maker's FAQ and search; the product page returned 429.
- WattCycle 314Ah heater watts, minimum current and warm-up time: its product feed carries no description, and the manual copy would not download.
- Vatrer cycle rating, heater time and minimum current: site refused.
