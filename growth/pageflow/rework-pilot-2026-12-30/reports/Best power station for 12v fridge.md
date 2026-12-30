# Switch off AC to reach three days

**On the evidence available, the best station for three days of a 12 V fridge is the Anker SOLIX C2000 Gen 2 ($999.99), but it ships around Feb 23, 2027. If you leave sooner, buy the EcoFlow DELTA 3 Max ($899, orderable today) and run the fridge only from its 12 V socket with AC switched off.** The C2000 Gen 2 has the best measured 12 V output of any 2 kWh station still sold: 1,875 Wh. That works out to a cautious 3.7 days with a 45 L fridge in 90°F heat. Nobody has published a 12 V test of the DELTA 3 Max, so its three days is a reasoned expectation, not a result. For a freezer, or a hard-worked fridge in heat, the answer is the 3 kWh BLUETTI Elite 300 ($1,299, ships early February), at 5.1 to 7.4 days in fridge mode. The deciding fact is that a 12 V fridge averages about 12.6 W, while many stations burn 13 to 27 W just keeping their AC inverter awake. On the EcoFlow DELTA 3 Max Plus, the same fridge lasts 3.8 days from the 12 V side and 2.4 days with the inverter on. No cited rival page the researchers could read gives that calculation. One page, BuyerDecision, refused access and must be checked before the new page claims to be first.

*Conventions.* Everything was read on 2026-12-30 unless another date is given. **[D]** marks a figure derived here by arithmetic, not timed. "Brief" and "our record" mean Dealectric's own store reads and cart tests on the dates shown. TTM is The Technology Man (UK units, method described). PSG is Power Station Geek (says it bench-tests, does not name its testers, and sometimes contradicts itself by 10 to 20 Wh, so it is the weaker source). TSL is The Solar Lab.

## The inverter can use more power than the fridge

Dometic rates the CFX5 45 at 1.05 Ah per hour at 12 V, in 90°F heat with 39°F inside ([Dometic](https://www.dometic.com/en/product/cfx5-45-electric-cooler-97000050755)). That is 1.05 × 12 × 24 = **302 Wh a day, or 12.6 W on average [D]**. A lab run by engineer Colin Dedman for 4X4 Australia measured five 43 to 46 L fridges at 9.1 to 15.7 W, empty and with the lid shut, at 3°C inside in a 32°C room ([4X4 Australia, 2026-12-07](https://www.4x4australia.com.au/gear/best-camping-fridges-in-australia)).

An awake inverter costs as much or more. TSL puts idle draw with the inverter on at 13.6 W for the [DELTA 2 Max](https://www.thesolarlab.com/review/ecoflow-delta-2-max-review), about 17 W for the [Jackery Explorer 2000 v2](https://www.thesolarlab.com/review/jackery-explorer-2000-v2-review), about 18 W for the [C2000 Gen 2](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2) and about 27 W for the [DELTA 3 Max](https://www.thesolarlab.com/review/ecoflow-delta-3-max). With only the 12 V side on, most stations tested used between nothing measurable and about 10 W.

One timed test backs this up. Mike Sokol ran the same fridge on a Jackery Explorer 1500 for **53 hours from the 12 V port (4% left) and 32 hours from the AC outlet** ([RVelectricity, 2023-01-13](https://rvelectricity.substack.com/p/danfoss-12-volt-dc-vs-120-volt-ac)). That is 1.66 times longer.

**What is new here, and what is not.** ChatGPT already tells shoppers to use the 12 V socket "to avoid inverter losses", with no number attached. Its estimator also ignores idle draw: it promised 87 hours for a 20 W fridge on 2,048 Wh. With the DELTA 3 Max Plus's measured 12 V delivery and idle, the same fridge gets 67 to 70 hours [D], which misses the three-day target (2,048 ÷ (20 ÷ 0.924 + 9.0) = 67; 2,048 ÷ (20 ÷ 0.894 + 6.8) = 70). The nearest rival is PSG's page on the retired [Anker F2000](https://powerstationgeek.com/product-review/anker-solix-f2000-review/). It states measured 12 V energy and idle for that one model, but gives no 12 V fridge runtime and recommends AC as the better path.

**Limits of the claim.** The gap depends on the station. It is large where the inverter is hungry (Elite 300, 7.4 against 3.9 days) and small where it is not (AC200L, 4.0 against 3.5). The Anker SOLIX S2000 is the exception to the rule: its inverter idles so low that three days on AC is realistic.

## Which station to buy depends on when you leave

| Shopper | Pick | Price and stock | Why | What they give up |
|---|---|---|---|---|
| Can wait until late February | **Anker SOLIX C2000 Gen 2** | $999.99, ships Feb 23, 2027 (brief, 12-29/30) | Best measured 12 V delivery in the class, 3.7 days cautious [D]; its socket timer looks for a plug, not a load | An eight-week wait; the 12 V test is PSG's alone |
| Leaves soon | **EcoFlow DELTA 3 Max** | $899 in EcoFlow's store feed today, no delay shown | $100 under the Jackery; 44.8 lb; 12.6 V socket; its manual describes auto-off for AC only | No 12 V measurement; about 2.0 days if AC is left on [D] |
| Leaves soon, and must carry it far or may need the AC adapter | **Jackery Explorer 2000 v2** | $999, "In stock" | 39.5 lb, and less waste on AC: 2.7 days [D] | No 12 V measurement; $100 more |
| Freezer, or heavy use in heat | **BLUETTI Elite 300** | $1,299, or $1,234.05 with code DEALECTRIC (cart-tested 12-29); ships early February | Two testers agree on 12 V delivery (2,866 and 2,826 Wh) | 58 lb and $400 more than the DELTA 3 Max |
| Can wait, and has the fridge's AC adapter | **Anker SOLIX S2000** | $749.99, ships Feb 23, 2027 (brief, 12-29/30) | Cheapest and lightest of these five (35.7 lb); 3.4 to 4.2 days with an adapter allowance [D] | No 12 V socket at all |

**Why the DELTA 3 Max is a fair bet without a test.** At TSL's 79% efficiency, which is an AC-side figure and the lowest here, it still makes three days if its 12 V idle stays under **12.5 W** [D]: (2,048 ÷ 3 − 302 ÷ 0.79) ÷ 24. All but one of the 2 kWh stations with a 12 V idle test came in under 10 W; the exception, the DJI Power 2000, ran through an add-on adapter. The Jackery's break-even is 13.4 W on GearLab's 84% [D]: (2,042 ÷ 3 − 302 ÷ 0.84) ÷ 24. The page should say "expected, not measured" for both.

**Why not a cheaper one.** The Dabbsson 2000L ($648), ALLPOWERS R2500 V2 ($699) and Growatt INFINITY 2000 PRO ($799) cost less. None has a 12 V test, and the researchers did not read their 12 V auto-off rules, so there is less to stand on than with the DELTA 3 Max.

**Size by mode, not by litres.** The five lab-tested fridges need 655 to 1,130 Wh over 72 hours at 3°C, but 1,649 to 2,527 Wh as freezers at -15°C [D, average watts × 72]. A 2 kWh station is a fridge plan, not a dependable freezer plan. The Elite 300 carries an average of about 35 W for three days [D], which covers four of the five as freezers and only just matches the fifth (35.1 W).

## Settings that decide whether the plan works

**Station: turn AC off, and stop the 12 V port from timing out.** A resting fridge draws very little; Notebookcheck saw "about one watt" between cycles ([BougeRV Rocky 40 review](https://www.notebookcheck.net/BougeRV-Rocky-40-Review-The-Portable-Fridge-Freezer-for-the-Road.1074057.0.html)). A low-load timer can read that as an empty port.

| Station | What the maker says about 12 V auto-off | Do this |
|---|---|---|
| Anker C2000 Gen 2 | Socket turns off "if no plug is detected for more than 5 hours"; can be disabled ([manual](https://cdn.shopify.com/s/files/1/0643/9128/2937/files/Anker_SOLIX_C2000_Gen_2_Manual.pdf)) | Leave the fridge plugged in |
| EcoFlow DELTA 3 Max | Manual describes a timeout for AC only ([manual](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US)) | Check the app for a 12 V timeout; if on AC, set the AC timeout to "never" |
| Jackery 2000 v2 | Energy Saving Mode on by default: all outputs off after 12 h at or below 2 W on the car port ([JE-2000D manual](https://manuals.plus/m/f16d0285cceadcd8da75327582af9e0a99f2e1e61351b6f17379469b7e39575e.pdf)) | Hold the AC and Main Power buttons until the icon goes out |
| BLUETTI Elite 200 V2 | DC-ECO **on by default**; manual says to disable ECO for refrigerators ([US manual](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf)) | Turn DC-ECO off before the trip |
| BLUETTI Elite 300 | DC-ECO **off by default**; 5 to 20 W threshold, 1 to 4 h timer ([US manual](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf)) | Confirm it is off |
| EcoFlow DELTA 2 Max | With 12 V on, it "will not shut off automatically" ([manual](https://cdn.shopify.com/s/files/1/0922/0059/9919/files/EcoFlow_DELTA_2_Max_User_Manual.pdf)) | Still check the app; see the disagreements below |

The BLUETTI risk is conditional. The port cuts only if the compressor rests for the whole timer, which is unlikely in heat and more likely on a cold night with a full, unopened fridge.

**Fridge: set battery protection to Low.** The fridge watches voltage at its own plug, stops below one level, and restarts only at a higher one.

| Fridge | Low: off / restart | Medium: off / restart | High: off / restart |
|---|---|---|---|
| Dometic CFX3 range ([manual, p.9](https://www.dometic.com/externalassets/dometic-cfx3-35_9600025324_97731.pdf)) | 10.1 / 11.4 V | 11.2 / 12.2 V | 11.8 / 12.6 V |
| ICECO VL45 ([manual, third-party host](https://www.manualslib.tech/guide/896879/iceco-vl45-manual.html)) | 9.6 / 10.9 V | 10.4 / 11.7 V | 11.1 / 12.4 V |
| BougeRV 30 and 23 Quart ([manual, p.9](https://cdn.shopify.com/s/files/1/2672/9544/files/A3001-02803-User-Manual.pdf)) | 9.6 / 10.9 V | 10.1 / 11.4 V | 11.3 / 12.5 V |

BougeRV ships its fridge on **High** and recommends Medium or Low for anything other than a car battery (same manual). Most stations print "12 V" for the socket, below the High restart level. Real sockets sit higher: Dedman's lab measured 12.8 V on an EcoFlow DELTA 2, 12.9 V on a Jackery Explorer 1000, 13.3 V on an Anker F2000 and 13.6 V on a BLUETTI Elite 100 V2, all Australian units ([4X4 Australia, 2026-09-21](https://www.4x4australia.com.au/gear/best-portable-power-stations)). High leaves as little as 0.2 V for cable loss on those readings (12.8 − 12.6) [D]; Low leaves 1.4 V (12.8 − 11.4) [D]. So the honest wording is "High is a risk worth removing", not "High will fail".

**Cable: plug in directly.** Dometic says not to use splitters, pigtails or extensions ([Dometic support](https://support.dometic.com/en/cfx3-coolers/My-CFX-says-ALERT-VOLTAGE-LOW-even-though-its-plugged-in-3edf)). A CFX3 45 is rated at up to 8.2 A ([Dometic](https://www.dometic.com/en/product/dometic-cfx3-45-9620009573)), so one fridge fits a 10 A socket and two do not.

## Full candidate table

Prices are the maker's US store today unless marked.

| Model | Price today | Stock or ship date | Rated Wh / weight | 12 V output | Measured 12 V energy | Idle, 12 V only | Idle, inverter on |
|---|---|---|---|---|---|---|---|
| **EcoFlow DELTA 3 Max** | [$899](https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh); $949 on Amazon (B0FQV6LMVX) | Available, no delay in the feed | 2,048 / 44.8 lb | [12.6 V, 10 A](https://manuals.ecoflow.com/us/product/delta-3-max?lang=en_US) | None published | None published | [27 W, TSL](https://www.thesolarlab.com/review/ecoflow-delta-3-max) |
| **Jackery Explorer 2000 v2** | [$999](https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station); $999 on Amazon (B0DFG2WDQH) | "In stock" | 2,042 / 39.5 lb ([38.9 measured](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/jackery-explorer-2000-v2)) | 12 V, 10 A | None published | None published | [17 W, TSL](https://www.thesolarlab.com/review/jackery-explorer-2000-v2-review) |
| **Anker SOLIX C2000 Gen 2** | $999.99 (brief, 12-30) | [5 to 13 weeks](https://www.ankersolix.com/products/c2000-gen2); Feb 23, 2027 (brief, 12-29) | 2,048 / 41.7 lb | 12 V, 10 A | [1,875 Wh, PSG](https://powerstationgeek.com/product-review/anker-solix-c2000-gen-2-review/) | "Nothing measurable" (PSG) | [18 W, TSL](https://www.thesolarlab.com/review/anker-solix-c2000-gen-2); 8.4 W, PSG |
| **BLUETTI Elite 300** | [$1,299](https://www.bluettipower.com/products/elite-300-portable-power-station) | Early February | 3,014 / 58 lb (our record) | 12 V, 30 A XT90 and a 10 A socket | [2,866 Wh, TTM](https://thetechnologyman.com/bluetti-elite-300-review-3kwh-capacity-but-there-are-compromises/); [2,826 Wh, PSG](https://powerstationgeek.com/product-review/bluetti-elite-300-review/) | Under 4 W (TTM); 4.8 W (PSG) | 19 W (TTM); 15 W (PSG) |
| **Anker SOLIX S2000** | [$749.99](https://www.ankersolix.com/products/s2000-portable-power-station) | 6 to 8 weeks per Anker's page; Feb 23, 2027 (brief, 12-29) | 2,010 / 35.7 lb | **None** | Not applicable | Not applicable | 1.6 to 8.4 W, five testers (see below) |
| BLUETTI Elite 200 V2 | [$949](https://www.bluettipower.com/products/elite-200-v2-portable-power-station); $901.55 with DEALECTRIC (cart 12-28) | Late January | 2,073.6 / 53.4 lb | 12 V, 10 A | None published | None published | [9.5 W, outputs not stated, TSL](https://www.thesolarlab.com/review/bluetti-elite-200-v2-review) |
| EcoFlow DELTA 3 Max **Plus** | $1,199 (our record, 12-28) | **Sold out** (our record, 12-28) | 2,048 / [48.7 lb](https://images.thdstatic.com/catalog/pdfImages/8c/8c6c1de9-c662-482a-9fdb-55e51223121c.pdf) | 12.6 V, 30 A total (socket 10 A) | [1,892 Wh, TTM](https://thetechnologyman.com/ecoflow-delta-3-max-plus-a-clear-no-nonsense-review/); [1,830 Wh, PSG](https://powerstationgeek.com/product-review/ecoflow-delta-3-max-plus-review/) | 9 W (TTM); 6.8 W (PSG) | 22 W (TTM); 18 W (PSG) |
| EcoFlow DELTA 2 Max | None at EcoFlow | Not in EcoFlow's store search; its Amazon listing opened the DELTA 3 Max (12-26) | 2,048 / about 23 kg | 12.6 V, 10 A | [1,510 Wh, TTM](https://thetechnologyman.com/dji-power-2000-review-if-apple-made-a-power-station-vs-ecoflow-delta-2-max/); [1,676 Wh, PSG](https://powerstationgeek.com/product-review/ecoflow-delta-2-max-review/) | 3.8 W (TTM, 3% in 16 h) | 13.6 W (TSL); 16 W (PSG); 26 W (TTM) |
| BLUETTI AC200L | [$899](https://www.bluettipower.com/products/ac200l-portable-power-station) | **Sold out** | 2,048 / [62.4 lb](https://www.bluettipower.com/pages/ac200l) | 12 V, 10 A, "regulated" | [1,697 Wh, PSG](https://powerstationgeek.com/product-review/bluetti-ac200l-review/) | 6.1 W | 10 W |
| Anker SOLIX F2000 | None | [Retired](https://stationarena.com/versus/ecoflow-delta-2-max-vs-anker-solix-f2000) | 2,048 / 67.2 lb | 12 V, 10 A | [1,572 Wh, TTM](https://thetechnologyman.com/anker-powerhouse-767-in-depth-review-2300w-ac-2048-wh-lfp-2200w-charging/); [1,738 Wh, PSG](https://powerstationgeek.com/product-review/anker-solix-f2000-review/) | 3.4 W (TTM); none detected (PSG) | 31 W (PSG) |
| AFERIY P280 | [$899](https://www.aferiy.com/products/aferiy-p280-portable-power-station-2800w-2048wh) | "[Pre-order]", no date read | 2,048 / not read | 12 V, 25 A XT60 and a 10 A socket | [1,864 Wh, TTM](https://thetechnologyman.com/aferiy-p280-review-good-value-but-theres-a-catch/) | Under 4 W | Not collected |
| Anker SOLIX C1000 Gen 2 | $579.99 (brief, 12-30) | [3 to 7 weeks](https://www.ankersolix.com/products/c1000-gen2); Feb 16, 2027 (brief) | 1,024 / 24.9 lb | 12 V, 10 A | [844 Wh, TTM](https://thetechnologyman.com/record-breaking-charge-speed-anker-solix-c1000-gen-2-power-station-review/) | Still 100% after 12 h | Not collected |
| BLUETTI Elite 200 mini | [$849](https://www.bluettipower.com/products/elite-200-mini-portable-power-station); $806.55 with DEALECTRIC (cart 12-28) | Jan 18, 2027 | 2,009.6 / 41.4 lb (our record) | 12 V, 30 A Anderson; car socket disputed | None published | None published | 15 W standby (BLUETTI, outputs not specified) |
| Growatt INFINITY 2000 PRO | [$799](https://us.growattstore.com/products/growatt-infinity-2000-pro-portable-power-station) | Available in the feed; ship date disputed | 2,048 / about 51 lb (our record) | Car port, 30 A Anderson (our record) | None published | None published | None published |
| ALLPOWERS R2500 V2 | [$699](https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh); $629.10 with DEALECTRIC10 (cart 12-29) | Available | 1,920 / 54 lb (our record) | 12 V, 10 A (our record) | None for the V2 | None for the V2 | None for the V2 |
| ALLWEI PPS2400 | [$879](https://www.allweipower.com/products/pps2400-portable-power-station-2048wh-2400w) | Available | 2,048 / not read | Not read | None published | None published | None published |
| Dabbsson 2000L | $648 on Amazon (B0DTTVWHBG) | Not read | 2,048 / 41 lb (our record) | 1 car port (our record) | None published | None published | None published |
| BLUETTI FridgePower | $999 (brief, 12-28) | Late March 2027 (brief) | 2,016 / 43 lb | [**No DC outputs**](https://thetechnologyman.com/bluetti-fridgepower-review-the-ultra-slim-2kwh-power-station/) | Not applicable | Not applicable | 12.1 W (TTM); [16.8 W (TSL)](https://www.thesolarlab.com/review/bluetti-fridgepower) |

Idle watts from TTM and PSG are mostly percent lost per hour times rated Wh [D]. TTM reads a whole-percent battery display, so one point over 16 hours is worth about 1.3 W. "None published" means the researchers found none; for Growatt and ALLWEI they did not search in depth.

Cycle life is not comparable at face value. The Elite 300 (6,000+), C2000 Gen 2 (4,000) and DELTA 2 Max (3,000) are all rated to 80% capacity ([StorageReview](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box), [Anker](https://www.ankersolix.com/products/c2000-gen2), [EcoFlow](https://manuals.ecoflow.com/us/product/delta-2-max-portable-power-station?lang=en_US)). Jackery rates its smaller Explorer 1000 v2 to 70% (our record). It should not decide a three-day trip.

## Derived runtimes, one line of arithmetic each

**Every figure in this section is calculated, not timed.** No source ran a 12 V fridge to empty on any of these stations. The formula is `days = rated Wh ÷ (fridge Wh per day ÷ delivery share + idle W × 24)`. The 302 Wh case is Dometic's 90°F rating. The 450 Wh case is Notebookcheck's upper figure for a BougeRV Rocky 40 in higher heat.

**Fridge in the 12 V port, inverter off**

| Station and tester | Arithmetic at 302 Wh/day | Days at 302 | Days at 450 | Highest fridge average for 3 days |
|---|---|---|---|---|
| Elite 300, TTM | 3,014 ÷ (302 ÷ 0.951 + 3.8 × 24) | **7.4** | 5.3 | 36 W |
| Elite 300, PSG | 3,014 ÷ (302 ÷ 0.938 + 4.8 × 24) | **6.9** | 5.1 | 35 W |
| AFERIY P280, TTM | 2,048 ÷ (302 ÷ 0.910 + 3.8 × 24) | **4.8** | 3.5 | 22 W |
| DELTA 2 Max, TTM | 2,048 ÷ (302 ÷ 0.737 + 3.8 × 24) | **4.1** | 2.9 | 18 W |
| DELTA 3 Max Plus, PSG | 2,048 ÷ (302 ÷ 0.894 + 6.8 × 24) | **4.1** | 3.1 | 19 W |
| AC200L, PSG | 2,048 ÷ (302 ÷ 0.829 + 6.1 × 24) | **4.0** | 2.97 | 18 W |
| DELTA 3 Max Plus, TTM | 2,048 ÷ (302 ÷ 0.924 + 9.0 × 24) | **3.8** | 2.9 | 18 W |
| **C2000 Gen 2, cautious** | 2,048 ÷ (302 ÷ 0.916 + 9 × 24) | **3.7** | 2.9 | 18 W |
| C1000 Gen 2, TTM, zero idle | 1,024 ÷ (302 ÷ 0.824) | 2.8 | 1.9 | 11.7 W |

The cautious C2000 Gen 2 row uses Anker's advertised 9 W idle because PSG's meter read nothing, which means below its resolution, not zero. With zero idle the result is 6.2 days; do not print that as an expected runtime. Anker claims "7 days" for a portable fridge ([Anker](https://www.ankersolix.com/products/c2000-gen2)). That requires fridge plus all losses under 293 Wh a day (2,048 ÷ 7), less than Dometic's fridge alone at 90°F.

BLUETTI's own formula puts the Elite 200 V2 at **2.9 days**: 2,073.6 × 0.90 × 0.85 ÷ (12.6 + 10) = 70 h ([US manual V1.2](https://s4.bluettipower.com/bluetti/purchasePageBiz/2024/11/Elite%C2%A0200%C2%A0V2%C2%A0User%20Manual%20US%20EN-1731395730059-2589.pdf)). It builds in inverter efficiency, so it is conservative for the 12 V port.

**Same 302 Wh fridge with the inverter on**

| Station and tester | Arithmetic, no adapter loss | Days | Days if the adapter adds 20% |
|---|---|---|---|
| S2000, Techtest | 2,010 ÷ (302 ÷ 0.885 + 2.8 × 24) | 4.9 | **4.2** |
| S2000, Notebookcheck | 2,010 ÷ (302 ÷ 0.945 + 8.4 × 24) | 3.9 | **3.4** |
| Elite 300, TTM | 3,014 ÷ (302 ÷ 0.935 + 18.8 × 24) | 3.9 | 3.6 |
| AC200L, PSG | 2,048 ÷ (302 ÷ 0.89 + 10 × 24) | 3.5 | 3.2 |
| DELTA 2 Max, TSL | 2,048 ÷ (302 ÷ 0.86 + 13.6 × 24) | 3.0 | 2.7 |
| Jackery 2000 v2, TSL | 2,042 ÷ (302 ÷ 0.90 + 17 × 24) | 2.7 | 2.5 |
| C2000 Gen 2, TSL | 2,048 ÷ (302 ÷ 0.89 + 18 × 24) | 2.7 | 2.4 |
| DELTA 3 Max Plus, TTM | 2,048 ÷ (302 ÷ 0.927 + 22.2 × 24) | 2.4 | 2.2 |
| DELTA 3 Max, TSL | 2,048 ÷ (302 ÷ 0.79 + 27 × 24) | 2.0 | 1.9 |

The 20% allowance replaces 302 with 362 Wh. It comes from one test: an EcoFlow Glacier used 259 Wh in 12 hours on its mains charger against 216 Wh on 12 V ([TTM, 2023-09-27](https://thetechnologyman.com/ecoflow-glacier-detailed-review-portable-battery-fridge-freezer-ice-maker-12v-ac-dc/)).

**Staying longer.** On Sokol's rule that a 100 W panel returns about 300 Wh a day, the 302 Wh fridge needs a panel of about 136 to 182 W on 12 V [D]: from (302 ÷ 0.951 + 3.8 × 24) ÷ 3 for the Elite 300 to (302 ÷ 0.916 + 9 × 24) ÷ 3 for the C2000 Gen 2. One 200 W panel covers both.

## Not recommended, and why

| Model | Reason |
|---|---|
| EcoFlow DELTA 2 Max | Our current top pick, but there is no confirmed place to buy it new. Its 12 V delivery is also the weakest of the EcoFlow units tested (74% or 81%). |
| EcoFlow DELTA 3 Max Plus | Good on both testers' figures, but sold out on 12-28 at $1,199. Recheck it: back in stock near $899, it would beat the DELTA 3 Max on evidence. |
| BLUETTI AC200L, Anker F2000 | Sold out and retired. Useful only as evidence. |
| BLUETTI Elite 200 V2 | Reasonable, and it ships sooner than the Anker. It loses because its 12 V side is untested, BLUETTI's own formula gives 2.9 days, and its low-load shutoff ships on. |
| BLUETTI Elite 200 mini | No independent test found, and BLUETTI states 15 W standby. |
| Anker C1000 Gen 2 and other 1 kWh units | Three days only if the fridge averages 11.7 W or less. Four of the five lab-tested fridges sat below that, one of them barely, and all were empty with the lid shut. |
| BLUETTI FridgePower | Built for a kitchen refrigerator; no DC output. |
| DJI Power 2000 | Through its add-on 12 V adapter, idle alone uses 25.6 × 72 = 1,843 Wh [D], more than the 1,348 Wh it delivered ([TTM](https://thetechnologyman.com/dji-power-2000-review-if-apple-made-a-power-station-vs-ecoflow-delta-2-max/)). |
| AFERIY P280 | Strong 12 V result on a UK unit, but a pre-order with no date read. |
| Growatt, ALLPOWERS R2500 V2, ALLWEI, Dabbsson | Cheaper, but no 12 V test was found. The older 2,016 Wh ALLPOWERS R2500 did well ([1,735 Wh, 2 W idle, PSG](https://powerstationgeek.com/product-review/allpowers-r2500-review/)); that result must not be printed for the V2. |

## Corrections the current page needs

| Current page | Correction |
|---|---|
| Ranks stations by inverter-on idle | Wrong loss for a fridge in the 12 V socket. Rank by 12 V delivery and 12 V idle, and show the AC figure as the penalty for leaving it on. |
| "Fridge average that fits 72 h" (15, 19, 11, 10, 1, 22 W) | Subtracts idle but omits conversion losses. With the page's own efficiency figures these become about 13, 18, 10, 9, 1 and 20 W [D], e.g. DELTA 2 Max (2,048 − 979) × 0.86 ÷ 72 = 12.8. Better to replace the column. |
| Top pick: DELTA 2 Max | Not purchasable from any confirmed seller. Our record says EcoFlow's DELTA 2 Max page now opens the DELTA 3 Max (12-30). |
| DELTA 3 Max $949 | $899 in EcoFlow's store feed; still $949 on Amazon. |
| Jackery $1,129 at Jackery | $999 and in stock at Jackery; $999 on Amazon. |
| DELTA 2 Max idle 13.6 W, no caveat | PSG gives 16 W and TTM about 26 W. |
| C2000 Gen 2 idle 18 W only | PSG gives 8.4 W with the inverter on. |
| S2000 idle 6 W only | Range is 1.6 to 8.4 W across testers. |
| No settings advice | Add the DC-ECO default on the Elite 200 V2 and the Low battery-protection setting. |
| Title promises "1500Wh vs 2000Wh" | The table has no 1,500 Wh model. Drop the phrase or cover it. |

## Where the sources and researchers disagree

**C2000 Gen 2 runtime.** One researcher took PSG's "nothing measurable" as zero idle and reached a 26 W fridge limit. The other treated that as a ceiling. This report uses the cautious 9 W.

**DELTA 2 Max 12 V idle.** One set of notes says none exists. The other found TTM's 3% in 16 hours, so the 4.1-day figure stands on that.

**DELTA 2 Max 12 V timeout.** The manual says the port stays on, but TTM reports disabling a DC timeout. In a forum thread about a Dometic fridge on the smaller DELTA 2, one owner said changing the 12 V timeout fixed it ([GoFastCampers forum, June 2025](https://forum.gofastcampers.com/t/ecoflow-dometic-issues/15861?page=2)). Print "the manual says it stays on; check the app".

**S2000 idle.** The figures are 1.6 W ([PSG](https://powerstationgeek.com/product-review/anker-solix-s2000-review/)), about 2 W ([ESS News](https://www.ess-news.com/2026/05/19/anker-solix-s2000-review-2-kwh-power-station-built-for-the-long-haul/)), 2.5 to 2.8 W ([Techtest](https://techtest.org/anker-solix-s2000-test-kompakte-2000-wh-powerstation-mit-extrem-effizientem-usv-modus/)), 6 W ([TSL](https://www.thesolarlab.com/review/anker-solix-s2000)) and 8.4 W ([Notebookcheck](https://www.notebookcheck.net/2-kilowatt-hours-have-never-been-this-light-Anker-Solix-S2000-power-station-review.1418245.0.html)). At least two of the units tested were European. Three days holds across the range.

**Fridge draw.** For the Dometic CFX5 45, Dometic's rating works out to 12.6 W and Dedman's lab measured 9.9 W with the fridge empty and shut. This report plans on the higher figure. ChatGPT's "20 W typical" is above both.

**1 kWh stations.** One researcher says they cannot reach three days without solar; the other says the C1000 Gen 2 covers four of five lab-tested fridges. Both hold on their own inputs. Print the 11.7 W limit instead of a yes or no.

**Elite 200 mini socket.** One researcher found only a 12 V Anderson port on BLUETTI's page. Our record lists a 10 A car socket as well.

## Not sourced, or to re-read before publishing

**Re-read first, because these affect the picks**
- **BuyerDecision's reality check** (HTTP 403, covers 46 models). Until it is read, do not write that no other page states the 12 V finding.
- **DELTA 3 Max price and shipping.** The $899 came from the store's search feed; the product page returned HTTP 429, and our record read $949 on 12-28.
- **Jackery's $999 and "In stock"**, which came through the same feed route.
- **DELTA 3 Max Plus stock.** Sold out in our record on 12-28; the $899 "DELTA 3 Max Series" listing does not say which variant that price buys.
- **Anker ship dates.** The S2000 page read today says 6 to 8 weeks; our record quotes 7 to 13 weeks and Feb 23. C2000 and C1000 Gen 2 prices are the brief's reads.
- **Growatt shipping.** One of our records notes "ships Jan 20", while its own product record and the feed show no delay.

**Looked for and not found**
- 12 V delivery or 12 V-only idle for the DELTA 3 Max, Jackery 2000 v2 and Elite 200 V2. Do not borrow the DELTA 3 Max Plus or Elite 300 results for them.
- Any timed 12 V fridge run to empty on a station in these tables.
- 12 V delivery at a fridge's real 1 to 4 A. TTM's tests mostly used 8 to 20 A; PSG does not state its load.
- Socket voltage for any of the five picks, and start-up current for any named fridge.
- How much warm food and lid openings add to fridge draw.
- Whether each fridge comes with an AC adapter, which the S2000 pick depends on.
- Alpicool cut-off voltages (sources conflicted) and an Alpicool Wh-per-day figure with its test temperature.
- AFERIY's ship date and weight; ALLWEI's weight and 12 V rating.

**Do not print**
- Caravan World's S2000 "80% after two days" as a runtime. The implied 8.4 W equals Notebookcheck's idle figure alone, so it does not isolate the fridge.
- Anker Australia's "up to 10 days" for the S2000 without its conditions: Anker's own 58 L EverFrost at 4°C ([Anker AU](https://www.ankersolix.com/au/blogs/news/best-compact-power-station-for-a-4wd-touring-fridge-2026)). The US page does not make the claim.
- The Jackery Explorer 2000 **Plus** manual's shutoff rule as the v2's source. Use the JE-2000D manual, which matches the v2 on capacity and weight but says only "Explorer 2000" on its cover.

## Conclusion

The question shoppers ask is about battery size, but between 2 kWh stations size barely varies. What varies is how much the station spends on itself, and the shopper controls most of that with one button. That gives the rebuilt page a claim that outlasts any price: name the port, the two settings, and the days that result.

The weak point is that the stations a shopper can receive this week are the ones nobody has tested on 12 V. A single overnight idle reading on a DELTA 3 Max with only the 12 V port on would settle the ship-now pick, and it would be a figure no page found here has.
