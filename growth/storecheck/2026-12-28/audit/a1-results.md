# Audit a1: 7 live pages, read 2026-12-29 17:16 to 17:40 UTC

Stores were read in US / USD view (the Growatt store showed USD but region Japan). Codes were run to the checkout page only: DEALECTRIC10, DEALECTRIC12 and ALLPOWERS26 (ALLPOWERS), DEALECTRIC (BLUETTI), DEALECTRIC6 (Enabot), DEALECTRIC5 (Nature's Generator). Each was run on one to three products; other after-code prices are that percentage of the live store price. "Computed" marks sold-out rows, which cannot go in a cart.

## best-14-inch-matte-portable-monitor-for-sunny-cafes

25 claims: 17 correct, 7 wrong, 1 internally inconsistent, 0 could not verify, 0 pick problems

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Dell P1425 $229.99 on Amazon | header Pick | $229.81 at Amazon, in stock, sold by Amazon ("Dell Pro 14 Plus Portable Monitor - P1425"), https://www.amazon.com/dp/B0CPGQR617 | wrong |
| Dell P1425 $229.99 on Amazon | table row, model cell | $229.81 at Amazon, in stock, sold by Amazon ("Dell Pro 14 Plus Portable Monitor - P1425"), https://www.amazon.com/dp/B0CPGQR617 | wrong |
| Dell P1425 $229.99 on Amazon | table row, price cell | $229.81 at Amazon, in stock, sold by Amazon ("Dell Pro 14 Plus Portable Monitor - P1425"), https://www.amazon.com/dp/B0CPGQR617 | wrong |
| Dell P1425 $229.99 on Amazon | prose, What the differences mean | $229.81 at Amazon, in stock, sold by Amazon ("Dell Pro 14 Plus Portable Monitor - P1425"), https://www.amazon.com/dp/B0CPGQR617 | wrong |
| $80.00 below the M14t Gen 2 | prose | 309.99 - 229.81 = 80.18 | wrong |
| Dell lists P1425 at $244.99 | prose | $259.99, Add to Cart, dell.com https://www.dell.com/en-us/shop/monitors/apd/dell-pro-p-14-portable-monitor-p1425/p1425/6tygg | wrong |
| HP 514pn $329.99 at B&H | table row | $329.99 in stock at B&H | correct |
| HP row price vs its link | table row | the row quotes B&H, both links in the row open hp.com, where the page data gives $339 in stock (https://www.hp.com/us-en/shop/pdp/hp-series-5-pro-14-inch-wqxga-portable-monitor-514pn) | internally inconsistent |
| B&H in stock | sources | In Stock, $329.99 | correct |
| Lenovo M14d $259.99 on Amazon | table row, model cell | $259.99, 10 left | correct |
| Lenovo M14d $259.99 on Amazon | table row, price cell | $259.99, 10 left | correct |
| Lenovo M14d $259.99 on Amazon | prose | $259.99, 10 left | correct |
| Lenovo M14d $259.99 on Amazon | sources | $259.99, 10 left | correct |
| M14d $269.99 at Best Buy | prose | $269.99 (sold by T3Wares) | correct |
| M14t Gen 2 $309.99 at Newegg | table row | $309.99, add to cart (T3Wares) | correct |
| M14t Gen 2 $309.99 and add-to-cart | prose and sources | same | correct |
| Arzopa Z2FC $119.99 at checkout | short answer | cart: $159.99 less $40.00 auto discount = $119.99 | correct |
| Arzopa Z2FC $159.99 at checkout | prose, Brightness and glare | $119.99 at checkout ($159.99 store price, "NEW YEAR SALE: $40 OFF" applied automatically), https://www.arzopa.com/products/z2fc-120hz-portable-monitor. Also contradicts the short answer | wrong |
| link: Amazon B0CPGQR617 (Dell P1425) | table / prose | lands on the named product | correct |
| link: Amazon B0BWFDV6R6 (M14d Raven Black) | table / prose | lands on the named product | correct |
| link: hp.com 514pn page | table / prose | lands on the named product | correct |
| link: Newegg M14t Gen 2 | table / prose | lands on the named product | correct |
| link: /go/arzopa-z2fc (302 to the Z2FC page) | table / prose | lands on the named product | correct |
| link: two internal product pages | table / prose | lands on the named product | correct |
| structure: "in the table" | prose | the M14t row is there | correct |

### Findings

- **wrong**, header Pick: "Pick: Dell Pro 14 Plus P1425, $229.99 on Amazon (checked 2026-12-27)"
  - Store: $229.81 at Amazon, in stock, sold by Amazon ("Dell Pro 14 Plus Portable Monitor - P1425"), https://www.amazon.com/dp/B0CPGQR617 (read 17:18 UTC)
  - Fix: Pick: Dell Pro 14 Plus P1425, $229.81 on Amazon (checked 2026-12-29)
- **wrong**, table row, model cell: "Buy on Amazon: $229.99 on Amazon (checked 2026-12-27)"
  - Store: $229.81 at Amazon, in stock, sold by Amazon ("Dell Pro 14 Plus Portable Monitor - P1425"), https://www.amazon.com/dp/B0CPGQR617 (read 17:18 UTC)
  - Fix: Buy on Amazon: $229.81 on Amazon (checked 2026-12-29)
- **wrong**, table row, price cell: "$229.99 on Amazon (checked 2026-12-27)"
  - Store: $229.81 at Amazon, in stock, sold by Amazon ("Dell Pro 14 Plus Portable Monitor - P1425"), https://www.amazon.com/dp/B0CPGQR617 (read 17:18 UTC)
  - Fix: $229.81 on Amazon (checked 2026-12-29)
- **wrong**, prose, What the differences mean: "The Dell Pro 14 Plus P1425 was $229.99 on Amazon (checked 2026-12-29)"
  - Store: $229.81 at Amazon, in stock, sold by Amazon ("Dell Pro 14 Plus Portable Monitor - P1425"), https://www.amazon.com/dp/B0CPGQR617 (read 17:18 UTC)
  - Fix: The Dell Pro 14 Plus P1425 was $229.81 on Amazon (checked 2026-12-29)
- **wrong**, prose: "$80.00 below the Lenovo ThinkVision M14t Gen 2’s $309.99 Newegg price in the table"
  - Store: 309.99 - 229.81 = 80.18 (read 17:18 UTC)
  - Fix: $80.18 below the Lenovo ThinkVision M14t Gen 2’s $309.99 Newegg price in the table
- **wrong**, prose: "Dell listed the P1425 for $244.99 (read 2026-12-13)"
  - Store: $259.99, Add to Cart, dell.com https://www.dell.com/en-us/shop/monitors/apd/dell-pro-p-14-portable-monitor-p1425/p1425/6tygg (read 17:27 UTC)
  - Fix: Dell lists the P1425 for $259.99 (read 2026-12-29)
- **internally inconsistent**, table row: "$329.99 (B&H, 2026-12-13)"
  - Store: the row quotes B&H, both links in the row open hp.com, where the page data gives $339 in stock (https://www.hp.com/us-en/shop/pdp/hp-series-5-pro-14-inch-wqxga-portable-monitor-514pn) (read 17:38 UTC)
  - Fix: Link the Buy cell to B&H (https://www.bhphotovideo.com/c/product/1937279-REG/hp_b88jwaa_aba_series_5_pro_514pn.html), or quote $339 at hp.com
- **wrong**, prose, Brightness and glare: "The store showed $159.99 at checkout in its 24-hour flash sale on December 13. $159.99:"
  - Store: $119.99 at checkout ($159.99 store price, "NEW YEAR SALE: $40 OFF" applied automatically), https://www.arzopa.com/products/z2fc-120hz-portable-monitor. Also contradicts the short answer (read 17:35 UTC)
  - Fix: The store lists it at $159.99 and takes $40 off automatically, so it is $119.99 at checkout (read 2026-12-29):

## split-phase-power-station-watts-per-120v-leg-transfer-switch

32 claims: 27 correct, 5 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Jackery 5000 Plus $3,499 on Amazon | header Pick | $3,499.00, sold by Jackery Inc | correct |
| Jackery 5000 Plus $3,499 on Amazon | table row | $3,499.00, sold by Jackery Inc | correct |
| Amazon delivery Jan 7-11 | table row, stock cell | FREE delivery January 13 - 15, Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L | wrong |
| station alone sold out at Jackery | table row, stock cell | Station alone $3,499.00, "Pre-order · Ships by Jan. 8", https://www.jackery.com/products/jackery-explorer-5000-plus | wrong |
| Jackery station-only sold out | sources | Station alone $3,499.00, "Pre-order · Ships by Jan. 8", https://www.jackery.com/products/jackery-explorer-5000-plus | wrong |
| Amazon delivery Jan 7-11 | sources | FREE delivery January 13 - 15, Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L | wrong |
| Nature's Generator L6000 $2,399.99, in stock | table row | $2,399.99, Add to cart | correct |
| Nature's Generator L6000 $2,399.99, in stock | Fits table | $2,399.99, Add to cart | correct |
| Nature's Generator L6000 $2,399.99, in stock | sources | $2,399.99, Add to cart | correct |
| DEALECTRIC5: $2,280 | table row | checkout: -$119.99, total $2,280.00 | correct |
| DEALECTRIC5: $2,280 | alternative line | checkout: -$119.99, total $2,280.00 | correct |
| DEALECTRIC5: $2,280 | Fits table | checkout: -$119.99, total $2,280.00 | correct |
| L6000 is $600 under the F3800 Plus's last listed price | alternative line | 2,999.99 - 2,399.99 = 600 | correct |
| Anker F3800 Plus $2,999.99, sold out | table row | SoldOut, 2999.99 | correct |
| Anker F3800 Plus $2,999.99, sold out | sources | SoldOut, 2999.99 | correct |
| EcoFlow DELTA Pro 3 $2,799, every variant sold out | table row | all variants sold out, $2,799 | correct |
| EcoFlow DELTA Pro 3 $2,799, every variant sold out | sources | all variants sold out, $2,799 | correct |
| BLUETTI Apex 300 $1,699, sold out | table row | sold out, $1,699 | correct |
| BLUETTI Apex 300 $1,699, sold out | sources | sold out, $1,699 | correct |
| Growatt 2x HELIOS 3600 + hub $2,899, sold out | table row | sold out, $2,899 | correct |
| Growatt 2x HELIOS 3600 + hub $2,899, sold out | sources | sold out, $2,899 | correct |
| Apex 300 with Hub D1 $1,999 on Amazon, ships now | alternative line | $1,999.00, 2 left, delivery Jan 5 | correct |
| Nature's Generator sale has no end date | store sales line | The linked sale page says "Shop year-end deals from December 26–31, 2026", https://naturesgenerator.com/pages/year-end-sale-2026 | wrong |
| EcoFlow Holiday Sale on now | store sales line | "Holiday Sale" in the store menu (start date not shown) | correct |
| link: Amazon B0DFGLG35L | table | lands on the named product | correct |
| link: Amazon B0FJ1XXXGD | table | lands on the named product | correct |
| link: /go/ L6000 | table | lands on the named product | correct |
| link: /go/ F3800 Plus | table | lands on the named product | correct |
| link: /go/ DELTA Pro 3 | table | lands on the named product | correct |
| link: /go/ Apex 300 | table | lands on the named product | correct |
| link: /go/ Growatt bundle variant | table | lands on the named product | correct |
| link: internal product pages | table | lands on the named product | correct |

### Findings

- **wrong**, table row, stock cell: "Amazon: delivery Jan 7-11, sold by Jackery Inc., non-returnable"
  - Store: FREE delivery January 13 - 15, Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L (read 17:18 UTC)
  - Fix: Amazon: delivery Jan 13-15, sold by Jackery Inc., non-returnable
- **wrong**, table row, stock cell: "station alone sold out at Jackery"
  - Store: Station alone $3,499.00, "Pre-order · Ships by Jan. 8", https://www.jackery.com/products/jackery-explorer-5000-plus (read 17:27 UTC)
  - Fix: station alone on pre-order at Jackery for $3,499, ships by Jan 8 (read 2026-12-29)
- **wrong**, sources: "station-only option sold out, some bundles on pre-order (read 2026-12-08)"
  - Store: Station alone $3,499.00, "Pre-order · Ships by Jan. 8", https://www.jackery.com/products/jackery-explorer-5000-plus (read 17:27 UTC)
  - Fix: station-only option $3,499 on pre-order, ships by Jan 8 (read 2026-12-29)
- **wrong**, sources: "Jackery Explorer 5000 Plus on Amazon: delivery Jan 7-11, sold by Jackery Inc., non-returnable"
  - Store: FREE delivery January 13 - 15, Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L (read 17:18 UTC)
  - Fix: Jackery Explorer 5000 Plus on Amazon: delivery Jan 13-15, sold by Jackery Inc., non-returnable
- **wrong**, store sales line: "Power Up for 2027, no end date given: Get Up to 25% OFF! (on now)"
  - Store: The linked sale page says "Shop year-end deals from December 26–31, 2026", https://naturesgenerator.com/pages/year-end-sale-2026 (read 17:36 UTC)
  - Fix: Year-End Clearance, Dec 26–31: up to 25% off (on now)

## allpowers-black-friday-deals

182 claims: 133 correct, 41 wrong, 7 internally inconsistent, 1 could not verify, 0 pick problems

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: store price $1,068.10 | table row | $1,068.10 | correct |
| ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: DEALECTRIC12, you pay $939.93 | table row | $939.93 (code percentage confirmed in the cart) | correct |
| ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: store price $1,357.79 | table row ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit | $1,387, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818647193 | wrong |
| ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: stock (pre-order, ships Dec 31, 2026, 400 W panels) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: DEALECTRIC12, you pay $1,194.86 | table row ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit | $1,220.56 with DEALECTRIC12 at $1,387, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818647193 | wrong |
| ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: store price $1,278.05 | table row ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit | $1,308.05, https://iallpowers.com/products/allpowers-r2500-v2-600w-solar-panel-2500w-solar-generator-kit | wrong |
| ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: DEALECTRIC12, you pay $1,124.69 | table row ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit | $1,151.09 with DEALECTRIC12 at $1,308.05, https://iallpowers.com/products/allpowers-r2500-v2-600w-solar-panel-2500w-solar-generator-kit | wrong |
| ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: store price $777.10 | table row | $777.10 | correct |
| ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: DEALECTRIC10, you pay $699.39 | table row | $699.39 (code percentage confirmed in the cart) | correct |
| ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: store price $748.60 | table row | $748.60 | correct |
| ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: DEALECTRIC10, you pay $673.74 | table row | $673.74 (code percentage confirmed in the cart) | correct |
| ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: store price $973 | table row ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit | $1,003, https://iallpowers.com/products/allpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w-solar-panel | wrong |
| ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: stock (pre-order, ships Dec 31, 2026, 400 W panel) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: DEALECTRIC10, you pay $875.70 | table row ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit | $882.64 with DEALECTRIC12 at $1,003, https://iallpowers.com/products/allpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w-solar-panel | wrong |
| ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: store price $973 | table row ALLPOWERS S2000 + SP037 400 W Solar Generator Kit | $1,003, https://iallpowers.com/products/allpowers-s2000-solar-generator-portable-power-station-2000w-1500wh-with-sp037-400w-solar-panel | wrong |
| ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: stock (pre-order, ships Dec 31, 2026, 400 W panel) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: DEALECTRIC10, you pay $875.70 | table row ALLPOWERS S2000 + SP037 400 W Solar Generator Kit | $882.64 with DEALECTRIC12 at $1,003, https://iallpowers.com/products/allpowers-s2000-solar-generator-portable-power-station-2000w-1500wh-with-sp037-400w-solar-panel | wrong |
| ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: store price $698 | table row | $698 | correct |
| ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: stock (pre-order, ships Dec 31, 2026, SP037 400W solar panel) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: DEALECTRIC10, you pay $628.20 | table row | $628.20 (code percentage confirmed in the cart) | correct |
| ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: store price $226.10 | table row | $226.10 | correct |
| ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: stock (pre-order, ships Jan 15, 2027, VOLIX P300 power station) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: DEALECTRIC10, you pay $203.49 | table row | $203.49 (code percentage confirmed in the cart) | correct |
| ALLPOWERS P1800 + 600 W Solar Generator Kit: store price $798 | table row | $798 | correct |
| ALLPOWERS P1800 + 600 W Solar Generator Kit: stock (pre-order, ships Jan 11, 2027, SP-039 600W solar panel) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS P1800 + 600 W Solar Generator Kit: DEALECTRIC10, you pay $718.20 | table row | $718.20 (code percentage confirmed in the cart) | correct |
| ALLPOWERS SP037 400 W Foldable Solar Panel: store price $309 | table row ALLPOWERS SP037 400 W Foldable Solar Panel | $339, https://iallpowers.com/products/allpowers-400w-portable-solar-panel | wrong |
| ALLPOWERS SP037 400 W Foldable Solar Panel: stock (pre-order, ships Dec 31, 2026) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS SP037 400 W Foldable Solar Panel: DEALECTRIC10, you pay $278.10 | table row ALLPOWERS SP037 400 W Foldable Solar Panel | $305.10 with DEALECTRIC10 at $339, https://iallpowers.com/products/allpowers-400w-portable-solar-panel | wrong |
| ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: store price $638 | table row | $638 | correct |
| ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: stock (pre-order, ships Jan 11, 2027, SF200 200W solar panel) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: DEALECTRIC10, you pay $574.20 | table row | $574.20 (code percentage confirmed in the cart) | correct |
| ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: store price $811.54 | table row ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit | $793.55, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: DEALECTRIC10, you pay $730.39 | table row ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit | $714.20 with DEALECTRIC10 at $793.55, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081 | wrong |
| ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: store price $898.05 | table row | $898.05 | correct |
| ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: DEALECTRIC10, you pay $808.25 | table row | $808.25 (code percentage confirmed in the cart) | correct |
| ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: store price $888.55 | table row | $888.55 | correct |
| ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: DEALECTRIC10, you pay $799.70 | table row | $799.70 (code percentage confirmed in the cart) | correct |
| ALLPOWERS S2000 Pro Portable Power Station: store price $679.94 | table row ALLPOWERS S2000 Pro Portable Power Station | $664.05, https://iallpowers.com/products/allpowers-2400w-portable-power-station (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS S2000 Pro Portable Power Station: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS S2000 Pro Portable Power Station: ALLPOWERS26, you pay $611.95 | table row ALLPOWERS S2000 Pro Portable Power Station | $597.65 with ALLPOWERS26 at $664.05, https://iallpowers.com/products/allpowers-2400w-portable-power-station | wrong |
| ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: store price $833.15 | table row | $833.15 | correct |
| ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: DEALECTRIC10, you pay $749.84 | table row | $749.84 (code percentage confirmed in the cart) | correct |
| ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: store price $822.05 | table row | $822.05 | correct |
| ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: DEALECTRIC10, you pay $739.85 | table row | $739.85 (code percentage confirmed in the cart) | correct |
| ALLPOWERS P1800 + SE200 200 W Solar Generator Kit: store price $618.55 | table row | $618.55 | correct |
| ALLPOWERS P1800 + SE200 200 W Solar Generator Kit: stock (pre-order, ships Jan 11, 2027, SE200 solar panel) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS P1800 + SE200 200 W Solar Generator Kit: DEALECTRIC10, you pay $556.70 | table row | $556.70 (code percentage confirmed in the cart) | correct |
| ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: store price $1,042.19 | table row ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit | $1,048, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818614425 | wrong |
| ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: stock (pre-order, ships Dec 31, 2026, 400 W panel) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: ALLPOWERS26, you pay $937.98 | table row ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit | $922.24 with DEALECTRIC12 at $1,048, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818614425 | wrong |
| ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: store price $898.19 | table row ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit | $878.10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029853849 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: DEALECTRIC10, you pay $808.38 | table row ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit | $790.29 with DEALECTRIC10 at $878.10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029853849 | wrong |
| ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: store price $862.69 | table row ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit | $843.60, https://iallpowers.com/products/s2000-pro-200w-solar-panel?variant=46377149989017 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: DEALECTRIC10, you pay $776.43 | table row ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit | $759.24 with DEALECTRIC10 at $843.60, https://iallpowers.com/products/s2000-pro-200w-solar-panel?variant=46377149989017 | wrong |
| ALLPOWERS R2500 V2 Portable Power Station: store price $714.89 | table row ALLPOWERS R2500 V2 Portable Power Station | $699, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=48261423005849 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS R2500 V2 Portable Power Station: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS R2500 V2 Portable Power Station: DEALECTRIC10, you pay $643.41 | table row ALLPOWERS R2500 V2 Portable Power Station | $629.10 with DEALECTRIC10 at $699, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=48261423005849 | wrong |
| ALLPOWERS P1800 + 100 W Solar Panel: store price $489.09 | table row ALLPOWERS P1800 + 100 W Solar Panel | $478, https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-100w-solar-panel?variant=68330915070105 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS P1800 + 100 W Solar Panel: stock (pre-order, ships Jan 11, 2027, SE100 100W solar panel) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS P1800 + 100 W Solar Panel: DEALECTRIC10, you pay $440.19 | table row ALLPOWERS P1800 + 100 W Solar Panel | $430.20 with DEALECTRIC10 at $478, https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-100w-solar-panel?variant=68330915070105 | wrong |
| ALLPOWERS P1800 Portable Power Station: store price $449.19 | table row ALLPOWERS P1800 Portable Power Station | $439, https://iallpowers.com/products/allpowers-p1800-portable-power-station-1024wh-1800w (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS P1800 Portable Power Station: stock (no note = in stock) | table row | Add to cart, no notice | correct |
| ALLPOWERS P1800 Portable Power Station: DEALECTRIC10, you pay $404.28 | table row ALLPOWERS P1800 Portable Power Station | $395.10 with DEALECTRIC10 at $439, https://iallpowers.com/products/allpowers-p1800-portable-power-station-1024wh-1800w | wrong |
| ALLPOWERS VOLIX P300 Portable Power Station: store price $142.29 | table row ALLPOWERS VOLIX P300 Portable Power Station | $139, https://iallpowers.com/products/allpowers-volix-p300-portable-power-station (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS VOLIX P300 Portable Power Station: stock (pre-order, ships Jan 15, 2027) | table row | pre-order, same dispatch date and part | correct |
| ALLPOWERS VOLIX P300 Portable Power Station: DEALECTRIC10, you pay $128.07 | table row ALLPOWERS VOLIX P300 Portable Power Station | $125.10 with DEALECTRIC10 at $139, https://iallpowers.com/products/allpowers-volix-p300-portable-power-station | wrong |
| ALLPOWERS R3500 Home Backup Power Station: store price $1,199 | table row | $1,199 | correct |
| ALLPOWERS R3500 Home Backup Power Station: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 Home Backup Power Station: DEALECTRIC12, you pay $1,055.12 | table row | $1,055.12 (computed; a sold-out item cannot be put in the cart) | correct |
| ALLPOWERS R4000 Portable Power Station: store price $1,499 | table row | $1,499 | correct |
| ALLPOWERS R4000 Portable Power Station: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R4000 Portable Power Station: cheapest way is DEALECTRIC10, $1,349.10 | table row ALLPOWERS R4000 Portable Power Station | DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,319.12 at the $1,499 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r4000-power-station | internally inconsistent |
| ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: store price $731 | table row | $731 | correct |
| ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: ALLPOWERS26, you pay $657.90 | table row | $657.90 (computed; a sold-out item cannot be put in the cart) | correct |
| ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: store price $681 | table row | $681 | correct |
| ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: ALLPOWERS26, you pay $612.90 | table row | $612.90 (computed; a sold-out item cannot be put in the cart) | correct |
| ALLPOWERS SP033 200 W Foldable Solar Panel: store price $199 | table row | $199 | correct |
| ALLPOWERS SP033 200 W Foldable Solar Panel: stock (sold out) | table row | sold out | correct |
| ALLPOWERS SP033 200 W Foldable Solar Panel: ALLPOWERS26, you pay $179.10 | table row | $179.10 (computed; a sold-out item cannot be put in the cart) | correct |
| ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: store price $548 | table row | $548 | correct |
| ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: DEALECTRIC10, you pay $493.20 | table row | $493.20 (computed; a sold-out item cannot be put in the cart) | correct |
| ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: store price $2,042 | table row ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit | $2,102, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel?variant=43451053211801 | wrong |
| ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: DEALECTRIC10, you pay $1,837.80 | table row ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit | $1,849.76 with DEALECTRIC12 at $2,102, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel?variant=43451053211801 | wrong |
| ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: store price $1,733 | table row ALLPOWERS R3500 + SP037 400 W Solar Generator Kit | $1,763, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel | wrong |
| ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: DEALECTRIC10, you pay $1,559.70 | table row ALLPOWERS R3500 + SP037 400 W Solar Generator Kit | $1,551.44 with DEALECTRIC12 at $1,763, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel | wrong |
| ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: store price $1,993.10 | table row ALLPOWERS R3500 + SP039 600 W Solar Generator Kit | $2,023.10, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064287385 | wrong |
| ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: DEALECTRIC10, you pay $1,793.79 | table row ALLPOWERS R3500 + SP039 600 W Solar Generator Kit | $1,780.33 with DEALECTRIC12 at $2,023.10, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064287385 | wrong |
| ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: store price $1,463 | table row | $1,463 | correct |
| ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: cheapest way is DEALECTRIC10, $1,316.70 | table row ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit | DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,287.44 at the $1,463 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf200-200w-flexible-solar-panel?variant=43450954383513 | internally inconsistent |
| ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: store price $863 | table row | $863 | correct |
| ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: ALLPOWERS26, you pay $776.70 | table row | $776.70 (computed; a sold-out item cannot be put in the cart) | correct |
| ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: store price $813 | table row | $813 | correct |
| ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: DEALECTRIC10, you pay $731.70 | table row | $731.70 (computed; a sold-out item cannot be put in the cart) | correct |
| ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: store price $1,331 | table row | $1,331 | correct |
| ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: cheapest way is DEALECTRIC10, $1,197.90 | table row ALLPOWERS R3500 + SF200 200 W Solar Generator Kit | DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,171.28 at the $1,331 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf200-200w-flexible-solar-panel?variant=43450954350745 | internally inconsistent |
| ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: store price $2,562.15 | table row ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit | $2,622.15, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153 | wrong |
| ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: DEALECTRIC10, you pay $2,305.94 | table row ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit | $2,307.50 with DEALECTRIC12 at $2,622.15, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153 | wrong |
| ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: store price $1,398.98 | table row | $1,398.98 | correct |
| ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: cheapest way is DEALECTRIC10, $1,259.09 | table row ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit | DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,231.11 at the $1,398.98 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf100-100w-flexible-solar-panel?variant=43450923810969 | internally inconsistent |
| ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: store price $1,298.99 | table row | $1,298.99 | correct |
| ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: cheapest way is DEALECTRIC10, $1,169.10 | table row ALLPOWERS R3500 + SF100 100 W Solar Generator Kit | DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,143.12 at the $1,298.99 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf100-100w-flexible-solar-panel?variant=43450923778201 | internally inconsistent |
| ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit: store price $869.09 | table row ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit | $849, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=49035472273561 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) | wrong |
| ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit: stock (sold out) | table row | sold out | correct |
| ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit: DEALECTRIC10, you pay $782.19 | table row ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit | $764.10 with DEALECTRIC10 at $849, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=49035472273561 | wrong |
| R2500 V2 + SE100 kit $730.39 (store price $811.54) | short answer | cart: $793.55 less $79.35 = $714.20 with DEALECTRIC10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081 | wrong |
| S2000 Pro $611.95 (store price $679.94) | short answer | cart: $664.05 less $66.40 = $597.65 with ALLPOWERS26, https://iallpowers.com/products/allpowers-2400w-portable-power-station | wrong |
| the buy link applies ALLPOWERS26 | short answer | https://dealectric.com/go/allpowers-s2000-pro-1451wh redirects to /discount/DEALECTRIC10, not ALLPOWERS26 (same 10%) | internally inconsistent |
| rows from $1,000 name APBF12 | short answer | No row names APBF12; it ended Dec 14 and the rows from $1,000 name DEALECTRIC12, DEALECTRIC10 or ALLPOWERS26 | wrong |
| the row names the code and the price is the exact cart total | sentence above the table | In "S2000 Pro + SF200" and "S2000 Pro + 2x SF200" two 10% codes give different totals ($657.90 vs $673.20; $776.70 vs $794.79); 10% off the listed $731 and $863 is $657.90 and $776.70 | internally inconsistent |
| Black Friday Finale Nov 27–Dec 4, now over | short answer, prose, sale table | sale page: "NOV 27–DEC 4", event ended | correct |
| No sale on file for ALLPOWERS now | short answer, sale table | no sale banner on the store | correct |
| 30-day price match and free US shipping | prose | both advertised | correct |
| DEALECTRIC10, DEALECTRIC12, ALLPOWERS26 pass | sale table | all three accepted (10%, 12%, 10%) | correct |
| ALLPOWERS26 ends 2026-12-30 | sale table | the code still passes; the store does not publish an end date | could not verify |
| link: /go/allpowers-r2500-v2-2x-se200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-2x-sp037-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-sp039-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-pro-sf100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-pro-se100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-pro-sp037-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-sp037-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-p1800-sp037-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-volix-p300-100w-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-p1800-600w-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-sp037-400w-solar-panel | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-p1800-sf200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-se100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-sf200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-se200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-pro-1451wh | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-pro-2x-se100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-sf100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-p1800-se200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-sp037-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-2x-se100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-pro-se200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-1920wh | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-p1800-100w-amazon | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-p1800-1024wh | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-volix-p300-256wh | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-3168wh | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r4000-3456wh | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-pro-sf200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-sf200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-sp033-200w-solar-panel | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r1500-sf100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-2x-sp037-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-sp037-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-sp039-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-2x-sf200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-pro-2x-sf200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-s2000-2x-sf200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-sf200-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-2x-sp039-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-2x-sf100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r3500-sf100-solar-kit | table row | 302 to the named product and variant | correct |
| link: /go/allpowers-r2500-v2-se160-solar-kit | table row | 302 to the named product and variant | correct |

### Findings

- **wrong**, table row ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: "$1,357.79"
  - Store: $1,387, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818647193 (read 17:23 UTC)
  - Fix: $1,387
- **wrong**, table row ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: "$1,194.86 (12% off)"
  - Store: $1,220.56 with DEALECTRIC12 at $1,387, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818647193 (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $1,220.56 (12% off)
- **wrong**, table row ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: "$1,278.05"
  - Store: $1,308.05, https://iallpowers.com/products/allpowers-r2500-v2-600w-solar-panel-2500w-solar-generator-kit (read 17:23 UTC)
  - Fix: $1,308.05
- **wrong**, table row ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: "$1,124.69 (12% off)"
  - Store: $1,151.09 with DEALECTRIC12 at $1,308.05, https://iallpowers.com/products/allpowers-r2500-v2-600w-solar-panel-2500w-solar-generator-kit (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $1,151.09 (12% off)
- **wrong**, table row ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: "$973"
  - Store: $1,003, https://iallpowers.com/products/allpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w-solar-panel (read 17:23 UTC)
  - Fix: $1,003
- **wrong**, table row ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: "$875.70 (10% off)"
  - Store: $882.64 with DEALECTRIC12 at $1,003, https://iallpowers.com/products/allpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w-solar-panel (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $882.64 (12% off)
- **wrong**, table row ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: "$973"
  - Store: $1,003, https://iallpowers.com/products/allpowers-s2000-solar-generator-portable-power-station-2000w-1500wh-with-sp037-400w-solar-panel (read 17:23 UTC)
  - Fix: $1,003
- **wrong**, table row ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: "$875.70 (10% off)"
  - Store: $882.64 with DEALECTRIC12 at $1,003, https://iallpowers.com/products/allpowers-s2000-solar-generator-portable-power-station-2000w-1500wh-with-sp037-400w-solar-panel (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $882.64 (12% off)
- **wrong**, table row ALLPOWERS SP037 400 W Foldable Solar Panel: "$309"
  - Store: $339, https://iallpowers.com/products/allpowers-400w-portable-solar-panel (read 17:23 UTC)
  - Fix: $339
- **wrong**, table row ALLPOWERS SP037 400 W Foldable Solar Panel: "$278.10 (10% off)"
  - Store: $305.10 with DEALECTRIC10 at $339, https://iallpowers.com/products/allpowers-400w-portable-solar-panel (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $305.10 (10% off)
- **wrong**, table row ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: "$811.54"
  - Store: $793.55, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $793.55
- **wrong**, table row ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: "$730.39 (10% off)"
  - Store: $714.20 with DEALECTRIC10 at $793.55, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081 (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $714.20 (10% off)
- **wrong**, table row ALLPOWERS S2000 Pro Portable Power Station: "$679.94"
  - Store: $664.05, https://iallpowers.com/products/allpowers-2400w-portable-power-station (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $664.05
- **wrong**, table row ALLPOWERS S2000 Pro Portable Power Station: "$611.95 (10% off)"
  - Store: $597.65 with ALLPOWERS26 at $664.05, https://iallpowers.com/products/allpowers-2400w-portable-power-station (read 17:30 UTC)
  - Fix: code ALLPOWERS26, $597.65 (10% off)
- **wrong**, table row ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: "$1,042.19"
  - Store: $1,048, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818614425 (read 17:23 UTC)
  - Fix: $1,048
- **wrong**, table row ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: "$937.98 (10% off)"
  - Store: $922.24 with DEALECTRIC12 at $1,048, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818614425 (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $922.24 (12% off)
- **wrong**, table row ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: "$898.19"
  - Store: $878.10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029853849 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $878.10
- **wrong**, table row ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: "$808.38 (10% off)"
  - Store: $790.29 with DEALECTRIC10 at $878.10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029853849 (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $790.29 (10% off)
- **wrong**, table row ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: "$862.69"
  - Store: $843.60, https://iallpowers.com/products/s2000-pro-200w-solar-panel?variant=46377149989017 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $843.60
- **wrong**, table row ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: "$776.43 (10% off)"
  - Store: $759.24 with DEALECTRIC10 at $843.60, https://iallpowers.com/products/s2000-pro-200w-solar-panel?variant=46377149989017 (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $759.24 (10% off)
- **wrong**, table row ALLPOWERS R2500 V2 Portable Power Station: "$714.89"
  - Store: $699, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=48261423005849 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $699
- **wrong**, table row ALLPOWERS R2500 V2 Portable Power Station: "$643.41 (10% off)"
  - Store: $629.10 with DEALECTRIC10 at $699, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=48261423005849 (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $629.10 (10% off)
- **wrong**, table row ALLPOWERS P1800 + 100 W Solar Panel: "$489.09"
  - Store: $478, https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-100w-solar-panel?variant=68330915070105 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $478
- **wrong**, table row ALLPOWERS P1800 + 100 W Solar Panel: "$440.19 (10% off)"
  - Store: $430.20 with DEALECTRIC10 at $478, https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-100w-solar-panel?variant=68330915070105 (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $430.20 (10% off)
- **wrong**, table row ALLPOWERS P1800 Portable Power Station: "$449.19"
  - Store: $439, https://iallpowers.com/products/allpowers-p1800-portable-power-station-1024wh-1800w (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $439
- **wrong**, table row ALLPOWERS P1800 Portable Power Station: "$404.28 (10% off)"
  - Store: $395.10 with DEALECTRIC10 at $439, https://iallpowers.com/products/allpowers-p1800-portable-power-station-1024wh-1800w (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $395.10 (10% off)
- **wrong**, table row ALLPOWERS VOLIX P300 Portable Power Station: "$142.29"
  - Store: $139, https://iallpowers.com/products/allpowers-volix-p300-portable-power-station (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $139
- **wrong**, table row ALLPOWERS VOLIX P300 Portable Power Station: "$128.07 (10% off)"
  - Store: $125.10 with DEALECTRIC10 at $139, https://iallpowers.com/products/allpowers-volix-p300-portable-power-station (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $125.10 (10% off)
- **internally inconsistent**, table row ALLPOWERS R4000 Portable Power Station: "$1,349.10 (10% off)"
  - Store: DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,319.12 at the $1,499 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r4000-power-station (read 17:23 UTC)
  - Fix: code DEALECTRIC12, $1,319.12 (12% off), last listed price
- **wrong**, table row ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: "$2,042"
  - Store: $2,102, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel?variant=43451053211801 (read 17:23 UTC)
  - Fix: $2,102
- **wrong**, table row ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: "$1,837.80 (10% off)"
  - Store: $1,849.76 with DEALECTRIC12 at $2,102, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel?variant=43451053211801 (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $1,849.76 (12% off)
- **wrong**, table row ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: "$1,733"
  - Store: $1,763, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel (read 17:23 UTC)
  - Fix: $1,763
- **wrong**, table row ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: "$1,559.70 (10% off)"
  - Store: $1,551.44 with DEALECTRIC12 at $1,763, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $1,551.44 (12% off)
- **wrong**, table row ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: "$1,993.10"
  - Store: $2,023.10, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064287385 (read 17:23 UTC)
  - Fix: $2,023.10
- **wrong**, table row ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: "$1,793.79 (10% off)"
  - Store: $1,780.33 with DEALECTRIC12 at $2,023.10, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064287385 (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $1,780.33 (12% off)
- **internally inconsistent**, table row ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: "$1,316.70 (10% off)"
  - Store: DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,287.44 at the $1,463 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf200-200w-flexible-solar-panel?variant=43450954383513 (read 17:23 UTC)
  - Fix: code DEALECTRIC12, $1,287.44 (12% off), last listed price
- **internally inconsistent**, table row ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: "$1,197.90 (10% off)"
  - Store: DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,171.28 at the $1,331 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf200-200w-flexible-solar-panel?variant=43450954350745 (read 17:23 UTC)
  - Fix: code DEALECTRIC12, $1,171.28 (12% off), last listed price
- **wrong**, table row ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: "$2,562.15"
  - Store: $2,622.15, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153 (read 17:23 UTC)
  - Fix: $2,622.15
- **wrong**, table row ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: "$2,305.94 (10% off)"
  - Store: $2,307.50 with DEALECTRIC12 at $2,622.15, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153 (read 17:30 UTC)
  - Fix: code DEALECTRIC12, $2,307.50 (12% off)
- **internally inconsistent**, table row ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: "$1,259.09 (10% off)"
  - Store: DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,231.11 at the $1,398.98 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf100-100w-flexible-solar-panel?variant=43450923810969 (read 17:23 UTC)
  - Fix: code DEALECTRIC12, $1,231.11 (12% off), last listed price
- **internally inconsistent**, table row ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: "$1,169.10 (10% off)"
  - Store: DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,143.12 at the $1,298.99 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf100-100w-flexible-solar-panel?variant=43450923778201 (read 17:23 UTC)
  - Fix: code DEALECTRIC12, $1,143.12 (12% off), last listed price
- **wrong**, table row ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit: "$869.09"
  - Store: $849, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=49035472273561 (the page figure is likely the store price plus the "Worry-Free Purchase" insurance the cart sometimes adds by itself) (read 17:23 UTC)
  - Fix: $849
- **wrong**, table row ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit: "$782.19 (10% off)"
  - Store: $764.10 with DEALECTRIC10 at $849, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=49035472273561 (read 17:30 UTC)
  - Fix: code DEALECTRIC10, $764.10 (10% off)
- **wrong**, short answer: "at $730.39 (store price $811.54) with code DEALECTRIC10"
  - Store: cart: $793.55 less $79.35 = $714.20 with DEALECTRIC10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081 (read 17:30 UTC)
  - Fix: at $714.20 (store price $793.55) with code DEALECTRIC10
- **wrong**, short answer: "at $611.95 (store price $679.94) with code ALLPOWERS26"
  - Store: cart: $664.05 less $66.40 = $597.65 with ALLPOWERS26, https://iallpowers.com/products/allpowers-2400w-portable-power-station (read 17:29 UTC)
  - Fix: at $597.65 (store price $664.05) with code DEALECTRIC10 or ALLPOWERS26
- **internally inconsistent**, short answer: "with code ALLPOWERS26, confirmed in ALLPOWERS's own US cart on Dec 29; the buy link applies it for you at checkout"
  - Store: https://dealectric.com/go/allpowers-s2000-pro-1451wh redirects to /discount/DEALECTRIC10, not ALLPOWERS26 (same 10%) (read 17:17 UTC)
  - Fix: name DEALECTRIC10, the code the link applies
- **wrong**, short answer: "from $1,000, ALLPOWERS's own code APBF12 (12%, to Dec 14) is lower wherever the cart accepts it, so those rows name APBF12"
  - Store: No row names APBF12; it ended Dec 14 and the rows from $1,000 name DEALECTRIC12, DEALECTRIC10 or ALLPOWERS26 (read 17:23 UTC)
  - Fix: from $1,000, our code DEALECTRIC12 (12%) is lower, so those rows name DEALECTRIC12
- **internally inconsistent**, sentence above the table: "DEALECTRIC10 $673.20"
  - Store: In "S2000 Pro + SF200" and "S2000 Pro + 2x SF200" two 10% codes give different totals ($657.90 vs $673.20; $776.70 vs $794.79); 10% off the listed $731 and $863 is $657.90 and $776.70 (read 17:23 UTC)
  - Fix: DEALECTRIC10 $657.90 (and $776.70 instead of $794.79 in the 2x SF200 row)
- **could not verify**, sale table: "ALLPOWERS26 to 2026-12-30"
  - Store: the code still passes; the store does not publish an end date (read 17:29 UTC)
  - Fix: none

## bluetti-elite-200-v2-350w-solar-kit

13 claims: 10 correct, 3 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $1,549, or $1,471.55 with DEALECTRIC (saves $77.45) | where-to-buy line | checkout: $1,549.00 less $77.45 = $1,471.55 | correct |
| $1,549, or $1,471.55 with DEALECTRIC (saves $77.45) | intro | checkout: $1,549.00 less $77.45 = $1,471.55 | correct |
| $1,549, or $1,471.55 with DEALECTRIC (saves $77.45) | code box | checkout: $1,549.00 less $77.45 = $1,471.55 | correct |
| $1,549, or $1,471.55 with DEALECTRIC (saves $77.45) | tested line | checkout: $1,549.00 less $77.45 = $1,471.55 | correct |
| $1,549, or $1,471.55 with DEALECTRIC (saves $77.45) | caveats | checkout: $1,549.00 less $77.45 = $1,471.55 | correct |
| pre-order, station ships late January 2027 | intro | "expected to ship in late January for orders placed on or after Dec. 27" | correct |
| pre-order, station ships late January 2027 | pre-order line | "expected to ship in late January for orders placed on or after Dec. 27" | correct |
| pre-order, station ships late January 2027 | stock and shipping line | "expected to ship in late January for orders placed on or after Dec. 27" | correct |
| pre-order, station ships late January 2027 | caveats | "expected to ship in late January for orders placed on or after Dec. 27" | correct |
| $76.45 less than the parts | intro | Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel) | wrong |
| parts $899 + $649 = $1,548 | caveats | Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel) | wrong |
| kit costs $1 more than the parts, $76.45 less with code | caveats | Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel) | wrong |
| link: /go/ kit | buy lines | 302 to the cart with the kit variant and DEALECTRIC | correct |

### Findings

- **wrong**, intro: "The price through our link is $76.45 less than the parts' separately listed prices on 2026-11-17."
  - Store: Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel) (read 17:36 UTC)
  - Fix: The price through our link is $176.45 less than the parts' separately listed prices ($949 + $699, read 2026-12-29).
- **wrong**, caveats: "The Elite 200 V2 ($899) and a 350 W panel ($649) were listed separately for a total of $1,548 on 2026-11-17."
  - Store: Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel) (read 17:36 UTC)
  - Fix: The Elite 200 V2 ($949) and a 350 W panel ($699) are listed separately for a total of $1,648 (read 2026-12-29).
- **wrong**, caveats: "Compared with that total, the kit costs $1 more at the store price and saves $76.45 with the code."
  - Store: Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel) (read 17:36 UTC)
  - Fix: Compared with that total, the kit saves $99 at the store price and $176.45 with the code.

## pet-camera-robots-3-hours-driving-live-video

25 claims: 25 correct, 0 wrong, 0 internally inconsistent, 0 could not verify, 0 pick problems

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| EBO Air 2 Plus $399, ships now | header Pick | $399, Buy Now, US delivery 5–7 days | correct |
| EBO Air 2 Plus $399, ships now | table row | $399, Buy Now, US delivery 5–7 days | correct |
| EBO Air 2 Plus $399, ships now | prose | $399, Buy Now, US delivery 5–7 days | correct |
| EBO Air 2 Plus $399, ships now | sources | $399, Buy Now, US delivery 5–7 days | correct |
| EBO Air 2 Plus $375.06 with DEALECTRIC6 | header Pick | checkout: less $23.94 = $375.06 | correct |
| EBO Air 2 Plus $375.06 with DEALECTRIC6 | table row | checkout: less $23.94 = $375.06 | correct |
| EBO Air 2S $299 | table row | $299, available | correct |
| EBO Air 2S $299 | sources | $299, available | correct |
| EBO Air 2S $299 | Fits table | $299, available | correct |
| EBO Air 2S $281.06 with DEALECTRIC6 | table row | 6% confirmed in the cart on the Air 2 Plus; the sum holds | correct |
| EBO Max $599.99 | table row | $599.99, available | correct |
| EBO Max $599.99 | sources | $599.99, available | correct |
| EBO Max $564 with DEALECTRIC6 | table row | 6% confirmed in the cart on the Air 2 Plus; the sum holds | correct |
| ROLA PetPal with Treat Dispenser $179 | table row | $179, available | correct |
| ROLA PetPal with Treat Dispenser $179 | sources | $179, available | correct |
| ROLA PetPal with Treat Dispenser $168.26 with DEALECTRIC6 | table row | 6% confirmed in the cart on the Air 2 Plus; the sum holds | correct |
| EBO Air 2S $281.06 | Fits table | same | correct |
| AIONIOS ata05 $239.99 | table row | $239.99, add to cart | correct |
| link: /go/ Air 2 Plus | table / sources | lands on the named product | correct |
| link: /go/ Air 2S | table / sources | lands on the named product | correct |
| link: /go/ EBO Max | table / sources | lands on the named product | correct |
| link: /go/ ROLA PetPal | table / sources | lands on the named product | correct |
| link: AIONIOS page | table / sources | lands on the named product | correct |
| link: FlashPet page | table / sources | lands on the named product | correct |
| link: internal product pages | table / sources | lands on the named product | correct |

### Findings

None.

## best-smartwatch-without-phone

25 claims: 18 correct, 6 wrong, 0 internally inconsistent, 1 could not verify, 0 pick problems

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Apple Watch SE 3 $249 on Amazon, in stock | header Pick | $249.00, Amazon.com, ships in 1–2 days | correct |
| Apple Watch SE 3 $249 on Amazon, in stock | short answer | $249.00, Amazon.com, ships in 1–2 days | correct |
| Apple Watch SE 3 $249 on Amazon, in stock | table row | $249.00, Amazon.com, ships in 1–2 days | correct |
| Apple Watch SE 3 $249 on Amazon, in stock | Use table, child | $249.00, Amazon.com, ships in 1–2 days | correct |
| Apple Watch SE 3 $249 on Amazon, in stock | Use table, adult with iPhone | $249.00, Amazon.com, ships in 1–2 days | correct |
| Galaxy Watch8 not sold by Amazon.com itself | table row | sold by UnrealDeals, ships from Amazon | correct |
| Galaxy Watch8 new from $220.99 | table row | $338.00 new, "Only 6 left in stock", sold by UnrealDeals; the $220.99 offer is "Used - Very Good" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB | wrong |
| Galaxy Watch8 sold out | Use table, Samsung parent | $338.00 new, "Only 6 left in stock", sold by UnrealDeals; the $220.99 offer is "Used - Very Good" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB | wrong |
| Galaxy Watch8 sold out | Use table, adult with Android | $338.00 new, "Only 6 left in stock", sold by UnrealDeals; the $220.99 offer is "Used - Very Good" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB | wrong |
| TickTalk 6 $169.99 on Amazon | table row | $169.99, in stock | correct |
| TickTalk 6 $169.99 on Amazon | Use table | $169.99, in stock | correct |
| Pixel Watch 4 $448.30 on Amazon | table row | $448.34, in stock, sold by Northwind Studio, https://www.amazon.com/dp/B0FJWRJLXX | wrong |
| Pixel Watch 4 $448.30 on Amazon | Use table | $448.34, in stock, sold by Northwind Studio, https://www.amazon.com/dp/B0FJWRJLXX | wrong |
| Amazfit Active Max $169.99 | table row | $169.99, add to cart | correct |
| Amazfit Active Max $169.99 | Use table | $169.99, add to cart | correct |
| Amazfit Active Max $169.99 | sources | $169.99, add to cart | correct |
| TickTalk plans from $9.99/month, $239.76 over two years | prose and sources | FAQ: "starting at $9.99/month"; 9.99 x 24 = 239.76 | correct |
| Amazfit "GIFT MOVEMENT" sale | store sales line | The linked page is a gift guide with no sale and no countdown; the banner reads "GIFT MOVEMENT: Find the perfect gift for how they move", https://us.amazfit.com/pages/amazfit-gift-guide | wrong |
| Amazfit up to 27% off, Dec 12–Jan 3 | store sales line | nothing on the store home page or gift guide names this offer; it may come from the affiliate network | could not verify |
| link: Amazon Apple Watch SE 3 | table | lands on the named product | correct |
| link: Amazon Galaxy Watch8 40 mm LTE | table | lands on the named product | correct |
| link: Amazon TickTalk 6 | table | lands on the named product | correct |
| link: Amazon Pixel Watch 4 41 mm LTE | table | lands on the named product | correct |
| link: /go/ Active Max | table | lands on the named product | correct |
| link: internal product pages | table | lands on the named product | correct |

### Findings

- **wrong**, table row: "other sellers on Amazon had new units from $220.99"
  - Store: $338.00 new, "Only 6 left in stock", sold by UnrealDeals; the $220.99 offer is "Used - Very Good" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB (read 17:38 UTC)
  - Fix: other sellers on Amazon have new units from $338 (used from $220.99)
- **wrong**, Use table, Samsung parent: "The watch was sold out in the latest store check, with a last listed price of $338 (read 2026-12-29)."
  - Store: $338.00 new, "Only 6 left in stock", sold by UnrealDeals; the $220.99 offer is "Used - Very Good" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB (read 17:18 UTC)
  - Fix: It is in stock on Amazon at $338 from a third-party seller (read 2026-12-29).
- **wrong**, Use table, adult with Android: "fits this use and was sold out in the latest store check, with a last listed price of $338 (read 2026-12-29)"
  - Store: $338.00 new, "Only 6 left in stock", sold by UnrealDeals; the $220.99 offer is "Used - Very Good" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB (read 17:18 UTC)
  - Fix: fits this use and is in stock on Amazon at $338 from a third-party seller (read 2026-12-29)
- **wrong**, table row: "$448.30 on Amazon (checked 2026-12-27)"
  - Store: $448.34, in stock, sold by Northwind Studio, https://www.amazon.com/dp/B0FJWRJLXX (read 17:18 UTC)
  - Fix: $448.34 on Amazon (checked 2026-12-29)
- **wrong**, Use table: "$448.30 on Amazon (checked 2026-12-29)"
  - Store: $448.34, in stock, sold by Northwind Studio, https://www.amazon.com/dp/B0FJWRJLXX (read 17:18 UTC)
  - Fix: $448.34 on Amazon (checked 2026-12-29)
- **wrong**, store sales line: "GIFT MOVEMENT, no end date given: Last-minute gift pricing ends in (on now)"
  - Store: The linked page is a gift guide with no sale and no countdown; the banner reads "GIFT MOVEMENT: Find the perfect gift for how they move", https://us.amazfit.com/pages/amazfit-gift-guide (read 17:36 UTC)
  - Fix: remove this sale
- **could not verify**, store sales line: "Save Up to 27% On Select Products This December!, Dec 12–Jan 3 (on now)"
  - Store: nothing on the store home page or gift guide names this offer; it may come from the affiliate network (read 17:39 UTC)
  - Fix: none

## best-portable-power-station-under-150

40 claims: 25 correct, 9 wrong, 1 internally inconsistent, 5 could not verify, 0 pick problems

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| VOLIX P300 $139, $125.10 with DEALECTRIC10 | header Pick | checkout: $139.00 less $13.90 = $125.10 | correct |
| VOLIX P300 $139, $125.10 with DEALECTRIC10 | table row, model cell | checkout: $139.00 less $13.90 = $125.10 | correct |
| VOLIX P300 $139, $125.10 with DEALECTRIC10 | table row, buy cell | checkout: $139.00 less $13.90 = $125.10 | correct |
| VOLIX P300 $139, $125.10 with DEALECTRIC10 | Your use table | checkout: $139.00 less $13.90 = $125.10 | correct |
| P300 pre-order, ships Jan 15, 2027 | short answer | "PRE-ORDER · Estimated dispatch: from Jan 15, 2027" | correct |
| P300 pre-order, ships Jan 15, 2027 | table row | "PRE-ORDER · Estimated dispatch: from Jan 15, 2027" | correct |
| P300 pre-order, ships Jan 15, 2027 | prose, budget paragraph | "PRE-ORDER · Estimated dispatch: from Jan 15, 2027" | correct |
| P300 pre-order, ships Jan 15, 2027 | Your use table | "PRE-ORDER · Estimated dispatch: from Jan 15, 2027" | correct |
| P300 pre-order, ships Jan 15, 2027 | prose, What the meters showed | "PRE-ORDER · Estimated dispatch: from Jan 15, 2027" | correct |
| P300 pre-order, ships Jan 15, 2027 | sources | "PRE-ORDER · Estimated dispatch: from Jan 15, 2027" | correct |
| Elite 10 Mini sold out, last listed $149.99 | short answer | sold out, $149.99 | correct |
| Elite 10 Mini sold out, last listed $149.99 | table row | sold out, $149.99 | correct |
| Elite 10 Mini sold out, last listed $149.99 | budget paragraph | sold out, $149.99 | correct |
| Elite 10 Mini sold out, last listed $149.99 | cost per Wh | sold out, $149.99 | correct |
| Elite 10 Mini sold out, last listed $149.99 | Your use table | sold out, $149.99 | correct |
| Elite 10 Mini sold out, last listed $149.99 | AM radio row | sold out, $149.99 | correct |
| Elite 10 Mini sold out, last listed $149.99 | prose | sold out, $149.99 | correct |
| Elite 10 Mini sold out, last listed $149.99 | Not recommended | sold out, $149.99 | correct |
| Elite 10 Mini sold out, last listed $149.99 | sources | sold out, $149.99 | correct |
| Elite 10 Mini $142.50 with DEALECTRIC | Your use table | sold out, so the code cannot be run in the cart; 149.99 - 7.49 = 142.50 is right | could not verify |
| $0.92 and $1.43 per metered Wh | prose | sums right | correct |
| TRAIL 300 DC $148 / in stock on Amazon | short answer | That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) | wrong |
| TRAIL 300 DC $148 / in stock on Amazon | table row, watch-for cell | That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) | wrong |
| TRAIL 300 DC $148 / in stock on Amazon | table row, price cell | That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) | wrong |
| TRAIL 300 DC $148 / in stock on Amazon | prose, budget paragraph | That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) | wrong |
| TRAIL 300 DC $148 / in stock on Amazon | Your use table | That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) | wrong |
| TRAIL 300 DC $148 / in stock on Amazon | sources | That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) | wrong |
| link: Amazon B0FDQGHXP8 (TRAIL 300 DC) | table row, short answer area, Your use table | That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) | wrong |
| TRAIL 200 DC is $99 at EcoFlow | prose, budget paragraph | $119, available, at EcoFlow (https://us.ecoflow.com/products/trail-series); $99.00 on Amazon (https://www.amazon.com/dp/B0FDQHJWXS) | wrong |
| TRAIL 200 DC $99 (sold out) | sources | $119, available, at EcoFlow (https://us.ecoflow.com/products/trail-series); $99.00 on Amazon (https://www.amazon.com/dp/B0FDQHJWXS) | wrong |
| RIVER 3 230 Wh over $150 on Amazon | prose and sources | $249.00 | correct |
| Westinghouse iGen160s at Lowe's | table row, price cell | lowes.com refuses both curl (403) and the agent's Chrome (tunnel error) | could not verify |
| Westinghouse iGen160s at Lowe's | table row, watch-for cell | lowes.com refuses both curl (403) and the agent's Chrome (tunnel error) | could not verify |
| Westinghouse iGen160s at Lowe's | Not recommended | lowes.com refuses both curl (403) and the agent's Chrome (tunnel error) | could not verify |
| Westinghouse iGen160s at Lowe's | table row, link | lowes.com refuses both curl (403) and the agent's Chrome (tunnel error) | could not verify |
| iGen160s $20.12 below the Elite 10 Mini | Not recommended | 149.99 - 129.87 = 20.12 | correct |
| iGen160s $129.87, in stock, cited to westinghouse.com | sources | westinghouse.com shows $139.00 MSRP and "Where to buy", no $129.87 and no stock, https://westinghouse.com/products/igen160s-portable-power-station | internally inconsistent |
| link: /go/ P300 | table | lands on the named product | correct |
| link: /go/ Elite 10 Mini (sold out, as the page says) | table | lands on the named product | correct |
| link: internal product pages | table | lands on the named product | correct |

### Findings

- **could not verify**, Your use table: "the Elite 10 Mini would be $142.50 through our link when in stock with code DEALECTRIC ($7.49 off, tested 2026-12-24)"
  - Store: sold out, so the code cannot be run in the cart; 149.99 - 7.49 = 142.50 is right (read 17:18 UTC)
  - Fix: none
- **wrong**, short answer: "For USB-C and 12 V, the EcoFlow TRAIL 300 DC is in stock at $148 on Amazon (checked 2026-12-18)."
  - Store: That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) (read 17:36 UTC)
  - Fix: EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)
- **wrong**, table row, watch-for cell: "In stock on Amazon"
  - Store: That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) (read 17:36 UTC)
  - Fix: EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)
- **wrong**, table row, price cell: "$148 on Amazon (checked 2026-12-18)"
  - Store: That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) (read 17:36 UTC)
  - Fix: EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)
- **wrong**, prose, budget paragraph: "The in-stock EcoFlow TRAIL 300 DC now fits the budget for USB-C and 12 V gear."
  - Store: That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) (read 17:36 UTC)
  - Fix: EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)
- **wrong**, Your use table: "EcoFlow TRAIL 300 DC, in stock at $148 on Amazon (checked 2026-12-18)"
  - Store: That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) (read 17:36 UTC)
  - Fix: EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)
- **wrong**, sources: "EcoFlow TRAIL 300 DC: in stock at $148 on Amazon (checked 2026-12-18)"
  - Store: That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) (read 17:36 UTC)
  - Fix: EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)
- **wrong**, table row, short answer area, Your use table: "https://www.amazon.com/dp/B0FDQGHXP8?tag=dealectric-20"
  - Store: That link now lands on a different product: "TRAIL 200 DC, 192Wh, 220W DC", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series) (read 17:36 UTC)
  - Fix: drop the link, or replace the row with a product the listing still sells
- **wrong**, prose, budget paragraph: "EcoFlow's $99 TRAIL 200 DC has no outlet."
  - Store: $119, available, at EcoFlow (https://us.ecoflow.com/products/trail-series); $99.00 on Amazon (https://www.amazon.com/dp/B0FDQHJWXS) (read 17:38 UTC)
  - Fix: EcoFlow's TRAIL 200 DC ($119 at EcoFlow, $99 on Amazon) has no outlet.
- **wrong**, sources: "TRAIL 200 DC $99 (sold out)"
  - Store: $119, available, at EcoFlow (https://us.ecoflow.com/products/trail-series); $99.00 on Amazon (https://www.amazon.com/dp/B0FDQHJWXS) (read 17:38 UTC)
  - Fix: TRAIL 200 DC $119, in stock (read 2026-12-29)
- **could not verify**, table row, price cell: "$129.87 (2026-12-08), in stock"
  - Store: lowes.com refuses both curl (403) and the agent's Chrome (tunnel error) (read 17:27 UTC)
  - Fix: none
- **could not verify**, table row, watch-for cell: "in stock again on 2026-12-08"
  - Store: lowes.com refuses both curl (403) and the agent's Chrome (tunnel error) (read 17:27 UTC)
  - Fix: none
- **could not verify**, Not recommended: "It was back in stock at $129.87 on 2026-12-08"
  - Store: lowes.com refuses both curl (403) and the agent's Chrome (tunnel error) (read 17:27 UTC)
  - Fix: none
- **could not verify**, table row, link: "https://www.lowes.com/pd/Westinghouse-iGen-155-Watt-Hour-Portable-Solar-Generator/1002425260"
  - Store: lowes.com refuses both curl (403) and the agent's Chrome (tunnel error) (read 17:27 UTC)
  - Fix: none
- **internally inconsistent**, sources: "Westinghouse iGen160s: $129.87, in stock (read 2026-12-08)"
  - Store: westinghouse.com shows $139.00 MSRP and "Where to buy", no $129.87 and no stock, https://westinghouse.com/products/igen160s-portable-power-station (read 17:36 UTC)
  - Fix: cite Lowe's for the $129.87 price and stock; westinghouse.com for the specs

```json
{
 "pages": [
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "checked": 25,
   "correct": 17,
   "wrong": 7,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "split-phase-power-station-watts-per-120v-leg-transfer-switch",
   "checked": 32,
   "correct": 27,
   "wrong": 5,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "allpowers-black-friday-deals",
   "checked": 182,
   "correct": 133,
   "wrong": 41,
   "inconsistent": 7,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "bluetti-elite-200-v2-350w-solar-kit",
   "checked": 13,
   "correct": 10,
   "wrong": 3,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "pet-camera-robots-3-hours-driving-live-video",
   "checked": 25,
   "correct": 25,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "best-smartwatch-without-phone",
   "checked": 25,
   "correct": 18,
   "wrong": 6,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "best-portable-power-station-under-150",
   "checked": 40,
   "correct": 25,
   "wrong": 9,
   "inconsistent": 1,
   "cnv": 5,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "verdict": "wrong",
   "where": "header Pick",
   "quote": "Pick: Dell Pro 14 Plus P1425, $229.99 on Amazon (checked 2026-12-27)",
   "store": "$229.81 at Amazon, in stock, sold by Amazon (\"Dell Pro 14 Plus Portable Monitor - P1425\"), https://www.amazon.com/dp/B0CPGQR617",
   "read_utc": "17:18",
   "fix": "Pick: Dell Pro 14 Plus P1425, $229.81 on Amazon (checked 2026-12-29)"
  },
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "verdict": "wrong",
   "where": "table row, model cell",
   "quote": "Buy on Amazon: $229.99 on Amazon (checked 2026-12-27)",
   "store": "$229.81 at Amazon, in stock, sold by Amazon (\"Dell Pro 14 Plus Portable Monitor - P1425\"), https://www.amazon.com/dp/B0CPGQR617",
   "read_utc": "17:18",
   "fix": "Buy on Amazon: $229.81 on Amazon (checked 2026-12-29)"
  },
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "verdict": "wrong",
   "where": "table row, price cell",
   "quote": "$229.99 on Amazon (checked 2026-12-27)",
   "store": "$229.81 at Amazon, in stock, sold by Amazon (\"Dell Pro 14 Plus Portable Monitor - P1425\"), https://www.amazon.com/dp/B0CPGQR617",
   "read_utc": "17:18",
   "fix": "$229.81 on Amazon (checked 2026-12-29)"
  },
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "verdict": "wrong",
   "where": "prose, What the differences mean",
   "quote": "The Dell Pro 14 Plus P1425 was $229.99 on Amazon (checked 2026-12-29)",
   "store": "$229.81 at Amazon, in stock, sold by Amazon (\"Dell Pro 14 Plus Portable Monitor - P1425\"), https://www.amazon.com/dp/B0CPGQR617",
   "read_utc": "17:18",
   "fix": "The Dell Pro 14 Plus P1425 was $229.81 on Amazon (checked 2026-12-29)"
  },
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "verdict": "wrong",
   "where": "prose",
   "quote": "$80.00 below the Lenovo ThinkVision M14t Gen 2’s $309.99 Newegg price in the table",
   "store": "309.99 - 229.81 = 80.18",
   "read_utc": "17:18",
   "fix": "$80.18 below the Lenovo ThinkVision M14t Gen 2’s $309.99 Newegg price in the table"
  },
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "verdict": "wrong",
   "where": "prose",
   "quote": "Dell listed the P1425 for $244.99 (read 2026-12-13)",
   "store": "$259.99, Add to Cart, dell.com https://www.dell.com/en-us/shop/monitors/apd/dell-pro-p-14-portable-monitor-p1425/p1425/6tygg",
   "read_utc": "17:27",
   "fix": "Dell lists the P1425 for $259.99 (read 2026-12-29)"
  },
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "verdict": "inconsistent",
   "where": "table row",
   "quote": "$329.99 (B&H, 2026-12-13)",
   "store": "the row quotes B&H, both links in the row open hp.com, where the page data gives $339 in stock (https://www.hp.com/us-en/shop/pdp/hp-series-5-pro-14-inch-wqxga-portable-monitor-514pn)",
   "read_utc": "17:38",
   "fix": "Link the Buy cell to B&H (https://www.bhphotovideo.com/c/product/1937279-REG/hp_b88jwaa_aba_series_5_pro_514pn.html), or quote $339 at hp.com"
  },
  {
   "page": "best-14-inch-matte-portable-monitor-for-sunny-cafes",
   "verdict": "wrong",
   "where": "prose, Brightness and glare",
   "quote": "The store showed $159.99 at checkout in its 24-hour flash sale on December 13. $159.99:",
   "store": "$119.99 at checkout ($159.99 store price, \"NEW YEAR SALE: $40 OFF\" applied automatically), https://www.arzopa.com/products/z2fc-120hz-portable-monitor. Also contradicts the short answer",
   "read_utc": "17:35",
   "fix": "The store lists it at $159.99 and takes $40 off automatically, so it is $119.99 at checkout (read 2026-12-29):"
  },
  {
   "page": "split-phase-power-station-watts-per-120v-leg-transfer-switch",
   "verdict": "wrong",
   "where": "table row, stock cell",
   "quote": "Amazon: delivery Jan 7-11, sold by Jackery Inc., non-returnable",
   "store": "FREE delivery January 13 - 15, Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L",
   "read_utc": "17:18",
   "fix": "Amazon: delivery Jan 13-15, sold by Jackery Inc., non-returnable"
  },
  {
   "page": "split-phase-power-station-watts-per-120v-leg-transfer-switch",
   "verdict": "wrong",
   "where": "table row, stock cell",
   "quote": "station alone sold out at Jackery",
   "store": "Station alone $3,499.00, \"Pre-order · Ships by Jan. 8\", https://www.jackery.com/products/jackery-explorer-5000-plus",
   "read_utc": "17:27",
   "fix": "station alone on pre-order at Jackery for $3,499, ships by Jan 8 (read 2026-12-29)"
  },
  {
   "page": "split-phase-power-station-watts-per-120v-leg-transfer-switch",
   "verdict": "wrong",
   "where": "sources",
   "quote": "station-only option sold out, some bundles on pre-order (read 2026-12-08)",
   "store": "Station alone $3,499.00, \"Pre-order · Ships by Jan. 8\", https://www.jackery.com/products/jackery-explorer-5000-plus",
   "read_utc": "17:27",
   "fix": "station-only option $3,499 on pre-order, ships by Jan 8 (read 2026-12-29)"
  },
  {
   "page": "split-phase-power-station-watts-per-120v-leg-transfer-switch",
   "verdict": "wrong",
   "where": "sources",
   "quote": "Jackery Explorer 5000 Plus on Amazon: delivery Jan 7-11, sold by Jackery Inc., non-returnable",
   "store": "FREE delivery January 13 - 15, Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L",
   "read_utc": "17:18",
   "fix": "Jackery Explorer 5000 Plus on Amazon: delivery Jan 13-15, sold by Jackery Inc., non-returnable"
  },
  {
   "page": "split-phase-power-station-watts-per-120v-leg-transfer-switch",
   "verdict": "wrong",
   "where": "store sales line",
   "quote": "Power Up for 2027, no end date given: Get Up to 25% OFF! (on now)",
   "store": "The linked sale page says \"Shop year-end deals from December 26–31, 2026\", https://naturesgenerator.com/pages/year-end-sale-2026",
   "read_utc": "17:36",
   "fix": "Year-End Clearance, Dec 26–31: up to 25% off (on now)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit",
   "quote": "$1,357.79",
   "store": "$1,387, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818647193",
   "read_utc": "17:23",
   "fix": "$1,387"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit",
   "quote": "$1,194.86 (12% off)",
   "store": "$1,220.56 with DEALECTRIC12 at $1,387, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818647193",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $1,220.56 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit",
   "quote": "$1,278.05",
   "store": "$1,308.05, https://iallpowers.com/products/allpowers-r2500-v2-600w-solar-panel-2500w-solar-generator-kit",
   "read_utc": "17:23",
   "fix": "$1,308.05"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit",
   "quote": "$1,124.69 (12% off)",
   "store": "$1,151.09 with DEALECTRIC12 at $1,308.05, https://iallpowers.com/products/allpowers-r2500-v2-600w-solar-panel-2500w-solar-generator-kit",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $1,151.09 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit",
   "quote": "$973",
   "store": "$1,003, https://iallpowers.com/products/allpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w-solar-panel",
   "read_utc": "17:23",
   "fix": "$1,003"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit",
   "quote": "$875.70 (10% off)",
   "store": "$882.64 with DEALECTRIC12 at $1,003, https://iallpowers.com/products/allpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w-solar-panel",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $882.64 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS S2000 + SP037 400 W Solar Generator Kit",
   "quote": "$973",
   "store": "$1,003, https://iallpowers.com/products/allpowers-s2000-solar-generator-portable-power-station-2000w-1500wh-with-sp037-400w-solar-panel",
   "read_utc": "17:23",
   "fix": "$1,003"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS S2000 + SP037 400 W Solar Generator Kit",
   "quote": "$875.70 (10% off)",
   "store": "$882.64 with DEALECTRIC12 at $1,003, https://iallpowers.com/products/allpowers-s2000-solar-generator-portable-power-station-2000w-1500wh-with-sp037-400w-solar-panel",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $882.64 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS SP037 400 W Foldable Solar Panel",
   "quote": "$309",
   "store": "$339, https://iallpowers.com/products/allpowers-400w-portable-solar-panel",
   "read_utc": "17:23",
   "fix": "$339"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS SP037 400 W Foldable Solar Panel",
   "quote": "$278.10 (10% off)",
   "store": "$305.10 with DEALECTRIC10 at $339, https://iallpowers.com/products/allpowers-400w-portable-solar-panel",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $305.10 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit",
   "quote": "$811.54",
   "store": "$793.55, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081 (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$793.55"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit",
   "quote": "$730.39 (10% off)",
   "store": "$714.20 with DEALECTRIC10 at $793.55, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $714.20 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS S2000 Pro Portable Power Station",
   "quote": "$679.94",
   "store": "$664.05, https://iallpowers.com/products/allpowers-2400w-portable-power-station (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$664.05"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS S2000 Pro Portable Power Station",
   "quote": "$611.95 (10% off)",
   "store": "$597.65 with ALLPOWERS26 at $664.05, https://iallpowers.com/products/allpowers-2400w-portable-power-station",
   "read_utc": "17:30",
   "fix": "code ALLPOWERS26, $597.65 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit",
   "quote": "$1,042.19",
   "store": "$1,048, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818614425",
   "read_utc": "17:23",
   "fix": "$1,048"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit",
   "quote": "$937.98 (10% off)",
   "store": "$922.24 with DEALECTRIC12 at $1,048, https://iallpowers.com/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818614425",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $922.24 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit",
   "quote": "$898.19",
   "store": "$878.10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029853849 (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$878.10"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit",
   "quote": "$808.38 (10% off)",
   "store": "$790.29 with DEALECTRIC10 at $878.10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029853849",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $790.29 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit",
   "quote": "$862.69",
   "store": "$843.60, https://iallpowers.com/products/s2000-pro-200w-solar-panel?variant=46377149989017 (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$843.60"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit",
   "quote": "$776.43 (10% off)",
   "store": "$759.24 with DEALECTRIC10 at $843.60, https://iallpowers.com/products/s2000-pro-200w-solar-panel?variant=46377149989017",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $759.24 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 Portable Power Station",
   "quote": "$714.89",
   "store": "$699, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=48261423005849 (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$699"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 Portable Power Station",
   "quote": "$643.41 (10% off)",
   "store": "$629.10 with DEALECTRIC10 at $699, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=48261423005849",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $629.10 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS P1800 + 100 W Solar Panel",
   "quote": "$489.09",
   "store": "$478, https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-100w-solar-panel?variant=68330915070105 (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$478"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS P1800 + 100 W Solar Panel",
   "quote": "$440.19 (10% off)",
   "store": "$430.20 with DEALECTRIC10 at $478, https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-100w-solar-panel?variant=68330915070105",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $430.20 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS P1800 Portable Power Station",
   "quote": "$449.19",
   "store": "$439, https://iallpowers.com/products/allpowers-p1800-portable-power-station-1024wh-1800w (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$439"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS P1800 Portable Power Station",
   "quote": "$404.28 (10% off)",
   "store": "$395.10 with DEALECTRIC10 at $439, https://iallpowers.com/products/allpowers-p1800-portable-power-station-1024wh-1800w",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $395.10 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS VOLIX P300 Portable Power Station",
   "quote": "$142.29",
   "store": "$139, https://iallpowers.com/products/allpowers-volix-p300-portable-power-station (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$139"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS VOLIX P300 Portable Power Station",
   "quote": "$128.07 (10% off)",
   "store": "$125.10 with DEALECTRIC10 at $139, https://iallpowers.com/products/allpowers-volix-p300-portable-power-station",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $125.10 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "inconsistent",
   "where": "table row ALLPOWERS R4000 Portable Power Station",
   "quote": "$1,349.10 (10% off)",
   "store": "DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,319.12 at the $1,499 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r4000-power-station",
   "read_utc": "17:23",
   "fix": "code DEALECTRIC12, $1,319.12 (12% off), last listed price"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit",
   "quote": "$2,042",
   "store": "$2,102, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel?variant=43451053211801",
   "read_utc": "17:23",
   "fix": "$2,102"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit",
   "quote": "$1,837.80 (10% off)",
   "store": "$1,849.76 with DEALECTRIC12 at $2,102, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel?variant=43451053211801",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $1,849.76 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R3500 + SP037 400 W Solar Generator Kit",
   "quote": "$1,733",
   "store": "$1,763, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel",
   "read_utc": "17:23",
   "fix": "$1,763"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R3500 + SP037 400 W Solar Generator Kit",
   "quote": "$1,559.70 (10% off)",
   "store": "$1,551.44 with DEALECTRIC12 at $1,763, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp037-400w-solar-panel",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $1,551.44 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R3500 + SP039 600 W Solar Generator Kit",
   "quote": "$1,993.10",
   "store": "$2,023.10, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064287385",
   "read_utc": "17:23",
   "fix": "$2,023.10"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R3500 + SP039 600 W Solar Generator Kit",
   "quote": "$1,793.79 (10% off)",
   "store": "$1,780.33 with DEALECTRIC12 at $2,023.10, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064287385",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $1,780.33 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "inconsistent",
   "where": "table row ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit",
   "quote": "$1,316.70 (10% off)",
   "store": "DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,287.44 at the $1,463 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf200-200w-flexible-solar-panel?variant=43450954383513",
   "read_utc": "17:23",
   "fix": "code DEALECTRIC12, $1,287.44 (12% off), last listed price"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "inconsistent",
   "where": "table row ALLPOWERS R3500 + SF200 200 W Solar Generator Kit",
   "quote": "$1,197.90 (10% off)",
   "store": "DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,171.28 at the $1,331 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf200-200w-flexible-solar-panel?variant=43450954350745",
   "read_utc": "17:23",
   "fix": "code DEALECTRIC12, $1,171.28 (12% off), last listed price"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit",
   "quote": "$2,562.15",
   "store": "$2,622.15, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153",
   "read_utc": "17:23",
   "fix": "$2,622.15"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit",
   "quote": "$2,305.94 (10% off)",
   "store": "$2,307.50 with DEALECTRIC12 at $2,622.15, https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC12, $2,307.50 (12% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "inconsistent",
   "where": "table row ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit",
   "quote": "$1,259.09 (10% off)",
   "store": "DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,231.11 at the $1,398.98 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf100-100w-flexible-solar-panel?variant=43450923810969",
   "read_utc": "17:23",
   "fix": "code DEALECTRIC12, $1,231.11 (12% off), last listed price"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "inconsistent",
   "where": "table row ALLPOWERS R3500 + SF100 100 W Solar Generator Kit",
   "quote": "$1,169.10 (10% off)",
   "store": "DEALECTRIC12 (12% over $1,000, the code the row's own link applies) would be $1,143.12 at the $1,298.99 price; sold out, so not run in the cart. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sf100-100w-flexible-solar-panel?variant=43450923778201",
   "read_utc": "17:23",
   "fix": "code DEALECTRIC12, $1,143.12 (12% off), last listed price"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit",
   "quote": "$869.09",
   "store": "$849, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=49035472273561 (the page figure is likely the store price plus the \"Worry-Free Purchase\" insurance the cart sometimes adds by itself)",
   "read_utc": "17:23",
   "fix": "$849"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "table row ALLPOWERS R2500 V2 + SE160 160 W Solar Generator Kit",
   "quote": "$782.19 (10% off)",
   "store": "$764.10 with DEALECTRIC10 at $849, https://iallpowers.com/products/allpowers-r2500-v2-portable-power-station-2500w-1920wh?variant=49035472273561",
   "read_utc": "17:30",
   "fix": "code DEALECTRIC10, $764.10 (10% off)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "at $730.39 (store price $811.54) with code DEALECTRIC10",
   "store": "cart: $793.55 less $79.35 = $714.20 with DEALECTRIC10, https://iallpowers.com/products/allpower-r2500-plus-100w-solar-panel-2500w-solar-generator-kit-%E5%89%AF%E6%9C%AC?variant=48908029821081",
   "read_utc": "17:30",
   "fix": "at $714.20 (store price $793.55) with code DEALECTRIC10"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "at $611.95 (store price $679.94) with code ALLPOWERS26",
   "store": "cart: $664.05 less $66.40 = $597.65 with ALLPOWERS26, https://iallpowers.com/products/allpowers-2400w-portable-power-station",
   "read_utc": "17:29",
   "fix": "at $597.65 (store price $664.05) with code DEALECTRIC10 or ALLPOWERS26"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "inconsistent",
   "where": "short answer",
   "quote": "with code ALLPOWERS26, confirmed in ALLPOWERS's own US cart on Dec 29; the buy link applies it for you at checkout",
   "store": "https://dealectric.com/go/allpowers-s2000-pro-1451wh redirects to /discount/DEALECTRIC10, not ALLPOWERS26 (same 10%)",
   "read_utc": "17:17",
   "fix": "name DEALECTRIC10, the code the link applies"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "from $1,000, ALLPOWERS's own code APBF12 (12%, to Dec 14) is lower wherever the cart accepts it, so those rows name APBF12",
   "store": "No row names APBF12; it ended Dec 14 and the rows from $1,000 name DEALECTRIC12, DEALECTRIC10 or ALLPOWERS26",
   "read_utc": "17:23",
   "fix": "from $1,000, our code DEALECTRIC12 (12%) is lower, so those rows name DEALECTRIC12"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "inconsistent",
   "where": "sentence above the table",
   "quote": "DEALECTRIC10 $673.20",
   "store": "In \"S2000 Pro + SF200\" and \"S2000 Pro + 2x SF200\" two 10% codes give different totals ($657.90 vs $673.20; $776.70 vs $794.79); 10% off the listed $731 and $863 is $657.90 and $776.70",
   "read_utc": "17:23",
   "fix": "DEALECTRIC10 $657.90 (and $776.70 instead of $794.79 in the 2x SF200 row)"
  },
  {
   "page": "allpowers-black-friday-deals",
   "verdict": "cnv",
   "where": "sale table",
   "quote": "ALLPOWERS26 to 2026-12-30",
   "store": "the code still passes; the store does not publish an end date",
   "read_utc": "17:29",
   "fix": "none"
  },
  {
   "page": "bluetti-elite-200-v2-350w-solar-kit",
   "verdict": "wrong",
   "where": "intro",
   "quote": "The price through our link is $76.45 less than the parts' separately listed prices on 2026-11-17.",
   "store": "Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel)",
   "read_utc": "17:36",
   "fix": "The price through our link is $176.45 less than the parts' separately listed prices ($949 + $699, read 2026-12-29)."
  },
  {
   "page": "bluetti-elite-200-v2-350w-solar-kit",
   "verdict": "wrong",
   "where": "caveats",
   "quote": "The Elite 200 V2 ($899) and a 350 W panel ($649) were listed separately for a total of $1,548 on 2026-11-17.",
   "store": "Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel)",
   "read_utc": "17:36",
   "fix": "The Elite 200 V2 ($949) and a 350 W panel ($699) are listed separately for a total of $1,648 (read 2026-12-29)."
  },
  {
   "page": "bluetti-elite-200-v2-350w-solar-kit",
   "verdict": "wrong",
   "where": "caveats",
   "quote": "Compared with that total, the kit costs $1 more at the store price and saves $76.45 with the code.",
   "store": "Bought apart today: station $949 + 350 W panel $699 = $1,648 (https://www.bluettipower.com/products/elite-200-v2-pv350, https://www.bluettipower.com/products/350w-solar-panel)",
   "read_utc": "17:36",
   "fix": "Compared with that total, the kit saves $99 at the store price and $176.45 with the code."
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "table row",
   "quote": "other sellers on Amazon had new units from $220.99",
   "store": "$338.00 new, \"Only 6 left in stock\", sold by UnrealDeals; the $220.99 offer is \"Used - Very Good\" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB",
   "read_utc": "17:38",
   "fix": "other sellers on Amazon have new units from $338 (used from $220.99)"
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "Use table, Samsung parent",
   "quote": "The watch was sold out in the latest store check, with a last listed price of $338 (read 2026-12-29).",
   "store": "$338.00 new, \"Only 6 left in stock\", sold by UnrealDeals; the $220.99 offer is \"Used - Very Good\" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB",
   "read_utc": "17:18",
   "fix": "It is in stock on Amazon at $338 from a third-party seller (read 2026-12-29)."
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "Use table, adult with Android",
   "quote": "fits this use and was sold out in the latest store check, with a last listed price of $338 (read 2026-12-29)",
   "store": "$338.00 new, \"Only 6 left in stock\", sold by UnrealDeals; the $220.99 offer is \"Used - Very Good\" (Evergreen Renew Tech), https://www.amazon.com/dp/B0F7PX6RSB",
   "read_utc": "17:18",
   "fix": "fits this use and is in stock on Amazon at $338 from a third-party seller (read 2026-12-29)"
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "table row",
   "quote": "$448.30 on Amazon (checked 2026-12-27)",
   "store": "$448.34, in stock, sold by Northwind Studio, https://www.amazon.com/dp/B0FJWRJLXX",
   "read_utc": "17:18",
   "fix": "$448.34 on Amazon (checked 2026-12-29)"
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "Use table",
   "quote": "$448.30 on Amazon (checked 2026-12-29)",
   "store": "$448.34, in stock, sold by Northwind Studio, https://www.amazon.com/dp/B0FJWRJLXX",
   "read_utc": "17:18",
   "fix": "$448.34 on Amazon (checked 2026-12-29)"
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "store sales line",
   "quote": "GIFT MOVEMENT, no end date given: Last-minute gift pricing ends in (on now)",
   "store": "The linked page is a gift guide with no sale and no countdown; the banner reads \"GIFT MOVEMENT: Find the perfect gift for how they move\", https://us.amazfit.com/pages/amazfit-gift-guide",
   "read_utc": "17:36",
   "fix": "remove this sale"
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "cnv",
   "where": "store sales line",
   "quote": "Save Up to 27% On Select Products This December!, Dec 12–Jan 3 (on now)",
   "store": "nothing on the store home page or gift guide names this offer; it may come from the affiliate network",
   "read_utc": "17:39",
   "fix": "none"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "cnv",
   "where": "Your use table",
   "quote": "the Elite 10 Mini would be $142.50 through our link when in stock with code DEALECTRIC ($7.49 off, tested 2026-12-24)",
   "store": "sold out, so the code cannot be run in the cart; 149.99 - 7.49 = 142.50 is right",
   "read_utc": "17:18",
   "fix": "none"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "For USB-C and 12 V, the EcoFlow TRAIL 300 DC is in stock at $148 on Amazon (checked 2026-12-18).",
   "store": "That link now lands on a different product: \"TRAIL 200 DC, 192Wh, 220W DC\", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series)",
   "read_utc": "17:36",
   "fix": "EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "table row, watch-for cell",
   "quote": "In stock on Amazon",
   "store": "That link now lands on a different product: \"TRAIL 200 DC, 192Wh, 220W DC\", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series)",
   "read_utc": "17:36",
   "fix": "EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "table row, price cell",
   "quote": "$148 on Amazon (checked 2026-12-18)",
   "store": "That link now lands on a different product: \"TRAIL 200 DC, 192Wh, 220W DC\", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series)",
   "read_utc": "17:36",
   "fix": "EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "prose, budget paragraph",
   "quote": "The in-stock EcoFlow TRAIL 300 DC now fits the budget for USB-C and 12 V gear.",
   "store": "That link now lands on a different product: \"TRAIL 200 DC, 192Wh, 220W DC\", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series)",
   "read_utc": "17:36",
   "fix": "EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "Your use table",
   "quote": "EcoFlow TRAIL 300 DC, in stock at $148 on Amazon (checked 2026-12-18)",
   "store": "That link now lands on a different product: \"TRAIL 200 DC, 192Wh, 220W DC\", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series)",
   "read_utc": "17:36",
   "fix": "EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "sources",
   "quote": "EcoFlow TRAIL 300 DC: in stock at $148 on Amazon (checked 2026-12-18)",
   "store": "That link now lands on a different product: \"TRAIL 200 DC, 192Wh, 220W DC\", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series)",
   "read_utc": "17:36",
   "fix": "EcoFlow TRAIL 300 DC: no longer on this Amazon listing; $159 and sold out at EcoFlow (read 2026-12-29)"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "table row, short answer area, Your use table",
   "quote": "https://www.amazon.com/dp/B0FDQGHXP8?tag=dealectric-20",
   "store": "That link now lands on a different product: \"TRAIL 200 DC, 192Wh, 220W DC\", ASIN B0FDQHJWXS, $99.00. The TRAIL 300 DC did not come up in an Amazon search; at EcoFlow the station alone is $159 and sold out (https://us.ecoflow.com/products/trail-series)",
   "read_utc": "17:36",
   "fix": "drop the link, or replace the row with a product the listing still sells"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "prose, budget paragraph",
   "quote": "EcoFlow's $99 TRAIL 200 DC has no outlet.",
   "store": "$119, available, at EcoFlow (https://us.ecoflow.com/products/trail-series); $99.00 on Amazon (https://www.amazon.com/dp/B0FDQHJWXS)",
   "read_utc": "17:38",
   "fix": "EcoFlow's TRAIL 200 DC ($119 at EcoFlow, $99 on Amazon) has no outlet."
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "wrong",
   "where": "sources",
   "quote": "TRAIL 200 DC $99 (sold out)",
   "store": "$119, available, at EcoFlow (https://us.ecoflow.com/products/trail-series); $99.00 on Amazon (https://www.amazon.com/dp/B0FDQHJWXS)",
   "read_utc": "17:38",
   "fix": "TRAIL 200 DC $119, in stock (read 2026-12-29)"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "cnv",
   "where": "table row, price cell",
   "quote": "$129.87 (2026-12-08), in stock",
   "store": "lowes.com refuses both curl (403) and the agent's Chrome (tunnel error)",
   "read_utc": "17:27",
   "fix": "none"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "cnv",
   "where": "table row, watch-for cell",
   "quote": "in stock again on 2026-12-08",
   "store": "lowes.com refuses both curl (403) and the agent's Chrome (tunnel error)",
   "read_utc": "17:27",
   "fix": "none"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "cnv",
   "where": "Not recommended",
   "quote": "It was back in stock at $129.87 on 2026-12-08",
   "store": "lowes.com refuses both curl (403) and the agent's Chrome (tunnel error)",
   "read_utc": "17:27",
   "fix": "none"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "cnv",
   "where": "table row, link",
   "quote": "https://www.lowes.com/pd/Westinghouse-iGen-155-Watt-Hour-Portable-Solar-Generator/1002425260",
   "store": "lowes.com refuses both curl (403) and the agent's Chrome (tunnel error)",
   "read_utc": "17:27",
   "fix": "none"
  },
  {
   "page": "best-portable-power-station-under-150",
   "verdict": "inconsistent",
   "where": "sources",
   "quote": "Westinghouse iGen160s: $129.87, in stock (read 2026-12-08)",
   "store": "westinghouse.com shows $139.00 MSRP and \"Where to buy\", no $129.87 and no stock, https://westinghouse.com/products/igen160s-portable-power-station",
   "read_utc": "17:36",
   "fix": "cite Lowe's for the $129.87 price and stock; westinghouse.com for the specs"
  }
 ]
}
```
