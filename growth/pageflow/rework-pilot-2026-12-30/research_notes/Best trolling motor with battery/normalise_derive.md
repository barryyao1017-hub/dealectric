# Trolling motor with battery: normalised specs and derived numbers (angles A and B)

Region US, USD. All pages read 2026-12-30 unless a line says otherwise.
Labels: **[A]** normalise, **[B]** derive. "Read by" says how the source was opened:
- **opened** = this researcher opened the page or PDF today.
- **record** = Dealectric's own product record (`src/products.py`) or the brief's price table. The wave's rules forbid reading those brands' stores, so the maker URL is given but was NOT reopened today. Record dates are as stored (verified 2026-12-28 unless noted).

## What amp draw do common trolling motors state at each speed?

### Takeaway
Only Garmin, of the makers read, publishes amps at every speed, and its newest tables are taken at 12.8 V, 25.6 V and 38.4 V, which are exactly LiFePO4 nominal voltages. Minn Kota and Newport publish only the maximum, so "hours at half speed" for their motors has no maker source.

### Cited Findings

**[A] Garmin Force Current (kayak motor), thrust and amps by propeller speed setting (opened)** — [Garmin Force Current manual, Motor Thrust and Current-Draw Information, July 2026](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/GUID-5F6ADDD5-1985-4CF8-AD9B-770B529EAE04.html)

| Speed (of 20) | 12.8 V: thrust / amps | 25.6 V: thrust / amps |
|---|---|---|
| 20 | 36.8 lb / 33.9 A | 56.0 lb / 32.8 A |
| 19 | 34.8 lb / 30.8 A | 55.0 lb / 29.4 A |
| 18 | 32.3 lb / 27.0 A | 48.7 lb / 24.6 A |
| 15 | 24.8 lb / 17.7 A | 36.7 lb / 15.8 A |
| 12 | 17.7 lb / 11.1 A | 25.7 lb / 9.2 A |
| 10 | 13.8 lb / 7.8 A | 19.9 lb / 6.3 A |
| 8 | 10.3 lb / 5.4 A | 14.5 lb / 4.0 A |
| 5 | 6.3 lb / 2.8 A | 8.0 lb / 1.8 A |

**[A] Garmin Force Kraken and Force Pro (bow mount); both manuals print the same table (opened)** — [Kraken manual, November 2025](https://www8.garmin.com/manuals/webhelp/GUID-B3BCDA2E-E3B8-4864-840E-DA1DB2C5C670/EN-US/GUID-9BEB843E-2C2B-450E-B9B2-F4C9F29D0C2E.html); [Force Pro manual, August 2026](https://www8.garmin.com/manuals/webhelp/GUID-A7668193-255A-4F7A-AAEC-C153FB825CB4/EN-US/GUID-9BEB843E-2C2B-450E-B9B2-F4C9F29D0C2E.html)

| Speed (of 20) | 25.6 V: thrust / amps | 38.4 V: thrust / amps |
|---|---|---|
| 20 | 90.0 lb / 58.9 A | 114.7 lb / 55.9 A |
| 19 | 81.7 lb / 50.0 A | 86.7 lb / 36.6 A |
| 18 | 74.3 lb / 43.1 A | 79.7 lb / 31.7 A |
| 15 | 55.3 lb / 27.3 A | 59.3 lb / 19.7 A |
| 14 | 50.0 lb / 23.2 A | 53.0 lb / 16.6 A |
| 12 | 39.0 lb / 16.1 A | 40.7 lb / 11.3 A |
| 10 | 29.7 lb / 10.8 A | 30.7 lb / 7.5 A |
| 8 | 22.0 lb / 6.9 A | 22.7 lb / 4.6 A |
| 5 | 12.0 lb / 3.1 A | 11.7 lb / 1.9 A |

- **Conditions Garmin attaches to those tables:** ISO 13342 test setup, Garmin high-efficiency propeller, relatively calm water, tolerance ±5 lbf and ±5 A, voltage measured at the motor's cable terminals (opened) — [Garmin](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/GUID-5F6ADDD5-1985-4CF8-AD9B-770B529EAE04.html). **The ±5 A matters: at low speeds it is as large as the reading.**

**[A] Garmin Force (original), by throttle, at 24.0 V and 36.0 V, not lithium nominal (opened)** — [Garmin Force manual, April 2025](https://www8.garmin.com/manuals/webhelp/forcetrollingmotor/EN-US/GUID-9BEB843E-2C2B-450E-B9B2-F4C9F29D0C2E.html)

| Throttle | 24.0 V | 36.0 V |
|---|---|---|
| 30% | 16 lb / 6 A | 16 lb / 4 A |
| 50% | 31 lb / 14 A | 32 lb / 10 A |
| 70% | 52 lb / 29 A | 55 lb / 21 A |
| 80% | 65 lb / 40 A | 69 lb / 29 A |
| 90% | 78 lb / 54 A | 84 lb / 39 A |
| 100% | 80 lb / 57 A | 100 lb / 54 A |

**[A] Input limits (opened)**
- Garmin Force Current: 10 to 32 V input, 40 A continuous, 40 A breaker; maximum power 512 W at 12.8 V and 1,024 W at 25.6 V; motor 22.2 lb, 27.8 lb with mount and cable; drive motor housing IPX8, steering housing IPX7 — [Force Current owner's manual PDF, p. 42](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/Force_Current_OM_EN-US.pdf)
- Garmin Force Current battery gauge "is optimized for lithium iron phosphate batteries" by default — [same manual](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/Force_Current_OM_EN-US.pdf)
- Garmin Force Kraken: 20 to 45 V input, 60 A continuous, full power 2,160 W at 36 V; 50 to 58 lb with mount depending on shaft — [Kraken owner's manual PDF](https://www8.garmin.com/manuals/webhelp/GUID-B3BCDA2E-E3B8-4864-840E-DA1DB2C5C670/EN-US/Force_Kraken_Trolling_Motor_OM_EN-US.pdf)
- Price: Garmin Force Current $2,999.99, in stock (2) — [Tackle Warehouse](https://www.tacklewarehouse.com/Garmin_Force_Current_Kayak_Trolling_Motor/descpage-GFTKMKT.html). It lists 30 lb at 12 V and 50 lb at 24 V; the manual's table tops out at 36.8 lb and 56.0 lb, so the two Garmin-derived ratings differ.

**[A] Minn Kota maximum amp draw by thrust (opened)** — [Minn Kota Battery & Wiring guide, Rev. 1.19.2021, hosted by In-Depth Outdoors](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf)

| Thrust | Volts | Max amps |
|---|---|---|
| 30 lb | 12 | 30 A |
| 40, 45 lb | 12 | 42 A |
| 50, 55 lb | 12 | 50 A |
| 70 lb | 24 | 42 A |
| 80 lb | 24 | 56 A |
| 101 lb | 36 | 46 A |
| 112 lb | 36 | 52 A |

- The same guide: maximum figures "only occur intermittently during select conditions and should not be used as continuous amp load ratings" — [same PDF](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf)
- A 2023 Minn Kota manual repeats 55 lb = 50 A at 12 V and 70 lb = 42 A at 24 V — [Riptide PowerDrive manual, p. 24](https://www.campingworld.com/on/demandware.static/-/Sites-CampingWorldAutobahn-Library/default/dw7d3d2627/manuals/Riptide_Powerdrive_Manual.pdf)
- Minn Kota QUEST: 60 A maximum at both 24 V and 36 V — [Ulterra QUEST manual, p. 10](https://www.manualslib.com/manual/3231953/Minn-Kota-Ulterra-Quest.html?page=10)
- **Lithium speed limit:** Minn Kota says lithium holds a higher voltage for longer than lead-acid, so running its motor above 85% speed for a prolonged period "could cause permanent damage to the motor" — [Riptide PowerDrive manual, p. 25, 2023](https://www.campingworld.com/on/demandware.static/-/Sites-CampingWorldAutobahn-Library/default/dw7d3d2627/manuals/Riptide_Powerdrive_Manual.pdf). So the full-throttle rows below are a floor for Minn Kota brushed motors, not a way to run them.

**[A] Newport maximum draw (opened)**
- X-Series X-40: 40 lb, 12 V, 34 A, 408 W. X-55: 55 lb, 12 V, 52 A, 624 W — [Newport X-Series manual, section 2](https://cdn.shopify.com/s/files/1/0520/3954/9089/files/owners-manual-X-series-electric-trolling-motor-newport-vessels.pdf)
- L-Series L-62: 62 lb, 12 V, 58 A, 696 W. L-86: 86 lb, 24 V, 48 A, 1,152 W — [Newport L-Series manual, p. 5](https://cdn.shopify.com/s/files/1/0520/3954/9089/files/owners-manual-L-series-electric-trolling-motor-newport-vessels.pdf)
- L-Series on-motor battery meter is for deep-cycle lead-acid: "You cannot trust the reading if the motor is powered by the lithium battery" — [L-Series manual, p. 9](https://cdn.shopify.com/s/files/1/0520/3954/9089/files/owners-manual-L-series-electric-trolling-motor-newport-vessels.pdf)
- NK180 PRO: 24 V, 600 W, 25 A, 14.3 lb. Runtime on a 50 Ah lithium battery at 90% discharge: 20% throttle 32.2 h / 63.91 mi; 40% 10.0 h / 33.5 mi; 60% 5.2 h / 21.53 mi; 80% 3.2 h / 15.77 mi; 100% 2.25 h / 12.16 mi — [Kayaks2Fish (retailer; its $2,300 price has no confirmed currency, so do not use it)](https://kayaks2fish.com/newport-nk180-pro-kayak-motor)
- NK180 PRO HD: 65 lb thrust, 25 A max, 14.3 lb, $1,299.99, in stock (2), one 24 V LiFePO4 battery required — [Tackle Warehouse](https://www.tacklewarehouse.com/Newport_NK180_PRO_HD_Electric_Kayak_Outboard_Motor/descpage-NK180HD.html)

**[A] One user measurement of a Minn Kota at part speed (forum, single source)**
- Minn Kota Endura Max 45 in the water on a Mighty Max 100 Ah battery, read on a Bayite amp meter: speed 10 = 1 A, 30 = 4 A, 50 = 10 A, 75 = 20 A, 100 = 31 A. Poster "trey22", 2017-05-19 — [iBoats forum](https://forums.iboats.com/threads/tested-amp-draw-for-minn-kota-endura-max-45-amp-draw-test-numbers-accurate.691542/). Minn Kota's maximum for 45 lb is 42 A, so his full-speed reading was 11 A below it. Attribute by name; it is not a lab test.

**[A] Motors with a built-in or clip-on battery: makers state watts, not amps (opened)**
- ePropulsion eLite (378 Wh): 250 W = 3.7 mph, 1:30; 500 W = 4.7 mph, 0:45 — [ePropulsion](https://www.epropulsion.com/products/electric-outboards/elite)
- ePropulsion kLite 750 (378 Wh), on a Crescent Lite Tackle 2 kayak: 19 W = 2 mph, 19:54; 133 W = 4 mph, 2:48; 500 W = 5.5 mph, 0:48; 750 W = 6 mph, 0:15 — [ePropulsion](https://www.epropulsion.com/products/electric-outboards/klite-750)
- ePropulsion Spirit 1.0 (1,276 Wh), 12 ft aluminium boat, one person: 125 W = 3.5 mph, 10:00; 250 W = 4.4 mph, 5:00; 500 W = 5.3 mph, 2:30; 1,000 W = 6.2 mph, 1:15 — [ePropulsion](https://www.epropulsion.com/products/electric-outboards/spirit-1)
- Torqeedo Travel S (1,080 Wh): slow 3:56, half throttle 1:58, full throttle 0:59 (sailboat column; its dinghy column prints 0:47 at full) — [Torqeedo](https://www.torqeedo.com/us/products/outboards/travel/travel/M-1160-00.html)

### Inferences
- **[B] Half thrust costs a third of the current.** Force Current at 12.8 V: 17.7 lb is 48% of 36.8 lb, and 11.1 A ÷ 33.9 A = 33%.
- **[B] The last speed step is the expensive one.** Kraken at 38.4 V, speed 19 to 20: 55.9 ÷ 36.6 = 1.53× the current for 114.7 ÷ 86.7 = 1.32× the thrust.
- **[B] 36 V does not save energy at the same thrust.** Kraken near 30 lb: 25.6 V × 10.8 A = 276 W against 38.4 V × 7.5 A = 288 W. Near 50 lb: 25.6 × 23.2 = 594 W (50.0 lb) against 38.4 × 16.6 = 637 W (53.0 lb). Higher voltage cuts amps, not watts, so compare batteries in Wh.
- **[B] NK180 amps implied by its runtimes:** 50 Ah × 90% = 45 Ah. 20%: 45 ÷ 32.2 = 1.4 A; 40%: 45 ÷ 10.0 = 4.5 A; 60%: 45 ÷ 5.2 = 8.7 A; 80%: 45 ÷ 3.2 = 14.1 A; 100%: 45 ÷ 2.25 = 20.0 A. The motor is rated 25 A, and at 25 A the same 45 Ah lasts 45 ÷ 25 = 1.8 h, not 2.25 h.
- **[B] NK180 implied speeds:** 63.91 ÷ 32.2 = 2.0 mph; 33.5 ÷ 10 = 3.4 mph; 21.53 ÷ 5.2 = 4.1 mph; 15.77 ÷ 3.2 = 4.9 mph; 12.16 ÷ 2.25 = 5.4 mph.
- Garmin's thrust is an ISO 13342 figure. No source read says how Minn Kota's or Newport's "55 lb" was measured, so do not equate pounds across brands.

### Gaps
- MotorGuide amps: motorguide.com refused (403). The Navico-hosted 2023 catalog opened, but its amp columns were scrambled. Search listings show Xi5-80 at 56 A / 24 V, Xi5-105 at 41 A / 36 V, Xi3-55 at 52 A / 12 V. **These are search-result text only; do not publish them.**
- Minn Kota's own support sites (minnkota.johnsonoutdoors.com and the help centre) refused with a bot wall or 403 and were not retried. The table comes from a third-party-hosted copy of its 2021 guide. A search result attributed to Minn Kota says it cannot specify draw below maximum; that page was not opened.
- No maker per-speed amps found for Minn Kota, MotorGuide or Newport brushed motors.
- Newport's Kayak Series: no manual or amp figure opened (newportvessels.com and a dealer returned 429). The X-55's 52 A is a different series.

## For each candidate battery: Ah, usable Wh, continuous amps, weight, cycles on one basis, waterproof rating

### Takeaway
Every 50 Ah pack in the table is rated 50 A continuous where a continuous rating is on record, with 60 A allowed for 30 minutes on several. That is below the maximum draw of Minn Kota's 80 lb (56 A), 112 lb (52 A) and QUEST (60 A) motors, so capacity alone overstates what these packs can feed.

### Cited Findings
**[A] Normalised table.** Usable Wh = nominal volts × Ah at 100% depth of discharge. "Link price" is from the brief's table (store price read 2026-12-28, codes cart-tested 2026-12-28 to 12-30). Specs are **record**; blank means the record holds no figure.

| Battery | Wh | Continuous A | Weight | Water | Link price | $/Wh |
|---|---|---|---|---|---|---|
| [Redodo 12V 50Ah Bluetooth](https://www.redodopower.com/products/12v-50ah-smart-bluetooth-lithium-battery) | 640 | 60 A for 30 min only | 11.27 lb | | $162.00 | $0.253 |
| [Timeusb 12V 50Ah](https://www.timeusbpower.com/products/timeusb-12v-50ah-lithium-trolling-motor-battery) | 640 | 50 (60 for 30 min) | 11 lb | | $161.50 | $0.252 |
| [Power Queen 12V 50Ah Classic](https://ipowerqueen.com/products/power-queen-12v-50ah-lifepo4-battery) | 640 | 50 (100 for 5 s) | 11.57 lb | | $148.05 | $0.231 |
| [LiTime 12V 50Ah TM Bluetooth](https://www.litime.com/products/12v-50ah-tm-lifepo4-battery-with-bluetooth) | 640 | 50 (60 for 30 min) | 11.27 lb | | $216.00 | $0.338 |
| [WattCycle 12V 100Ah Mini Standard](https://www.wattcycle.com/products/wattcycle-12v-100ah-mini-lifepo4-battery) | 1,280 | 100 | 20.8 lb | | $179.99 | $0.141 |
| [WattCycle 12V 100Ah TM Bluetooth](https://www.wattcycle.com/products/12v-100ah-tm-bluetooth-lifepo4-battery-trolling-motors) | 1,280 | 120 | | IP67 | $229.99 | $0.180 |
| [Redodo 12V 100Ah Group 24 Bluetooth](https://www.redodopower.com/products/12v-100ah-group-24-battery-with-bluetooth) | 1,280 | 100 | 21.8 lb | IP65 | $234.00 | $0.183 |
| [Vatrer 12V 100Ah Group 24](https://www.vatrerpower.com/products/vatrer-12v-100ah-group-24-lithium-battery) | 1,280 | 150 | | IP65 | $247.00 | $0.193 |
| [Redodo 12V 120Ah Group 24](https://www.redodopower.com/products/redodo-12v-120ah-group-24-trolling-motor-bluetooth-lithium-battery-for-3-days-fishing) | 1,536 | 120 | | | $267.30 | $0.174 |
| [VEVOR 24V 50Ah Bluetooth](https://www.vevor.com/24v-lithium-battery-c_40784/vevor-24v-50ah-lifepo4-lithium-battery-4000-cycles-50a-bms-with-bluetooth-1280wh-lithium-battery-with-low-temperature-protection-supports-8p2s-connection-for-rv-trolling-motor-marine-solar-p_010945594506) | 1,280 | 50 (manual recommends 25) | | IP65 | $249.90 | $0.195 |
| [WattCycle 24V 50Ah Group 24](https://www.wattcycle.com/products/24v-50ah-tm-bluetooth-lifepo4-battery-for-70-100lb-trolling-motors) | 1,280 | 50 (60 for 9–12 s) | 20.61 lb | IP65 | $249.99 | $0.195 |
| [Power Queen 24V 50Ah Smart](https://ipowerqueen.com/products/power-queen-24v-50ah-smart-lifepo4-battery) | 1,280 | 50 (60 for 30 min) | | IP65 | $251.68 | $0.197 |
| [Timeusb 24V 50Ah](https://www.timeusbpower.com/products/24v-50ah-lithium-trolling-motor-battery) | 1,280 | 50 (60 for 30 min) | 21.2 lb | IP65 | $256.50 | $0.200 |
| [LiTime 24V 50Ah TM Bluetooth](https://www.litime.com/products/litime-24v-50ah-tm-bluetooth-lifepo4-battery) | 1,280 | 50 (60 for 30 min) | | IP65 | $315.00 | $0.246 |
| [LiTime 24V 60Ah TM Bluetooth](https://www.litime.com/products/24v-60ah-trolling-motor-battery-with-bluetooth) | 1,536 | 60 | 26.9 lb | | $351.00 | $0.229 |
| [Redodo 24V 100Ah](https://www.redodopower.com/products/24v-100ah-lifepo4-battery) | 2,560 | 100 | 45.59 lb | | $380.70 | $0.149 |
| [Power Queen 24V 100Ah](https://ipowerqueen.com/products/power-queen-24v-100ah-lifepo4-battery) | 2,560 | 100 | 45.59 lb | IP65 | $384.93 | $0.150 |
| [WattCycle 24V 100Ah](https://www.wattcycle.com/products/wattcycle-24v-100ah-lifepo4-battery) | 2,560 | 100 | 44.0 lb | IP65 | $429.99 | $0.168 |
| [Redodo 36V 50Ah](https://www.redodopower.com/products/redodo-36v-50ah-trolling-motor-battery-with-low-temp-cutoff) | 1,920 | 50 (60 for 30 min) | 32.8 lb | | $324.00 | $0.169 |
| [Power Queen 36V 50Ah Smart](https://ipowerqueen.com/products/power-queen-36v-50ah-smart-lifepo4-battery) | 1,920 | 50 (60 for 30 min) | | | $339.52 | $0.177 |
| [LiTime 36V 50Ah Marine](https://www.litime.com/products/litime-36v-50ah-trolling-motor-lithium-battery) | 1,920 | 50 | | | $396.00 | $0.206 |
| [Power Queen 36V 100Ah Smart](https://ipowerqueen.com/products/power-queen-36v-100ah-smart-lifepo4-battery) | 3,840 | 100 (120 for 3 min) | | | $655.36 | $0.171 |
| [LiTime 36V 100Ah Bluetooth Marine](https://www.litime.com/products/36v-100ah-bluetooth-marine-lifepo4-battery) | 3,840 | 100 | 61.06 lb | | $810.00 | $0.211 |

Arithmetic for every $/Wh cell: link price ÷ Wh, e.g. $179.99 ÷ 1,280 = $0.141.
WattCycle TM's IP67 and 120 A are from a Dealectric source line read 2026-11-14, not from its product record.

**[A] Motors that carry their own battery, same units**

| System | Battery Wh | Weight | Water | Price | $/Wh (includes the motor) |
|---|---|---|---|---|---|
| [ePropulsion eLite](https://www.epropulsion.com/products/electric-outboards/elite) | 378 | 17.4 lb with bracket | none stated | $1,299 (dealer, 2026-11-21, brief) | $3.44 |
| [ePropulsion kLite 750](https://www.epropulsion.com/products/electric-outboards/klite-750) | 378 | 19.4 lb with mount | IP67 motor and battery | $1,599 (dealer, 2026-11-21, brief) | $4.23 |
| [ePropulsion Spirit 1.0 Plus](https://www.epropulsion.com/products/electric-outboards/spirit-1) | 1,276 | 42.6 lb (23.4 + 19.2) | none stated | $3,179 (2026-12-08, brief) | $2.49 |
| [Torqeedo Travel S Essential](https://www.torqeedo.com/us/products/outboards/travel/travel/M-1160-00.html) | 1,080 | 19.9 kg / 43.9 lb | battery IP67 | $3,398; brief records it sold out 2026-12-23 | $3.15 |
| [Torqeedo 1,080 Wh spare battery](https://www.torqeedo.com/travel-battery/1166-00.html) | 1,080 | 8.6 kg / 19.0 lb | IP67 | $1,599.00 | $1.48 (battery only) |
| Newport NK180 HD bundle | 1,200 | about 51 lb | | $2,139.97 (2026-12-18, brief) | $1.78 |

- Our current page gives the Spirit Plus motor as 24.9 lb. ePropulsion's table today gives the Plus 23.4 lb and the Evo 24.9 lb, while its portability text says 24.9 lb — [ePropulsion](https://www.epropulsion.com/products/electric-outboards/spirit-1). Correct or footnote the 44.1 lb total.

**[A] Cycle life: the makers do not use one basis**
- Redodo (12V 200Ah Plus): 4,000+ cycles at 100% depth of discharge, up to 15,000 at 60%. The 12V 100Ah and 36V 50Ah are 4,000+ at 100% (record) — [Redodo 36V 50Ah](https://www.redodopower.com/products/redodo-36v-50ah-trolling-motor-battery-with-low-temp-cutoff)
- ePropulsion kLite 750: "800 cycle at 80% SoH", meaning 80% of capacity remains; depth of discharge not stated (opened) — [ePropulsion](https://www.epropulsion.com/products/electric-outboards/klite-750)
- VEVOR says 4,000 cycles in its product URL only, with no conditions (record).
- Water ratings: IPX7 means up to 1 m of water for up to 30 minutes (Garmin's own footnote, opened) — [Kraken manual PDF](https://www8.garmin.com/manuals/webhelp/GUID-B3BCDA2E-E3B8-4864-840E-DA1DB2C5C670/EN-US/Force_Kraken_Trolling_Motor_OM_EN-US.pdf). IP65 packs do not carry that immersion rating.

**[A] Lead-acid baseline (opened)**
- Trojan 27TMX, 12 V Group 27 flooded: 55 lb, 105 Ah at the 20-hour rate, 85 Ah at the 5-hour rate, 175 minutes at 25 A, 45 minutes at 75 A — [Trojan](https://www.trojanbattery.com/products/27tmx-12v-flooded-battery)
- Trojan on depth: "we generally recommend a discharge of 20 to 50% of the batteries rated capacity"; it says 80% is possible — [Trojan FAQ](https://www.trojanbattery.com/resources/faqs)

### Inferences
- **[B] Usable energy, one Trojan 27TMX:** 12 V × 105 Ah × 50% = 630 Wh.
- **[B] Weight saved for about the same usable energy:**

| System | LiFePO4 | Lead-acid (27TMX at 50%) | Saved |
|---|---|---|---|
| 12 V | Redodo 50Ah: 640 Wh, 11.27 lb | 1 battery: 630 Wh, 55 lb | 55 − 11.27 = 43.7 lb |
| 24 V | WattCycle 24V 50Ah: 1,280 Wh, 20.61 lb | 2: 1,260 Wh, 110 lb | 110 − 20.61 = 89.4 lb |
| 36 V | Redodo 36V 50Ah: 1,920 Wh, 32.8 lb | 3: 1,890 Wh, 165 lb | 165 − 32.8 = 132.2 lb |

- **[B] Usable Wh per lb:** 640 ÷ 11.27 = 56.8; 1,280 ÷ 20.61 = 62.1; 1,920 ÷ 32.8 = 58.5; Trojan 630 ÷ 55 = 11.5.
- **[B] The gap at 25 A:** Trojan runs 175 min to empty, or about 175 ÷ 2 = 88 min to half; a 50 Ah LiFePO4 runs 50 ÷ 25 × 60 = 120 min to empty.
- **[B] If the buyer keeps a 20% reserve,** divide $/Wh by 0.8: WattCycle Mini $0.141 ÷ 0.8 = $0.176; Redodo 24V 100Ah $0.149 ÷ 0.8 = $0.186; Redodo 36V 50Ah $0.169 ÷ 0.8 = $0.211.
- **[B] Lifetime energy, rough only (end-of-life capacity differs):** Redodo 50Ah 640 Wh × 4,000 = 2,560 kWh; kLite 378 Wh × 800 = 302 kWh.
- **Cheapest per Wh by voltage, among packs in the table:** 12 V WattCycle Mini Standard ($0.141), 24 V Redodo 100Ah ($0.149), 36 V Redodo 50Ah ($0.169).

### Gaps
- Blank cells: not in the record, and the brands' stores were off limits. Another pass should fill Redodo 12V 50Ah's untimed continuous rating first, because the page's lead pick depends on it.
- No lead-acid price opened, so no lead-acid cost per usable Wh. (Search text showed $202 to $269 for the 27TMX; not opened.)
- Non-program rivals: Battle Born and Monster Marine returned 429. Dakota Lithium's catalogue opened and shows its 12V 100Ah Group 24 at $599.00 (regular $699.00), with no weight, amps or cycles in the readable part — [Dakota Lithium](https://dakotalithium.com/?p=18633). $599 ÷ 1,280 Wh = $0.468 per Wh, assuming 12.8 V nominal.

## Derived runtime per motor and battery pairing, and what the cited rival pages leave out

### Takeaway
On Garmin's 12.8 V table, a 12 V 100 Ah LiFePO4 pack runs the Force Current about 3.0 h flat out, 9.0 h at 17.7 lb and 12.8 h at 13.8 lb. None of the cited rival pages that opened gives amps by speed or a runtime for a motor with a separate 12, 24 or 36 V battery.

### Cited Findings
Inputs are the sourced amps above. Every cell is **[B]** and is one sum: **hours = Ah ÷ amps**, to empty. Multiply by 0.8 to keep a 20% reserve.

**Garmin Force Current, 12.8 V** ([amps](https://www8.garmin.com/manuals/webhelp/GUID-91136105-7EB2-442E-8C25-7B4CF00FC466/EN-US/GUID-5F6ADDD5-1985-4CF8-AD9B-770B529EAE04.html))

| Speed (thrust, amps) | 50 Ah | 100 Ah | 120 Ah | 100 Ah range at ±5 A |
|---|---|---|---|---|
| 20 (36.8 lb, 33.9 A) | 1.5 h | 2.9 h | 3.5 h | 2.6–3.5 h |
| 15 (24.8 lb, 17.7 A) | 2.8 h | 5.6 h | 6.8 h | 4.4–7.9 h |
| 12 (17.7 lb, 11.1 A) | 4.5 h | 9.0 h | 10.8 h | 6.2–16.4 h |
| 10 (13.8 lb, 7.8 A) | 6.4 h | 12.8 h | 15.4 h | 7.8–35.7 h |

**Garmin Force Current, 25.6 V** (same source)

| Speed (thrust, amps) | 50 Ah | 60 Ah | 100 Ah |
|---|---|---|---|
| 20 (56.0 lb, 32.8 A) | 1.5 h | 1.8 h | 3.0 h |
| 15 (36.7 lb, 15.8 A) | 3.2 h | 3.8 h | 6.3 h |
| 12 (25.7 lb, 9.2 A) | 5.4 h | 6.5 h | 10.9 h |
| 10 (19.9 lb, 6.3 A) | 7.9 h | 9.5 h | 15.9 h |

**Garmin Force Kraken / Force Pro** ([amps](https://www8.garmin.com/manuals/webhelp/GUID-B3BCDA2E-E3B8-4864-840E-DA1DB2C5C670/EN-US/GUID-9BEB843E-2C2B-450E-B9B2-F4C9F29D0C2E.html))

| Speed | 24V 50Ah | 24V 100Ah | 36V 50Ah | 36V 100Ah |
|---|---|---|---|---|
| 20 (90.0 / 114.7 lb) | 0.85 h, over 50 A | 1.7 h | 0.89 h, over 50 A | 1.8 h |
| 19 (81.7 / 86.7 lb) | 1.0 h, at the 50 A limit | 2.0 h | 1.4 h | 2.7 h |
| 15 (55.3 / 59.3 lb) | 1.8 h | 3.7 h | 2.5 h | 5.1 h |
| 14 (50.0 / 53.0 lb) | 2.2 h | 4.3 h | 3.0 h | 6.0 h |
| 12 (39.0 / 40.7 lb) | 3.1 h | 6.2 h | 4.4 h | 8.8 h |
| 10 (29.7 / 30.7 lb) | 4.6 h | 9.3 h | 6.7 h | 13.3 h |

**Garmin Force (original)** ([amps](https://www8.garmin.com/manuals/webhelp/forcetrollingmotor/EN-US/GUID-9BEB843E-2C2B-450E-B9B2-F4C9F29D0C2E.html)): 50% throttle on 24V 100Ah = 100 ÷ 14 = 7.1 h; on 36V 50Ah = 50 ÷ 10 = 5.0 h. 100%: 100 ÷ 57 = 1.8 h; 50 ÷ 54 = 0.93 h.

**Newport NK180 on a 24V 50Ah LiFePO4** ([Kayaks2Fish runtimes](https://kayaks2fish.com/newport-nk180-pro-kayak-motor)): stated at 90% discharge, 60% throttle (4.1 mph) 5.2 h; 100% (5.4 mph) 2.25 h. A 24V 100Ah doubles both, per the retailer.

**Minn Kota Endura Max 45, one forum user's readings** ([iBoats, trey22, 2017](https://forums.iboats.com/threads/tested-amp-draw-for-minn-kota-endura-max-45-amp-draw-test-numbers-accurate.691542/)): speed 50 on 100 Ah = 100 ÷ 10 = 10 h, on 50 Ah = 5 h; speed 75 = 100 ÷ 20 = 5 h and 2.5 h; full = 100 ÷ 31 = 3.2 h and 1.6 h.

**Floor at the maker's maximum amps, and whether the pack's rating covers it** ([Minn Kota amps](https://in-depthoutdoors.com/wp-content/uploads/2022/05/min_productmanual_batt-wire-selct-gde1.pdf); [Newport X-Series](https://cdn.shopify.com/s/files/1/0520/3954/9089/files/owners-manual-X-series-electric-trolling-motor-newport-vessels.pdf); [Newport L-Series](https://cdn.shopify.com/s/files/1/0520/3954/9089/files/owners-manual-L-series-electric-trolling-motor-newport-vessels.pdf); [QUEST](https://www.manualslib.com/manual/3231953/Minn-Kota-Ulterra-Quest.html?page=10))

| Motor (max amps) | 50 Ah pack rated 50 A | Bigger pack |
|---|---|---|
| Minn Kota 30 lb, 12 V (30 A) | 100 min, covered | 100 Ah: 200 min |
| Minn Kota 40/45 lb, 12 V (42 A) | 71 min, covered | 100 Ah: 143 min |
| Minn Kota 50/55 lb, 12 V (50 A) | 60 min, no headroom | 100 Ah: 120 min; 120 Ah: 144 min |
| Newport X-55, 12 V (52 A) | 58 min, 2 A over | 100 Ah: 115 min |
| Newport L-62, 12 V (58 A) | 52 min, 8 A over | 100 Ah: 103 min |
| Minn Kota 70 lb, 24 V (42 A) | 71 min, covered | 24V 100Ah: 143 min |
| Newport L-86, 24 V (48 A) | 62 min, covered | 24V 100Ah: 125 min |
| Minn Kota 80 lb, 24 V (56 A) | 54 min, 6 A over | 24V 60Ah: 64 min, covered; 100Ah: 107 min |
| Minn Kota QUEST, 24 or 36 V (60 A) | 50 min, 10 A over | 24V 60Ah: 60 min, no headroom; 100Ah: 100 min |
| Minn Kota 101 lb, 36 V (46 A) | 65 min, covered | 36V 100Ah: 130 min |
| Minn Kota 112 lb, 36 V (52 A) | 58 min, 2 A over | 36V 100Ah: 115 min |

"Over" means above the pack's untimed 50 A rating. Several packs allow 60 A for up to 30 minutes, so the time limit arrives before the charge runs out. Minn Kota says maximum draw is intermittent, so "over" is a risk at full power, not proof the pair fails.

**What the cited rival pages state and omit**
- ePropulsion eLite: watts, speed, runtime for its own 378 Wh pack. No amps, no separate battery runtime, no IP rating, no price — [ePropulsion](https://www.epropulsion.com/products/electric-outboards/elite)
- Torqeedo Travel S and Travel Ultralight: runtime for their own packs only — [Travel S](https://www.torqeedo.com/us/products/outboards/travel/travel/M-1160-00.html), [Ultralight](https://www.torqeedo.com/us/en-us/products/outboards/travel/travel-ultralight/1421-00.html)
- TrollingMotorsDirect: repeats ePropulsion's runtimes; its only amp figure is "Endura 30 draws up to 30 A on 12 V" — [trollingmotorsdirect.org](https://trollingmotorsdirect.org/epropulsion-trolling-motor/)
- Spark Powered: no motor models, Wh, runtimes or amps in the text read; last checked Dec 8, 2026 — [sparkpowered.com](https://sparkpowered.com/electric-outboard-motor)
- EMO Electric FAQ: integrated outboards last "about an hour at full throttle"; batteries "$500 and $1000 per kilowatt hour"; no amps — [emoelectric.co](https://emoelectric.co/pages/faq)
- Outside the cited list, Epoch Batteries publishes the method (100 Ah ÷ 20 A = 5 hours) and shows a Garmin throttle chart as an image, dated 2023-09-30 — [Epoch](https://www.epochbatteries.com/pages/trolling-motor-lithium-battery-run-time-how-long-will-it-last). So claim "not in the cited pages", never "nobody publishes this".

### Inferences
- **Strongest candidate for the page's new fact [A+B]:** maker-published amps at lithium voltage, turned into hours per battery. No cited page that opened states it.
- **Decoding a battery maker's runtime claim [B]:** Redodo's 120 Ah pack is sold with "up to 19.2 h" of typical 55 lb motor use (record). 120 ÷ 19.2 = 6.25 A, about one eighth of the 50 A maximum of a Minn Kota 55 lb motor.
- **Cost of the battery against integrated systems [B]:** Redodo 12V 50Ah is $162.00 ÷ 640 Wh = $0.25 per Wh; Torqeedo's spare is $1,599 ÷ 1,080 = $1.48, or 5.9×. Both are batteries without a motor, so this comparison is fair; the $/Wh of complete motors is not.
- **Problem with our current lead pick:** the page pairs a Newport Kayak Series motor with a 50 Ah pack rated 60 A for 30 minutes. If that motor is the 55 lb version and draws like Newport's X-55 (52 A), full throttle sits inside the timed rating only. The Redodo 12V 100Ah Group 24 (100 A) removes the question for $72.00 more ($234.00 − $162.00).
- Do not print low-speed hours without the tolerance. At speed 10 on 12.8 V, ±5 A turns 12.8 h into 7.8 to 35.7 h.

### Gaps
- Wind, current, hull and load are not in any figure here; Garmin's tables are calm-water tests.
- Two cited pages did not open: yachtandocean.com (404) and the device.report Torqeedo/ePropulsion chart (403). Their contents are unknown.
- ePropulsion's kLite table for a Bonafide PWR 129 read as 141 W for 10:48. 378 Wh ÷ 141 W = 2.7 h, so that cell is a misprint or a misread; not used.
- Refused or silent, not retried in disguise: motorguide.com, Minn Kota sites, Bass Pro, Dick's, BassResource, Defender, zoro.com (403 or bot wall); newportvessels.com, Eco Fishing Shop, Native Watercraft, Battle Born, Monster Marine (429); FishUSA, SwitchFisher, issuu (no answer).
