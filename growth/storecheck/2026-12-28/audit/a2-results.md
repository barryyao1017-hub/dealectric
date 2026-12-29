# a2 audit results, read 2026-12-29 17:16–18:51 UTC

Store reads used the US exit (Agent Chrome through `tools/codesweep.py`, curl for some BLUETTI pages). No /go/ link was followed; all 347 on these pages answered 302 to the store URL in offers.json. Shopify began rate-limiting (429) part-way, so carts were tested slowly and some extra carts were dropped (see Coverage).

## bird-identification-cost-two-feeder-cameras-cam-plus

Checked 42: 41 correct, 1 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems. Lines below can cover several counted claims.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Birdfy solar kit $119.99 | header, row, prose, sources | $119.99, in stock | correct |
| DEALECTRIC10: -$11.99, $108 | header, row, prose, sources | cart 17:59: -$11.99, $108.00 | correct |
| Standard kit $119.99 / $108 | row, sources | $119.99, in stock; 10% code terms | correct |
| Feeder Wood $119.99 / $108 | row, sources | $119.99, in stock | correct |
| Metal A $129.99 / $117 | row, sources | $129.99, in stock | correct |
| Metal 2 4K $229.99 / $207 | row, sources | $229.99, in stock | correct |
| Feeder 2 Pro $239.99 / $216 | row, sources | $239.99, in stock | correct |
| Kiwibit Beako Pro Lifetime AI $139.99 | row, sources | $139.99, in stock | correct |
| Kiwibit Beako Lifetime AI $109.99 | row, sources | $109.99, in stock | correct |
| Bird Watch $6.99/month per camera after 3 months; not in Cam Plus | short answer, prose, sources | wyze.com: "3 months … free ($6.99/mo after)" | correct |
| $69.99/year | prose, sources | wyze.com launch post: $69.99/yr | correct |
| $13.98, $125.82, $167.76, $139.98, $216.00, $239.98, $0 | prose | arithmetic holds | correct |
| Solar kit and standard kit cost the same | prose | both $119.99 | correct |
| Kiwibit Holiday Sale on now | sale line | kiwibit.com: "Holiday Deals Continue" | correct |
| Seven of eight buy links | table, short answer | right product and variant | correct |
| Buy link, Beako Pro Lifetime AI | table | opens on "AI by Subscription", $89.99 | **wrong** |

### Findings

1. **wrong** · table row, Buy link (Kiwibit Beako Smart Bird Feeder Pro, Lifetime AI Included)
   - Page: "https://dealectric.com/go/kiwibit-beako-smart-bird-feeder-pro-lifetime-ai-included"
   - Store (18:48 UTC): The link carries no variant, so kiwibit.com/products/beako-smart-bird-feeder-pro-with-solar-panel opens on "AI by Subscription" at $89.99, not the row's "Lifetime AI Included" ($139.99, variant 54445637402907, in stock). A shopper who adds to cart gets the version that needs an AI subscription.
   - Fix: Point the link at ?variant=54445637402907 (the plain Beako link already names its variant).

## qidi-plus5

Checked 13: 12 correct, 1 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems. Lines below can cover several counted claims.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $699, list $749 | header, code block | $699.00 / $749.00 | correct |
| DEALCTRIC5: -$34.95, $664.05 | title, code block | cart 17:45: -$34.95, $664.05 | correct |
| In stock | stock line | "In stock, ready to ship" | correct |
| Buy link opens a cart with the code | buy line | cart/52704701088064:1?discount=DEALCTRIC5 | correct |
| QIDI Box $228 | linked page title | $228.00, in stock | correct |
| Plus5 $50 over Plus4; Combo $150 more; Max4 $350 more | linked page titles | $649 / $699; $849 (Max4 $1,049 from offers.json) | correct |
| Least expensive 65 °C-chamber printer for parts over 10 in | intro | Plus4 $649, Q2 $449 | **wrong** |

### Findings

1. **wrong** · intro line under the title
   - Page: "For ABS and ASA parts over 10 inches it is the least expensive printer with a 65 °C chamber."
   - Store (18:20 UTC): QIDI's own US store sells two cheaper 65 °C-chamber printers that take parts over 10 in: Plus4 at $649 (305 × 305 × 280 mm, in stock) and Q2 at $449 (270 × 270 × 256 mm = 10.6 in, in stock). Plus5 is $699. Both are also in offers.json (qidi-plus4, qidi-q2). us.qidi3d.com/products/plus4-3d-printer, /products/qidi-q2
   - Fix: For ABS and ASA parts over 12 inches it is the least expensive printer with a 65 °C chamber that Dealectric lists; the Plus4 (12.0 in) is $649 and the Q2 (10.6 in) $449.

## einstar-einscan-rigil-24gb

Checked 10: 8 correct, 0 wrong, 2 internally inconsistent, 0 could not verify, 0 pick problems. Lines below can cover several counted claims.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $4,699 | code block | $4,699.00 (24GB) | correct |
| EINSTARSAS: -$50, $4,649 | title, code block | cart 18:01: -$50.00, $4,649.00 | correct |
| In stock | stock line | available | correct |
| Buy link | buy line | EinScan Rigil, opens on 24GB | correct |
| Free $399 bundle until Dec 31 | sale line | "Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31!" | correct |
| Tested 12-29 "at $4,649, its price that day" | code block | $4,649 is the after-code total | **internally inconsistent** |
| Code applied to the Vega only | code terms | accepted on the Rigil | **internally inconsistent** |

### Findings

1. **inconsistent** · code block
   - Page: "took $50 off this product at $4,649, its price that day; $50 is the same terms worked out on the current $4,699"
   - Store (18:01 UTC): The cart shows subtotal $4,699.00, code -$50.00, total $4,649.00, so $4,649 is the after-code total, not the store price. The page itself verified $4,699 on 12-28, a day before this 12-29 test. (The 12-29 test itself cannot be re-read.) einstar.com/products/einscan-rigil, 24GB
   - Fix: last passed 2026-12-29: the store accepted the code and took $50 off this product at $4,699.
2. **inconsistent** · code terms
   - Page: "applied to the EINSTAR Vega only in the 2026-11-11 cart test"
   - Store (18:01 UTC): EINSTARSAS is accepted on the EinScan Rigil 24GB today (-$50.00), and the next lines of the page say it passed on this product.
   - Fix: EINSTARSAS — $50 off (Awin voucher for former ShareASale affiliates).

## black-friday-power-station-deals

Checked 1293: 1229 correct, 29 wrong, 10 internally inconsistent, 25 could not verify, 0 pick problems. Lines below can cover several counted claims.

Coverage on this page: prices, stock and link targets were read for all 340 rows except the ones marked. Each code was cart-tested once, as the brief asks. For rows with "no code applies", carts were checked for automatic discounts on 18; EcoFlow DELTA 3, DELTA 3 Max, TITAN, Sun Gold Power, Growatt, BougeRV and Nature's Generator carts were mostly not reached because of the 429s, so other automatic cart discounts may exist. Only the 18 checked are in the count.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Short answer: ALLPOWERS R2500 V2 + 2× SE200, $1,068.10, -$128.17, $939.93 | short answer | cart 18:26: the same | correct |
| … "biggest discount confirmed at checkout" | short answer | two bigger ones on the page | **wrong** |
| Short answer: BLUETTI Elite 300 + 2× 200 W, $1,849, -$92.45, $1,756.55, early February | short answer | cart 18:33: the same; "starting early February" | correct |
| 10 of 23 brands on sale, 4 named | short answer | 10 in the table | **internally inconsistent** |
| 211 of the 376 | above the table | 211 of 362 | **internally inconsistent** |
| Sorted by biggest discount | table | percentages fall in order | correct |
| Codes INVBAT10OFF, DEALECTRIC10, DEALECTRIC12, JIAYIYAO, CHILL10, DEC10, BVBF07, DEALECTRIC6, 26CE10, IMPALL, DEALECTRIC, DEALECTRIC5 (Nature's, GEYOTO) | table | each accepted in the cart today, 17:59–18:39, saving as shown | correct |
| RKNZF5TVK1F2; DEALECTRIC5 at Vatrer | table | all their products sold out | could not verify |
| Saving and price-after-code arithmetic, 211 rows | table | holds | correct |
| "applied by the buy link", 211 rows | table | matches each link | correct |
| 7 rows "no longer listed" | table | 404 at BLUETTI (5) and Anker SOLIX (2) | correct |
| Sale lines: BougeRV, Nature's Generator, GEYOTO, ALLWEI | sale column and table | see findings | **wrong** |
| Sale lines, other brands | sale column and table | no contrary banner; Tenergy not readable; Renogy's 8% confirmed, its Jan 6 end date not | correct |
| Amazon: DYNESS 1536Wh Portable Power Station | Amazon list | B0GYD6V3JW: DYNESS 1536Wh Portable Power Station, 1800W AC Output (3600W Surge), 5; $499.99 | correct |
| Amazon: Jackery Explorer 5000 Plus Power Station | Amazon list | B0DFGLG35L: Jackery Explorer 5000 Plus Power Station, 5040Wh, 7200W AC Output; $3,499.00 | correct |
| Amazon: Dabbsson 2000L Portable Power Station | Amazon list | B0DTTVWHBG: DABBSSON Portable Power Station 2000L 2048Wh Semi-Solid LiFePO4 Batter; $648.00 | correct |
| Amazon: Anker SOLIX C300 DC Portable Power Station | Amazon list | B0D62PMB3R: Anker SOLIX C300 DC Portable Power Station, 288Wh, 300W, Outdoor Campi; $269.99 | correct |
| Amazon: Anker SOLIX F3000 + 400 W Bifacial Solar Panel Kit | Amazon list | B0GYP2LQQG: Anker SOLIX F3000 Portable Power Station and 400W Bifacial Panel; $2,599.99 | correct |
| Amazon: Jackery HomePower 3600 Plus + 2× 200 W Solar Panels | Amazon list | B0FMXCPWBN: Jackery HomePower 3600 Plus & 2x200W Solar Panels, 3584Wh, 3600W AC Ou; $2,549.00 | correct |
| Amazon: OUPES Mega 1 Lite Portable Power Station | Amazon list | B0GTQ7BHVL: OUPES Mega 1 Lite Portable Power Station 1024Wh 2000W (4500W Surge); $489.00 | correct |
| Amazon: VTOMAN FlashSpeed 2400 Portable Power Station with Jumper Cable | Amazon list | B0GTLLYDQT: VTOMAN FlashSpeed 2400 Portable Power Station, 1408Wh LiFePO4 (LFP) Ba; $699.99 | correct |
| Amazon: Dabbsson DBS2100 Pro Portable Power Station | Amazon list | B0DGFTVC4J: Dabbsson 2150Wh Portable Power Station 2400W,Expandable to 4600W 12.9k; $799.00 | correct |
| Amazon: Jackery HomePower 3000 + SolarSaga 500X Solar Panel | Amazon list | B0GGM1GZR8: Jackery HomePower 3000 and 500X Solar Panels, 3072Wh, 3600W AC Output; $2,329.00 | correct |
| Amazon: Alpicool C20 Portable Compressor Fridge Freezer | Amazon list | B075R1LH8D: Alpicool C20 portable compressor fridge freezer 21Quart(20Liter) for c; $169.99 | correct |
| Amazon: Feelfunn 40QT Dual Zone Portable Freezer | Amazon list | B0GSY93R7C: Feelfunn 40QT Dual Zone Portable Freezer, 12V Refrigerator, -4°F to 68; $199.99 | correct |
| Amazon: Anker SOLIX C2000 Gen 2 + PS200 Bifacial 200 W Solar Panel Kit | Amazon list | B0GYNV5T38: Anker SOLIX C2000 Gen2 Portable Power Station & 200W Bifacial Panel, 2; $1,219.99 | correct |
| Amazon: Jackery Explorer 1000 v2 Portable Power Station | Amazon list | B0D7PPG25F: Jackery Explorer 1000 v2 Portable Power Station, 1024Wh LiFePO4 Batter; $559.00 | correct |
| Amazon: Anker SOLIX C1000 Gen 2 Portable Power Station | Amazon list | B0FN7MSY4L: Amazon.com: Anker SOLIX C1000 Gen 2 Solar Powered Generator / 1,024Wh ; $529.98 | correct |
| Amazon: BLUETTI Elite 30 V2 Portable Power Station | Amazon list | B0FMHJG8P2: Amazon.com : BLUETTI Elite 30 V2 Portable Power Station 288Wh 600W LFP; $299.99 | correct |
| Amazon: ALLPOWERS S2000 Pro + 2 × 100 W Folding Solar Panels | Amazon list | B09SWSGLQZ: ALLPOWERS S2000 Pro Solar Generator with 2Pcs 100W Foldable Solar Pane; $833.15 | correct |
| Amazon: Dabbsson 3000L Portable Power Station | Amazon list | B0F2TKY83D: DABBSSON Portable Power Station 3000L, 3072Wh; $962.00 | correct |
| Amazon: OSCAL PowerMax 6000 Portable Power Station | Amazon list | B0F9KL9NCD: PowerMax 6000 Portable Power Station 3600Wh, 120V/240V AC Outlets; $2,099.00 | correct |
| Amazon: ALLPOWERS VOLIX P300 Portable Solar Generator with SE100 100W Folding Solar Panel | Amazon list | B0GMW7MKDZ: POWISER P300 Portable Solar Generator with 100W Solar Panel SE100; $226.10 | **internally inconsistent** |
| Amazon: Growatt HELIOS 3600 Portable Power Station | Amazon list | B0DF7SZJWY: GROWATT HELIOS 3600 Portable Power Station, 3600Wh LFP Solar Generator; $1,599.00 | correct |
| Amazon: GEYOTO N1000 Portable Power Station | Amazon list | B0GY8SM98F: N1000 Portable Power Station for Camping, 1024Wh, 1800W; $439.99 | correct |
| ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: $1,048 (pre-order, ships Dec 31, 2026); DEALECTRIC12, $125.76 (12%); $922.24 | table row | $1,048.00, orderable | correct |
| ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: $1,387 (pre-order, ships Dec 31, 2026); DEALECTRIC12, $166.44 (12%); $1,220.56 | table row | $1,387.00, orderable | correct |
| ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: $1,003 (pre-order, ships Dec 31, 2026); DEALECTRIC12, $120.36 (12%); $882.64 | table row | $1,003.00, orderable | correct |
| ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: $1,003 (pre-order, ships Dec 31, 2026); DEALECTRIC12, $120.36 (12%); $882.64 | table row | $1,003.00, orderable | correct |
| ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: $1,068.10; DEALECTRIC12, $128.17 (12%); $939.93 | table row | $1,068.10, orderable | correct |
| ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: $1,308.05; DEALECTRIC12, $156.96 (12%); $1,151.09 | table row | $1,308.05, orderable | correct |
| Growatt SPE 6000 US: $1,599; INVBAT10OFF, $159.90 (10%); $1,439.10 | table row | $1,599.00, orderable | correct |
| ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: $878.10; DEALECTRIC10, $87.81 (10%); $790.29 | table row | $878.10, orderable | correct |
| ALLPOWERS R2500 V2 Portable Power Station: $699; DEALECTRIC10, $69.90 (10%); $629.10 | table row | $699.00, orderable | correct |
| ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: $226.10 (pre-order, ships Jan 15, 2027); DEALECTRIC10, $22.61 (10%); $203.49 | table row | $226.10, orderable | correct |
| ALLPOWERS VOLIX P300 Portable Power Station: $139 (pre-order, ships Jan 15, 2027); DEALECTRIC10, $13.90 (10%); $125.10 | table row | $139.00, orderable | correct |
| ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: $843.60; DEALECTRIC10, $84.36 (10%); $759.24 | table row | $843.60, orderable | correct |
| ALLPOWERS P1800 + 600 W Solar Generator Kit: $798 (pre-order, ships Jan 11, 2027); DEALECTRIC10, $79.80 (10%); $718.20 | table row | $798.00, orderable | correct |
| ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: $777.10; DEALECTRIC10, $77.71 (10%); $699.39 | table row | $777.10, orderable | correct |
| ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: $748.60; DEALECTRIC10, $74.86 (10%); $673.74 | table row | $748.60, orderable | correct |
| ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: $698 (pre-order, ships Dec 31, 2026); DEALECTRIC10, $69.80 (10%); $628.20 | table row | $698.00, orderable | correct |
| ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: $638 (pre-order, ships Jan 11, 2027); DEALECTRIC10, $63.80 (10%); $574.20 | table row | $638.00, orderable | correct |
| ALLPOWERS P1800 + 100 W Solar Panel: $478 (pre-order, ships Jan 11, 2027); DEALECTRIC10, $47.80 (10%); $430.20 | table row | $478.00, orderable | correct |
| ALLPOWERS P1800 Portable Power Station: $439; DEALECTRIC10, $43.90 (10%); $395.10 | table row | $439.00, orderable | correct |
| ALLPOWERS SP037 400 W Foldable Solar Panel: $339 (pre-order, ships Dec 31, 2026); DEALECTRIC10, $33.90 (10%); $305.10 | table row | $339.00, orderable | correct |
| ACOPOWER 100W Portable Solar Panel Kit: $189; JIAYIYAO, $18.90 (10%); $170.10 | table row | $189.00, orderable | correct |
| ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: $898.05; DEALECTRIC10, $89.80 (10%); $808.25 | table row | $898.05, orderable | correct |
| ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: $888.55; DEALECTRIC10, $88.85 (10%); $799.70 | table row | $888.55, orderable | correct |
| ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: $833.15; DEALECTRIC10, $83.31 (10%); $749.84 | table row | $833.15, orderable | correct |
| ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: $822.05; DEALECTRIC10, $82.20 (10%); $739.85 | table row | $822.05, orderable | correct |
| ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: $793.55; DEALECTRIC10, $79.35 (10%); $714.20 | table row | $793.55, orderable | correct |
| ALLPOWERS S2000 Pro Portable Power Station: $664.05; DEALECTRIC10, $66.40 (10%); $597.65 | table row | $664.05, orderable | correct |
| ALLPOWERS P1800 + SE200 200 W Solar Generator Kit: $618.55 (pre-order, ships Jan 11, 2027); DEALECTRIC10, $61.85 (10%); $556.70 | table row | $618.55, orderable | correct |
| Euhomy Rover W4 53QT: $289.99; CHILL10, $28.99 (10%); $261 | table row | $289.99, orderable | correct |
| ACOPOWER PLK 120W Portable Solar Panel Kit: $279.99; JIAYIYAO, $27.99 (10%); $252 | table row | $279.99, orderable | correct |
| Euhomy Rover W4 37QT: $259.99; CHILL10, $25.99 (10%); $234 | table row | $259.99, orderable | correct |
| Euhomy Rover H1 59 Quart: $259.99; CHILL10, $25.99 (10%); $234 | table row | $259.99, orderable | correct |
| BougeRV 200W N-Type ShadePower Rigid Solar Panel: $209.99; DEC10, $20.99 (10%); $189 | table row | $209.99, orderable | correct |
| Euhomy Rover H1 37QT: $199.99; CHILL10, $19.99 (10%); $180 | table row | $199.99, orderable | correct |
| Birdfy Solar Panel: $39.99; DEALECTRIC10, $3.99 (10%); $36 | table row | $39.99, orderable | correct |
| JJNSOLAR 425W N-type Bifacial Solar Panel: $349; DEALECTRIC6, $27.92 (8%); $321.08 | table row | $349.00, orderable | correct |
| JJNSOLAR 200W N-type Bifacial Solar Panel: $169; DEALECTRIC6, $13.52 (8%); $155.48 | table row | $169.00, orderable | correct |
| BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery: $519.99; BVBF07, $36.39 (7%); $483.60 | table row | $519.99, orderable | correct |
| BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer: $479.99; BVBF07, $33.59 (7%); $446.40 | table row | $479.99, orderable | correct |
| BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery: $449.99; BVBF07, $31.49 (7%); $418.50 | table row | $449.99, orderable | correct |
| BougeRV CR 23QT 12V Portable Fridge Freezer: $179.99; BVBF07, $12.59 (7%); $167.40 | table row | $179.99, orderable | correct |
| FOSSiBOT FDC300 DC Portable Power Station: $149; 26CE10, $10 (7%); $139 | table row | $149.00, orderable | correct |
| BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel: $15,430; DEALECTRIC, $771.50 (5%); $14,658.50 | table row | $15,430.00, orderable | correct |
| BLUETTI FridgePower + 3× BC200 Bundle: $3,696 (pre-order, ships late March 2027); DEALECTRIC, $184.80 (5%); $3,511.20 | table row | $3,696.00, orderable | correct |
| BLUETTI 2× FridgePower + 2× BC200 Bundle: $3,598 (pre-order, ships late March 2027); DEALECTRIC, $179.90 (5%); $3,418.10 | table row | $3,598.00, orderable | correct |
| BLUETTI Apex 200 + B300K Expansion Battery Bundle: $2,549 (pre-order, ships early March 2027); DEALECTRIC, $127.45 (5%); $2,421.55 | table row | $2,549.00, orderable | correct |
| BLUETTI Apex 200 + 500 W Solar Panel Kit: $2,199 (pre-order, ships early March 2027); DEALECTRIC, $109.95 (5%); $2,089.05 | table row | $2,199.00, orderable | correct |
| BLUETTI Apex 200 + 2× 200 W Solar Panel Kit: $2,099 (pre-order, ships early March 2027); DEALECTRIC, $104.95 (5%); $1,994.05 | table row | $2,099.00, orderable | correct |
| BLUETTI Elite 300 + 500 W Solar Panel Kit: $2,049 (pre-order, ships early February 2027); DEALECTRIC, $102.45 (5%); $1,946.55 | table row | $2,049.00, orderable | correct |
| BLUETTI Apex 200 + 350 W Solar Panel Kit: $1,999 (pre-order, ships early March 2027); DEALECTRIC, $99.95 (5%); $1,899.05 | table row | $1,999.00, orderable | correct |
| BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit: $1,999 (pre-order, ships late March 2027); DEALECTRIC, $99.95 (5%); $1,899.05 | table row | $1,999.00, orderable | correct |
| BLUETTI 2× FridgePower Pack: $1,898 (pre-order, ships late March 2027); DEALECTRIC, $94.90 (5%); $1,803.10 | table row | $1,898.00, orderable | correct |
| BLUETTI Elite 300 + 2× 200 W Solar Panel Kit: $1,849 (pre-order, ships early February 2027); DEALECTRIC, $92.45 (5%); $1,756.55 | table row | $1,849.00, orderable | correct |
| BLUETTI Apex 200 + Charger 2 Bundle: $1,799 (pre-order, ships early March 2027); DEALECTRIC, $89.95 (5%); $1,709.05 | table row | $1,799.00, orderable | correct |
| BLUETTI FridgePower + BC200 Bundle: $1,799 (pre-order, ships late March 2027); DEALECTRIC, $89.95 (5%); $1,709.05 | table row | $1,799.00, orderable | correct |
| BLUETTI Elite 300 + 350 W Solar Panel Kit: $1,749 (pre-order, ships early February 2027); DEALECTRIC, $87.45 (5%); $1,661.55 | table row | $1,749.00, orderable | correct |
| BLUETTI Apex 200 + 200 W Solar Panel Kit: $1,699 (pre-order, ships early March 2027); DEALECTRIC, $84.95 (5%); $1,614.05 | table row | $1,699.00, orderable | correct |
| BLUETTI FridgePower + Charger 2 + DC Hub Bundle: $1,699 (pre-order, ships late March 2027); DEALECTRIC, $84.95 (5%); $1,614.05 | table row | $1,699.00, orderable | correct |
| BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit: $1,649 (pre-order, ships Jan 25, 2027); DEALECTRIC, $82.45 (5%); $1,566.55 | table row | $1,649.00, orderable | correct |
| FOSSiBOT F3600 Pro + SP400 Pro 400 W Solar Generator Kit: $1,628 (pre-order, ships Jan 10, 2027); IMPALL, $81.40 (5%); $1,546.60 | table row | $1,628.00, orderable | correct |
| BLUETTI Elite 200 mini + 2 × 200 W Solar Panel Kit: $1,549 (pre-order, ships Jan 25, 2027); DEALECTRIC, $77.45 (5%); $1,471.55 | table row | $1,549.00, orderable | correct |
| BLUETTI Elite 200 V2 + 350 W Solar Panel Kit: $1,549 (pre-order, ships late January 2027); DEALECTRIC, $77.45 (5%); $1,471.55 | table row | $1,549.00, orderable | correct |
| BLUETTI Apex 200 Expandable Power Station: $1,399 (pre-order, ships early March 2027); DEALECTRIC, $69.95 (5%); $1,329.05 | table row | $1,399.00, orderable | correct |
| BLUETTI Elite 200 V2 + Charger 2 Bundle: $1,349 (pre-order, ships late January 2027); DEALECTRIC, $67.45 (5%); $1,281.55 | table row | $1,349.00, orderable | correct |
| BLUETTI Elite 300 Portable Power Station: $1,299 (BLUETTI says orders placed since Nov. 30 ship starting early February); DEALECTRIC, $64.95 (5%); $1,234.05 | table row | $1,299.00, orderable | correct |
| BLUETTI Elite 200 V2 + 200 W Solar Panel Kit: $1,299 (pre-order, ships Jan 25, 2027); DEALECTRIC, $64.95 (5%); $1,234.05 | table row | $1,299.00, orderable | correct |
| BLUETTI Pioneer Na + 350 W Solar Panel Kit: $1,299 (pre-order, ships Jan 20, 2027); DEALECTRIC, $64.95 (5%); $1,234.05 | table row | $1,299.00, orderable | correct |
| BLUETTI Elite 200 mini + 200 W Solar Panel Kit: $1,199 (pre-order, ships Jan 25, 2027); DEALECTRIC, $59.95 (5%); $1,139.05 | table row | $1,199.00, orderable | correct |
| BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle: $1,199 (pre-order, ships late January 2027); DEALECTRIC, $59.95 (5%); $1,139.05 | table row | $1,199.00, orderable | correct |
| FOSSiBOT F3600 Pro: $1,179 (pre-order, ships Jan 10, 2027); IMPALL, $58.95 (5%); $1,120.05 | table row | $1,179.00, orderable | correct |
| BLUETTI Elite 100 V2 + 350 W Solar Panel Kit: $1,149 (pre-order, ships Jan 20, 2027); DEALECTRIC, $57.45 (5%); $1,091.55 | table row | $1,149.00, orderable | correct |
| BLUETTI Pioneer Na + Charger 2 Bundle: $1,149; DEALECTRIC, $57.45 (5%); $1,091.55 | table row | $1,149.00, orderable | correct |
| BLUETTI Pioneer Na + 200 W Solar Panel Kit: $1,099 (pre-order, ships Jan 25, 2027); DEALECTRIC, $54.95 (5%); $1,044.05 | table row | $1,099.00, orderable | correct |
| BLUETTI FridgePower: $999 (pre-order, ships late March 2027); DEALECTRIC, $49.95 (5%); $949.05 | table row | $999.00, orderable | correct |
| BLUETTI Elite 200 V2 Portable Power Station: $949 (the Elite 200 V2 is a pre-order that ships Jan 20, 2027); DEALECTRIC, $47.45 (5%); $901.55 | table row | $949.00, orderable | **wrong (price / stock)** |
| BLUETTI SORA 500 Portable Solar Panel: $949 (pre-order, ships Jan 20, 2027); DEALECTRIC, $47.45 (5%); $901.55 | table row | $949.00, orderable | correct |
| BLUETTI Elite 100 V2 + Charger 2 Bundle: $949 (pre-order, ships Jan 20, 2027); DEALECTRIC, $47.45 (5%); $901.55 | table row | $949.00, orderable | correct |
| BLUETTI Pioneer Na + 100 W Solar Panel Kit: $899 (pre-order, ships Jan 29, 2027); DEALECTRIC, $44.95 (5%); $854.05 | table row | $899.00, orderable | correct |
| BLUETTI Elite 200 mini Portable Power Station: $849 (pre-order, ships Jan 18, 2027); DEALECTRIC, $42.45 (5%); $806.55 | table row | $849.00, orderable | correct |
| BLUETTI Elite 100 V2 + 200 W Solar Panel Kit: $849 (pre-order, ships Jan 25, 2027); DEALECTRIC, $42.45 (5%); $806.55 | table row | $849.00, orderable | correct |
| BLUETTI Elite 100 V2 + Charger 1 Bundle: $749 (pre-order, ships Jan 20, 2027); DEALECTRIC, $37.45 (5%); $711.55 | table row | $749.00, orderable | correct |
| BLUETTI Elite 100 mini + 200 W Solar Panel Kit: $749 (pre-order, ships Jan 25, 2027); DEALECTRIC, $37.45 (5%); $711.55 | table row | $749.00, orderable | correct |
| BLUETTI Elite 100 V2 + 100 W Solar Panel Kit: $749 (pre-order, ships Jan 29, 2027); DEALECTRIC, $37.45 (5%); $711.55 | table row | $749.00, orderable | correct |
| BLUETTI Pioneer Na Sodium-Ion Portable Power Station: $699; DEALECTRIC, $34.95 (5%); $664.05 | table row | $699.00, orderable | correct |
| BLUETTI 350W Solar Panel: $699 (pre-order, ships Jan 20, 2027); DEALECTRIC, $34.95 (5%); $664.05 | table row | $699.00, orderable | correct |
| BLUETTI MultiCooler: $669; DEALECTRIC, $33.45 (5%); $635.55 | table row | $669.00, orderable | correct |
| BLUETTI Elite 100 mini + Charger 1 Bundle: $649 (pre-order, ships Jan 19, 2027); DEALECTRIC, $32.45 (5%); $616.55 | table row | $649.00, orderable | correct |
| BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle: $6,299 (pre-order, ships early March 2027); DEALECTRIC, $314.95 (5%); $5,984.05 | table row | $6,299.00, orderable | correct |
| BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle: $5,999; DEALECTRIC, $299.95 (5%); $5,699.05 | table row | $5,999.00, orderable | correct |
| BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit: $5,099 (pre-order, ships early March 2027); DEALECTRIC, $254.95 (5%); $4,844.05 | table row | $5,099.00, orderable | correct |
| BLUETTI 5kWh RV Kit + 6 × 100W: $4,999; DEALECTRIC, $249.95 (5%); $4,749.05 | table row | $4,999.00, orderable | correct |
| BLUETTI 5kWh RV Kit + 4 × 100W: $4,699; DEALECTRIC, $234.95 (5%); $4,464.05 | table row | $4,699.00, orderable | correct |
| BLUETTI 5kWh RV Kit + 2 × 100W: $4,399; DEALECTRIC, $219.95 (5%); $4,179.05 | table row | $4,399.00, orderable | correct |
| BLUETTI RV5 + B4810 + Epanel + Epad Bundle: $3,999; DEALECTRIC, $199.95 (5%); $3,799.05 | table row | $3,999.00, orderable | correct |
| BLUETTI Apex 200 + 2× B300K Bundle: $3,699 (pre-order, ships early March 2027); DEALECTRIC, $184.95 (5%); $3,514.05 | table row | $3,699.00, orderable | correct |
| BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit: $3,549 (pre-order, ships early March 2027); DEALECTRIC, $177.45 (5%); $3,371.55 | table row | $3,549.00, orderable | correct |
| BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle: $3,399 (pre-order, ships early March 2027); DEALECTRIC, $169.95 (5%); $3,229.05 | table row | $3,399.00, orderable | correct |
| BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit: $3,299 (pre-order, ships early March 2027); DEALECTRIC, $164.95 (5%); $3,134.05 | table row | $3,299.00, orderable | correct |
| BLUETTI Apex 200 + B500K Bundle: $3,299 (pre-order, ships early March 2027); DEALECTRIC, $164.95 (5%); $3,134.05 | table row | $3,299.00, orderable | correct |
| BLUETTI RV5 + B4810 Bundle: $3,299; DEALECTRIC, $164.95 (5%); $3,134.05 | table row | $3,299.00, orderable | correct |
| BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit: $3,049 (pre-order, ships early March 2027); DEALECTRIC, $152.45 (5%); $2,896.55 | table row | $3,049.00, orderable | correct |
| BLUETTI FridgePower + 2× BC200 Bundle: $2,697 (pre-order, ships late March 2027); DEALECTRIC, $134.85 (5%); $2,562.15 | table row | $2,697.00, orderable | correct |
| BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit: $2,599 (pre-order, ships early March 2027); DEALECTRIC, $129.95 (5%); $2,469.05 | table row | $2,599.00, orderable | correct |
| BLUETTI Premium 100 V2 + 200 W Solar Panel Kit: $1,248 (pre-order, ships Jan 19, 2027); DEALECTRIC, $62.40 (5%); $1,185.60 | table row | $1,248.00, orderable | correct |
| BLUETTI Elite 100 mini + 350 W Solar Panel Kit: $1,098 (pre-order, ships Jan 20, 2027); DEALECTRIC, $54.90 (5%); $1,043.10 | table row | $1,098.00, orderable | correct |
| BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle: $798; DEALECTRIC, $39.90 (5%); $758.10 | table row | $798.00, orderable | correct |
| BLUETTI Elite 100 mini + 100 W Solar Panel Kit: $599 (pre-order, ships Jan 29, 2027); DEALECTRIC, $29.95 (5%); $569.05 | table row | $599.00, orderable | correct |
| BLUETTI Elite 100 V2 Portable Power Station: $549 (the Elite 100 V2 pre-order “ships Jan 20” (2027)); DEALECTRIC, $27.45 (5%); $521.55 | table row | $549.00, orderable | correct |
| FOSSiBOT F1800 Portable Power Station: $409 (pre-order, ships no date given); IMPALL, $20.45 (5%); $388.55 | table row | $409.00, orderable | **wrong (price / stock)** |
| BLUETTI Elite 100 mini Portable Power Station: $399 (pre-order, ships Jan 19, 2027); DEALECTRIC, $19.95 (5%); $379.05 | table row | $399.00, orderable | correct |
| BLUETTI 200W Portable Solar Panel: $399 (pre-order, ships Jan 25, 2027); DEALECTRIC, $19.95 (5%); $379.05 | table row | $399.00, orderable | correct |
| BLUETTI SP200L 200 W: $399 (pre-order, ships Jan 25, 2027); DEALECTRIC, $19.95 (5%); $379.05 | table row | $399.00, orderable | correct |
| Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels: $6,199.99; DEALECTRIC5, $309.99 (5%); $5,890 | table row | $6,199.99, orderable | correct |
| Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels: $4,999.99; DEALECTRIC5, $249.99 (5%); $4,750 | table row | $4,999.99, orderable | correct |
| Nature's Generator L6000 + Power Pod: $3,899.99; DEALECTRIC5, $194.99 (5%); $3,705 | table row | $3,899.99, orderable | correct |
| Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels: $3,499.99; DEALECTRIC5, $174.99 (5%); $3,325 | table row | $3,499.99, orderable | correct |
| Nature's Generator L6000 + 2 × 200 W Folding Solar Panels: $3,199.99; DEALECTRIC5, $159.99 (5%); $3,040 | table row | $3,199.99, orderable | correct |
| Nature's Generator L6000 Expandable Power Station: $2,399.99; DEALECTRIC5, $119.99 (5%); $2,280 | table row | $2,399.99, orderable | correct |
| Nature's Generator L3600 + 200 W Folding Panel: $1,949.99; DEALECTRIC5, $97.49 (5%); $1,852.50 | table row | $1,949.99, orderable | correct |
| Nature's Generator L3600 Expandable Power Station: $1,499.99; DEALECTRIC5, $74.99 (5%); $1,425 | table row | $1,499.99, orderable | correct |
| GEYOTO N1000 + S200 200 W Solar Generator Kit: $669.99 (pre-order, ships late January 2027); DEALECTRIC5, $33.49 (5%); $636.50 | table row | $669.99, orderable | **inconsistent (price / stock)** |
| BLUETTI Elite 30 V2 + 100 W Solar Panel Kit: $489.99 (pre-order, ships mid-February 2027); DEALECTRIC, $24.49 (5%); $465.50 | table row | $489.99, orderable | correct |
| GEYOTO N1000 Portable Power Station with Jumper Cable: $459.99; DEALECTRIC5, $22.99 (5%); $437 | table row | $459.99, orderable | correct |
| BLUETTI Elite 30 mini + 100 W Solar Panel Kit: $439.99 (pre-order, ships early February 2027); DEALECTRIC, $21.99 (5%); $418 | table row | $439.99, orderable | correct |
| BLUETTI Elite 30 V2 + 60 W Solar Panel Kit: $399.99 (pre-order, ships mid-February 2027); DEALECTRIC, $19.99 (5%); $380 | table row | $399.99, orderable | correct |
| BLUETTI Elite 30 mini + 60 W Solar Panel Kit: $349.99 (pre-order, ships early February 2027); DEALECTRIC, $17.49 (5%); $332.50 | table row | $349.99, orderable | correct |
| BLUETTI Elite 30 V2 Portable Power Station: $299.99 (pre-order, ships early January 2027); DEALECTRIC, $14.99 (5%); $285 | table row | $299.99, orderable | correct |
| BLUETTI Elite 30 mini Portable Power Station: $249.99 (pre-order, ships early February 2027); DEALECTRIC, $12.49 (5%); $237.50 | table row | $249.99, orderable | correct |
| Tenergy T320 Portable Power Station: $225.99; no code applies; $225.99 | table row | bot check | **cnv (price / stock)** |
| Anker SOLIX S5000 Portable Power Station: $2,799.99 (pre-order, ships Apr 13, 2027); no code applies; $2,799.99 | table row | see finding | **wrong (price / stock)** |
| Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery: $799.99; no code applies; $799.99 | table row | as shown | correct |
| Nature's Generator 150 W Wind Turbine with controller and 100 ft cable: $549.99; no code applies; $549.99 | table row | $549.99, orderable | correct |
| Growatt INFINITY 2000 PRO Portable Power Station: $799; no code applies; $799 | table row | $799.00, orderable | correct |
| Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger: $1,355; no code applies; $1,355 | table row | $1,355.00, orderable | correct |
| Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P: $1,150; no code applies; $1,150 | table row | $1,150.00, orderable | correct |
| Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit: $5,499; no code applies; $5,499 | table row | $5,499.00, orderable | correct |
| Anker SOLIX E10 + Power Dock: $14,198 (the E10 bundle ships in mid-January 2027); no code applies; $14,198 | table row | see finding | **wrong (price / stock)** |
| Sun Gold Power SGM-5K5E Off-Grid Solar Kit: $3,145 (pre-order, ships late December 2026); no code applies; $3,145 | table row | $3,145.00, orderable | correct |
| Sun Gold Power SGR-10K20E Off-Grid Solar Kit: $8,390; no code applies; $8,390 | table row | $8,390.00, orderable | correct |
| Anker SOLIX E10: $6,199 (pre-order, ships mid-January 2027); no code applies; $6,199 | table row | see finding | **wrong (price / stock)** |
| Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger: $1,355; no code applies; $1,355 | table row | $1,355.00, orderable | correct |
| Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger: $1,040; no code applies; $1,040 | table row | $1,040.00, orderable | correct |
| Anker SOLIX S2000 Portable Power Station: $749.99 (orders placed since Nov. 26 ship within 7–13 weeks); no code applies; $749.99 | table row | see finding | **wrong (price / stock)** |
| EcoFlow TITAN 5000 Plus: $3,699 (pre-order, ships mid-February 2027); no code applies; $3,699 | table row | $3,699.00, orderable | correct |
| BougeRV CRPRO30 30 Quart: $239.99; no code applies; $239.99 | table row | $239.99, orderable | correct |
| BougeRV 12V 23 Quart Portable Fridge: $169.99; no code applies; $169.99 | table row | $169.99, orderable | correct |
| Anker SOLIX C1000 Gen 2 Portable Power Station: $529.99 (pre-order, ships Feb 16, 2027); no code applies; $529.99 | table row | see finding | **wrong (price / stock)** |
| BougeRV CR 30QT 12V Portable Car Fridge Freezer: $209.99; no code applies; $209.99 | table row | $209.99, orderable | correct |
| BougeRV CRX3 23QT 12V Portable Car Fridge Freezer: $219.99; no code applies; $219.99 | table row | $219.99, orderable | **wrong (buy link)** |
| BougeRV CRS 42QT Wheelless 12V Car Fridge Freezer: $249.99; no code applies; $249.99 | table row | $249.99, orderable | correct |
| BougeRV CRS 42QT 12V Portable Car Fridge Freezer with Wheels: $249.99; no code applies; $249.99 | table row | $249.99, orderable | correct |
| VEVOR MCD40D1 12 Volt Car Refrigerator: $213.90; no code applies; $213.90 | table row | as shown | correct |
| Nature's Generator Powerhouse Gen 2 Whole Home Generator: $2,999.99; no code applies; $2,999.99 | table row | $2,999.99, orderable | correct |
| Renogy E.Flex 200W N-Type Portable Solar Panel: $219.99 (pre-order, ships Jan 14, 2027); no code applies; $219.99 | table row | $219.99, orderable | correct |
| BougeRV 12V 30 Quart Portable Car Fridge: $209.99; no code applies; $209.99 | table row | $209.99, orderable | correct |
| BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer: $349.99; no code applies; $349.99 | table row | $349.99, orderable | correct |
| EcoFlow RIVER 260 Gen4 Portable Power Station: $249; no code applies; $249 | table row | $249.00, orderable | correct |
| ALLWEI PPS2400 Portable Power Station: $879; no code applies; $879 | table row | $879.00, orderable | **wrong (price after code)** |
| EcoFlow DELTA 3 Classic + 2 × 100 W Rigid Solar Panels: $659; no code applies; $659 | table row | $659.00, orderable | correct |
| EcoFlow GLACIER Classic 35 L Portable Fridge Freezer with Plug-in Battery: $799; no code applies; $799 | table row | $799.00, orderable | correct |
| VEVOR MCD50D1 12V Portable Car Refrigerator: $239.90; no code applies; $239.90 | table row | as shown | correct |
| BougeRV CRS 53QT Wheelless 12V Car Fridge: $279.99; no code applies; $279.99 | table row | $279.99, orderable | correct |
| BougeRV E50 12V 53QT Portable Fridge/Freezer: $279.99; no code applies; $279.99 | table row | $279.99, orderable | correct |
| BougeRV CRS 53QT Wheelless 12V Car Fridge: $279.99; no code applies; $279.99 | table row | $279.99, orderable | correct |
| EcoFlow TRAIL 200 DC Portable Power Station: $119; no code applies; $119 | table row | $119.00, orderable | correct |
| EcoFlow DELTA 3 + 500 W Alternator Charger Bundle: $689 (pre-order, ships mid-January 2027); no code applies; $689 | table row | $689.00, orderable | correct |
| EcoFlow DELTA 3 Classic + 500 W Alternator Charger Bundle: $669; no code applies; $669 | table row | $669.00, orderable | correct |
| EcoFlow DELTA 3 + 800 W Alternator Charger Bundle: $999; no code applies; $999 | table row | $999.00, orderable | correct |
| ALLWEI PPS2400 + 1 × 400 W Solar Kit: $1,279; no code applies; $1,279 | table row | $1,279.00, orderable | **wrong (price after code)** |
| EcoFlow RIVER 520 Gen4 Portable Power Station: $309 (pre-order, ships mid-January 2027); no code applies; $309 | table row | $309.00, sold out | **wrong (price / stock)** |
| ALLWEI PPS600-1 Portable Power Station: $299; no code applies; $299 | table row | $299.00, orderable | **wrong (price after code)** |
| Tenergy T600 Portable Power Station: $437.99; no code applies; $437.99 | table row | bot check | **cnv (price / stock)** |
| EASYLONGER ES960 PRO CPAP Battery Backup: $280.48; no code applies; $280.48 | table row | $280.48, orderable | **wrong (best tested code)** |
| EASYLONGER ES270 CPAP Travel Battery: $132.99; no code applies; $132.99 | table row | $132.99, orderable | **wrong (best tested code)** |
| EcoFlow DELTA 3 Portable Power Station: $629 (pre-order, ships mid-January 2027); no code applies; $629 | table row | $629.00, orderable | correct |
| EcoFlow DELTA 3 Plus Portable Power Station: $719; no code applies; $719 | table row | $719.00, orderable | correct |
| Sun Gold Power 8KW 48V Split Phase Solar Inverter: $1,450; no code applies; $1,450 | table row | $1,450.00, orderable | correct |
| BougeRV Arch 2.0 200W N-Type Flexible Solar Panel: $229.99; no code applies; $229.99 | table row | $229.99, orderable | correct |
| Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit: $1,699; no code applies; $1,699 | table row | $1,699.00, orderable | correct |
| EcoFlow TITAN 5000 Classic Power Station: $2,399; no code applies; $2,399 | table row | $2,399.00, orderable | correct |
| Anker SOLIX C2000 Gen 2: $949.99 (C2000 Gen 2 orders are scheduled to ship Feb 23, 2027); no code applies; $949.99 | table row | see finding | **wrong (price / stock)** |
| EcoFlow DELTA 3 Max: $949; no code applies; $949 | table row | $949.00, orderable | correct |
| EcoFlow DELTA 3 Classic: $529; no code applies; $529 | table row | $529.00, orderable | **wrong (price after code)** |
| EcoFlow DELTA 3 Max + 100 W Flexible Solar Panel: $1,149; no code applies; $1,149 | table row | $1,149.00, orderable | correct |
| Nature's Generator MyGrid 10K Gen 2: $6,299.99 (pre-order, ships mid-February 2027); no code applies; $6,299.99 | table row | $6,299.99, orderable | correct |
| EcoFlow DELTA 3 Max: $949; no code applies; $949 | table row | $949.00, orderable | correct |
| EcoFlow DELTA Pro Ultra X: $8,199 (pre-order, ships mid-January 2027); no code applies; $8,199 | table row | $8,199.00, orderable | correct |
| BougeRV 12V 42 Quart Portable Fridge/Freezer: $249.99; no code applies; $249.99 | table row | $249.99, orderable | correct |
| SunGoldPower SGR-6510E: $5,510; no code applies; $5,510 | table row | $5,510.00, orderable | correct |
| SunGoldPower SGR-13KM: $10,990; no code applies; $10,990 | table row | $10,990.00, orderable | correct |
| Renogy 400W 12V Complete Solar Panel Kit with 3.6kWh Battery: $1,899.99; no code applies; $1,899.99 | table row | $1,899.99, orderable | correct |
| SunGoldPower SGM-6510M: $5,226; no code applies; $5,226 | table row | $5,226.00, orderable | correct |
| Renogy 200W 12V Starter Solar Panel Kit: $229.99; no code applies; $229.99 | table row | $229.99, orderable | **wrong (price after code)** |
| Sun Gold Power 2000W 12V Pure Sine Wave Inverter With Charger: $730; no code applies; $730 | table row | $730.00, orderable | correct |
| Sun Gold Power SGK-PRO3 12 V Off-Grid Solar Kit: $2,346; no code applies; $2,346 | table row | $2,346.00, orderable | correct |
| Sun Gold Power SPH6548P + one SG48100P: $2,220; no code applies; $2,220 | table row | $2,220.00, orderable | correct |
| EcoFlow DELTA 3000 Gen4: $1,499 (pre-order, ships Jan 31, 2027); no code applies; $1,499 | table row | $1,499.00, orderable | correct |
| Anker SOLIX C1000 Gen 2 + 100 W Bifacial Solar Panel: $709.99 (pre-order, ships Feb 16, 2027); no code applies; $709.99 | table row | see finding | **wrong (buy link); wrong (price / stock)** |
| EcoFlow STREAM Ultra: $1,499; no code applies; $1,499 | table row | $1,499.00, orderable | correct |
| EcoFlow TITAN 5000: $3,199 (pre-order, ships late January 2027); no code applies; $3,199 | table row | $3,199.00, orderable | correct |
| EcoFlow TRAIL 300 DC + 45 W solar panel: $219; no code applies; $219 | table row | $219.00, orderable | **wrong (buy link)** |
| EcoFlow DELTA 3: $629 (pre-order, ships mid-January 2027); no code applies; $629 | table row | $629.00, orderable | correct |
| Renogy 100W 12V N-Type Portable Solar Panel Suitcase Kit with 20A PWM Controller: $229.99; no code applies; $229.99 | table row | $229.99, orderable | correct |
| Renogy 1000W 12V Pure Sine Wave Inverter: $175.99; no code applies; $175.99 | table row | $175.99, orderable | **wrong (price after code)** |
| Renogy 42 Quart Portable Refrigerator: $299.99; no code applies; $299.99 | table row | $299.99, orderable | correct |
| EcoFlow DELTA 3 Max: $949; no code applies; $949 | table row | $949.00, orderable | correct |
| EcoFlow RIVER 2 Pro: $389 (pre-order, ships late December 2026); no code applies; $389 | table row | $389.00, orderable | correct |
| EcoFlow DELTA 3 Ultra Plus: $1,699; no code applies; $1,699 | table row | $1,699.00, orderable | correct |
| ALLWEI PPS2400 + 2 × 200 W Solar Kit: $1,479; no code applies; $1,479 | table row | $1,479.00, orderable | **wrong (price after code)** |
| ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: $2,102 (sold out; last listed price); DEALECTRIC12, $252.24 (12%); $1,849.76 | table row | $2,102.00, sold out | correct |
| ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: $1,763 (sold out; last listed price); DEALECTRIC12, $211.56 (12%); $1,551.44 | table row | $1,763.00, sold out | correct |
| ALLPOWERS R4000 Portable Power Station: $1,499 (sold out; last listed price); DEALECTRIC12, $179.88 (12%); $1,319.12 | table row | $1,499.00, sold out | correct |
| ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: $1,463 (sold out; last listed price); DEALECTRIC12, $175.56 (12%); $1,287.44 | table row | $1,463.00, sold out | correct |
| ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: $1,331 (sold out; last listed price); DEALECTRIC12, $159.72 (12%); $1,171.28 | table row | $1,331.00, sold out | correct |
| ALLPOWERS R3500 Home Backup Power Station: $1,199 (sold out; last listed price); DEALECTRIC12, $143.88 (12%); $1,055.12 | table row | $1,199.00, sold out | correct |
| ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: $2,023.10 (sold out; last listed price); DEALECTRIC12, $242.77 (12%); $1,780.33 | table row | $2,023.10, sold out | correct |
| ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: $2,622.15 (sold out; last listed price); DEALECTRIC12, $314.65 (12%); $2,307.50 | table row | $2,622.15, sold out | correct |
| ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: $1,398.98 (sold out; last listed price); DEALECTRIC12, $167.87 (12%); $1,231.11 | table row | $1,398.98, sold out | correct |
| ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: $1,298.99 (sold out; last listed price); DEALECTRIC12, $155.87 (12%); $1,143.12 | table row | $1,298.99, sold out | correct |
| OSCAL PowerMax 3600 SE Portable Power Station: $1,299 (sold out; last listed price); RKNZF5TVK1F2, $129.90 (10%); $1,169.10 | table row | $1,299.00, sold out | correct |
| ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit: $849 (sold out; last listed price); DEALECTRIC10, $84.90 (10%); $764.10 | table row | $849.00, sold out | correct |
| ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: $863 (sold out; last listed price); DEALECTRIC10, $86.30 (10%); $776.70 | table row | $863.00, sold out | correct |
| ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: $813 (sold out; last listed price); DEALECTRIC10, $81.30 (10%); $731.70 | table row | $813.00, sold out | correct |
| ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: $731 (sold out; last listed price); DEALECTRIC10, $73.10 (10%); $657.90 | table row | $731.00, sold out | correct |
| ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: $681 (sold out; last listed price); DEALECTRIC10, $68.10 (10%); $612.90 | table row | $681.00, sold out | correct |
| ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: $548 (sold out; last listed price); DEALECTRIC10, $54.80 (10%); $493.20 | table row | $548.00, sold out | correct |
| ALLPOWERS R600 Portable Power Station: $219 (sold out; last listed price); DEALECTRIC10, $21.90 (10%); $197.10 | table row | $219.00, sold out | correct |
| ALLPOWERS SP033 200 W Foldable Solar Panel: $199 (sold out; last listed price); DEALECTRIC10, $19.90 (10%); $179.10 | table row | $199.00, sold out | correct |
| OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit: $2,799.98 (sold out; last listed price); RKNZF5TVK1F2, $279.99 (10%); $2,519.99 | table row | $2,799.98, sold out | correct |
| OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit: $2,499.98 (sold out; last listed price); RKNZF5TVK1F2, $249.99 (10%); $2,249.99 | table row | $2,499.98, sold out | correct |
| OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit: $2,269.98 (sold out; last listed price); RKNZF5TVK1F2, $226.99 (10%); $2,042.99 | table row | $2,269.98, sold out | correct |
| OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit: $1,969.98 (sold out; last listed price); RKNZF5TVK1F2, $196.99 (10%); $1,772.99 | table row | $1,969.98, sold out | correct |
| OSCAL PowerMax 6000 Portable Power Station: $1,799.99 (sold out; last listed price); RKNZF5TVK1F2, $179.99 (10%); $1,620 | table row | $1,799.99, sold out | correct |
| OSCAL PowerMax 1800 SE Portable Power Station: $479.98 (sold out; last listed price); RKNZF5TVK1F2, $47.99 (10%); $431.99 | table row | $479.98, sold out | correct |
| BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit: $4,895 (sold out; last listed price); DEALECTRIC, $244.75 (5%); $4,650.25 | table row | $4,895.00, sold out | correct |
| BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle: $4,498 (sold out; last listed price); DEALECTRIC, $224.90 (5%); $4,273.10 | table row | $4,498.00, sold out | correct |
| BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit: $3,998 (sold out; last listed price); DEALECTRIC, $199.90 (5%); $3,798.10 | table row | $3,998.00, sold out | correct |
| BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit: $3,598 (sold out; last listed price); DEALECTRIC, $179.90 (5%); $3,418.10 | table row | $3,598.00, sold out | correct |
| BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle: $3,398 (sold out; last listed price); DEALECTRIC, $169.90 (5%); $3,228.10 | table row | $3,398.00, sold out | correct |
| BLUETTI Apex 300 + B300K + 50A Cable Bundle: $2,928 (sold out; last listed price); DEALECTRIC, $146.40 (5%); $2,781.60 | table row | $2,928.00, sold out | correct |
| BLUETTI Apex 300 + 500 W Solar Panel Kit: $2,499 (sold out; last listed price); DEALECTRIC, $124.95 (5%); $2,374.05 | table row | $2,499.00, sold out | correct |
| BLUETTI Elite 400 + 2× 350 W Solar Panel Kit: $2,448 (sold out; last listed price); DEALECTRIC, $122.40 (5%); $2,325.60 | table row | 404 at the store | correct |
| BLUETTI Apex 300 + 2× 200 W Solar Panel Kit: $2,399 (sold out; last listed price); DEALECTRIC, $119.95 (5%); $2,279.05 | table row | $2,399.00, sold out | correct |
| BLUETTI Elite 400 + 500 W Solar Panel Kit: $2,349 (sold out; last listed price); DEALECTRIC, $117.45 (5%); $2,231.55 | table row | $2,349.00, sold out | correct |
| BLUETTI Apex 300 + 350 W Solar Panel Kit: $2,348 (sold out; last listed price); DEALECTRIC, $117.40 (5%); $2,230.60 | table row | $2,348.00, sold out | correct |
| BLUETTI Apex 300 + SolarX 4K Bundle: $2,299 (sold out; last listed price); DEALECTRIC, $114.95 (5%); $2,184.05 | table row | $2,299.00, sold out | correct |
| BLUETTI Apex 300 + Charger 2 + DC Hub Bundle: $2,299 (sold out; last listed price); DEALECTRIC, $114.95 (5%); $2,184.05 | table row | $2,299.00, sold out | correct |
| BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit: $2,148 (sold out; last listed price); DEALECTRIC, $107.40 (5%); $2,040.60 | table row | 404 at the store | correct |
| BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle: $2,148 (sold out; last listed price); DEALECTRIC, $107.40 (5%); $2,040.60 | table row | $2,148.00, sold out | correct |
| BLUETTI Elite 400 + 2× 200 W Solar Panel Kit: $2,099 (sold out; last listed price); DEALECTRIC, $104.95 (5%); $1,994.05 | table row | $2,099.00, sold out | correct |
| BLUETTI Elite 400 + 350 W Solar Panel Kit: $2,049 (sold out; last listed price); DEALECTRIC, $102.45 (5%); $1,946.55 | table row | $2,049.00, sold out | correct |
| BLUETTI Elite 400 + Charger 2 Bundle: $1,949 (sold out; last listed price); DEALECTRIC, $97.45 (5%); $1,851.55 | table row | $1,949.00, sold out | correct |
| BLUETTI Apex 300 + Hub D1 Bundle: $1,899 (sold out; last listed price); DEALECTRIC, $94.95 (5%); $1,804.05 | table row | $1,899.00, sold out | correct |
| BLUETTI Elite 400 + Charger 1 Bundle: $1,749 (sold out; last listed price); DEALECTRIC, $87.45 (5%); $1,661.55 | table row | $1,749.00, sold out | correct |
| BLUETTI Apex 300 Home Battery Backup: $1,699 (sold out; last listed price); DEALECTRIC, $84.95 (5%); $1,614.05 | table row | $1,699.00, sold out | correct |
| BLUETTI Elite 400 Portable Power Station: $1,599 (sold out; last listed price); DEALECTRIC, $79.95 (5%); $1,519.05 | table row | $1,599.00, sold out | correct |
| BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit: $1,498 (sold out; last listed price); DEALECTRIC, $74.90 (5%); $1,423.10 | table row | 404 at the store | correct |
| BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit: $1,448 (sold out; last listed price); DEALECTRIC, $72.40 (5%); $1,375.60 | table row | 404 at the store | correct |
| BLUETTI AC180 + 2× 200 W Solar Panel Kit: $1,249 (sold out; last listed price); DEALECTRIC, $62.45 (5%); $1,186.55 | table row | $1,249.00, sold out | correct |
| BLUETTI PV100 FX 100 W Flexible Solar Panel: $987 (sold out; last listed price); DEALECTRIC, $49.35 (5%); $937.65 | table row | $987.00, sold out | correct |
| BLUETTI AC200L Portable Power Station: $899 (sold out; last listed price); DEALECTRIC, $44.95 (5%); $854.05 | table row | $899.00, sold out | correct |
| BLUETTI AC180 + 200 W Solar Panel Kit: $899 (sold out; last listed price); DEALECTRIC, $44.95 (5%); $854.05 | table row | $899.00, sold out | correct |
| BLUETTI AC180 + Charger 2 Bundle: $899 (sold out; last listed price); DEALECTRIC, $44.95 (5%); $854.05 | table row | $899.00, sold out | correct |
| BLUETTI AC180 + 100 W Solar Panel Kit: $779 (sold out; last listed price); DEALECTRIC, $38.95 (5%); $740.05 | table row | $779.00, sold out | correct |
| FOSSiBOT F2400 Portable Power Station: $699 (sold out; last listed price); IMPALL, $34.95 (5%); $664.05 | table row | $699.00, sold out | correct |
| FOSSiBOT F1800 + 200 W Solar Generator Kit: $659 (sold out; last listed price); IMPALL, $32.95 (5%); $626.05 | table row | $659.00, sold out | correct |
| BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle: $6,099 (sold out; last listed price); DEALECTRIC, $304.95 (5%); $5,794.05 | table row | $6,099.00, sold out | correct |
| BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle: $5,899 (sold out; last listed price); DEALECTRIC, $294.95 (5%); $5,604.05 | table row | $5,899.00, sold out | correct |
| BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit: $5,724 (sold out; last listed price); DEALECTRIC, $286.20 (5%); $5,437.80 | table row | $5,724.00, sold out | correct |
| BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle: $5,599 (sold out; last listed price); DEALECTRIC, $279.95 (5%); $5,319.05 | table row | $5,599.00, sold out | correct |
| BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels: $5,499 (sold out; last listed price); DEALECTRIC, $274.95 (5%); $5,224.05 | table row | $5,499.00, sold out | correct |
| BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit: $4,599 (sold out; last listed price); DEALECTRIC, $229.95 (5%); $4,369.05 | table row | $4,599.00, sold out | correct |
| BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit: $4,399 (sold out; last listed price); DEALECTRIC, $219.95 (5%); $4,179.05 | table row | $4,399.00, sold out | correct |
| BLUETTI Apex 300 + B500K + Home Backup Kit Bundle: $4,099 (sold out; last listed price); DEALECTRIC, $204.95 (5%); $3,894.05 | table row | $4,099.00, sold out | correct |
| BLUETTI Apex 300 + B500K + SolarX 4K Bundle: $3,999 (sold out; last listed price); DEALECTRIC, $199.95 (5%); $3,799.05 | table row | $3,999.00, sold out | correct |
| BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle: $3,899 (sold out; last listed price); DEALECTRIC, $194.95 (5%); $3,704.05 | table row | $3,899.00, sold out | correct |
| BLUETTI Apex 300 + B500K Bundle: $3,799 (sold out; last listed price); DEALECTRIC, $189.95 (5%); $3,609.05 | table row | $3,799.00, sold out | correct |
| BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit: $3,499 (sold out; last listed price); DEALECTRIC, $174.95 (5%); $3,324.05 | table row | $3,499.00, sold out | correct |
| BLUETTI Apex 300 + B300K + Home Backup Kit: $3,399 (sold out; last listed price); DEALECTRIC, $169.95 (5%); $3,229.05 | table row | $3,399.00, sold out | correct |
| BLUETTI Apex 300 + B300K + SolarX 4K Bundle: $3,299 (sold out; last listed price); DEALECTRIC, $164.95 (5%); $3,134.05 | table row | $3,299.00, sold out | correct |
| BLUETTI Apex 300 + 2× 500 W Solar Panel Kit: $3,299 (sold out; last listed price); DEALECTRIC, $164.95 (5%); $3,134.05 | table row | $3,299.00, sold out | correct |
| BLUETTI Apex 300 + B300K + Hub D1 Bundle: $2,999 (sold out; last listed price); DEALECTRIC, $149.95 (5%); $2,849.05 | table row | $2,999.00, sold out | correct |
| BLUETTI Apex 300 + 3× 200 W Solar Panel Kit: $2,899 (sold out; last listed price); DEALECTRIC, $144.95 (5%); $2,754.05 | table row | $2,899.00, sold out | correct |
| BLUETTI Apex 300 + 2× 350 W Solar Panel Kit: $2,899 (sold out; last listed price); DEALECTRIC, $144.95 (5%); $2,754.05 | table row | $2,899.00, sold out | correct |
| BLUETTI Apex 300 + B300K Home Battery Backup Bundle: $2,799 (sold out; last listed price); DEALECTRIC, $139.95 (5%); $2,659.05 | table row | $2,799.00, sold out | correct |
| BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit: $1,018 (sold out; last listed price); DEALECTRIC, $50.90 (5%); $967.10 | table row | $1,018.00, sold out | correct |
| BLUETTI 2× AC180 Pack: $998 (sold out; last listed price); DEALECTRIC, $49.90 (5%); $948.10 | table row | $998.00, sold out | correct |
| BLUETTI AC180 Portable Power Station: $549 (sold out; last listed price); DEALECTRIC, $27.45 (5%); $521.55 | table row | $549.00, sold out | correct |
| BLUETTI Elite 10 + 100 W Solar Panel Kit: $368 (sold out; last listed price); DEALECTRIC, $18.40 (5%); $349.60 | table row | 404 at the store | correct |
| BLUETTI AC70: $359 (sold out; last listed price); DEALECTRIC, $17.95 (5%); $341.05 | table row | $359.00, sold out | correct |
| BLUETTI Elite 10 Mini Portable Power Station: $149.99 (sold out; last listed price); DEALECTRIC, $7.49 (5%); $142.50 | table row | $149.99, sold out | correct |
| Vatrer 1000W Pure Sine Wave Inverter 12V: $129.99 (sold out; last listed price); DEALECTRIC5, $6.49 (5%); $123.50 | table row | $129.99, sold out | correct |
| Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit: $1,199 (sold out; last listed price); no code applies; $1,199 | table row | $1,199.00, sold out | correct |
| Growatt HELIOS 3600 Portable Power Station: $1,599 (sold out; last listed price); no code applies; $1,599 | table row | $1,599.00, sold out | correct |
| Growatt 200 W Foldable Solar Panel: $199 (sold out; last listed price); no code applies; $199 | table row | $199.00, sold out | correct |
| Anker SOLIX F3800 Plus Portable Power Station: $2,999.99 (sold out; last listed price); no code applies; $2,999.99 | table row | as shown | correct |
| Mango Power E Home Backup and Portable Power Station: $1,499 (sold out; last listed price); no code applies; $1,499 | table row | $1,499.00, sold out | correct |
| EcoFlow DELTA 3 Ultra Portable Power Station: $1,499 (sold out; last listed price); no code applies; $1,499 | table row | $1,499.00, sold out | correct |
| VEVOR IC36 Portable Car Refrigerator with Ice Making Function: $305.90 (sold out; last listed price); no code applies; $305.90 | table row | as shown | correct |
| VEVOR T53 12V Car Refrigerator: $255.99 (sold out; last listed price); no code applies; $255.99 | table row | as shown | correct |
| EcoFlow DELTA 3 Solar Generator with 220 W Solar Panel: $869 (sold out; last listed price); no code applies; $869 | table row | $869.00, sold out | correct |
| EcoFlow DELTA 3800 Gen4 + 400 W Solar Panel: $2,499 (sold out; last listed price); no code applies; $2,499 | table row | $2,499.00, sold out | correct |
| ALLWEI PPS300-4 + 100 W Solar Panel Kit: $299 (sold out; last listed price); no code applies; $299 | table row | $299.00, sold out | correct |
| VEVOR CX50 50 L Wheeled 12V Portable Fridge Freezer: $198.99 (sold out; last listed price); no code applies; $198.99 | table row | as shown | correct |
| VEVOR C50 53-Quart Portable Car Refrigerator: $209.99 (sold out; last listed price); no code applies; $209.99 | table row | as shown | correct |
| VEVOR CX50 50 L Single-Zone Car Fridge with Wheels: $198.99 (sold out; last listed price); no code applies; $198.99 | table row | as shown | correct |
| EcoFlow TRAIL 300 DC Portable Power Station: $159 (sold out; last listed price); no code applies; $159 | table row | $159.00, sold out | correct |
| Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit: $1,349 (sold out; last listed price); no code applies; $1,349 | table row | $1,349.00, sold out | correct |
| Growatt HELIOS 3600 ×2 + Double Voltage Hub: $2,899 (sold out; last listed price); no code applies; $2,899 | table row | $2,899.00, sold out | correct |
| Mango Power E Solar Generator Kit Pro: $2,499 (sold out; last listed price); no code applies; $2,499 | table row | $2,499.00, sold out | correct |
| Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit: $1,048 (sold out; last listed price); no code applies; $1,048 | table row | $1,048.00, sold out | correct |
| EcoFlow DELTA Pro 3: $2,799 (sold out; last listed price); no code applies; $2,799 | table row | $2,799.00, sold out | correct |
| Anker SOLIX C300X DC + 60 W solar panel: $349.99 (sold out; last listed price); no code applies; $349.99 | table row | as shown | correct |
| Anker SOLIX F3000: $1,899.99 (sold out; last listed price); no code applies; $1,899.99 | table row | as shown | correct |
| EcoFlow DELTA 3 Ultra: $1,499 (sold out; last listed price); no code applies; $1,499 | table row | $1,499.00, sold out | correct |
| EcoFlow DELTA 3 Classic Solar Generator: $799 (sold out; last listed price); no code applies; $799 | table row | $799.00, sold out | correct |
| Anker SOLIX C300: $429.99 (sold out; last listed price); no code applies; $429.99 | table row | as shown | correct |
| EcoFlow DELTA 2 Max Solar Generator: $1,319 (sold out; last listed price); no code applies; $1,319 | table row | not read | **wrong (buy link)** |
| EcoFlow DELTA 3 Max Plus: $1,199 (sold out; last listed price); no code applies; $1,199 | table row | $1,199.00, sold out | correct |
| EcoFlow DELTA 3 Max Plus + 800W Alternator Charger: $1,499 (sold out; last listed price); no code applies; $1,499 | table row | $1,499.00, sold out | correct |
| EcoFlow DELTA 2 Max: $1,049 (sold out; last listed price); no code applies; $1,049 | table row | not read | **wrong (buy link)** |
| EcoFlow DELTA Pro 3: $2,799 (sold out; last listed price); no code applies; $2,799 | table row | $2,799.00, sold out | correct |
| VEVOR 200W Foldable Solar Panel with Frame: $129.90 (sold out; last listed price); no code applies; $129.90 | table row | as shown | correct |
| EcoFlow DELTA Pro Ultra: $4,399 (sold out; last listed price); no code applies; $4,399 | table row | $4,399.00, sold out | correct |
| VEVOR T60 12V Car Refrigerator: $292.99 (sold out; last listed price); no code applies; $292.99 | table row | as shown | correct |
| EcoFlow DELTA 3 Plus + 400 W Portable Solar Panel: $1,119 (sold out; last listed price); no code applies; $1,119 | table row | $1,119.00, sold out | correct |
| EcoFlow DELTA 3800 Gen4 + 4 × 160 W Solar Generator: $2,599 (sold out; last listed price); no code applies; $2,599 | table row | $2,599.00, sold out | **inconsistent (buy link)** |
| EcoFlow DELTA 3 Solar Kit + 2× 110 W: $879 (sold out; last listed price); no code applies; $879 | table row | $879.00, sold out | **inconsistent (buy link)** |
| EcoFlow DELTA 3 Max Solar Generator + 2× 220 W: $1,429 (sold out; last listed price); no code applies; $1,429 | table row | $1,429.00, sold out | **inconsistent (buy link)** |
| Anker SOLIX S5000 + Expansion Battery + 2× 400W Solar Panel: $7,699.99 (sold out; last listed price); no code applies; $7,699.99 | table row | $7,699.99, orderable | **inconsistent (buy link)** |
| EcoFlow RIVER 2: $219 (sold out; last listed price); no code applies; $219 | table row | $219.00, sold out | correct |
| EcoFlow RIVER 2 Max 500: $469 (sold out; last listed price); no code applies; $469 | table row | $469.00, sold out | correct |
| BougeRV JuiceGo 240Wh + 100 W solar panel kit: $299.99 (sold out; last listed price); no code applies; $299.99 | table row | $299.99, sold out | correct |
| Anker SOLIX C300 DC: $349.99 (sold out; last listed price); no code applies; $349.99 | table row | as shown | correct |
| EcoFlow 400W Portable: $699 (sold out; last listed price); no code applies; $699 | table row | not read | correct |
| Anker SOLIX PS400 Bifacial: $599.99 (sold out; last listed price); no code applies; $599.99 | table row | 404 at the store | correct |
| EcoFlow NextGen 220W Bifacial: $399 (sold out; last listed price); no code applies; $399 | table row | $399.00, sold out | correct |
| Anker SOLIX PS200 Bifacial: $399.99 (sold out; last listed price); no code applies; $399.99 | table row | 404 at the store | correct |
| Renogy 200 W 12 V N-Type Suitcase Kit: $322.99 (sold out; last listed price); no code applies; $322.99 | table row | $322.99, sold out | **inconsistent (buy link)** |
| EcoFlow NextGen 160W: $369 (sold out; last listed price); no code applies; $369 | table row | $369.00, sold out | correct |

### Findings

1. **wrong** · table row: Anker SOLIX C1000 Gen 2 Portable Power Station
   - Page: "$529.99 (pre-order, ships Feb 16, 2027)"
   - Store (17:50 UTC): $579.99 at Anker SOLIX, www.ankersolix.com/products/c1000-gen2. The shown $529.99 was the price before its December 15–28 Christmas sale ended.
   - Fix: $579.99 (pre-order, ships Feb 16, 2027) (and the same figure in the "Price after code" cell)
2. **wrong** · table row: Anker SOLIX C1000 Gen 2 + 100 W Bifacial Solar Panel
   - Page: "$709.99 (pre-order, ships Feb 16, 2027)"
   - Store (17:50 UTC): $799.99 at Anker SOLIX, www.ankersolix.com/products/c1000-gen2, option "C1000 Gen 2 + 100W Bifacial Solar Panel". The shown $709.99 was the price before its December 15–28 Christmas sale ended.
   - Fix: $799.99 (pre-order, ships Feb 16, 2027) (and the same figure in the "Price after code" cell)
3. **wrong** · table row: Anker SOLIX C2000 Gen 2
   - Page: "$949.99 (C2000 Gen 2 orders are scheduled to ship Feb 23, 2027)"
   - Store (17:50 UTC): $999.99 at Anker SOLIX, www.ankersolix.com/products/c2000-gen2. The shown $949.99 was the price before its December 15–28 Christmas sale ended.
   - Fix: $999.99 (C2000 Gen 2 orders are scheduled to ship Feb 23, 2027) (and the same figure in the "Price after code" cell)
4. **wrong** · table row: Anker SOLIX E10 + Power Dock
   - Page: "$14,198 (the E10 bundle ships in mid-January 2027)"
   - Store (17:51 UTC): $14,498 at Anker SOLIX, www.ankersolix.com/products/e10, "2*E10 (Power Module + 2× Battery) + Power Dock". The shown $14,198 was the price before its December 15–28 Christmas sale ended.
   - Fix: $14,498 (the E10 bundle ships in mid-January 2027) (and the same figure in the "Price after code" cell)
5. **wrong** · table row: Anker SOLIX E10
   - Page: "$6,199 (pre-order, ships mid-January 2027)"
   - Store (17:51 UTC): $6,499 at Anker SOLIX, www.ankersolix.com/products/e10, "E10 (Power Module + 2× Battery)". The shown $6,199 was the price before its December 15–28 Christmas sale ended.
   - Fix: $6,499 (pre-order, ships mid-January 2027) (and the same figure in the "Price after code" cell)
6. **wrong** · table row: Anker SOLIX S5000 Portable Power Station
   - Page: "$2,799.99 (pre-order, ships Apr 13, 2027)"
   - Store (17:52 UTC): $2,999.99 at Anker SOLIX, www.ankersolix.com/products/s5000-portable-power-station. The shown $2,799.99 was the price before its December 15–28 Christmas sale ended.
   - Fix: $2,999.99 (pre-order, ships Apr 13, 2027) (and the same figure in the "Price after code" cell)
7. **wrong** · table row: Anker SOLIX S2000 Portable Power Station
   - Page: "$749.99 (orders placed since Nov. 26 ship within 7–13 weeks)"
   - Store (17:52 UTC): Anker SOLIX now says "Orders placed on or after Dec. 28 will ship within 6-8 weeks." The Nov. 26 window (7–13 weeks) no longer applies to a new order. Price $749.99 is right. ankersolix.com/products/s2000-portable-power-station
   - Fix: $749.99 (orders placed since Dec. 28 ship within 6–8 weeks)
8. **wrong** · table row: EcoFlow RIVER 520 Gen4 Portable Power Station
   - Page: "$309 (pre-order, ships mid-January 2027)"
   - Store (17:55 UTC): The buy button reads "Sold Out" and the variant is unavailable; only the banner still says "Pre-order · Expected to ship mid-January 2027". us.ecoflow.com/products/river-520-gen-4?variant=67639190683721
   - Fix: $309 (sold out; last listed price)
9. **wrong** · table row: FOSSiBOT F1800 Portable Power Station
   - Page: "$409 (pre-order, ships no date given)"
   - Store (17:57 UTC): FOSSiBOT gives a date: "Pre-order · Restock expected on January 9, 2027 · Orders ship in the order received". us.fossibot.com/products/fossibot-f1800
   - Fix: $409 (pre-order, ships Jan 9, 2027)
10. **wrong** · table row: BLUETTI Elite 200 V2 Portable Power Station
   - Page: "$949 (the Elite 200 V2 is a pre-order that ships Jan 20, 2027)"
   - Store (18:04 UTC): "The Elite 200 V2 is expected to ship in late January for orders placed on or after Dec. 27 (PST)." bluettipower.com/products/elite-200-v2-portable-power-station
   - Fix: $949 (pre-order, ships late January 2027), as the page already says for the Elite 200 V2 + Charger bundles
11. **inconsistent** · table row: BLUETTI Elite 30 V2 rows (station; + 60 W kit; + 100 W kit)
   - Page: "$489.99 (pre-order, ships mid-February 2027)"
   - Store (18:21 UTC): The station row says early January and the two kit rows mid-February, but all three BLUETTI pages carry the same notice: "Deep Gray: Ships in mid-February. Light Gray: Ships in early January." The pages open on Blush Pink, for which no date is given. The date depends on the colour, not the kit.
   - Fix: (pre-order: Light Gray ships early January, Deep Gray mid-February 2027) on all three rows
12. **inconsistent** · table row: GEYOTO N1000 + S200 200 W Solar Generator Kit
   - Page: "$669.99 (pre-order, ships late January 2027)"
   - Store (18:48 UTC): GEYOTO's kit page and its N1000 with Jumper Cable page both hold the same notice ("Orders placed after December 20 are expected to ship in late January 2027") in an element that is hidden from the shopper; both show Add to Cart. The page marks the kit as a pre-order and says nothing for the jumper-cable unit.
   - Fix: Treat both rows alike: either both carry the late-January note or neither does.
13. **wrong** · table row, price after code: ALLWEI PPS2400 Portable Power Station
   - Page: "$879"
   - Store (18:25 UTC): $808.68 in ALLWEI's own cart: an automatic 8% comes off with no code (listed $879; the product page says "Extra 8% off, applied automatically in cart"). www.allweipower.com
   - Fix: $808.68 in the cart (automatic 8% off, no code needed)
14. **wrong** · table row, price after code: ALLWEI PPS2400 + 1 × 400 W Solar Kit
   - Page: "$1,279"
   - Store (18:50 UTC): $1,176.68 in ALLWEI's own cart: an automatic 8% comes off with no code (listed $1,279; the product page says "Extra 8% off, applied automatically in cart"). www.allweipower.com
   - Fix: $1,176.68 in the cart (automatic 8% off, no code needed)
15. **wrong** · table row, price after code: ALLWEI PPS2400 + 2 × 200 W Solar Kit
   - Page: "$1,479"
   - Store (18:36 UTC): $1,360.68 in ALLWEI's own cart: an automatic 8% comes off with no code (listed $1,479; the product page says "Extra 8% off, applied automatically in cart"). www.allweipower.com
   - Fix: $1,360.68 in the cart (automatic 8% off, no code needed)
16. **wrong** · table row, price after code: ALLWEI PPS600-1 Portable Power Station
   - Page: "$299"
   - Store (18:25 UTC): $275.08 in ALLWEI's own cart: an automatic 8% comes off with no code (listed $299; the product page says "Extra 8% off, applied automatically in cart"). www.allweipower.com
   - Fix: $275.08 in the cart (automatic 8% off, no code needed)
17. **wrong** · table row, price after code: Renogy 200W 12V Starter Solar Panel Kit
   - Page: "$229.99"
   - Store (18:50 UTC): $211.60: automatic 8% off in the cart ("Add to cart to see your final price"). www.renogy.com/products/200-watt-12-volt-solar-starter-kit
   - Fix: $211.60 in the cart (automatic 8% off in the cart, no code needed)
18. **wrong** · table row, price after code: Renogy 1000W 12V Pure Sine Wave Inverter
   - Page: "$175.99"
   - Store (18:35 UTC): $160.16: automatic 9% off in the cart. www.renogy.com/products/1000w-12v-pure-sine-wave-inverter
   - Fix: $160.16 in the cart (automatic 9% off in the cart, no code needed)
19. **wrong** · table row, price after code: EcoFlow DELTA 3 Classic
   - Page: "$529"
   - Store (18:27 UTC): $510: automatic $19 off in the cart; the product page prints "Final Price: $510". us.ecoflow.com/products/delta-3-classic-portable-power-station
   - Fix: $510 in the cart (automatic $19 off in the cart, no code needed)
20. **wrong** · table row, best tested code: EASYLONGER ES960 PRO CPAP Battery Backup
   - Page: "no code applies"
   - Store (18:25 UTC): EASYLONGER prints HOLIDAY10 (10% off) on its own site and the cart accepts it: -$28.04, total $252.44. www.easylonger.com
   - Fix: HOLIDAY10, $28.04 (10%); $252.44
21. **wrong** · table row, best tested code: EASYLONGER ES270 CPAP Travel Battery
   - Page: "no code applies"
   - Store (18:26 UTC): EASYLONGER prints HOLIDAY10 (10% off) on its own site and the cart accepts it: -$13.29, total $119.70. www.easylonger.com
   - Fix: HOLIDAY10, $13.29 (10%); $119.70
22. **wrong** · table row, buy link: EcoFlow DELTA 2 Max
   - Page: "https://dealectric.com/go/ecoflow-delta-2-max-station-only"
   - Store (17:55 UTC): us.ecoflow.com redirects the DELTA 2 Max address to the DELTA 3 Max page ($949, in stock), a different product.
   - Fix: no longer listed on us.ecoflow.com (no buy link), as the page does for the BLUETTI and Anker rows
23. **wrong** · table row, buy link: EcoFlow DELTA 2 Max Solar Generator
   - Page: "https://dealectric.com/go/ecoflow-delta-2-max-solar-generator"
   - Store (17:55 UTC): us.ecoflow.com redirects the DELTA 2 Max address to the DELTA 3 Max page (from $1,149, in stock), a different product.
   - Fix: no longer listed on us.ecoflow.com (no buy link), as the page does for the BLUETTI and Anker rows
24. **wrong** · table row, buy link: Anker SOLIX C1000 Gen 2 + 100 W Bifacial Solar Panel
   - Page: "https://dealectric.com/go/anker-solix-c1000-gen-2-plus-100-w-bifacial-solar-panel"
   - Store (17:50 UTC): The store page opens on the C1000 Gen 2 alone ("Go Without Solar", $579.99); Anker SOLIX replaces the linked variant 61894933905738 with 52743678394698.
   - Fix: Link the current variant of the C1000 Gen 2 + 100W bundle
25. **wrong** · table row, buy link: BougeRV CRX3 23QT 12V Portable Car Fridge Freezer
   - Page: "https://dealectric.com/go/bougerv-crx3-23qt-fridge-only"
   - Store (18:49 UTC): The store page opens on "Fridge+Battery" at $399.99, not the $219.99 "Fridge Only".
   - Fix: Add ?variant=51694981939416
26. **wrong** · table row, buy link: EcoFlow TRAIL 300 DC + 45 W solar panel
   - Page: "https://dealectric.com/go/ecoflow-trail-300-dc-plus-45-w-solar-panel"
   - Store (17:33 UTC): The store page opens on the TRAIL 200 DC at $119, not the TRAIL 300 DC + 45W kit.
   - Fix: Add ?variant=54590654808137
27. **inconsistent** · table row, buy link: EcoFlow DELTA 3800 Gen4 + 4 × 160 W Solar Generator
   - Page: "https://dealectric.com/go/ecoflow-delta-3800-gen4-plus-4-160-w-solar-generator"
   - Store (17:33 UTC): The sold-out kit has its own variant, but the link names none and the store page opens on DELTA 3800 Gen4 + 400W panel (also sold out).
   - Fix: Add ?variant=67651083599945
28. **inconsistent** · table row, buy link: EcoFlow DELTA 3 Solar Kit + 2× 110 W
   - Page: "https://dealectric.com/go/ecoflow-delta-3-solar-kit-plus-2-110-w"
   - Store (17:33 UTC): The sold-out kit has its own variant, but the link names none and the store page opens on the DELTA 3 alone at $629, in stock.
   - Fix: Add ?variant=54775448895561
29. **inconsistent** · table row, buy link: EcoFlow DELTA 3 Max Solar Generator + 2× 220 W
   - Page: "https://dealectric.com/go/ecoflow-delta-3-max-solar-generator-plus-2-220-w"
   - Store (17:33 UTC): The sold-out kit has its own variant, but the link names none and the store page opens on the 500W kit at $1,689, in stock.
   - Fix: Add ?variant=55486792499273
30. **inconsistent** · table row, buy link: Renogy 200 W 12 V N-Type Suitcase Kit
   - Page: "https://dealectric.com/go/renogy-200-w-12-v-n-type-suitcase-kit"
   - Store (17:33 UTC): The sold-out kit has its own variant, but the link names none and the store page opens on the 100W kit at $229.99, in stock.
   - Fix: Add ?variant=44583759446131
31. **inconsistent** · table row, buy link: Anker SOLIX S5000 + Expansion Battery + 2× 400W Solar Panel
   - Page: "https://dealectric.com/go/anker-solix-s5000-plus-expansion-battery-plus-2-400w-solar-panel"
   - Store (18:49 UTC): The link lands on the S5000 page with the station alone selected at $2,999.99 and orderable; the $7,699.99 bundle is not among the options shown there. "Sold out" is right for the bundle.
   - Fix: no longer listed on ankersolix.com (no buy link)
32. **inconsistent** · Amazon list
   - Page: "ALLPOWERS VOLIX P300 Portable Solar Generator with SE100 100W Folding Solar Panel"
   - Store (17:59 UTC): amazon.com/dp/B0GMW7MKDZ is titled "POWISER P300 Portable Solar Generator with 100W Solar Panel SE100", sold by GiarideDirect. Same model name, other brand on the listing.
   - Fix: POWISER P300 (ALLPOWERS VOLIX P300) + SE100 100W panel
33. **wrong** · short answer
   - Page: "the biggest discount confirmed at checkout is the ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit at $939.93"
   - Store (18:39 UTC): That kit saves $128.17 (12%). Also confirmed at checkout and in stock: ALLPOWERS R2500 V2 + SP039 600 W kit, $156.96 off (12%, $1,151.09), and BLUETTI 3× EnergyPro 6K + AT1, $771.50 off (5%, $14,658.50). Both rows are on this page.
   - Fix: one of the biggest percentage discounts confirmed at checkout, 12%, is … (or name the R2500 V2 + SP039 kit: 12%, $156.96 off)
34. **inconsistent** · short answer
   - Page: "10 of these 23 brands still have a sale running; still running today:"
   - Store (17:16 UTC): The list that follows names 4 brands (Euhomy, BougeRV, FOSSiBOT, Nature's Generator); the sale-dates table marks 10 as "on now".
   - Fix: … still running today, among others: (or list all ten)
35. **inconsistent** · line above the table
   - Page: "211 of the 376 power stations, solar kits and panels below"
   - Store (17:16 UTC): The page lists 340 table rows plus 22 Amazon products = 362. The 211 is right. The list also holds car fridges and inverters.
   - Fix: 211 of the 362 power stations, solar kits, panels, inverters and portable fridges below
36. **wrong** · short answer; sale column of all BougeRV rows; sale-dates table
   - Page: "Christmas Sale, no end date given: Up to 54% OFF (on now)"
   - Store (17:59 UTC): www.bougerv.com now runs "New Year, Fresh Trails UP TO 46% OFF … Dec 28-Jan 10 (PST)"; the Christmas sale is gone.
   - Fix: New Year, Fresh Trails, Dec 28–Jan 10: up to 46% off (on now)
37. **wrong** · short answer ("Nature's Generator no end date given"); sale column; sale-dates table
   - Page: "Power Up for 2027, no end date given: Get Up to 25% OFF! (on now)"
   - Store (17:59 UTC): The linked page gives dates: "Shop year-end deals from December 26–31, 2026", "HOLIDAY SALE DEC 23-31, 2026", "ENDS DECEMBER 31". naturesgenerator.com/pages/year-end-sale-2026
   - Fix: Year-end sale, until Dec 31: up to 25% off (on now)
38. **wrong** · sale column and sale-dates table
   - Page: "No sale on file for GEYOTO's US store (store sale banners last read 2026-12-29)."
   - Store (18:02 UTC): www.geyoto.com: "New Year Power Sale | Dec 29 – Jan 10 UP TO 48% OFF".
   - Fix: New Year Power Sale, Dec 29–Jan 10: up to 48% off (on now)
39. **wrong** · sale column and sale-dates table
   - Page: "No sale on file for ALLWEI's US store (store sale banners last read 2026-12-29)."
   - Store (18:02 UTC): www.allweipower.com: "Extra 8% off applied in cart · Accessories excluded"; the cart takes it off.
   - Fix: Extra 8% off applied in the cart, no end date read (on now)
40. **cnv** · table row: Tenergy T320 Portable Power Station
   - Page: "$225.99"
   - Store (17:52 UTC): power.tenergy.com answers curl (403) and Agent Chrome with a bot check, which was not attempted. The link target matches offers.json.
41. **cnv** · table row: Tenergy T600 Portable Power Station
   - Page: "$437.99"
   - Store (17:52 UTC): power.tenergy.com answers curl (403) and Agent Chrome with a bot check, which was not attempted. The link target matches offers.json.
42. **cnv** · OSCAL and Vatrer rows
   - Page: "RKNZF5TVK1F2"
   - Store (17:27 UTC): Every OSCAL product on the page (7) and the one Vatrer product are sold out, so RKNZF5TVK1F2 and Vatrer's DEALECTRIC5 cannot be cart-tested. The page shows them as last listed prices.
43. **cnv** · sold-out rows with no live listing
   - Page: "no longer listed on bluettipower.com"
   - Store (18:37 UTC): The last listed prices of 5 BLUETTI and 2 Anker SOLIX rows (all 404 at the store), the 2 EcoFlow DELTA 2 Max rows (redirected) and the S5000 bundle. "No longer listed" is right.

## lumix-shx1-anamorphic-desqueeze-autofocus-50mm

Checked 19: 19 correct, 0 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems. Lines below can cover several counted claims.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Astra 50 / 75 / 100 mm L-mount $849 | header, rows | $849.00 each, in stock | correct |
| AFFSRBFBO: -$67.92, $781.08 | header, rows | cart 18:01 on the 50 mm L: -$67.92, $781.08 | correct |
| Talon 50 / 35 / 75 mm $899.00 | rows | $899.00 each, orderable | correct |
| Three SIRUI buy links | rows, header | Astra listing; 75 and 100 mm open on the L variant; 50 mm opens on E, and the page says to select L | correct |
| Three Blazar links | rows | right lens each | correct |
| SIRUI Holiday Deals up to 80% | sale line | on the home page now | correct |
| Header pick and short answer name the same lens | header | same, in stock | correct |

## allpowers-r3500-sp039-solar-kit

Checked 16: 13 correct, 1 wrong, 1 internally inconsistent, 1 could not verify, 0 pick problems. Lines below can cover several counted claims.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Sold out | title, intro, stock line | unavailable | correct |
| $2,023.10, list $2,899 | code block, caveats | $2,023.10 / $2,899.00 | correct |
| DEALECTRIC12: $242.77, $1,780.33 | code block | 12% of $2,023.10; code passes today on two R2500 V2 kits | correct |
| DEALECTRIC10: $202.31, $1,820.79 | code block | 10%; code passes today on the R2500 V2 | correct |
| Station and panel ship separately | stock line | "Note 2: … shipped separately" | correct |
| Buy link | buy line | kit page, one-panel variant, DEALECTRIC12 applied | correct |
| R3500 alone $1,199 | caveats | still $1,199 (sold out) | correct |
| $1,798 total, $17.67 higher | caveats | arithmetic holds | correct |
| Two-panel version $2,562.15 | caveats | $2,622.15, sold out | **wrong** |
| DEALECTRIC12 cart-tested 2026-12-29 on this kit | caveats | code block says not tested on it | **internally inconsistent** |
| SP039 alone $599 on 2026-11-17 | caveats | past price | could not verify |

### Findings

1. **wrong** · caveats
   - Page: "ALLPOWERS sells a two-panel version of this kit at $2,562.15"
   - Store (17:20 UTC): iallpowers.com, variant "R3500+2PCS SP039 600W Solar Panel": $2,622.15 and sold out.
   - Fix: ALLPOWERS lists a two-panel version of this kit at $2,622.15, also sold out on 2026-12-30.
2. **inconsistent** · caveats, against the code block
   - Page: "with code DEALECTRIC12 (cart-tested 2026-12-29)"
   - Store (17:20 UTC): The code block on the same page says "Not yet cart-tested on this product"; the 12-29 pass was on the R2500 V2 + 2× SP037 kit. The kit is sold out, so it cannot be put in a cart.
   - Fix: The kit's last listed price was $2,023.10, or $1,780.33 with DEALECTRIC12's stated 12% off (code not tested on this kit).
3. **cnv** · caveats
   - Page: "the SP039 alone at $599"
   - Store (17:20 UTC): A dated past price (2026-11-17) that no live page shows any more.

## birdfy-cam-2-4k

Checked 8: 8 correct, 0 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems. Lines below can cover several counted claims.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $109.99, list $149.99 | code block | $109.99 / $149.99 | correct |
| DEALECTRIC10: -$10.99, $99 | title, code block | cart 18:00: -$10.99, $99.00 | correct |
| In stock | stock line | available | correct |
| Buy link | buy line | Birdfy Cam 2 4K | correct |
| 4K costs $27 more; $110 4K camera | linked page titles | $99 against $72 after code; $109.99 | correct |

```json
{
 "pages": [
  {
   "page": "bird-identification-cost-two-feeder-cameras-cam-plus",
   "checked": 42,
   "correct": 41,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "qidi-plus5",
   "checked": 13,
   "correct": 12,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "einstar-einscan-rigil-24gb",
   "checked": 10,
   "correct": 8,
   "wrong": 0,
   "inconsistent": 2,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "black-friday-power-station-deals",
   "checked": 1293,
   "correct": 1229,
   "wrong": 29,
   "inconsistent": 10,
   "cnv": 25,
   "pick": 0
  },
  {
   "page": "lumix-shx1-anamorphic-desqueeze-autofocus-50mm",
   "checked": 19,
   "correct": 19,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "allpowers-r3500-sp039-solar-kit",
   "checked": 16,
   "correct": 13,
   "wrong": 1,
   "inconsistent": 1,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "birdfy-cam-2-4k",
   "checked": 8,
   "correct": 8,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "bird-identification-cost-two-feeder-cameras-cam-plus",
   "verdict": "wrong",
   "where": "table row, Buy link (Kiwibit Beako Smart Bird Feeder Pro, Lifetime AI Included)",
   "quote": "https://dealectric.com/go/kiwibit-beako-smart-bird-feeder-pro-lifetime-ai-included",
   "store": "The link carries no variant, so kiwibit.com/products/beako-smart-bird-feeder-pro-with-solar-panel opens on \"AI by Subscription\" at $89.99, not the row's \"Lifetime AI Included\" ($139.99, variant 54445637402907, in stock). A shopper who adds to cart gets the version that needs an AI subscription.",
   "read_utc": "18:48",
   "fix": "Point the link at ?variant=54445637402907 (the plain Beako link already names its variant)."
  },
  {
   "page": "qidi-plus5",
   "verdict": "wrong",
   "where": "intro line under the title",
   "quote": "For ABS and ASA parts over 10 inches it is the least expensive printer with a 65 °C chamber.",
   "store": "QIDI's own US store sells two cheaper 65 °C-chamber printers that take parts over 10 in: Plus4 at $649 (305 × 305 × 280 mm, in stock) and Q2 at $449 (270 × 270 × 256 mm = 10.6 in, in stock). Plus5 is $699. Both are also in offers.json (qidi-plus4, qidi-q2). us.qidi3d.com/products/plus4-3d-printer, /products/qidi-q2",
   "read_utc": "18:20",
   "fix": "For ABS and ASA parts over 12 inches it is the least expensive printer with a 65 °C chamber that Dealectric lists; the Plus4 (12.0 in) is $649 and the Q2 (10.6 in) $449."
  },
  {
   "page": "einstar-einscan-rigil-24gb",
   "verdict": "inconsistent",
   "where": "code block",
   "quote": "took $50 off this product at $4,649, its price that day; $50 is the same terms worked out on the current $4,699",
   "store": "The cart shows subtotal $4,699.00, code -$50.00, total $4,649.00, so $4,649 is the after-code total, not the store price. The page itself verified $4,699 on 12-28, a day before this 12-29 test. (The 12-29 test itself cannot be re-read.) einstar.com/products/einscan-rigil, 24GB",
   "read_utc": "18:01",
   "fix": "last passed 2026-12-29: the store accepted the code and took $50 off this product at $4,699."
  },
  {
   "page": "einstar-einscan-rigil-24gb",
   "verdict": "inconsistent",
   "where": "code terms",
   "quote": "applied to the EINSTAR Vega only in the 2026-11-11 cart test",
   "store": "EINSTARSAS is accepted on the EinScan Rigil 24GB today (-$50.00), and the next lines of the page say it passed on this product.",
   "read_utc": "18:01",
   "fix": "EINSTARSAS — $50 off (Awin voucher for former ShareASale affiliates)."
  },
  {
   "page": "allpowers-r3500-sp039-solar-kit",
   "verdict": "wrong",
   "where": "caveats",
   "quote": "ALLPOWERS sells a two-panel version of this kit at $2,562.15",
   "store": "iallpowers.com, variant \"R3500+2PCS SP039 600W Solar Panel\": $2,622.15 and sold out.",
   "read_utc": "17:20",
   "fix": "ALLPOWERS lists a two-panel version of this kit at $2,622.15, also sold out on 2026-12-30."
  },
  {
   "page": "allpowers-r3500-sp039-solar-kit",
   "verdict": "inconsistent",
   "where": "caveats, against the code block",
   "quote": "with code DEALECTRIC12 (cart-tested 2026-12-29)",
   "store": "The code block on the same page says \"Not yet cart-tested on this product\"; the 12-29 pass was on the R2500 V2 + 2× SP037 kit. The kit is sold out, so it cannot be put in a cart.",
   "read_utc": "17:20",
   "fix": "The kit's last listed price was $2,023.10, or $1,780.33 with DEALECTRIC12's stated 12% off (code not tested on this kit)."
  },
  {
   "page": "allpowers-r3500-sp039-solar-kit",
   "verdict": "cnv",
   "where": "caveats",
   "quote": "the SP039 alone at $599",
   "store": "A dated past price (2026-11-17) that no live page shows any more.",
   "read_utc": "17:20",
   "fix": ""
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: Anker SOLIX C1000 Gen 2 Portable Power Station",
   "quote": "$529.99 (pre-order, ships Feb 16, 2027)",
   "store": "$579.99 at Anker SOLIX, www.ankersolix.com/products/c1000-gen2. The shown $529.99 was the price before its December 15–28 Christmas sale ended.",
   "read_utc": "17:50",
   "fix": "$579.99 (pre-order, ships Feb 16, 2027) (and the same figure in the \"Price after code\" cell)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: Anker SOLIX C1000 Gen 2 + 100 W Bifacial Solar Panel",
   "quote": "$709.99 (pre-order, ships Feb 16, 2027)",
   "store": "$799.99 at Anker SOLIX, www.ankersolix.com/products/c1000-gen2, option \"C1000 Gen 2 + 100W Bifacial Solar Panel\". The shown $709.99 was the price before its December 15–28 Christmas sale ended.",
   "read_utc": "17:50",
   "fix": "$799.99 (pre-order, ships Feb 16, 2027) (and the same figure in the \"Price after code\" cell)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: Anker SOLIX C2000 Gen 2",
   "quote": "$949.99 (C2000 Gen 2 orders are scheduled to ship Feb 23, 2027)",
   "store": "$999.99 at Anker SOLIX, www.ankersolix.com/products/c2000-gen2. The shown $949.99 was the price before its December 15–28 Christmas sale ended.",
   "read_utc": "17:50",
   "fix": "$999.99 (C2000 Gen 2 orders are scheduled to ship Feb 23, 2027) (and the same figure in the \"Price after code\" cell)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: Anker SOLIX E10 + Power Dock",
   "quote": "$14,198 (the E10 bundle ships in mid-January 2027)",
   "store": "$14,498 at Anker SOLIX, www.ankersolix.com/products/e10, \"2*E10 (Power Module + 2× Battery) + Power Dock\". The shown $14,198 was the price before its December 15–28 Christmas sale ended.",
   "read_utc": "17:51",
   "fix": "$14,498 (the E10 bundle ships in mid-January 2027) (and the same figure in the \"Price after code\" cell)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: Anker SOLIX E10",
   "quote": "$6,199 (pre-order, ships mid-January 2027)",
   "store": "$6,499 at Anker SOLIX, www.ankersolix.com/products/e10, \"E10 (Power Module + 2× Battery)\". The shown $6,199 was the price before its December 15–28 Christmas sale ended.",
   "read_utc": "17:51",
   "fix": "$6,499 (pre-order, ships mid-January 2027) (and the same figure in the \"Price after code\" cell)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: Anker SOLIX S5000 Portable Power Station",
   "quote": "$2,799.99 (pre-order, ships Apr 13, 2027)",
   "store": "$2,999.99 at Anker SOLIX, www.ankersolix.com/products/s5000-portable-power-station. The shown $2,799.99 was the price before its December 15–28 Christmas sale ended.",
   "read_utc": "17:52",
   "fix": "$2,999.99 (pre-order, ships Apr 13, 2027) (and the same figure in the \"Price after code\" cell)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: Anker SOLIX S2000 Portable Power Station",
   "quote": "$749.99 (orders placed since Nov. 26 ship within 7–13 weeks)",
   "store": "Anker SOLIX now says \"Orders placed on or after Dec. 28 will ship within 6-8 weeks.\" The Nov. 26 window (7–13 weeks) no longer applies to a new order. Price $749.99 is right. ankersolix.com/products/s2000-portable-power-station",
   "read_utc": "17:52",
   "fix": "$749.99 (orders placed since Dec. 28 ship within 6–8 weeks)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: EcoFlow RIVER 520 Gen4 Portable Power Station",
   "quote": "$309 (pre-order, ships mid-January 2027)",
   "store": "The buy button reads \"Sold Out\" and the variant is unavailable; only the banner still says \"Pre-order · Expected to ship mid-January 2027\". us.ecoflow.com/products/river-520-gen-4?variant=67639190683721",
   "read_utc": "17:55",
   "fix": "$309 (sold out; last listed price)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: FOSSiBOT F1800 Portable Power Station",
   "quote": "$409 (pre-order, ships no date given)",
   "store": "FOSSiBOT gives a date: \"Pre-order · Restock expected on January 9, 2027 · Orders ship in the order received\". us.fossibot.com/products/fossibot-f1800",
   "read_utc": "17:57",
   "fix": "$409 (pre-order, ships Jan 9, 2027)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row: BLUETTI Elite 200 V2 Portable Power Station",
   "quote": "$949 (the Elite 200 V2 is a pre-order that ships Jan 20, 2027)",
   "store": "\"The Elite 200 V2 is expected to ship in late January for orders placed on or after Dec. 27 (PST).\" bluettipower.com/products/elite-200-v2-portable-power-station",
   "read_utc": "18:04",
   "fix": "$949 (pre-order, ships late January 2027), as the page already says for the Elite 200 V2 + Charger bundles"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row: BLUETTI Elite 30 V2 rows (station; + 60 W kit; + 100 W kit)",
   "quote": "$489.99 (pre-order, ships mid-February 2027)",
   "store": "The station row says early January and the two kit rows mid-February, but all three BLUETTI pages carry the same notice: \"Deep Gray: Ships in mid-February. Light Gray: Ships in early January.\" The pages open on Blush Pink, for which no date is given. The date depends on the colour, not the kit.",
   "read_utc": "18:21",
   "fix": "(pre-order: Light Gray ships early January, Deep Gray mid-February 2027) on all three rows"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row: GEYOTO N1000 + S200 200 W Solar Generator Kit",
   "quote": "$669.99 (pre-order, ships late January 2027)",
   "store": "GEYOTO's kit page and its N1000 with Jumper Cable page both hold the same notice (\"Orders placed after December 20 are expected to ship in late January 2027\") in an element that is hidden from the shopper; both show Add to Cart. The page marks the kit as a pre-order and says nothing for the jumper-cable unit.",
   "read_utc": "18:48",
   "fix": "Treat both rows alike: either both carry the late-January note or neither does."
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, price after code: ALLWEI PPS2400 Portable Power Station",
   "quote": "$879",
   "store": "$808.68 in ALLWEI's own cart: an automatic 8% comes off with no code (listed $879; the product page says \"Extra 8% off, applied automatically in cart\"). www.allweipower.com",
   "read_utc": "18:25",
   "fix": "$808.68 in the cart (automatic 8% off, no code needed)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, price after code: ALLWEI PPS2400 + 1 × 400 W Solar Kit",
   "quote": "$1,279",
   "store": "$1,176.68 in ALLWEI's own cart: an automatic 8% comes off with no code (listed $1,279; the product page says \"Extra 8% off, applied automatically in cart\"). www.allweipower.com",
   "read_utc": "18:50",
   "fix": "$1,176.68 in the cart (automatic 8% off, no code needed)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, price after code: ALLWEI PPS2400 + 2 × 200 W Solar Kit",
   "quote": "$1,479",
   "store": "$1,360.68 in ALLWEI's own cart: an automatic 8% comes off with no code (listed $1,479; the product page says \"Extra 8% off, applied automatically in cart\"). www.allweipower.com",
   "read_utc": "18:36",
   "fix": "$1,360.68 in the cart (automatic 8% off, no code needed)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, price after code: ALLWEI PPS600-1 Portable Power Station",
   "quote": "$299",
   "store": "$275.08 in ALLWEI's own cart: an automatic 8% comes off with no code (listed $299; the product page says \"Extra 8% off, applied automatically in cart\"). www.allweipower.com",
   "read_utc": "18:25",
   "fix": "$275.08 in the cart (automatic 8% off, no code needed)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, price after code: Renogy 200W 12V Starter Solar Panel Kit",
   "quote": "$229.99",
   "store": "$211.60: automatic 8% off in the cart (\"Add to cart to see your final price\"). www.renogy.com/products/200-watt-12-volt-solar-starter-kit",
   "read_utc": "18:50",
   "fix": "$211.60 in the cart (automatic 8% off in the cart, no code needed)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, price after code: Renogy 1000W 12V Pure Sine Wave Inverter",
   "quote": "$175.99",
   "store": "$160.16: automatic 9% off in the cart. www.renogy.com/products/1000w-12v-pure-sine-wave-inverter",
   "read_utc": "18:35",
   "fix": "$160.16 in the cart (automatic 9% off in the cart, no code needed)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, price after code: EcoFlow DELTA 3 Classic",
   "quote": "$529",
   "store": "$510: automatic $19 off in the cart; the product page prints \"Final Price: $510\". us.ecoflow.com/products/delta-3-classic-portable-power-station",
   "read_utc": "18:27",
   "fix": "$510 in the cart (automatic $19 off in the cart, no code needed)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, best tested code: EASYLONGER ES960 PRO CPAP Battery Backup",
   "quote": "no code applies",
   "store": "EASYLONGER prints HOLIDAY10 (10% off) on its own site and the cart accepts it: -$28.04, total $252.44. www.easylonger.com",
   "read_utc": "18:25",
   "fix": "HOLIDAY10, $28.04 (10%); $252.44"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, best tested code: EASYLONGER ES270 CPAP Travel Battery",
   "quote": "no code applies",
   "store": "EASYLONGER prints HOLIDAY10 (10% off) on its own site and the cart accepts it: -$13.29, total $119.70. www.easylonger.com",
   "read_utc": "18:26",
   "fix": "HOLIDAY10, $13.29 (10%); $119.70"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, buy link: EcoFlow DELTA 2 Max",
   "quote": "https://dealectric.com/go/ecoflow-delta-2-max-station-only",
   "store": "us.ecoflow.com redirects the DELTA 2 Max address to the DELTA 3 Max page ($949, in stock), a different product.",
   "read_utc": "17:55",
   "fix": "no longer listed on us.ecoflow.com (no buy link), as the page does for the BLUETTI and Anker rows"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, buy link: EcoFlow DELTA 2 Max Solar Generator",
   "quote": "https://dealectric.com/go/ecoflow-delta-2-max-solar-generator",
   "store": "us.ecoflow.com redirects the DELTA 2 Max address to the DELTA 3 Max page (from $1,149, in stock), a different product.",
   "read_utc": "17:55",
   "fix": "no longer listed on us.ecoflow.com (no buy link), as the page does for the BLUETTI and Anker rows"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, buy link: Anker SOLIX C1000 Gen 2 + 100 W Bifacial Solar Panel",
   "quote": "https://dealectric.com/go/anker-solix-c1000-gen-2-plus-100-w-bifacial-solar-panel",
   "store": "The store page opens on the C1000 Gen 2 alone (\"Go Without Solar\", $579.99); Anker SOLIX replaces the linked variant 61894933905738 with 52743678394698.",
   "read_utc": "17:50",
   "fix": "Link the current variant of the C1000 Gen 2 + 100W bundle"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, buy link: BougeRV CRX3 23QT 12V Portable Car Fridge Freezer",
   "quote": "https://dealectric.com/go/bougerv-crx3-23qt-fridge-only",
   "store": "The store page opens on \"Fridge+Battery\" at $399.99, not the $219.99 \"Fridge Only\".",
   "read_utc": "18:49",
   "fix": "Add ?variant=51694981939416"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row, buy link: EcoFlow TRAIL 300 DC + 45 W solar panel",
   "quote": "https://dealectric.com/go/ecoflow-trail-300-dc-plus-45-w-solar-panel",
   "store": "The store page opens on the TRAIL 200 DC at $119, not the TRAIL 300 DC + 45W kit.",
   "read_utc": "17:33",
   "fix": "Add ?variant=54590654808137"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row, buy link: EcoFlow DELTA 3800 Gen4 + 4 × 160 W Solar Generator",
   "quote": "https://dealectric.com/go/ecoflow-delta-3800-gen4-plus-4-160-w-solar-generator",
   "store": "The sold-out kit has its own variant, but the link names none and the store page opens on DELTA 3800 Gen4 + 400W panel (also sold out).",
   "read_utc": "17:33",
   "fix": "Add ?variant=67651083599945"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row, buy link: EcoFlow DELTA 3 Solar Kit + 2× 110 W",
   "quote": "https://dealectric.com/go/ecoflow-delta-3-solar-kit-plus-2-110-w",
   "store": "The sold-out kit has its own variant, but the link names none and the store page opens on the DELTA 3 alone at $629, in stock.",
   "read_utc": "17:33",
   "fix": "Add ?variant=54775448895561"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row, buy link: EcoFlow DELTA 3 Max Solar Generator + 2× 220 W",
   "quote": "https://dealectric.com/go/ecoflow-delta-3-max-solar-generator-plus-2-220-w",
   "store": "The sold-out kit has its own variant, but the link names none and the store page opens on the 500W kit at $1,689, in stock.",
   "read_utc": "17:33",
   "fix": "Add ?variant=55486792499273"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row, buy link: Renogy 200 W 12 V N-Type Suitcase Kit",
   "quote": "https://dealectric.com/go/renogy-200-w-12-v-n-type-suitcase-kit",
   "store": "The sold-out kit has its own variant, but the link names none and the store page opens on the 100W kit at $229.99, in stock.",
   "read_utc": "17:33",
   "fix": "Add ?variant=44583759446131"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row, buy link: Anker SOLIX S5000 + Expansion Battery + 2× 400W Solar Panel",
   "quote": "https://dealectric.com/go/anker-solix-s5000-plus-expansion-battery-plus-2-400w-solar-panel",
   "store": "The link lands on the S5000 page with the station alone selected at $2,999.99 and orderable; the $7,699.99 bundle is not among the options shown there. \"Sold out\" is right for the bundle.",
   "read_utc": "18:49",
   "fix": "no longer listed on ankersolix.com (no buy link)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "Amazon list",
   "quote": "ALLPOWERS VOLIX P300 Portable Solar Generator with SE100 100W Folding Solar Panel",
   "store": "amazon.com/dp/B0GMW7MKDZ is titled \"POWISER P300 Portable Solar Generator with 100W Solar Panel SE100\", sold by GiarideDirect. Same model name, other brand on the listing.",
   "read_utc": "17:59",
   "fix": "POWISER P300 (ALLPOWERS VOLIX P300) + SE100 100W panel"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "the biggest discount confirmed at checkout is the ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit at $939.93",
   "store": "That kit saves $128.17 (12%). Also confirmed at checkout and in stock: ALLPOWERS R2500 V2 + SP039 600 W kit, $156.96 off (12%, $1,151.09), and BLUETTI 3× EnergyPro 6K + AT1, $771.50 off (5%, $14,658.50). Both rows are on this page.",
   "read_utc": "18:39",
   "fix": "one of the biggest percentage discounts confirmed at checkout, 12%, is … (or name the R2500 V2 + SP039 kit: 12%, $156.96 off)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "short answer",
   "quote": "10 of these 23 brands still have a sale running; still running today:",
   "store": "The list that follows names 4 brands (Euhomy, BougeRV, FOSSiBOT, Nature's Generator); the sale-dates table marks 10 as \"on now\".",
   "read_utc": "17:16",
   "fix": "… still running today, among others: (or list all ten)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "line above the table",
   "quote": "211 of the 376 power stations, solar kits and panels below",
   "store": "The page lists 340 table rows plus 22 Amazon products = 362. The 211 is right. The list also holds car fridges and inverters.",
   "read_utc": "17:16",
   "fix": "211 of the 362 power stations, solar kits, panels, inverters and portable fridges below"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "short answer; sale column of all BougeRV rows; sale-dates table",
   "quote": "Christmas Sale, no end date given: Up to 54% OFF (on now)",
   "store": "www.bougerv.com now runs \"New Year, Fresh Trails UP TO 46% OFF … Dec 28-Jan 10 (PST)\"; the Christmas sale is gone.",
   "read_utc": "17:59",
   "fix": "New Year, Fresh Trails, Dec 28–Jan 10: up to 46% off (on now)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "short answer (\"Nature's Generator no end date given\"); sale column; sale-dates table",
   "quote": "Power Up for 2027, no end date given: Get Up to 25% OFF! (on now)",
   "store": "The linked page gives dates: \"Shop year-end deals from December 26–31, 2026\", \"HOLIDAY SALE DEC 23-31, 2026\", \"ENDS DECEMBER 31\". naturesgenerator.com/pages/year-end-sale-2026",
   "read_utc": "17:59",
   "fix": "Year-end sale, until Dec 31: up to 25% off (on now)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "sale column and sale-dates table",
   "quote": "No sale on file for GEYOTO's US store (store sale banners last read 2026-12-29).",
   "store": "www.geyoto.com: \"New Year Power Sale | Dec 29 – Jan 10 UP TO 48% OFF\".",
   "read_utc": "18:02",
   "fix": "New Year Power Sale, Dec 29–Jan 10: up to 48% off (on now)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "sale column and sale-dates table",
   "quote": "No sale on file for ALLWEI's US store (store sale banners last read 2026-12-29).",
   "store": "www.allweipower.com: \"Extra 8% off applied in cart · Accessories excluded\"; the cart takes it off.",
   "read_utc": "18:02",
   "fix": "Extra 8% off applied in the cart, no end date read (on now)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row: Tenergy T320 Portable Power Station",
   "quote": "$225.99",
   "store": "power.tenergy.com answers curl (403) and Agent Chrome with a bot check, which was not attempted. The link target matches offers.json.",
   "read_utc": "17:52",
   "fix": ""
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row: Tenergy T600 Portable Power Station",
   "quote": "$437.99",
   "store": "power.tenergy.com answers curl (403) and Agent Chrome with a bot check, which was not attempted. The link target matches offers.json.",
   "read_utc": "17:52",
   "fix": ""
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "OSCAL and Vatrer rows",
   "quote": "RKNZF5TVK1F2",
   "store": "Every OSCAL product on the page (7) and the one Vatrer product are sold out, so RKNZF5TVK1F2 and Vatrer's DEALECTRIC5 cannot be cart-tested. The page shows them as last listed prices.",
   "read_utc": "17:27",
   "fix": ""
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "sold-out rows with no live listing",
   "quote": "no longer listed on bluettipower.com",
   "store": "The last listed prices of 5 BLUETTI and 2 Anker SOLIX rows (all 404 at the store), the 2 EcoFlow DELTA 2 Max rows (redirected) and the S5000 bundle. \"No longer listed\" is right.",
   "read_utc": "18:37",
   "fix": ""
  }
 ]
}
```
