# Angles A (Normalise) and B (Derive): best portable power station for a 12V fridge for 3 days

All pages read 2026-12-30 unless a line says otherwise. US models and USD.
Tags: **[A]** normalise, **[B]** derive. **(raw)** = checked in the page or manual text itself. **(via fetch)** = quoted by the fetch tool from the opened page, not checked again in the raw text.

**Short names for the two testers used most**
- **TTM** = The Technology Man (reviewer signs as Gidon). Method is described: overnight percentage drop with no load and ECO off, then a full discharge at 20 A.
- **PSG** = Power Station Geek. Its methodology page says its measured figures are its own bench tests with 12 V and AC recorded separately, but its reviews also speak of "available bench data" and "testers", so its provenance is less certain. PSG gives no load for the 12 V tests. Its F2000 page is one of the rival pages ChatGPT got for this question.

**Best finding for the page**
A 12 V fridge averages only about 12.6 W, so the station's own idle draw matters as much as its battery size. The same station runs the same fridge about 1.6 to 1.9 times longer from the 12 V port than with the inverter on:
- BLUETTI Elite 300: 7.4 days against 3.9 (TTM inputs)
- EcoFlow DELTA 3 Max Plus: 3.8 days against 2.4 (TTM inputs)
- Direct test of the same effect: 53 h on 12 V against 32 h on AC, same fridge and station (Mike Sokol)

Our current page ranks stations on inverter-on idle, which is the wrong figure for a fridge plugged into the 12 V socket.

## What does a typical 12 V compressor fridge (40-50 qt) draw per day?

### Takeaway
Use **about 300 Wh/day at 90°F** for a 45 L fridge held at 39°F (Dometic's own spec), and **450 Wh/day** as the hot or hard-use case (Notebookcheck's upper figure). Used as a deep freezer, the load is far higher.

### Cited Findings
| Fridge | Stated figure | Conditions | Wh/day | Source |
|---|---|---|---|---|
| Dometic CFX5 45 (SKU 97000050755, the SKU on Dometic's US list) | 1.05 Ah/h at 12 V (raw) | 32°C (90°F) ambient, 4°C (39°F) inside | 1.05 × 12 × 24 = **302** | [Dometic product page](https://www.dometic.com/en/product/cfx5-45-electric-cooler-97000050755); US SKU and $1,049.99 price: [Dometic US](https://www.dometic.com/en-us/outdoor/coolers/electric-coolers/dometic-cfx5-45-378690) |
| Dometic CFX3 45 | 1.03 Ah/h at 12 V (raw) | 32°C ambient, 4°C inside | 1.03 × 12 × 24 = **297** | [Dometic](https://www.dometic.com/product/dometic-cfx3-45-9600025318) |
| ICECO VL45 | 0.348 kWh per 24 h (via fetch) | Not given; "only suitable for laboratory testing" | **348** | [ICECO VL45 manual, ManualsLib](https://www.manualslib.com/manual/3718376/Iceco-Vl45.html) |
| BougeRV 53 qt E-Series, full | 280 Wh Eco, 384 Wh Max, measured over 24 h (via fetch) | Days mid-to-upper 70s°F, nights mid-to-upper 60s°F; setpoint not stated | **280 / 384** | [John Serbell, Gnomad Home, 2021-06-10](https://gnomadhome.com/bougerv-vanlife-fridge-review/) |
| BougeRV Rocky 40 (39 L) | "sometimes under 200 Wh" a day, up to 450 Wh in higher heat (via fetch) | 5°C (41°F) inside, outdoors; temperatures not given | **under 200 to 450** | [Marc Herter, Notebookcheck, 2025-07-31](https://www.notebookcheck.net/BougeRV-Rocky-40-Review-The-Portable-Fridge-Freezer-for-the-Road.1074057.0.html) |
| Vitrifrigo portable, as a freezer at -7°F | about 670 Wh a day drawn from the station's battery (raw) | Room about 70°F, unit near a radiator | **670** (includes station losses) | [Mike Sokol, RVelectricity, 2023-01-13](https://rvelectricity.substack.com/p/danfoss-12-volt-dc-vs-120-volt-ac) |

- [A] Between cycles a fridge draws very little: "about one watt" once at temperature, 40-60 W while cooling in Max mode (BougeRV Rocky 40) — [Notebookcheck](https://www.notebookcheck.net/BougeRV-Rocky-40-Review-The-Portable-Fridge-Freezer-for-the-Road.1074057.0.html)
- [A] 4X4 Australia assumes a much lighter load for a 35 L fridge: 0.8 A × 13 V = 10.4 W, about 250 Wh/day (raw). Its fridge hours are calculated from energy at the AC outlet, not timed on 12 V — [4X4 Australia, 2026-09-21](https://www.4x4australia.com.au/gear/best-portable-power-stations)

### Inferences
- [B] 302 Wh/day ÷ 24 = 12.6 W average. ChatGPT's "20 W typical" equals 480 Wh/day, above every fridge-mode figure in the table, so it oversizes for a 45 L fridge kept at 39°F.
- The makers' figures are not on one basis: only Dometic states both temperatures. Do not rank fridges from this table.

### Gaps
- Alpicool: no sourced Wh/day with an ambient temperature. The CF45 "45 kWh/year" appeared only in a search result; page not opened.
- BougeRV: no maker figure with an ambient temperature found.
- OutdoorGearLab's CFX3 45 and CFX5 45 pages (measured power use) did not load.
- A CFX5 45 figure of 0.76 Ah/h appears in search results for EU and Australian SKUs. Not opened; do not mix it with the US SKU's 1.05.

## For each candidate station: usable Wh from 12 V, regulation, idle, auto-shutoff, cycle life

### Takeaway
Measured 12 V delivery exists for eight current or cited stations and ranges from 81% to 95% of rated capacity. DC-side idle is a fraction of inverter idle. Shutoff rules differ by model: the BLUETTI Elite 200 V2 ships with its low-load DC shutoff **on**, while the Elite 300 and Elite 100 V2 ship with it **off**.

### Cited Findings

**[A] Energy delivered and idle draw, 12 V side against AC side**

Idle watts = percent lost per hour × rated Wh, except where the tester gives watts.

| Station (rated Wh) | From 12 V | From AC | Idle, DC only | Idle, inverter on | Source |
|---|---|---|---|---|---|
| BLUETTI Elite 300 (3,014.4) | 2,866 Wh, 95%, 20 A load on the XT90 port (raw) | 2,819 Wh, 94%, 1 kW load (raw) | "less than 4 W": 2% in 16 h (raw) | about 19 W: 10% in 16 h (raw) | [TTM, 2026-03-25](https://thetechnologyman.com/bluetti-elite-300-review-3kwh-capacity-but-there-are-compromises/) |
| BLUETTI Elite 300, second tester | 2,826 Wh, 93% (raw) | 2,760 Wh, 91% (raw) | 0.16%/h = 4.8 W (raw) | 0.5%/h = 15 W (raw) | [PSG](https://powerstationgeek.com/product-review/bluetti-elite-300-review/) |
| EcoFlow DELTA 3 Max Plus (2,048) | 1,892 Wh, 92%, 20 A load on the Anderson port (via fetch) | 1,898 Wh, 93% (via fetch) | about 9 W: 7% in 16 h (via fetch) | about 22 W: 13% in 12 h (via fetch) | [TTM, 2026-01-28](https://thetechnologyman.com/ecoflow-delta-3-max-plus-a-clear-no-nonsense-review/) |
| EcoFlow DELTA 3 Max Plus, second tester | 1,830 Wh, 89% (raw) | 1,740 Wh, 84% (raw; the page also prints 1,720) | 0.33%/h = 6.8 W (raw) | 0.9%/h = 18 W (raw) | [PSG](https://powerstationgeek.com/product-review/ecoflow-delta-3-max-plus-review/) |
| Anker SOLIX C2000 Gen 2 (2,048) | 1,875 Wh, 91% (raw) | 1,760 Wh, 85% (raw; the page also prints 1,741) | "nothing measurable" (raw) | 0.41%/h = 8.4 W (raw) | [PSG](https://powerstationgeek.com/product-review/anker-solix-c2000-gen-2-review/) |
| BLUETTI AC200L (2,048) | 1,697 Wh, 82% (raw) | 89% (raw) | 0.3%/h = 6.1 W (raw) | 0.5%/h = 10 W (raw) | [PSG](https://powerstationgeek.com/product-review/bluetti-ac200l-review/) |
| Anker SOLIX F2000 (2,048) | 1,738 Wh, 84% (raw) | 1,850 Wh, 90% (raw) | "no loss the meter could detect" (raw) | 1.5%/h = 31 W (raw) | [PSG](https://powerstationgeek.com/product-review/anker-solix-f2000-review/) |
| EcoFlow DELTA 2 Max (2,048) | 1,676 Wh, 81% (raw) | 1,790 Wh, 87% (raw) | no figure | 0.8%/h = 16 W (raw) | [PSG](https://powerstationgeek.com/product-review/ecoflow-delta-2-max-review/) |
| EcoFlow DELTA 3 Plus (1,024) | 909 Wh, 88% (raw) | 880 Wh (raw) | no figure | 2.5%/h = 26 W (raw) | [PSG](https://powerstationgeek.com/product-review/ecoflow-delta-3-plus-review/) |
| BLUETTI Elite 100 V2 (1,024) | 879 Wh, 85% (raw) | 890 Wh, 86% (raw) | no figure | about 1%/h = 10 W (raw) | [PSG](https://powerstationgeek.com/product-review/bluetti-elite-100-v2-review/) |

**[A] Stations with no 12 V measurement found (inverter-side figures only)**
- Jackery Explorer 2000 v2: 90% efficiency, about 17 W idle (via fetch) — [The Solar Lab](https://www.thesolarlab.com/review/jackery-explorer-2000-v2-review)
- EcoFlow DELTA 3 Max: 79% efficiency, about 27 W idle, calculated, inverter on (via fetch) — [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-3-max)
- EcoFlow DELTA 2 Max: 86% inverter efficiency, about 13.6 W idle, inverter on (via fetch) — [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-2-max-review)
- BLUETTI Elite 200 V2: 94% efficiency, 9.5 W idle; the review does not say which outputs were on (via fetch) — [The Solar Lab](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review). BLUETTI's own manuals disagree on self-consumption: "about 10W" in [US manual V1.2](https://s4.bluettipower.com/bluetti/purchasePageBiz/2024/11/Elite%C2%A0200%C2%A0V2%C2%A0User%20Manual%20US%20EN-1731395730059-2589.pdf) (raw), "about 13W" in [EU manual V4.0](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/05/Elite_200_V2_User_Manual_EU_EN-DE-NEW-1780129368905-8e7c.pdf) (raw).
- Anker SOLIX C2000 Gen 2: 89% efficiency; Anker's 9 W idle applies with "only the screen and USB ports" active, and it measured about 18 W with AC on standby (via fetch) — [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2). **Conflict:** PSG's 0.41%/h is 8.4 W with the inverter awake, less than half that.

**[A] Anker SOLIX S2000 has no 12 V port**
- "Leider keinen KFZ- oder anderen DC-Ausgang" (no car or other DC output); 1,778 to 1,969 Wh usable depending on load; 2.5-2.8 W idle with the outlets on (via fetch) — [Michael Barton, Techtest, 2026-10-04](https://techtest.org/anker-solix-s2000-test-kompakte-2000-wh-powerstation-mit-extrem-effizientem-usv-modus/)
- PSG: 1,920 Wh from AC, 0.08%/h = 1.6 W idle (raw) — [PSG](https://powerstationgeek.com/product-review/anker-solix-s2000-review/)

**[A] Will the 12 V port switch itself off while the fridge is between cycles?**

| Station | Rule in the maker's manual | Default | Source |
|---|---|---|---|
| BLUETTI Elite 200 V2 | "shuts off the AC or DC output after a period of low or no load"; tells you to disable ECO for "critical appliances such as lights and refrigerators" (raw) | **ON** | [US manual V1.2](https://s4.bluettipower.com/bluetti/purchasePageBiz/2024/11/Elite%C2%A0200%C2%A0V2%C2%A0User%20Manual%20US%20EN-1731395730059-2589.pdf); same wording in the 2026 EU V4.0 |
| BLUETTI Elite 300 | DC-ECO threshold 5-20 W, timer 1-4 h, set in the app; same refrigerator warning (raw) | **OFF** | [US manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) |
| BLUETTI Elite 100 V2 | DC-ECO threshold 5-20 W, timer 1-4 h; same refrigerator warning (raw) | **OFF** | [US manual V5.1](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/05/Elite%C2%A0100%C2%A0V2%C2%A0User%20Manual%20US%20EN-FR-compressed-1778644662971-cfcb.pdf) |
| Anker SOLIX C2000 Gen 2 | Car socket turns off "if no plug is detected for more than 5 hours". It senses the **plug**, not the load; can be disabled (raw) | On, harmless with a fridge plugged in | [Manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf) |
| EcoFlow DELTA 2 Max | Once the 12 V DC button is on, "the product will not shut off automatically" (via fetch) | Stays on | [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-2-max-portable-power-station?lang=en_US) |
| EcoFlow DELTA 3 Max and 3 Max Plus | Manuals describe an idle auto-off for the **AC** port only; no 12 V rule stated (via fetch) | Not stated for 12 V | [3 Max](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US), [3 Max Plus](https://manuals.ecoflow.com/us/product/delta-3-max-plus?lang=en_US) |

- BLUETTI's app manual for the Elite 200 V2 recommends setting DC-ECO to 4 hours and 10 W, and says the DC button must be pressed again to restore output (raw) — [app manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/996c1d0c-4ed7-4fbd-a24b-ccbbfd0b8c68.pdf)

**[A] 12 V voltage and regulation**
- Maker ratings: EcoFlow DELTA 2 Max and DELTA 3 Max 12.6 V, 10 A, 126 W; DELTA 3 Max Plus 12.6 V, 30 A, 378 W total (car socket 10 A, Anderson 30 A) — manuals linked above. Elite 300: 12 V 10 A car socket plus 12 V 30 A port (raw). Elite 200 V2, Elite 100 V2 and C2000 Gen 2: 12 V, 10 A (raw).
- Measured by Colin Dedman's lab for [4X4 Australia, 2026-09-21](https://www.4x4australia.com.au/gear/best-portable-power-stations) (raw): BLUETTI Elite 100 V2 13.6 V; Anker F2000 13.3 V; Jackery Explorer 1000 12.9 V; EcoFlow DELTA 2 12.8 V; Renogy Phoenix 222 **11-17 V, "unregulated"**. Australian units.
- Why it matters: ICECO's VL ProS manual cuts the compressor at 9.6 V (LOW), 10.1 V (MED) or 11.1 V (HIGH), and restarts at 10.9, 11.4 or 12.4 V (raw) — [ICECO manual](https://cdn.shopify.com/s/files/1/0053/1536/2906/files/ICECO_VL_PRO_Single_Zone.pdf)

**[A] Cycle life, with the end point each source uses**

| Station | Rating | End point | Source |
|---|---|---|---|
| BLUETTI Elite 300 | 6,000+ | 80% | [StorageReview spec table, 2026-08-27](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box) (via fetch) |
| Anker SOLIX C2000 Gen 2 | 4,000 | 80% | [Anker US](https://www.ankersolix.com/products//c2000-gen2) (via fetch) |
| EcoFlow DELTA 3 Max Plus | 3,500 | 80% | [PSG](https://powerstationgeek.com/product-review/ecoflow-delta-3-max-plus-review/) (raw; not in EcoFlow's manual) |
| EcoFlow DELTA 2 Max | 3,000 | 80% | [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-2-max-portable-power-station?lang=en_US) (via fetch) |

From our own records in the brief, not reopened: Elite 200 V2 6,000+ to 80%; Elite 100 V2 4,000+ to 80%; Anker S2000 6,000 to 80% and 10,000 to 60%; Jackery Explorer 1000 v2 4,000 to **70%**.

**US store prices read today**
- BLUETTI Elite 300 $1,299; Elite 200 V2 $949, "expected to ship in late January" for orders from Dec 27 — [Elite 300](https://www.bluettipower.com/products/elite-300-portable-power-station), [Elite 200 V2](https://www.bluettipower.com/products/elite-200-v2-portable-power-station)
- EcoFlow DELTA 3 Max **$899** (our page and the brief say $949) — [EcoFlow US](https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh), read through the store search tool; the product page itself returned HTTP 429
- Jackery Explorer 2000 v2 **$999, "In stock"** (our page says $1,129 at Jackery) — [Jackery US](https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station), store search tool, same limit
- Anker C2000 Gen 2: orders from Dec 24 "will ship within 5-13 weeks" — [Anker US](https://www.ankersolix.com/products//c2000-gen2). Price not shown on the page I read; the brief has $999.99 (read 2026-12-30).

### Inferences
- [A] The Elite 200 V2 shutoff is a real but conditional risk. A resting fridge (about 1 W) is under the 10 W threshold, but the port cuts only if the compressor stays off for the whole timer. That is unlikely in heat, more likely on cold nights or with a barely opened, full fridge. Turning DC-ECO off removes it.
- [A] A fridge set to HIGH battery protection needs 12.4 V to restart after a cut-out. The measured 12.8-13.6 V clears that before cable loss; the LOW setting is the safe choice on a power station.
- [A] Do not convert Jackery's 70% rating to 80%. No source gives its fade curve; print the end point beside the number.

### Gaps
- **Jackery Explorer 2000 v2:** no 12 V delivery or DC idle found, and its manual could not be opened (one copy truncated, one blocked). The Explorer 2000 **Plus** manual turns all outputs off after 12 h when the car port is at or below 2 W, on by default — [Plus manual](https://images.thdstatic.com/catalog/pdfImages/29/294b06bd-196e-4a98-882e-8b6dfd01b283.pdf) (raw). Different model; do not print it as the v2's rule.
- **BLUETTI Elite 200 V2, EcoFlow DELTA 3 Max:** no measured 12 V delivery or DC-only idle found. PSG has no Elite 200 V2 page at the expected address (404).
- **EcoFlow DELTA 2 Max:** 12 V delivery found, DC-only idle not found.
- PSG's two "nothing measurable" DC idle results (C2000 Gen 2, F2000) mean below its meter's resolution, not zero.
- No source labels the main candidates' ports "regulated" in the maker's own words. Print the volts, not the word.
- PSG's Jackery 1000 v2, Anker C1000 Gen 2 and DELTA 3 Classic pages loaded, but my text search found no 12 V figures in them.

## Derived: days of fridge runtime per station, and solar to run indefinitely

### Takeaway
On measured 12 V figures, four stations in the 2 kWh class (DELTA 3 Max Plus, C2000 Gen 2, AC200L, F2000) and the 3 kWh Elite 300 pass 3 days with a 300 Wh/day fridge. In the 450 Wh/day case only the Elite 300 clears 3 days on both testers' figures with room to spare. A 1 kWh station does not reach 3 days without solar.

### Cited Findings

**[B] Formula, one line per figure**

`days = rated Wh ÷ (fridge Wh/day ÷ delivery % + idle W × 24)`

Fridge: 302 Wh/day (Dometic CFX5 45 at 90°F) and 450 Wh/day (Notebookcheck's hot case). Station inputs and their source links are in the table above.

**Fridge in the 12 V port, inverter off**

| Station | Arithmetic at 302 Wh/day | Days at 302 | Days at 450 | Largest fridge load that still lasts 3 days |
|---|---|---|---|---|
| BLUETTI Elite 300 (TTM) | 3,014 ÷ (302 ÷ 0.951 + 3.8 × 24) | **7.4** | 5.3 | 869 Wh/day |
| BLUETTI Elite 300 (PSG) | 3,014 ÷ (302 ÷ 0.938 + 4.8 × 24) | **6.9** | 5.1 | 833 Wh/day |
| EcoFlow DELTA 3 Max Plus (TTM) | 2,048 ÷ (302 ÷ 0.924 + 9.0 × 24) | **3.8** | 2.9 | 432 Wh/day |
| EcoFlow DELTA 3 Max Plus (PSG) | 2,048 ÷ (302 ÷ 0.894 + 6.8 × 24) | **4.1** | 3.1 | 465 Wh/day |
| BLUETTI AC200L (PSG) | 2,048 ÷ (302 ÷ 0.829 + 6.1 × 24) | **4.0** | 3.0 (2.97) | 443 Wh/day |
| Anker C2000 Gen 2, cautious | 2,048 ÷ (302 ÷ 0.916 + 9 × 24) | **3.7** | 2.9 | 427 Wh/day |
| Anker C2000 Gen 2, ceiling | 2,048 ÷ (302 ÷ 0.916 + 0) | 6.2 | 4.2 | 625 Wh/day |
| Anker F2000, ceiling only | 2,048 ÷ (302 ÷ 0.849 + 0) | 5.8 | 3.9 | 579 Wh/day |
| EcoFlow DELTA 2 Max, ceiling only | 1,676 ÷ 302 | 5.5 | 3.7 | not computable without DC idle |

- "Ceiling" rows assume zero idle because the tester's meter read nothing, or no figure exists. Never print them as expected runtimes.
- "Cautious" for the C2000 Gen 2 uses Anker's advertised 9 W, which The Solar Lab says applies with the screen and USB on. Nobody has published it for the 12 V socket.

**Same 302 Wh/day fridge with the inverter on** (adapter loss not counted, so real figures are lower)

| Station | Arithmetic | Days |
|---|---|---|
| Anker S2000 (Techtest, worst case) | 2,010 ÷ (302 ÷ 0.885 + 2.8 × 24) | **4.9** |
| Anker S2000 (6 W and 91%, The Solar Lab figures from our current page, not reopened) | 2,010 ÷ (302 ÷ 0.91 + 6 × 24) | 4.2 |
| BLUETTI Elite 300 (TTM) | 3,014 ÷ (302 ÷ 0.935 + 18.8 × 24) | 3.9 |
| EcoFlow DELTA 2 Max (The Solar Lab) | 2,048 ÷ (302 ÷ 0.86 + 13.6 × 24) | 3.0 |
| Jackery Explorer 2000 v2 (The Solar Lab) | 2,042 ÷ (302 ÷ 0.90 + 17 × 24) | 2.7 |
| Anker C2000 Gen 2 (The Solar Lab; 3.7 on PSG inputs) | 2,048 ÷ (302 ÷ 0.89 + 18 × 24) | 2.7 |
| EcoFlow DELTA 3 Max Plus (TTM) | 2,048 ÷ (302 ÷ 0.927 + 22.2 × 24) | 2.4 |
| EcoFlow DELTA 3 Max (The Solar Lab) | 2,048 ÷ (302 ÷ 0.79 + 27 × 24) | 2.0 |
| Anker F2000 (PSG) | 2,048 ÷ (302 ÷ 0.903 + 30.7 × 24) | 1.9 |

**Direct test that supports the model**
- Same fridge on a Jackery Explorer 1500: 53 hours from the 12 V port with 4% left, 32 hours from the AC outlet (raw) — [Mike Sokol, 2023-01-13](https://rvelectricity.substack.com/p/danfoss-12-volt-dc-vs-120-volt-ac). That is 1.66 times longer on 12 V. The derived ratios are 1.9 (Elite 300, 7.4 ÷ 3.9) and 1.6 (DELTA 3 Max Plus, 3.8 ÷ 2.4).

**Makers' own arithmetic**
- BLUETTI's formula for the Elite 200 V2 is capacity × 90% × 85% ÷ (load + 10 W) (raw, US manual V1.2). With a 12.6 W fridge: 2,073.6 × 0.9 × 0.85 ÷ 22.6 = 70 h = **2.9 days**. The EU V4.0 inputs (95%, 90%, 13 W) also give 2.9. The formula uses inverter efficiency, so it is conservative for the 12 V port.
- Anker claims the C2000 Gen 2 runs "a portable fridge for 7 days" (via fetch) — [Anker US](https://www.ankersolix.com/products//c2000-gen2). That needs 2,048 ÷ 7 = 293 Wh/day for the fridge **and** all losses, less than Dometic's fridge alone at 90°F.

**[B] Solar to run indefinitely at 302 Wh/day, 12 V port**

Rule used: a 100 W panel returns about 300 Wh a day, so panel W = daily drain ÷ 3 (raw) — [Mike Sokol](https://rvelectricity.substack.com/p/danfoss-12-volt-dc-vs-120-volt-ac)

| Station | Arithmetic | Panel |
|---|---|---|
| BLUETTI Elite 300 | (302 ÷ 0.951 + 3.8 × 24) ÷ 3 | about 136 W (146 on PSG inputs) |
| BLUETTI AC200L | (302 ÷ 0.829 + 6.1 × 24) ÷ 3 | about 171 W |
| EcoFlow DELTA 3 Max Plus | (302 ÷ 0.924 + 9.0 × 24) ÷ 3 | about 181 W (167 on PSG inputs) |
| Anker C2000 Gen 2, cautious | (302 ÷ 0.916 + 9 × 24) ÷ 3 | about 182 W |

One 200 W panel covers any of them on Sokol's rule. With the inverter on, the DELTA 3 Max Plus needs about 286 W and the DELTA 3 Max about 344 W.

### Inferences
- [B] Break-even for a 2 kWh station: with the DELTA 2 Max's 81% delivery and a 302 Wh/day fridge, it still makes 3 days if DC-only idle is under (2,048 ÷ 3 − 302 ÷ 0.818) ÷ 24 = **13 W**. Its inverter-on idle is 13.6-16 W and DC-only is normally lower, so 3 days is likely but unproven.
- [B] PSG tells F2000, DELTA 2 Max and AC200L owners that AC is the better path because 12 V delivery is 6-7 points lower. At a fridge's 12.6 W average that advice reverses where both idle figures exist: AC200L 4.0 days on 12 V against 3.5 on AC. The saved idle outweighs the lost points.
- [B] 1 kWh class: BLUETTI's formula gives the Elite 100 V2 1,024 × 0.9 × 0.9 ÷ (12.6 + 10) = 37 h = 1.5 days. Three days needs solar or a larger station.
- [B] The Elite 200 V2 lands between 2.9 days (BLUETTI's formula) and about 5.0 (2,073.6 ÷ (302 ÷ 0.95 + 4 × 24), borrowing the Elite 300's 12 V results). The upper figure is an assumption across models; print only the 2.9.
- Model limits: the 12 V tests at 20 A already contain some idle loss, so the TTM-based days are slightly low. Overnight idle was read from whole-percent battery displays, so 2% in 16 h could be about 1-3%.

### Gaps
- No timed 12 V fridge run was found for any station in these tables. Every "days" figure is derived. Sokol's timed run used a Jackery Explorer 1500.
- 12 V delivery was tested at 20 A (TTM) or an unstated load (PSG). Delivery at 1-4 A, a fridge's real load, is not published.
- The DELTA 3 Max Plus is not in our product table (only the DELTA 3 Max is), and I could not read its own US price: EcoFlow's combined "DELTA 3 Max Series" listing starts at $899, variants unread. **Do not apply the Max Plus figures to the DELTA 3 Max.**

## Which of these facts do the cited rival pages NOT state?

### Takeaway
None of the rival pages I could read gives days of runtime for a 12 V compressor fridge with idle draw included, or compares the 12 V port with the inverter at a fridge's low load. One rival already states measured 12 V delivery and idle for one station, so the raw figures are not new; the fridge-days calculation and the shutoff comparison are.

### Cited Findings
- [Power Station Geek, F2000](https://powerstationgeek.com/product-review/anker-solix-f2000-review/) (raw): **does state** 1,738 Wh from 12 V, 84%, 1.5%/h idle and no detectable DC idle. Its fridge line is a 150 W full-size fridge, 12.3 h. It recommends AC as "the better-converting path". No 12 V fridge days, no shutoff rule.
- [Gear Ranking, DELTA 2 Max](https://www.gearranking.com/power-stations/ecoflow-delta-2-max/) (raw): 1,800 Wh usable from AC (88%) and 3,000 cycles to 80%. No 12 V delivery, idle draw or fridge days.
- [Station Arena, DELTA 2 Max vs AC200L](https://stationarena.com/versus/ecoflow-delta-2-max-vs-bluetti-ac200l) (raw): 12.6 V 10 A socket rating, 3,000 cycles, a full-size fridge for 32 h, and owner comments on low AC200L idle with no figure. No 12 V delivery or 12 V fridge days.
- [Station Arena, DELTA 2 Max vs F2000](https://stationarena.com/versus/ecoflow-delta-2-max-vs-anker-solix-f2000) (via fetch): 150 W mini-fridge for 11.6 h at a flat 85%. No 12 V delivery, idle or shutoff.
- [Solar Waypoint, DELTA 2 Max vs F2000](https://www.solarwaypoint.com/ecoflow-delta-2-max-vs-anker-f2000/) (raw): "portable fridge running for about 27 hours", treating it as a constant 60 W load. No idle or 12 V delivery.
- [Solar Waypoint, three-way comparison](https://www.solarwaypoint.com/compare-power-stations/anker-solix-c2000-gen-2-vs-bluetti-ac200l-vs-ecoflow-delta-2-max/) (raw): cycle counts, and "low idle consumption" for the C2000 Gen 2 with no figure found.
- EcoFlow's DELTA 2 Max manual, also in ChatGPT's results, **does state** that the unit stays on while 12 V is on, plus 12.6 V 10 A and 3,000 cycles to 80%.

### Inferences
Facts I did not find on any rival page I read, strongest first:
1. Days of 12 V fridge runtime per station with idle included, and the 12 V against inverter gap for the same station (7.4 against 3.9; 3.8 against 2.4).
2. Which stations can switch off a resting fridge: Elite 200 V2 shutoff on by default; Elite 300 and Elite 100 V2 off; C2000 Gen 2 senses the plug, not the load.
3. DC-only idle for the Elite 300 (about 4-5 W) and DELTA 3 Max Plus (about 7-9 W).
4. Panel size to run the fridge indefinitely (about 140-180 W).

### Gaps
- [BuyerDecision](https://buyerdecision.com/tools/power-station-reality-check) refused the fetch (HTTP 403). Its title covers "car charging and boost figures for 46 models". **Check it before claiming that no rival states these facts.**
- BLUETTI's AC200L product pages, also in ChatGPT's results, were not opened.
- Rival pages marked (raw) were checked by text search for idle, 12 V, shutoff, cycle and fridge terms, not read line by line.
