# Solar generator for a well pump: named measurements (angle E) and the whole category, priced (angle F)

All pages were read on 2026-12-30 unless a line says otherwise. "Our table" means the "we link" table in the brief (dates given per row). "Our record" means `src/products.py` in this worktree, whose store reads are dated 2026-12-28. Prices are USD, US market.

Amps at 240 V are my arithmetic (watts ÷ 240) wherever marked "=".

## Named well-pump start tests on these stations, with the measured inrush (angle E)

### Takeaway
**The best find is an owner's test, not a lab's.** An Anker SOLIX S5000 owner recorded 28.5 A at startup on a 1/2 HP, 240 V submersible. The station (rated 8,000 W peak) shut down on that start whenever more than about 200–300 W was already running. No lab or magazine test with a measured pump inrush on a power station was found. The Solar Lab's overload tests are the nearest named measurements, and they show several stations giving out below their advertised surge.

### Cited Findings

**1. Anker SOLIX S5000 + 1/2 HP submersible: owner "Kevin", two public comments (2026-12-03 and 2026-12-07)**

| Item | Comment of 2026-12-03 (S5000 review page) | Comment of 2026-12-07 (well-pump guide page) |
|---|---|---|
| Pump | 1/2 HP submersible, about 130 ft deep | 1/2 HP, 120 ft deep |
| Circuit | 20 A, 240 V breaker | 20 A two-pole breaker, does not trip |
| Startup current | Not yet read; planned to measure at the panel | Maximum 28.5 A; the commenter works it out as about 6.5 kW at 230 V |
| Result | Trips offline at pump start unless output is already under 400 W; needs a reset; several tests, same result | Shuts down at pump start if more than 200–300 W is already on; several tests |
| Commenter's conclusion | Doubts it can handle even 1 HP | Unit gave out under 7 kW; doubts 3/4 HP |

- Source for 12-03: [BackupPowerHub, Anker SOLIX S5000 review](https://backuppowerhub.com/?p=9229). Source for 12-07: [BackupPowerHub, Best power stations for well pump backup](https://backuppowerhub.com/best-power-stations-for-well-pump-backup/).
- Key sentence (12-07): "If I have any more than 200W-300W already on the S5000, it will shut down when the well pump kicks on." — [BackupPowerHub](https://backuppowerhub.com/best-power-stations-for-well-pump-backup/)
- The site's editors replied on 2026-12-07 that startup draw depends more on pump design than on horsepower, and suggested asking Anker about firmware or a soft starter. — [BackupPowerHub S5000 review](https://backuppowerhub.com/?p=9229)
- What the S5000 is sold as: 4,500 W continuous, 8,000 W peak, L14-30R; Anker lists a 2 HP well pump among its 240 V examples. — [BackupPowerHub S5000 review](https://backuppowerhub.com/?p=9229) (Anker's own page was not opened, per the wave's rules)
- The instrument, meter mode and wire count (2-wire or 3-wire) are not stated in either comment.

**2. Other claimed starts on a power station (named author, weak evidence)**

| Station | Pump | Surge figure given | Result | Who, date | Why it is weak |
|---|---|---|---|---|---|
| EcoFlow DELTA Pro 3 | 1 HP submersible, 240 V, model not named | "2800W surge" | Passed, no soft starter | [Robb Sutton](https://robbsutton.com/ecoflow-delta-pro-3-review/amp/), 2026-02-12 | No instrument or method. 2,800 W = 11.7 A, close to a 1 HP motor's 10.4 A maximum running current and far under Franklin's 41.8–48.7 A locked-rotor figures |
| BLUETTI Apex 300 + B300K | 1/2 HP deep well, 240 V | 4,500 W (= 18.8 A) | Started, ran "over 3.5 hours" | [BatterySkills, Bernard Ryan](https://batteryskills.com/bluetti-apex-300-b300k-solar-kit-review/), 2025-10-02 | Instrument not named. 1,500 W × 3.5 h = 5,250 Wh, 95% of the 5,529.6 Wh rating; StorageReview measured 89% from an Apex 300 stack |
| EcoFlow DELTA Pro Ultra | 1/3 HP | 1,800 W, started with a 1,200 W fridge compressor; station peaked at 4,100 W | Started | [BatterySkills, Bernard Ryan](https://batteryskills.com/ecoflow-delta-pro-ultra-90kwh-review/), page shows 2025-10-03 and 2026-12-12 | Pump voltage and instrument not given |
| Anker SOLIX E10 (whole-home system) | Reviewer's own well pump, HP not stated | None | Ran on battery with other heavy loads: "Everything just kept running." | [Digital Trends, Dan Gaul](https://www.digitaltrends.com/home/anker-solix-e10-review/), 2026-04-02 | No pump size or start current |
| ECO-WORTHY Home Power Station (20.48 kWh, 10 kW) | 1.5 HP | 10,800 W peak "motor startup", not tied to the pump | Ran the pump in a 37 h outage | [ExploreAndRenovate](https://exploreandrenovate.com/ecoworthy-home-power-station-review/), no author or date | Anonymous; not a portable unit |

- StorageReview's Apex 300 measurements: 2.39 kWh delivered from one unit (86%), 7.38 kWh from the unit plus two B300K (89%). No motor start or 240 V overload test. Kevin OBrien, 2026-11-09. — [StorageReview](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- Spark Powered relays two DIY Solar Forum threads: a 110 V, 1/2 HP pump shut off an original DELTA Pro "only at start up" (2023), and a member ran a well on two DELTA Pros joined for 240 V (2022; pump size not given). Another member measured a start at 4 times running amps. — [Spark Powered](https://sparkpowered.com/home-backup/well-pump) (second-hand; the forum refused us)

**3. Measured overload limits of the stations: The Solar Lab (the page's best lab-style comparison)**

The Solar Lab prints no test dates (footer "© 2026"), names no instruments, and mostly does not say whether the load was on 120 V or 240 V.

| Station | Advertised surge | What The Solar Lab got | At 240 V |
|---|---|---|---|
| Jackery Explorer 5000 Plus | 14,400 W (= 60 A) | Ran 8,000 W and 9,500 W for 20–30 s; "struggled to start a 10,000W surge air conditioner" (whether it finally started is not said) | 9,500 W = 39.6 A |
| EcoFlow DELTA Pro Ultra | 10,800 W (= 45 A) | About 9,200 W for about 10 s, brief peak 9,300 W, then shut down | 9,200 W = 38.3 A |
| Anker SOLIX F3800 | 9,000 W (= 37.5 A) | 8,000 W for 2–3 s; 7,200 W for about 10 s; started a 3,000 W air compressor with display lights flickering | 8,000 W = 33.3 A |
| Jackery HomePower 3600 Pro Max | 8,000 W (= 33.3 A) | Topped out around 7,000 W before shutting down | 7,000 W = 29.2 A |
| EcoFlow DELTA Pro 3 | 8,000 W (= 33.3 A) | 5,100 W for nearly 1 minute; shut down as loads neared 6,000 W | 5,100 W = 21.3 A |
| PECRON F5000LFP | None advertised | "performed solidly during start up surges" on 240 V; no watts given | – |
| Anker SOLIX S5000 | 8,000 W (= 33.3 A) | Starts high-LRA appliances "smoothly"; no watts given. Contradicted by the owner in item 1 | – |

- Sources: [Explorer 5000 Plus](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review), [DELTA Pro Ultra](https://www.thesolarlab.com/review/testing-the-ecoflow-delta-pro-ultra), [F3800](https://www.thesolarlab.com/review/testing-the-anker-f3800), [HomePower 3600 Pro Max](https://www.thesolarlab.com/review/jackery-homepower-3600-pro-max), [DELTA Pro 3](https://www.thesolarlab.com/review/ecoflow-delta-pro-3-review), [F5000LFP](https://www.thesolarlab.com/review/pecron-f5000lfp), [S5000](https://www.thesolarlab.com/review/anker-solix-s5000).
- The DELTA Pro Ultra's 10.8 kW surge is given for 10 s. — [The Home Battery Report](https://homebatteryreport.com/guides/well-pump-battery-backup)
- The HomePower 3600 Pro Max splits its 4,000 W into roughly 2,000 W per leg, so one leg can trip alone. — [The Solar Lab](https://www.thesolarlab.com/review/jackery-homepower-3600-pro-max)
- Second named reviewer on the DELTA Pro 3: Tony Bradley (TechSpective, 2025-07-21) found it "struggled to handle the inrush current required to start the compressor" of central AC, and got it working after fitting a soft starter to the AC. — [TechSpective](https://techspective.net/2025/07/21/review-ecoflow-delta-pro-3-portable-power-station/)
- pv magazine's S5000 review did not test 240 V: "I didn't test the 240 V output." Andrew Riha, 2026-10-28. — [pv magazine USA](https://pv-magazine-usa.com/2026/10/28/anker-solix-s5000-deep-dive-review-5-kwh-on-wheels-tested-through-a-real-power-outage/)

**4. Idle draw while waiting for the pump (measured, same lab unless noted)**
- S5000: 8.8 W with 120 V on, 13.7 W with 240 V on. These equal Anker's ratings, so they may be quoted rather than measured. — [The Solar Lab](https://www.thesolarlab.com/review/anker-solix-s5000). pv magazine measured about 10 W with 120 V on. — [pv magazine USA](https://pv-magazine-usa.com/2026/10/28/anker-solix-s5000-deep-dive-review-5-kwh-on-wheels-tested-through-a-real-power-outage/)
- HomePower 3600 Pro Max: about 30 W. — [The Solar Lab](https://www.thesolarlab.com/review/jackery-homepower-3600-pro-max)
- PECRON F5000LFP: about 52 W. — [The Solar Lab](https://www.thesolarlab.com/review/pecron-f5000lfp)
- Explorer 5000 Plus: about 58 W; the same page quotes 80 W for the F3800. — [The Solar Lab](https://www.thesolarlab.com/review/jackery-explorer-5000-plus-review)
- OUPES Guardian 6000: about 75 W. — [The Solar Lab](https://www.thesolarlab.com/review/oupes-guardian-6000)

**5. Pump start current: measured vs. the motor maker's figure**
- Franklin 230 V locked-rotor amps, 2-wire / 3-wire: 1/2 HP 32.2 / 23; 3/4 HP 40.7 / 34.2; 1 HP 48.7 / 41.8; 1.5 HP 66.2 / 51.4. — [UTrendCo's table from the Franklin AIM manual](https://utrendco.com/blog/can-portable-power-station-run-well-pump); same values for 1/2 to 1 HP at [WattFort](https://wattfort.com/guides/battery-backup-for-well-pump/). The manual itself did not load for me; the compatibility researcher should hold the primary citation.
- Measured, 1/2 HP: 28.5 A (Kevin, above). That sits between Franklin's 3-wire 23 A and 2-wire 32.2 A.
- Measured, 3/4 HP, 240 V: about 18 A peak for about 0.2 s. Instrument and tester not stated; page updated 2021-10-20. — [NoOutage.com](https://www.nooutage.com/start.htm)

### Inferences
- **For the page's "one or two" answer:** one 240 V station is enough in voltage terms, but surge decides. On the one start with a published current reading, a station rated 8,000 W (33.3 A) had almost no room left at 28.5 A. Arithmetic: 28.5 A × 240 V = 6,840 W, plus 300 W of other load = 7,140 W, 89% of the 8,000 W peak rating.
- **Our current page overstates the S5000.** It says the S5000 "clears" a 1/2 HP 2-wire motor (32.2 A) at 1.04×. An owner saw it shut down at 28.5 A with a small load running. The cell should carry that report. Our S5000 record's caveat "no independent test reports yet" is also out of date.
- **The DELTA Pro 3's 1.04× for 1/2 HP is doubtful too.** The Solar Lab saw it shut down near 6,000 W (= 25 A) under sustained overload. A sub-second motor start can go higher than a sustained load, so this is a warning, not proof of failure.
- The Solar Lab's figures are seconds-long overloads. A motor start lasts a fraction of a second. They rank the stations; they do not certify a pump start.
- Robb Sutton's and BatterySkills' passes should not be used as proof that a station starts a given pump size.

### Gaps
- No lab or magazine test with a measured inrush on a named pump and a named station was found, after searches on each main model, "inrush", "locked rotor", "clamp meter" and "soft start".
- No independent overload or motor-start test was found for the F3800 Plus (the 80 A locked-rotor figure is Anker's own), Apex 300 at 240 V, TITAN 5000 / 5000 Plus, Nature's Generator L6000, OSCAL PowerMax 6000, or any two-unit 240 V setup.
- Refused or failed, not retried in any disguise: AR15.com inrush thread, one DIY Solar Forum thread, TractorByNet, Garage Journal, Mike Holt, Android Authority, Gear Diary (403 or 402); forum.solar-electric.com (429, then 403); BLUETTI's old community threads (redirect to the forum home page). OutdoorGearLab, Best Buy, Bob Vila and two other DIY Solar Forum threads did not answer.
- Seen only in search snippets, so **not usable**: 56.5–58.4 A on a 1 HP pump with a Fluke 376FC (AR15.com); 35.4 A surge / 9 A running (BLUETTI community); 9,300 W at 240 V for under 5 s on the Explorer 5000 Plus, credited to HOBOTECH (EcoFlow blog).

## Every model ChatGPT, its cards, the rival pages and our table name, each with price, stock and why it loses (angle F)

### Takeaway
**On the 12-28 to 12-30 reads, the Nature's Generator L6000 ($2,280 with our code) is the only 240 V portable we link that ships now at 6,000 W, but no surge rating or independent pump test was found for it.** ChatGPT's picks are mostly unavailable: DELTA Pro 3 and Apex 300 are sold out, and the Explorer 5000 Plus is on pre-order to Jan 8.

### Cited Findings

**ChatGPT's own picks and cards (two chats, 2026-11-15, in the brief):** Anker SOLIX F3800, EcoFlow DELTA Pro 3, BLUETTI Apex 300, Jackery Explorer 5000 Plus.

**A. One unit gives 240 V**

| Model | 240 V output / surge | Price and stock | The one reason it loses |
|---|---|---|---|
| Nature's Generator L6000 | 6,000 W, 3,840 Wh; two units combine for 12,000 W | $2,399.99, $2,280 with DEALECTRIC5; ships now (our table and record, 2026-12-28) | No surge or locked-rotor rating found, and no independent pump test |
| Nature's Generator Powerhouse Gen 2 | 7,200 W, 4,800 Wh | $2,999.99; ships now (2026-12-28) | 434 lb with AGM lead-acid batteries (our record): not portable |
| Anker SOLIX S5000 | 4,500 W / 8,000 W, 5,024 Wh | $2,999.99; pre-order, ships Apr 13, 2027 (2026-12-30) | An owner's unit shut down starting a 1/2 HP pump with 200–300 W already on |
| Jackery Explorer 5000 Plus | 7,200 W / 14,400 W, 5,040 Wh | $3,499; pre-order, ships by Jan 8 (our current page, Jackery US, 2026-12-29) | About 58 W idle, and it struggled with a 10,000 W-surge AC (The Solar Lab) |
| Anker SOLIX F3800 Plus | 6,000 W, 80 A locked-rotor rating (Anker's guide), 3,840 Wh | $2,999.99; sold out (2026-12-28) | Cannot be bought; no 240 V while charging from 120 V |
| Anker SOLIX F3800 | 6,000 W / 9,000 W, 3,840 Wh | $2,299.99 on third-party pages dated [2026-10-18](https://homepowerfacts.com/can-it-run/well-pump/) and [2026-10-14](https://offsprig.com/power-station-well-pump/); no current read | Held 8,000 W for only 2–3 s (The Solar Lab); 240 V off while charging from 120 V ([Offsprig](https://offsprig.com/power-station-well-pump/)) |
| EcoFlow DELTA Pro 3 | 4,000 W / 8,000 W, 4,096 Wh | $2,799; sold out (2026-12-28) | Shut down near 6,000 W in The Solar Lab's overload test |
| BLUETTI Apex 300 | 3,840 W; 7,680 W is a resistive-load mode; 2,764.8 Wh | $1,699; sold out (2026-12-28) | No motor-start rating: 3,840 W = 16 A |
| EcoFlow TITAN 5000 | 7,200 W ([Powerstation-Ranked](https://powerstation-ranked.com/articles/portable-power-stations-for-sump-pumps-and-well-pumps-surge-/)), 5,017.6 Wh | $3,199; pre-order, late January 2027 (2026-12-28) | Surge not stated on the page read |
| EcoFlow TITAN 5000 Plus | 7,200 W, 5,017.6 Wh | $3,699; pre-order, mid-February 2027 (2026-12-28) | Dearer than the TITAN 5000 for the same battery-only output |
| EcoFlow DELTA Pro Ultra | 7,200 W / 10,800 W, 6,144 Wh | $4,399; sold out (2026-12-28) | Price, and it gave out at about 9,300 W (The Solar Lab) |
| EcoFlow DELTA Pro Ultra X (2 batteries) | 12,000 W, 12,288 Wh; surge not published ([Enough Watts](https://enoughwatts.com/guides/can-a-power-station-run-a-well-pump)) | $8,199; pre-order, mid-January 2027 (2026-12-28) | More than three times the L6000's price |
| Anker SOLIX E10 (1 module, 2 batteries) | 7,680 W rated, 10,000 W turbo, 12.288 kWh | $6,499; pre-order, mid-January 2027 (2026-12-30) | Installed home system, not a portable |
| OSCAL PowerMax 6000 | 6,000 W; surge 9,000 W in the spec table, 7,200 W in the store title; 3,600 Wh | $1,799.99; sold out (2026-12-28) | Maker gives two different surge figures; 240 V outlet type not named |
| Jackery HomePower 3600 Pro Max | 4,000 W / 8,000 W, 3,584 Wh | $2,099; sold out at Jackery US ([BackupPowerHub](https://backuppowerhub.com/best-power-stations-for-well-pump-backup/), updated 2026-12-17) | Tripped around 7,000 W; about 2,000 W per leg (The Solar Lab) |
| PECRON F5000LFP | 7,200 W, 5,120 Wh | $2,399; pre-order "Ships Early-Mid Jan", marked unavailable ([PECRON US](https://www.pecron.com/products/pecron-f5000lfp-portable-power-station), 2026-12-30) | PECRON publishes no surge rating; about 52 W idle |
| OUPES Guardian 6000 V2 | 6,000 W / 9,000 W, 4,608 Wh | $2,699, $1,899 with an automatic discount seen 2026-12-18; pre-order, Feb 20, 2027 (our record, 2026-12-28) | February ship date; about 75 W idle on the Guardian 6000 (The Solar Lab) |
| ABOK Ark7200 Plus | 7,200 W / 10,800 W peak, 9,792 Wh ([Powerstation-Ranked](https://powerstation-ranked.com/articles/portable-power-stations-for-sump-pumps-and-well-pumps-surge-/)) | No price sourced (see Gaps) | No independent test found |

**B. Two units needed for 240 V**

| Setup | 240 V output | Price and stock | The one reason it loses |
|---|---|---|---|
| 2× Growatt HELIOS 3600 + Double Voltage Hub | 7,200 W, 7,372.8 Wh | $2,899; sold out (our record, 2026-12-28) | Two stations of about 99 lb each, and unavailable. One HELIOS alone gives 2,200 W at 240 V (our table), = 9.2 A |
| 2× PECRON E3800LFP + 240V Connect Box | 8,400 W, 7,680 Wh | 2 × $1,399 + $99 = $2,897; stations ship mid-January, box marked unavailable ([station](https://www.pecron.com/products/pecron-e3800lfp-portable-power-station-4200w-3840wh), [box](https://www.pecron.com/products/pecron-240v-connect-box-for-e3600lfp), 2026-12-30) | The box that makes 240 V cannot be ordered |
| 2× PECRON E3600LFP + the same box | 7,200 W; 7,000 W surge per unit | 2 × $999 + $99 = $2,097; station and box marked unavailable ([PECRON US](https://www.pecron.com/products/pecron-e3600lfp-portable-power-station-3600w-3072wh), 2026-12-30) | Unavailable |
| 2× Mango Power E + mSocket Pro | 6,000 W, 7,066 Wh | $1,499 per station; sold out (our record, 2026-12-28). The kit was $2,599 and available on [2026-11-11](https://offgridpowerboom.com/can-a-power-station-run-a-well-pump/) | No surge figure on the kit page (Off Grid Power Boom) |
| 2× EcoFlow DELTA Pro + Double Voltage Hub | 7,200 W, 9,000 W hub peak for tens of milliseconds, 7,200 Wh | About $3,937 on 2026-10-14 ([Offsprig](https://offsprig.com/power-station-well-pump/)); station out of stock at Home Depot, last $1,805.22 (our record, 2026-12-28) | Costs more than one L6000 and is an older model |
| 2× Jackery HomePower 3600 Plus | 240 V only with two units connected | 2 × $1,899 = $3,798 before the connector; sold out (our record, 2026-12-28) | One HomePower 3600 Pro Max does 240 V alone |
| 2× BLUETTI AC300 + B300 + Fusion Box | 6,000 W, 6,144 Wh | About $3,727 on 2026-10-14 ([Offsprig](https://offsprig.com/power-station-well-pump/)) | 240 V surge not published (Offsprig) |
| 2× BLUETTI AC500 + B300S + Fusion Box | 7,200 W, 6,144 Wh | $4,699 kit on 2026-10-14 ([Offsprig](https://offsprig.com/power-station-well-pump/)) | 240 V surge not published (Offsprig) |

**C. Named by rivals or in our table, but 120 V only (they lose on voltage for a 240 V pump)**
- Anker SOLIX F3000 and Jackery HomePower 3000. — [BatteryGeneratorGuide](https://batterygeneratorguide.com/posts/can-a-power-station-run-a-well-pump/), [UTrendCo](https://utrendco.com/blog/can-portable-power-station-run-well-pump)
- Jackery Explorer 2000 v2, BLUETTI Apex 200, EcoFlow DELTA 3000 Gen4, BLUETTI Elite 200 V2. — [BackupPowerHub](https://backuppowerhub.com/best-power-stations-for-well-pump-backup/)
- EcoFlow DELTA 2 Max and Jackery Explorer 2000 Plus, given only as 120 V shallow-well examples. — [BuyerSheet](https://buyersheet.com/power-stations/guides/power-station-for-well-pump/)
- EcoFlow DELTA 3 Max Plus and ALLPOWERS R3500, listed for a 115 V, 3-wire 1/2 HP pump. — [Spark Powered](https://sparkpowered.com/home-backup/well-pump)
- From our table: Nature's Generator L3600 (120 V), EcoFlow TITAN 5000 Classic (4,000 W at 120 V).

**D. Soft starter as the third option**
- SoftStart Well Pump: maker claims up to 40% less inrush; the retailer page lists 240 V pumps from 1.0 to 3.5 HP. — [Signature Solar](https://signaturesolar.com/softstartusa-softstart-well-pump/)
- SoftStartUSA's own tech sheet says 115 V and 230 V submersibles from 0.5 to 3.5 HP, one pump per unit, inrush only, not running current. It gives calculations and engine-generator examples, and names no battery station. — [SoftStartUSA PDF](https://cdn.shopify.com/s/files/1/0401/7084/8411/files/SoftStart_Well_Pump_generator_capabilities_100825.pdf)
- The two pages disagree on whether a 1/2 HP, 240 V pump is covered.

### Inferences
- **One unit or two:** two units are needed only when each station is 120 V. A second unit bought for extra starting power makes sense only where the maker says outputs add, as with two L6000s (12,000 W).
- If Kevin's pump had a soft starter that delivered the claimed 40% cut, 28.5 A × 0.60 = 17.1 A. That is a maker's claim applied to an owner's reading, not a test.
- A shopper who needs water before mid-January has the L6000 as the realistic 240 V portable in our table. The page should say plainly that its start surge is unpublished and tell the shopper to ask the maker for a locked-rotor figure.

### Gaps
- No surge or locked-rotor rating for the L6000 was found in search. I did not open the maker's store or help pages (wave rule), so the maker may publish one there.
- ABOK: Newegg refused (403) and the store address I tried returned 404. No price is given.
- EcoFlow Double Voltage Hub: the retailer pages returned 429. Search snippets ran from $134.99 to $159 with conflicting stock, so no price is given. The hub figure inside Offsprig's total is $139.
- SoftStart Well Pump: the maker's page returned 429 and Signature Solar showed no price.
- No current price for the original Anker F3800. BLUETTI AC300 / AC500 kits have no price newer than 2026-10-14.

## What each rival page states, its date, and what it leaves out

### Takeaway
**None of the 13 rival pages I could read reports a pump start on a power station with a measured current.** Nine say outright that they did not test, or that no maker publishes such a test (Spark Powered, BatteryGeneratorGuide, WattFort, Off Grid Power Boom, Offsprig, Enough Watts, The Home Backup, UTrendCo, Powerstation-Ranked). The S5000 owner's 28.5 A shutdown and The Solar Lab's overload results appear on none of them.

### Cited Findings

| Page | Date | What it states | What it leaves out |
|---|---|---|---|
| [Spark Powered](https://sparkpowered.com/home-backup/well-pump) (cited) | Updated 2026-11-24, Geoff Baron | Franklin table in running and starting watts; F3800 Plus 80 A; relays forum reports; "I haven't tested any power station on a well pump myself" | Prices, S5000, Explorer 5000 Plus, L6000, measured overloads |
| [BuyerSheet](https://buyersheet.com/power-stations/guides/power-station-for-well-pump/) (cited) | Updated 2026-09-25; specs reviewed 2026-12-30 | Starting draw "2–3×" running; F3800, DELTA Pro 3, Apex 300 surge figures, including 7,680 W as Apex surge | Locked-rotor amps, prices, stock, tests, that 7,680 W is not a motor rating |
| [BatteryGeneratorGuide](https://batterygeneratorguide.com/posts/can-a-power-station-run-a-well-pump/) (cited) | 2026-11-12, "Sam" | 1/2 HP surge 2,100–3,200 W; "We have not tested any of these stations on a well pump" | Franklin locked-rotor data, which is more than double its 1/2 HP figure |
| [WattFort](https://wattfort.com/guides/battery-backup-for-well-pump/) (cited) | Published 2026-11-05, updated 2026-12-12 | Franklin locked-rotor table; F3800 Plus 80 A; soft-starter limits; not tested | Prices, stock, measured overloads |
| [Off Grid Power Boom](https://offgridpowerboom.com/can-a-power-station-run-a-well-pump/) (cited) | 2026-11-11, Robert DeWitt | Franklin tables; DELTA Pro 3's 33 A against 32.2 A; PECRON and Mango kit prices; "we haven't started a well pump on any of these stations" | Measured starts, S5000, L6000 |
| [Home Resilience Hub](https://homeresiliencehub.com/blog/off-grid-energy/120v-vs-240v-portable-power-stations-well-pumps/) (cited) | Published 2026-11-07, updated 2026-11-25 | 120 V vs 240 V; DELTA Pro 3 as a single 240 V unit | Any watts, amps, price or test |
| [Offsprig](https://offsprig.com/power-station-well-pump/) (cited) | Updated 2026-12-22, prices 2026-10-14, Paul Michael | Full sizing table; three two-unit setups with prices; did not bench-test | Measured starts; its prices are 11 weeks old |
| [Enough Watts](https://enoughwatts.com/guides/can-a-power-station-run-a-well-pump) (cited) | Updated 2026-12-30 | "No maker publishes a test of a power station starting a well pump"; 8 of 54 stations give 240 V alone, 2 need a second unit | Locked-rotor amps, prices, owner tests |
| [The Home Backup](https://thehomebackup.com/solar-generators/well-pump/) | Updated 2026-11-09, Julio Martinez | Two daisy-chained 120 V stations cannot run a 240 V pump; 1 HP 2-wire at 48.7 A | Any 240 V station, prices |
| [Held in Reserve](https://www.heldinreserve.com/power/running-a-well-pump-during-outage/) | Verified 2026-11-27 | Franklin generator minimums; do not pair a reduced-voltage starter with a minimum-sized generator | Any portable station model |
| [UTrendCo](https://utrendco.com/blog/can-portable-power-station-run-well-pump) | 2026-10-28 | Franklin table to 1.5 HP; F3800 Plus 80 A; EcoFlow's claim of a 1 HP water pump on the DELTA Pro 3; not tested | Prices, stock, two-unit setups |
| [Powerstation-Ranked](https://powerstation-ranked.com/articles/portable-power-stations-for-sump-pumps-and-well-pumps-surge-/) | Published 2026-12-11, updated 2026-12-26 | Explorer 5000 Plus, ABOK Ark7200 Plus, TITAN 5000; "These picks were not tested" | Locked-rotor amps, prices, two-unit setups |
| [Home Power Facts](https://homepowerfacts.com/can-it-run/well-pump/) | Verified 2026-10-18 | Says six 240 V stations, Apex 300 included, can start a 1/2 HP pump at 1,750 W | Locked-rotor data: 1,750 W = 7.3 A against Franklin's 23–32.2 A |

- Not read: Well Water Authority (connection failed twice) and Anker's two Canadian blog pages (Anker's own site, and not US).
- Two more pages outside the brief's list are worth knowing. [The Home Battery Report](https://homebatteryreport.com/guides/well-pump-battery-backup) (updated 2026-10-25) already matches Franklin motors to stations by watts and quotes the 80 A rating, which is close to our current page's table. [GeneratorChecker](https://generatorchecker.pages.dev/best-for/well-pump-1hp) uses the word "tested" but describes its method as spec-based analysis.

### Inferences
- The locked-rotor comparison on our current page is no longer unique: WattFort, UTrendCo, Off Grid Power Boom, Offsprig and The Home Battery Report all carry it. The owner's measured shutdown and the advertised-versus-measured surge table are the facts none of the rival pages read has.
- Our Apex 300 record cites a "generatorchecker.pages.dev well-pump test". That page is modelled from specs, so the word "test" should go.

### Gaps
- BackupPowerHub, which hosts the S5000 comments, is itself a competing guide. ChatGPT did not show it in either saved chat, but it could.

## Unsourced (looked for, left out)
- Kevin's meter, pump wire count and pump model.
- A named test of any two-unit setup starting a well pump, with pump size.
- An independent start test on the F3800 Plus that would check Anker's 80 A figure.
- A price for the ABOK Ark7200 Plus, the EcoFlow Double Voltage Hub and the SoftStart Well Pump.
- A published surge rating for the Nature's Generator L6000 and the PECRON F5000LFP.
