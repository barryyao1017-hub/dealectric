# Audit a2: live dealectric.com pages, read 2026-12-27 17:17 to 18:24 UTC

Stores were read in the agent Chrome (US exit, USD). Codes were tested in the store cart, not at checkout: Shopify answered fresh sessions with a connection check, which was left alone.

## rv-lte-router-two-sma-antenna-ports-worth-50-more

17 claims: 14 correct, 0 wrong, 3 internally inconsistent, 0 could not verify, 0 pick problems.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Spitz Plus $175.99 (US warehouse, NA version), orderable | header, short answer, table, sources | $175.99, ADD TO CART, gl-inet.com/en-us, 17:28 | correct |
| Spitz Plus $158.40 with DEALECTRIC10 (saves $17.59) | header, short answer, table, sources | cart $158.40, -$17.59, 18:12 | correct |
| Collie RS485 $125.99, orderable | short answer, table, sources | $125.99, US warehouse, ADD TO CART, 18:12 | correct |
| Collie $113.40 with DEALECTRIC10 (saves $12.59) | short answer, table | cart $113.40, 18:12 | correct |
| Spitz V2 sold out at GL.iNet | short answer, table, prose, sources | SOLD OUT / Notify me, 17:31 and 18:14 | correct |
| Spitz V2 last listed $125.99; code took $12.59 | table, sources | $125.99 still printed; cart -$12.59 | correct |
| $50 store-price difference | title, prose | 175.99 - 125.99 = 50.00 | correct |
| $45 difference with the code | prose | 158.40 - 113.40 = 45.00 | correct |
| RUT241 $199.00, in stock at VoIP Supply | table, sources | $199.00, In stock, MPN RUT241098000, 17:51 | correct |
| LT700 $179.99, Saphiant via Best Buy | table, sources | $179.99, InStock, SKU 12678742, sold by Saphiant, 17:52 | correct |
| Spitz V2 offered on Best Buy Marketplace | prose, sources | $125.99, InStock, SKU 13289127, 17:52 | correct |
| Spitz Plus buy link | table | 302 via Awin to the right GL.iNet US product page | correct |
| Spitz V2 buy link | table | 302 via Awin to the right GL.iNet US product page | correct |
| Collie buy link | table | 302 via Awin to the right GL.iNet US product page | correct |
| Code test date (12-25 vs 12-27) | header Pick line and table row | The same page's short answer says the same code "last passed 2026-12-27" and the table intro says "last check 2026-12-27". The code itself works: $158.40 in the cart at 18:12 (https://www.gl-inet.com/en-us/products/gl-x2000?variant=45270842474679) | internally inconsistent |
| RUT241 row link goes to the maker, price is VoIP Supply's | table row, Teltonika RUT241 | Price is right at VoIP Supply ($199.00, in stock), but the row links only to teltonika-networks.com, which shows no price. Offer page: https://www.voipsupply.com/teltonika-rut241-industrial-4g-esim-router | internally inconsistent |
| LT700 row link goes to the maker, price is Best Buy's | table row, Cudy LT700 | Price is right at Best Buy ($179.99, in stock, sold by Saphiant), but the row links only to cudy.com, which shows no price. Offer page: https://www.bestbuy.com/product/cudy-4g-cat-6-ac1200-wi-fi-router-black/JJ8HCLSHQS | internally inconsistent |

### Findings

1. **internally inconsistent**, header Pick line and table row
   - Page: "tested in GL.iNet's cart 2026-12-25"
   - Store (18:12 UTC): The same page's short answer says the same code "last passed 2026-12-27" and the table intro says "last check 2026-12-27". The code itself works: $158.40 in the cart at 18:12 (https://www.gl-inet.com/en-us/products/gl-x2000?variant=45270842474679)
   - Fix: tested in GL.iNet's cart 2026-12-27
2. **internally inconsistent**, table row, Teltonika RUT241
   - Page: "$199.00 (VoIP Supply, 2026-12-22)"
   - Store (17:51 UTC): Price is right at VoIP Supply ($199.00, in stock), but the row links only to teltonika-networks.com, which shows no price. Offer page: https://www.voipsupply.com/teltonika-rut241-industrial-4g-esim-router
   - Fix: Keep the price and link the row to VoIP Supply's RUT241 page
3. **internally inconsistent**, table row, Cudy LT700
   - Page: "$179.99 (Saphiant via Best Buy, 2026-12-22)"
   - Store (17:52 UTC): Price is right at Best Buy ($179.99, in stock, sold by Saphiant), but the row links only to cudy.com, which shows no price. Offer page: https://www.bestbuy.com/product/cudy-4g-cat-6-ac1200-wi-fi-router-black/JJ8HCLSHQS
   - Fix: Keep the price and link the row to the Best Buy listing

## tenways-ago-x

6 claims: 6 correct, 0 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $1,899, no code needed | header, summary | cart $1,899.00, 18:23 | correct |
| List price $2,499 | header, summary | compare-at $2,499.00 | correct |
| In stock | header | available, but only one variant is sold: Ocean Blue / XL | correct |
| No TENWAYS code applies | header | TENAFF30 rejected in the cart, 18:23 | correct |
| 14-day test ride and free shipping | header | banner "Free Shipping, 14-Day Test Ride" | correct |
| Buy link | header | 302 via Awin to us.tenways.com/products/ago-x | correct |

### Findings

None.

## anker-solix-discount-codes

53 claims: 48 correct, 4 wrong, 1 internally inconsistent, 0 could not verify, 0 pick problems.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| S5000 $2,799.99 | table, product by product | $2,799.99, 17:22 | correct |
| EverFrost 2 40L $799.99, orderable | table, product by product | $799.99, Add to Cart, 17:24 | correct |
| F3800 Plus sold out | table, product by product | Sold Out, 17:22 | correct |
| E10 2x + 4x B6000 + Power Dock $14,198 | table, product by product | $14,198.00, 17:23 | correct |
| E10 1x + 2x B6000 $6,199 | table, product by product | $6,199.00, 17:23 | correct |
| S2000 $749.99 | table, product by product | $749.99, 17:23 | correct |
| F3000 + 400 W panel $2,599.99 on Amazon | table, product by product | $2,599.99, AnkerDirect, ASIN B0GYP2LQQG, 17:48 | correct |
| C1000 Gen 2 $529.99 | table, product by product | $529.99, 17:23 | correct |
| C2000 Gen 2 + PS200 $1,219.99 on Amazon | table, product by product | $1,219.99, AnkerDirect, ASIN B0GYNV5T38, 17:48 | correct |
| C2000 Gen 2 $999.99 | table, product by product | $999.99, 17:23 | correct |
| C300X DC + 60 W panel sold out | table, product by product | Sold Out, 17:24 | correct |
| F3000 sold out | table, product by product | Sold Out, 17:24 | correct |
| C300 sold out | table, product by product | Sold Out, 17:24 | correct |
| C1000 Gen 2 + 100 W bifacial $729.99 | table, product by product | $729.99, Add to Cart, when the bifacial option is chosen (variant 61894933905738), 18:16 | correct |
| S5000 + battery + 2x 400 W $5,899.99 | table, product by product | $5,899.99, 17:25 | correct |
| C300 DC sold out | table, product by product | Sold Out, 17:24 | correct |
| PS400 Bifacial cannot be bought | table, product by product | product page removed (404), 17:25 | correct |
| PS200 Bifacial cannot be bought | table, product by product | product page removed (404), 17:25 | correct |
| S5000 and S5000 kit ship Apr 11, 2027 / within 14-15 weeks | table, alternative line | "within 14 - 15 weeks" for orders from Dec 10; Dec 27 + 15 weeks = Apr 11 | correct |
| E10 1x ships mid-January 2027 | table | "Pre-order, Ships Mid-Jan" | correct |
| S2000 orders since Nov. 26 ship within 7-13 weeks | table | same wording on the store | correct |
| C1000 Gen 2 (and panel kit) ships Feb 14, 2027 | table | "within 3-7 weeks"; Dec 27 + 7 weeks = Feb 14 | correct |
| C2000 Gen 2 ships Feb 21, 2027 | table | "within 5-8 weeks" for orders from Dec 24; Dec 27 + 8 weeks = Feb 21 | correct |
| E10 system, Power Dock and inlet box ship mid-January | alternative line | same wording on the store | correct |
| Christmas Sale, Dec 15-28, up to 33% off | sale line | same banner on the store, sale page live | correct |
| E10 Holiday Sale, up to $2,717 in gifts + 60 installments | sale line | same banner; countdown 1 day 14 h at 17:23 | correct |
| Nature's Generator L6000 $2,280 with DEALECTRIC5 | alternative line | $2,399.99, cart $2,280.00 with the code, 18:14 | correct |
| L6000 is $600 under the F3800 Plus's last listed price | alternative line | 2,999.99 - 2,399.99 = 600 | correct |
| BLUETTI 3x EnergyPro 6K + AT1 $14,658.50 with DEALECTRIC | alternative line | $15,430.00, cart $14,658.50, 18:14 | correct |
| Jackery Explorer 5000 Plus $3,499 on Amazon | alternative line | $3,499.00, Jackery Inc, ASIN B0DFGLG35L, 17:48 | correct |
| S5000 buy link | table | lands on the named product | correct |
| EverFrost 2 40L buy link | table | lands on the named product | correct |
| F3800 Plus buy link | table | lands on the named product | correct |
| E10 2x buy link | table | lands on the named product | correct |
| E10 1x buy link | table | lands on the named product | correct |
| S2000 buy link | table | lands on the named product | correct |
| C1000 Gen 2 buy link | table | lands on the named product | correct |
| C2000 Gen 2 buy link | table | lands on the named product | correct |
| C300X DC + 60 W buy link | table | lands on the named product | correct |
| F3000 buy link | table | lands on the named product | correct |
| C300 buy link | table | lands on the named product | correct |
| S5000 kit buy link | table | lands on the named product | correct |
| C300 DC buy link | table | lands on the named product | correct |
| Nature's Generator L6000 buy link | table | lands on the named product | correct |
| F3000 kit (Amazon) buy link | table | lands on the named product | correct |
| C2000 kit (Amazon) buy link | table | lands on the named product | correct |
| Jackery (Amazon) buy link | table | lands on the named product | correct |
| BLUETTI kit buy link | alternative line | redirects to the EnergyPro 6K page, where Order Now offers the 3x kit at $15,430 | correct |
| Jackery 5000 Plus Amazon delivery window | alternative line under the S5000 row | Amazon, Jackery Inc: "FREE delivery January 13 - 15", https://www.amazon.com/dp/B0DFGLG35L | wrong |
| "in other states" has no referent | table row, E10 (2x) + Power Dock, price and after-code columns | Store: "E10 System, Power Dock & Smart Inlet Box \| Pre-order · Ships Mid-Jan". It names no states, and "in other states" refers to nothing on the page. https://www.ankersolix.com/products/e10?s_main=B17E114D&varId=61010492555594 | internally inconsistent |
| C1000 Gen 2 + 100 W bifacial buy link | table row, C1000 Gen 2 + 100 W Bifacial Solar Panel, buy link | Opens variant 52743678427466, "C1000 Gen 2 + 100W Solar Panel" (non-bifacial PS100): Sold Out, $999.99, Notify Me. The bifacial kit is on sale at $729.99 as variant 61894933905738: https://www.ankersolix.com/products/c1000-gen2?variant=61894933905738 | wrong |
| PS400 Bifacial buy link | table row, PS400 Bifacial, buy link | 404 Not Found at https://www.ankersolix.com/products/ps400-bifacial-portable-solar-panel | wrong |
| PS200 Bifacial buy link | table row, PS200 Bifacial, buy link | 404 Not Found at https://www.ankersolix.com/products/ps200-bifacial-portable-solar-panel | wrong |

### Findings

1. **wrong**, alternative line under the S5000 row
   - Page: "Amazon delivers Jan 7–11"
   - Store (17:48 UTC): Amazon, Jackery Inc: "FREE delivery January 13 - 15", https://www.amazon.com/dp/B0DFGLG35L
   - Fix: Amazon delivers Jan 13–15
2. **internally inconsistent**, table row, E10 (2x) + Power Dock, price and after-code columns
   - Page: "the Power Dock ships with the E10 system in mid-January 2027 in other states"
   - Store (17:23 UTC): Store: "E10 System, Power Dock & Smart Inlet Box | Pre-order · Ships Mid-Jan". It names no states, and "in other states" refers to nothing on the page. https://www.ankersolix.com/products/e10?s_main=B17E114D&varId=61010492555594
   - Fix: pre-order, ships mid-January 2027
3. **wrong**, table row, C1000 Gen 2 + 100 W Bifacial Solar Panel, buy link
   - Page: "https://dealectric.com/go/anker-solix-c1000-gen-2-plus-100-w-bifacial-solar-panel"
   - Store (17:25 UTC): Opens variant 52743678427466, "C1000 Gen 2 + 100W Solar Panel" (non-bifacial PS100): Sold Out, $999.99, Notify Me. The bifacial kit is on sale at $729.99 as variant 61894933905738: https://www.ankersolix.com/products/c1000-gen2?variant=61894933905738
   - Fix: Point the link at https://www.ankersolix.com/products/c1000-gen2?variant=61894933905738
4. **wrong**, table row, PS400 Bifacial, buy link
   - Page: "https://dealectric.com/go/anker-solix-ps400-bifacial"
   - Store (17:25 UTC): 404 Not Found at https://www.ankersolix.com/products/ps400-bifacial-portable-solar-panel
   - Fix: Remove the buy link and say the PS400 Bifacial is no longer listed at Anker SOLIX
5. **wrong**, table row, PS200 Bifacial, buy link
   - Page: "https://dealectric.com/go/anker-solix-ps200-bifacial"
   - Store (17:25 UTC): 404 Not Found at https://www.ankersolix.com/products/ps200-bifacial-portable-solar-panel
   - Fix: Remove the buy link and say the PS200 Bifacial is no longer listed at Anker SOLIX

## lithium-battery-club-car-on-board-computer-charging

23 claims: 23 correct, 0 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Vatrer kit $1,659.99, orderable | header, table, prose, sources | $1,659.99, Add to cart, 17:35 | correct |
| Vatrer $1,577 at checkout, 5% off by itself | header, table | cart $1,577.00, "Limited-Time Discount" -$82.99, 18:07 | correct |
| Vatrer with converter $1,739.99 | table, sources | $1,739.99 (cart $1,653.00), 18:07 | correct |
| LiTime 100Ah kit $1,281.66 | table, prose, sources | $1,281.66, 17:35 | correct |
| LiTime 100Ah kit $1,153.50 with DEALECTRIC8 ($128.16 off) | table, prose, sources | cart $1,153.50, 18:07 | correct |
| Redodo kit $1,098.99 | table, prose, sources | $1,098.99, 17:35 | correct |
| Redodo $989.10 through the link | table | cart $989.10 with DLECT10, 18:15 | correct |
| Redodo automatic 6%: -$65.93, $1,033.06 | prose, sources | cart $1,033.06, "Buy 2 Pack, Save 6% Off" -$65.93, 18:15 | correct |
| LiTime 150Ah $1,699.99 | table, prose, sources | $1,699.99, 17:35 | correct |
| LiTime 150Ah $1,530 with DEALECTRIC8 ($169.99 off) | table, prose, sources | cart $1,530.00, 18:08 | correct |
| LiTime 150Ah Essential Kit $1,861.48 | table, prose, sources | $1,861.48, 17:35 | correct |
| Vatrer about $309 per kWh | prose | 308.8 | correct |
| LiTime 100Ah about $250 / $225 per kWh | prose | 250.3 / 225.3 | correct |
| Redodo about $215 / $202 per kWh | prose | 214.6 / 201.8 | correct |
| LiTime 150Ah about $242 / $199 per kWh | prose | 242.4 / 199.2 | correct |
| Redodo is the lowest-priced complete 48V kit compared | prose, table | lowest of the kits on the page; nearest in offers.json is EXXPOWER B2 at $1,099.00 | correct |
| LiTime Christmas Sale, Dec 10-28 | sale line | "Dec.10 - Dec.28" on the linked page | correct |
| Redodo Christmas Sale on now | sale line | "Christmas Sale" banner on the store | correct |
| LiTime sale page link | sale line | live promotion page | correct |
| Vatrer buy link | table | lands on the named product | correct |
| LiTime 100Ah buy link | table | lands on the named product | correct |
| Redodo buy link | table | lands on the named product | correct |
| LiTime 150Ah buy link | table | lands on the named product | correct |

### Findings

None.

## which-3d-scanner-works-with-a-mac

37 claims: 34 correct, 1 wrong, 1 internally inconsistent, 1 could not verify, 0 pick problems.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| EINSTAR 2 $1,249, orderable | table / prose / sources | $1,249, 18:08 | correct |
| EINSTAR 2 $1,199 with EINSTARSAS | table / prose / sources | same total in the cart, 18:08 | correct |
| EINSTAR 2 buy link | table / prose | 302 to the named product | correct |
| EINSTAR EZ GO $999, orderable | table / prose / sources | $999, 18:09 | correct |
| EINSTAR EZ GO $949 with EINSTARSAS | table / prose / sources | same total in the cart, 18:09 | correct |
| EINSTAR EZ GO buy link | table / prose | 302 to the named product | correct |
| Revopoint INSPIRE 2 $494, orderable | table / prose / sources | $494, 18:09 | correct |
| Revopoint INSPIRE 2 $484.12 with SAS07 | table / prose / sources | same total in the cart, 18:09 | correct |
| Revopoint INSPIRE 2 buy link | table / prose | 302 to the named product | correct |
| Revopoint MINI 2 $746, orderable | table / prose / sources | $746, 18:09 | correct |
| Revopoint MINI 2 $731.08 with SAS07 | table / prose / sources | same total in the cart, 18:09 | correct |
| Revopoint MINI 2 buy link | table / prose | 302 to the named product | correct |
| Revopoint POP 3 Plus $557, orderable | table / prose / sources | $557, 18:10 | correct |
| Revopoint POP 3 Plus $545.86 with SAS07 | table / prose / sources | same total in the cart, 18:10 | correct |
| Revopoint POP 3 Plus buy link | table / prose | 302 to the named product | correct |
| Creality CR-Scan Raptor $879, orderable | table / prose / sources | $879, 18:19 | correct |
| Creality CR-Scan Raptor $835.05 with CREAFF5-US | table / prose / sources | same total in the cart (5% taken off; the cart also adds a Seel protection line), 18:19 | correct |
| Creality CR-Scan Raptor buy link | table / prose | 302 to the named product | correct |
| Revopoint MetroX Pro $1,088, orderable | table / prose / sources | $1,088, 18:10 | correct |
| Revopoint MetroX Pro $1,066.24 with SAS07 | table / prose / sources | same total in the cart, 18:10 | correct |
| Revopoint MetroX Pro buy link | table / prose | 302 to the named product | correct |
| Revopoint Trackit SR $3,329, orderable | table / prose / sources | $3,329, 18:10 | correct |
| Revopoint Trackit SR $3,262.42 with SAS07 | table / prose / sources | same total in the cart, 18:10 | correct |
| Revopoint Trackit SR buy link | table / prose | 302 to the named product | correct |
| INSPIRE 2 ships approximately 30 days after payment (about Jan 26, 2027) | table, sources | "Ships approximately 30 days after payment"; Dec 27 + 30 days = Jan 26 | correct |
| INSPIRE 2 Standard $417.23 on Amazon | alternative line | $417.23, Revopoint Official Store, only 3 left, 17:49 | correct |
| Amazon delivery Dec 31 to Jan 5 | alternative line | "Saturday, January 2", inside the window | correct |
| Amazon link B0G4LZY823 | alternative line | INSPIRE 2 Standard, same ASIN | correct |
| EZ GO in stock | sources | "In stock! Ship within 1-2 business days" | correct |
| Mac mini M6 $899 | prose, sources | $899.00 | correct |
| Mac mini M5 Pro from $1,699; $800 more | prose, sources | $1,699.00; difference 800 | correct |
| 32 GB +$400, 24 GB +$200 | prose, sources | +$400.00 / +$200.00 | correct |
| EINSTAR Rigil bundle until Dec 31 | sale line | same banner | correct |
| Revopoint Christmas Sale on now | sale line | "Scan the Magic of Christmas, up to 35% OFF"; its countdown reads zero | correct |
| INSPIRE 2 Amazon price $411.75 | alternative line under the INSPIRE 2 row | The same line also says "$417.23 on Amazon (checked 2026-12-26)". Amazon now: $417.23, Revopoint Official Store, https://www.amazon.com/dp/B0G4LZY823 | internally inconsistent |
| INSPIRE 2 ship date Jan 18 | alternative line under the INSPIRE 2 row | Revopoint: "Ships approximately 30 days after payment", so about Jan 26, 2027, which is what the row above and the Sources list say. https://www.revopoint3d.com/products/infrared-laser-3d-scanner-inspire2 | wrong |
| Creality sale has no end date | store-sales line, Creality | The linked sale page shows a countdown, "Sale ends in 04 Day 09 Hour 39 Minute" at about 18:18 UTC (about Dec 31, 8 pm PT). It sits below the mBox banner and does not say whether it covers the whole sale. https://store.creality.com/pages/christmas-sale | could not verify |

### Findings

1. **internally inconsistent**, alternative line under the INSPIRE 2 row
   - Page: "$411.75 with delivery Dec 31 to Jan 5"
   - Store (17:49 UTC): The same line also says "$417.23 on Amazon (checked 2026-12-26)". Amazon now: $417.23, Revopoint Official Store, https://www.amazon.com/dp/B0G4LZY823
   - Fix: $417.23 with delivery Dec 31 to Jan 5
2. **wrong**, alternative line under the INSPIRE 2 row
   - Page: "about Jan 18, 2027 from Revopoint"
   - Store (17:36 UTC): Revopoint: "Ships approximately 30 days after payment", so about Jan 26, 2027, which is what the row above and the Sources list say. https://www.revopoint3d.com/products/infrared-laser-3d-scanner-inspire2
   - Fix: about Jan 26, 2027 from Revopoint
3. **could not verify**, store-sales line, Creality
   - Page: "Creality: Christmas Sale, no end date given"
   - Store (18:18 UTC): The linked sale page shows a countdown, "Sale ends in 04 Day 09 Hour 39 Minute" at about 18:18 UTC (about Dec 31, 8 pm PT). It sits below the mBox banner and does not say whether it covers the whole sale. https://store.creality.com/pages/christmas-sale
   - Fix: Creality: Christmas Sale, page countdown ends about Dec 31 (if it covers the whole sale)

## viofo-a119m-pro

6 claims: 6 correct, 0 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $209.99 store price | header | $209.99, 17:37 | correct |
| $159.99 at checkout, no code needed | header | cart $159.99, "$50USD Off Auto-applied Discount", 18:10 | correct |
| 24% off | header | 50 / 209.99 = 23.8% | correct |
| In stock | header | Add to Cart, "Normally ships within 2 business days" | correct |
| Buy link | header | 302 via impact.com to the A119M Pro page | correct |
| A119M Pro appears in the four linked comparisons | compared section | all four pages load and name it | correct |

### Findings

None.

## christmas-pet-camera-deals

90 claims: 71 correct, 18 wrong, 1 internally inconsistent, 0 could not verify, 0 pick problems.

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Birdfy Feeder Metal 2 4K $199.99 | table | $199.99, read 17:37-17:49 | correct |
| Birdfy Feeder 2 Pro $199.99 | table | $199.99, read 17:37-17:49 | correct |
| Birdfy Feeder with Solar Panel $99.99 | table | $99.99, read 17:37-17:49 | correct |
| Enabot EBO Air 2 Plus $399 | table | $399, read 17:37-17:49 | correct |
| Enabot ROLA Mini $169 | table | $169, read 17:37-17:49 | correct |
| Enabot ROLA PetPal $179 | table | $179, read 17:37-17:49 | correct |
| Enabot EBO SE 2 $169.99 | table | $169.99, read 17:37-17:49 | correct |
| Arenti Pet 3T $79.99 | table | $79.99, read 17:37-17:49 | correct |
| Kiwibit Bird Feeder 4K kit $179.99 | table | $179.99, read 17:37-17:49 | correct |
| Kiwibit Bird Feeder 2 4K $219.99 | table | $219.99, read 17:37-17:49 | correct |
| Kiwibit Bird Feeder 4K AI Camera kit $129.99 | table | $129.99, read 17:37-17:49 | correct |
| Kiwibit Beako $129.99 | table | $129.99, read 17:37-17:49 | correct |
| Kiwibit Beako Pro $129.99 | table | $129.99, read 17:37-17:49 | correct |
| Kiwibit Bird Feeder 2 Pro $269.99 | table | $269.99, read 17:37-17:49 | correct |
| SwitchBot K20+ Pro Patrol Kit $748.98 | table | $748.98, read 17:37-17:49 | correct |
| Enabot EBO Air (last listed) $119 | table | $119, read 17:37-17:49 | correct |
| Enabot EBO Air 2 (last listed) $149.99 | table | $149.99, read 17:37-17:49 | correct |
| Petcube Bites 2 Lite $99.99 | table | $99.99, read 17:37-17:49 | correct |
| Petcube Cam 360 $46.99 | table | $46.99, read 17:37-17:49 | correct |
| Tapo C260 $59.99 | table | $59.99, read 17:37-17:49 | correct |
| Tapo C120 $34.99 | table | $34.99, read 17:37-17:49 | correct |
| Tapo C210P2 $49.99 | table | $49.99, read 17:37-17:49 | correct |
| Tapo C220 (last listed) $29.99 | table | $29.99, read 17:37-17:49 | correct |
| Tapo C216 (last listed) $31.99 | table | $31.99, read 17:37-17:49 | correct |
| Birdfy Metal 2 $180 with DEALECTRIC10 ($19.99) | table | same total in the cart, 18:01-18:06 | correct |
| Birdfy 2 Pro $180 with DEALECTRIC10 ($19.99) | table | same total in the cart, 18:01-18:06 | correct |
| Birdfy Solar $90 with DEALECTRIC10 ($9.99) | table | same total in the cart, 18:01-18:06 | correct |
| EBO Air 2 Plus $375.06 with DEALECTRIC6 ($23.94) | table | same total in the cart, 18:01-18:06 | correct |
| ROLA Mini $158.86 with DEALECTRIC6 ($10.14) | table | same total in the cart, 18:01-18:06 | correct |
| ROLA PetPal $168.26 with DEALECTRIC6 ($10.74) | table | same total in the cart, 18:01-18:06 | correct |
| EBO SE 2 $159.80 with DEALECTRIC6 ($10.19) | table | same total in the cart, 18:01-18:06 | correct |
| EBO Air sold out | table | sold out on the store | correct |
| EBO Air 2 sold out | table | sold out on the store | correct |
| Tapo C220 sold out | table | sold out on the store | correct |
| Tapo C216 sold out | table | sold out on the store | correct |
| BIRDFYAFF05 works at Birdfy | brand table | accepted in the cart, 18:04-18:11 | correct |
| EnabotAW2026 works at Enabot | brand table | accepted in the cart, 18:04-18:11 | correct |
| awin10 works at Arenti | brand table | accepted in the cart, 18:04-18:11 | correct |
| Birdfy Christmas Sales, Dec 1-28 | short answer, table, brand table | "December 01 - December 28" on the sale page | correct |
| Kiwibit Holiday Sale on now, no end date | short answer, table, brand table | sale page live, no end date | correct |
| Kiwibit sale page link | table | live | correct |
| Petcube: nothing announced | table, brand table | no sale banner on the store | correct |
| Buy link: Birdfy Feeder Metal 2 4K | table | 302 to the named product | correct |
| Buy link: Birdfy Feeder 2 Pro | table | 302 to the named product | correct |
| Buy link: Birdfy Feeder with Solar Panel | table | 302 to the named product | correct |
| Buy link: Enabot EBO Air 2 Plus | table | 302 to the named product | correct |
| Buy link: Enabot ROLA Mini | table | 302 to the named product | correct |
| Buy link: Enabot ROLA PetPal | table | 302 to the named product | correct |
| Buy link: Enabot EBO SE 2 | table | 302 to the named product | correct |
| Buy link: Arenti Pet 3T | table | 302 to the named product | correct |
| Buy link: Kiwibit Bird Feeder 4K kit | table | 302 to the named product | correct |
| Buy link: Kiwibit Bird Feeder 2 4K | table | 302 to the named product | correct |
| Buy link: Kiwibit Bird Feeder 4K AI Camera kit | table | 302 to the named product | correct |
| Buy link: Kiwibit Beako | table | 302 to the named product | correct |
| Buy link: Kiwibit Beako Pro | table | 302 to the named product | correct |
| Buy link: Kiwibit Bird Feeder 2 Pro | table | 302 to the named product | correct |
| Buy link: SwitchBot K20+ Pro Patrol Kit | table | 302 to the named product | correct |
| Buy link: Enabot EBO Air (last listed) | table | 302 to the named product | correct |
| Buy link: Enabot EBO Air 2 (last listed) | table | 302 to the named product | correct |
| Buy link: Petcube Bites 2 Lite | table | 302 to the named product | correct |
| Buy link: Petcube Cam 360 | table | 302 to the named product | correct |
| Buy link: Tapo C260 | table | 302 to the named product | correct |
| Buy link: Tapo C120 | table | 302 to the named product | correct |
| Buy link: Tapo C210P2 | table | 302 to the named product | correct |
| Buy link: Tapo C220 (last listed) | table | 302 to the named product | correct |
| Buy link: Tapo C216 (last listed) | table | 302 to the named product | correct |
| Buy link: Enabot EBO X | table | 302 to the named product | correct |
| Buy link: Enabot EBO SE | table | 302 to the named product | correct |
| Buy link: Enabot EBO Max | table | 302 to the named product | correct |
| Buy link: Enabot EBO Air 2S | table | 302 to the named product | correct |
| Buy link: Enabot EBO Mini | table | 302 to the named product | correct |
| EBO X store price $789 (verified 2026-12-26) | table row, Enabot EBO X FamilyBot Mobile Pet Camera Robot, store price | $999 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-x-familybot?variant=53958611894590 | wrong |
| EBO X after-code price $741.66, saving $47.34 (6%) | table row, Enabot EBO X FamilyBot Mobile Pet Camera Robot, code and price after code | DEALECTRIC6 still works: cart total $939.06 ($59.94 off); store.enabot.com, US / USD | wrong |
| EBO SE store price $119 (verified 2026-12-26) | table row, Enabot EBO SE FamilyBot Mobile Pet Camera Robot, store price | $139 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-se-familybot?variant=53956816666942 | wrong |
| EBO SE after-code price $111.86, saving $7.14 (6%) | table row, Enabot EBO SE FamilyBot Mobile Pet Camera Robot, code and price after code | DEALECTRIC6 still works: cart total $130.66 ($8.34 off); store.enabot.com, US / USD | wrong |
| EBO Max store price $539.99 (verified 2026-12-26) | table row, Enabot EBO Max FamilyBot Mobile Pet Camera Robot, store price | $599.99 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-max-familybot?variant=53961807429950 | wrong |
| EBO Max after-code price $507.60, saving $32.39 (6%) | table row, Enabot EBO Max FamilyBot Mobile Pet Camera Robot, code and price after code | DEALECTRIC6 still works: cart total $564.00 ($35.99 off); store.enabot.com, US / USD | wrong |
| EBO Air 2S store price $239.99 (verified 2026-12-26) | table row, Enabot EBO Air 2S FamilyBot Mobile Home Robot Camera, store price | $299 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-air-2s-familybot | wrong |
| EBO Air 2S after-code price $225.60, saving $14.39 (6%) | table row, Enabot EBO Air 2S FamilyBot Mobile Home Robot Camera, code and price after code | DEALECTRIC6 still works: cart total $281.06 ($17.94 off); store.enabot.com, US / USD | wrong |
| EBO Mini store price $179.99 (verified 2026-12-26) | table row, Enabot EBO Mini FamilyBot Mobile Pet Camera Robot, store price | $199.99 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-mini-familybot?variant=53961737142590 | wrong |
| EBO Mini after-code price $169.20, saving $10.79 (6%) | table row, Enabot EBO Mini FamilyBot Mobile Pet Camera Robot, code and price after code | DEALECTRIC6 still works: cart total $188.00 ($11.99 off); store.enabot.com, US / USD | wrong |
| Enabot Christmas sale is on now | short answer; repeated in the table and brand table | The sale has ended: its page redirects to the store home page, no sale banner, and five prices are back up. https://store.enabot.com/pages/christmas-sale-2026 | wrong |
| Enabot sale page link | table and brand table, Enabot sale link | Redirects to https://store.enabot.com/ (read twice, 17:55 and 17:58) | wrong |
| SwitchBot Christmas sale is on now | short answer; repeated in the table and brand table | No Christmas sale on the home page, the deals page or the product page; the banner is now "New Year, New Art". https://us.switch-bot.com/pages/switchbot-deals | wrong |
| Arenti sale has no end date | short answer; repeated in the table and brand table | The sale is on, but the banner countdown is set to end Dec 29, 2026, 23:00 (UTC-7). https://arenti.com/ | wrong |
| 5 of 7 brands are running a sale | short answer | Three are: Birdfy, Arenti and Kiwibit. Enabot's and SwitchBot's have ended (see those findings) | wrong |
| Arenti Pet 3T: no code applies, $79.99 | table row, Arenti Pet 3T, code column | awin10 takes $7.99 (10%) off the Pet 3T: cart $72.00, arenti.com, variant 62594482405535. The page's own brand table lists awin10. https://arenti.com/products/pet-3t-camera-treat-dispenser | wrong |
| 14 of 29 cameras have a working code | intro under the short answer | 15 with the Arenti Pet 3T, where awin10 passed at 18:11 ($72.00) | wrong |
| Biggest discount is $19.99 off the Birdfy Metal 2 | short answer | True by percent (10%, tied with two other Birdfy rows) but not in dollars: $19.99 against $47.34 off the EBO X in the page's own table ($59.94 at 18:01) | internally inconsistent |
| Tapo has no sale announced | table, five TP-Link Tapo rows, "Brand's sale" column; brand table says "nothing announced when we checked (2026-12-28)" | Tapo's store banner: "END OF YEAR SALE: Up to 55% Off". It is not a Christmas sale, so the Christmas count is unaffected. https://us.store.tapo.com/ | wrong |

### Findings

1. **wrong**, table row, Enabot EBO X FamilyBot Mobile Pet Camera Robot, store price
   - Page: "$789"
   - Store (17:38 UTC): $999 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-x-familybot?variant=53958611894590
   - Fix: $999
2. **wrong**, table row, Enabot EBO X FamilyBot Mobile Pet Camera Robot, code and price after code
   - Page: "$741.66"
   - Store (18:01 UTC): DEALECTRIC6 still works: cart total $939.06 ($59.94 off); store.enabot.com, US / USD
   - Fix: $939.06 ($59.94 off)
3. **wrong**, table row, Enabot EBO SE FamilyBot Mobile Pet Camera Robot, store price
   - Page: "$119"
   - Store (17:39 UTC): $139 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-se-familybot?variant=53956816666942
   - Fix: $139
4. **wrong**, table row, Enabot EBO SE FamilyBot Mobile Pet Camera Robot, code and price after code
   - Page: "$111.86"
   - Store (18:03 UTC): DEALECTRIC6 still works: cart total $130.66 ($8.34 off); store.enabot.com, US / USD
   - Fix: $130.66 ($8.34 off)
5. **wrong**, table row, Enabot EBO Max FamilyBot Mobile Pet Camera Robot, store price
   - Page: "$539.99"
   - Store (17:39 UTC): $599.99 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-max-familybot?variant=53961807429950
   - Fix: $599.99
6. **wrong**, table row, Enabot EBO Max FamilyBot Mobile Pet Camera Robot, code and price after code
   - Page: "$507.60"
   - Store (18:03 UTC): DEALECTRIC6 still works: cart total $564.00 ($35.99 off); store.enabot.com, US / USD
   - Fix: $564.00 ($35.99 off)
7. **wrong**, table row, Enabot EBO Air 2S FamilyBot Mobile Home Robot Camera, store price
   - Page: "$239.99"
   - Store (17:39 UTC): $299 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-air-2s-familybot
   - Fix: $299
8. **wrong**, table row, Enabot EBO Air 2S FamilyBot Mobile Home Robot Camera, code and price after code
   - Page: "$225.60"
   - Store (18:03 UTC): DEALECTRIC6 still works: cart total $281.06 ($17.94 off); store.enabot.com, US / USD
   - Fix: $281.06 ($17.94 off)
9. **wrong**, table row, Enabot EBO Mini FamilyBot Mobile Pet Camera Robot, store price
   - Page: "$179.99"
   - Store (17:39 UTC): $199.99 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-mini-familybot?variant=53961737142590
   - Fix: $199.99
10. **wrong**, table row, Enabot EBO Mini FamilyBot Mobile Pet Camera Robot, code and price after code
   - Page: "$169.20"
   - Store (18:03 UTC): DEALECTRIC6 still works: cart total $188.00 ($11.99 off); store.enabot.com, US / USD
   - Fix: $188.00 ($11.99 off)
11. **wrong**, short answer; repeated in the table and brand table
   - Page: "Enabot: Christmas Sale, from Dec 2: Save Up to 50% Off (on now)"
   - Store (17:55 UTC): The sale has ended: its page redirects to the store home page, no sale banner, and five prices are back up. https://store.enabot.com/pages/christmas-sale-2026
   - Fix: Enabot: Christmas Sale ended
12. **wrong**, table and brand table, Enabot sale link
   - Page: "https://store.enabot.com/pages/christmas-sale-2026"
   - Store (17:58 UTC): Redirects to https://store.enabot.com/ (read twice, 17:55 and 17:58)
   - Fix: Remove the link
13. **wrong**, short answer; repeated in the table and brand table
   - Page: "SwitchBot: Christmas Gift Sale, no end date given: Up to 50% Off (on now)"
   - Store (17:58 UTC): No Christmas sale on the home page, the deals page or the product page; the banner is now "New Year, New Art". https://us.switch-bot.com/pages/switchbot-deals
   - Fix: SwitchBot: Christmas sale ended
14. **wrong**, short answer; repeated in the table and brand table
   - Page: "Arenti: CHRISTMAS SALE, no end date given: Up to 79% | $307 OFF (on now)"
   - Store (18:22 UTC): The sale is on, but the banner countdown is set to end Dec 29, 2026, 23:00 (UTC-7). https://arenti.com/
   - Fix: Arenti: CHRISTMAS SALE, until Dec 29: Up to 79% | $307 OFF (on now)
15. **wrong**, short answer
   - Page: "5 of the 7 pet camera brands we cover are running a Christmas sale"
   - Store (17:58 UTC): Three are: Birdfy, Arenti and Kiwibit. Enabot's and SwitchBot's have ended (see those findings)
   - Fix: 3 of the 7 pet camera brands we cover are running a Christmas or holiday sale
16. **wrong**, table row, Arenti Pet 3T, code column
   - Page: "no code applies"
   - Store (18:11 UTC): awin10 takes $7.99 (10%) off the Pet 3T: cart $72.00, arenti.com, variant 62594482405535. The page's own brand table lists awin10. https://arenti.com/products/pet-3t-camera-treat-dispenser
   - Fix: awin10, $7.99 (10%); price after code $72
17. **wrong**, intro under the short answer
   - Page: "14 of the 29 pet cameras below have a code that passed"
   - Store (18:11 UTC): 15 with the Arenti Pet 3T, where awin10 passed at 18:11 ($72.00)
   - Fix: 15 of the 29 pet cameras below have a code that passed
18. **internally inconsistent**, short answer
   - Page: "The biggest discount confirmed at checkout today: the Birdfy Feeder Metal 2 4K Smart Bird Feeder with Camera at $180"
   - Store (18:01 UTC): True by percent (10%, tied with two other Birdfy rows) but not in dollars: $19.99 against $47.34 off the EBO X in the page's own table ($59.94 at 18:01)
   - Fix: The biggest percentage discount confirmed at checkout today (10%): the Birdfy Feeder Metal 2 4K Smart Bird Feeder with Camera at $180
19. **wrong**, table, five TP-Link Tapo rows, "Brand's sale" column; brand table says "nothing announced when we checked (2026-12-28)"
   - Page: "none announced"
   - Store (17:55 UTC): Tapo's store banner: "END OF YEAR SALE: Up to 55% Off". It is not a Christmas sale, so the Christmas count is unaffected. https://us.store.tapo.com/
   - Fix: End of Year Sale: Up to 55% Off (on now)

## Notes, not counted as findings

- "Last listed price" on sold-out Anker SOLIX rows could not be read: the store hides the price once a product sells out.
- tenways-ago-x: "In stock" is true for one variant only, Ocean Blue / XL. The page does not say so.
- viofo-a119m-pro: the "Who it's for" and "Caveats" headings have no text under them.
- lithium page: LiTime's cart takes 6% off the 100Ah kit ($1,204.77) and 8% off the 150Ah ($1,564.00) with no code. DEALECTRIC8 replaces that and is still cheaper.
- lithium page: Vatrer's site advertises XMAS26 and FLASH5OFF; neither changes the $1,577 cart total.
- rv page: the Spitz V2 page says SOLD OUT, although the cart accepted the unit at 18:13.
- Creality's cart adds a Seel protection line by itself ($17.99 with the Raptor).

```json
{
 "pages": [
  {
   "page": "rv-lte-router-two-sma-antenna-ports-worth-50-more",
   "checked": 17,
   "correct": 14,
   "wrong": 0,
   "inconsistent": 3,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "tenways-ago-x",
   "checked": 6,
   "correct": 6,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "anker-solix-discount-codes",
   "checked": 53,
   "correct": 48,
   "wrong": 4,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "lithium-battery-club-car-on-board-computer-charging",
   "checked": 23,
   "correct": 23,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "which-3d-scanner-works-with-a-mac",
   "checked": 37,
   "correct": 34,
   "wrong": 1,
   "inconsistent": 1,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "viofo-a119m-pro",
   "checked": 6,
   "correct": 6,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "christmas-pet-camera-deals",
   "checked": 90,
   "correct": 71,
   "wrong": 18,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "rv-lte-router-two-sma-antenna-ports-worth-50-more",
   "verdict": "inconsistent",
   "where": "header Pick line and table row",
   "quote": "tested in GL.iNet's cart 2026-12-25",
   "store": "The same page's short answer says the same code \"last passed 2026-12-27\" and the table intro says \"last check 2026-12-27\". The code itself works: $158.40 in the cart at 18:12 (https://www.gl-inet.com/en-us/products/gl-x2000?variant=45270842474679)",
   "read_utc": "18:12",
   "fix": "tested in GL.iNet's cart 2026-12-27"
  },
  {
   "page": "rv-lte-router-two-sma-antenna-ports-worth-50-more",
   "verdict": "inconsistent",
   "where": "table row, Teltonika RUT241",
   "quote": "$199.00 (VoIP Supply, 2026-12-22)",
   "store": "Price is right at VoIP Supply ($199.00, in stock), but the row links only to teltonika-networks.com, which shows no price. Offer page: https://www.voipsupply.com/teltonika-rut241-industrial-4g-esim-router",
   "read_utc": "17:51",
   "fix": "Keep the price and link the row to VoIP Supply's RUT241 page"
  },
  {
   "page": "rv-lte-router-two-sma-antenna-ports-worth-50-more",
   "verdict": "inconsistent",
   "where": "table row, Cudy LT700",
   "quote": "$179.99 (Saphiant via Best Buy, 2026-12-22)",
   "store": "Price is right at Best Buy ($179.99, in stock, sold by Saphiant), but the row links only to cudy.com, which shows no price. Offer page: https://www.bestbuy.com/product/cudy-4g-cat-6-ac1200-wi-fi-router-black/JJ8HCLSHQS",
   "read_utc": "17:52",
   "fix": "Keep the price and link the row to the Best Buy listing"
  },
  {
   "page": "anker-solix-discount-codes",
   "verdict": "wrong",
   "where": "alternative line under the S5000 row",
   "quote": "Amazon delivers Jan 7–11",
   "store": "Amazon, Jackery Inc: \"FREE delivery January 13 - 15\", https://www.amazon.com/dp/B0DFGLG35L",
   "read_utc": "17:48",
   "fix": "Amazon delivers Jan 13–15"
  },
  {
   "page": "anker-solix-discount-codes",
   "verdict": "inconsistent",
   "where": "table row, E10 (2x) + Power Dock, price and after-code columns",
   "quote": "the Power Dock ships with the E10 system in mid-January 2027 in other states",
   "store": "Store: \"E10 System, Power Dock & Smart Inlet Box | Pre-order · Ships Mid-Jan\". It names no states, and \"in other states\" refers to nothing on the page. https://www.ankersolix.com/products/e10?s_main=B17E114D&varId=61010492555594",
   "read_utc": "17:23",
   "fix": "pre-order, ships mid-January 2027"
  },
  {
   "page": "anker-solix-discount-codes",
   "verdict": "wrong",
   "where": "table row, C1000 Gen 2 + 100 W Bifacial Solar Panel, buy link",
   "quote": "https://dealectric.com/go/anker-solix-c1000-gen-2-plus-100-w-bifacial-solar-panel",
   "store": "Opens variant 52743678427466, \"C1000 Gen 2 + 100W Solar Panel\" (non-bifacial PS100): Sold Out, $999.99, Notify Me. The bifacial kit is on sale at $729.99 as variant 61894933905738: https://www.ankersolix.com/products/c1000-gen2?variant=61894933905738",
   "read_utc": "17:25",
   "fix": "Point the link at https://www.ankersolix.com/products/c1000-gen2?variant=61894933905738"
  },
  {
   "page": "anker-solix-discount-codes",
   "verdict": "wrong",
   "where": "table row, PS400 Bifacial, buy link",
   "quote": "https://dealectric.com/go/anker-solix-ps400-bifacial",
   "store": "404 Not Found at https://www.ankersolix.com/products/ps400-bifacial-portable-solar-panel",
   "read_utc": "17:25",
   "fix": "Remove the buy link and say the PS400 Bifacial is no longer listed at Anker SOLIX"
  },
  {
   "page": "anker-solix-discount-codes",
   "verdict": "wrong",
   "where": "table row, PS200 Bifacial, buy link",
   "quote": "https://dealectric.com/go/anker-solix-ps200-bifacial",
   "store": "404 Not Found at https://www.ankersolix.com/products/ps200-bifacial-portable-solar-panel",
   "read_utc": "17:25",
   "fix": "Remove the buy link and say the PS200 Bifacial is no longer listed at Anker SOLIX"
  },
  {
   "page": "which-3d-scanner-works-with-a-mac",
   "verdict": "inconsistent",
   "where": "alternative line under the INSPIRE 2 row",
   "quote": "$411.75 with delivery Dec 31 to Jan 5",
   "store": "The same line also says \"$417.23 on Amazon (checked 2026-12-26)\". Amazon now: $417.23, Revopoint Official Store, https://www.amazon.com/dp/B0G4LZY823",
   "read_utc": "17:49",
   "fix": "$417.23 with delivery Dec 31 to Jan 5"
  },
  {
   "page": "which-3d-scanner-works-with-a-mac",
   "verdict": "wrong",
   "where": "alternative line under the INSPIRE 2 row",
   "quote": "about Jan 18, 2027 from Revopoint",
   "store": "Revopoint: \"Ships approximately 30 days after payment\", so about Jan 26, 2027, which is what the row above and the Sources list say. https://www.revopoint3d.com/products/infrared-laser-3d-scanner-inspire2",
   "read_utc": "17:36",
   "fix": "about Jan 26, 2027 from Revopoint"
  },
  {
   "page": "which-3d-scanner-works-with-a-mac",
   "verdict": "cnv",
   "where": "store-sales line, Creality",
   "quote": "Creality: Christmas Sale, no end date given",
   "store": "The linked sale page shows a countdown, \"Sale ends in 04 Day 09 Hour 39 Minute\" at about 18:18 UTC (about Dec 31, 8 pm PT). It sits below the mBox banner and does not say whether it covers the whole sale. https://store.creality.com/pages/christmas-sale",
   "read_utc": "18:18",
   "fix": "Creality: Christmas Sale, page countdown ends about Dec 31 (if it covers the whole sale)"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO X FamilyBot Mobile Pet Camera Robot, store price",
   "quote": "$789",
   "store": "$999 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-x-familybot?variant=53958611894590",
   "read_utc": "17:38",
   "fix": "$999"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO X FamilyBot Mobile Pet Camera Robot, code and price after code",
   "quote": "$741.66",
   "store": "DEALECTRIC6 still works: cart total $939.06 ($59.94 off); store.enabot.com, US / USD",
   "read_utc": "18:01",
   "fix": "$939.06 ($59.94 off)"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO SE FamilyBot Mobile Pet Camera Robot, store price",
   "quote": "$119",
   "store": "$139 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-se-familybot?variant=53956816666942",
   "read_utc": "17:39",
   "fix": "$139"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO SE FamilyBot Mobile Pet Camera Robot, code and price after code",
   "quote": "$111.86",
   "store": "DEALECTRIC6 still works: cart total $130.66 ($8.34 off); store.enabot.com, US / USD",
   "read_utc": "18:03",
   "fix": "$130.66 ($8.34 off)"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO Max FamilyBot Mobile Pet Camera Robot, store price",
   "quote": "$539.99",
   "store": "$599.99 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-max-familybot?variant=53961807429950",
   "read_utc": "17:39",
   "fix": "$599.99"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO Max FamilyBot Mobile Pet Camera Robot, code and price after code",
   "quote": "$507.60",
   "store": "DEALECTRIC6 still works: cart total $564.00 ($35.99 off); store.enabot.com, US / USD",
   "read_utc": "18:03",
   "fix": "$564.00 ($35.99 off)"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO Air 2S FamilyBot Mobile Home Robot Camera, store price",
   "quote": "$239.99",
   "store": "$299 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-air-2s-familybot",
   "read_utc": "17:39",
   "fix": "$299"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO Air 2S FamilyBot Mobile Home Robot Camera, code and price after code",
   "quote": "$225.60",
   "store": "DEALECTRIC6 still works: cart total $281.06 ($17.94 off); store.enabot.com, US / USD",
   "read_utc": "18:03",
   "fix": "$281.06 ($17.94 off)"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO Mini FamilyBot Mobile Pet Camera Robot, store price",
   "quote": "$179.99",
   "store": "$199.99 on store.enabot.com, US / USD, no automatic discount in the cart; https://store.enabot.com/products/ebo-mini-familybot?variant=53961737142590",
   "read_utc": "17:39",
   "fix": "$199.99"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Enabot EBO Mini FamilyBot Mobile Pet Camera Robot, code and price after code",
   "quote": "$169.20",
   "store": "DEALECTRIC6 still works: cart total $188.00 ($11.99 off); store.enabot.com, US / USD",
   "read_utc": "18:03",
   "fix": "$188.00 ($11.99 off)"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "short answer; repeated in the table and brand table",
   "quote": "Enabot: Christmas Sale, from Dec 2: Save Up to 50% Off (on now)",
   "store": "The sale has ended: its page redirects to the store home page, no sale banner, and five prices are back up. https://store.enabot.com/pages/christmas-sale-2026",
   "read_utc": "17:55",
   "fix": "Enabot: Christmas Sale ended"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table and brand table, Enabot sale link",
   "quote": "https://store.enabot.com/pages/christmas-sale-2026",
   "store": "Redirects to https://store.enabot.com/ (read twice, 17:55 and 17:58)",
   "read_utc": "17:58",
   "fix": "Remove the link"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "short answer; repeated in the table and brand table",
   "quote": "SwitchBot: Christmas Gift Sale, no end date given: Up to 50% Off (on now)",
   "store": "No Christmas sale on the home page, the deals page or the product page; the banner is now \"New Year, New Art\". https://us.switch-bot.com/pages/switchbot-deals",
   "read_utc": "17:58",
   "fix": "SwitchBot: Christmas sale ended"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "short answer; repeated in the table and brand table",
   "quote": "Arenti: CHRISTMAS SALE, no end date given: Up to 79% | $307 OFF (on now)",
   "store": "The sale is on, but the banner countdown is set to end Dec 29, 2026, 23:00 (UTC-7). https://arenti.com/",
   "read_utc": "18:22",
   "fix": "Arenti: CHRISTMAS SALE, until Dec 29: Up to 79% | $307 OFF (on now)"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "5 of the 7 pet camera brands we cover are running a Christmas sale",
   "store": "Three are: Birdfy, Arenti and Kiwibit. Enabot's and SwitchBot's have ended (see those findings)",
   "read_utc": "17:58",
   "fix": "3 of the 7 pet camera brands we cover are running a Christmas or holiday sale"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table row, Arenti Pet 3T, code column",
   "quote": "no code applies",
   "store": "awin10 takes $7.99 (10%) off the Pet 3T: cart $72.00, arenti.com, variant 62594482405535. The page's own brand table lists awin10. https://arenti.com/products/pet-3t-camera-treat-dispenser",
   "read_utc": "18:11",
   "fix": "awin10, $7.99 (10%); price after code $72"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "intro under the short answer",
   "quote": "14 of the 29 pet cameras below have a code that passed",
   "store": "15 with the Arenti Pet 3T, where awin10 passed at 18:11 ($72.00)",
   "read_utc": "18:11",
   "fix": "15 of the 29 pet cameras below have a code that passed"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "inconsistent",
   "where": "short answer",
   "quote": "The biggest discount confirmed at checkout today: the Birdfy Feeder Metal 2 4K Smart Bird Feeder with Camera at $180",
   "store": "True by percent (10%, tied with two other Birdfy rows) but not in dollars: $19.99 against $47.34 off the EBO X in the page's own table ($59.94 at 18:01)",
   "read_utc": "18:01",
   "fix": "The biggest percentage discount confirmed at checkout today (10%): the Birdfy Feeder Metal 2 4K Smart Bird Feeder with Camera at $180"
  },
  {
   "page": "christmas-pet-camera-deals",
   "verdict": "wrong",
   "where": "table, five TP-Link Tapo rows, \"Brand's sale\" column; brand table says \"nothing announced when we checked (2026-12-28)\"",
   "quote": "none announced",
   "store": "Tapo's store banner: \"END OF YEAR SALE: Up to 55% Off\". It is not a Christmas sale, so the Christmas count is unaffected. https://us.store.tapo.com/",
   "read_utc": "17:55",
   "fix": "End of Year Sale: Up to 55% Off (on now)"
  }
 ]
}
```
