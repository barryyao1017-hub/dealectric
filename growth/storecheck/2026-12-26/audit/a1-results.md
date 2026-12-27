# Audit a1 results, 2026-12-27 (17:18 to 17:48 UTC)

Store pages were read in the agent's Chrome (US exit, Phoenix), except some BLUETTI product data, read with curl. Codes were tested in a cart or checkout with nothing bought and no details entered. The brief asks for one tab at a time; two of my read queues overlapped for about six minutes.

A claim repeated in several places on a page is one row, unless each place needs its own correction.

## solar-generator-that-recharges-fastest-from-solar

https://dealectric.com/solar-generator-that-recharges-fastest-from-solar

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| DELTA 3 Plus $719 | header, short table, prose | us.ecoflow.com variant 41826182496329: $719 (reg. $799) | correct |
| DELTA 3 Plus in stock at the EcoFlow US store | short answer, use table, prose (x4) | Add To Cart live, variant available | correct |
| DELTA 3 Plus /go/ link | header, row | 302 to us.ecoflow.com/products/delta-3-plus-portable-power-station | correct |
| Elite 100 V2 $549 at bluettipower.com | row, prose | $549, variant available | correct |
| Elite 100 V2 "ships Jan 20" | row, alternative line, use table, prose | "expected to begin shipping on Jan. 20 for orders placed on or after Dec. 22" | correct |
| Code DEALECTRIC: $521.55, saves $27.45 | row, prose | US cart: DEALECTRIC -$27.45, total $521.55 | correct |
| Elite 100 V2 /go/ link | row, prose | 302 to BLUETTI cart permalink, variant 47048282177755 (Elite 100 V2) | correct |
| Elite 100 V2 $498.99 on Amazon | row | B0F42CSQWG buy box $498.99 (Bluetti) | correct |
| Elite 100 V2 Amazon link | row | lands B0F42CSQWG, right product | correct |
| GEYOTO N1000 $439.99 on Amazon, ships now | alternative line | B0GY8SM98F $439.99, In Stock (GEYOTO Inc.), delivery Jan 11 | correct |
| GEYOTO N1000 Amazon link | alternative line | right product | correct |
| Jackery 5000 Plus $3,499 on Amazon | row (x2) | B0DFGLG35L $3,499.00 (Jackery Inc), delivery Jan 13-15 | correct |
| Jackery 5000 Plus Amazon link | row | right product and configuration | correct |
| F3800 Plus sold out; last listed price $2,999.99 | row, alternative line, use table | Sold Out; page data still carries $2,999.99 | correct |
| F3800 Plus /go/ link | row | 302 to ankersolix.com/products/f3800-plus; the row says sold out | correct |
| Nature's Generator L6000 $2,280 with DEALECTRIC5, ships now | alternative line | checkout: $2,399.99 - $119.99 = $2,280.00 | correct |
| L6000 $600 under the F3800 Plus's last listed price | alternative line | 2,999.99 - 2,399.99 = 600.00 | correct |
| L6000 /go/ link | alternative line | 302 to naturesgenerator.com/products/lithium-6000-power-station | correct |
| Apex 300 + B300K + SolarX 4K $3,299, pre-order, ships early February 2027 | row, differences section | bundle variant 47513131516123 sold out (cart add refused) | wrong |
| Apex bundle "is in stock at bluettipower.com" | use table | sold out | wrong |
| Apex bundle $3,134.05 through this link with DEALECTRIC | row, Buy cell | cannot be added to the cart, so no code price is obtainable | wrong |
| Apex bundle /go/ link | row | 302 to the right product page, but it cannot be ordered there and the row does not say so | wrong |
| C1000 Gen 2 $579.99 on Amazon | row (x2) | B0FN7MSY4L buy box $529.98 (Lightning Deal); regular price $579.99 | wrong |
| C1000 Gen 2 Amazon link | row | right product | correct |
| AC180 sold out at BLUETTI, last listed $549 | row, alternative line, differences section | variant 44099774480603 $549, unavailable; no ship date | correct |
| AC180 $549 on Amazon | row | B0C1SMJTDT $549.00, In Stock, sold by Amazon.com | correct |
| AC180 Amazon link | row | right product | correct |
| ALLPOWERS P1800 $395.10 with DEALECTRIC10, ships now | alternative line | checkout: $439.00 - $43.90 = $395.10 | correct |
| P1800 /go/ link | alternative line | 302 to the P1800 product page with DEALECTRIC10 | correct |
| DELTA Pro Ultra sold out at EcoFlow US | prose | every variant sold out | correct |
| "shortest refill estimate among the stations on this page with measured energy-to-fill figures" | short answer | 1.18 h against 1.85 h (C1000 Gen 2) and 2.72 h (AC180) | correct |
| Store sales on now (EcoFlow, Anker SOLIX Christmas Dec 15-28, E10 Dec 15-28) | sales line | all three banners live | correct |

### Findings

- **wrong**, table row, Price cell
  - Page text: `$3,299 (pre-order, ships early February 2027) on bluettipower.com, 2026-12-24`
  - Store: BLUETTI US, variant 47513131516123: $3,299, available=false; adding it to a US cart returns 'already sold out'. The page still carries the notice 'Limited stock available for preorder. Ships in early February' but every Apex 300 option shown reads Out of Stock. https://www.bluettipower.com/products/apex-300-b300k-solarx-4k (read 17:39 UTC)
  - Fix: $3,299 (sold out; last listed price) on bluettipower.com, 2026-12-27
- **wrong**, table row, Buy cell
  - Page text: `$3,134.05 through this link`
  - Store: BLUETTI US, variant 47513131516123: $3,299, available=false; adding it to a US cart returns 'already sold out'. The page still carries the notice 'Limited stock available for preorder. Ships in early February' but every Apex 300 option shown reads Out of Stock. https://www.bluettipower.com/products/apex-300-b300k-solarx-4k (read 17:39 UTC)
  - Fix: Sold out at bluettipower.com (checked 2026-12-27); drop the after-code price until it can be ordered
- **wrong**, table row, buy link
  - Page text: `https://dealectric.com/go/bluetti-apex-300-b300k-solarx-4k`
  - Store: Right product page, but the bundle cannot be ordered there and the row does not say so. BLUETTI US, variant 47513131516123: $3,299, available=false; adding it to a US cart returns 'already sold out'. The page still carries the notice 'Limited stock available for preorder. Ships in early February' but every Apex 300 option shown reads Out of Stock. https://www.bluettipower.com/products/apex-300-b300k-solarx-4k (read 17:39 UTC)
  - Fix: Mark the row sold out, as the F3800 Plus and AC180 rows are, and add a ships-now alternative
- **wrong**, use table
  - Page text: `BLUETTI Apex 300 + B300K + SolarX 4K is in stock at bluettipower.com and ships early February 2027 (read 2026-12-24).`
  - Store: BLUETTI US, variant 47513131516123: $3,299, available=false; adding it to a US cart returns 'already sold out'. The page still carries the notice 'Limited stock available for preorder. Ships in early February' but every Apex 300 option shown reads Out of Stock. https://www.bluettipower.com/products/apex-300-b300k-solarx-4k (read 17:39 UTC)
  - Fix: BLUETTI Apex 300 + B300K + SolarX 4K, sold out at bluettipower.com (read 2026-12-27). Also remove "The kit ships early February 2027 (BLUETTI, read 2026-12-24)." from the differences section
- **wrong**, table row, product cell and Price cell
  - Page text: `$579.99 on Amazon (checked 2026-12-26)`
  - Store: Amazon B0FN7MSY4L (AnkerDirect): buy box $529.98, a Lightning Deal 7% claimed with about 11 hours left; the regular price in the same box is still $579.99. ankersolix.com deals page lists the C1000 Gen 2 at $529.99 after coupon. https://www.amazon.com/dp/B0FN7MSY4L (read 17:48 UTC)
  - Fix: $529.98 on Amazon (Lightning Deal, checked 2026-12-27; regular price $579.99)

### Notes, not counted

- The Elite 100 V2 at $498.99 on Amazon is quoted for delivery February 2, later than BLUETTI's own January 20 ship date. The page gives no date for the Amazon offer.

## redodo-58-4v-18a-lifepo4-charger

https://dealectric.com/redodo-58-4v-18a-lifepo4-charger

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $149.99 store price (list $209.99) | price block | $149.99, list $209.99 | correct |
| DLECT10 takes $14.99 off (10%) | code block | checkout: DLECT10 -$14.99 on $149.99 | correct |
| $135 after the code | title, price block | $149.99 - $14.99 = $135.00 | correct |
| In stock at Redodo US | stock line | available; "Only 16 item(s) left in stock", delivery Dec 30 - Jan 03 | correct |
| Buy link (code already applied) | buy block | 302 to /discount/DLECT10 redirecting to the charger page | correct |
| Code expires 2027-01-04 | title, code block | the store does not print an end date for this code | could not verify |

### Findings

None.

### Notes, not counted

- The Redodo page carries an old line, "estimated to ship around June 26", beside its live "Order today, expected to be delivered Dec 30 - Jan 03".

## best-solar-generators-60000w-60kw-60kwh-system-cost

https://dealectric.com/best-solar-generators-60000w-60kw-60kwh-system-cost

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| DELTA Pro Ultra X bundle $8,199 | header, row, sums, sources | variant 54714781171785 $8,199 | correct |
| Bundle ships mid-January 2027 (pre-order) | short answer, row, prose, sources | "Orders after Dec. 22: ship mid-Jan. 2027" | correct |
| DELTA Pro Ultra X /go/ link | header, row | 302 to the 1 inverter + 2 batteries variant | correct |
| Extra battery $2,399; 4-pack $9,299 | differences, sources | $2,399 and $9,299 | correct |
| EcoFlow 61.44 kWh build $26,797, $0.44/Wh | short answer, row, sums | 8,199 + 2 x 9,299 = 26,797 | correct |
| Eight single batteries $19,192, $594 more | differences | 8 x 2,399 = 19,192 | correct |
| Smart Control Kit $11,199; build $29,797, $0.48/Wh | row, differences, use table, sources | $11,199 | correct |
| Smart Transfer Kit $9,799; build $28,397, $0.46/Wh | differences, sources | $9,799 | correct |
| Anker E10 2-module bundle + Power Dock $14,198 | row, differences, prose, sources | $14,198 (reg. $14,498) | correct |
| E10 System and Power Dock ship mid-January | short answer, row, prose, sources | "E10 System, Power Dock & Smart Inlet Box / Pre-order - Ships Mid-Jan" | correct |
| "in other states" / For "other states" | row, short answer, prose, sources | Anker no longer names any state split, and the page never says other than which | internally inconsistent |
| E10 /go/ link | row, prose | 302 to the exact bundle (varId 61010492555594); orderable | correct |
| B6000 list price $2,499 | short answer, row, sums, sources | list $2,499 (crossed out) | correct |
| E10 61.44 kWh build $29,192 estimated, $0.48/Wh | short answer, row, differences, use table, prose | the add-on battery sells at $2,200, so $27,398 and $0.45/Wh today | wrong |
| EcoFlow $2,395 less than the E10 build; panel kit $605 more | part-by-part section | $601 less and $2,399 more at the current battery price | wrong |
| EcoFlow has the "Lowest build price on this page" | use table | holds at $26,797 against $27,398, but Anker also advertises a free B6000 on $15,000+; gift not cart-tested | could not verify |
| BLUETTI 3x EnergyPro 6K + AT1 $14,658.50 with DEALECTRIC, ships now | alternative line | US cart: $15,430 - $771.50 = $14,658.50; no ship notice | correct |
| EnergyPro 6K /go/ link | alternative line | 302 to the product URL, which BLUETTI redirects to its EnergyPro 6K page; the $15,430 set is sold there | correct |
| F3800 Plus sold out, last listed $2,999.99 | row, alternative line, not recommended | Sold Out | correct |
| F3800 Plus /go/ link | row | right product; the row says sold out | correct |
| F3800 Plus 53.76 kWh build $31,799.87, $0.59/Wh; both parts sold out | row, not recommended, sources | kit $7,799.99 and BP3800 $1,999.99 in page data, both Sold Out | correct |
| L6000 $2,280 with DEALECTRIC5, ships now | alternative line | checkout total $2,280.00 | correct |
| L6000 /go/ link | alternative line | right product | correct |
| Sol-Ark 60K-3P-480V $15,600 | row, use table, sources | $15,600.00 at Northern Arizona Wind & Sun, Add to Cart live | correct |
| "Sol-Ark's page" link | row, Buy cell | lands on Northern Arizona Wind & Sun, not on Sol-Ark | internally inconsistent |
| Original DELTA Pro Ultra sold out, last listed from $4,399 | prose, sources | all variants sold out, $4,399 shown | correct |
| Store sales on now (EcoFlow, Anker SOLIX Christmas, E10) | sales line | all live | correct |

### Findings

- **wrong**, table row, Cost of that build (also short answer, differences, use table)
  - Page text: `$29,192 estimated with six add-on B6000 batteries at the $2,499 list price`
  - Store: Anker SOLIX US: B6000 add-on $2,200.00 with an auto-applied code (list $2,499.00), and $2,200 inside the E10 configurator. 14,198 + 6 x 2,200 = $27,398, or $0.45 per Wh. The list-price arithmetic itself is right. Anker's E10 sale ends 2026-12-28. https://www.ankersolix.com/products/b6000-battery-module-add-on (read 17:46 UTC)
  - Fix: $27,398 with six add-on B6000 batteries at $2,200 each (Anker sale price through 2026-12-28; $29,192 at the $2,499 list price)
- **wrong**, What a 60 kWh solar generator costs, part by part
  - Page text: `the EcoFlow DELTA Pro Ultra X build costs $2,395 less than the estimated $29,192 Anker SOLIX E10 build`
  - Store: Anker SOLIX US: B6000 add-on $2,200.00 with an auto-applied code (list $2,499.00), and $2,200 inside the E10 configurator. 14,198 + 6 x 2,200 = $27,398, or $0.45 per Wh. The list-price arithmetic itself is right. Anker's E10 sale ends 2026-12-28. https://www.ankersolix.com/products/b6000-battery-module-add-on The same paragraph says the Smart Home Panel 3 build is "$605 more than the Anker build"; at $27,398 it is $2,399 more. (read 17:46 UTC)
  - Fix: the EcoFlow DELTA Pro Ultra X build costs $601 less than the $27,398 Anker SOLIX E10 build; with the Smart Home Panel 3 kit it costs $2,399 more
- **cnv**, use table
  - Page text: `Lowest build price on this page for about 60 kWh of storage`
  - Store: Holds on the prices read ($26,797 against $27,398). But Anker's E10 page also advertises 'Spend $15,000+, Get a B6000 Battery Module'. If that applies to this order, five paid batteries make 61.44 kWh for $25,198, below EcoFlow. I did not confirm the gift in a cart. https://www.ankersolix.com/products/e10 (read 17:47 UTC)
  - Fix: Check the gift in Anker's cart; if it applies, name the E10 as cheapest through 2026-12-28
- **inconsistent**, table row, Price cell (also short answer, prose, sources)
  - Page text: `the Power Dock ships with the E10 system in mid-January 2027 in other states`
  - Store: Anker now shows one notice with no state split: 'E10 System, Power Dock & Smart Inlet Box | Pre-order - Ships Mid-Jan'. The page never says which states 'other' excludes. Anker's own deals page says the Power Dock ships early January. https://www.ankersolix.com/products/e10 (read 17:46 UTC)
  - Fix: pre-order; the E10 system and Power Dock ship mid-January 2027
- **inconsistent**, table row, Buy cell
  - Page text: `Sol-Ark's page`
  - Store: The link opens the seller Northern Arizona Wind & Sun (solar-electric.com), $15,600.00. https://www.solar-electric.com/sol-ark-sa-60k-3p-480v-n-pre-wired-hybrid-inverter-system.html (read 17:27 UTC)
  - Fix: Northern Arizona Wind & Sun

### Notes, not counted

- EcoFlow's extra batteries are themselves on pre-order ("Ships in early January"); the page mentions a ship date only for the bundle.
- A cheaper route to the EcoFlow build with Smart Home Panel 3 exists: the 4-battery panel kit at $15,599 plus a 4-pack and a 2-pack is $29,597, $200 under the page's $29,797.

## best-nas-for-pihole-adguard-wireguard-vpn

https://dealectric.com/best-nas-for-pihole-adguard-wireguard-vpn

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| DXP2800 $379.99 at ai.ugreen.com | header, row | sale price $379.99, but Sold out | correct |
| DXP2800 "in stock at UGREEN" (short answer) | short answer | Sold out; cart add refused | wrong |
| DXP2800 "in stock at UGREEN" (plan table) | plan table | Sold out | wrong |
| DXP2800 "in stock at UGREEN" (UGOS section) | WireGuard section | Sold out | wrong |
| DXP2800 /go/ link | header, row, prose | 302 to the right variant, but it cannot be ordered there and the page does not say so | wrong |
| AS5402T in stock at $346.99 on Amazon | short answer, row, plan table | B0C5MB5MTS $346.99, In Stock (A+NAS) | correct |
| AS5402T Amazon link | short answer, row, prose | right product | correct |
| TS-264-8G in stock at $489 on Amazon | row, plan table | B0GTWWJK9V $489.00, In Stock (Amazon.com) | correct |
| TS-264-8G Amazon link | row, prose | right product | correct |
| DS225+ $364.99 on Amazon | row | B0FB7KQLR1 $364.99, In Stock | correct |
| DS225+ Amazon link | row | right product | correct |
| Store sales on now (UGREEN Up to 45%; NAS Up to 18%) | sales line | both live | correct |

### Findings

- **pick**, header Pick line and short answer
  - Page text: `Pick: UGREEN NASync DXP2800: $379.99 on ai.ugreen.com (checked 2026-12-26)`
  - Store: The pick is unavailable at the only seller the page links. UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826 (read 17:48 UTC)
  - Fix: Mark the DXP2800 sold out at UGREEN and lead with an orderable pick (the Asustor AS5402T is in stock at $346.99 on Amazon), or link a seller that has the DXP2800
- **wrong**, short answer
  - Page text: `(in stock at UGREEN for $379.99 on 2026-12-18)`
  - Store: UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826 (read 17:48 UTC)
  - Fix: (sold out at UGREEN, last listed at $379.99, read 2026-12-27)
- **wrong**, plan table
  - Page text: `UGREEN DXP2800 (in stock at UGREEN for $379.99, read 2026-12-18)`
  - Store: UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826 (read 17:48 UTC)
  - Fix: UGREEN DXP2800 (sold out at UGREEN, last listed at $379.99, read 2026-12-27)
- **wrong**, WireGuard on each NAS OS section
  - Page text: `UGREEN NASync DXP2800, diskless, in stock at UGREEN for $379.99 (read 2026-12-18)`
  - Store: UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826 (read 17:48 UTC)
  - Fix: UGREEN NASync DXP2800, diskless, sold out at UGREEN (read 2026-12-27)
- **wrong**, header, table row and prose buy link
  - Page text: `https://dealectric.com/go/ugreen-nasync-dxp2800`
  - Store: Right product, but it cannot be ordered there and the page does not say so. UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826 (read 17:48 UTC)
  - Fix: Show "(sold out; last listed price)" in the row and add a ships-now alternative

### Notes, not counted

- UGREEN's main-store sale page shows a countdown (about 8 hours left at 17:45 UTC) where the page says "no end date given".

## keychron-k5-qmk-wireless-version-2

https://dealectric.com/keychron-k5-qmk-wireless-version-2

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $69.99 (list $99.99) | title, price block | RGB / Banana variant $69.99, regular $99.99 | correct |
| In stock at Keychron US | stock line | linked variant (RGB / Banana) available | correct |
| No Keychron code | code line | store: "No discount code can be used for the K5 Version 2" | correct |
| Buy link | buy block | 302 to the K5 V2, variant 42078859755609 | correct |
| Keychron Holiday Sale on now, up to 40% plus $30 off $300+ | sales line | banner live | correct |

### Findings

None.

### Notes, not counted

- Only the Banana switch is in stock ($69.99 RGB, $76.99 hot-swappable). Red and Brown are sold out in every version, and the page lists all three switches without saying so.
- The sale page counts down 4 days 11 hours where the page says "no end date given".
- The "Who it's for" and "Caveats" headings have nothing under them.

## uperfect-be157bu-15-7-inch-4k-touch

https://dealectric.com/uperfect-be157bu-15-7-inch-4k-touch

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $299.99 store price | price block | $299.99 | correct |
| $270 at checkout from the Buy 1 Get 10% Off sale | title, price block | checkout: MERRY CHRISTMAS: BUY 1 GET 10% OFF -$29.99, subtotal $270.00 | correct |
| In stock at UPERFECT US | stock line | "In stock, ready to ship" | correct |
| Buy link | buy block | 302 to uperfect.com/products/15-7-inch-4k-touch-screen (BE157BU) | correct |

### Findings

None.

### Notes, not counted

- The product page advertises a "2-Year Warranty"; our page says 1 year standard, 2 years for UClub members (outside the claim kinds, not counted).

## dabbsson-discount-codes

https://dealectric.com/dabbsson-discount-codes

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| 2000L $648 on Amazon | table, product by product | B0DTTVWHBG $648.00, In Stock | correct |
| 2000L Amazon link | table | right product | correct |
| DBS2100 Pro $799 on Amazon | table, product by product | B0DGFTVC4J $799.00, In Stock ("Save 8% at checkout" also shown) | correct |
| DBS2100 Pro Amazon link | table | right product, DBS2100Pro alone | correct |
| 3000L $962 on Amazon | table, product by product | B0F2TKY83D $962.00, In Stock | correct |
| 3000L Amazon link | table | right product | correct |
| "sold on Amazon.com for $X on Amazon" | product by product (all three) | names the seller twice in one sentence | internally inconsistent |

### Findings

- **inconsistent**, product by product, all three paragraphs
  - Page text: `is sold on Amazon.com for $648 on Amazon (checked 2026-12-25)`
  - Store: Prices are right ($648, $799, $962); the sentence names the seller twice. The $799 and $962 paragraphs repeat it. https://www.amazon.com/dp/B0DTTVWHBG (read 17:20 UTC)
  - Fix: is sold on Amazon.com for $648 (checked 2026-12-25)

### Notes, not counted

- The DBS2100 Pro shows "Save 8% at checkout" on Amazon. The page says coupons appear on Amazon's page, so this is not an error.

```json
{
 "pages": [
  {
   "page": "solar-generator-that-recharges-fastest-from-solar",
   "checked": 32,
   "correct": 27,
   "wrong": 5,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "redodo-58-4v-18a-lifepo4-charger",
   "checked": 6,
   "correct": 5,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "best-solar-generators-60000w-60kw-60kwh-system-cost",
   "checked": 27,
   "correct": 22,
   "wrong": 2,
   "inconsistent": 2,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "best-nas-for-pihole-adguard-wireguard-vpn",
   "checked": 12,
   "correct": 8,
   "wrong": 4,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 1
  },
  {
   "page": "keychron-k5-qmk-wireless-version-2",
   "checked": 5,
   "correct": 5,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "uperfect-be157bu-15-7-inch-4k-touch",
   "checked": 4,
   "correct": 4,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "dabbsson-discount-codes",
   "checked": 7,
   "correct": 6,
   "wrong": 0,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "solar-generator-that-recharges-fastest-from-solar",
   "verdict": "wrong",
   "where": "table row, Price cell",
   "quote": "$3,299 (pre-order, ships early February 2027) on bluettipower.com, 2026-12-24",
   "store": "BLUETTI US, variant 47513131516123: $3,299, available=false; adding it to a US cart returns 'already sold out'. The page still carries the notice 'Limited stock available for preorder. Ships in early February' but every Apex 300 option shown reads Out of Stock. https://www.bluettipower.com/products/apex-300-b300k-solarx-4k",
   "read_utc": "17:39",
   "fix": "$3,299 (sold out; last listed price) on bluettipower.com, 2026-12-27"
  },
  {
   "page": "solar-generator-that-recharges-fastest-from-solar",
   "verdict": "wrong",
   "where": "table row, Buy cell",
   "quote": "$3,134.05 through this link",
   "store": "BLUETTI US, variant 47513131516123: $3,299, available=false; adding it to a US cart returns 'already sold out'. The page still carries the notice 'Limited stock available for preorder. Ships in early February' but every Apex 300 option shown reads Out of Stock. https://www.bluettipower.com/products/apex-300-b300k-solarx-4k",
   "read_utc": "17:39",
   "fix": "Sold out at bluettipower.com (checked 2026-12-27); drop the after-code price until it can be ordered"
  },
  {
   "page": "solar-generator-that-recharges-fastest-from-solar",
   "verdict": "wrong",
   "where": "table row, buy link",
   "quote": "https://dealectric.com/go/bluetti-apex-300-b300k-solarx-4k",
   "store": "Right product page, but the bundle cannot be ordered there and the row does not say so. BLUETTI US, variant 47513131516123: $3,299, available=false; adding it to a US cart returns 'already sold out'. The page still carries the notice 'Limited stock available for preorder. Ships in early February' but every Apex 300 option shown reads Out of Stock. https://www.bluettipower.com/products/apex-300-b300k-solarx-4k",
   "read_utc": "17:39",
   "fix": "Mark the row sold out, as the F3800 Plus and AC180 rows are, and add a ships-now alternative"
  },
  {
   "page": "solar-generator-that-recharges-fastest-from-solar",
   "verdict": "wrong",
   "where": "use table",
   "quote": "BLUETTI Apex 300 + B300K + SolarX 4K is in stock at bluettipower.com and ships early February 2027 (read 2026-12-24).",
   "store": "BLUETTI US, variant 47513131516123: $3,299, available=false; adding it to a US cart returns 'already sold out'. The page still carries the notice 'Limited stock available for preorder. Ships in early February' but every Apex 300 option shown reads Out of Stock. https://www.bluettipower.com/products/apex-300-b300k-solarx-4k",
   "read_utc": "17:39",
   "fix": "BLUETTI Apex 300 + B300K + SolarX 4K, sold out at bluettipower.com (read 2026-12-27). Also remove \"The kit ships early February 2027 (BLUETTI, read 2026-12-24).\" from the differences section"
  },
  {
   "page": "solar-generator-that-recharges-fastest-from-solar",
   "verdict": "wrong",
   "where": "table row, product cell and Price cell",
   "quote": "$579.99 on Amazon (checked 2026-12-26)",
   "store": "Amazon B0FN7MSY4L (AnkerDirect): buy box $529.98, a Lightning Deal 7% claimed with about 11 hours left; the regular price in the same box is still $579.99. ankersolix.com deals page lists the C1000 Gen 2 at $529.99 after coupon. https://www.amazon.com/dp/B0FN7MSY4L",
   "read_utc": "17:48",
   "fix": "$529.98 on Amazon (Lightning Deal, checked 2026-12-27; regular price $579.99)"
  },
  {
   "page": "best-solar-generators-60000w-60kw-60kwh-system-cost",
   "verdict": "wrong",
   "where": "table row, Cost of that build (also short answer, differences, use table)",
   "quote": "$29,192 estimated with six add-on B6000 batteries at the $2,499 list price",
   "store": "Anker SOLIX US: B6000 add-on $2,200.00 with an auto-applied code (list $2,499.00), and $2,200 inside the E10 configurator. 14,198 + 6 x 2,200 = $27,398, or $0.45 per Wh. The list-price arithmetic itself is right. Anker's E10 sale ends 2026-12-28. https://www.ankersolix.com/products/b6000-battery-module-add-on",
   "read_utc": "17:46",
   "fix": "$27,398 with six add-on B6000 batteries at $2,200 each (Anker sale price through 2026-12-28; $29,192 at the $2,499 list price)"
  },
  {
   "page": "best-solar-generators-60000w-60kw-60kwh-system-cost",
   "verdict": "wrong",
   "where": "What a 60 kWh solar generator costs, part by part",
   "quote": "the EcoFlow DELTA Pro Ultra X build costs $2,395 less than the estimated $29,192 Anker SOLIX E10 build",
   "store": "Anker SOLIX US: B6000 add-on $2,200.00 with an auto-applied code (list $2,499.00), and $2,200 inside the E10 configurator. 14,198 + 6 x 2,200 = $27,398, or $0.45 per Wh. The list-price arithmetic itself is right. Anker's E10 sale ends 2026-12-28. https://www.ankersolix.com/products/b6000-battery-module-add-on The same paragraph says the Smart Home Panel 3 build is \"$605 more than the Anker build\"; at $27,398 it is $2,399 more.",
   "read_utc": "17:46",
   "fix": "the EcoFlow DELTA Pro Ultra X build costs $601 less than the $27,398 Anker SOLIX E10 build; with the Smart Home Panel 3 kit it costs $2,399 more"
  },
  {
   "page": "best-solar-generators-60000w-60kw-60kwh-system-cost",
   "verdict": "cnv",
   "where": "use table",
   "quote": "Lowest build price on this page for about 60 kWh of storage",
   "store": "Holds on the prices read ($26,797 against $27,398). But Anker's E10 page also advertises 'Spend $15,000+, Get a B6000 Battery Module'. If that applies to this order, five paid batteries make 61.44 kWh for $25,198, below EcoFlow. I did not confirm the gift in a cart. https://www.ankersolix.com/products/e10",
   "read_utc": "17:47",
   "fix": "Check the gift in Anker's cart; if it applies, name the E10 as cheapest through 2026-12-28"
  },
  {
   "page": "best-solar-generators-60000w-60kw-60kwh-system-cost",
   "verdict": "inconsistent",
   "where": "table row, Price cell (also short answer, prose, sources)",
   "quote": "the Power Dock ships with the E10 system in mid-January 2027 in other states",
   "store": "Anker now shows one notice with no state split: 'E10 System, Power Dock & Smart Inlet Box | Pre-order - Ships Mid-Jan'. The page never says which states 'other' excludes. Anker's own deals page says the Power Dock ships early January. https://www.ankersolix.com/products/e10",
   "read_utc": "17:46",
   "fix": "pre-order; the E10 system and Power Dock ship mid-January 2027"
  },
  {
   "page": "best-solar-generators-60000w-60kw-60kwh-system-cost",
   "verdict": "inconsistent",
   "where": "table row, Buy cell",
   "quote": "Sol-Ark's page",
   "store": "The link opens the seller Northern Arizona Wind & Sun (solar-electric.com), $15,600.00. https://www.solar-electric.com/sol-ark-sa-60k-3p-480v-n-pre-wired-hybrid-inverter-system.html",
   "read_utc": "17:27",
   "fix": "Northern Arizona Wind & Sun"
  },
  {
   "page": "best-nas-for-pihole-adguard-wireguard-vpn",
   "verdict": "pick",
   "where": "header Pick line and short answer",
   "quote": "Pick: UGREEN NASync DXP2800: $379.99 on ai.ugreen.com (checked 2026-12-26)",
   "store": "The pick is unavailable at the only seller the page links. UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826",
   "read_utc": "17:48",
   "fix": "Mark the DXP2800 sold out at UGREEN and lead with an orderable pick (the Asustor AS5402T is in stock at $346.99 on Amazon), or link a seller that has the DXP2800"
  },
  {
   "page": "best-nas-for-pihole-adguard-wireguard-vpn",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "(in stock at UGREEN for $379.99 on 2026-12-18)",
   "store": "UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826",
   "read_utc": "17:48",
   "fix": "(sold out at UGREEN, last listed at $379.99, read 2026-12-27)"
  },
  {
   "page": "best-nas-for-pihole-adguard-wireguard-vpn",
   "verdict": "wrong",
   "where": "plan table",
   "quote": "UGREEN DXP2800 (in stock at UGREEN for $379.99, read 2026-12-18)",
   "store": "UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826",
   "read_utc": "17:48",
   "fix": "UGREEN DXP2800 (sold out at UGREEN, last listed at $379.99, read 2026-12-27)"
  },
  {
   "page": "best-nas-for-pihole-adguard-wireguard-vpn",
   "verdict": "wrong",
   "where": "WireGuard on each NAS OS section",
   "quote": "UGREEN NASync DXP2800, diskless, in stock at UGREEN for $379.99 (read 2026-12-18)",
   "store": "UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826",
   "read_utc": "17:48",
   "fix": "UGREEN NASync DXP2800, diskless, sold out at UGREEN (read 2026-12-27)"
  },
  {
   "page": "best-nas-for-pihole-adguard-wireguard-vpn",
   "verdict": "wrong",
   "where": "header, table row and prose buy link",
   "quote": "https://dealectric.com/go/ugreen-nasync-dxp2800",
   "store": "Right product, but it cannot be ordered there and the page does not say so. UGREEN US NAS store, variant 45574141509826: $379.99, 'Sold out', available=false; cart add returns 'already sold out'. UGREEN's NAS Christmas page also marks it Sold Out. Read twice. https://ai.ugreen.com/products/ugreen-nasync-dxp2800-nas-storage?variant=45574141509826",
   "read_utc": "17:48",
   "fix": "Show \"(sold out; last listed price)\" in the row and add a ships-now alternative"
  },
  {
   "page": "dabbsson-discount-codes",
   "verdict": "inconsistent",
   "where": "product by product, all three paragraphs",
   "quote": "is sold on Amazon.com for $648 on Amazon (checked 2026-12-25)",
   "store": "Prices are right ($648, $799, $962); the sentence names the seller twice. The $799 and $962 paragraphs repeat it. https://www.amazon.com/dp/B0DTTVWHBG",
   "read_utc": "17:20",
   "fix": "is sold on Amazon.com for $648 (checked 2026-12-25)"
  }
 ]
}
```
