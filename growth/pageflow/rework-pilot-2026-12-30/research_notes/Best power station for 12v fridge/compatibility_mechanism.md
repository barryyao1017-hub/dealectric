# Best power station for a 12V fridge for 3 days: compatibility (angle C) and mechanism (angle D)

All pages read 2026-12-30. US models unless marked. "Manual p.N" is the PDF page. "Rated" means the maker's printed figure, not a measured voltage.

## 1. Mechanism (angle D): what decides whether the fridge keeps running

### Takeaway
A compressor fridge watches the voltage at its own plug and stops when it falls below a set level. It then stays off until the voltage climbs to a **higher restart level**. On the "High" setting (BougeRV's factory default) that restart level is 12.4 to 12.6 V, which is at or above what most stations print for their 12V socket. The setting to use on a power station is Low (or Medium where the maker says so). The second way the plan fails is a station timer that switches the 12V socket off when the load is small.

### Cited Findings

**Fridge cut-off and restart voltages, 12V supply**

| Fridge (document) | Low: off / restart | Medium: off / restart | High: off / restart | Factory default |
|---|---|---|---|---|
| Dometic CFX3 25/35/45/55/55IM/75DZ/95DZ/100 | 10.1 / 11.4 V | 11.2 / 12.2 V | 11.8 / 12.6 V | not in the short manual |
| ICECO VL45 | 9.6 / 10.9 V | 10.4 / 11.7 V | 11.1 / 12.4 V | not on the page read |
| BougeRV 30 Quart / 23 Quart | 9.6 / 10.9 V | 10.1 / 11.4 V | 11.3 / 12.5 V | High |

- Dometic row: [CFX3 short operating manual, p.9](https://www.dometic.com/externalassets/dometic-cfx3-35_9600025324_97731.pdf). The figure prints two unlabelled rows per voltage; I read the lower row as cut-off and the higher as restart.
- ICECO row: [ICECO VL45 manual, hosted by manualslib.tech](https://www.manualslib.tech/guide/896879/iceco-vl45-manual.html). Third-party host of the maker's manual.
- BougeRV row and default: [BougeRV 30/23 Quart manual, p.9](https://cdn.shopify.com/s/files/1/2672/9544/files/A3001-02803-User-Manual.pdf). "Factory default voltage protection level sets to H Mode". It restarts "after 2 minutes once the cut-in voltage is reached".

**What the fridge makers say to set**
- BougeRV: "We suggest to set high level of the fridge when connect with car battery. To set medium and low level when with other battery." The same manual names a power station as a DC source: "Connect to 12/24V DC power( use in car, truck or power station)". — [BougeRV manual, p.7-8](https://cdn.shopify.com/s/files/1/2672/9544/files/A3001-02803-User-Manual.pdf)
- BougeRV error E1 is "Input voltage too low"; one listed fix is "to adjust the battery protection level to middle or low level". — [BougeRV manual, p.12](https://cdn.shopify.com/s/files/1/2672/9544/files/A3001-02803-User-Manual.pdf)
- Dometic: High or Medium on a starter battery, Low on an accessory or dual battery. — [Dometic support, recommended settings](https://support.dometic.com/en/cfx3-coolers/What-are-the-reccommended-settings-for-the-battery-protection-system-d5f8)
- Dometic: the CFX3 checks voltage while the compressor runs, so a battery reading about 12.8 V at rest can still trip the alert. If it will not start, drop one level. "Do not use splitters, pigtails or extensions." — [Dometic support, voltage low](https://support.dometic.com/en/cfx3-coolers/My-CFX-says-ALERT-VOLTAGE-LOW-even-though-its-plugged-in-3edf)
- Dometic E31 "cooler has stopped working on DC due to low voltage"; listed causes include "Battery protection is set too high". — [Dometic support, E31](https://support.dometic.com/en/cfx3-coolers/ALERT-E31-Low-voltage-8032)

**Current: running load against a 10 A socket**
- Dometic CFX3 45: rated DC input 8.2 A; average 1.03 Ah/h at 12 V, 32°C ambient, 4°C inside. — [Dometic CFX3 45 product page (global site)](https://www.dometic.com/en/product/dometic-cfx3-45-9620009573)
- Dometic describes rated input current as the highest current the unit would draw, and recommends 12 AWG wire for DIY wiring. — [Dometic support, power draw](https://support.dometic.com/en/cfx-coolers/How-do-I-calculate-how-much-power-a-CFX3-will-draw-c6cc)
- BougeRV 30/23 Quart: 45 W in ECO mode, 60 W in MAX. — [BougeRV manual, p.8](https://cdn.shopify.com/s/files/1/2672/9544/files/A3001-02803-User-Manual.pdf)
- ICECO VL45: 0.348 kWh per 24 h, which the manual calls a laboratory figure. — [ICECO VL45 manual](https://www.manualslib.tech/guide/896879/iceco-vl45-manual.html)

**Compressor-controller maker (Secop, BD35F.2 / BD35K.2 controller 101N0226)**
- "The compressor stops and restarts according to the voltage measured on the + and - terminals of the electronic unit." Factory setting: off at 10.4 V, restart at 11.7 V. — [Secop instructions, April 2025](https://www.secop.com/fileadmin/user_upload/technical-literature/electronic-units-instructions/bd35f2_bd35k2_electronic_unit_101n0226_12-24vdc_04-2025_desi102l102.pdf)
- "Avoid extra junctions in the power supply system to prevent voltage drop from affecting the battery protection setting." Maximum cable at 12 V: 13 AWG 8 ft, 12 AWG 13 ft, 10 AWG 20 ft, 8 AWG 33 ft. A 15 A fuse is mandatory. — [same Secop sheet](https://www.secop.com/fileadmin/user_upload/technical-literature/electronic-units-instructions/bd35f2_bd35k2_electronic_unit_101n0226_12-24vdc_04-2025_desi102l102.pdf)
- The sheet lists "Start current: ≥ 20A" under absolute maximum limits. It is a controller figure. It does **not** show that any fridge here pulls 20 A from a station. — [same Secop sheet](https://www.secop.com/fileadmin/user_upload/technical-literature/electronic-units-instructions/bd35f2_bd35k2_electronic_unit_101n0226_12-24vdc_04-2025_desi102l102.pdf)

**How far a station lets its own socket sag (Anker C1000 Gen 2)**
- Fault E0014: "The voltage of the car socket is above 14.4V or below 10.4V." The socket is rated 12 V, 10 A, 120 W. — [Anker C1000 Gen 2 US manual, p.17-18](https://m.media-amazon.com/images/I/E1+CaHc8ZIL.pdf). The cover text does not name the model; I matched it by its specs (2,000 W, 120 V, 1,600 W UltraFast, 600 W solar). The C2000 Gen 2 manual shows no such limit in its readable text.

**An owner's report (anecdote, not a test)**
- June 2025, GoFastCampers forum: a Dometic CFX3 55 on an EcoFlow DELTA 2 "randomly shuts off on 12v DC" but ran on AC, with the fridge on Low and the EcoFlow 12V timeout off. A second owner with the same symptom traced it to the DC cable: "The cable failed at the cig plug side." A third said the 12V-timeout suggestion "fixed it for me". — [GoFastCampers thread](https://forum.gofastcampers.com/t/ecoflow-dometic-issues/15861?page=2)

### Inferences
- **Restart margin = station's rated socket voltage minus the fridge's restart voltage** (before any cable loss):

| Rated socket | CFX3 Low / Med / High | ICECO VL45 Low / Med / High | BougeRV Low / Med / High |
|---|---|---|---|
| 12.6 V (EcoFlow DELTA 2 Max, DELTA 3 Max) | +1.2 / +0.4 / 0.0 V | +1.7 / +0.9 / +0.2 V | +1.7 / +1.2 / +0.1 V |
| 12 V (BLUETTI Elite 200 V2 and AC200L, Jackery 2000 v2, Anker C2000 Gen 2) | +0.6 / -0.2 / -0.6 V | +1.1 / +0.3 / -0.4 V | +1.1 / +0.6 / -0.5 V |

- On printed figures, Low is the only setting that clears the restart level for all three fridges on every station. "12 V" is a nominal label and the real socket may sit higher, so a negative margin is a risk to remove by choosing Low, not proof of failure.
- Anker's C1000 Gen 2 reports a socket fault only below 10.4 V. A CFX3 stops at 11.8 V on High and 11.2 V on Medium, so the fridge can stop while the station still shows no fault. On Low (10.1 V) the station's limit comes first.
- One CFX3 45 at its rated maximum uses 8.2 of 10 A (82%). Two on one 10 A socket would exceed it (16.4 A).
- 72 h on the makers' own averages: CFX3 45, 1.03 Ah/h x 12 V x 72 h = 890 Wh; ICECO VL45, 0.348 kWh x 3 = 1,044 Wh. Station losses are not included.

### Gaps
- No named measurement of socket voltage under fridge load was found for any candidate.
- No start current was found for any named fridge.
- I did not confirm which compressor controller these fridges use, so Secop's sheet explains the mechanism, not a given fridge.

## 2. Compatibility (angle C): station by station

### Takeaway
BLUETTI's Elite 200 V2 needs one setting changed first: its ECO modes ship **on**, and BLUETTI says to disable ECO for refrigerators. The EcoFlow DELTA 2 Max manual says its 12V output does not shut off by itself, and Anker's C2000 Gen 2 only times out an empty socket. The Anker S2000 and BLUETTI FridgePower have no 12V output for a fridge.

### Cited Findings

| Station | 12V output (maker) | What switches it off (maker) | Do this for a fridge |
|---|---|---|---|
| EcoFlow DELTA 2 Max | Car outlet 12.6 V, 10 A, 126 W, shared with two DC5521 ports | "After the 12V DC output power button is turned on, the product will not shut off automatically." | Press the 12V button; check the app's 12V timeout (see Gaps) |
| EcoFlow DELTA 3 Max | 12.6 V, 10 A, 126 W total | Manual describes a timeout for AC only | Use 12V; on AC, set AC timeout to "never" |
| BLUETTI Elite 200 V2 | 12 V / 10 A | AC-ECO and DC-ECO "enabled by default"; shuts the output "after a period of low or no load" | Turn ECO off |
| BLUETTI AC200L | 12 V / 10 A, "*All Regulated" | not read | not read |
| BLUETTI Elite 200 mini | 12 V / 30 A Anderson, up to 360 W | not on the product page | Needs Anderson wiring; the page lists no car socket |
| BLUETTI FridgePower | none in the spec table | DC-ECO 5-20 W, auto-off after 1-4 h, off by default | AC only |
| Jackery Explorer 2000 v2 (JE-2000D) | 12 V, 10 A max | Energy Saving Mode on by default: all outputs off after 12 h at or below 2 W (car), 2 W (USB), 25 W (AC) | Turn Energy Saving Mode off |
| Anker SOLIX C2000 Gen 2 | 12 V, 10 A | Socket off "if no plug is detected for more than 5 hours"; can be disabled | Leave the fridge plugged in |
| Anker SOLIX S2000 | None ("12V DC Port": No) | not applicable | AC adapter only |

Sources by row:
- DELTA 2 Max: [EcoFlow DELTA 2 Max manual, p.6 and p.12](https://cdn.shopify.com/s/files/1/0922/0059/9919/files/EcoFlow_DELTA_2_Max_User_Manual.pdf). On AC the button shuts down after 12 hours without load, and the manual warns that "intermittent loads like refrigerators" may trigger the AC timeout (p.2, p.5).
- DELTA 3 Max: [EcoFlow US online manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US).
- Elite 200 V2: [BLUETTI Elite 200 V2 manual V2.0 (120 V), p.16 and p.22](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf). Full line: "Disable the ECO mode when connecting small devices under 60W or critical appliances such as lights and refrigerators." AC button in settings toggles both ECO modes; the app controls them separately.
- AC200L: [BLUETTI AC200L page](https://www.bluettipower.com/pages/ac200l). This is the only maker page read that uses the word "regulated" for the 12V socket.
- Elite 200 mini: [BLUETTI product page](https://www.bluettipower.com/products/elite-200-mini-portable-power-station). BLUETTI says the port connects to an RV's 12V panel "to run the fridge, water pump, and lights directly". It also states 15 W standby draw.
- FridgePower: [BLUETTI FridgePower manual V2.0, p.19 and p.23](https://s4.bluettipower.com/bluetti_lgf/support/2026/06/6f0c4eaf-29b6-49ee-8d4c-956c07f7fe52.pdf). The name refers to a household refrigerator.
- Jackery 2000 v2: [Jackery JE-2000D US manual, p.3 and p.5](https://manuals.plus/m/f16d0285cceadcd8da75327582af9e0a99f2e1e61351b6f17379469b7e39575e.pdf). The cover says "Explorer 2000"; its 2,042 Wh and 39.5 lb match the v2. To disable: long-press the AC and Main Power buttons until the icon goes out.
- C2000 Gen 2: [Anker C2000 Gen 2 manual, p.9 and p.16](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf).
- S2000: [Anker US S2000 page](https://www.ankersolix.com/products/s2000-portable-power-station).

**ECO thresholds on another BLUETTI model**
- AC180: DC threshold 5-10 W, AC 10-30 W, for 1, 2, 3 or 4 hours. — [AC180 manual, manualslib.de](https://www.manualslib.de/manual/1012764/Bluetti-Ac180.html?page=17)

**Makers that name portable-fridge use**
- Anker says the C2000 Gen 2 can "power a portable fridge for 7 days", tied to its 9 W idle claim; the page does not name the fridge. — [Anker US C2000 Gen 2](https://www.ankersolix.com/products/c2000-gen2)
- Anker Australia says the S2000 ran an Anker 58L EverFrost car fridge "for up to 10 days at a 4°C setting", verified by TÜV SÜD, and that it has "no dedicated 12V DC port". It quotes 10 W active idle; Anker's US page claims 6 W. — [Anker AU blog](https://www.ankersolix.com/au/blogs/news/best-compact-power-station-for-a-4wd-touring-fridge-2026); [Anker US S2000](https://www.ankersolix.com/products/s2000-portable-power-station)
- StorageReview (Dylan Dougherty, 2025-04-25) says the Elite 200 V2's 12V/10A outlet suits "portable coolers" and that ECO can be toggled on AC or DC. — [StorageReview](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review)

### Inferences
- A cycling fridge is unlikely to trip Jackery's timer, since it would have to stay at or below 2 W for 12 hours straight. A 1-4 hour ECO window is the tighter risk, for example a well-chilled fridge on a cool night. The Elite 200 V2 manual gives no threshold or time, so do not print one for it.
- The S2000 avoids the low-voltage problem because the fridge runs from its AC adapter, but the inverter must stay on for all 72 hours.

### Gaps
- **Possible conflict on the DELTA 2 Max.** A search summary said a DELTA 2 Max document lists a 12V DC timeout defaulting to 12 hours. The copies I tried did not open (REI returned 403; another download was incomplete). The manual I read says the output does not shut off automatically. Safe wording: "the manual says it stays on; confirm the 12V timeout in the EcoFlow app".
- EcoFlow, Jackery and Anker do not use "regulated" for the 12V socket in the documents read.

## 3. What the cited rival pages do not state

### Takeaway
None of the seven third-party and BLUETTI pages I could read gives a fridge's cut-off or restart voltage, or any station's 12V auto-off behaviour. The strongest addition is the restart-voltage table joined to each station's rated socket voltage and default timer.

### Cited Findings

| Page | 12V socket rating | "Regulated" | 12V fridge | Auto-off / ECO | Fridge cut-off voltage |
|---|---|---|---|---|---|
| [GearRanking, DELTA 2 Max](https://www.gearranking.com/power-stations/ecoflow-delta-2-max/) | "Yes", no volts or amps | no | no | no | no |
| [Solar Waypoint, 3-way](https://www.solarwaypoint.com/compare-power-stations/anker-solix-c2000-gen-2-vs-bluetti-ac200l-vs-ecoflow-delta-2-max/) | no rating | no | general mention | no | no |
| [Solar Waypoint, vs F2000](https://www.solarwaypoint.com/ecoflow-delta-2-max-vs-anker-f2000/) | watts only | no | "portable fridges", general | no | no |
| [StationArena, vs AC200L](https://stationarena.com/versus/ecoflow-delta-2-max-vs-bluetti-ac200l) | 12.6 V / 10 A and 12 V / 10 A | no | no | no | no |
| [StationArena, vs F2000](https://stationarena.com/versus/ecoflow-delta-2-max-vs-anker-solix-f2000) | 12.6 V / 10 A (DELTA 2 Max) | no | no | no | no |
| [Power Station Geek, F2000](https://powerstationgeek.com/product-review/anker-solix-f2000-review/) | 270 W | no | says one can run from the socket | no | no |
| [BLUETTI AC200L page](https://www.bluettipower.com/pages/ac200l) | 12 V / 10 A | **yes** | no | no | no |

- The EcoFlow DELTA 2 Max manual, which ChatGPT cited, **does** state 12.6 V / 10 A and that the 12V output does not shut off automatically. Those two facts are not new to ChatGPT on their own. — [EcoFlow manual](https://cdn.shopify.com/s/files/1/0922/0059/9919/files/EcoFlow_DELTA_2_Max_User_Manual.pdf) (same manual, different host from the cited copies)

### Inferences
- New against the pages read: fridge restart voltages; BLUETTI's "disable ECO for refrigerators" with ECO on by default; Jackery's 2 W / 12 h rule; Anker's 5-hour plug detection.

### Gaps
- Rival pages were checked through a page-reading tool's summary, not a line-by-line read.
- Not checked: BuyerDecision (403), the WebstaurantStore manual copy, shop.bluettipower.com, and the AC200L product page's specs (text was cut off).

## Unsourced (looked for, not usable as fact)
- **Anker C1000 car socket shutting off below 10 W for an hour:** appeared in search summaries of Anker support and community pages; the pages returned 404 or no article text. It concerns the older C1000, not the C2000 Gen 2.
- **BLUETTI AC180 failing to start a Dometic CFX3 25, and AC180 socket voltage readings:** seen in search summaries only; the forum links now redirect to a home page.
- **Alpicool cut-off voltages:** sources in search disagreed on the Medium value and the C20 page returned 403.
- **EcoFlow DELTA Max 2000 12V sag:** DIY Solar Forum thread returned 403.
- **Elite 200 mini manual:** none found. **Anker C1000 Gen 2 auto-off rule:** some pages of the manual would not extract, so its car-socket timer text was not read.
