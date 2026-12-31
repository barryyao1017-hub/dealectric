# Audit a1: live dealectric.com pages, read 2026-12-31 10:52–11:16 UTC

Method: pages by curl; /go/ links by their 302 only; store prices from product feeds and rendered pages (US/USD); codes in store carts, no checkout details entered. Specs, review quotes and test results skipped, as the brief says. Claims repeated with the same figure are one row unless they are wrong, in which case each place is a row. QIDI, EcoFlow, Amazon, Bambu Lab and BLUETTI were read in the agent's Chrome in background tabs.

## [fopo-s11-dual-16-inch-laptop-screen-extender](https://dealectric.com/fopo-s11-dual-16-inch-laptop-screen-extender)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $399.99, list $499.99 | price block | $399.99, compare-at $499.99, fopomonitor.com | correct |
| $360 after code FOPO | title, code block | cart with FOPO: $360.00 | correct |
| Code FOPO: 10% off, $39.99 off | code block | cart: FOPO applicable, −$39.99 | correct |
| In stock on FOPO's US store | top block | ADD TO CART live, delivered Jan 10–12 | correct |
| /go/ link → S11, in cart, code applied | buy link (counted once) | 302 awin → fopomonitor cart/update, variant 62712053236082, discount=FOPO, returns to S11 page | correct |
| Appears in these tables (11 pages) + FOPO codes page | Compared side by side | all 200; the S11 is on every one | correct |

No findings.


## [dual-nozzle-3d-printer-heated-chamber-under-600](https://dealectric.com/dual-nozzle-3d-printer-heated-chamber-under-600)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| X2D sold out at Bambu Lab US | header Pick, short answer, table, decision table, prose | X2D "sold out", Notify Me When Available | correct |
| X2D $599 last listed | header, short answer, table, prose | $599.00 on the sold-out X2D | correct |
| X2D buy link | header + table | 302 → us.store.bambulab.com/products/x2d?id=720069852747550724 = X2D page | correct |
| Q3D Standard $529 pre-order | table, prose | Total $529 ($30 + $499) | correct |
| $30 refundable deposit + $499 balance = $529 | prose | same on store | correct |
| $529 costs $70 less than $599 | prose | arithmetic holds | correct |
| Q3D Standard ships Mar 30, 2027 | table, US availability | "approximately 3 months after order placement and full payment. Delivery dates are not guaranteed." | wrong |
| Q3D Standard ships Mar 30, 2027 | table, Price | same | wrong |
| Q3D Standard "with a ship date", Mar 30, 2027 | decision table | same | wrong |
| Q3D Combo $679 pre-order | table, decision table | Total $679 ($30 + $649) | correct |
| Q3D Combo ships Mar 30, 2027 | table, US availability | same as Standard | wrong |
| Q3D Combo ships Mar 30, 2027 | table, Price | same | wrong |
| Q3D Combo ships Mar 30, 2027 | decision table | same | wrong |
| Q3D Standard buy link | table | 302 → us.qidi3d.com/products/q3d?variant=68128258949440 (Q3D / Standard / Pre-Sale) | correct |
| Q3D Combo buy link | table | 302 → same page, variant 68128259080512 (Q3D Combo / Standard / Pre-Sale) | correct |
| H2D Basic $1,649 on us.store.bambulab.com | table, Price | H2D (standalone) $1,449; $1,649 is the H2D AMS Combo | wrong |
| H2D Basic buy link | table | 302 → /products/h2d, which opens on H2D AMS Combo / Standard ($1,649) | internally inconsistent |
| H2D price exceeds $600 | decision table | $1,449 | correct |
| 3D Universe H2D Basic stock indicators disagree | table + sources | banner "In-Stock Now", variant "$1449.00 Not-in-stock" | correct |
| 3D Universe H2D Basic $1,449 | sources | $1,449.00 | correct |
| 3D Universe X2D $599 | sources | $649.00, sold out | wrong |
| Dynamism X2D $599, $50 off through Jan 5 | sources | $599.00, "Includes $50.00 in savings", "Save $50 now through January 5th!" | correct |
| QIDI US $529/$679 with Mar 30, 2027 ship date | sources | prices right; no such date on the store | wrong |
| QIDI free shipping set at final payment | prose | "Any applicable shipping fees will be confirmed during final payment" | correct |
| Bambu Holiday Deals "no end date given" + Holiday Sale Dec 1–Jan 5 | store sales line | one sale; the linked page says Dec 1, 2026 – Jan 5, 2027 | internally inconsistent |
| Product-name links (4) | table | /bambu-lab-x2d, /qidi-q3d, /qidi-q3d-combo, /bambu-lab-h2d all 200, right model | correct |

### Findings

1. **wrong**, table row QIDI Q3D Standard, US availability
   - Quote: "Pre-order, ships Mar 30, 2027 (read 2026-12-30)."
   - Store: "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed." No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d
   - Read: 10:54 UTC
   - Fix: Pre-order; QIDI estimates shipping about 3 months after order and full payment, date not guaranteed (read 2026-12-31).
2. **wrong**, table row QIDI Q3D Standard, Price
   - Quote: "$529 (pre-order, ships Mar 30, 2027) on us.qidi3d.com, 2026-12-30"
   - Store: "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed." No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d
   - Read: 10:54 UTC
   - Fix: $529 (pre-order, ships about 3 months after full payment) on us.qidi3d.com
3. **wrong**, table row QIDI Q3D Combo, US availability
   - Quote: "Pre-order, ships Mar 30, 2027 (read 2026-12-30)."
   - Store: "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed." No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d
   - Read: 10:54 UTC
   - Fix: Pre-order; QIDI estimates shipping about 3 months after order and full payment, date not guaranteed (read 2026-12-31).
4. **wrong**, table row QIDI Q3D Combo, Price
   - Quote: "$679 (pre-order, ships Mar 30, 2027) on us.qidi3d.com, 2026-12-30"
   - Store: "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed." No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d
   - Read: 10:54 UTC
   - Fix: $679 (pre-order, ships about 3 months after full payment) on us.qidi3d.com
5. **wrong**, decision table, row 2
   - Quote: "Spend less and reserve a printer with a ship date | QIDI Q3D Standard pre-order, ships Mar 30, 2027."
   - Store: "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed." No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d
   - Read: 10:54 UTC
   - Fix: Spend less and wait | QIDI Q3D Standard pre-order, shipping about 3 months after full payment, date not guaranteed.
6. **wrong**, decision table, row 3
   - Quote: "The pre-order includes a QIDI Box and ships Mar 30, 2027."
   - Store: "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed." No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d
   - Read: 10:54 UTC
   - Fix: The pre-order includes a QIDI Box and ships about 3 months after full payment.
7. **wrong**, sources, QIDI US
   - Quote: "QIDI US lists the Q3D Standard pre-order at $529 with a Mar 30, 2027 ship date (read 2026-12-30) and the Q3D Combo pre-order at $679 with a Mar 30, 2027 ship date (read 2026-12-30)."
   - Store: "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed." No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d
   - Read: 10:54 UTC
   - Fix: QIDI US lists the Q3D Standard pre-order at $529 and the Q3D Combo pre-order at $679, with shipping estimated about 3 months after order and full payment (read 2026-12-31).
8. **wrong**, table row Bambu Lab H2D Basic, Price
   - Quote: "$1,649 on us.store.bambulab.com, 2026-12-30"
   - Store: Standalone H2D is $1,449.00 (typical $1,549.00), in stock; $1,649.00 is the H2D AMS Combo. Bambu Lab US, https://us.store.bambulab.com/products/h2d?id=581025672340709400
   - Read: 10:58 UTC
   - Fix: $1,449 on us.store.bambulab.com (H2D without AMS, in stock)
9. **internally inconsistent**, table row Bambu Lab H2D Basic, Buy link
   - Quote: "https://dealectric.com/go/bambu-lab-h2d"
   - Store: 302 to https://us.store.bambulab.com/products/h2d, which opens on H2D AMS Combo / Standard at $1,649, not the Basic the row names
   - Read: 10:58 UTC
   - Fix: Point the link at https://us.store.bambulab.com/products/h2d?id=581025672340709400
10. **wrong**, sources, 3D Universe
   - Quote: "3D Universe listed the standalone US X2D at $599, SKU PF004-P-US. Read 2026-12-21."
   - Store: $649.00, Sold Out. 3D Universe, "Bambu Lab X2D", SKU PF004-P-US, https://shop3duniverse.com/collections/equipment/products/bambu-lab-x2d
   - Read: 11:04 UTC
   - Fix: 3D Universe lists the standalone US X2D at $649, sold out, SKU PF004-P-US. Read 2026-12-31.
11. **internally inconsistent**, store sales line
   - Quote: "Bambu Lab: Holiday Deals, no end date given: Christmas Bundles & festive savings! (on now) (Bambu Lab); Holiday Sale, Dec 1–Jan 5: Christmas Bundles & festive savings! (on now)"
   - Store: One sale. The linked page reads "Dec 1, 2026, 2:00 AM EST – Jan 5, 2027, 3:00 AM EST", https://us.store.bambulab.com/pages/christmas-new-year-sale
   - Read: 11:04 UTC
   - Fix: Bambu Lab: Holiday Sale, Dec 1–Jan 5: Christmas Bundles & festive savings! (on now)

Note: Not counted as a pick problem: the X2D is sold out at the store the Pick links, and at 3D Universe, but Dynamism (linked in Sources) still takes orders at $599, "Shipment expected mid January". The page never tells the shopper that.

## [sungoldpower-sg48100p-4-pack](https://dealectric.com/sungoldpower-sg48100p-4-pack)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $4,320, list $5,400 | title, price block, spec row | $4,320.00 / $5,400.00; cart $4,320.00 | correct |
| $396 more than four singles at $981 ($3,924) | lede | single SG48100P $1,090, so four = $4,360; the 4-pack is $40 less | wrong |
| $4,320 vs $3,924 (4 × $981) | spec row "Price vs four singles" | same | wrong |
| Pre-order, dispatches from late December 2026 | top block | ADD TO CART; no pre-order label or date in page text, gallery images, description or cart | wrong |
| No Sun Gold Power code to offer | code line | no code printed for this order size (public codes start at $5,000) | correct |
| Flash sale: $200 OFF Over $5,000 … | store sales line | needs codes SAVE200 / SAVE300 / SAVE500; without one the cart takes $0 off | internally inconsistent |
| Christmas & Year-End Sale on now | store sales line | "Christmas & Year-End Sale End In" countdown on the single-module page | correct |
| 6-slot cabinet $735 | caveats | $735.00 | correct |
| /go/ link | buy link | 302 → sungoldpower.com 4 X 48V 100AH … SG48100P = SKU SG48100PX4 | correct |
| Appears in these tables (2 pages) + codes page | Compared side by side | all 200; the 4-pack is on both | correct |

### Findings

1. **wrong**, lede
   - Quote: "now $396 more than four single modules at their last-read $981 each ($3,924)."
   - Store: Single SG48100P (variant "1 unit") is $1,090.00, so four cost $4,360 and the 4-pack is $40 less. Sun Gold Power, https://sungoldpower.com/products/48v-100ah-server-rack-lifepo4-lithium-battery-sg48100p
   - Read: 11:01 UTC
   - Fix: $40 less than four single modules at $1,090 each ($4,360), read 2026-12-31.
2. **wrong**, spec row "Price vs four singles"
   - Quote: "$4,320 (read 2026-12-08) vs $3,924 (4 × $981, last-read single price)"
   - Store: Single SG48100P (variant "1 unit") is $1,090.00, so four cost $4,360 and the 4-pack is $40 less. Sun Gold Power, https://sungoldpower.com/products/48v-100ah-server-rack-lifepo4-lithium-battery-sg48100p
   - Read: 11:01 UTC
   - Fix: $4,320 vs $4,360 (4 × $1,090, read 2026-12-31)
3. **wrong**, top block, stock line
   - Quote: "Pre-order on Sun Gold Power's US store when we checked on 2026-12-30: Sun Gold Power dispatches from late December 2026."
   - Store: ADD TO CART at $4,320.00; no pre-order label or ship date in the page text, description, 14 gallery images or cart. The shipping policy says 2-5 business days of processing. https://sungoldpower.com/products/4-x-48v-100ah-server-rack-lifepo4-lithium-battery-sg48100p
   - Read: 10:54 UTC
   - Fix: In stock on Sun Gold Power's US store when we checked on 2026-12-31.
4. **internally inconsistent**, store sales line
   - Quote: "Extra Flash Sale Sitewide, no end date given: $200 OFF Over $5,000; $300 OFF Over $8,000; $500 OFF Over $10,000 ( s) (on now)"
   - Store: The discounts need codes SAVE200, SAVE300 and SAVE500. A cart of two 4-packs is $8,640.00 without a code and $8,340.00 with SAVE300. The page text drops the codes, leaves a stray "( s)", and does not say this $4,320 item is below the $5,000 minimum
   - Read: 11:15 UTC
   - Fix: Extra Flash Sale Sitewide: $200 off over $5,000 (SAVE200), $300 off over $8,000 (SAVE300), $500 off over $10,000 (SAVE500), each entered at checkout; one 4-pack is below the minimum (on now)

## [is-a-brighter-flashlight-worth-four-dollars-more-for-dog-walking](https://dealectric.com/is-a-brighter-flashlight-worth-four-dollars-more-for-dog-walking)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| E7 Black 6500 K, light only $23.99 | header, short answer, table | $23.99, available | correct |
| G5 Black $19.98 | short answer, table | $19.98, available | correct |
| $23.99 − $19.98 = $4.01 | title, short answer, prose | holds | correct |
| E7 + Headband $31.98, $1.98 over $30 | Not recommended | $31.98 | correct |
| NU20 Classic $24.95 | table (3 places) | $24.95, usually ships within 24 h | correct |
| 10OFF: $2.49 off, $22.46 | table, Not recommended | cart with 10OFF: $22.46 (−$2.49) | correct |
| SC18 Black 6000 K $18.99 | table | $18.99, available | correct |
| FC11C Black 5000 K with 18650 $19.99 | table + sources | $19.99 for "1×18650 Included, 5000K, Black" in the module on the HD02 Pro page the source names | correct |
| GR36 $59.95 | table, prose, sources | $59.95, available | correct |
| LD35 Black $59.95 | table, prose, sources | $59.95, available | correct |
| GR36 and LD35 $29.95 over the $30 cutoff | prose | holds | correct |
| E7 and SC18 fit under $30 | prose | holds | correct |
| Sofirn advertises its Christmas sale through December 30, 2026 | prose | banner still reads "DECEMBER 1 – 30TH, 2026 (EST)" | correct |
| E7 link | header + table | 302 → wubenlight E7 | correct |
| G5 link | table | 302 → G5, Black variant | correct |
| NU20 link | table | 302 → nitecorestore NU20 Classic | correct |
| SC18 link | table | 302 → us.sofirnlight.com SC18, Black / 6000K | correct |
| GR36 link | table | 302 → imalentstore GR36 | correct |
| LD35 link | table | 302 → LD35, Black variant | correct |
| FC11C link | table | 200, wurkkos.com FC11C (page renders without a price for a fresh visitor) | correct |
| Product-name links (6) | table | all 200, right model | correct |

No findings.


Note: Sofirn's banner still shows the December 1–30 sale, which has now ended; the $18.99 price held.

## [power-station-to-keep-insulin-cold-in-a-power-outage](https://dealectric.com/power-station-to-keep-insulin-cold-in-a-power-outage)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| AC180 $549 on Amazon | header Pick, table | $549.00, In Stock, ASIN B0C1SMJTDT | correct |
| AC180 sold out at bluettipower.com, no ship date | header, short answer, table, prose, sources | Out of Stock, no date | correct |
| AC180 last listed $549 | table, prose, sources | $549.00 | correct |
| "Checked Dec 31: sold out." (alternative line) | under the header Pick | the Pick is in stock on Amazon at $549 | internally inconsistent |
| "Checked Dec 31: sold out." (alternative line) | under the AC180 table row | same; the row's own Buy link is the in-stock Amazon listing | internally inconsistent |
| ALLPOWERS P1800 $395.10 with DEALECTRIC10, ships now | alternative lines | $439.00; cart $395.10; local delivery, 3–5 days | correct |
| BougeRV 23 qt $179.99 at bougerv.com | table, sources | $179.99 | correct |
| BougeRV 23 qt $165.99 on Amazon | table | $165.99, In Stock, ASIN B08G1BBBQW | correct |
| RIVER 2 Pro $389 pre-order | table, sources | $389.00, pre-order | correct |
| RIVER 2 Pro: no ship date given | table, What to watch | "Pre-order / ship in late December." | wrong |
| RIVER 2 Pro: "pre-order, ships no date given" | table, Price | same | wrong |
| RIVER 2 Pro: no ship date given | situation table | same | wrong |
| RIVER 2 Pro: no ship date given | sources | same | wrong |
| Elite 100 V2 $549, ships Jan 20 (2027) | table | $549.00; "expected to begin shipping on Jan. 20 for orders placed on or after Dec. 22 (PST)" | correct |
| Elite 100 V2 $521.55 through the link | table | cart with DEALECTRIC: $521.55 | correct |
| GEYOTO N1000 $439.99 on Amazon, ships now | alternative line | $439.99, In Stock, ASIN B0GY8SM98F | correct |
| CFX3 25 sold out, $699.99 last listed | table, sources | $699.99, Out of stock | correct |
| EverFrost 2 40L $799.99 | table, situation table | $799.99, Add to Cart | correct |
| Elite 30 V2 $299.99, ships mid-February 2027 | table, alternative line | $299.99; Deep Gray "expected to ship in mid-February" | correct |
| Elite 30 V2 $285 through the link | table | cart with DEALECTRIC: $285.00 | correct |
| Elite 30 V2 Blush Pink $285 with DEALECTRIC, ships now | alternative line | $299.99; cart $285.00; no notice for Pink, 2–5 business days | correct |
| BougeRV New Year sale, Dec 28–Jan 10, up to 46% off | store sales line | same on bougerv.com | correct |
| EcoFlow Holiday Sale, Dec 26–31 | store sales line | same on us.ecoflow.com | correct |
| AC180 Amazon link | header + table | right product | correct |
| /go/bluetti-ac180 | situation table | 302 → bluettipower AC180; the page says it is sold out there | correct |
| P1800 link | alternative lines | 302 → iallpowers P1800 | correct |
| BougeRV links (Amazon, /go/) | table | both the 23 qt | correct |
| RIVER 2 Pro link | table | 302 → us.ecoflow.com RIVER 2 Pro | correct |
| Elite 100 V2 link | table | 302 → Elite 100 V2, code applied | correct |
| GEYOTO Amazon link | alternative line | right product | correct |
| Dometic link | table | CFX3 25 page | correct |
| EverFrost link | table, situation table | 302 → EverFrost 2 40L | correct |
| Elite 30 V2 link | table | 302 → Elite 30 V2, code applied | correct |
| Blush Pink link | alternative line | 302 → Blush Pink page | correct |
| Product-name links (6) | table | all 200, right model | correct |

### Findings

1. **internally inconsistent**, alternative line under the header Pick
   - Quote: "Checked Dec 31: sold out. Close match that ships now: ALLPOWERS P1800 Portable Power Station"
   - Store: AC180 is In Stock at $549.00 on Amazon, the listing the page picks and links (https://www.amazon.com/dp/B0C1SMJTDT). It is out of stock only at bluettipower.com
   - Read: 11:07 UTC
   - Fix: Checked Dec 31: in stock on Amazon at $549, sold out at BLUETTI's own store. Close match at its maker's store: ALLPOWERS P1800 Portable Power Station
2. **internally inconsistent**, alternative line under the BLUETTI AC180 table row
   - Quote: "Checked Dec 31: sold out. Close match that ships now: ALLPOWERS P1800 Portable Power Station"
   - Store: AC180 is In Stock at $549.00 on Amazon, the listing the page picks and links (https://www.amazon.com/dp/B0C1SMJTDT). It is out of stock only at bluettipower.com
   - Read: 11:07 UTC
   - Fix: Checked Dec 31: in stock on Amazon at $549, sold out at BLUETTI's own store. Close match at its maker's store: ALLPOWERS P1800 Portable Power Station
3. **wrong**, table row EcoFlow RIVER 2 Pro, What to watch
   - Quote: "Pre-order at EcoFlow US, with no ship date given (read 2026-12-30)."
   - Store: "Pre-order | ship in late December." $389.00, EcoFlow US, https://us.ecoflow.com/products/river-2-pro-portable-power-station
   - Read: 11:05 UTC
   - Fix: Pre-order at EcoFlow US, shipping in late December (read 2026-12-31).
4. **wrong**, table row EcoFlow RIVER 2 Pro, Price
   - Quote: "$389 (pre-order, ships no date given) on us.ecoflow.com, 2026-12-30"
   - Store: "Pre-order | ship in late December." $389.00, EcoFlow US, https://us.ecoflow.com/products/river-2-pro-portable-power-station
   - Read: 11:05 UTC
   - Fix: $389 (pre-order, ships late December) on us.ecoflow.com, 2026-12-31
5. **wrong**, situation table, "Cool house, and weight matters"
   - Quote: "is on pre-order at EcoFlow US, with no ship date given (read 2026-12-30)."
   - Store: "Pre-order | ship in late December." $389.00, EcoFlow US, https://us.ecoflow.com/products/river-2-pro-portable-power-station
   - Read: 11:05 UTC
   - Fix: is on pre-order at EcoFlow US, shipping in late December (read 2026-12-31).
6. **wrong**, sources, EcoFlow RIVER 2 Pro
   - Quote: "$389 and on pre-order at EcoFlow US, with no ship date given (read 2026-12-30)"
   - Store: "Pre-order | ship in late December." $389.00, EcoFlow US, https://us.ecoflow.com/products/river-2-pro-portable-power-station
   - Read: 11:05 UTC
   - Fix: $389 and on pre-order at EcoFlow US, shipping in late December (read 2026-12-31)

Note: The Elite 100 V2 price cell, "$549 (the Elite 100 V2 pre-order “ships Jan 20” (2027))", is clumsy but true. EcoFlow's "late December" window ends today, so reread it tomorrow.

## [best-bird-feeder-camera-under-200](https://dealectric.com/best-bird-feeder-camera-under-200)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Feeder with Solar Panel $99.99 | header, short answer, table, prose, sources | $99.99, available | correct |
| … $90 with DEALECTRIC10 (−$9.99) | same | cart: $90.00 | correct |
| Metal A $129.99 | table, prose, sources | $129.99, available | correct |
| … $117 with code (−$12.99) | same | cart: $117.00 | correct |
| Metal 2 4K $199.99 | table, prose, sources | $199.99, available | correct |
| … $180 with code (−$19.99) | same | cart: $180.00 | correct |
| Hum Feeder $129.99 | table, sources | $129.99, available | correct |
| … $117 with code (−$12.99) | same | cart: $117.00 | correct |
| Cam 2 4K $109.99 | table, sources | $109.99, available | correct |
| … $99 with code (−$10.99) | same | cart: $99.00 | correct |
| Kiwibit Bird Feeder 2 (Lifetime) $219.99 | table | $219.99 | correct |
| Kiwibit Bird Feeder 2: $199.99 with code 2BJX540 | table, 3-year total | cart: code not applicable, $219.99; the page's "Code:" field is empty | wrong |
| … needs the advertised code 2BJX540 to qualify | prose | same | wrong |
| … $219.99 − $20 = $199.99 with code 2BJX540 | totals | same | wrong |
| … clears the cap with the advertised code | Not recommended | same; $219.99 is over $200 | wrong |
| … advertised discount code (2026-12-12) | sources | no code advertised now | wrong |
| Kiwibit 2 Pro (AI by Subscription) $199.99 | table, prose | $199.99 | correct |
| … $469.96 / $479.64 three-year totals | table, totals | $89.99/yr Family Annual and $7.99/mo hold | correct |
| Kiwibit 2 Pro (Lifetime) $259.99 after the advertised discount | Not recommended | $269.99; cart $269.99, no automatic discount | wrong |
| Birdbuddy Home $199 | table, prose, sources | $199 | correct |
| Birdbuddy $408.97 over three years | short answer, table, totals | $199 + 3 × $69.99 holds | correct |
| Birdfy New Year 2027 sale | store sales line | on birdfy.com | correct |
| Kiwibit Holiday Sale | store sales line | "Holiday Deals Continue" | correct |
| Feeder with Solar Panel link | header, table | 302 → right product | correct |
| Metal A link | table | 302 → right product | correct |
| Metal 2 4K link | table | 302 → right product | correct |
| Hum Feeder link | table | 302 → Hum Feeder, code applied | correct |
| Cam 2 4K link | table | 302 → right product | correct |
| Kiwibit Bird Feeder 2 link | table | 302 → right product | correct |
| Kiwibit 2 Pro link | table | 302 → AI by Subscription variant | correct |
| Birdbuddy link | table | Birdbuddy Home page | correct |
| Product-name links (7) | table | all 200, right model | correct |

### Findings

1. **wrong**, table row Kiwibit Bird Feeder 2, 3-year total
   - Quote: "$199.99 with code 2BJX540"
   - Store: $219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's "Code:" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai
   - Read: 10:58 UTC
   - Fix: $219.99
2. **wrong**, prose, What the differences mean
   - Quote: "Kiwibit’s Bird Feeder 2 (Lifetime AI Included) needs the advertised code 2BJX540 to qualify."
   - Store: $219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's "Code:" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai
   - Read: 10:58 UTC
   - Fix: Kiwibit’s Bird Feeder 2 (Lifetime AI Included) is $219.99, over the $200 cap (read 2026-12-31).
3. **wrong**, three-year totals
   - Quote: "Kiwibit Bird Feeder 2 (Lifetime AI Included) comes to $219.99 − $20 + 3 × $0 = $199.99 with code 2BJX540."
   - Store: $219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's "Code:" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai
   - Read: 10:58 UTC
   - Fix: Kiwibit Bird Feeder 2 (Lifetime AI Included) comes to $219.99 + 3 × $0 = $219.99.
4. **wrong**, Not recommended
   - Quote: "The non-Pro Bird Feeder 2 (Lifetime AI Included) clears it with the advertised code"
   - Store: $219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's "Code:" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai
   - Read: 10:58 UTC
   - Fix: The non-Pro Bird Feeder 2 (Lifetime AI Included) also misses it at $219.99
5. **wrong**, sources, Kiwibit US Bird Feeder 2
   - Quote: "Kiwibit US Bird Feeder 2 Lifetime AI kit, advertised discount code, solar roof and microSD support, read 2026-12-12"
   - Store: $219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's "Code:" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai
   - Read: 10:58 UTC
   - Fix: Kiwibit US Bird Feeder 2 Lifetime AI kit at $219.99, no working code, read 2026-12-31. Solar roof and microSD support, read 2026-12-12
6. **wrong**, Not recommended
   - Quote: "The Pro (Lifetime AI Included) misses the cap at $259.99 even after Kiwibit’s advertised discount."
   - Store: $269.99 (was $349.99); cart total $269.99 with no automatic discount. The product page's own price field stayed on "Checking price…"; figure from the store feed, the cart and the Lifetime option on the 2 Pro page. Kiwibit, https://kiwibit.com/products/bird-feeder-2-pro-with-solar-panel-lifetime-ai
   - Read: 10:58 UTC
   - Fix: The Pro (Lifetime AI Included) misses the cap at $269.99.

Note: The "What you want" table still sends 4K/microSD shoppers to the Kiwibit Bird Feeder 2, which is now over the page's $200 cap. The Birdfy solar kit's code shows "tested 2026-12-25" in the header and table while the short answer says "last passed 2026-12-31"; the code passed today, so not counted.

## [snapmaker-discount-codes](https://dealectric.com/snapmaker-discount-codes)

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| U1 $699 on Amazon | table, Price | $749.00, In Stock | wrong |
| U1 $699 on Amazon | table, After code | $749.00 | wrong |
| U1 "sold on Amazon.com for $699" | Product by product | $749.00 | wrong |
| U1 is sold on Amazon | intro | In Stock, sold by Snapmaker US, ships from Amazon | correct |
| Amazon link | table + prose | ASIN B0GYP89RTN = Snapmaker U1 | correct |
| Product-name link | table | /snapmaker-u1-amazon, 200, U1 | correct |

### Findings

1. **wrong**, table row Snapmaker U1, Price
   - Quote: "$699 on Amazon (checked 2026-12-30) | no code applies"
   - Store: $749.00 (list $849.00), In Stock, sold by Snapmaker US, ships from Amazon. "Snapmaker U1 3D Printer,4-Toolhead with 5s Toolchanger", https://www.amazon.com/dp/B0GYP89RTN
   - Read: 11:08 UTC
   - Fix: $749 on Amazon (checked 2026-12-31)
2. **wrong**, table row Snapmaker U1, After code
   - Quote: "– | $699 on Amazon (checked 2026-12-30)"
   - Store: $749.00 (list $849.00), In Stock, sold by Snapmaker US, ships from Amazon. "Snapmaker U1 3D Printer,4-Toolhead with 5s Toolchanger", https://www.amazon.com/dp/B0GYP89RTN
   - Read: 11:08 UTC
   - Fix: $749 on Amazon (checked 2026-12-31)
3. **wrong**, prose, Product by product
   - Quote: "The Snapmaker U1 3D Printer is sold on Amazon.com for $699 (checked 2026-12-30)."
   - Store: $749.00 (list $849.00), In Stock, sold by Snapmaker US, ships from Amazon. "Snapmaker U1 3D Printer,4-Toolhead with 5s Toolchanger", https://www.amazon.com/dp/B0GYP89RTN
   - Read: 11:08 UTC
   - Fix: The Snapmaker U1 3D Printer is sold on Amazon.com for $749 (checked 2026-12-31).

```json
{
 "pages": [
  {
   "page": "fopo-s11-dual-16-inch-laptop-screen-extender",
   "checked": 6,
   "correct": 6,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "checked": 26,
   "correct": 15,
   "wrong": 9,
   "inconsistent": 2,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "sungoldpower-sg48100p-4-pack",
   "checked": 10,
   "correct": 6,
   "wrong": 3,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "is-a-brighter-flashlight-worth-four-dollars-more-for-dog-walking",
   "checked": 21,
   "correct": 21,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "power-station-to-keep-insulin-cold-in-a-power-outage",
   "checked": 35,
   "correct": 29,
   "wrong": 4,
   "inconsistent": 2,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "best-bird-feeder-camera-under-200",
   "checked": 32,
   "correct": 26,
   "wrong": 6,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "snapmaker-discount-codes",
   "checked": 6,
   "correct": 3,
   "wrong": 3,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "table row QIDI Q3D Standard, US availability",
   "quote": "Pre-order, ships Mar 30, 2027 (read 2026-12-30).",
   "store": "\"Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.\" No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d",
   "read_utc": "10:54",
   "fix": "Pre-order; QIDI estimates shipping about 3 months after order and full payment, date not guaranteed (read 2026-12-31)."
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "table row QIDI Q3D Standard, Price",
   "quote": "$529 (pre-order, ships Mar 30, 2027) on us.qidi3d.com, 2026-12-30",
   "store": "\"Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.\" No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d",
   "read_utc": "10:54",
   "fix": "$529 (pre-order, ships about 3 months after full payment) on us.qidi3d.com"
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "table row QIDI Q3D Combo, US availability",
   "quote": "Pre-order, ships Mar 30, 2027 (read 2026-12-30).",
   "store": "\"Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.\" No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d",
   "read_utc": "10:54",
   "fix": "Pre-order; QIDI estimates shipping about 3 months after order and full payment, date not guaranteed (read 2026-12-31)."
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "table row QIDI Q3D Combo, Price",
   "quote": "$679 (pre-order, ships Mar 30, 2027) on us.qidi3d.com, 2026-12-30",
   "store": "\"Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.\" No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d",
   "read_utc": "10:54",
   "fix": "$679 (pre-order, ships about 3 months after full payment) on us.qidi3d.com"
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "decision table, row 2",
   "quote": "Spend less and reserve a printer with a ship date | QIDI Q3D Standard pre-order, ships Mar 30, 2027.",
   "store": "\"Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.\" No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d",
   "read_utc": "10:54",
   "fix": "Spend less and wait | QIDI Q3D Standard pre-order, shipping about 3 months after full payment, date not guaranteed."
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "decision table, row 3",
   "quote": "The pre-order includes a QIDI Box and ships Mar 30, 2027.",
   "store": "\"Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.\" No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d",
   "read_utc": "10:54",
   "fix": "The pre-order includes a QIDI Box and ships about 3 months after full payment."
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "sources, QIDI US",
   "quote": "QIDI US lists the Q3D Standard pre-order at $529 with a Mar 30, 2027 ship date (read 2026-12-30) and the Q3D Combo pre-order at $679 with a Mar 30, 2027 ship date (read 2026-12-30).",
   "store": "\"Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.\" No fixed date anywhere on the page. QIDI US, https://us.qidi3d.com/products/q3d",
   "read_utc": "10:54",
   "fix": "QIDI US lists the Q3D Standard pre-order at $529 and the Q3D Combo pre-order at $679, with shipping estimated about 3 months after order and full payment (read 2026-12-31)."
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "table row Bambu Lab H2D Basic, Price",
   "quote": "$1,649 on us.store.bambulab.com, 2026-12-30",
   "store": "Standalone H2D is $1,449.00 (typical $1,549.00), in stock; $1,649.00 is the H2D AMS Combo. Bambu Lab US, https://us.store.bambulab.com/products/h2d?id=581025672340709400",
   "read_utc": "10:58",
   "fix": "$1,449 on us.store.bambulab.com (H2D without AMS, in stock)"
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "inconsistent",
   "where": "table row Bambu Lab H2D Basic, Buy link",
   "quote": "https://dealectric.com/go/bambu-lab-h2d",
   "store": "302 to https://us.store.bambulab.com/products/h2d, which opens on H2D AMS Combo / Standard at $1,649, not the Basic the row names",
   "read_utc": "10:58",
   "fix": "Point the link at https://us.store.bambulab.com/products/h2d?id=581025672340709400"
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "wrong",
   "where": "sources, 3D Universe",
   "quote": "3D Universe listed the standalone US X2D at $599, SKU PF004-P-US. Read 2026-12-21.",
   "store": "$649.00, Sold Out. 3D Universe, \"Bambu Lab X2D\", SKU PF004-P-US, https://shop3duniverse.com/collections/equipment/products/bambu-lab-x2d",
   "read_utc": "11:04",
   "fix": "3D Universe lists the standalone US X2D at $649, sold out, SKU PF004-P-US. Read 2026-12-31."
  },
  {
   "page": "dual-nozzle-3d-printer-heated-chamber-under-600",
   "verdict": "inconsistent",
   "where": "store sales line",
   "quote": "Bambu Lab: Holiday Deals, no end date given: Christmas Bundles & festive savings! (on now) (Bambu Lab); Holiday Sale, Dec 1–Jan 5: Christmas Bundles & festive savings! (on now)",
   "store": "One sale. The linked page reads \"Dec 1, 2026, 2:00 AM EST – Jan 5, 2027, 3:00 AM EST\", https://us.store.bambulab.com/pages/christmas-new-year-sale",
   "read_utc": "11:04",
   "fix": "Bambu Lab: Holiday Sale, Dec 1–Jan 5: Christmas Bundles & festive savings! (on now)"
  },
  {
   "page": "sungoldpower-sg48100p-4-pack",
   "verdict": "wrong",
   "where": "lede",
   "quote": "now $396 more than four single modules at their last-read $981 each ($3,924).",
   "store": "Single SG48100P (variant \"1 unit\") is $1,090.00, so four cost $4,360 and the 4-pack is $40 less. Sun Gold Power, https://sungoldpower.com/products/48v-100ah-server-rack-lifepo4-lithium-battery-sg48100p",
   "read_utc": "11:01",
   "fix": "$40 less than four single modules at $1,090 each ($4,360), read 2026-12-31."
  },
  {
   "page": "sungoldpower-sg48100p-4-pack",
   "verdict": "wrong",
   "where": "spec row \"Price vs four singles\"",
   "quote": "$4,320 (read 2026-12-08) vs $3,924 (4 × $981, last-read single price)",
   "store": "Single SG48100P (variant \"1 unit\") is $1,090.00, so four cost $4,360 and the 4-pack is $40 less. Sun Gold Power, https://sungoldpower.com/products/48v-100ah-server-rack-lifepo4-lithium-battery-sg48100p",
   "read_utc": "11:01",
   "fix": "$4,320 vs $4,360 (4 × $1,090, read 2026-12-31)"
  },
  {
   "page": "sungoldpower-sg48100p-4-pack",
   "verdict": "wrong",
   "where": "top block, stock line",
   "quote": "Pre-order on Sun Gold Power's US store when we checked on 2026-12-30: Sun Gold Power dispatches from late December 2026.",
   "store": "ADD TO CART at $4,320.00; no pre-order label or ship date in the page text, description, 14 gallery images or cart. The shipping policy says 2-5 business days of processing. https://sungoldpower.com/products/4-x-48v-100ah-server-rack-lifepo4-lithium-battery-sg48100p",
   "read_utc": "10:54",
   "fix": "In stock on Sun Gold Power's US store when we checked on 2026-12-31."
  },
  {
   "page": "sungoldpower-sg48100p-4-pack",
   "verdict": "inconsistent",
   "where": "store sales line",
   "quote": "Extra Flash Sale Sitewide, no end date given: $200 OFF Over $5,000; $300 OFF Over $8,000; $500 OFF Over $10,000 ( s) (on now)",
   "store": "The discounts need codes SAVE200, SAVE300 and SAVE500. A cart of two 4-packs is $8,640.00 without a code and $8,340.00 with SAVE300. The page text drops the codes, leaves a stray \"( s)\", and does not say this $4,320 item is below the $5,000 minimum",
   "read_utc": "11:15",
   "fix": "Extra Flash Sale Sitewide: $200 off over $5,000 (SAVE200), $300 off over $8,000 (SAVE300), $500 off over $10,000 (SAVE500), each entered at checkout; one 4-pack is below the minimum (on now)"
  },
  {
   "page": "power-station-to-keep-insulin-cold-in-a-power-outage",
   "verdict": "inconsistent",
   "where": "alternative line under the header Pick",
   "quote": "Checked Dec 31: sold out. Close match that ships now: ALLPOWERS P1800 Portable Power Station",
   "store": "AC180 is In Stock at $549.00 on Amazon, the listing the page picks and links (https://www.amazon.com/dp/B0C1SMJTDT). It is out of stock only at bluettipower.com",
   "read_utc": "11:07",
   "fix": "Checked Dec 31: in stock on Amazon at $549, sold out at BLUETTI's own store. Close match at its maker's store: ALLPOWERS P1800 Portable Power Station"
  },
  {
   "page": "power-station-to-keep-insulin-cold-in-a-power-outage",
   "verdict": "inconsistent",
   "where": "alternative line under the BLUETTI AC180 table row",
   "quote": "Checked Dec 31: sold out. Close match that ships now: ALLPOWERS P1800 Portable Power Station",
   "store": "AC180 is In Stock at $549.00 on Amazon, the listing the page picks and links (https://www.amazon.com/dp/B0C1SMJTDT). It is out of stock only at bluettipower.com",
   "read_utc": "11:07",
   "fix": "Checked Dec 31: in stock on Amazon at $549, sold out at BLUETTI's own store. Close match at its maker's store: ALLPOWERS P1800 Portable Power Station"
  },
  {
   "page": "power-station-to-keep-insulin-cold-in-a-power-outage",
   "verdict": "wrong",
   "where": "table row EcoFlow RIVER 2 Pro, What to watch",
   "quote": "Pre-order at EcoFlow US, with no ship date given (read 2026-12-30).",
   "store": "\"Pre-order | ship in late December.\" $389.00, EcoFlow US, https://us.ecoflow.com/products/river-2-pro-portable-power-station",
   "read_utc": "11:05",
   "fix": "Pre-order at EcoFlow US, shipping in late December (read 2026-12-31)."
  },
  {
   "page": "power-station-to-keep-insulin-cold-in-a-power-outage",
   "verdict": "wrong",
   "where": "table row EcoFlow RIVER 2 Pro, Price",
   "quote": "$389 (pre-order, ships no date given) on us.ecoflow.com, 2026-12-30",
   "store": "\"Pre-order | ship in late December.\" $389.00, EcoFlow US, https://us.ecoflow.com/products/river-2-pro-portable-power-station",
   "read_utc": "11:05",
   "fix": "$389 (pre-order, ships late December) on us.ecoflow.com, 2026-12-31"
  },
  {
   "page": "power-station-to-keep-insulin-cold-in-a-power-outage",
   "verdict": "wrong",
   "where": "situation table, \"Cool house, and weight matters\"",
   "quote": "is on pre-order at EcoFlow US, with no ship date given (read 2026-12-30).",
   "store": "\"Pre-order | ship in late December.\" $389.00, EcoFlow US, https://us.ecoflow.com/products/river-2-pro-portable-power-station",
   "read_utc": "11:05",
   "fix": "is on pre-order at EcoFlow US, shipping in late December (read 2026-12-31)."
  },
  {
   "page": "power-station-to-keep-insulin-cold-in-a-power-outage",
   "verdict": "wrong",
   "where": "sources, EcoFlow RIVER 2 Pro",
   "quote": "$389 and on pre-order at EcoFlow US, with no ship date given (read 2026-12-30)",
   "store": "\"Pre-order | ship in late December.\" $389.00, EcoFlow US, https://us.ecoflow.com/products/river-2-pro-portable-power-station",
   "read_utc": "11:05",
   "fix": "$389 and on pre-order at EcoFlow US, shipping in late December (read 2026-12-31)"
  },
  {
   "page": "best-bird-feeder-camera-under-200",
   "verdict": "wrong",
   "where": "table row Kiwibit Bird Feeder 2, 3-year total",
   "quote": "$199.99 with code 2BJX540",
   "store": "$219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's \"Code:\" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai",
   "read_utc": "10:58",
   "fix": "$219.99"
  },
  {
   "page": "best-bird-feeder-camera-under-200",
   "verdict": "wrong",
   "where": "prose, What the differences mean",
   "quote": "Kiwibit’s Bird Feeder 2 (Lifetime AI Included) needs the advertised code 2BJX540 to qualify.",
   "store": "$219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's \"Code:\" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai",
   "read_utc": "10:58",
   "fix": "Kiwibit’s Bird Feeder 2 (Lifetime AI Included) is $219.99, over the $200 cap (read 2026-12-31)."
  },
  {
   "page": "best-bird-feeder-camera-under-200",
   "verdict": "wrong",
   "where": "three-year totals",
   "quote": "Kiwibit Bird Feeder 2 (Lifetime AI Included) comes to $219.99 − $20 + 3 × $0 = $199.99 with code 2BJX540.",
   "store": "$219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's \"Code:\" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai",
   "read_utc": "10:58",
   "fix": "Kiwibit Bird Feeder 2 (Lifetime AI Included) comes to $219.99 + 3 × $0 = $219.99."
  },
  {
   "page": "best-bird-feeder-camera-under-200",
   "verdict": "wrong",
   "where": "Not recommended",
   "quote": "The non-Pro Bird Feeder 2 (Lifetime AI Included) clears it with the advertised code",
   "store": "$219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's \"Code:\" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai",
   "read_utc": "10:58",
   "fix": "The non-Pro Bird Feeder 2 (Lifetime AI Included) also misses it at $219.99"
  },
  {
   "page": "best-bird-feeder-camera-under-200",
   "verdict": "wrong",
   "where": "sources, Kiwibit US Bird Feeder 2",
   "quote": "Kiwibit US Bird Feeder 2 Lifetime AI kit, advertised discount code, solar roof and microSD support, read 2026-12-12",
   "store": "$219.99. Code 2BJX540 returns applicable: false in the cart and the checkout total stays $219.99; the product page's \"Code:\" field is empty. Kiwibit, https://kiwibit.com/products/bird-feeder-2-with-solar-panel-lifetime-ai",
   "read_utc": "10:58",
   "fix": "Kiwibit US Bird Feeder 2 Lifetime AI kit at $219.99, no working code, read 2026-12-31. Solar roof and microSD support, read 2026-12-12"
  },
  {
   "page": "best-bird-feeder-camera-under-200",
   "verdict": "wrong",
   "where": "Not recommended",
   "quote": "The Pro (Lifetime AI Included) misses the cap at $259.99 even after Kiwibit’s advertised discount.",
   "store": "$269.99 (was $349.99); cart total $269.99 with no automatic discount. The product page's own price field stayed on \"Checking price…\"; figure from the store feed, the cart and the Lifetime option on the 2 Pro page. Kiwibit, https://kiwibit.com/products/bird-feeder-2-pro-with-solar-panel-lifetime-ai",
   "read_utc": "10:58",
   "fix": "The Pro (Lifetime AI Included) misses the cap at $269.99."
  },
  {
   "page": "snapmaker-discount-codes",
   "verdict": "wrong",
   "where": "table row Snapmaker U1, Price",
   "quote": "$699 on Amazon (checked 2026-12-30) | no code applies",
   "store": "$749.00 (list $849.00), In Stock, sold by Snapmaker US, ships from Amazon. \"Snapmaker U1 3D Printer,4-Toolhead with 5s Toolchanger\", https://www.amazon.com/dp/B0GYP89RTN",
   "read_utc": "11:08",
   "fix": "$749 on Amazon (checked 2026-12-31)"
  },
  {
   "page": "snapmaker-discount-codes",
   "verdict": "wrong",
   "where": "table row Snapmaker U1, After code",
   "quote": "– | $699 on Amazon (checked 2026-12-30)",
   "store": "$749.00 (list $849.00), In Stock, sold by Snapmaker US, ships from Amazon. \"Snapmaker U1 3D Printer,4-Toolhead with 5s Toolchanger\", https://www.amazon.com/dp/B0GYP89RTN",
   "read_utc": "11:08",
   "fix": "$749 on Amazon (checked 2026-12-31)"
  },
  {
   "page": "snapmaker-discount-codes",
   "verdict": "wrong",
   "where": "prose, Product by product",
   "quote": "The Snapmaker U1 3D Printer is sold on Amazon.com for $699 (checked 2026-12-30).",
   "store": "$749.00 (list $849.00), In Stock, sold by Snapmaker US, ships from Amazon. \"Snapmaker U1 3D Printer,4-Toolhead with 5s Toolchanger\", https://www.amazon.com/dp/B0GYP89RTN",
   "read_utc": "11:08",
   "fix": "The Snapmaker U1 3D Printer is sold on Amazon.com for $749 (checked 2026-12-31)."
  }
 ]
}
```
