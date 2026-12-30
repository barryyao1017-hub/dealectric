# The motor's maker decides one unit

**Yes. One power station is enough if it makes 240 V by itself and can supply the pump's starting current. A second unit is needed only when each station is 120 V, and it rarely starts a bigger pump.** The deciding figure is the motor's locked-rotor amps (LRA), and horsepower does not reveal it. A 1 HP, 2-wire, 230 V motor draws 48.7 A at start if Franklin made it and 23.5 A if it is a Goulds or Pentek. None of the eight pages ChatGPT cites gives the Goulds or Pentek figure. The best buy that ships now is the Nature's Generator L6000, $2,280 with code. On paper it starts Goulds or Pentek 2-wire motors up to 1 HP, Franklin 2-wire up to 3/4 HP, and 3-wire up to 1 HP. Its 12,000 W peak comes from one retailer's page, so the page should tell shoppers to get an LRA figure from the maker first. For a Franklin 1 HP 2-wire or larger, the stations with a published LRA rating are the Anker SOLIX F3800 Plus (80 A) and EcoFlow DELTA Pro Ultra (120 A), and both are sold out. No named lab has measured a pump start on any station here.

*Conventions.* Sources were read 2026-12-30 unless another date is given. **[D]** marks a figure derived here by arithmetic. "Record" means Dealectric's daily store read or cart test, on the date shown. TSL is The Solar Lab, whose reviews carry no test dates. Motor tables are at 230 V. A stalled motor draws about 240 ÷ 230 = 1.04 times more at 240 V, so fit ratios here use the 240 V figure.

## The same horsepower can need twice the starting current

A running pump is an easy load. The largest maximum-load figure from 1/2 to 1.5 HP is 13.1 A, on [Franklin's 1.5 HP 2-wire motor](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv). Starting is the hard part, and it splits by motor design.

| Motor, 4-inch, 230 V | 1/2 HP | 3/4 HP | 1 HP | 1.5 HP | Source |
|---|---|---|---|---|---|
| **Goulds and Pentek XE, 2-wire** | 16 A | 18 A | **23.5 A** | 43 A | [Goulds BC2WIRE R12](https://cdn.shopify.com/s/files/1/0837/7555/3811/files/2_Wire_motor_Data_sheet.pdf); [Pentair M9112WS](https://flowandfiltrationsolutions.pentair.com/content/dam/extranet/web/nam/pentek/data-sheet/m9112ws-xe-series-ds.pdf) |
| **Franklin 2-wire** | 32.2 A | 40.7 A | **48.7 A** | 66.2 A | [Franklin AIM manual, 2026](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv) |
| Franklin 3-wire | 23 A | 34.2 A | 41.8 A | 51.4 A | Same manual |
| Goulds 3-wire | 21 A | 32 A | 41 A | 49 A | [Goulds service manual, p. 42](https://prod.xylem.com/siteassets/brand/goulds-water-technology/resources/manual/gsservice.pdf) |

The gap at 1 HP is 48.7 ÷ 23.5 = **2.07 times** [D]. Goulds uses a permanent split capacitor motor with a [built-in capacitor](https://cdn.shopify.com/s/files/1/0837/7555/3811/files/2_Wire_motor_Data_sheet.pdf). Franklin's 2-wire motor [switches in a start winding](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv) and drops it as speed rises. The usual advice that "3-wire starts easier" is true of Franklin and backwards for Goulds and Pentek, where 1 HP is 41 A as a 3-wire and 23.5 A as a 2-wire.

**This is the fact to lead with.** I searched the text of all eight cited pages on 2026-12-30, and none gives a Goulds or Pentek LRA. [Spark Powered](https://sparkpowered.com/home-backup/well-pump) says other brands are "close but not identical" to Franklin, which holds for 3-wire motors and fails for these 2-wire ones. [Offsprig](https://offsprig.com/power-station-well-pump/) mentions Goulds only for 120 V jet pumps and says that data has no LRA. The Franklin table and Anker's 80 A are already on rival pages, so they no longer set ours apart.

**How a shopper finds the number.** A 3-wire pump has a [control box on the wall; a 2-wire has none](https://sparkpowered.com/home-backup/well-pump). The nameplate is down the well, so the figure has to come from the paperwork. Goulds packs a [motor data sticker](https://cdn.shopify.com/s/files/1/0837/7555/3811/files/2_Wire_motor_Data_sheet.pdf) with its motors. The page should tell shoppers to go by the motor's maker, not the pump's brand, and to assume the Franklin figure if they can't tell. Older motors differ again: a [Sta-Rite manual](https://cdn.shopify.com/s/files/1/0885/1236/4857/files/2Fstarite.HS.manual.2.pdf) lists a 1 HP 2-wire at 38 A.

## Which station to buy for each pump

Fit = station start amps ÷ (LRA × 1.04) [D]. These are paper matches. I treat 1.10 or more as a pass; that margin is our choice, not a standard.

| Pump | Start at 240 V [D] | Buy now | Better rated, but a wait |
|---|---|---|---|
| Goulds or Pentek 2-wire, 1/2 to 1 HP | 16.7 to 24.5 A | **L6000**, 2.04× at 1 HP | S5000, 1.36× on its 8,000 W peak; see the owner's report below |
| Goulds or Pentek 2-wire, 1.5 HP | 44.9 A | L6000, 1.11×, thin | Jackery 5000 Plus, 1.34×; F3800 Plus, 1.78× |
| Franklin 2-wire, 1/2 and 3/4 HP | 33.6 and 42.5 A | **L6000**, 1.49× and 1.18× | Jackery, 1.41× at 3/4 HP; F3800 Plus, 1.88× |
| Any 3-wire, 1/2 to 1 HP | 21.9 to 43.6 A | **L6000**, 1.15× at the top | Jackery, 1.38×; F3800 Plus, 1.83× |
| Any 3-wire, 1.5 HP | 51.1 to 53.6 A | None | Jackery, 1.12×; F3800 Plus, 1.49× |
| **Franklin 2-wire, 1 HP** | 50.8 A | None alone; L6000 plus a soft starter, 1.64× if the claimed 40% cut holds | F3800 Plus, 1.57×; DELTA Pro Ultra, 2.36× |
| **Franklin 2-wire, 1.5 HP** | 69.1 A | None alone; L6000 plus a soft starter, 1.21× on the same claim | F3800 Plus, 1.16×; DELTA Pro Ultra, 1.74× |
| Franklin 3-wire, 3 HP | 87.0 A | None | DELTA Pro Ultra, 1.38×; F3800 Plus falls short, 0.92× |
| Grundfos SQ or SQE, to 1.5 HP | Soft-start built in | L6000; even a 3,840 W station covers it | — |

The Jackery reaches 1.18× on a Franklin 1 HP 2-wire, but I would not recommend it there. It ["struggled to start a 10,000W surge air conditioner"](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review), which is about 41.7 A [D], below the 50.8 A this pump needs. Grundfos states that starting current [equals the highest nameplate value](https://api.grundfos.com/literature/Grundfosliterature-3835175.pdf) and asks for a generator of at least 2,800 W at 1.5 HP, though that copy carries a 2002 revision mark.

**Why the L6000 is only a conditional pick.** Of the portable 240 V stations in stock in our records, it has the highest published peak. The other is the OSCAL PowerMax 6000, $2,099 on Amazon (in stock 12-28), whose maker gives two surge figures, 30 or 37.5 A [D]. That is enough for a Goulds or Pentek 1 HP 2-wire either way, but not for a Franklin 3/4 HP 2-wire. The L6000's 12,000 W peak appears on [Earthtech Products](https://www.earthtechproducts.com/natures-generator-lithium-6000.html), and I re-read it there. That page also claims that adding a "Lithium 3600" doubles power to "7200W 240V", which does not add up for a 6,000 W unit, so its specs deserve caution. No surge duration, LRA rating, idle draw or independent test turned up. Shoppers should ask Nature's Generator for a motor-start or LRA figure, then test the pump inside the 30-day return window. Direct returns carry a 15% restocking fee if the unit is not in original condition, and the buyer pays return shipping unless it is defective (record).

### The full candidate table: one unit makes 240 V

Start amps from watts are peak ÷ 240 [D]. Usable Wh is rated × 0.85 [D], in line with TSL's [84% on the F3800](https://www.thesolarlab.com/review/testing-the-anker-f3800) and [89% on the DELTA Pro 3](https://www.thesolarlab.com/review/ecoflow-delta-pro-3-review).

| Station | Continuous at 240 V | Start limit, and how it is known | Rated / usable Wh | Price and stock |
|---|---|---|---|---|
| **Nature's Generator L6000** | 6,000 W | 50 A [D], from a [retailer's 12,000 W peak](https://www.earthtechproducts.com/natures-generator-lithium-6000.html) | 3,840 / 3,264 | [$2,399.99](https://www.naturesgenerator.com/products/lithium-6000-power-station), ships now (record 12-28); **$2,280 with DEALECTRIC5** (cart test 12-29) |
| Anker SOLIX F3800 Plus | 6,000 W, 25 A | **80 A LRA**, [Anker manual, p. 6](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf), written about air conditioners | 3,840 / 3,264 | [$2,999.99](https://www.ankersolix.com/products/f3800-plus), sold out (record 12-28) |
| EcoFlow DELTA Pro Ultra | 7,200 W | **120 A LRA or 20 A RLA (running)**, all compressor loads combined, [EcoFlow manual, p. 7](https://cdn.shopify.com/s/files/1/0551/8462/1620/files/EcoFlow_DELTA_Pro_Ultra_User_Manual.pdf) | 6,144 / 5,222 | [$4,399](https://us.ecoflow.com/products/delta-pro-ultra?variant=40758830071881), sold out (record 12-28) |
| Anker SOLIX F3800 (original) | 6,000 W, 25 A | [80 A "peak current limit"](https://pdf.lowes.com/productdocuments/f27f762f-b931-4e48-bf6c-53945bd9b2c4/73986742.pdf); not labelled LRA | 3,840 / 3,264 | No current price; [$2,299.99 on 10-14](https://offsprig.com/power-station-well-pump/), third party |
| Jackery Explorer 5000 Plus | 7,200 W, 30 A | 60 A [D], from [14,400 W surge](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf) | 5,040 / 4,284 | [$3,499](https://www.jackery.com/products/jackery-explorer-5000-plus), pre-order, ships by Jan 8 (12-29) |
| OUPES Guardian 6000 V2 | 6,000 W | 37.5 A [D], from [9,000 W surge](https://enoughwatts.com/guides/can-a-power-station-run-a-well-pump) | 4,608 / 3,917 | [$2,699](https://oupes.com/products/oupes-guardian-6000-v2-portable-power-station), pre-order, Feb 20, 2027 (record 12-28); $1,899 with an automatic discount seen 12-18 |
| EcoFlow DELTA Pro 3 | 4,000 W | 33.3 A [D], from [8,000 W surge](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US) | 4,096 / 3,482 ([3,790 measured](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-delta-pro-3)) | [$2,799](https://us.ecoflow.com/products/delta-pro-3-portable-power-station?variant=41385721004105), sold out (record 12-28) |
| Anker SOLIX S5000 | 4,500 W | 33.3 A [D], from an [8,000 W peak](https://the-gadgeteer.com/2026/10/29/ankers-s5000-keeps-240v-output-available-while-charging-from-120v/) lasting "a fraction of a second" | 5,024 / 4,270 | [$2,999.99](https://www.ankersolix.com/products/s5000-portable-power-station), pre-order, Apr 13, 2027 (record 12-30) |
| OSCAL PowerMax 6000 | 6,000 W | 37.5 or 30 A [D]; the maker gives both 9,000 W and 7,200 W (record) | 3,600 / 3,060 | [$1,799.99](https://store.oscal.hk/products/oscal-powermax-6000-price), sold out at OSCAL (record 12-28); [$2,099 on Amazon](https://www.amazon.com/dp/B0F9KL9NCD), in stock 12-28 |
| BLUETTI Apex 300 | 3,840 W, 16 A | **16 A** continuous; the 7,680 W mode is ["only for pure resistive loads"](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf) | 2,764.8 / 2,350 | [$1,699](https://www.bluettipower.com/products/apex-300-home-battery-backup), sold out (record 12-28) |
| EcoFlow TITAN 5000 / 5000 Plus | [7,200 W](https://backuppowerhub.com/ecoflow-titan-review/) | None published | 5,017.6 / 4,265 | [$3,199](https://us.ecoflow.com/products/ecoflow-titan-5000?variant=55912975138889), late January / [$3,699](https://us.ecoflow.com/products/ecoflow-titan-5000-plus), mid-February 2027 (record 12-28) |
| PECRON F5000LFP | 7,200 W | None published | 5,120 / 4,352 | [$2,399](https://www.pecron.com/products/pecron-f5000lfp-portable-power-station), "Ships Early-Mid Jan", marked unavailable |
| Jackery HomePower 3600 Pro Max | 4,000 W | 33.3 A [D] advertised; [topped out near 7,000 W](https://www.thesolarlab.com/review/jackery-homepower-3600-pro-max) | 3,584 / 3,046 | [$2,099, sold out](https://backuppowerhub.com/best-power-stations-for-well-pump-backup/) (page updated 12-17) |

Three larger systems belong in a footnote. The Nature's Generator Powerhouse Gen 2 ($2,999.99, ships now, record 12-28) weighs 434 lb and uses lead-acid batteries. The EcoFlow DELTA Pro Ultra X ($8,199) and Anker SOLIX E10 ($6,499) are pre-orders for mid-January 2027 (records 12-28 and 12-30), priced as home systems.

### Surge watts are weak evidence in both directions

**Dividing surge watts by 240 does not produce an LRA rating.** EcoFlow's 10,800 W gives 45 A [D], against its published 120 A. [Its manual](https://cdn.shopify.com/s/files/1/0551/8462/1620/files/EcoFlow_DELTA_Pro_Ultra_User_Manual.pdf) applies the watts to resistive heaters and the amps to compressors. The estimate can also flatter a station: held for seconds, several gave out below their advertised surge.

| Station | Advertised | What TSL saw |
|---|---|---|
| Jackery 5000 Plus | 14,400 W | [Ran 8,000 and 9,500 W for 20 to 30 s](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review) |
| DELTA Pro Ultra | 10,800 W | [About 9,200 W for about 10 s, then shut down](https://www.thesolarlab.com/review/testing-the-ecoflow-delta-pro-ultra) |
| F3800 | 9,000 W | [8,000 W for 2 to 3 s](https://www.thesolarlab.com/review/testing-the-anker-f3800) |
| DELTA Pro 3 | 8,000 W | [5,100 W for nearly a minute; shut down near 6,000 W](https://www.thesolarlab.com/review/ecoflow-delta-pro-3-review) |

These are seconds-long overloads. A 2-wire split-phase motor's start winding is powered for only [about a third of a second](https://www.thedriller.com/articles/88583-tech-topics-single-phase-electrical-components), so the results rank stations and do not predict a pump start.

**One owner's report on the S5000.** A commenter named Kevin wrote that their 1/2 HP pump, 120 ft deep, peaks at 28.5 A at startup. Their S5000 starts it when little else is running. ["If I have any more than 200W-300W already on the S5000, it will shut down when the well pump kicks on."](https://backuppowerhub.com/best-power-stations-for-well-pump-backup/) An [earlier comment](https://backuppowerhub.com/?p=9229) from the same name put the threshold at 400 W and the depth at about 130 ft. Neither comment names a meter, motor brand or wire count. This is one owner, not a test, and it shows a thin margin rather than a flat failure: 28.5 × 240 + 300 = 7,140 W, or 89% of the 8,000 W peak [D]. TSL says the S5000 [starts high-LRA appliances "smoothly"](https://www.thesolarlab.com/review/anker-solix-s5000), without giving watts.

## Two units buy voltage, not starting power

A pair makes sense for someone who already owns one 120 V station with a maker's 240 V kit, or who wants the larger battery. Expansion batteries add hours and [do not raise output](https://wattfort.com/guides/battery-backup-for-well-pump/).

| Pair and required link | 240 V output | Start figure | Rated Wh | Price and stock |
|---|---|---|---|---|
| 2× EcoFlow DELTA Pro + [Double Voltage Hub](https://pdf.lowes.com/productdocuments/cce322cc-7fc1-4b2e-83bc-33c001e736d3/48917601.pdf) | 7,200 W, 30 A | [9,000 W for tens of ms](https://offsprig.com/power-station-well-pump/) = 37.5 A [D] | 7,200 | [About $3,937 on 10-14](https://offsprig.com/power-station-well-pump/) |
| 2× Growatt HELIOS 3600 + Double Voltage Hub | 7,200 W, 30 A | None published | 7,372.8 | [$2,899](https://us.growattstore.com/products/growatt-helios-3600-portable-power-station?variant=46387070894267), sold out (record 12-28) |
| 2× Anker SOLIX F3000 + Double Voltage Hub | [7,200 W, 30 A](https://wellwaterauthority.com/guides/well-pump-backup-power/) | None published | 6,144 | 2 × [$1,899.99](https://www.ankersolix.com/products/f3000) = $3,799.98 plus hub, sold out (record 12-28) |
| 2× Mango Power E + [mSocket Pro](https://learn.mangopower.com/products/msocket-pro/user-manual/) | 6,000 W, 25 A | None published | 7,066 | [$2,599 kit on 11-11](https://offgridpowerboom.com/can-a-power-station-run-a-well-pump/); single unit sold out (record 12-28) |
| 2× BLUETTI AC300 + B300 + [P030A Fusion Box Pro](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/8.20_P030A.pdf) | 6,000 W, 25 A | None published | 6,144 | [About $3,727 on 10-14](https://offsprig.com/power-station-well-pump/) |
| 2× BLUETTI AC500 + B300S + [split-phase cable](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC500_B300S-_-__20221219.pdf) | [7,200 W](https://offsprig.com/power-station-well-pump/) | None published | 6,144 | [$4,699 on 10-14](https://offsprig.com/power-station-well-pump/) |
| 2× PECRON E3800LFP + [240V Connect Box](https://www.pecron.com/products/pecron-240v-connect-box-for-e3600lfp) | 8,400 W, 35 A | None published | 7,680 | 2 × [$1,399](https://www.pecron.com/products/pecron-e3800lfp-portable-power-station-4200w-3840wh) + $99 = $2,897; box marked unavailable |

**Every pair with a known figure offers less starting current than one F3800 Plus.** The kits are not interchangeable either. BLUETTI says it is ["forbidden"](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/8.20_P030A.pdf) to use the P030A with anything but the AC300 and EP500Pro. In its [AC300](https://cdn.shopify.com/s/files/1/2447/7045/files/BLUETTI_AC300.pdf) and [AC500](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/AC500_B300S-_-__20221219.pdf) pairs, the 240 V output stops when either unit runs empty, a point none of the rival pages searched mentions.

Some single-unit stations can also be doubled. [Two Apex 300s on a Hub A1](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf) give 7,680 W, or 32 A [D], which covers a Goulds or Pentek 1 HP 2-wire (1.30×) but not a Franklin 1/2 HP 2-wire (0.95×). Two L6000s combine for 12,000 W continuous (record). No maker publishes a start figure for any pair.

## Connect through an inlet, and start the pump on its own

A 240 V submersible is hard-wired, so it never plugs into the station. The station's 240 V outlet feeds an inlet box, and a transfer switch or an interlocked breaker keeps the utility and the battery from ever connecting to each other. **Never feed the house through a dryer, range or wall outlet.** That is backfeeding, which [Spark Powered](https://sparkpowered.com/home-backup/well-pump) notes is illegal and can electrocute line workers. Franklin says [transfer switches "must be used"](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=8) whenever a generator backs up power lines, and EcoFlow forbids connecting a station to a building [without an isolation switch](https://bsai.com.mx/cdn/shop/files/EcoFlow_DELTA_Pro_3_User_Manual.pdf). The station manuals read name transfer switches, inlet boxes and their own panels, and none names an interlock kit. A licensed electrician and the local inspector should settle that choice.

The pump uses [two hot wires and a ground, with no neutral](https://inspectapedia.com/water/Well_Pump_Wiring_Repair.php). The panel still needs one: Anker warns that a [missing neutral or ground at the inlet](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf) can damage appliances. The electrician should also check whether the station bonds its neutral, because none of the EcoFlow, Anker, BLUETTI or Jackery manuals read says.

**Operating limits can stop a pump that would otherwise start.** Franklin's order is [generator on before the motor, motor off before the generator](https://audio.manualsonline.com/manuals/mfg/franklin/2007.html?p=8). The F3800 Plus gives [no 240 V while charging from a 120 V outlet](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf). The Jackery's 240 V outlets [don't work in bypass mode](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf) while it is plugged into the wall. The DELTA Pro 3 [cannot run its 240 V and 120 V outputs together](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US). The Apex 300 [switches AC off after 4 hours under 10 W](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf) unless ECO mode is disabled.

### A soft starter cuts the start, not the running load

SoftStartUSA sells a unit for 115 and 230 V single-phase submersibles and says it ["reduces the inrush by 40%"](https://cdn.shopify.com/s/files/1/0401/7084/8411/files/SoftStart_Well_Pump_generator_capabilities_100825.pdf). If that holds, a Franklin 1 HP 2-wire falls from 50.8 to 30.5 A, and a 1.5 HP from 69.1 to 41.4 A [D]. That brings both within the L6000's 50 A. The 1 HP motor becomes an edge case for the DELTA Pro 3 and S5000, at 33.3 ÷ 30.5 = 1.09× [D].

Three cautions belong beside it. The maker lists engine generators only, with no battery station. Franklin warns against pairing a [reduced-voltage starter with a minimum-sized generator](https://fele.widen.net/content/mrbmponfcz/pdf/M1311_60Hz_AIM_Manual.pdf?u=bt7ctv). And sources disagree on coverage: the maker says 0.5 to 3.5 HP, while [Signature Solar](https://signaturesolar.com/softstartusa-softstart-well-pump/) says 1.0 to 3.5 HP for 240 V pumps and "up to 40%". No price could be sourced.

### Idle draw can use more energy than pumping

Gallons = usable Wh ÷ motor watts × gallons per hour [D]. Flow comes from [Goulds' 10GS chart](https://cdn.shopify.com/s/files/1/0550/0351/3041/files/GS-5-25.pdf) at 40 psi: 7.5 gpm for 1/2 HP and 14.7 for 1 HP at 100 ft, and 10.3 for 1 HP at 200 ft. Watts are [Goulds' maximum-load figures](https://cdn.shopify.com/s/files/1/0837/7555/3811/files/2_Wire_motor_Data_sheet.pdf), 1,035 and 1,770 W, so the results lean low.

| Station | 1/2 HP, 100 ft | 1 HP, 100 ft | 1 HP, 200 ft |
|---|---|---|---|
| L6000, F3800, F3800 Plus | 1,419 gal | 1,626 gal | 1,140 gal |
| DELTA Pro 3 | 1,514 | 1,735 | 1,216 |
| S5000 | 1,857 | 2,128 | 1,491 |
| Jackery 5000 Plus | 1,863 | 2,135 | 1,496 |
| DELTA Pro Ultra | 2,271 | 2,602 | 1,823 |

Worked line: 3,264 ÷ 1,770 × 60 × 14.7 = 1,626 gallons. This covers energy only; several of these stations cannot start the larger motors.

Leaving the inverter on for the pressure switch changes the picture. At 300 gallons a day from 200 ft, a 1 HP pump uses 859 Wh [D]. The F3800's idle draw, [80 W](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review), uses 1,920 Wh a day.

| Station | Idle draw | Days per charge, inverter always on [D] | Days with no idle draw [D] |
|---|---|---|---|
| F3800 | [80 W](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review) | 1.2 | 3.8 |
| Jackery 5000 Plus | [58 W](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review) | 1.9 | 5.0 |
| S5000 | [13.7 W in 240 V mode](https://www.thesolarlab.com/review/anker-solix-s5000), possibly Anker's own figure | 3.6 | 5.0 |

The practical advice is to switch the station on, fill the pressure tank and some containers with other loads off, then switch it off. That also gives the pump the most starting headroom.

## What to leave out, correct and re-read

### Not recommended

| Option | Why |
|---|---|
| One BLUETTI Apex 300 | 16 A at 240 V against 16.7 A for the easiest motor here. Its manual says motors ["could easily overload the Apex 300"](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf). A Grundfos SQ is the exception. |
| One Growatt HELIOS 3600 | 2,200 W at 240 V (record) = 9.2 A [D]. |
| DELTA Pro 3 for a Franklin 2-wire | 0.99× at 1/2 HP and 0.66× at 1 HP. It suits Goulds or Pentek 2-wire motors to 1 HP. |
| S5000 as the default pick | April 2027 shipping, and one owner reports shutdowns on a 1/2 HP pump. |
| TITAN 5000 and 5000 Plus, PECRON F5000LFP | No published start figure to compare. |
| Any 120 V-only station, or two without the maker's 240 V kit | Wrong voltage. Two ordinary units [cannot be joined to make 240 V](https://thehomebackup.com/solar-generators/well-pump/). |

### Corrections to the current page

| Now on the page | Change to |
|---|---|
| Lead pick is the F3800 Plus | Sold out on every read since 11-29. Lead with the motor split, then the L6000, which the page omits. Add the DELTA Pro Ultra's 120 A. |
| Only Franklin motors | Add the Goulds and Pentek rows. |
| S5000 "clears" 1/2 HP 2-wire at 1.04× | 0.99× at 240 V, with the owner's report beside it. |
| DELTA Pro 3 at 1.04× | 0.99× at 240 V. |
| F3800 Plus 1.21×; Jackery 1.23× and 1.17× | 1.16×; 1.18× and 1.12× at 240 V, with TSL's air-conditioner result beside the Jackery. |
| 80 A credited to The Home Battery Report | Cite [Anker's manual](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf). |
| Gallons for 1/2 HP, about 2,920 on the F3800 Plus | About 1,419 at 100 ft. The old sum assumed 10 gpm at 670 W; the 1/2 HP chart gives 7.5 gpm. The 1 HP figure (1,620) holds at 100 ft and drops to 1,140 at 200 ft. |
| "300-gallon day in 2.4 hours" from a 400 W panel | It assumes 15 W idle. At the F3800's 80 W: (605 + 1,920) ÷ 400 = 6.3 hours [D]. |
| OSCAL surge 7,200 W | State both maker figures. Sold out at OSCAL, but $2,099 on Amazon (12-28). |
| Robb Sutton's DELTA Pro 3 start | Keep it only as an unmeasured claim. The ["2800W surge"](https://robbsutton.com/ecoflow-delta-pro-3-review/amp/) is 11.7 A [D], barely above that motor's running current. |

Two product records also need edits. The Apex 300 caveat cites a GeneratorChecker "test" that is [a calculation](https://generatorchecker.pages.dev/compatibility/run/anker-solix-f3800-vs-well-pump-1hp), and the S5000 caveat says no independent reports exist.

### Where sources or researchers disagree

| Point | The two sides | Use |
|---|---|---|
| L6000 surge | One researcher found none; another found 12,000 W at one retailer | 12,000 W, attributed to the retailer |
| F3800 start limit | Rivals list 9,000 W (37.5 A); Anker's document says 80 A without saying RMS or crest. If crest, 56.6 A RMS [D] | Keep it out of the picks until re-read |
| Franklin table | 2007 edition: 66.6 A, 52 A and 9.8 A maximum at 1 HP. 2026: 66.2, 51.4 and 10.4 | 2026 |
| DELTA Pro 3 and 1 HP | [EcoFlow rates it for a 1 HP water pump](https://the-gadgeteer.com/?p=556991), as reported by The Gadgeteer; the paper sum says 0.66× for Franklin 2-wire | Both fit if the motor is a low-LRA type; say so |
| Apex 300 surge | [BLUETTI's flyer](https://ussolarsupplier.com/cdn/shop/files/APEX_Spec_1.pdf) sells 7,680 W for a pool pump; its manual limits it to resistive loads | The manual |
| Fit ratios in the notes | One set used 230 V amps, the other 240 V | 240 V, as here |

### Re-read before publishing, or leave out

| Item | Status |
|---|---|
| Goulds 10GS flows | Columns were aligned from extracted PDF text. I checked them against the chart's shut-off row and they agree, but nobody has seen the page image. |
| Franklin 2026 table | Read by one researcher; my download was incomplete. [UTrendCo](https://utrendco.com/blog/can-portable-power-station-run-well-pump) prints the same LRA values to 1.5 HP. The 3 HP figure (83.4 A) comes through [Spark Powered](https://sparkpowered.com/home-backup/well-pump). |
| Goulds 3-wire LRA | From the 2015 columns. The 2011 columns look shifted by a row; don't quote them. |
| Original F3800's 80 A | One researcher's read of a Lowe's-hosted copy; my copy arrived truncated. |
| 80 A and 120 A ratings | I re-read both manuals. Each is written for air conditioners and similar loads, not well pumps, and the page must say so. |
| L6000 | LRA, surge duration, idle draw and 240 V outlet type: not sourced. |
| Jackery, L6000 and OSCAL Amazon stock | Re-read on publishing day. Two-unit kit prices date from 10-14 and 11-11. |
| Not sourced at all | A named, measured pump start on any station; a start figure for any two-unit setup; prices for the SoftStart, EcoFlow's hub and a new F3800; Kevin's meter and motor type; current NEC wording on interlocks. |

## Conclusion

The question "one unit or two" sends shoppers to the wrong variable. Two neighbors with 1 HP pumps can need stations a class apart, and the difference is printed on motor paperwork they may already have. That makes the page's most useful instruction a cheap one: find the motor's maker and LRA before choosing a battery.

It also changes what the page should promise. Only Anker and EcoFlow publish an amp rating that can be set beside a motor's, and neither station can be bought today. Until one returns, the honest pick is an L6000 with a condition attached. A written LRA figure from Nature's Generator would do more for this page than any further comparison of surge watts.
