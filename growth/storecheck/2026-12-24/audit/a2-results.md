# Audit a2 results, 2026-12-26

Reads 06:56 to 07:32 UTC, US exit, USD. Codes were tested in store checkouts with no details entered. No /go/ link was followed.

## [reuse-phone-adapter-for-2-metre-3d-scans](https://dealectric.com/reuse-phone-adapter-for-2-metre-3d-scans)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Lynx Standard US/CA $230 | header, table, prose, sources | $230.00, variant 40564636254277 | correct |
| $215 with Save15, saves $15 | header, table | checkout: SAVE15 -$15.00, $215.00 | correct |
| Lynx Standard orderable for US/CA | header, table | available, Add to cart | correct |
| Ferret Pro $359 | table, sources | $359.00, Add To Cart | correct |
| Ferret Pro $341.05 with CREAFF5-US | table | checkout: CREAFF5-US -$17.95 on $359.00 = $341.05 | correct |
| RANGE 3 Pro $436 | table, sources | $436.00, available | correct |
| RANGE 3 Pro $427.28 with SAS07, saves $8.72 | table | checkout: SAS07 -$8.72, $427.28 | correct |
| Ferret SE $299 | table, sources | $299.00, Add To Cart | correct |
| Ferret SE $284.05 with CREAFF5-US | table | same code passed at 5% on the Ferret Pro; 5% off $299 = $284.05 (computed, not carted separately) | correct |
| Lynx sale ends Dec 30, 2026 10:00 UTC | prose | "Ends Dec 30 · 10:00 UTC" on the product page | correct |
| 3DMakerpro Christmas Sale until Dec 30, up to 50% off | sales line | "December 18-30 ... Up to 50% off" | correct |
| Creality Christmas Sale, up to 45% off | sales line | same banner on store.creality.com | correct |
| Reuse the Mole Connect with the Lynx Cable only kit (kit has to be bought) | short answer, use table, prose | Connect for Lynx: Cable only $39.00, SOLD OUT; Android and iOS kits also sold out | pick problem |
| Smart Grip is a separate accessory, link lands on it | sources | Smart Grip product page, right product | correct |
| Link: /go/ Lynx | header, table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed), via /discount/Save15 | correct |
| Link: /go/ Ferret Pro | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ Ferret SE | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ RANGE 3 Pro | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Links: four product-name pages | table | all 200, right product | correct |
| Link: Connect for Lynx | sources | right product page | correct |
| Structure: discount attached by the Lynx link | table | link goes through /discount/Save15 | correct |

The Ferret SE code price is computed from the same code passing on the Ferret Pro. Sources were opened only where they carry a price, stock or accessory claim.

**Finding 1: pick, short answer**

- Page text: "Reuse your Mole Connect phone adapter with the 3DMakerpro Lynx Standard and the Lynx cable kit."
- Store: Connect for Lynx: Cable only ($39.00) sold out, Android and iOS kits also sold out. The Lynx Standard itself is available at $230. https://store.3dmakerpro.com/products/connect-for-lynx
- Read: 06:59 UTC
- Fix: Reuse your Mole Connect phone adapter with the 3DMakerpro Lynx Standard and the Lynx cable kit, which 3DMakerpro's US store shows as sold out (checked 2026-12-26). Until it is back, the Creality Ferret Pro is the 2-metre scanner here with its phone kit in the box.

## [which-longer-3d-printer-to-buy](https://dealectric.com/which-longer-3d-printer-to-buy)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| LK10 Plus $379.99 | header, table, prose | $379.99, variant 53261432127851 | correct |
| LK10 Plus $359.99 at checkout | header, table, prose, sources | checkout: SPEND $299, GET $20 OFF -$20.00 on $379.99 | correct |
| LK10 Plus orderable | table | available, Add to cart | correct |
| LK10 $299.99 | table, prose, sources | $299.99 | correct |
| LK10 $279.99 at checkout | table, prose, sources | checkout total $279.99 | correct |
| LK10 orderable | table | available | correct |
| LK5 Pro $269.99 | table, prose | $269.99 | correct |
| LK5 Pro orderable, dual-blower version | table | available; listing says "with upgraded dual blower kit" | correct |
| 3D Touch 3.1 kit $46.99 | table, prose | $46.99 | correct |
| 3D Touch 3.1 kit orderable separately | table | available | correct |
| $359.99 - $279.99 = $80 | prose | sum right on live prices | correct |
| $269.99 + $46.99 = $316.98 | prose | sum right on live prices | correct |
| Offer runs through January 4, 2027 | prose, sources | "The promotion ends on Jan.4, 2027" | correct |
| LK5 Pro falls below the $299 threshold | prose | $269.99 < $299 | correct |
| LK5 Pro is the lowest listed price of the three | use table | $269.99 vs $299.99 and $379.99 | correct |
| LK4 X sold out | not recommended, sources | sold out | correct |
| LK4, LK4 Pro, LK1, Cube 2, Orange 4K, Orange 30 sold out | not recommended, sources | all sold out in /collections/3d-printer | correct |
| US Orange 10 sold out | not recommended, sources | US variant unavailable | correct |
| Store sales line for LONGER | sales line | one Christmas sale, ends Jan 4, 2027; the page lists it twice with two different end notes | internally inconsistent |
| Link: /go/ LK10 Plus | header, table | 302 to longer.net/cart/53261432127851:1 (LK10 Plus in the cart) | correct |
| Link: /go/ LK10 | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ LK5 Pro | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ 3D Touch kit | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Links: four product-name pages | table | all 200, right product | correct |

**Finding 1: inconsistent, sales line**

- Page text: "LONGER: 2026 Christmas Sales, until Jan 4: Save Up to $2048 Off (on now); Christmas Sales, no end date given: Save Up to $2048 Off (on now)"
- Store: One Christmas sale, "The promotion ends on Jan.4, 2027". https://www.longer.net/pages/christmas-sale
- Read: 07:30 UTC
- Fix: LONGER: 2026 Christmas Sales, until Jan 4: Save Up to $2048 Off (on now)

## [best-portable-power-station-2400w-output](https://dealectric.com/best-portable-power-station-2400w-output)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Elite 200 V2 $949 | header, table, use table | US$949.00 | correct |
| Elite 200 V2 $901.55 with DEALECTRIC, saves $47.45 | header, table, prose | checkout: -$47.45, $901.55 | correct |
| Elite 200 V2 ships Jan 20, 2027 | header, short answer, table, sources | "expected to ship on January 20 for orders placed on or after Dec. 13" | correct |
| Growatt INFINITY 2000 PRO $799 | header, table, prose | $799.00 (us.growattstore.com) | correct |
| Growatt available / ships now | header, table, use table | available, ADD TO CART, US local warehouse, no delay notice | correct |
| Growatt extra batteries sold out | table, use table, sources | both extra batteries unavailable | correct |
| DELTA 3 Max $949 | table, prose, sources | USD $949 | correct |
| DELTA 3 Max ships now | table, use table, sources | available, 1-Day Delivery; "In Stock & Ready to Ship" | correct |
| Elite 300 $1,299 | table, use table | US$1,299.00 | correct |
| Elite 300 $1,234.05 with DEALECTRIC, saves $64.95 | table, prose | checkout: -$64.95, $1,234.05 | correct |
| Elite 300 ships early February | table, use table, sources | "Ships starting early February (in order of purchase)" | correct |
| Dabbsson 3000L $962, ships now | alternative line | $962.00, In Stock, delivery Jan 8 | correct |
| DBS2100 Pro $799 | table | $799.00, Dabbsson-US (Amazon also shows "Save 8% at checkout", not on our page) | correct |
| DBS2100 Pro in stock, sold by Dabbsson-US | table, not recommended | In Stock, Shipper / Seller Dabbsson-US | correct |
| DBS2100 Pro delivery Dec 16 | table, sources | FREE delivery Wednesday, January 6 | wrong |
| C2000 Gen 2 $999.99 | table, prose | $999.99 (was $1,199.99) | correct |
| C2000 Gen 2 ships Apr 7, 2027 | table, prose, use table, sources | orders on or after December 24th ship within 5-8 weeks | wrong |
| C2000 Gen 2 orders since Dec. 1 ship within 8-15 weeks | table price cell | notice replaced: December 24th, 5-8 weeks | wrong |
| F2000LFP $599 at Pecron | table, prose, sources | listed $599.00 (sold out) | correct |
| F2000LFP available at Pecron | table, sources | station and both kits sold out, NOTIFY ME WHEN AVAILABLE | wrong |
| F2000LFP solar kits sold out | table, sources | both unavailable | correct |
| F2000LFP $599 on Amazon | prose | no F2000LFP listing in two Amazon searches; page gives no Amazon link | could not verify |
| FOSSiBOT F2400 sold out, last $699, list $1,499 | prose | unavailable, 699 / 1499 | correct |
| ALLPOWERS R2500 V2 $699, ships now | prose | $699.00, Add to cart; the pre-order notes on the page belong to add-on panels | correct |
| R2500 V2 $664.05 after Welcome Offer | prose | checkout: -$34.95 on $699.00 = $664.05 | correct |
| ALLPOWERS S2000 Pro ships now | prose | available, Add to cart | correct |
| AC200L listed by BLUETTI as discontinued | prose | product page opens with no offer; could not find it named on a discontinued list | could not verify |
| DELTA 2 Max not sold at Amazon or EcoFlow | prose | both product URLs now redirect to the DELTA 3 Max | correct |
| Elite 300 has the longest run; DBS2100 Pro second-largest battery here | use table, not recommended | 3,014 Wh, then 2,150 Wh among the rows | correct |
| Anker E10 sale: up to $2,767 in free gifts | sales line | banner now "Up to $2,717 in Free Gifts" | wrong |
| Anker Christmas Sale Dec 15-28, up to 33% off | sales line | same banner | correct |
| Link: /go/ Elite 200 V2 | header, table, use table | 302 to bluettipower.com cart with DEALECTRIC, right variant (checkout read) | correct |
| Link: /go/ Elite 300 | table, use table | 302 to bluettipower.com cart with DEALECTRIC, right variant (checkout read) | correct |
| Link: /go/ Growatt | header, table, use table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ DELTA 3 Max | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ C2000 Gen 2 | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: Amazon DBS2100 Pro B0DGFTVC4J | table | same ASIN, DBS 2100Pro | correct |
| Link: Amazon 3000L B0F2TKY83D | alternative line | same ASIN, DABBSSON 3000L 3072Wh | correct |
| Link: Pecron F2000LFP page | table | right product (sold out, see the stock finding) | correct |
| Link: Amazon DELTA 3 Max B0FQV6LMVX | sources | same ASIN, DELTA 3 Max | correct |
| Links: six product-name pages | table | all 200, right product | correct |
| Structure: alternative lines under the two pre-order rows | table | present | correct |

Amazon shows "Save 8% at checkout" on the DBS2100 Pro beside its $799.00 price. The checkout price was not read, to leave the shared Amazon cart alone.

**Finding 1: wrong, table row, C2000 Gen 2, stock cell (also prose, use table, sources)**

- Page text: "Ships Apr 7, 2027 (Anker, read 2026-12-24)"
- Store: Anker: "Due to high demand, all C2000 Gen 2 orders placed on or after December 24th will ship within 5-8 weeks." https://www.ankersolix.com/products/c2000-gen2
- Read: 07:02 UTC
- Fix: Ships within 5–8 weeks of ordering (Anker, read 2026-12-26). Same change at "Anker gives Apr 7, 2027 as the ship date (read 2026-12-24)" in the minutes list and in Sources, and at "(ships Apr 7, 2027, read 2026-12-24)" in the use table

**Finding 2: wrong, table row, C2000 Gen 2, price cell**

- Page text: "(Anker says C2000 Gen 2 orders placed on or after Dec. 1 ship within 8–15 weeks)"
- Store: Anker: "Due to high demand, all C2000 Gen 2 orders placed on or after December 24th will ship within 5-8 weeks." https://www.ankersolix.com/products/c2000-gen2
- Read: 07:02 UTC
- Fix: (Anker says C2000 Gen 2 orders placed on or after Dec. 24 ship within 5–8 weeks)

**Finding 3: wrong, table row, PECRON F2000LFP, stock cell (also sources)**

- Page text: "Available at Pecron's store; both solar-panel kits sold out"
- Store: F2000LFP and both kits unavailable, "NOTIFY ME WHEN AVAILABLE", still listed at $599.00. https://www.pecron.com/products/pecron-f2000lfp-portable-power-station-2400w-1920wh
- Read: 07:03 UTC
- Fix: Sold out at Pecron's store, station and both solar-panel kits (read 2026-12-26). In Sources, change "$599, station available, solar-panel kits sold out (read 2026-12-08)" to "$599, station and solar-panel kits sold out (read 2026-12-26)"

**Finding 4: wrong, table row, DBS2100 Pro, stock cell (also sources)**

- Page text: "Amazon: in stock, delivery Dec 16, sold by Dabbsson-US"
- Store: In Stock, $799.00, seller Dabbsson-US, FREE delivery Wednesday, January 6. https://www.amazon.com/dp/B0DGFTVC4J
- Read: 07:22 UTC
- Fix: Amazon: in stock, sold by Dabbsson-US (read 2026-12-26). In Sources, drop "with Dec 16 delivery"

**Finding 5: wrong, sales line**

- Page text: "E10 Holiday Sale, Dec 15–28: Up to $2,767 in Free Gifts + 60 Monthly Installments (on now)"
- Store: banner "Up to $2,717 in Free Gifts + 60 Monthly Installments | E10 Holiday Sale". https://www.ankersolix.com/products/c2000-gen2
- Read: 07:02 UTC
- Fix: E10 Holiday Sale, Dec 15–28: Up to $2,717 in Free Gifts + 60 Monthly Installments (on now)

**Finding 6: cnv, prose, minutes list**

- Page text: "at $599 at Pecron's store and on Amazon (both read 2026-12-08)"
- Store: No F2000LFP listing appeared in two Amazon searches and the page links none, so the Amazon price could not be read. Pecron lists $599 but is sold out.
- Read: 07:26 UTC
- Fix: listed at $599 at Pecron's store, where it is sold out (read 2026-12-26)

**Finding 7: cnv, prose**

- Page text: "BLUETTI lists the AC200L as discontinued"
- Store: The AC200L product page opens with no offer or status text; the label itself was not found. https://www.bluettipower.com/products/ac200l-portable-power-station
- Read: 07:31 UTC
- Fix: BLUETTI's store no longer offers the AC200L

## [iniu-carry-20k-45w-p51l-e2](https://dealectric.com/iniu-carry-20k-45w-p51l-e2)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $29.69 | title, header, price line | $29.69, US / Black variant | correct |
| List price $32.99 | price line | $32.99 | correct |
| In stock | stock line | US variants available | correct |
| $29.69 is within the $30 budget | caveats | $29.69 < $30 | correct |
| Link: /go/ INIU P51L-E2 | buy line, button | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Appears in the six listed comparison pages | compared side by side | all six open and name this product | correct |

No findings.

## [bird-feeder-camera-built-in-solar-roof-over-2-watts](https://dealectric.com/bird-feeder-camera-built-in-solar-roof-over-2-watts)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Kiwibit 2 Pro (Subscription) $199.99 | header, short answer, table, prose, sources | $199.99; checkout $199.99 | correct |
| Kiwibit 2 (Subscription) $169.99 | table, use table, sources | $169.99; checkout $169.99 | correct |
| Kiwibit 2 (Lifetime AI) $219.99 | table, sources | $219.99 | correct |
| Kiwibit 2 Pro (Lifetime AI) $269.99 | table, prose, sources | $269.99 | correct |
| iToolMax $139.99 | table, sources | $139.99 USD, Add to cart | correct |
| Birdnee Mini BF123S $119.00 | table, sources | $119.00, Add to cart | correct |
| Birdnee Mini $97.10 with automatic discount and WELCOME10 | not recommended, sources | "Auto 10% Off + WELCOME10 -> $97.10" (advertised, not carted) | correct |
| Birdnee BF138S $209.00 | table, sources | $209.00, Add to cart | correct |
| Birdnee BF138S $178.10 with automatic discount and WELCOME10 | not recommended, sources | "Auto 10% Off + WELCOME10 -> $178.10" (advertised, not carted) | correct |
| Birdfy Metal 2 4K $199.99 | table, sources | $199.99, Add to cart | correct |
| Birdfy $180 with DEALECTRIC10, saves $19.99 | table | checkout: -$19.99, $180.00 | correct |
| 2 Pro and Metal 2 4K cost the same | short answer, prose, use table | $199.99 each before codes | correct |
| Lower upfront price for a 4K feeder: Kiwibit 2 $169.99 | use table | lowest 4K-video row | correct |
| iToolMax has the highest sum of roof-panel ratings here | use table | 6 W vs 5 / 4.4 / 2.5 / 2 W in the table | correct |
| Birdfy Christmas Sales Dec 1-28, free gift packaging | sales line | same on the sale page | correct |
| Link: /go/ Kiwibit 2 Pro (Subscription) | header, table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ Kiwibit 2 (Subscription) | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ Kiwibit 2 (Lifetime) | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ Kiwibit 2 Pro (Lifetime) | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) (Lifetime variant) | correct |
| Link: /go/ Birdfy Metal 2 4K | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: iToolMax page | table | right product | correct |
| Link: Birdnee Mini page | table | BF123S | correct |
| Link: Birdnee 4K page | table | BF138S | correct |
| Links: five product-name pages | table | all 200, right product | correct |

No findings. Two source lines name variant ids the stores no longer list (Kiwibit 52514106081563, Birdfy 51959874388248); both links still land on the right product at the stated price.

## [why-battery-shuts-off-when-connecting-24v-inverter](https://dealectric.com/why-battery-shuts-off-when-connecting-24v-inverter)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Redodo 24V 200Ah $859.99 | header, table, prose, sources | $859.99 | correct |
| Redodo 200Ah $774 with DLECT10, $85.99 off | header, table, use table | checkout: -$85.99, $774.00 | correct |
| Vatrer 200Ah Heated $899.99 | table, prose, sources | $899.99 | correct |
| Vatrer $889.99 at checkout on a first order | table | checkout: GET $10 OFF YOUR FIRST ORDER, $889.99 | correct |
| Vatrer $855 through the link | table | checkout: DEALECTRIC5 -$44.99, $855.00 | correct |
| LiTime LiHeat 230Ah $1,119.99 | table, prose, sources | $1,119.99 | correct |
| LiHeat $1,052.80 with the automatic 6% | table | checkout: -$67.19, $1,052.80 | correct |
| LiHeat $1,008 with DEALECTRIC8 | table | checkout: -$111.99, $1,008.00 | correct |
| LiTime 24V 100Ah Bluetooth $485.99 | table, sources | $539.99 (list $639.99) | wrong |
| LiTime 100Ah $437.40 through the link | table | checkout: DEALECTRIC8 -$53.99, $486.00 | wrong |
| LiTime 100Ah $485.99 / 2.56 = about $190 per kWh | prose | $539.99 / 2.56 = about $211 per kWh | wrong |
| Redodo 24V 100Ah $422.99 | table, prose, sources | $422.99 | correct |
| Redodo 100Ah $380.70 through the link | table | checkout: DLECT10 -$42.29, $380.70 | correct |
| Cost per kWh: Redodo 100Ah $165, 200Ah $168, Vatrer $176, LiHeat $190 | prose | right on live prices | correct |
| Redodo 200Ah is the cheapest per kWh for a 3,000 W-class inverter | use table | lowest of the three 200 A rows | correct |
| LiTime Christmas Power Sale: 15%OFF | sales line | promotion page shows 5 / 6 / 8% spend tiers and per-product discounts; no 15% sale named | could not verify |
| Link: /go/ Redodo 200Ah | header, table, use table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed), via /discount/DLECT10 | correct |
| Link: /go/ Vatrer 200Ah | table, use table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed), via /discount/DEALECTRIC5 | correct |
| Link: /go/ LiHeat | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ LiTime 100Ah | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed) | correct |
| Link: /go/ Redodo 100Ah | table | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed), via /discount/DLECT10 | correct |
| Links: five product-name pages | table | all 200, right product | correct |

**Finding 1: wrong, table row, LiTime 24V 100Ah Bluetooth (also sources)**

- Page text: "$485.99 on litime.com, 2026-12-22"
- Store: $539.99, list $639.99, 1 Pack 24V 100Ah Bluetooth, LiTime. https://www.litime.com/products/litime-24v-100ah-lifepo4-rv-marine-battery-with-bluetooth?variant=45212468576476
- Read: 07:12 UTC
- Fix: $539.99 on litime.com, 2026-12-26. In Sources, change "$485.99 (read 2026-12-16)" to "$539.99 (read 2026-12-26)"

**Finding 2: wrong, table row, LiTime 24V 100Ah Bluetooth, buy cell**

- Page text: "$437.40 through this link"
- Store: Checkout: $539.99, DEALECTRIC8 -$53.99, total $486.00. https://www.litime.com/products/litime-24v-100ah-lifepo4-rv-marine-battery-with-bluetooth?variant=45212468576476
- Read: 07:18 UTC
- Fix: $486 through this link

**Finding 3: wrong, prose, cost per kWh**

- Page text: "LiTime 24V 100Ah Bluetooth $485.99 ÷ 2.56 ≈ $190."
- Store: $539.99 / 2.56 kWh = about $211. https://www.litime.com/products/litime-24v-100ah-lifepo4-rv-marine-battery-with-bluetooth?variant=45212468576476
- Read: 07:12 UTC
- Fix: LiTime 24V 100Ah Bluetooth $539.99 ÷ 2.56 ≈ $211.

**Finding 4: cnv, sales line**

- Page text: "LiTime: Christmas Power Sale, Dec 10–28: 15%OFF (on now)"
- Store: LiTime's promotion page shows Dec.10 - Dec.28 with 5%, 6% and 8% spend tiers and separate per-product discounts; no sale-wide 15%. https://www.litime.com/pages/promotion
- Read: 07:30 UTC
- Fix: LiTime: Christmas Sale, Dec 10–28: 5% off $599, 6% off $799, 8% off $1,599 (on now)

## [anker-solix-c300-dc-2](https://dealectric.com/anker-solix-c300-dc-2)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $249.99 at Anker SOLIX | header, price line | no price shown for the sold-out unit; page data gives this variant $349.99 | wrong |
| Sold out | title, stock line | Sold Out, Notify Me | correct |
| Anker E10 sale: up to $2,767 in free gifts | sales line | banner now "Up to $2,717 in Free Gifts" | wrong |
| Anker Christmas Sale Dec 15-28, up to 33% off | sales line | same banner | correct |
| Link: /go/ C300 DC | buy line, button | 302 to the catalog merchant URL for this product (Location read as linkcheck bot, not followed); page says it is sold out | correct |
| Appears in the four listed comparison pages | compared side by side | all four open and name the C300 DC | correct |

The $249.99 finding rests on the page data: Anker displays no price while the unit is sold out. On the C2000 Gen 2 the same data field matched the displayed price.

**Finding 1: wrong, header and price line**

- Page text: "$249.99 at Anker SOLIX, no code needed"
- Store: Sold Out, no price displayed; the page's structured data gives variant 49702163972426 (A17260Z1) $349.99, SoldOut. https://www.ankersolix.com/products/c300-dc?variant=49702163972426
- Read: 07:20 UTC
- Fix: Sold out at Anker SOLIX; the store shows no current price (checked 2026-12-26). Change "Price: $249.99 at Anker SOLIX's official US store, verified 2026-12-22." the same way

**Finding 2: wrong, sales line**

- Page text: "E10 Holiday Sale, Dec 15–28: Up to $2,767 in Free Gifts + 60 Monthly Installments (on now)"
- Store: banner "Up to $2,717 in Free Gifts + 60 Monthly Installments | E10 Holiday Sale". https://www.ankersolix.com/products/c300-dc
- Read: 07:03 UTC
- Fix: E10 Holiday Sale, Dec 15–28: Up to $2,717 in Free Gifts + 60 Monthly Installments (on now)

## Totals

| Page | Checked | Correct | Wrong | Inconsistent | Could not verify | Pick |
|---|---|---|---|---|---|---|
| reuse-phone-adapter-for-2-metre-3d-scans | 21 | 20 | 0 | 0 | 0 | 1 |
| which-longer-3d-printer-to-buy | 24 | 23 | 0 | 1 | 0 | 0 |
| best-portable-power-station-2400w-output | 42 | 35 | 5 | 0 | 2 | 0 |
| iniu-carry-20k-45w-p51l-e2 | 6 | 6 | 0 | 0 | 0 | 0 |
| bird-feeder-camera-built-in-solar-roof-over-2-watts | 24 | 24 | 0 | 0 | 0 | 0 |
| why-battery-shuts-off-when-connecting-24v-inverter | 22 | 18 | 3 | 0 | 1 | 0 |
| anker-solix-c300-dc-2 | 6 | 4 | 2 | 0 | 0 | 0 |
| Total | 145 | 130 | 10 | 1 | 3 | 1 |

```json
{
 "pages": [
  {
   "page": "reuse-phone-adapter-for-2-metre-3d-scans",
   "checked": 21,
   "correct": 20,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 1
  },
  {
   "page": "which-longer-3d-printer-to-buy",
   "checked": 24,
   "correct": 23,
   "wrong": 0,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "best-portable-power-station-2400w-output",
   "checked": 42,
   "correct": 35,
   "wrong": 5,
   "inconsistent": 0,
   "cnv": 2,
   "pick": 0
  },
  {
   "page": "iniu-carry-20k-45w-p51l-e2",
   "checked": 6,
   "correct": 6,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "bird-feeder-camera-built-in-solar-roof-over-2-watts",
   "checked": 24,
   "correct": 24,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "why-battery-shuts-off-when-connecting-24v-inverter",
   "checked": 22,
   "correct": 18,
   "wrong": 3,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "anker-solix-c300-dc-2",
   "checked": 6,
   "correct": 4,
   "wrong": 2,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "reuse-phone-adapter-for-2-metre-3d-scans",
   "verdict": "pick",
   "where": "short answer",
   "quote": "Reuse your Mole Connect phone adapter with the 3DMakerpro Lynx Standard and the Lynx cable kit.",
   "store": "Connect for Lynx: Cable only ($39.00) sold out, Android and iOS kits also sold out. The Lynx Standard itself is available at $230. https://store.3dmakerpro.com/products/connect-for-lynx",
   "read_utc": "06:59",
   "fix": "Reuse your Mole Connect phone adapter with the 3DMakerpro Lynx Standard and the Lynx cable kit, which 3DMakerpro's US store shows as sold out (checked 2026-12-26). Until it is back, the Creality Ferret Pro is the 2-metre scanner here with its phone kit in the box."
  },
  {
   "page": "which-longer-3d-printer-to-buy",
   "verdict": "inconsistent",
   "where": "sales line",
   "quote": "LONGER: 2026 Christmas Sales, until Jan 4: Save Up to $2048 Off (on now); Christmas Sales, no end date given: Save Up to $2048 Off (on now)",
   "store": "One Christmas sale, \"The promotion ends on Jan.4, 2027\". https://www.longer.net/pages/christmas-sale",
   "read_utc": "07:30",
   "fix": "LONGER: 2026 Christmas Sales, until Jan 4: Save Up to $2048 Off (on now)"
  },
  {
   "page": "best-portable-power-station-2400w-output",
   "verdict": "wrong",
   "where": "table row, C2000 Gen 2, stock cell (also prose, use table, sources)",
   "quote": "Ships Apr 7, 2027 (Anker, read 2026-12-24)",
   "store": "Anker: \"Due to high demand, all C2000 Gen 2 orders placed on or after December 24th will ship within 5-8 weeks.\" https://www.ankersolix.com/products/c2000-gen2",
   "read_utc": "07:02",
   "fix": "Ships within 5–8 weeks of ordering (Anker, read 2026-12-26). Same change at \"Anker gives Apr 7, 2027 as the ship date (read 2026-12-24)\" in the minutes list and in Sources, and at \"(ships Apr 7, 2027, read 2026-12-24)\" in the use table"
  },
  {
   "page": "best-portable-power-station-2400w-output",
   "verdict": "wrong",
   "where": "table row, C2000 Gen 2, price cell",
   "quote": "(Anker says C2000 Gen 2 orders placed on or after Dec. 1 ship within 8–15 weeks)",
   "store": "Anker: \"Due to high demand, all C2000 Gen 2 orders placed on or after December 24th will ship within 5-8 weeks.\" https://www.ankersolix.com/products/c2000-gen2",
   "read_utc": "07:02",
   "fix": "(Anker says C2000 Gen 2 orders placed on or after Dec. 24 ship within 5–8 weeks)"
  },
  {
   "page": "best-portable-power-station-2400w-output",
   "verdict": "wrong",
   "where": "table row, PECRON F2000LFP, stock cell (also sources)",
   "quote": "Available at Pecron's store; both solar-panel kits sold out",
   "store": "F2000LFP and both kits unavailable, \"NOTIFY ME WHEN AVAILABLE\", still listed at $599.00. https://www.pecron.com/products/pecron-f2000lfp-portable-power-station-2400w-1920wh",
   "read_utc": "07:03",
   "fix": "Sold out at Pecron's store, station and both solar-panel kits (read 2026-12-26). In Sources, change \"$599, station available, solar-panel kits sold out (read 2026-12-08)\" to \"$599, station and solar-panel kits sold out (read 2026-12-26)\""
  },
  {
   "page": "best-portable-power-station-2400w-output",
   "verdict": "wrong",
   "where": "table row, DBS2100 Pro, stock cell (also sources)",
   "quote": "Amazon: in stock, delivery Dec 16, sold by Dabbsson-US",
   "store": "In Stock, $799.00, seller Dabbsson-US, FREE delivery Wednesday, January 6. https://www.amazon.com/dp/B0DGFTVC4J",
   "read_utc": "07:22",
   "fix": "Amazon: in stock, sold by Dabbsson-US (read 2026-12-26). In Sources, drop \"with Dec 16 delivery\""
  },
  {
   "page": "best-portable-power-station-2400w-output",
   "verdict": "wrong",
   "where": "sales line",
   "quote": "E10 Holiday Sale, Dec 15–28: Up to $2,767 in Free Gifts + 60 Monthly Installments (on now)",
   "store": "banner \"Up to $2,717 in Free Gifts + 60 Monthly Installments | E10 Holiday Sale\". https://www.ankersolix.com/products/c2000-gen2",
   "read_utc": "07:02",
   "fix": "E10 Holiday Sale, Dec 15–28: Up to $2,717 in Free Gifts + 60 Monthly Installments (on now)"
  },
  {
   "page": "best-portable-power-station-2400w-output",
   "verdict": "cnv",
   "where": "prose, minutes list",
   "quote": "at $599 at Pecron's store and on Amazon (both read 2026-12-08)",
   "store": "No F2000LFP listing appeared in two Amazon searches and the page links none, so the Amazon price could not be read. Pecron lists $599 but is sold out.",
   "read_utc": "07:26",
   "fix": "listed at $599 at Pecron's store, where it is sold out (read 2026-12-26)"
  },
  {
   "page": "best-portable-power-station-2400w-output",
   "verdict": "cnv",
   "where": "prose",
   "quote": "BLUETTI lists the AC200L as discontinued",
   "store": "The AC200L product page opens with no offer or status text; the label itself was not found. https://www.bluettipower.com/products/ac200l-portable-power-station",
   "read_utc": "07:31",
   "fix": "BLUETTI's store no longer offers the AC200L"
  },
  {
   "page": "why-battery-shuts-off-when-connecting-24v-inverter",
   "verdict": "wrong",
   "where": "table row, LiTime 24V 100Ah Bluetooth (also sources)",
   "quote": "$485.99 on litime.com, 2026-12-22",
   "store": "$539.99, list $639.99, 1 Pack 24V 100Ah Bluetooth, LiTime. https://www.litime.com/products/litime-24v-100ah-lifepo4-rv-marine-battery-with-bluetooth?variant=45212468576476",
   "read_utc": "07:12",
   "fix": "$539.99 on litime.com, 2026-12-26. In Sources, change \"$485.99 (read 2026-12-16)\" to \"$539.99 (read 2026-12-26)\""
  },
  {
   "page": "why-battery-shuts-off-when-connecting-24v-inverter",
   "verdict": "wrong",
   "where": "table row, LiTime 24V 100Ah Bluetooth, buy cell",
   "quote": "$437.40 through this link",
   "store": "Checkout: $539.99, DEALECTRIC8 -$53.99, total $486.00. https://www.litime.com/products/litime-24v-100ah-lifepo4-rv-marine-battery-with-bluetooth?variant=45212468576476",
   "read_utc": "07:18",
   "fix": "$486 through this link"
  },
  {
   "page": "why-battery-shuts-off-when-connecting-24v-inverter",
   "verdict": "wrong",
   "where": "prose, cost per kWh",
   "quote": "LiTime 24V 100Ah Bluetooth $485.99 ÷ 2.56 ≈ $190.",
   "store": "$539.99 / 2.56 kWh = about $211. https://www.litime.com/products/litime-24v-100ah-lifepo4-rv-marine-battery-with-bluetooth?variant=45212468576476",
   "read_utc": "07:12",
   "fix": "LiTime 24V 100Ah Bluetooth $539.99 ÷ 2.56 ≈ $211."
  },
  {
   "page": "why-battery-shuts-off-when-connecting-24v-inverter",
   "verdict": "cnv",
   "where": "sales line",
   "quote": "LiTime: Christmas Power Sale, Dec 10–28: 15%OFF (on now)",
   "store": "LiTime's promotion page shows Dec.10 - Dec.28 with 5%, 6% and 8% spend tiers and separate per-product discounts; no sale-wide 15%. https://www.litime.com/pages/promotion",
   "read_utc": "07:30",
   "fix": "LiTime: Christmas Sale, Dec 10–28: 5% off $599, 6% off $799, 8% off $1,599 (on now)"
  },
  {
   "page": "anker-solix-c300-dc-2",
   "verdict": "wrong",
   "where": "header and price line",
   "quote": "$249.99 at Anker SOLIX, no code needed",
   "store": "Sold Out, no price displayed; the page's structured data gives variant 49702163972426 (A17260Z1) $349.99, SoldOut. https://www.ankersolix.com/products/c300-dc?variant=49702163972426",
   "read_utc": "07:20",
   "fix": "Sold out at Anker SOLIX; the store shows no current price (checked 2026-12-26). Change \"Price: $249.99 at Anker SOLIX's official US store, verified 2026-12-22.\" the same way"
  },
  {
   "page": "anker-solix-c300-dc-2",
   "verdict": "wrong",
   "where": "sales line",
   "quote": "E10 Holiday Sale, Dec 15–28: Up to $2,767 in Free Gifts + 60 Monthly Installments (on now)",
   "store": "banner \"Up to $2,717 in Free Gifts + 60 Monthly Installments | E10 Holiday Sale\". https://www.ankersolix.com/products/c300-dc",
   "read_utc": "07:03",
   "fix": "E10 Holiday Sale, Dec 15–28: Up to $2,717 in Free Gifts + 60 Monthly Installments (on now)"
  }
 ]
}
```
