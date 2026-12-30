# Normalise and derive (angles A and B): power stations for a 240 V well pump

All pages read 2026-12-30 unless a line says otherwise. US models, USD. "Repo record" means Dealectric's own daily store read (src/products.py or the brief's table), with its read date; no brand store was opened for these notes.

**Terms.** LRA = locked-rotor amps, the current a motor draws at the instant of start. FLA / SFA = running amps at full load / at service-factor (maximum) load. PSC = permanent split capacitor.

**Best finding.** The start current of a 2-wire 230 V pump depends on whose motor is in the well, by about 2 to 1. Franklin's 1 hp 2-wire motor is 48.7 A locked rotor. Goulds' and Pentek's 1 hp 2-wire PSC motors are 23.5 A. On paper a DELTA Pro 3 or S5000 (8,000 W ÷ 240 V = 33.3 A) covers the second and not the first. None of the 14 rival pages opened gives Goulds or Pentek start amps; those that name a motor maker's start figures use Franklin only.

## 1. Pump data: running amps, service-factor amps and locked-rotor amps at 230 V

### Takeaway
Running load is never the obstacle: the largest running figure for 1/2 to 1.5 hp is 13.1 A / 2,280 W, which every 240 V station here can carry. Start current decides, and it runs from 16 A to 66 A across motors sold under the same horsepower.

### Cited Findings (angle A)

**Table 1. 4-inch single-phase submersible motors, 230 V, 60 Hz**

| Motor | hp | FLA | SFA | Watts FL / SF | LRA | KVA code |
|---|---|---|---|---|---|---|
| Franklin 2-wire | 1/2 | 5.0 | 6.0 | 670 / 960 | **32.2** | R |
| Franklin 2-wire | 3/4 | 6.8 | 8.0 | 940 / 1,310 | **40.7** | N |
| Franklin 2-wire | 1 | 8.2 | 10.4 | 1,210 / 1,600 | **48.7** | N |
| Franklin 2-wire | 1.5 | 10.6 | 13.1 | 1,710 / 2,280 | **66.2** | M |
| Franklin 3-wire | 1/2 | 5.0 | 6.0 | 670 / 960 | **23** | M |
| Franklin 3-wire | 3/4 | 6.8 | 8.0 | 940 / 1,310 | **34.2** | M |
| Franklin 3-wire | 1 | 8.2 | 10.4 | 1,210 / 1,600 | **41.8** | L |
| Franklin 3-wire | 1.5 | 10.0 | 11.5 | 1,620 / 2,080 | **51.4** | J |
| Goulds 2-wire PSC (Gen II 2015) | 1/2 | 4.3 | 4.8 | 845 / 1,035 | **16** | J |
| Goulds 2-wire PSC | 3/4 | 5.0 | 6.4 | 1,100 / 1,375 | **18** | F |
| Goulds 2-wire PSC | 1 | 6.7 | 8.2 | 1,450 / 1,770 | **23.5** | F |
| Goulds 2-wire PSC | 1.5 | 9.1 | 10.5 | 1,950 / 2,300 | **43** | H |
| Goulds 3-wire, capacitor-start box | 1/2, 3/4, 1 | 5.7, 6.7, 8.5 | 6.3, 7.9, 9.5 | not in table | **21, 32, 41** | - |
| Goulds 3-wire, CSCR or contactor box | 1.5 | 9.2 | 11.0 | not in table | **49** | - |

- Franklin rows: 2026 edition, "4-inch Motor Specifications", printed page 39 and the page after it — [Franklin Electric 60 Hz AIM Manual M1311, 2026](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv) (Franklin's own file host, linked from [franklinwater.com](https://www.franklinwater.com/resources/franklin-aim/)).
- Goulds 2-wire rows — [Goulds Water Technology / Xylem brochure BC2WIRE R12, December 2022](https://cdn.shopify.com/s/files/1/0837/7555/3811/files/2_Wire_motor_Data_sheet.pdf). The service manual repeats the same LRA — [Goulds service manual GSSERVICE R10, August 2025, p. 40](https://prod.xylem.com/siteassets/brand/goulds-water-technology/resources/manual/gsservice.pdf).
- Goulds 3-wire rows, Generation II (2015) columns — [Goulds service manual, p. 42](https://prod.xylem.com/siteassets/brand/goulds-water-technology/resources/manual/gsservice.pdf). In the 2011 columns the LRA values for the CSCR boxes look shifted by one row (1/2 hp shown as 44), so do not quote those.
- Pentek XE 2-wire PSC, 230 V: LRA 16.0 (1/2 hp), 18.0 (3/4), 23.5 (1), 43.0 (1.5); SFA 4.8, 6.4, 8.2, 10.5. Pentek XE 3-wire: LRA 20.5 to 21, 32, 41, 49 — [Pentair data sheet M9112WS, December 2022](https://flowandfiltrationsolutions.pentair.com/content/dam/extranet/web/nam/pentek/data-sheet/m9112ws-xe-series-ds.pdf).
- Older Pentair-family motors differ again. XE 2-wire 230 V: 19.5 A (1/2 hp), 24.8 A (3/4). T-Series 2-wire: 19 A (1/2), 25 A (3/4), 38 A (1) — [Sta-Rite 4-inch submersible owner's manual](https://cdn.shopify.com/s/files/1/0885/1236/4857/files/2Fstarite.HS.manual.2.pdf). The nameplate beats any table.
- Why the designs differ: Franklin's 2-wire motor uses a BIAC switch that energises a start winding, then drops it as speed rises — [AIM Manual 2026](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv). Goulds describes its 2-wire motor as PSC with a built-in capacitor — [BC2WIRE R12](https://cdn.shopify.com/s/files/1/0837/7555/3811/files/2_Wire_motor_Data_sheet.pdf).
- Start duration: a 2-wire split-phase motor's switch powers the start winding for "approximately one-third of a second" — [Bob Pelikan, The Driller, 2012-05-01](https://www.thedriller.com/articles/88583-tech-topics-single-phase-electrical-components).
- Franklin's generator minimums, 2-wire: 3, 4.5, 6, 7.5 kW; 3-wire: 2, 3, 4, 5 kW (1/2, 3/4, 1, 1.5 hp). The generator must hold at least 65% of nameplate voltage during starting — [AIM Manual 2026, pp. 6-7](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv).
- Start limit: 300 a day up to 0.75 hp, 100 a day for 1 to 5.5 hp single-phase — [AIM Manual 2026](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv).

**Soft-start pumps (Grundfos SQ / SQE)**
- "The motor starting current is equal to the highest value stated on the motor nameplate." Soft starting, run-up time maximum 2 seconds, power factor 1, 200-240 V single phase — [Grundfos SQ/SQE installation and operating instructions, section 18](https://api.grundfos.com/literature/Grundfosliterature-3835175.pdf).
- Minimum / recommended generator: 1,200 / 1,500 W (0.5 hp), 1,900 / 2,500 W (0.75), 2,600 / 3,200 W (1.0), 2,800 / 3,500 W (1.5) — [same manual, section 11](https://api.grundfos.com/literature/Grundfosliterature-3835175.pdf). The copy carries a 2002 revision mark; no newer US table was opened.

**Add-on soft starter**
- SoftStart Well Pump: 115 and 230 V single-phase submersibles, 0.5 to 3.5 hp. Its own example cuts inrush by 40%. It asks for a 4,000-5,000 W class 120/240 V generator for a 230 V pump up to 1 hp and a 6,000 W class up to 1.5 hp — [SoftStartUSA tech tips](https://cdn.shopify.com/s/files/1/0401/7084/8411/files/SoftStart_Well_Pump_generator_capabilities_100825.pdf).
- Franklin warns: "Do not use a Reduced Voltage Starter with a minimum sized generator", because both drop the voltage — [AIM Manual 2026, p. 6](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv).

### Inferences (angle B, one line each)
- Start volt-amps = LRA × 230 V. Franklin 2-wire: 7,406 / 9,361 / 11,201 / 15,226 VA. Franklin 3-wire: 5,290 / 7,866 / 9,614 / 11,822 VA. Goulds or Pentek 2-wire PSC: 3,680 / 4,140 / 5,405 / 9,890 VA (1/2, 3/4, 1, 1.5 hp).
- Same horsepower, different maker: 48.7 ÷ 23.5 = 2.07× at 1 hp 2-wire; 32.2 ÷ 16 = 2.01× at 1/2 hp; 40.7 ÷ 18 = 2.26× at 3/4 hp.
- "3-wire starts easier than 2-wire" holds for Franklin (41.8 against 48.7 A at 1 hp) and reverses for Goulds and Pentek (41 against 23.5 A).
- At 240 V a locked rotor draws about 240 ÷ 230 = 1.04× the table figure (Franklin 1 hp 2-wire: 50.8 A). Long drop cable pulls it back down.
- With a 40% soft starter, Franklin 2-wire falls to 19.3 / 24.4 / 29.2 / 39.7 A (LRA × 0.60).

### Gaps
- Grundfos SQ nameplate maximum amps per model: not in the manual opened.
- Starting power factor, which would turn start VA into true watts: not in any motor table opened.

## 2. Stations: 240 V capability, continuous and surge at 240 V, usable Wh, price

### Takeaway
Makers publish four different things as "surge": a locked-rotor amp rating, a peak in watts, a resistive-only boost, or nothing. In amps at 240 V they run from 120 A down to 16 A. The original F3800 is usually listed at 9,000 W (37.5 A), but Anker's own troubleshooting document gives an 80 A peak current limit.

### Cited Findings (angle A)

**Table 2. One unit, native 120/240 V**

| Station | Continuous at 240 V | Start figure as published | In amps at 240 V | Battery | Price and stock |
|---|---|---|---|---|---|
| EcoFlow DELTA Pro Ultra | 7,200 W | **≤120 A LRA** (manual); 10.8 kW for 10 s | **120 A** | 6,144 Wh | $4,399, sold out (repo record 2026-12-28) |
| Anker SOLIX F3800 Plus | 6,000 W, 25 A | **80 A LRA** (manual) | **80 A** | 3,840 Wh | $2,999.99, sold out (repo record 2026-12-28) |
| Anker SOLIX F3800 | 6,000 W, 25 A | **80 A peak current limit**; above 170% load it shuts off after 1 s | 80 A (see note) | 3,840 Wh | no price read today |
| Jackery Explorer 5000 Plus | 7,200 W, 30 A | 14,400 W surge | 60.0 A | 5,040 Wh | $3,499, pre-order, ships by Jan 8 (Jackery US 2026-12-29, from the brief) |
| Nature's Generator L6000 | 6,000 W | 12,000 W peak (retailer) | 50.0 A | 3,840 Wh | **$2,399.99, ships now** (repo record 2026-12-28); $2,280.00 with code DEALECTRIC5 (cart test 2026-12-29) |
| OUPES Guardian 6000 V2 | 6,000 W | 9,000 W surge | 37.5 A | 4,608 Wh | no price read today |
| EcoFlow DELTA Pro 3 | 4,000 W | 8,000 W surge | 33.3 A | 4,096 Wh (3,790 measured) | $2,799, sold out (repo record 2026-12-28) |
| Anker SOLIX S5000 | 4,500 W | 8,000 W peak, "fraction of a second" | 33.3 A | 5,024 Wh | $2,999.99, pre-order, ships Apr 13, 2027 (2026-12-30) |
| EcoFlow TITAN 5000 / 5000 Plus | 7,200 W | none published | - | 5,017.6 Wh | $3,199 / $3,699, pre-order, late Jan / mid-Feb 2027 (2026-12-28) |
| BLUETTI Apex 300 | 3,840 W, 16 A | 7,680 W Power Lifting, "only for pure resistive loads" | **16 A** | 2,764.8 Wh | $1,699, sold out (repo record 2026-12-28) |

Sources:
- DELTA Pro Ultra "≤120A LRA or ≤20A RLA per DELTA Pro Ultra" (written for compressor appliances) and 7,200 W — [EcoFlow DELTA Pro Ultra User Manual](https://cdn.shopify.com/s/files/1/0551/8462/1620/files/EcoFlow_DELTA_Pro_Ultra_User_Manual.pdf). 10.8 kW for 10 seconds — [Well Water Authority](https://wellwaterauthority.com/guides/well-pump-backup-power/).
- F3800 Plus "The LRA (Locked Rotor Amps) of Anker SOLIX F3800 Plus is 80A" (written about air conditioners); L14-30R 25 A, 6,000 W — [F3800 Plus manual, Signature Solar copy](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf).
- F3800 overload steps: 105-120% shuts off after 1 minute; 120-150% after 10 s; 150-170% after 5 s; over 170% after 1 s; "peak current limit of 80A" — [Anker F3800 Common Issues & Troubleshooting, Lowe's copy](https://pdf.lowes.com/productdocuments/f27f762f-b931-4e48-bf6c-53945bd9b2c4/73986742.pdf).
- Jackery 7,200 W, 30 A, 14,400 W surge — [Explorer 5000 Plus User Manual US](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf).
- L6000 (sold there as Lithium 6000) 6,000 W continuous, 12,000 W peak, 120/240 V, $2,399.99 in stock — [Earthtech Products](https://www.earthtechproducts.com/natures-generator-lithium-6000.html).
- OUPES 9,000 W surge — [Enough Watts](https://enoughwatts.com/guides/can-a-power-station-run-a-well-pump); 4,608 Wh and close to 6,000 W at 240 V in testing — [The Solar Lab](https://www.thesolarlab.com/review/oupes-guardian-6000).
- DELTA Pro 3 4,000 / 8,000 W and 3,790 Wh measured — [OutdoorGearLab](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-delta-pro-3).
- S5000 4,500 W and 8,000 W peak — [pv magazine USA, Andrew Riha, 2026-10-28](https://pv-magazine-usa.com/2026/10/28/anker-solix-s5000-deep-dive-review-5-kwh-on-wheels-tested-through-a-real-power-outage/).
- TITAN: 7,200 W at 120/240 V, no surge figure; 120 V-only Classic excluded — [Backup Power Hub](https://backuppowerhub.com/ecoflow-titan-review/).
- Apex 300: 16 A at 240 V on battery, Power Lifting for resistive loads only, and "Some devices with motors or compressors may start at 2-4 times their rated power, which could easily overload the Apex 300" — [Apex 300 User Manual US](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf).

**Note on the F3800's 80 A.** The document does not say whether 80 A is an RMS or a crest value. If crest, it is 80 ÷ 1.414 = 56.6 A RMS, which still covers Franklin 1 hp 2-wire (50.8 A at 240 V) but not 1.5 hp 2-wire (69.1 A). The Plus manual's 80 A is labelled LRA, so it compares directly.

**Table 3. Two units plus a hub**

| Pair | Continuous at 240 V | Start figure | Battery | Price and stock |
|---|---|---|---|---|
| 2× Growatt HELIOS 3600 + Double Voltage Hub | 7,200 W = 30 A | none published at 240 V | 7,372.8 Wh | $2,899, sold out (repo record 2026-12-28) |
| 2× Anker SOLIX F3000 + Double Voltage Hub | 7,200 W, 30 A max | none published at the hub | 6,144 Wh | 2 × $1,899.99 = $3,799.98 + hub, sold out (2026-12-28) |
| 2× EcoFlow DELTA Pro + Double Voltage Hub | 7,200 W | 9,000 W hub peak, tens of ms = 37.5 A | 7,200 Wh | about $3,937 (Offsprig, as of 2026-10-14) |
| 2× Mango Power E + mSocket Pro | 6,000 W = 25 A | none published | 7,066 Wh | $2,599 (Off Grid Power Boom, 2026-11-11); single unit sold out 2026-12-28 |
| 2× BLUETTI Apex 300 + Hub A1 | 2 × 3,840 = 7,680 W = 32 A | none published | 5,529.6 Wh | 2 × $1,699 = $3,398 + hub; station sold out (2026-12-28) |
| 2× Anker SOLIX F3800 | 50 A (12,000 W) | none published for the pair | 7,680 Wh | no price read today |

Sources: Growatt pair, F3000 and Apex prices, repo records. F3000 hub 240 V, 30 A, 7,200 W; one F3000 alone is 120 V only — [Well Water Authority](https://wellwaterauthority.com/guides/well-pump-backup-power/). DELTA Pro pair — [Offsprig](https://offsprig.com/power-station-well-pump/). Mango kit — [Off Grid Power Boom](https://offgridpowerboom.com/can-a-power-station-run-a-well-pump/). Hub A1 joins up to three Apex 300 units, up to 11.5 kW — [BLUETTI Apex 300 spec sheet](https://ussolarsupplier.com/cdn/shop/files/APEX_Spec_1.pdf). Two F3800s "can output 50A" — [Anker F3800 document](https://pdf.lowes.com/productdocuments/f27f762f-b931-4e48-bf6c-53945bd9b2c4/73986742.pdf).

**Checks on the makers' figures**
- F3800: held 8,000 W for about 2 to 3 seconds and 7,200 W for about 10 seconds; about 84% efficiency at 5,100 W — [The Solar Lab](https://www.thesolarlab.com/review/testing-the-anker-f3800) (voltage not stated).
- Jackery 5000 Plus: ran 8,000 W and 9,500 W loads for 20 to 30 seconds but struggled to start an air conditioner with a 10,000 W surge, below its 14,400 W rating — [The Solar Lab](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review).
- DELTA Pro 3: 5,100 W for nearly a minute, shut down near 6,000 W, about 89% efficiency, and "cannot run 240V and 120V outputs simultaneously" — [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-pro-3-review).
- No maker publishes a test of a power station starting a well pump — [Enough Watts](https://enoughwatts.com/guides/can-a-power-station-run-a-well-pump).

### Inferences
- Amps at 240 V = published watts ÷ 240. This is our arithmetic, not a maker's motor-start rating; only the DELTA Pro Ultra and the two F3800s have a published amp limit.
- The Jackery result is the reason to treat watt-based surge figures as an upper bound.

### Gaps
- Surge duration for the DELTA Pro 3, Jackery 5000 Plus and L6000: not found in what was opened. Hub prices for the F3000 and Apex 300 pairs: not read.

## 3. Which station starts which pump

### Takeaway
One 240 V unit is enough for every 1/2 to 1.5 hp motor in Table 1 if it is rated 80 A or more. Two 120 V units on a hub give about 30 to 37.5 A, less start current than a single F3800, so a second unit is a way to get 240 V, not a way to start a bigger pump.

### Inferences (angle B)
Each cell = station amps ÷ (LRA × 240/230). **Yes** = 1.10 or more, **edge** = 0.95 to 1.09, **no** = below 0.95. The 1.10 margin is our choice. On paper only; none of these pairings was tested.

| Station (start amps) | PSC 2-wire 1/2, 3/4, 1, 1.5 hp | Franklin 2-wire 1/2, 3/4, 1, 1.5 hp | Franklin 3-wire 1/2, 3/4, 1, 1.5 hp |
|---|---|---|---|
| DELTA Pro Ultra (120) | yes, yes, yes, yes | yes, yes, yes, yes (1.74) | yes, yes, yes, yes |
| F3800 Plus, F3800 (80) | yes, yes, yes, yes | yes, yes, yes (1.57), yes (1.16) | yes, yes, yes, yes (1.49) |
| Jackery 5000 Plus (60) | yes, yes, yes, yes | yes, yes, yes (1.18), no (0.87) | yes, yes, yes, yes (1.12) |
| Nature's Generator L6000 (50) | yes, yes, yes, yes (1.11) | yes, yes (1.18), edge (0.98), no | yes, yes, yes (1.15), no (0.93) |
| OUPES 6000; 2× DELTA Pro + hub (37.5) | yes, yes, yes (1.53), no | yes (1.12), no, no, no | yes, edge (1.05), no, no |
| DELTA Pro 3, S5000 (33.3) | yes, yes, **yes (1.36)**, no | edge (0.99), no, **no (0.66)**, no | yes (1.39), no (0.93), no, no |
| 2× Apex 300 + Hub A1 (32, continuous) | yes, yes, yes (1.30), no | edge (0.95), no, no, no | yes (1.33), no, no, no |
| 2× HELIOS 3600 or 2× F3000 + hub (30, continuous) | yes, yes, yes (1.22), no | no (0.89), no, no, no | yes (1.25), no, no, no |
| 1× Apex 300 (16) | edge (0.96), no, no, no | no, no, no, no | no, no, no, no |

"PSC 2-wire" = the Goulds and Pentek XE values in Table 1. Goulds and Pentek 3-wire motors sit within about 9% of Franklin 3-wire.

- **Grundfos SQ, any size to 1.5 hp:** the maker's minimum generator tops out at 2,800 W, so every station in Table 2, a single Apex 300 (3,840 W) included, covers it on continuous output.
- **With a 40% soft starter:** Franklin 1 hp 2-wire is 48.7 × 0.60 × 1.04 = 30.5 A, inside a DELTA Pro 3 or S5000's 33.3 A (1.09, an edge case). 1.5 hp 2-wire is 41.4 A, which needs the L6000 or larger.
- **Generator logic does not transfer cleanly.** At Franklin's 65% voltage floor, current falls to about 65% (1 hp 2-wire: 48.7 × 0.65 = 31.7 A), so a generator can sag through a start. Whether a given station sags or trips is not stated in the documents opened, so the table uses full LRA.
- **DELTA Pro 3 conflict:** The Gadgeteer says EcoFlow rates it for "a 1 HP water pump" ([2026-11-25, updated 12-04](https://the-gadgeteer.com/?p=556991)). That fits a PSC motor and not a Franklin 2-wire. EcoFlow's own page was not opened.

## 4. Pump-minutes and gallons per charge

### Takeaway
A 3,840 Wh station pumps roughly 1,100 to 1,800 gallons, depending on pump size and depth. Leaving the inverter on for the pressure switch can use more energy than the pumping.

### Cited Findings
- Flow, Goulds 10GS at 40 psi: 1/2 hp 7.5 gpm, 3/4 hp 12.7, 1 hp 14.7 with water at 100 ft; 3/4 hp 5.2, 1 hp 10.3, 1.5 hp 14.6 at 200 ft — [Goulds GS 5-25 GPM selection chart, March 2012](https://cdn.shopify.com/s/files/1/0550/0351/3041/files/GS-5-25.pdf). Columns were aligned from extracted text using the chart's shut-off row; check against the PDF before printing.
- Usable share 85%: about 84% measured on the F3800 and 89% on the DELTA Pro 3 — [The Solar Lab](https://www.thesolarlab.com/review/testing-the-anker-f3800), [The Solar Lab](https://www.thesolarlab.com/review/ecoflow-delta-pro-3-review); BLUETTI's own formula gives 95% depth × 90% inverter = 85.5% — [Apex 300 manual](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf).
- Inverter-on idle draw: F3800 80 W, Jackery 5000 Plus 58 W — [The Solar Lab](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review); OUPES about 75 W — [The Solar Lab](https://www.thesolarlab.com/review/oupes-guardian-6000); S5000 13.7 W in 240 V mode — [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-s5000); Apex 300 about 20 W — [maker's manual](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf).
- Average US family use is more than 300 gallons a day (EPA figure as cited by [Offsprig](https://offsprig.com/power-station-well-pump/)).

### Inferences (angle B)
Method: usable Wh = battery × 0.85; minutes = usable Wh ÷ Goulds service-factor watts × 60; gallons = minutes × gpm. Service-factor watts are the maximum load, so these lean low.

- Wh per gallon = watts ÷ (gpm × 60). 100 ft: 1/2 hp 1,035 ÷ 450 = 2.30; 3/4 hp 1,375 ÷ 762 = 1.80; 1 hp 1,770 ÷ 882 = 2.01. 200 ft: 3/4 hp 1,375 ÷ 312 = 4.41; 1 hp 1,770 ÷ 618 = 2.86; 1.5 hp 2,300 ÷ 876 = 2.63.

| Station (usable Wh) | 1/2 hp, 100 ft: min / gal | 1 hp, 100 ft: min / gal | 1 hp, 200 ft: min / gal | 1.5 hp, 200 ft: min / gal |
|---|---|---|---|---|
| Apex 300 (2,350) | 136 / 1,022 | 80 / 1,171 | 80 / 821 | 61 / 895 |
| F3800, F3800 Plus, L6000 (3,264) | 189 / 1,419 | 111 / 1,626 | 111 / 1,140 | 85 / 1,243 |
| DELTA Pro 3 (3,482) | 202 / 1,514 | 118 / 1,735 | 118 / 1,216 | 91 / 1,326 |
| OUPES 6000 (3,917) | 227 / 1,703 | 133 / 1,952 | 133 / 1,368 | 102 / 1,492 |
| S5000 (4,270) | 248 / 1,857 | 145 / 2,128 | 145 / 1,491 | 111 / 1,626 |
| Jackery 5000 Plus (4,284) | 248 / 1,863 | 145 / 2,135 | 145 / 1,496 | 112 / 1,632 |
| DELTA Pro Ultra (5,222) | 303 / 2,271 | 177 / 2,602 | 177 / 1,823 | 136 / 1,989 |

Energy only: read with section 3, since several of these cannot start the larger motors.

**Days per charge at 300 gallons a day, 1 hp at 200 ft (859 Wh a day of pumping), inverter left on**
- F3800: 3,264 ÷ (859 + 80 × 24) = 1.2 days, against 3.8 days with no idle draw.
- OUPES: 3,917 ÷ (859 + 75 × 24) = 1.5 days, against 4.6.
- Jackery 5000 Plus: 4,284 ÷ (859 + 58 × 24) = 1.9 days, against 5.0.
- S5000: 4,270 ÷ (859 + 13.7 × 24) = 3.6 days, against 5.0. It idles lowest of the five but only covers the lower-LRA pumps.
- F3800 idle, 80 × 24 = 1,920 Wh a day, is 2.2× the pumping energy. Switching the inverter on only to fill the pressure tank avoids most of it.

### Gaps
- Idle draw for the L6000, DELTA Pro 3 and DELTA Pro Ultra: no measured figure found in what was opened. The F3800 Plus repo record carries a reviewer's 112 W, before a firmware update; its source was not re-opened.

## 5. Cost of one unit against two

### Takeaway
Of the 240 V stations with a stock read in these notes, one ships now: the L6000 at $2,399.99. The pairs with a stock read were all sold out, and none adds start current over a single 80 A unit.

### Inferences (angle B)
- Dollars per start amp, one unit: L6000 $2,399.99 ÷ 50 = $48; F3800 Plus $2,999.99 ÷ 80 = $37; DELTA Pro Ultra $4,399 ÷ 120 = $37; Jackery $3,499 ÷ 60 = $58; DELTA Pro 3 $2,799 ÷ 33.3 = $84; S5000 $2,999.99 ÷ 33.3 = $90.
- Two units: 2× DELTA Pro + hub about $3,937 ÷ 37.5 = $105; 2× HELIOS 3600 + hub $2,899 ÷ 30 = $97; 2× Apex 300 $3,398 ÷ 32 = $106 before the hub.
- Two against one: the HELIOS pair costs $2,899 − $2,399.99 = $499 more than one L6000 for 30 A instead of 50 A, but holds 7,372.8 against 3,840 Wh.
- A transfer switch or inlet and the electrician are extra on every route and not priced here.

**When two units make sense:** you already own one 120 V station with a maker's 240 V hub, or you want the extra battery. Adding expansion batteries does not raise the start current; WattFort makes the same point — [WattFort](https://wattfort.com/guides/battery-backup-for-well-pump/).

## 6. What the rival pages do not state

### Takeaway
Franklin LRA by horsepower and the F3800 Plus's 80 A are already on rival pages. The maker-to-maker LRA gap, the original F3800's 80 A limit, the DELTA Pro Ultra's 120 A and the idle-draw arithmetic were on none of the pages opened.

### Cited Findings
Fourteen pages were opened through a page-reading tool that answers questions about the text, so "absent" means the tool did not report it, not a word-for-word check.

| Fact | Already stated by |
|---|---|
| Franklin 230 V LRA by hp | [Spark Powered](https://sparkpowered.com/home-backup/well-pump) (3-wire amps, both types in watts), [WattFort](https://wattfort.com/guides/battery-backup-for-well-pump/), [Off Grid Power Boom](https://offgridpowerboom.com/can-a-power-station-run-a-well-pump/), [Offsprig](https://offsprig.com/power-station-well-pump/), [UTrendCo](https://utrendco.com/blog/can-portable-power-station-run-well-pump), [The Home Backup](https://thehomebackup.com/solar-generators/well-pump/) (1 hp only) |
| Franklin generator minimums | Spark Powered, Off Grid Power Boom, Offsprig, The Home Backup, [Enough Watts](https://enoughwatts.com/guides/can-a-power-station-run-a-well-pump), [Held in Reserve](https://www.heldinreserve.com/power/running-a-well-pump-during-outage/) |
| F3800 Plus 80 A LRA | Spark Powered, WattFort, UTrendCo |
| Grundfos SQ soft start | Offsprig, UTrendCo |
| **Goulds or Pentek LRA** | none of the 14 |
| **F3800 (original) 80 A limit and shut-off times** | none; [BuyerSheet](https://buyersheet.com/power-stations/guides/power-station-for-well-pump/), [Battery Generator Guide](https://batterygeneratorguide.com/posts/can-a-power-station-run-a-well-pump/), Offsprig, Enough Watts and [Home Power Facts](https://homepowerfacts.com/can-it-run/well-pump/) give 9,000 W |
| **DELTA Pro Ultra 120 A LRA** | none; WattFort, Enough Watts, Home Power Facts and Well Water Authority give 10.8 kW |
| **Days per charge with measured idle draw** | none; Offsprig adds a 30 W idle to solar sizing, Off Grid Power Boom a 30 W self-use for the PECRON |
| **Gallons per charge from a pump maker's flow chart** | none; Offsprig gives solar watts for set gallons a day at illustrative flows |

- [Home Resilience Hub](https://homeresiliencehub.com/blog/off-grid-energy/120v-vs-240v-portable-power-stations-well-pumps/) gives no pump amps or watts, and [Powerstation Ranked](https://powerstation-ranked.com/articles/portable-power-stations-for-sump-pumps-and-well-pumps-surge-/) no LRA or gallons.
- Generic multipliers understate a Franklin start: Well Water Authority gives a 1 hp submersible 4,000-5,000 W and Home Power Facts a 1/2 hp pump 1,750 W, against 11,201 VA and 7,406 VA from Franklin's table.

### Gaps
- The two ankersolix.com/ca pages in ChatGPT's results were not opened (brand's own site).

## 7. Unsourced: looked for and not obtained

- **Refused, not retried on that site:** Pecron, Jackery and OUPES stores through the price tool (HTTP 429); Pecron's product page again by direct fetch (429) before the tool's refusal had been seen; Wellbots, three pages requested at once (429); B&H, Adorama, Newegg, DIY Solar Forum (403); manuals.plus and SolarTown (403); metatek.org (402).
- **F3800 Plus manual, Santan Solar copy:** one download returned a PDF, a later page read returned 403. That copy was not used; the figures come from the Signature Solar copy.
- **No answer or timed out:** the Nebraska state copy of the AIM manual (Franklin's own copy used instead), Best Buy, REI, Home Depot's document host, pexuniverse.com, mitchellewis.com.
- **Partial download, unreadable:** Anker F3000 manual (Lowe's copy).
- **Seen only in search results, so not used as fact:** Anker SOLIX E10 120 and 155 LRA; HOBOTECH's 9,300 W at 240 V on the Jackery 5000 Plus; OUPES V2 at $2,699; an F3800 price for today.
- **Not found:** a published LRA for the DELTA Pro 3, S5000, TITAN 5000, L6000 or any two-unit hub; a named, measured start of a 240 V well pump on any of these stations.
- OSCAL PowerMax 6000 left out of the tables: sold out (2026-12-28), and its surge is given as both 7,200 and 9,000 W in our records.
