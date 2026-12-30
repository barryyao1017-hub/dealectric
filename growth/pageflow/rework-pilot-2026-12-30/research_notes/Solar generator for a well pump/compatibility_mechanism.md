# Compatibility and mechanism (angles C and D): 240 V well pump on a portable power station, one unit or two

All pages and PDFs below were opened on 2026-12-30 unless a line says otherwise. US models. [C] = compatibility, [D] = mechanism. "Arithmetic" marks our own sums. Prices and stock were not read (the brief's table has them).

**Best finding [D + C].** Two makers publish the one figure that can be compared directly with a pump motor's starting current, a locked-rotor amp (LRA) rating: EcoFlow DELTA Pro Ultra, 120 A per unit, and Anker SOLIX F3800 Plus, 80 A. EcoFlow's own numbers also show that surge watts divided by volts does not give the LRA rating: 10,800 W peak / 240 V = 45 A, against 120 A published. Of 13 rival pages searched for it, three carry Anker's 80 A (Spark Powered, WattFort, UTrendCo) and none states EcoFlow's 120 A. UTrendCo calls the F3800 Plus "the only station here whose maker publishes a locked-rotor amps figure" (its table leaves out the DELTA Pro Ultra).

**Second finding [C].** In BLUETTI's two-unit 240 V setups (AC300, AC500), the 240 V output stops if either unit runs out of power. No rival page searched states it.

## What decides whether a station starts the pump (angle D)

### Takeaway
The motor asks for its locked-rotor current at the instant of starting, about 4 to 6 times its full-load current on Franklin's 230 V motors. The station must supply that current at 240 V. Watts, battery size and expansion packs do not answer it; an LRA rating does.

### Cited Findings

**The motor side**
- [D] Franklin Electric Table 13, 4-inch single-phase, 230 V, 60 Hz (2007 edition of the manual). Full-load A / maximum A / locked-rotor A — [Franklin 2007 manual, printed p. 13](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=16)

| Motor | 2-wire: FL / max / LRA | 3-wire: FL / max / LRA |
|---|---|---|
| 1/2 HP | 5.0 / 6.0 / **32.2** | 5.0 / 6.0 / **23** |
| 3/4 HP | 6.8 / 8.0 / **40.7** | 6.8 / 8.0 / **34.2** |
| 1 HP | 8.2 / 9.8 / **48.7** | 8.2 / 9.8 / **41.8** (43 with the 1-1.5 HP control box) |
| 1.5 HP | 10.6 / 13.1 / **66.6** | 10.0 / 11.5 / **52** |
| 2 HP | not listed | 10.0 / 13.2 / **51** |
| 3 HP | not listed | 14.0 / 17.0 / **83.5** |

- [D] Edition difference: rivals quoting the 2026 Franklin manual give 66.2 A for 1.5 HP 2-wire and 51.4 A for 1.5 HP 3-wire — [UTrendCo](https://utrendco.com/blog/can-portable-power-station-run-well-pump) — and 53.1 A for the 2 HP and 83.4 A for the 3 HP 3-wire — [Spark Powered](https://sparkpowered.com/home-backup/well-pump). The 1/2 to 1 HP figures match the 2007 table. The 2026 PDF would not download here, so use the 2026 numbers only with a second read.
- [D] The voltage must hold up as well: "Generators must be sized to deliver at least 65% of the rated voltage during starting to ensure adequate starting torque." — [Franklin 2007 manual, generator page](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=8)
- [D] Franklin's minimum generator, externally regulated: 1/2 HP 2 kW, 3/4 HP 3 kW, 1 HP 4 kW. "For best starting of 2-wire motors, the minimum generator rating is 50% higher than shown." These are for engine-driven generators, not battery inverters. — [same page](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=8)

**The station side, in the makers' words**
- [D] EcoFlow DELTA Pro Ultra: "Max combined appliance rating per DELTA Pro Ultra: ≤120A LRA or ≤20A RLA". It sits under "Compressor-based Appliances" (air conditioners, heat pumps, fridges); well pumps are not named. — [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-pro-ultra?lang=en_US); same text in the [PDF copy, p. 7](https://cdn.shopify.com/s/files/1/0551/8462/1620/files/EcoFlow_DELTA_Pro_Ultra_User_Manual.pdf)
- [D] The same manual lists resistive appliances separately: "7.2kW, 10.8kW peak" for one unit, "14.4kW, 21.6kW peak" for two. So EcoFlow itself applies its peak watts to heaters and its LRA figure to compressors. — [PDF copy, p. 8](https://cdn.shopify.com/s/files/1/0551/8462/1620/files/EcoFlow_DELTA_Pro_Ultra_User_Manual.pdf)
- [D] Anker SOLIX F3800 Plus: "The LRA (Locked Rotor Amps) of Anker SOLIX F3800 Plus is 80A. You will need a soft starter if your air conditioner requires higher LRA to start." It is listed under "240V AC Port". — [F3800 Plus manual, PDF p. 6](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf)
- [D] BLUETTI Apex 300: Power Lifting Mode "is only for pure resistive loads rated 3,840W-7,680W", and it is off by default (section 5.3). The manual's FAQ adds: "Keep the total AC power below 3,840W. Some devices with motors or compressors may start at 2-4 times their rated power, which could easily overload the Apex 300." — [Apex 300 US manual](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf)
- [D] Conflict inside BLUETTI's own material: its US flyer says "3,840W output and 7,680W surge power" runs "devices with high startup power demands" and calls the station "perfect for running your pool pump (240V)". The manual limits 7,680 W to resistive loads; the manual is the safer source. — [Apex 300 US flyer](https://ussolarsupplier.com/cdn/shop/files/APEX_Spec_1.pdf)
- [D] EcoFlow DELTA Pro 3: "120/240V~60Hz 4000W total (surge 8000W)". No LRA figure and no surge duration. X-Boost (6,000 W) "is more suitable for heating devices". — [DELTA Pro 3 US manual](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US); X-Boost wording from the [PDF copy, p. 28](https://bsai.com.mx/cdn/shop/files/EcoFlow_DELTA_Pro_3_User_Manual.pdf)
- [D] Jackery Explorer 5000 Plus: "AC Total Output 7200W Max, 14400W Surge"; the L14-30R/14-50 line reads "120V/240V~60Hz, 30A, 7200W Max". No LRA figure and no surge duration. — [Jackery US manual, p. 1](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf)

**How long the surge is held**
- [D] Most of the manuals read give surge watts with no time. The timed figures found:
  - BLUETTI AC500 (220-240 V, 50/60 Hz edition; not a US-model table): 5,000-6,000 W for 2 minutes, 6,000-7,500 W for 5 seconds, 7,500-10,000 W for 500 milliseconds — [AC500 manual on ManualsLib](https://www.manualslib.com/manual/3619154/Bluetti-Ac500.html)
  - Anker SOLIX S5000: the 8,000 W peak lasts "only a fraction of a second"; a sustained load above 4,500 W triggers overload protection — [Vincent Nguyen, The Gadgeteer, 2026-10-29, updated 2026-12-01](https://the-gadgeteer.com/2026/10/29/ankers-s5000-keeps-240v-output-available-while-charging-from-120v/)
  - BLUETTI EnergyPro 6K (a wall-mounted home battery): 10,400 VA for 10 s and 6,336 VA for 10 min per unit. From the brief's product table; the retailer page refused the read here, so it is not independently opened.

### Inferences
- [D] Franklin's locked-rotor / full-load ratio (arithmetic): 1/2 HP 3-wire 23 / 5.0 = 4.6×; 1 HP 2-wire 48.7 / 8.2 = 5.9×; 1.5 HP 2-wire 66.6 / 10.6 = 6.3×.
- [D] **Surge watts / 240 is not an LRA rating** (arithmetic): DELTA Pro Ultra 10,800 / 240 = 45 A against 120 A published, 2.7× apart. F3800 Plus 6,000 W / 240 = 25 A continuous against 80 A published, 3.2× apart. For a station with only a surge-watt figure the division is an estimate, and it may be too strict. It cannot prove a start or a failure.
- [D] LRA rating against Franklin's table (arithmetic; neither maker names well pumps, so this is a paper match):

| Motor, LRA | F3800 Plus, 80 A | DELTA Pro Ultra, 120 A |
|---|---|---|
| 1 HP 2-wire, 48.7 A | 80 / 48.7 = 1.64× | 120 / 48.7 = 2.46× |
| 1.5 HP 2-wire, 66.6 A | 80 / 66.6 = 1.20× | 120 / 66.6 = 1.80× |
| 2 HP 3-wire, 51 A | 80 / 51 = 1.57× | 120 / 51 = 2.35× |
| 3 HP 3-wire, 83.5 A | 80 / 83.5 = 0.96×, **short** | 120 / 83.5 = 1.44× |

- [D] EcoFlow's second limit, 20 A RLA, also clears Franklin's 3 HP motor (14.0 A full load, 17.0 A maximum).
- [D] [UTrendCo](https://utrendco.com/blog/can-portable-power-station-run-well-pump)'s line that 80 A is "above every 4-inch single-phase Franklin motor in the first table" is true only of the sizes in its table; the 3 HP motor (83.5 A) is above it.
- [C/D] Expansion batteries add hours, not starting current. The Apex 300 manual keeps the 3,840 W output limit and expands power only by paralleling units.

### Gaps
- No US-model surge duration at 240 V from EcoFlow, Jackery, Anker (F3800 series) or BLUETTI (Apex 300, AC300).
- No LRA figure found for DELTA Pro 3, DELTA Pro Ultra X, TITAN 5000 Plus, Explorer 5000 Plus or Apex 300 in the manuals read, nor for the S5000 (its manual did not load). Anker E10 and the original F3800: manuals did not load, so not checked.
- No sourced figure for how long a submersible motor holds locked-rotor current while starting.

## One unit or two: 240 V method for each station family (angle C)

### Takeaway
One unit is enough when the station has its own split-phase output (DELTA Pro 3, DELTA Pro Ultra, F3800 Plus, S5000, Explorer 5000 Plus, Apex 300). Two are needed for 120 V-only designs (original DELTA Pro, AC300, AC500, EP500Pro, HELIOS 3600 for split-phase, Mango Power E), each with that maker's own box or cable.

### Cited Findings

**One unit makes 240 V**

| Station | 240 V outlet and limit | Stated surge or LRA | More power by adding units | Limits the maker states |
|---|---|---|---|---|
| EcoFlow DELTA Pro 3 | L14-30R 16.7 A; 6-20R 16.7 A; 4,000 W total | 8,000 W surge | 2 units with the EcoFlow 50 Amp Hub ("double the power output"); 3 with Smart Home Panel 2 | 240 V and 120 V output buttons "cannot be used at the same time" on the US version; using the AC POWER IN/OUT port disables all AC sockets |
| EcoFlow DELTA Pro Ultra | 240 V 30 A outlet; 7,200 W total | 120 A LRA or 20 A RLA; 10.8 kW peak (resistive) | 2 units with the 50 Amp Hub, up to 3 with Smart Home Panel 2 | LRA limit is "per DELTA Pro Ultra"; no combined LRA figure |
| EcoFlow DELTA Pro Ultra X | L14-30 30 A; 14-50 50 A; 12,000 W total | none in the manual | up to 3 units with Smart Home Panel 3 | none on motors |
| EcoFlow TITAN 5000 Plus | 14-50R 41.7 A; 10,000 W maximum with solar plus battery | none in the manual | not read | AC sockets are disabled when the IN/OUT port feeds Smart Home Panel 10 |
| Anker SOLIX F3800 Plus | L14-30R 25 A, 6,000 W | **80 A LRA** | 2 units with the Double Power Hub, 12,000 W | no 240 V output while charging from a 120 V outlet; L14-30R still works while charging from a 240 V generator |
| Anker SOLIX S5000 | L14-30 rated 4,500 W | 8,000 W peak, a fraction of a second | not covered | 240 V stays available while charging from 120 V, within limits |
| Jackery Explorer 5000 Plus | L14-30R and 14-50, 30 A, 7,200 W | 14,400 W surge (total output) | not read | 240 V outlets "cannot be used in Bypass mode" while plugged into a wall outlet; output drops to 3,600 W between 5 °F and 14 °F |
| BLUETTI Apex 300 | 14-50R, 16 A at 240 V on battery, 3,840 W | 7,680 W for resistive loads only | 2 units 7,680 W, 3 units 11,520 W, with Hub A1 | parallel mode is fixed at 240 V; switching 120/240 V cuts the AC output; AC output turns off after 4 hours under 10 W by default (ECO mode) |

Row sources:
- DELTA Pro 3 — [US manual](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US), [PDF copy, pp. 29-30](https://bsai.com.mx/cdn/shop/files/EcoFlow_DELTA_Pro_3_User_Manual.pdf)
- DELTA Pro Ultra — [US manual](https://manuals.ecoflow.com/us/product/delta-pro-ultra?lang=en_US), [PDF copy, pp. 7-12](https://cdn.shopify.com/s/files/1/0551/8462/1620/files/EcoFlow_DELTA_Pro_Ultra_User_Manual.pdf)
- DELTA Pro Ultra X — [US manual](https://manuals.ecoflow.com/us/product/delta-pro-ultra-x?lang=en_US)
- TITAN 5000 Plus — [US manual](https://manuals.ecoflow.com/us/product/titan-5000-plus?lang=en_US). The brief's table lists 7,200 W on battery alone.
- F3800 Plus — [manual, PDF pp. 3, 6, 7, 10, 14, 15](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf)
- S5000 — [The Gadgeteer](https://the-gadgeteer.com/2026/10/29/ankers-s5000-keeps-240v-output-available-while-charging-from-120v/). Andrew Riha's review relays the same charging claim from Anker and says "I didn't test the 240 V output" — [pv magazine USA, 2026-10-28](https://pv-magazine-usa.com/2026/10/28/anker-solix-s5000-deep-dive-review-5-kwh-on-wheels-tested-through-a-real-power-outage/)
- Explorer 5000 Plus — [US manual, pp. 1, 8, 9](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf)
- Apex 300 — [US manual, PDF pp. 12, 18, 23, 26](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf)

**Two units are needed**
- [C] EcoFlow DELTA Pro (original): its own AC output is 120 V, 3,600 W, surge 7,200 W — [DELTA Pro US manual](https://manuals.ecoflow.com/us/product/delta-pro-portable-power-station?lang=en_US). The Double Voltage Hub (model EFD500-PR) plugs into two units' Infinity Ports: "Output voltage: 240 V, 60 Hz", "7200 W max, 30 A max" — [hub manual](https://pdf.lowes.com/productdocuments/cce322cc-7fc1-4b2e-83bc-33c001e736d3/48917601.pdf). That manual gives no surge figure.
- [C] BLUETTI AC300: 240 V needs two AC300+B300 sets plus the P030A Split Phase Fusion Box Pro. The box "is only designed for AC300 and EP500Pro models (100-120V version), it is forbidden to connect P030A to any other power source such as wall outlet, power station, generator or grid". — [P030A manual, p. 2](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/8.20_P030A.pdf)
- [C] P030A rating: "6000W Max @ 220-240V", with an L14-30 outlet. The figure is stated for two EP500Pro. — [P030A manual, pp. 1, 4](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/8.20_P030A.pdf)
- [C] BLUETTI EP500Pro: "With the Fusion Box (P030A), you can connect two EP500Pro in series for 240V/6,000W output." An EP500 cannot be paired with an EP500Pro. — [EP500Pro FAQ, Q10-Q11](https://cdn.shopify.com/s/files/1/2447/7045/files/EP500Pro_FAQ.pdf)
- [C] BLUETTI AC500: "You can build the 240V Split Phase System by pairing two sets of AC500+B300S". BLUETTI's US guide joins them with the AC500 split-phase output cable and a communication cable into a Reliance TRK0505BR transfer switch, one unit set as master and one as slave. — [AC500 home backup guide, pp. 4-7](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC500_B300S-_-__20221219.pdf)
- [C] **If one unit empties, 240 V stops.** AC500: "If one of the AC500+B300S sets is out of power, the split phase system fails automatically." — [AC500 guide, p. 7](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC500_B300S-_-__20221219.pdf). AC300: "If one of the AC300 is out of power, the Split Phase Bonding function will deactivate automatically." — [AC300 manual, p. 35](https://cdn.shopify.com/s/files/1/2447/7045/files/BLUETTI_AC300.pdf)
- [C] Charging a BLUETTI pair with the standard AC cable while bonded is forbidden; it can damage the units and voids the warranty. The split-phase charging cable is a separate purchase. — [AC300 manual, p. 34](https://cdn.shopify.com/s/files/1/2447/7045/files/BLUETTI_AC300.pdf); [AC500 guide, p. 8](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC500_B300S-_-__20221219.pdf)
- [C] Mango Power E: two E units, each with its battery, linked by the E-Link cable and the mSocket Pro; 120 V/240 V split-phase, 30 A maximum. "Disconnect AC charging cables on both E units before plugging into mSocket Pro." — [mSocket Pro manual](https://learn.mangopower.com/products/msocket-pro/user-manual/). 6,000 W for the kit is as reported by [Off Grid Power Boom](https://offgridpowerboom.com/can-a-power-station-run-a-well-pump/).
- [C] Growatt HELIOS 3600 (from the brief's table, not re-opened): 2,200 W at 240 V from one unit on a 6-20 outlet, or 7,200 W split-phase from two with the Double Voltage Hub.

### Inferences
- [C/D] Apex 300, one, two or three units (arithmetic on continuous output, since the maker gives no motor surge; 3,840 W / 240 V = 16 A each):

| Units with Hub A1 | Amps at 240 V | Franklin motors it covers | First one it misses |
|---|---|---|---|
| 1 | 16 A | none | 1/2 HP 3-wire, 23 A |
| 2 | 7,680 / 240 = 32 A | 1/2 HP 3-wire, 23 A | 1/2 HP 2-wire, 32.2 A |
| 3 | 11,520 / 240 = 48 A | 1/2 and 3/4 HP either type, 1 HP 3-wire (41.8 A) | 1 HP 2-wire, 48.7 A |

- [D] A 240 V pump with no neutral draws the same current through both legs, so in a two-unit split-phase pair each unit carries the full pump current on its own leg. Two AC300: 6,000 W surge / 120 V = 50 A per leg on paper. The [AC300 manual, p. 26](https://cdn.shopify.com/s/files/1/2447/7045/files/BLUETTI_AC300.pdf) says it "support[s] surges up to 6000W", gives no 240 V surge, and the P030A is rated 6,000 W (25 A).
- [C] Because both units drain together but other 120 V loads may sit on one leg, a pair can lose the pump early. Put 120 V loads evenly across the two.
- [C] Idle shut-off matters for a pump that rests for hours: turn off ECO mode on the Apex 300 or the AC output can be off when the pressure switch calls.
- [C] OffSprig lists two AC500 joined by a "Fusion Box". BLUETTI's US AC500 guide uses the split-phase output cable, and the P030A manual excludes other stations. A different AC500 box may exist; it was not found here.

### Gaps
- Hub A1, AT1, Anker Double Power Hub and Home Power Panel manuals were not opened. The Apex 300 flyer describes AT1 only as an automatic switch panel "from grid to Apex 300".
- No maker states a combined LRA or 240 V surge figure for two units.
- Original F3800, Nature's Generator L6000 and Powerhouse, OSCAL PowerMax 6000 and PECRON F5000LFP: maker manuals not opened (manuals.plus refused; searches found no maker PDF). Use the brief's table for these.

## Wiring the pump and feeding it from a station safely (angles C and D)

### Takeaway
The pump is hard-wired through its breaker, pressure switch and, on 3-wire pumps, a control box. The makers' supported route is a transfer switch or an inlet box feeding the panel, with neutral and ground connected there. The pump itself uses two hot wires and ground, no neutral.

### Cited Findings
- [D] Control box: "Single-phase three-wire submersible motors require the use of control boxes." The boxes hold "starting capacitors, a starting relay, and, in some sizes, overload protectors". — [Franklin 2007 manual, printed p. 10](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=13)
- [D] In a 3-wire 240 V control box, L1 and L2 come "in from pressure control switch", plus a green ground; "there is no white wire or neutral wire being used in this installation". — [InspectApedia](https://inspectapedia.com/water/Well_Pump_Wiring_Repair.php)
- [C] Franklin: "To prevent accidental electrocution, automatic or manual transfer switches must be used any time a generator is used as standby or back up on power lines." — [Franklin 2007 manual](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=8)
- [C] Franklin start order: "Always start the generator before the motor is started and always stop the motor before the generator is shut down." — [same page](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=8)
- [C] EcoFlow DELTA Pro 3: use an "existing power inlet box and transfer switch"; "DO NOT hook up a power station to the electrical system of a building without a properly installed isolation switch." — [DELTA Pro 3 PDF copy, p. 32](https://bsai.com.mx/cdn/shop/files/EcoFlow_DELTA_Pro_3_User_Manual.pdf)
- [C] EcoFlow DELTA Pro Ultra: one unit to a 30 A transfer switch, or up to two through the 50 Amp Hub to a 50 A transfer switch; where the switch has no inlet, add an inlet box. A licensed electrician should install it. — [PDF copy, pp. 9-12](https://cdn.shopify.com/s/files/1/0551/8462/1620/files/EcoFlow_DELTA_Pro_Ultra_User_Manual.pdf)
- [C/D] Anker F3800 Plus: connect "to your inlet box or transfer switch via the L14-30R". "The neutral (N) and ground (PE) wires of the inlet box or transfer switch must be properly connected"; missing ones "may cause appliances damaged on the circuit". — [F3800 Plus manual, pp. 6-7](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf)
- [C] BLUETTI AC500: Reliance TRK0505BR transfer switch, licensed electrician; "balance the load" between the two phases. The guide notes the neutral and ground bars are joined in the main panel. — [AC500 guide, pp. 4-7](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC500_B300S-_-__20221219.pdf)
- [C] Jackery Explorer 5000 Plus: the manual's home connection is the Jackery Smart Transfer Switch, sold separately. — [Jackery US manual, p. 9](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf)
- [D] Neutral bonding under the NEC (2002 edition, as explained in 2004): if the transfer switch switches the neutral, the generator is a separately derived system and its neutral is bonded at the generator (250.30). If the neutral is not switched, the generator's neutral must not be bonded to its case (250.142). A transfer switch is required whenever a fixed or portable standby generator connects to premises wiring (702.6 in that edition). — [EC&M, 2004-04-23](https://www.ecmweb.com/code-basics/installation-and-operation-optional-standby-systems)
- [D] EcoFlow DELTA Pro 3 has an app setting, "GFCI Support", that "uses the neutral line to simulate the grounding of the grid's neutral conductor" so an external GFCI can trip. — [PDF copy, p. 26](https://bsai.com.mx/cdn/shop/files/EcoFlow_DELTA_Pro_3_User_Manual.pdf)
- [D] PECRON's 240 V outlet has a floating neutral in battery mode, as reported by [Off Grid Power Boom, 2026-11-11](https://offgridpowerboom.com/can-a-power-station-run-a-well-pump/).

### Inferences
- [D] The pump would run on a 240 V-only output, since it needs no neutral. Split-phase matters because the station feeds a panel or transfer switch that also serves 120 V circuits. That is why Anker warns about the neutral at the inlet.
- [C] The bonding question for the electrician: does the transfer equipment switch the neutral, and does the station bond its own? None of the EcoFlow, Anker, BLUETTI or Jackery manuals read says whether its neutral is bonded or floating on battery.

### Gaps
- No manual read names an interlock kit as supported; they name transfer switches, inlet boxes or their own panels.
- Current NEC wording (2023 or 2026, section 702.5) was not opened. The article above covers the 2002 edition, so do not quote it as today's code. Forum posts in search results disagree on whether interlocks count as transfer equipment; the local inspector decides.

## Soft starters and their stated reduction (angles C and D)

### Takeaway
One add-on made for well pumps claims a 40% cut in starting current. It lowers the start, not the running load. No source opened shows it tested on a power station.

### Cited Findings
- [C] SoftStartUSA SoftStart Well Pump: for 115 V and 230 V single-phase submersibles from 0.5 to 3.5 HP; one pump only; "only reduces inrush starting current, not running current". It is wired between the panel breaker and the pump disconnect and pressure switch, on a 20 A 2-pole breaker for 230 V. — [SoftStartUSA generator guide](https://cdn.shopify.com/s/files/1/0401/7084/8411/files/SoftStart_Well_Pump_generator_capabilities_100825.pdf)
- [D] Its stated reduction: "this reduces the inrush by 40%". It puts well pump inrush at "5 to 7 times" running amps. — [same guide](https://cdn.shopify.com/s/files/1/0401/7084/8411/files/SoftStart_Well_Pump_generator_capabilities_100825.pdf). A reseller says "up to 40%" and gives 1.0 to 3.5 HP for 240 V pumps, which conflicts with the maker's 0.5 HP — [Signature Solar](https://signaturesolar.com/softstartusa-softstart-well-pump/). WattFort reports a claim of up to 50% — [WattFort](https://wattfort.com/guides/battery-backup-for-well-pump/).
- [C] The maker's sizing for 230 V pumps with the device: up to 1 HP, a 4,000-5,000 W generator; 1.5 HP, 6,000 W; 3 HP, 7,000 W; 3.5 HP, 8,000 W. All are engine generators; no battery station is listed. — [same guide](https://cdn.shopify.com/s/files/1/0401/7084/8411/files/SoftStart_Well_Pump_generator_capabilities_100825.pdf)
- [C] Franklin's limit on reduced-voltage starters, written for its three-phase motors: full voltage "within THREE SECONDS MAXIMUM", and solid-state starters may not be compatible with its Subtrol-Plus or SubMonitor protection. — [Franklin 2007 manual](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=44)
- [C] Micro-Air EasyStart: fully submersible pumps can't use it; some pumps with a capacitor above ground can be adapted, as reported by [Spark Powered](https://sparkpowered.com/home-backup/well-pump) and [WattFort](https://wattfort.com/guides/battery-backup-for-well-pump/). Micro-Air's own page was not opened.
- [C] Pumps with a built-in soft start: Grundfos SQ/SQE reach full speed in about 2 seconds with low motor current, as reported by [OffSprig](https://offsprig.com/power-station-well-pump/).

### Inferences
- [D] Franklin LRA after the claimed 40% cut (arithmetic, LRA × 0.6): 1/2 HP 2-wire 19.3 A; 3/4 HP 2-wire 24.4 A; 1 HP 2-wire 29.2 A; 1.5 HP 2-wire 40.0 A; 3 HP 3-wire 50.1 A.
- [D] On paper, a 1 HP 2-wire pump then falls under the DELTA Pro 3's 8,000 / 240 = 33.3 A, and a 3 HP pump under the F3800 Plus's 80 A. One Apex 300 (16 A) still misses the 1/2 HP 2-wire pump (19.3 A) and covers only the 1/2 HP 3-wire (13.8 A).
- [D] The guide's inrush examples (20-55 A for 1 to 3 HP) are lower than Franklin's locked-rotor figures (41.8 to 83.5 A). Use the pump's own LRA. The guide also has a sum that is wrong as printed ("60 Amps x .60 = 33").

### Gaps
- No measured before-and-after current from a named tester. A buyer's 64.6 A to 39.8 A reading on a 1.5 HP pump appeared in a search excerpt, but the page refused the read, so it is not usable.

## Named tests, and what the rival pages leave out

### Takeaway
No source opened shows a named tester starting a 240 V well pump on a power station with the pump size and station both given. Several rivals say plainly they have not tested one.

### Cited Findings
- No test by their own account: [Spark Powered](https://sparkpowered.com/home-backup/well-pump), [Battery Generator Guide](https://batterygeneratorguide.com/posts/can-a-power-station-run-a-well-pump/), [WattFort](https://wattfort.com/guides/battery-backup-for-well-pump/), [OffSprig](https://offsprig.com/power-station-well-pump/), [Off Grid Power Boom](https://offgridpowerboom.com/can-a-power-station-run-a-well-pump/). [Enough Watts](https://enoughwatts.com/guides/can-a-power-station-run-a-well-pump) says "No maker publishes a test of a power station starting a well pump."
- [Spark Powered](https://sparkpowered.com/home-backup/well-pump) relays one owner report from DIY Solar Forum: a 240 V well running on two DELTA Pros joined for 240 V. Its summary gives no pump size.
- GeneratorChecker's "compatible" verdict for the F3800 and a 1 HP pump is a calculation, labelled "Spec-Based • No Guarantees", with surge estimated at 3× running watts. Do not cite it as a test. — [GeneratorChecker](https://generatorchecker.pages.dev/compatibility/run/anker-solix-f3800-vs-well-pump-1hp)

**What rivals state and miss.** Text search of 13 pages fetched 2026-12-30: the eight below plus Well Water Authority, The Home Backup, Held in Reserve, UTrendCo and Home Power Facts. The first eight were also read through a summarizer.

| Fact in these notes | Stated by a rival? |
|---|---|
| DELTA Pro Ultra 120 A LRA / 20 A RLA | None of the 13. WattFort, Enough Watts and Well Water Authority give only its 10.8 kW surge |
| F3800 Plus 80 A LRA | Yes: Spark Powered, WattFort, UTrendCo |
| Franklin LRA table | Yes, in whole or part: Spark Powered, WattFort, OffSprig, Off Grid Power Boom, UTrendCo, The Home Backup (1 HP) |
| Surge watts / 240 understates an LRA rating | No match found |
| BLUETTI pair loses 240 V when one unit empties | None of the 13 |
| P030A works only with AC300 and EP500Pro | None of the 13; OffSprig mentions a Fusion Box without the limit |
| Hub A1 for two or three Apex 300, amps per count | None of the 13 names Hub A1 |
| Anker Double Power Hub, 12,000 W | None of the 13 names it |
| Apex 300 lifting mode is resistive only | Yes: Spark Powered, WattFort, UTrendCo. BuyerSheet and Battery Generator Guide list 7,680 W as surge |
| The pump uses no neutral | No match found |
| Neutral and ground must be connected at the inlet (Anker) | Yes: Spark Powered, UTrendCo |
| Surge duration | OffSprig gives "tens of milliseconds" for the DELTA Pro hub's 9,000 W peak; no station figure found |
| No 240 V output on the F3800 while charging from 120 V | Yes: OffSprig (F3800), Off Grid Power Boom (F3800 Plus) |

Pages also cited in the ChatGPT chats: [BuyerSheet](https://buyersheet.com/power-stations/guides/power-station-for-well-pump/) (no LRA, neutral, surge time or two-unit advice) and [Home Resilience Hub](https://homeresiliencehub.com/blog/off-grid-energy/120v-vs-240v-portable-power-stations-well-pumps/) (no surge, LRA or soft-start figures).

### Inferences
- The strongest new line for the page: "Ask for the station's LRA rating, not its surge watts. EcoFlow publishes 120 A for the DELTA Pro Ultra and Anker 80 A for the F3800 Plus; a Franklin 1 HP 2-wire pump needs 48.7 A." Say beside it that both makers wrote the figure for air conditioners and similar compressors.
- The one-or-two answer in one sentence: buy one unit with its own 240 V output and an LRA rating above the pump's. Two 120 V units work only as a pair the maker supports, and on BLUETTI's AC300 and AC500 the pump stops when the first unit empties.

### Gaps (Unsourced: looked for and left out)
- Refused or failed to load, not retried in disguise: DIY Solar Forum threads (403), desertcart review (403), manuals.plus (403), REI-hosted EcoFlow PDF (403), The Solar Store and one US Solar Supplier product page (429), OSHA's generator grounding fact sheet, Anker service articles, Anker E10 and F3800 PDFs at Lowe's, the S5000 manual at Best Buy, BatterySkills' F3800 Plus review, and Franklin's 2026 manual (partial download only).
- BatterySkills says in a search excerpt that an F3800 Plus ran its "test refrigerator, well pump, and a window AC unit" together. The page did not load, so pump size and voltage are not known; left out as evidence.
- The Franklin figures here come from the 2007 edition; confirm the 1.5 to 3 HP rows against the 2026 PDF before printing them.
- An absence in the rival table means the search terms did not match in the page text; an image or a collapsed section could still hold the fact.
