# Compatibility (C) and Mechanism (D): roughly 2 kWh power stations, US, 2026-12-30

Every source below was opened on 2026-12-30 unless marked. "TSL" = The Solar Lab. "Store feed" = the maker's own US Shopify store data, read with `tools/storecheck.py`. Prices appear only where the compatibility or mechanism arithmetic needs them; the pricing angle owns prices.

**Lead findings for the writer**
1. (D) Two makers print, in their own US manuals, that you do not get the headline Wh, and the two formulas differ. BLUETTI: capacity x 90% DoD x 85% inverter efficiency / (load + about 10 W self-use), so 2,073.6 Wh becomes 1,586 Wh before self-use. Pecron: 2,048 Wh x 0.85, so 1,741 Wh. Testers got the reverse order: 94% from the BLUETTI, 75% from the Pecron at near-full load.
2. (D, arithmetic) The cheapest unit per delivered Wh changes with the load. On TSL's figures and today's prices, the Dabbsson 2000L ($649, 26 W idle) wins above roughly 87 W of average load; the Anker SOLIX S2000 ($749.99, 6 W idle) wins below it. A fridge averages about 54 W. None of the readable rival pages states this.
3. (C) The cheap models are mostly sealed: Dabbsson 2000L, Anker S2000, BLUETTI Elite 200 V2, EcoFlow DELTA 3 Max and AFERIY P210 take no extra battery. Growatt's PRO is expandable on paper, but both of its extra batteries are sold out at its US store today.

## Per model: expansion, solar input and connector, AC recharge, UPS time, outlets including TT-30

### Takeaway
The sub-$1,000 models split into sealed units (Dabbsson 2000L, S2000, Elite 200 V2, DELTA 3 Max, P210) and expandable ones (Pecron E2400LFP, Growatt INFINITY 2000 PRO, Anker C2000 Gen 2, Dabbsson DBS2100 Pro). A TT-30 outlet is confirmed only on the Growatt, the C2000 Gen 2 and the DBS2100 Pro. Solar limits run from 400 W to 1,200 W, and the voltage window decides which panels fit.

### Summary table (each cell is sourced in the findings below; blank = not sourced)
| Model | Expandable | Max solar (W; V; A), port | AC recharge | Switchover | TT-30 |
|---|---|---|---|---|---|
| Dabbsson 2000L | No matching battery sold | 800 W; 12-60 V; 20 A; XT60 | about 2 h at 1,500 W (700 W by default) | 15 ms | None listed (6 AC) |
| Pecron E2400LFP | Yes, 2x EP3000-48V, 8,192 Wh | 700 W; 32-95 V; 15 A; GX16, plus 100 W; 12-18 V; DC5521 | 1.5 h at 1,800 W | 8-20 ms | None listed (3 AC) |
| Anker S2000 | No | 400 W; 11-60 V; 12.5 A; XT60i | 2.3 h at 1,150 W default; 1,600 W in app mode | 10 ms or less | None listed |
| BLUETTI Elite 200 V2 | No | 1,000 W; 12-60 V; 20 A; XT60 | about 1.4 h at 1,800 W | 15 ms or less | |
| AFERIY P210 | No | 500 W; label says do not exceed 50 V; XT60 (TSL) | 2 h 17 min measured (TSL) | under 10 ms | None listed (6 AC) |
| Growatt INFINITY 2000 PRO | Yes, to 6,144 Wh (batteries sold out) | 1,200 W | 2 h at 1,800 W | under 15 ms | Yes |
| Jackery Explorer 2000 v2 | | 400 W over two ports, 200 W on one; 16-60 V; 21 A; DC8020 | about 1.7-2 h | 20 ms | None listed (3 AC) |
| EcoFlow DELTA 3 Max | No (the Max Plus is) | 500 W; 11-60 V; 13 A; XT60i | 68 min to 80% (EcoFlow); 68 min to 100% (TSL) | 10 ms | None listed (4 AC) |
| Anker C2000 Gen 2 | Yes, BP2000 Gen 2, 4,096 Wh | 800 W; 11-60 V; 17 A; XT60i | 88 min at 1,800 W | 10 ms | Yes, 20 A / 2,400 W |
| BLUETTI Elite 200 mini | | 1,000 W | 77 min to 80% | 10 ms | |
| ALLPOWERS R2500 V2 | | 1,000 W; XT60 | about 1.5 h | 15 ms | |
| Dabbsson DBS2100 Pro | Yes, DBS2100B, to 12.9 kWh | 1,200 W; 12-60 V; 25 A | | 15 ms | Yes |

### Cited Findings

**Dabbsson 2000L** (angle C)
- 2,048 Wh (51.2 V, 40 Ah); solar 12-60 V, 20 A max, 800 W max; XT60 port; car charge 12/24 V, 8 A by default — [Dabbsson 2000L User Manual US](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/2000L_User_Manual_US.pdf?v=1749809673)
- AC charging peaks at 1,500 W (about 2 h), but "the default max input power for the AC charging speed is 700W", changed in the app — [same manual](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/2000L_User_Manual_US.pdf?v=1749809673)
- Switches to battery "within 15ms"; "does not support 0ms switching"; not for data servers and workstations — [same manual](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/2000L_User_Manual_US.pdf?v=1749809673)
- Outlets: 6 AC (2,200 W total), 2 USB-A, 2 USB-C (100 W and 30 W), car port and DC5521 sharing 126 W. No TT-30 in the list — [same manual](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/2000L_User_Manual_US.pdf?v=1749809673)
- Dabbsson's 2 kWh extra battery (DBS2000B) is listed for the DBS1000 Pro, DBS1400 Pro and DBS2100 Pro; the 2000L is not on the list — [Dabbsson store feed](https://www.dabbsson.com/products/dbs2000b-expandable-battery)
- Alternator charging: the Charger S manual names the 2000L as compatible (12-60 V DC input) — [Charger S User Manual](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/Dabbsson_Charger_S_User_Manual.pdf?v=1756107058). Charger S is up to 560 W, $209, in stock — [store feed](https://www.dabbsson.com/products/chargers)
- Safety: used as a UPS under heavy load, TSL measured about 2,200-2,400 W drawn from the wall and called it a potential fire risk in older homes — [The Solar Lab](https://www.thesolarlab.com/review/dabbsson-2000l)

**Pecron E2400LFP** (angle C)
- Takes "max 2 pieces of EP3000-48V" through an MJ32 socket; "strictly forbidden to use non-PECRON plus power pack" — [E2400LFP manual, 2025-04](https://cdn.shopify.com/s/files/1/0509/5263/4556/files/PECRON_E2400LFP_user_manual_100V_120V_-2025-04.pdf?v=1761901263). Up to 8,192 Wh — [store feed](https://www.pecron.com/products/pecron-e2400lfp-portable-power-station-2400w-2048wh)
- The newer EP3800-48V (3,840 Wh, $799, in stock) also lists the E2400LFP — [store feed](https://www.pecron.com/products/pecron-ep3800-48v-expansion-battery-3840wh-for-e1500lfp-e3600lfp-e1000lfp-e2400lfp-f3000lfp)
- The station itself is marked unavailable at Pecron's US store today ($649 listed) — [store feed](https://www.pecron.com/products/pecron-e2400lfp-portable-power-station-2400w-2048wh)
- Main solar port: GX16, 32-95 V, 700 W, 15 A. Second port: DC5521, 12-18 V, 100 W, 7 A. "Do not wire more than two 36V solar panels in series, or more than four 18V"; above 95 V "will damage the machine" — [manual](https://cdn.shopify.com/s/files/1/0509/5263/4556/files/PECRON_E2400LFP_user_manual_100V_120V_-2025-04.pdf?v=1761901263)
- **Conflict:** TSL says the 700 W port "only works with Pecron solar panels" — [The Solar Lab](https://www.thesolarlab.com/review/pecron-e2400lfp-review). The manual's packing list includes an MC4-to-GX16 solar cable and only *recommends* Pecron panels, subject to the voltage window — [manual](https://cdn.shopify.com/s/files/1/0509/5263/4556/files/PECRON_E2400LFP_user_manual_100V_120V_-2025-04.pdf?v=1761901263)
- UPS 8-20 ms, protecting loads under 1,800 W only; not for equipment needing under 8 ms — [manual](https://cdn.shopify.com/s/files/1/0509/5263/4556/files/PECRON_E2400LFP_user_manual_100V_120V_-2025-04.pdf?v=1761901263)
- AC input 1,800 W at 120 V; 3 AC outlets, XT60 12 V/30 A, car port, 4 USB-A, 2 USB-C. No TT-30 in the list — [manual](https://cdn.shopify.com/s/files/1/0509/5263/4556/files/PECRON_E2400LFP_user_manual_100V_120V_-2025-04.pdf?v=1761901263). Full in 1.5 h (Pecron) — [store feed](https://www.pecron.com/products/pecron-e2400lfp-portable-power-station-2400w-2048wh); 1 h 21 min measured — [The Solar Lab](https://www.thesolarlab.com/review/pecron-e2400lfp-review)

**Anker SOLIX S2000** (angle C)
- Anker's own comparison table: "Expandable Battery: No"; "12V DC Port: No" — [Anker product page](https://www.ankersolix.com/products/s2000-portable-power-station)
- Solar 11-28 V at 8.2 A, 28-60 V at 12.5 A max, 400 W max; XT60i port — [Anker S2000 page](https://www.ankersolix.com/s2000)
- AC input 1,150 W by default (full in 2.3 h); 1,600 W only with UltraFast Mode turned on in the app — [Anker S2000 page](https://www.ankersolix.com/s2000)
- Switchover 10 ms or less; 1,500 W on battery, 1,800 W max in bypass — [Anker S2000 page](https://www.ankersolix.com/s2000)
- TSL confirms non-expandable with no 12 V car socket, so 12 V gear forces the inverter on — [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-s2000)

**BLUETTI Elite 200 V2** (angle C)
- "The Elite 200 V2 itself is not expandable and does not support power bank mode" — [BLUETTI support, UK site](https://support.bluettipower.com/en-gb/products/elite-200-v2-portable-power-station)
- Solar 12-60 V, 20 A, 1,000 W; XT60 input; the supplied DC cable has two MC4 pairs wired in parallel, which must carry matched panels — [Elite 200 V2 User Manual V2.0, 120 V version](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)
- By default, 11-30 V input is held to 8.2 A; the full 20 A from 16 V up needs the "PV" source set in the app's advanced mode — [same manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)
- TSL reached 800 W of solar, not 1,000 W, "due to voltage constraints" — [The Solar Lab](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review)
- AC 1,800 W, full in about 1.4 h; AC + DC 2,400 W max; UPS 15 ms or less, not for data servers — [manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)
- Alternator: BLUETTI sells it bundled with Charger 1 ($1,199) and Charger 2 ($1,349) — [BLUETTI US](https://www.bluettipower.com/products/elite-200-v2-portable-power-station). "Charger 2 is compatible with all BLUETTI power stations" — [Charger 2 FAQ](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/01/BLUETTI%20Charger%202%20%E2%80%93%20Quick%20FAQ%20Guide-EN%20-1767839976147-fb8e.pdf)
- Transfer switch: CleanTechnica ran it through a 4-circuit manual transfer switch (internet, refrigerator, living room, bedroom). A reviewer's setup, not a maker-stated pairing — [CleanTechnica, 2025-07-07](https://cleantechnica.com/2025/07/07/bluetti-elite-200-v2-test-review/)

**BLUETTI Elite 200 mini** (angle C)
- 1,000 W solar; 77 min to 80% on AC; 10 ms UPS; 12 V/30 A Anderson port (360 W) for an RV's 12 V system; sold bundled with Charger 1 or Charger 2 — [BLUETTI US](https://www.bluettipower.com/products/elite-200-mini-portable-power-station)

**AFERIY P210** (angle C)
- UPS under 10 ms; 6 AC outlets, no TT-30 in the list; marked unavailable at AFERIY's US store today ($749 listed) — [store feed](https://www.aferiy.com/products/aferiy-p210-portable-power-station-2400w-2048wh)
- Solar 500 W on XT60, with a label reading "Do Not Exceed 50 Volts"; AC input 1,100 W; 0-100% in about 2 h 17 min — [The Solar Lab](https://www.thesolarlab.com/review/aferiy-p210-power-station-review)
- AFERIY gives capacity ranges for its expandable models (P280: 2,048-10,240 Wh) and a single 2,048 Wh figure for the P210 — [AFERIY comparison page](https://www.aferiy.com/pages/aferiy-p280-vs-p210-comparison-of-portable-power-stations)

**Growatt INFINITY 2000 PRO** (angle C)
- Expandable to 6,144 Wh; 1,200 W solar (2.5 h); 1,800 W AC (2 h); TT-30 AC and 30 A Anderson; under 15 ms EPS; $799, in stock — [store feed](https://us.growattstore.com/products/growatt-infinity-2000-pro-portable-power-station)
- **Both matching batteries are unavailable today:** INFINITY 2000 Pro Extra Battery ($749) — [store feed](https://us.growattstore.com/products/infinity-2000-pro-extra-battery); INFINITY 2000 Extra Battery ($499) — [store feed](https://us.growattstore.com/products/infinity-2000-extra-battery)
- Do not mix up the generations: the non-PRO INFINITY 2000 manual gives 1,000 W solar, 2,200 W output and at most two expansion batteries — [INFINITY 2000 manual, hosted by a Dutch dealer](https://stralendgroen.nl/wp-content/uploads/2025/01/Growatt-infinity-pro-2000-handleiding.pdf)

**Jackery Explorer 2000 v2** (angle C)
- Solar on two DC8020 ports, 16-60 V: **one port alone is capped at 200 W (12 A)**; 400 W (21 A) needs both. Four panels need two adapters sold separately — [Jackery FAQ page](https://www.jackery.com/es/blogs/jackery-faqs/explorer-2000-v2-basic-information)
- 3 AC outlets, 2,200 W total; UPS within 20 ms; AC charging about 2 h — [Jackery FAQ page](https://www.jackery.com/es/blogs/jackery-faqs/explorer-2000-v2-basic-information). The store says about 1.7 h in emergency mode — [store feed](https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station)
- Jackery's 120 V 30 A manual transfer switch lists the Explorer 2000 **Plus**, HomePower 3600 Plus and HomePower 3000; the 2000 **v2** is not listed — [store feed](https://www.jackery.com/products/jackery-manual-transfer-switch)
- Jackery's 600 W alternator charger "works with Jackery DC8020 models", the port the 2000 v2 uses; the v2 is not named — [store feed](https://www.jackery.com/products/jackery-dc-dc-alternator-charger)

**EcoFlow DELTA 3 Max** (angle C)
- Cannot take extra batteries; the DELTA 3 Max Plus can — [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-max). EcoFlow gives "2-10kWh Expandable Capacity" for the Max Plus only — [store feed](https://us.ecoflow.com/products/delta-3-max-series-portable-power-station), and its 2,048 Wh Smart Extra Battery lists the Max Plus, not the Max — [store feed](https://us.ecoflow.com/products/delta-3-max-plus-smart-extra-battery)
- One XT60i port shared by solar and car charging: 11-60 V, 13 A, 500 W max; panel Voc within 60 V — [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US)
- Alternator charging works through EcoFlow's Alternator Charger XT60 Output Cable, sold separately — [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US)
- **While plugged into the wall, AC output is 13 A in total**, against 2,400 W on battery — [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US)
- AC outlets switch off when idle unless the app timeout is set to "never"; EcoFlow warns this can cut off a refrigerator — [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US)
- 10 ms auto-switch; 68 min to 80% — [store feed](https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh). TSL measured 68 min to 100% — [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-max)

**Anker SOLIX C2000 Gen 2** (angle C)
- Takes the BP2000 Expansion Battery (Gen 2), 2,048 Wh, for 4 kWh; alternator charger max input 800 W — [Anker product page](https://www.ankersolix.com/products/c2000-gen2)
- TT-30 port is 120 V, **20 A, 2,400 W max**, not a full 30 A — [C2000 Gen 2 manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)
- Solar on XT60i: 11-28 V at 8.2 A, 28-60 V at 17 A, 800 W; panels in parallel, 60 V or less — [same manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)
- Plugged in, output is limited to 1,800 W for under 3 hours, 12 A continuous; UPS within 10 ms — [same manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)
- 1,800 W AC, 100% in 88 min — [Anker product page](https://www.ankersolix.com/products/c2000-gen2)

**ALLPOWERS R2500 V2** (angle C)
- 1,920 Wh; about 1.5 h AC charge; 15 ms UPS — [store feed](https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh). Up to 1,000 W solar via XT60 — [store feed](https://iallpowers.com/products/allpowers-r2500-v2-600w-solar-panel-2500w-solar-generator-kit)
- The maker names an expansion battery (B1000, B3000) on the older R2500 **Plus** — [store feed](https://iallpowers.com/products/allpowers-r2500-portable-home-backup-power-station-2500w-2016wh), not on the V2 listings read

**Dabbsson DBS2100 Pro** (angle C; a cheap expandable alternative)
- 2,150 Wh, up to 12.9 kWh, 2,400 W, TT-30, 1,200 W solar, $799, in stock — [store feed](https://www.dabbsson.com/products/dbs2100pro-portable-solar-generator)
- One station takes one or two DBS2100B packs (4,300 / 6,450 Wh); 12.9 kWh needs two stations in parallel with a connector sold separately; solar 12-60 V, 25 A — [DBS2100 Pro manual](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/DBS2100_Pro_User_Manual.pdf?v=1724309409)

### Inferences
- Bypass limits as watts at 120 V: DELTA 3 Max 13 A x 120 V = 1,560 W; C2000 Gen 2 12 A x 120 V = 1,440 W continuous. As a plugged-in UPS, both run less than their 2,400 W headline.
- Panel fit: two panels of about 48 V open-circuit in series (96 V) exceed every window here, Pecron's 95 V included. The 60 V models want such panels in parallel; the Pecron needs at least 32 V, so a single 12 V-class (18 V) panel will not run its main port.
- Dabbsson 2000L expansion: the manual's port list shows no extra-battery port and no Dabbsson battery names the 2000L, although the manual carries generic "smart extra battery" text. Safest wording: "Dabbsson sells no extra battery for the 2000L."

### Gaps (unsourced)
- Growatt PRO solar voltage and amps: the US product page returned HTTP 429 three times. The brief's 12-60 V could not be re-read.
- No maker statement found that the Jackery 2000 v2 or BLUETTI Elite 200 mini is or is not expandable. Do not state either.
- ALLPOWERS R2500 V2: manual, solar voltage and expansion not sourced.
- Pecron's 500 W car charger manual is image-only, so its fit with the E2400LFP was not confirmed.
- No maker-stated home transfer switch pairing found for any sealed 2 kWh model.
- ALLWEI PPS2400, DJI Power 2000 and OUPES Mega 2 were not researched for this angle.

## Mechanism: idle draw, inverter efficiency and the share of rated Wh that reaches an AC load

### Takeaway
The rated Wh is DC energy in the cells. The inverter loses part of it as heat and also draws power every hour it is on, load or no load. At small household loads the second loss dominates, so a low-idle station can beat a cheaper one with the same Wh on the box.

### Cited Findings

**In the makers' own words** (angle D)
- BLUETTI, 120 V manual: "Operation time = Battery Capacity x DoD x η ÷ (Load + Elite 200 V2 Self-consumption)... DoD (Depth of Discharge) is 90%. η (inverter efficiency) is over 85%. The Elite 200 V2 self-consumption is about 10W" — [Elite 200 V2 User Manual V2.0](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)
- The US product page repeats DoD = 90%, η = 85%, "for reference ONLY" — [BLUETTI US](https://www.bluettipower.com/products/elite-200-v2-portable-power-station). **Conflict:** BLUETTI's UK support page puts self-consumption at about 15 W — [BLUETTI support, UK](https://support.bluettipower.com/en-gb/products/elite-200-v2-portable-power-station)
- Pecron manual: "Running Time=Total Capacity(2048Wh) * 0.85(Depth of Discharge)/Loading Power(Watts)" — [E2400LFP manual](https://cdn.shopify.com/s/files/1/0509/5263/4556/files/PECRON_E2400LFP_user_manual_100V_120V_-2025-04.pdf?v=1761901263)
- Jackery: "Inverter conversion loss eats ~15% of your battery. A 2,000Wh battery provides roughly 1,700Wh usable"; its worked example uses 2,042 Wh x 0.85 — [Jackery blog](https://www.jackery.com/blogs/emergency/refrigerator-blackout-survival-guide-how-to-size-set)
- EcoFlow uses 0.85 but calls it "a planning assumption, not an EcoFlow figure"; also "an idle inverter still draws power" — [EcoFlow US blog](https://www.ecoflow.com/us/blog/battery-run-time-calculator)
- Anker: the S2000 reached 88% at a 100 W load against "an industry average of 78%", from Anker's internal testing — [Anker S2000 page, note 4](https://www.ankersolix.com/s2000)
- Anker, 2026-08-06: makers quote efficiency near full load, typically 89-92%; under 300 W it "typically falls to 70 to 80 percent". S Series: 88% at 100 W, 96% at 400 W — [Anker press release](https://www.wboc.com/online_features/press_releases/anker-solix-publishes-first-multi-load-efficiency-data-for-portable-power/article_9954593f-1631-58b4-9900-3e87404c673f.html). A competitor's claim about the industry: attribute it to Anker.
- Same release: TÜV SÜD A+ energy efficiency certification for the S2000, report 68.188.26.03573.01, under PPP:CCB07041A:2026 — [Anker press release](https://www.wboc.com/online_features/press_releases/anker-solix-publishes-first-multi-load-efficiency-data-for-portable-power/article_9954593f-1631-58b4-9900-3e87404c673f.html)

**Idle draw and efficiency, maker against tester** (angle D)
| Model | Maker-stated idle | TSL idle | TSL efficiency |
|---|---|---|---|
| Anker S2000 | [6 W active idle, 2 W standby](https://www.ankersolix.com/s2000) | [about 6 W, inverter on](https://www.thesolarlab.com/review/anker-solix-s2000) | [91%](https://www.thesolarlab.com/review/anker-solix-s2000) |
| BLUETTI Elite 200 V2 | [about 10 W](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf) | [9.5 W](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) | [94%](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) |
| BLUETTI Elite 200 mini | [15 W standby](https://www.bluettipower.com/products/elite-200-mini-portable-power-station) | | |
| Jackery Explorer 2000 v2 | [18 W standby](https://www.jackery.com/es/blogs/jackery-faqs/explorer-2000-v2-basic-information) | about 17 W ([as listed by powerstations.reviews](https://powerstations.reviews/power-station-test-results)) | [90%, same list](https://powerstations.reviews/power-station-test-results) |
| Anker C2000 Gen 2 | [9 W](https://www.ankersolix.com/products/c2000-gen2) | [about 18 W with AC on standby; 9 W holds only for screen and USB](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2) | [about 89%](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2) |
| Dabbsson 2000L | none in the manual | [26 W](https://www.thesolarlab.com/review/dabbsson-2000l) | [about 93%, varied loads](https://www.thesolarlab.com/review/dabbsson-2000l) |
| EcoFlow DELTA 3 Max | none in the manual | [about 27 W](https://www.thesolarlab.com/review/ecoflow-delta-3-max) | [79%](https://www.thesolarlab.com/review/ecoflow-delta-3-max) |
| Pecron E2400LFP | none in the manual | [13.6 W: 98% to 82% over 24 h](https://www.thesolarlab.com/review/pecron-e2400lfp-review) | [75%, best of repeat runs, 2,275 W load, unit overheated](https://www.thesolarlab.com/review/pecron-e2400lfp-review) |
| AFERIY P210 | none found | none in the review | [about 78%, 2,245 W load](https://www.thesolarlab.com/review/aferiy-p210-power-station-review) |

- StorageReview discharged 1.91 kWh from the Elite 200 V2's 2,073.6 Wh, and used 2.44 kWh to refill it — [StorageReview](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review)
- GearLab lists 1,710 Wh usable (84%) from the Jackery Explorer 2000 v2 — [GearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/jackery-explorer-2000-v2)
- The effect measured on smaller stations: Outdoor Life got 67% of rated Wh from an EcoFlow DELTA 2 at 34 W but 88% at 380 W — [Outdoor Life](https://www.outdoorlife.com/gear/best-portable-power-stations-2026/)
- TSL puts an average kitchen refrigerator at about 1,300 Wh a day — [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-s2000)

### Inferences (all arithmetic is ours)
- Makers' formulas applied: BLUETTI 2,073.6 x 0.90 x 0.85 = 1,586 Wh (76%) before self-use; at 100 W, 1,586 / 110 W = 14.4 h. Pecron 2,048 x 0.85 = 1,741 Wh. Jackery 2,042 x 0.85 = 1,736 Wh. Anker at 100 W: 2,010 x 0.88 = 1,769 Wh.
- The makers' formulas are not a fair ranking: BLUETTI counts depth of discharge, inverter loss and self-use, while Pecron counts one 15% factor and no idle draw.
- Idle loss per 24 h with AC on: S2000 6 W = 144 Wh; Elite 200 V2 9.5 W = 228 Wh; Pecron 13.6 W = 326 Wh; C2000 Gen 2 18 W = 432 Wh; Dabbsson 2000L 26 W = 624 Wh; DELTA 3 Max 27 W = 648 Wh.
- **Share delivered = load / (load / efficiency + idle)**, using TSL's figures:

| Average load | Dabbsson 2000L, $649 | Anker S2000, $749.99 | BLUETTI Elite 200 V2, $901.55 with code |
|---|---|---|---|
| 50 W | 1,284 Wh, $0.51/Wh | 1,649 Wh, $0.45/Wh | 1,654 Wh, $0.55/Wh |
| 100 W | 1,534 Wh, $0.42/Wh | 1,734 Wh, $0.43/Wh | 1,789 Wh, $0.50/Wh |
| 500 W | 1,817 Wh, $0.36/Wh | 1,809 Wh, $0.41/Wh | 1,915 Wh, $0.47/Wh |

- **Break-even:** Dabbsson and S2000 cost the same per delivered Wh at about 87 W average load. Prices: Dabbsson [$649, in stock](https://www.dabbsson.com/products/2000l-portable-power-station), S2000 [$749.99](https://www.ankersolix.com/products/s2000-portable-power-station), BLUETTI from the brief. A 1,300 Wh/day fridge averages 54 W, on the S2000's side of the line.
- Limits of the model: a full-discharge efficiency figure already contains some idle loss, so it slightly double-counts. For the S2000 at 100 W it gives 86%, close to Anker's stated 88%. TSL's efficiency runs used different loads, and the Pecron and AFERIY figures come from near-full load, so do not rank those two at small loads with it. Present the break-even as "roughly 85-90 W, by our arithmetic".
- The brief gives the S2000 a Feb 23, 2027 ship date, so the low-load winner is not a ships-now pick.

### Gaps (unsourced)
- No test measured these 2 kWh models side by side at a small load (under 100 W). The table above is modelled, not measured.
- PPP:CCB07041A:2026 itself was not found, only Anker's description of it. No text from a public standard defining usable Wh was found, so none is quoted.
- No idle figure found for the Growatt INFINITY 2000 PRO, ALLPOWERS R2500 V2 or AFERIY P210.
- TSL's Jackery 2000 v2 review was not opened; its 17 W and 90% come through powerstations.reviews.

## Maker-stated exclusions: what the cheaper models leave out

### Takeaway
The low price usually removes one of four things: battery expansion, solar input, a 12 V or RV outlet, or full output while plugged in.

### Cited Findings (angle C)
- Anker S2000: no expansion, no 12 V DC port, 400 W solar — [Anker product page](https://www.ankersolix.com/products/s2000-portable-power-station), [S2000 page](https://www.ankersolix.com/s2000)
- EcoFlow DELTA 3 Max against the Max Plus: 2,400 W vs 3,000 W; expansion is listed for the Plus only — [store feed](https://us.ecoflow.com/products/delta-3-max-series-portable-power-station)
- Boost modes stop when plugged in: EcoFlow X-Boost is unavailable while charging from AC — [EcoFlow manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US); Dabbsson P-Boost is unavailable while charging — [2000L manual](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/2000L_User_Manual_US.pdf?v=1749809673); Anker SurgePad does not work in bypass — [C2000 Gen 2 manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)
- Boost modes suit heating loads only — [2000L manual](https://cdn.shopify.com/s/files/1/0632/0468/8128/files/2000L_User_Manual_US.pdf?v=1749809673); BLUETTI limits 3,900 W Power Lifting to "pure resistive loads" — [BLUETTI US](https://www.bluettipower.com/products/elite-200-v2-portable-power-station)
- EcoFlow: not for life-sustaining medical equipment — [EcoFlow manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US)
- C2000 Gen 2 has a floating ground; devices needing a neutral-ground bond need a separately bought plug — [C2000 Gen 2 manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)

### Inferences
- For $150 more than the 2000L, Dabbsson's DBS2100 Pro ($799) adds expansion, a TT-30 and 400 W more solar input. TSL's efficiency for it is 82%, as listed by [powerstations.reviews](https://powerstations.reviews/power-station-test-results), against 93% for the 2000L.

### Gaps (unsourced)
- No maker page found that lists exclusions for the AFERIY P210 or ALLPOWERS R2500 V2.

## What the cited rival pages do not state

### Takeaway
ChatGPT cited five pages; three were read and two (GearJunkie, Popular Mechanics) were not. None of the three gives idle draw, solar connectors, TT-30, alternator charging or efficiency by load at the cited address. But one of them, powerstations.reviews, has a separate test-results page that does publish idle draw and efficiency, so those alone are not a unique fact. The makers' own formulas and the load break-even are not on any page read.

### Cited Findings
- [wattpowerstation.com](https://wattpowerstation.com/guides/black-friday-portable-power-station-deals/) (cited; updated Nov 9): price per tested Wh; Dabbsson 2000L 1,887 Wh and $0.34. It counts only tests at "loads of 100 W or more". No mention found of idle draw, solar input, expansion, UPS, TT-30 or alternator charging.
- [outagereadyhq.com](https://outagereadyhq.com/best/black-friday-portable-power-station-deals/) (cited; updated Dec 9): price per rated Wh, and the DELTA 3 Max's 500 W solar limit. No idle draw, efficiency, usable Wh, UPS time, TT-30, connectors or alternator charging found.
- [powerstations.reviews](https://powerstations.reviews/prices) (cited; now redirects to its station list): solar watts, expandable or not, and a switchover filter. No idle draw, usable Wh, TT-30, alternator or connector text found on that page.
- [powerstations.reviews test results](https://powerstations.reviews/power-station-test-results) (not the cited page; updated Dec 25): efficiency and idle draw by tester for most of these models, including Dabbsson 26 W, S2000 6 W and DELTA 3 Max 27 W. It advises dividing price by tested Wh, then checking idle draw. It gives no cost per Wh by load, no break-even, and none of the makers' formulas.
- Uncited search results: [perunitprice.com](https://perunitprice.com/power-stations/2000wh-plus/), [outletpicks.com](https://www.outletpicks.com/categories/power-stations/2000wh-power-stations?show=67), [powersized.com](https://powersized.com/reviews/) and [batterytrackhub.com](https://batterytrackhub.com/en-us/power-stations/anker/) contain no mention of idle draw, TT-30, alternator charging, or XT60, MC4 or Anderson connectors (keyword search of the page text).

### Inferences
- Best candidates for the page's unique fact, in order: (1) the roughly 87 W break-even between the $649 Dabbsson and the $749.99 S2000; (2) the BLUETTI and Pecron manual formulas side by side with measured results; (3) Growatt's expansion batteries being sold out; (4) output limits while plugged in.

### Gaps (unsourced)
- **GearJunkie and Popular Mechanics, both cited by ChatGPT, were not read.** GearJunkie returned HTTP 403 and Popular Mechanics is closed to the fetch tool. No claim is made about what they omit. powerstations.reviews credits both with fridge runtimes, so check them by hand before calling any fact unique.
- PopSci and Electrek (uncited results) were not opened.
