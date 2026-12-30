# Compatibility and mechanism: connecting a power station to a travel trailer (angles C and D)

All pages read 2026-12-30 unless a line says otherwise. US models only. "Read as PDF text" means the maker's PDF was opened and its text extracted. "Read through a page reader" means the wording came back through a summarising fetch tool, so check it on the live page before printing it as a verbatim quote.

**Findings the page can lead with**
1. (C/D) Anker's own manual says the SOLIX C2000 Gen 2 has a floating ground and tells the owner to buy a ground-neutral plug. Progressive Industries' EMS cuts power on an open ground, and its manual also says "NEVER plug the EMS into an inverter". None of the 10 rival pages read states either.
2. (C/D) Anker's F3800 Plus manual gives a start limit in the unit printed on air conditioners: 80 A LRA. Every 13,500 and 15,000 BTU unit in Dometic's Brisk II Evolution table is 50 to 79 A. No rival page read gives an LRA figure in amps.
3. (D) A common 55 A trailer converter is rated at 950 W input. That can stop a 2,400 W station from running a 1,650 W air conditioner at the same time.

## 1. Which stations have a native TT-30R outlet, at what amps, and who sells an RV adapter or states RV use?

### Takeaway
A TT-30R shape does not mean 30 A. By the makers' manuals the real limit runs from 20 A (Anker C2000 Gen 2) through 25 A (Anker F3800 Plus) to 30 A (EcoFlow DELTA Pro 3, BLUETTI Apex 300), and the Apex 300 drops to 16 A when it is switched to 240 V.

### Cited Findings
Angle C, port limits from the manuals:

| Station | TT-30 / 30 A port | Whole-station AC limit | Source |
|---|---|---|---|
| Anker SOLIX C2000 Gen 2 | TT-30: 120 V, 20 A, 2,400 W max | 2,400 W | [Anker manual, read as PDF text](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf) |
| Anker SOLIX F3800 Plus | TT-30: 120 V, 25 A, 3,000 W max | 6,000 W | [Anker manual, read as PDF text](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf) |
| BLUETTI Apex 300 | 3,600 W, 30 A max; "TT-30 can only output 16A Max. when the AC output voltage is switched to 240V." | 3,840 W | [BLUETTI manual, read as PDF text](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf) |
| BLUETTI Elite 300 | Has a TT-30 port; the manual gives no separate amp rating for it | 2,400 W (2,400 / 120 V = 20 A) | [BLUETTI manual, read as PDF text](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) |
| EcoFlow DELTA Pro 3 | One NEMA TT-30R, 120 V, 30 A | 4,000 W, surge 8,000 W | [EcoFlow US manual, page reader](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US) |
| EcoFlow DELTA 3 Ultra Plus | One port at 30 A max (connector type not named) | 3,600 W, surge 7,200 W | [EcoFlow US manual, page reader](https://manuals.ecoflow.com/us/product/delta-3-ultra-plus?lang=en_US) |
| EcoFlow DELTA 3 Ultra | One port at 30 A max, US version (connector type not named) | 3,600 W, surge 7,200 W | [EcoFlow manual, Canada page with US ratings, page reader](https://manuals.ecoflow.com/ca/product/delta-3-ultra?lang=en_US) |
| Jackery HomePower 3000 | TT-30 RV port, 120 V, 30 A | 3,600 W, surge 7,200 W | [manuals.plus copy, not Jackery's own PDF](https://manuals.plus/asin/B0FFSLG3WZ.pdf) |

- DELTA Pro 3: the high-voltage and low-voltage AC output buttons "cannot be used at the same time", so its 240 V outlets and its TT-30 side do not run together — [EcoFlow US manual, page reader](https://manuals.ecoflow.com/us/product/delta-pro-3-portable-power-station?lang=en_US)
- Boost modes are for heaters, not air conditioners. The Elite 300's Power Lifting is "only for pure resistive loads", and actual output stays 2,400 W — [BLUETTI Elite 300 manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf)
- The Apex 300's Power Lifting carries the same limit ("only for pure resistive loads rated 3,840W-7,680W") — [BLUETTI Apex 300 manual](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf)
- C2000 Gen 2: SurgePad (up to 3,000 W) "works better with devices that generate heat" and does not work in bypass mode — [Anker manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)
- Anker calls the F3800 Plus the RV choice over the F3800: it has a TT-30R output, the F3800 does not — [Anker SOLIX support, page reader](https://service.ankersolix.com/article-description/F3800-F3800-Plus-Your-Top-Questions-Answered)
- A station without a TT-30 needs a 30 A to 15 A adapter, and the trailer then gets 1,800 W at most (15 A x 120 V) — [powersized.com, a rival page](https://powersized.com/best/rv/)
- Jackery HomePower 3000: "to power an RV through the TT-30 port, you need to connect a grounding adapter" — [solutionenergy.com, a rival page, reporting Jackery](https://solutionenergy.com/portable-power/rv/). A second rival page reports the same requirement — [quiettechreport.com](https://quiettechreport.com/best-portable-power-stations-rv-air-conditioners/)
- The one Jackery Grounding Adapter listing opened ($49) names only the HomePower 3600 Pro Max as compatible — [invertersrus.com](https://invertersrus.com/product/jackery-grounding-adapter-for-homepower-3600-pro-max/)

### Inferences
- Usable watts through the 30 A cord: C2000 Gen 2 20 x 120 = 2,400 W; F3800 Plus 25 x 120 = 3,000 W; Apex 300 in 240 V mode 16 x 120 = 1,920 W; DELTA Pro 3 30 x 120 = 3,600 W.
- The current page picks the HomePower 3000. If Jackery requires a grounding adapter for RV use, and the adapter is listed only for another model, that belongs beside the pick. Confirm with Jackery first.

### Gaps
- Jackery's own wording on the grounding adapter was not opened (its store was left alone under the wave rules).
- AC200L: the PDF found was the Japanese manual, so there is no US TT-30 figure here.
- TT-30 ratings for the Anker S5000, BLUETTI Apex 200 and Growatt INFINITY 2000 PRO were not checked in a manual. The brief's table carries store figures.

## 2. Floating neutral: what do station makers and EMS makers state, and is a bonding plug advised?

### Takeaway
Anker says its C2000 Gen 2 floats and needs a ground-neutral plug for devices that require a bond. The two EMS makers accept a bonding plug on a generator, but Progressive says never to plug its EMS into an inverter, and Hughes says no EMS is needed on a battery generator.

### Cited Findings
Angle D, the mechanism:
- "RV wiring is different than house wiring. In an RV, neutral and ground conductors are isolated whereas in a house they are bonded at the service panel" — [Progressive Industries EMS-PT30X / PT50X manual, read as PDF text](https://images.camperid.com/progressive-industries/items/pdf/ems-pt30x-instruction-manual.pdf)
- On an open ground "the EMS will read an error code of E 2, and the EMS will not allow power to the RV" — [same manual](https://images.camperid.com/progressive-industries/items/pdf/ems-pt30x-instruction-manual.pdf)

Angle C, station makers:
- Anker SOLIX C2000 Gen 2, FAQ 8: "Some devices require a neutral-ground bond to function properly. The power station uses a floating ground design, so you'll need to purchase a ground neutral plug. Simply plug the ground neutral plug into one of the AC outlets on the power station, and your device will work as expected." — [Anker manual, read as PDF text](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)
- Anker SOLIX F3800 Plus: no floating or bonded statement. It says the neutral and ground wires of the inlet box or transfer switch "must be properly connected" when the 240 V port is used — [Anker manual](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf)
- BLUETTI Elite 300: a text search of the manual found no use of "neutral" or "floating". Its grounding terminal is to be used only when connected to the home grid with a 2-pin cable or an ineffective wall ground, and the connected device has a metal case. It is not offered as an RV fix — [BLUETTI manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf)
- EcoFlow DELTA 3 Ultra Plus: the manual says the product must be grounded and does not address neutral or RV use — [EcoFlow US manual, page reader](https://manuals.ecoflow.com/us/product/delta-3-ultra-plus?lang=en_US)
- Mike Sokol (RVelectricity) says "solar generators" from Jackery, Southwire and Bluetti are built with a floating ground, and that some have no ground contacts in their outlets. This is his statement, not the makers' — [Jan 20, 2023](https://rvelectricity.substack.com/p/solar-generator-n-g-bonding), repeated [Apr 10, 2024](https://rvelectricity.substack.com/p/solar-generator-bonding)

Angle C, EMS makers:
- Progressive: "NEVER plug the EMS into an inverter. This does not preclude using inverter-generator." — [EMS-PT30X / PT50X manual](https://images.camperid.com/progressive-industries/items/pdf/ems-pt30x-instruction-manual.pdf)
- Progressive on bonding: never connect neutral and ground in the RV's wiring, but "This does not stop you from using a 'generator plug' that ties together neutral and ground as this is perfectly safe when using a generator." — [same manual](https://images.camperid.com/progressive-industries/items/pdf/ems-pt30x-instruction-manual.pdf)
- Why Progressive bars inverters, second-hand: a forum member quotes a Progressive support email that some inverters "provide a modified sine output, which can cause damage" and others switch to modified sine under heavy load — [Good Sam forum, Oct 2015](https://community.goodsam.com/t5/technical-issues/ems-units-are-recommended-for-use-with-commercial-power-only/m-p/1932136)
- Hughes Power Watchdog on a generator: "YES! A 'GROUND NEUTRAL BOND PLUG' will be required for use with a generator"; with the plug the unit "will no longer fault E7/E8" — [Power Watchdog FAQ, page reader](https://www.powerwatchdog.com/faq)
- Hughes on a "solar charging/battery generator system": the answer begins "NO", says surge protectors do not work with a DC source, and says a Watchdog "or any surge protector/EMS is not needed". The entry does not separately address a station's AC outlets — [Power Watchdog FAQ, page reader](https://www.powerwatchdog.com/faq)
- etrailer (Claire H., 7/17/2026): a floating neutral can make the Watchdog or other EMS units show "open ground" or "open neutral"; the Hughes bonded plug HU33FR in the generator can fix it — [etrailer](https://www.etrailer.com/question-547896.html)
- The HU33FR goes only in the generator's own 15 A outlet: "You CAN NOT plug this into any outlets in your Lance 650, only on the generators" (Kevin C, 2022) — [etrailer](https://www.etrailer.com/question-640782.html)

Other EMS limits that matter on a battery station (EMS-PT30X):
- Cuts power below 104 V for more than 6 seconds, or above 132 V — [Progressive manual](https://images.camperid.com/progressive-industries/items/pdf/ems-pt30x-instruction-manual.pdf)
- Waits 136 seconds (2 min 16 s) before passing power, on first plug-in and after any fault — [same manual](https://images.camperid.com/progressive-industries/items/pdf/ems-pt30x-instruction-manual.pdf)

### Inferences
- A power station's AC output comes from an inverter, so Progressive's "never plug into an inverter" line covers it as written. The manual makes no exception for pure sine wave. Safe advice: do not put a Progressive portable EMS between the station and the trailer without asking Progressive.
- Do not tell readers a bonding plug is fine on every station. Of the station makers checked, only Anker says to use one, and only in the C2000 Gen 2 manual.
- "Dead trailer for two minutes, then it works" is the EMS delay, not a station fault.

### Gaps
- Anker says to put the plug in an AC outlet. It does not say whether that also bonds the TT-30 outlet.
- No BLUETTI, EcoFlow or Jackery document opened says whether the output neutral floats.
- Hardwired EMS models (HW30C, HW50C) were not checked in their own manuals.

## 3. Converter loop: what do WFCO and Progressive Dynamics converters draw, and how is the breaker switched off?

### Takeaway
Plugging in the shore cord also powers the trailer's converter, which charges the trailer battery from the station. The makers rate common 55 to 60 A converters at 950 to 1,000 W input. The converter has its own breaker in the AC panel, and switching it off stops the loop.

### Cited Findings
Angle C, rated input:

| Converter | DC output | Rated input | Source |
|---|---|---|---|
| WFCO WF-8935 | 35 A | 600 W | [WFCO spec sheet, read as PDF text](https://manuals.heartlandowners.org/manuals/Electrical/Power_Center/WFCO/WF8900_Series_WFCO_Power_Center_Spec_Sheet.pdf) |
| WFCO WF-8945 | 45 A | 780 W | same sheet |
| WFCO WF-8955 | 55 A | 950 W | same sheet; the WF-8955-AD-REP kit is also 950 W — [Camping World sheet](https://www.campingworld.com/on/demandware.static/-/Sites-CampingWorldAutobahn-Library/default/dw5429626e/manuals/058364SP.pdf) |
| WFCO WF-8965 | 65 A | 1,260 W | same WFCO sheet |
| WFCO WF-8975 | 75 A | 1,300 W | same WFCO sheet |
| Progressive Dynamics PD9130 | 30 A | 500 W | [PD9100 / PD9200 manual, read as PDF text](https://forestriverinc.com/files/Component-Manuals/Electrical/Progressive%20Dynamics%20-%20Power%20Converter%20Model%20PD9100,%20PD9200%20Series%20Owner's%20Manual.pdf) |
| Progressive Dynamics PD9140 | 40 A | 600 W | same manual |
| Progressive Dynamics 45 A (PD9145, PD9245) | 45 A | 725 W | same manual |
| Progressive Dynamics 60 A (PD9160, PD9260) | 60 A | 1,000 W | same manual |
| Progressive Dynamics 80 A | 80 A | 1,300 W | same manual |

Angle D, how long it pulls hard:
- WFCO: a discharged battery puts the converter in Bulk Mode at 14.4 V, held "until the current draw drops to approximately five Amps, or until the timer reaches four hours (whichever happens first)" — [WFCO WF-8900-AD manual, read as PDF text](https://forestriverinc.com/files/Component-Manuals/Electrical/WFCO%20-%20Power%20Converter%20Model%20WF-8900%20-AD%20Series%20Operator%20Manual.pdf)
- For a lithium trailer battery, WFCO's bulk stage runs one to four hours at 14.6 V — [same manual](https://forestriverinc.com/files/Component-Manuals/Electrical/WFCO%20-%20Power%20Converter%20Model%20WF-8900%20-AD%20Series%20Operator%20Manual.pdf)

Switching it off:
- WFCO's replacement steps refer to a dedicated breaker in the AC section: "MAKE SURE THE CONVERTER BREAKER IS IN THE OFF POSITION" — [WFCO manual](https://forestriverinc.com/files/Component-Manuals/Electrical/WFCO%20-%20Power%20Converter%20Model%20WF-8900%20-AD%20Series%20Operator%20Manual.pdf)
- Progressive Dynamics PD4060K: the converter "does run to a circuit breaker in the AC distribution panel so you would be able to disconnect it" (Kevin C, 02/14/2024) — [etrailer](https://www.etrailer.com/question-743504.html)
- powersized.com already states the loop and the fix: "Switching off the converter's breaker stops that loss", only if the house battery can carry the 12 V loads — [powersized.com](https://powersized.com/best/rv/)

### Inferences
- Converter alone at rated input (upper bound, before inverter loss): 2,048 Wh / 950 W = 2.2 h; 3,014 Wh / 950 W = 3.2 h; 3,072 Wh / 950 W = 3.2 h; 4,096 Wh / 950 W = 4.3 h. WFCO's bulk stage can last 4 h.
- Loss inside the converter at full load: WF-8955 55 A x 14.4 V = 792 W out of 950 W in, about 17% lost. PD 60 A model 60 x 13.6 = 816 W of 1,000 W, about 18% lost. The station's own inverter loss comes on top.
- Converter plus air conditioner: 950 W + 1,650 W (Coleman Mach 15, section 4) = 2,600 W. That is over a 2,400 W station, inside a 3,000 W TT-30 (F3800 Plus) and inside a 3,600 W one.
- Practical order: charge the trailer battery before the trip, plug in the station, switch the converter breaker off, and switch it back on when the 12 V battery is low and the air conditioner is off.

### Gaps
- Rated input is a nameplate figure at full output. No named measurement of a converter's draw from a power station was found.
- On some trailers the converter breaker also feeds other outlets. Only a forum search summary said so; not verified.

## 4. Air-conditioner locked-rotor amps versus surge, and what soft-start makers state

### Takeaway
Rooftop units need 50 to 79 A for an instant at start against 10 to 13 A for the running compressor. Anker's F3800 Plus is the only station checked whose maker states an LRA limit (80 A). Soft-start makers claim cuts of up to 70 to 75%; owners report about 31 to 64%.

### Cited Findings
Angle C, LRA from Dometic's Brisk II Evolution unit data table — [Dometic installation manual, read as PDF text](https://media.dometic.com/externalassets/dometic-brisk-ii-evolution-13-5k-btu_9105304463_71286.pdf):

| Unit | Compressor running amps | Locked-rotor amps | Dometic minimum generator, one unit |
|---|---|---|---|
| 57912.531, 11,000 BTU | 8.0 | 53 | 2.5 kW |
| 57915.xxx, 13,500 BTU | 11.3 to 12.1 | 58 to 62 | 3.5 kW |
| 59516.xxx, 15,000 BTU | 11.5 to 13.3 | 50 to 62 | 3.5 kW |
| 520315.50x, 13,500 BTU | 10.3 | 62 | 3.5 kW |
| 520316.50x, 15,000 BTU | 13.2 | 79 | 3.5 kW |

- The fan adds 2.0 to 3.5 A running. Dometic calls its generator sizes "GENERAL guidelines" — [same manual](https://media.dometic.com/externalassets/dometic-brisk-ii-evolution-13-5k-btu_9105304463_71286.pdf)
- Coleman-Mach 15 (48204): 63.0 locked-rotor amps, 15.3 full-load amps, 1,650 W running at the 95°F outdoor test and 1,900 W at 115°F, with a start kit already fitted — [Coleman product sheet, read as PDF text](https://images.camperid.com/coleman/items/pdf/mach-15-product-information.pdf)
- Anker SOLIX F3800 Plus: "The LRA (Locked Rotor Amps) of Anker SOLIX F3800 Plus is 80A. You will need a soft starter if your air conditioner requires higher LRA to start." The line sits in the manual's 240 V AC port section — [Anker manual, read as PDF text](https://signaturesolar.com/content/Anker/Anker%20f3800%20Plus%20Manual.pdf)
- BLUETTI Elite 300: devices with motors or compressors "may consume 2–4 times their rated power during startup, which could easily overload the Elite 300" — [BLUETTI manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf)
- Variable-speed exception: Furrion Chill Cube FR49TD, "startup draw is under 5 amps", 1,330 W and about 11.6 A cooling (Heather A, 04/2026; retailer answer, not a Furrion document) — [etrailer](https://www.etrailer.com/question-849679.html)

Soft starters:
- Micro-Air EasyStart Breeze: reduces start current "up to 75%", with the note that it "varies by unit size and condition" — [Micro-Air, page reader](https://www.microair.net/pages/easy-start-off-grid)
- Customer figures on that page are lower: 34–36 A to about 13.5 A on a 9.5k BTU unit (roughly 60%), and 18.3 to 12.7 A on a 15k BTU unit (31%) — [same page](https://www.microair.net/pages/easy-start-off-grid)
- SoftStartRV: "Reduces power needed for A/C startup by up to 70%!" and "Start one A/C on a 15-amp house circuit" — [SSRV3T3 sell sheet, read as PDF text](https://signaturesolar.com/content/documents/Soft%20Start%20USA/Soft%20Start%20RV/Sell%20Sheet%20_%20B2B%20_%20SSRV3T3%20_%20062023.pdf)
- SoftStartRV needs 3 minutes between restarts and carries 18 A continuous — [same sheet](https://signaturesolar.com/content/documents/Soft%20Start%20USA/Soft%20Start%20RV/Sell%20Sheet%20_%20B2B%20_%20SSRV3T3%20_%20062023.pdf)
- Owner measurements: ktmrfs, with a current probe, saw a Coleman Mach 13.5K fall from 45 A to under 20 A over five starts; otrfun reports 55–65 A down to 20–25 A on a typical 13.5K unit — [Good Sam forum, Aug 14, 2021](https://community.goodsam.com/discussions/technicalissues/new-coleman-soft-start-option-vs-microair/3489355/replies/3489366)
- Mike Sokol logged a Penguin II 15K with a high-rate data logger: with SoftStartRV it draws "less than half that current for twice as long" — [RVtravel, July 3, 2020](https://www.rvtravel.com/rv-electricity-softstartrv-hrdl-testing/)

### Inferences
- On amps alone, every unit in the table is at or under the F3800 Plus's 80 A, the 79 A Dometic 520316 by only 1 A. Two cautions: Anker prints the 80 A in its 240 V section, and the TT-30 outlet is rated 25 A continuous. Ask Anker whether 80 A applies at the TT-30.
- Soft-started 63 A unit: 70% cut 63 x 0.30 = 19 A; 50% cut 63 x 0.50 = 32 A. The first is inside a 20 A outlet; the second relies on surge.
- A soft starter does not change running watts. At 1,650 W a 2,048 Wh battery lasts at most 2,048 / 1,650 = 1.2 h before inverter loss.
- Dometic's 3.5 kW minimum generator for a 13,500 BTU unit is above the 2,400 W of the C2000 Gen 2 and Elite 300. Without a soft starter, those two are not air-conditioner stations by Dometic's guideline.

### Gaps
- No LRA rating found from EcoFlow, BLUETTI or Jackery for a portable station.
- SoftStartRV's and Micro-Air's percentages are maker claims. No lab test with before-and-after amps in the text was found.

## 5. Charging while towing: alternator and 7-pin limits

### Takeaway
The trailer plug's 12 V pin cannot feed a fast alternator charger. EcoFlow's 800 W unit draws up to 76 A, while one common 7-way connector is rated at 30 A. The station has to be wired to the vehicle or the trailer battery by its own cable.

### Cited Findings
Angles C and D:
- EcoFlow 800 W Alternator Charger: 11 to 31 V input at up to 76 A, 125 A fuse, 6 AWG input cable 5 m long, 1 m output cable whose "length cannot be extended" — [EcoFlow US manual, page reader](https://manuals.ecoflow.com/us/product/alternator-charger-800w?lang=en_US)
- The same manual allows an RV house battery (12 or 24 V nominal) as the input source, and gives no trailer or 7-pin instructions and no minimum alternator size — [same manual](https://manuals.ecoflow.com/us/product/alternator-charger-800w?lang=en_US)
- The Pollak 7-way connector "is rated for 30 amps and 12 volts" (Victoria B., 11/8/2021). The owner on that page saw the plug soften at an estimated 30–35 A — [etrailer](https://www.etrailer.com/question-575287.html)
- The 7-way's 12 V circuit is "protected by a 30 or 40A fuse" (Mike L, 10/27/2021) — [etrailer](https://www.etrailer.com/question-575492.html)
- The 7-way 12 V circuit gives a maintenance charge but "not enough to re-charge a depleted" battery (Adam R, 2017) — [etrailer](https://www.etrailer.com/question-221197.html)
- 12 V socket charging is slow: DELTA 3 Ultra takes 12 V at 8 A max, with the engine running — [EcoFlow manual, page reader](https://manuals.ecoflow.com/ca/product/delta-3-ultra?lang=en_US)

### Inferences
- 76 A against a 30 A connector is about 2.5 times over. At 30 A x 12 V the plug tops out near 360 W, and in practice less.
- Car-socket rate: 12 V x 8 A = 96 W, so 3,072 Wh / 96 W = 32 h of driving.
- With a 5 m input cable and a fixed 1 m output cable, the station normally rides in the tow vehicle, not the trailer.

### Gaps
- No vehicle maker's figure for the 7-pin charge circuit was opened. The connector and fuse figures are retailer answers.
- BLUETTI Charger 1/2 and Anker alternator charger manuals were not read.

## 6. What the cited rival pages do not state

### Takeaway
powersized.com is the strongest rival: it already covers the converter breaker, the EMS open-ground risk and the bonding-plug caution. No page read gives Anker's floating-ground instruction, Progressive's inverter ban, LRA in amps, a maker's converter input watts, or 7-pin limits.

### Cited Findings
| Rival page (date shown) | Converter breaker | Floating neutral / EMS | Bonding plug | LRA in amps | 7-pin |
|---|---|---|---|---|---|
| [powersized.com](https://powersized.com/best/rv/) (prices checked 2026-12-30) | Yes; own estimate of 790 W delivered, no maker input figure | EMS may read an open ground; no station or EMS maker named | Only if both makers approve | No | No |
| [quiettechreport.com](https://quiettechreport.com/best-portable-power-stations-rv-air-conditioners/) (updated 2026-11-29) | Load mentioned, breaker not | Yes, general; no maker quoted | "Do not improvise bonding" | No | No |
| [solutionenergy.com](https://solutionenergy.com/portable-power/rv/) (updated 2026-12-02) | Converter drain mentioned, breaker not | No | Jackery grounding adapter only | No | No |
| [wattcrate.com](https://wattcrate.com/best-portable-power-station-for-30-amp-rv) (2026-08-24) | No | No | Warns against improvised bonding | No | No |
| [thepowerstationguide.com](https://thepowerstationguide.com/blog/best-portable-power-stations-rv-full-time) (2026-09-21) | No | No | No | No | No |
| [emergencyenergy.co](https://emergencyenergy.co/articles/rv-power-station/) (2026-09-20) | No | No | No | No | No |
| [batrv.com](https://batrv.com/articles/portable-power-station-rv) (September 2026) | No | No | No | No | No |
| [powerlabpro.com](https://powerlabpro.com/buying-guides/best-portable-power-station-for-rv/) (2026-06-25) | No | No | No | No | No |
| [wattsift.com](https://wattsift.com/power-stations/best/rv/) (no date) | No | No | No | No | No |
| [techradar.com](https://www.techradar.com/best/portable-power-stations) (2026-12-02; text was cut short) | No | No | No | No | No |

- TT-30 shape versus real amps is already covered: thepowerstationguide.com says the C2000 Gen 2 port "is not 30A service", and solutionenergy.com gives its 20 A limit. It cannot be the page's new fact — [thepowerstationguide.com](https://thepowerstationguide.com/blog/best-portable-power-stations-rv-full-time), [solutionenergy.com](https://solutionenergy.com/portable-power/rv/)

### Inferences
- Strongest new block: a "will it power the trailer?" table with TT-30 amps, the maker's neutral statement, and the EMS maker's rule.
- Second: the air conditioner's LRA beside the one station limit stated in LRA.

### Gaps
- powerstationscout.site (certificate error), gearlab.space (host not found) and wattsift's Canadian page were not read.
- The "No" cells come from a page reader asked for these exact topics, not from a manual read of each page.

## Unsourced (looked for, not found or refused)
- Refused and not retried: Micro-Air's bonding-plug product page (429), shopsolarkits' EcoFlow grounding adapter page (429), airforums' Jackery 3000 open-ground thread (403), forestriverforums' converter post (403), the manuals.plus web pages for the Progressive EMS and the EcoFlow charger (403), and rv-pro's EasyStart article (403).
- No answer: the diysolarforum threads on EcoFlow bonding (timed out), and etrailer's Anker F2600 soft-start answer (connection reset).
- No EcoFlow, BLUETTI or Jackery statement on whether the output neutral floats.
- No Progressive or Hughes statement that names portable power stations with an AC inverter.
