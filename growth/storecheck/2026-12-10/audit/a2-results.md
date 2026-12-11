# Audit a2 — live pages checked 2026-12-11, 10:05–10:24 UTC

Auditor a2. Pages fetched with curl at 10:05 UTC. Stores read directly (QNAP by curl; Shopify stores, soundcore.com and Amazon in background tabs of the agent's Chrome; cart tests in isolated browser contexts, no checkout completed, carts cleared). All /go/ links were resolved with the link-check bot user agent only (302 each, Location never opened); the store URL in each matched the product's `offer.merchant_url` in offers.json, or, for the three records whose `link_opens` says the link opens a cart or a discount route, the same product's variant.

Reading notes that apply to several pages:
- This Mac is on a Japan IP. `ai.ugreen.com` product pages redirect a browser to `store.ugreen.jp` (404 for three of the four models), `vantrue.com` opens `/en-jp/` with different prices (S1 Pro Max 4K+4K shows $349.99 there), `fopomonitor.com` opens in JPY. Every figure below is the US / USD view: UGREEN from the US store's own product JSON and page HTML fetched on the `ai.ugreen.com` origin (cart currency USD), Vantrue and FOPO after switching the store to United States. Amazon was read with delivery to Bellevue 98004.
- How I applied one rule: a product-name link to the maker's own page in a row whose price is quoted "on Amazon" is counted correct when the maker's page is the right product and shows the same price as the row; it would be "inconsistent" if the maker's price differed. All three such links (QNAP TS-h966TX, XGIMI Horizon 20, Hilo Core) showed the same price as the row.
- Each distinct link is counted once per page. A price repeated in several places is counted once per place.

---

## 1. vankyo-discount-codes

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | H500R $199.99 | table row | $199.99, variant "H500R Only", Add to cart (ivankyo.com, 10:06) | correct |
| 2 | Leisure 3R Air $119.99 (last listed price) | table row | "$119.99 – Sold Out" (10:07) | correct |
| 3 | Leisure 3R Air sold out | table row | "Sold Out", variant unavailable (10:07) | correct |
| 4 | "verified store price of the … H500R … is $199.99" | prose | $199.99 | correct |
| 5 | "verified store price of the … Leisure 3R Air … is $119.99. Buy: …" | prose | $119.99, Sold Out | internally inconsistent |
| 6 | link /go/vankyo-performance-h500r-roku-tv | table + prose | 302 → awin → ivankyo.com/products/vankyo-performance-h500r-roku-tv-smart-projector = merchant_url; right product, orderable | correct |
| 7 | link /go/vankyo-leisure-3r-air-roku-tv | table + prose | 302 → awin → ivankyo.com/products/vankyo-leisure-3r-air-smart-projector-with-built-in-roku-tv = merchant_url; right product, page says Sold Out | correct |
| 8 | product-name link /vankyo-performance-h500r-roku-tv | table | 200, H500R page | correct |
| 9 | product-name link /vankyo-leisure-3r-air-roku-tv | table | 200, Leisure 3R Air page ("sold out at VANKYO") | correct |

### Findings
**F1 (internally inconsistent).** Prose, "Product by product": "Dealectric lists no VANKYO discount code; the verified store price of the VANKYO Leisure 3R Air Smart Projector with Built-in Roku TV is $119.99. Buy: https://dealectric.com/go/vankyo-leisure-3r-air-roku-tv." The table on the same page marks this product "(sold out; last listed price)"; the prose invites a purchase and never says it is sold out. Store now: "$119.99 – Sold Out … Notify me when this product is available", https://ivankyo.com/products/vankyo-leisure-3r-air-smart-projector-with-built-in-roku-tv, read 10:07 UTC. Corrected wording: "Dealectric lists no VANKYO discount code; the VANKYO Leisure 3R Air Smart Projector with Built-in Roku TV is sold out at VANKYO's store (read 2026-12-11); its last listed price was $119.99."

---

## 2. best-nas-with-thunderbolt-4-direct-to-mac

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Pick: DXP480T Plus $799.99 on ai.ugreen.com (checked 12-10) | header | $799.99 (list $999.99), available, variant 45598323605698 (10:08) | correct |
| 2 | DXP480T Plus $799.99 | table row | $799.99 | correct |
| 3 | iDX6011 (32 GB) $2,099.99 | table row | $2,099.99 (list $2,349.99), available (10:08) | correct |
| 4 | TS-h966TX $1,299 on Amazon (checked 12-10) | table row | $1,299.00, shipper/seller Amazon.com, "Only 9 left in stock", ASIN B0HJ6JJSC8, title "QNAP TS-h966TX-8G-US 9-Bay Thunderbolt 4 Desktop NAS" (10:10) | correct |
| 5 | TVS-h674T $2,499 (maker, 11-21) | table row | $2,499.00, In stock, store.qnap.com (10:09) | correct |
| 6 | TVS-h874T $3,089 (maker, 11-13) | table row | TVS-h874T-i7-32G-US $3,089.00, In stock, store.qnap.com (10:09) | correct |
| 7 | DXP6800 Ultra $1,229.99 | table row | $1,229.99 (list $1,449.99), available (10:08) | correct |
| 8 | $799.99 ÷ 1,510 = $0.53 (UGREEN's store, 12-08) | prose | 0.5298 | correct |
| 9 | TS-h966TX $1,299 ÷ 2,004 = $0.65; $1,299 on Amazon (12-07) and $1,299 at QNAP's store (11-21) | prose | 0.648; Amazon $1,299.00; QNAP store $1,299.00 In stock | correct |
| 10 | TVS-h674T 2,499 ÷ 1,740 = $1.44 | prose | 1.436 | correct |
| 11 | "lowest price": DXP480T Plus $799.99 / "1.51 GB/s read for $799.99 at UGREEN's store on 2026-12-08" | use table | $799.99; cheapest Thunderbolt NAS on the page and in offers.json | correct |
| 12 | DXP6800 Ultra $1,229.99; iDX6011 $2,099.99, list price $2,349.99 | use table | as stated | correct |
| 13 | "the iDX6011 $870.00 more than the Ultra" | use table | 2,099.99 − 1,229.99 = 870.00 | correct |
| 14 | TBS-h574TX "out of stock at QNAP's store on 2026-11-21" | use table | TBS-h574TX-i5U-16G-US $1,799.00, "Out of stock" (10:09) | correct |
| 15 | DXP8800 Plus sold out at UGREEN's store on 2026-12-11 | use table | "Sold out", variant unavailable (10:08) | correct |
| 16 | DXP8800 Plus last listed at $1,207.99 on 12-08 | use table | $1,207.99 (list $1,509.99) shown beside "Sold out" | correct |
| 17 | "While it is sold out, the UGREEN DXP6800 Ultra … ($1,229.99 …)" with its link | use table (structure) | alternative and link present in the same cell; Ultra available at $1,229.99 | correct |
| 18 | iDX6011 $2,099.99, list price $2,349.99 (read 12-08) | sources | as stated | correct |
| 19 | QNAP Store: TS-h966TX-8G 1,299; TBS-h574TX-i5U-16G 1,799 (out of stock); TVS-h674T-i5-32G 2,499; TVS-h874T-i7-32G 3,089 | sources | all four as stated (10:09) | correct |
| 20 | QNAP Store: "05S01 bundle 5,999" (read 11-13) | sources | TBS-h574TX-i5UC-05S01-US: $2,999.00, old price $5,999.00, In stock (10:09) | wrong |
| 21 | DXP480T Plus $799.99 (read 12-08) | sources | $799.99 | correct |
| 22 | DXP8800 Plus sold out (read 12-11); last listed $1,207.99 | sources | as stated | correct |
| 23 | DXP6800 Ultra $1,229.99 (read 12-08); in stock | sources | $1,229.99, available | correct |
| 24 | DXP6800 Ultra "delivery quoted Dec 3-8 (read 2026-12-01)" | sources | window is in the past; page text now: "Order Processing: Generally 1-3 business days. Shipping & Delivery: Generally 3-8 business days." (10:08) | wrong |
| 25 | TBS-h574TX "diskless unit sold out at QNAP Store on 2026-11-21" | sources | still "Out of stock" | correct |
| 26 | link /go/ugreen-nasync-dxp480t-plus | header, table, use table | 302 → tkqlhce → ai.ugreen.com/products/ugreen-nasync-dxp480t-plus-nas-storage?variant=45598323605698 = merchant_url; base unit | correct |
| 27 | link /go/ugreen-nasync-idx6011-32gb | table, use table | 302 → ai.ugreen.com/products/ugreen-idx6011-32gb-ai-nas = merchant_url | correct |
| 28 | link /go/ugreen-nasync-dxp6800-ultra | table, use table | 302 → ai.ugreen.com/products/ugreen-nasync-dxp6800-ultra-nas-storage = merchant_url | correct |
| 29 | link /go/ugreen-nasync-dxp8800-plus | use table | 302 → ai.ugreen.com/products/ugreen-nasync-dxp8800-plus-nas-storage = merchant_url; page says Sold out | correct |
| 30 | link amazon.com/dp/B0HJ6JJSC8 | table Buy | lands B0HJ6JJSC8, TS-h966TX-8G-US | correct |
| 31 | link store.qnap.com/ts-h966tx-8g-us.html | table name | TS-h966TX-8G-US, $1,299.00 (same as the row's Amazon price), In stock | correct |
| 32 | link store.qnap.com/tvs-h674t-i5-32g-us.html | table name + Buy cell | TVS-h674T-i5-32G-US, $2,499.00, In stock | correct |
| 33 | link qnap.com/en-us/product/tvs-h874t | table name + Buy cell | QNAP (US) TVS-h874T product page | correct |
| 34 | product-name link /ugreen-nasync-dxp480t-plus | table | 200, right product | correct |
| 35 | product-name link /ugreen-nasync-idx6011-32gb | table | 200, right product | correct |
| 36 | product-name link /ugreen-nasync-dxp6800-ultra | table | 200, right product | correct |

Pick: header and short answer both name the DXP480T Plus; available. No pick problem.

### Findings
**F2 (wrong).** Sources: "QNAP US prices and stock: TS-h966TX-8G 1,299, TBS-h574TX-i5U-16G 1,799 (out of stock), 05S01 bundle 5,999, TVS-h674T-i5-32G 2,499, TVS-h874T-i7-32G 3,089 (QNAP Store; read 2026-11-13)". The bundle figure no longer holds (dated 2026-11-13): QNAP Store now sells TBS-h574TX-i5UC-05S01-US ("Thunderbolt 4 All-Flash NASbook with 5 × 1.92TB E1.S NVMe SSDs") at $2,999.00, old price $5,999.00 struck through, In stock. https://store.qnap.com/tbs-h574tx-i5uc-05s01-us.html, read 10:09 UTC. The other four figures on the line are right. Corrected wording: "… 05S01 bundle 2,999 (was 5,999; read 2026-12-11) …", or drop the bundle, which the page uses nowhere else.

**F3 (wrong, stale dated delivery window).** Sources: "UGREEN DXP6800 Ultra: $1,229.99 (read 2026-12-08); in stock, delivery quoted Dec 3-8 (read 2026-12-01)". Price and stock are right; the delivery window ended three days ago. UGREEN's US page now says "Order Processing: Generally 1-3 business days. Shipping & Delivery: Generally 3-8 business days." https://ai.ugreen.com/products/ugreen-nasync-dxp6800-ultra-nas-storage, read 10:08 UTC from the page HTML (a script-rendered date estimate, if the page has one, could not be seen from this IP). Corrected wording: "… in stock (read 2026-12-11); UGREEN quotes 1-3 business days to process and 3-8 business days to deliver …".

---

## 3. best-smart-projector-for-outdoor-movies

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Pick: Nebula X1 $1,799 on soundcore.com (checked 12-10) | header | $1,799.00 (was $2,999.00), InStock, soundcore.com US (10:18) | correct |
| 2 | Nebula X1 $1,799 | table row | $1,799.00 | correct |
| 3 | XGIMI Horizon 20 $1,559 on Amazon (checked 12-10) | table row | $1,559.00, In Stock, ships from Amazon, sold by XGIMI Official Store, ASIN B0FNCTDD8Q (10:10) | correct |
| 4 | Cosmos 4K SE $999.99 | table row | $999.99 (was $1,299.99), InStock (10:18) | correct |
| 5 | Mars 3 $849.99 | table row | $849.99 (was $1,049.99), InStock (10:18) | correct |
| 6 | "Nebula Mars 3: $849.99 on soundcore.com (checked 2026-12-08)" | prose | $849.99 | correct |
| 7 | BLUETTI Elite 100 V2 "$549 on bluettipower.com" | prose | US$549.00, variant "Elite 100 V2" (10:19) | correct |
| 8 | "BLUETTI expects orders placed since Nov. 19 to begin shipping in late December" | prose | "The Elite 100 V2 is expected to begin shipping in late December for orders placed on or after Nov. 19 (PST)." (10:19) | correct |
| 9 | code: "$521.55 through this link" (DEALECTRIC) | prose | checkout: "DEALECTRIC (-$27.45)", original $549.00, discounted $521.55 (10:20) | correct |
| 10 | link /go/nebula-x1 | header, table | 302 → soundcore.com/products/d2351-nebula-x1-4k-triple-laser-projector = merchant_url | correct |
| 11 | link /go/nebula-cosmos-4k-se | table | 302 → soundcore.com/products/d2342-cosmos-4k-se-projector = merchant_url | correct |
| 12 | link /go/nebula-mars-3 | table, prose | 302 → soundcore.com/products/d2333-mars-3 = merchant_url | correct |
| 13 | link /go/bluetti-elite-100-v2 | prose | 302 → awin → bluettipower.com/cart/47048282177755:1?discount=DEALECTRIC; variant 47048282177755 = Elite 100 V2 on merchant_url's product (offers.json link_opens: checkout with the code applied) | correct |
| 14 | link amazon.com/dp/B0FNCTDD8Q | table Buy | lands B0FNCTDD8Q, "XGIMI HORIZON 20 4K RGB Triple Laser Home Projector", model variant HORIZON 20 | correct |
| 15 | link us.xgimi.com/products/horizon-20 | table name | HORIZON 20, $1,559.00 (was $1,699.00), same as the row's Amazon price (10:18) | correct |
| 16 | product-name link /nebula-x1 | table | 200, right product | correct |
| 17 | product-name link /nebula-cosmos-4k-se | table | 200, right product | correct |
| 18 | product-name link /nebula-mars-3 | table | 200, right product | correct |

Pick: header and short answer both name the Nebula X1; in stock. No pick problem. No findings.

---

## 4. fitness-tracker-with-blood-pressure-monitor

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Pick: Galaxy Watch 8, 40 mm, LTE, $299.99 on Amazon (checked 12-10) | header | $338.00 (Amazon, 10:10 and 10:23) | wrong |
| 2 | "$299.99 on Amazon (checked 2026-12-07)" | short answer | $338.00 | wrong |
| 3 | Galaxy Watch 8 $299.99 on Amazon (checked 12-10) | table row | $338.00 | wrong |
| 4 | Hilo Core $239.98 on Amazon (checked 12-10) | table row | $239.98, In Stock, ships from Amazon, sold by Aktiia hilo, ASIN B0HG1M2FPB (10:10) | correct |
| 5 | Hilo "$149.99/yr membership after year one" | table row | us.hilo.com: "$149.99 billed annually … Next subscription payment: $149.99 in 12 months" (10:19) | correct |
| 6 | "Hilo Core over two years: $89.99 hardware + 2 × $149.99 membership = $389.97" | prose | us.hilo.com: Hilo Band $89.99, subscription $149.99/yr, total today $239.98; 89.99 + 299.98 = 389.97 | correct |
| 7 | link amazon.com/dp/B0F7PX6RSB | header, table Buy, use table | lands B0F7PX6RSB, "Samsung Galaxy Watch 8 40mm LTE Smartwatch … Graphite [US Version …]" | correct |
| 8 | link amazon.com/dp/B0HG1M2FPB | table Buy | lands B0HG1M2FPB, "Hilo Core Blood Pressure Health System with Wrist Band, Cuff & App" | correct |
| 9 | link us.hilo.com/products/hilo-core | table name | Hilo Core, total today $239.98, same as the row's Amazon price | correct |
| 10 | product-name link /samsung-galaxy-watch-8-40mm-lte | table | 200, right product | correct |

Pick: header and short answer name the same watch; it is in stock (at a different price). No pick problem.

### Findings
The Amazon listing (ASIN B0F7PX6RSB, landed title "Samsung Galaxy Watch 8 40mm LTE Smartwatch, Cushion Design, Quick Button, Sleep Coaching, Now Bar, Running Coach, Energy Score, Graphite [US Version, Amazon Exclusive 2Yr Warranty]", Size 40mm, Style LTE) shows **$338.00** in the buy box, ships from Amazon, sold by RhodyRetail, "Only 4 left in stock". The all-offers list has six new offers, every one at $338.00, including "Ships from Amazon.com, Sold by Amazon.com". No coupon or deal badge. https://www.amazon.com/dp/B0F7PX6RSB, read 10:10 and again 10:23 UTC. $299.99 appears nowhere on the listing.

**F4 (wrong).** Header: "Pick: Samsung Galaxy Watch 8, 40 mm, LTE, $299.99 on Amazon (checked 2026-12-10), buy on Amazon". Corrected: "… $338.00 on Amazon (checked 2026-12-11) …".

**F5 (wrong).** Short answer: "the Samsung Galaxy Watch 8 (40 mm, LTE) is the one to buy if you own a Galaxy phone: $299.99 on Amazon (checked 2026-12-07)". Corrected: "… $338.00 on Amazon (checked 2026-12-11)".

**F6 (wrong).** Table row "Samsung Galaxy Watch 8, 40 mm, LTE", Price cell: "$299.99 on Amazon (checked 2026-12-10)". Corrected: "$338.00 on Amazon (checked 2026-12-11)".

Outside my list, for whoever fixes the record: the product page's title also reads "Samsung Galaxy Watch 8: $299.99 on Amazon", and offers.json lists 299.99.

---

## 5. best-dash-cam-under-300

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Dealectric link: S1 Pro Max 4K + 4K $239.99 on vantrue.com (checked 12-10) | header | $239.99 (regular $399.99), variant "Front 4K + Rear 4K", available, US store (10:16) | correct |
| 2 | A229 Pro "$230.99 on Amazon (checked 2026-12-09)" | short answer | $230.99, Limited time deal, list $329.99, ships from Amazon, sold by VIOFO LTD, ASIN B0CKYFSKNN (10:10) | correct |
| 3 | "$249.99 at viofo.com (read 2026-12-11), where the cart takes $100 off the $349.99 list price under the label "Christmas Sale: Automatic US$100 Off"" | short answer | page $349.99; cart and checkout: "CHRISTMAS SALE: AUTOMATIC US$100 OFF (-$100.00)", $249.99 (10:12) | correct |
| 4 | A229 Pro "$349.99 (viofo.com, 2026-12-09)" | table row | listed $349.99; cart $249.99 | internally inconsistent |
| 5 | A229 Pro "$230.99 (Amazon, 2026-12-09)" | table row | $230.99 | correct |
| 6 | HK4 hardwire kit "$17.99-25.99 (viofo.com)" | table rows (Pro, Plus) | $17.99 (Fuse Not Included), $22.99 (2-fuse sets), $25.99 (8PCS Full Set) (10:13) | correct |
| 7 | S1 Pro Max 4K + 4K $239.99 on vantrue.com | table row | $239.99 | correct |
| 8 | "Vantrue's $24.99 Universal ACC kit names the S1 Pro MAX" / "names the S1 Pro" / "lists the E1 Pro, not the E1 Pro S" | table rows | $24.99 (regular $29.99); type line lists "E1 Pro … S1 Pro|S1 Pro MAX", no E1 Pro S (10:16) | correct |
| 9 | A229 Plus "$229.99 (viofo.com, 2026-12-09)" | table row | listed $229.99; cart $169.99 | internally inconsistent |
| 10 | A229 Plus "$167.99 (Amazon, 2026-12-09)" | table row | $167.99, Limited time deal, list $209.99, sold by VIOFO LTD, ASIN B0CKX14L34 (10:11) | correct |
| 11 | S1 Pro 2CH $135.99 on vantrue.com | table row | $135.99 (regular $199.99), variant "Front + Rear", available (10:15) | correct |
| 12 | Element 1 Pro S $136.99 on vantrue.com | table row | $136.99 (regular $199.99), available (10:15) | correct |
| 13 | "The VIOFO A229 Pro 2CH was $230.99 on Amazon on 2026-12-09, and on 2026-12-11 viofo.com's cart took $100 off its $349.99 list price, to $249.99" | prose | as stated | correct |
| 14 | "VIOFO A229 Ultra 2CH ($299.99 on Amazon, or $325.98 with a $25.99 HK4" | prose | Amazon: "Currently unavailable. We don't know when or if this item will be back in stock."; "No featured offers available", no other sellers (10:11, 10:14) | wrong |
| 15 | A229 Ultra 2CH "$409.99 at viofo.com" | prose (repeated in sources) | listed $409.99; cart $329.99 after "Christmas Sale: Automatic US$80 Off" (10:15) | wrong |
| 16 | "$230.99 (Amazon, 2026-12-09) + $17.99 HK4 without fuse taps (viofo.com) = $248.98" | prose | 248.98 | correct |
| 17 | "$249.99 (after the cart's "Christmas Sale: Automatic US$100 Off", 2026-12-11) + $17.99 = $267.98" | prose | 267.98 | correct |
| 18 | "A229 Plus ready to park: $167.99 (Amazon, 2026-12-09) + $17.99 = $185.98" | prose | 185.98 | correct |
| 19 | "At viofo.com: $169.99 (after the cart's "Christmas Sale: Automatic US$60 Off", 2026-12-11) + $17.99 = $187.98" | prose | cart: "Christmas Sale: Automatic US$60 Off", $169.99 (10:13); 187.98 | correct |
| 20 | "S1 Pro Max 4K + 4K ready to park: $239.99 + $24.99 Universal ACC kit. S1 Pro 2CH: $135.99 + $24.99." | prose | as stated | correct |
| 21 | "Two 2K cameras for the least money": A229 Plus $185.98 / $187.98; "The Vantrue S1 Pro 2CH costs less, $160.98 with its kit" | use table | figures right; 135.99 + 24.99 = 160.98; cheapest dual-2K kit among the page's five (see note) | correct |
| 22 | Nexus 4S "$359.99 at Vantrue's store" | use table | $209.99, regular price $359.99, "Save 42%", available (10:18) | wrong |
| 23 | "Vantrue Element 1 Pro S ($136.99: …)" | prose | $136.99 | correct |
| 24 | "a camera Vantrue's $24.99 Universal ACC kit names. $239.99: …" | prose | $24.99; $239.99 | correct |
| 25 | N4 Pro S "$294.99" | not recommended | $294.99 (regular $469.99) (10:17) | correct |
| 26 | N4 Pro S "(pre-order, ships Dec 20, 2026)"; "Vantrue's page also read "Shipping Starts Around Dec. 20"" | not recommended | "United States: Order Now – Shipping Starts Around Dec. 20." (10:17) | correct |
| 27 | "the $24.99 Universal kit takes the total over $300" | not recommended | 294.99 + 24.99 = 319.98 | correct |
| 28 | "the Vantrue N4 Pro S once its kit is added (below)" | prose (structure) | the N4 Pro S paragraph is below, under "Not recommended" | correct |
| 29 | link viofo.com/products/viofo-a229-pro-2ch-… | header, table name + Buy, sources | "VIOFO A229 Pro 2CH Front and Rear 4K+2K HDR Dual Dash Cam", US/USD, orderable | correct |
| 30 | link viofo.com/products/viofo-a229-plus-2ch-… | table name + Buy, sources | "VIOFO A229 Plus 2CH Front and Rear 2K+2K", orderable | correct |
| 31 | link /go/vantrue-s1-pro-max-4k-4k | header, table, prose | 302 → awin → vantrue.com/products/s1-pro-max?variant=51188169212213 = merchant_url; variant "Front 4K + Rear 4K" | correct |
| 32 | link /go/vantrue-s1-pro-2ch | table | 302 → vantrue.com/products/sonnet-1-pro?variant=50976638075189 = merchant_url; variant "Front + Rear" | correct |
| 33 | link /go/vantrue-element-1-pro-s | table, prose | 302 → vantrue.com/products/element-1-pro-s-4k-dashcam = merchant_url | correct |
| 34 | product-name link /vantrue-s1-pro-max-4k-4k | table | 200, right product | correct |
| 35 | product-name link /vantrue-s1-pro-2ch | table | 200, right product | correct |
| 36 | product-name link /vantrue-element-1-pro-s | table | 200, right product | correct |
| 37 | link amazon.com/dp/B0CKYFSKNN | sources | lands B0CKYFSKNN, "VIOFO A229 Pro 4K HDR Dash Cam Front and Rear" | correct |
| 38 | link amazon.com/dp/B0CKX14L34 | sources | lands B0CKX14L34, "VIOFO A229 Plus Dash Cam Front and Rear" | correct |
| 39 | link amazon.com/dp/B0FNR7N74L | sources | lands B0FNR7N74L, "VIOFO A229 Ultra 2CH"; page says currently unavailable | correct |
| 40 | link viofo.com HK4 hardwire kit | sources | "VIOFO Type-C HK4 Hardwire Cable For A119MINI2/A229 Plus/A229 Pro/A229 Ultra/…" | correct |
| 41 | link vantrue.com/products/universal-11-5ft-acc-hardwire-kit | sources | "Universal 11.5ft ACC Hardwire Kit" | correct |
| 42 | link vantrue.com/products/n4-pro-s | sources | "Nexus 4 Pro S" | correct |

Pick: header Pick and short answer both name the VIOFO A229 Pro 2CH; orderable at viofo.com and Amazon. No pick problem.

### Findings
**F7 (internally inconsistent).** Table row "VIOFO A229 Pro 2CH", Price cell: "$349.99 (viofo.com, 2026-12-09); $230.99 (Amazon, 2026-12-09)". The short answer on the same page says "$249.99 at viofo.com (read 2026-12-11)". The store lists $349.99 and the cart takes $100.00 off under "Christmas Sale: Automatic US$100 Off", so the price to pay is $249.99. https://www.viofo.com/products/viofo-a229-pro-2ch-front-and-rear-4k-2k-hdr-dual-dash-cam-with-sony-starvis-2-sensors, cart read 10:12 UTC. Corrected: "$249.99 in viofo.com's cart ($349.99 list, automatic $100 off, 2026-12-11); $230.99 (Amazon, 2026-12-11)".

**F8 (internally inconsistent).** Table row "VIOFO A229 Plus 2CH", Price cell: "$229.99 (viofo.com, 2026-12-09); $167.99 (Amazon, 2026-12-09)". The prose says "At viofo.com: $169.99 (after the cart's "Christmas Sale: Automatic US$60 Off", 2026-12-11)". Store: listed $229.99, cart $169.99 under "Christmas Sale: Automatic US$60 Off". https://www.viofo.com/products/viofo-a229-plus-2ch-front-and-rear-2k2k-hdr-5ghz-wi-fi-gps-voice-control-dual-dash-camera-with-sony-starvis-2-sensor, cart read 10:13 UTC. Corrected: "$169.99 in viofo.com's cart ($229.99 list, automatic $60 off, 2026-12-11); $167.99 (Amazon, 2026-12-11)".

**F9 (wrong).** Prose, "What the differences mean": "Just over the line were the VIOFO A229 Ultra 2CH ($299.99 on Amazon, or $325.98 with a $25.99 HK4; $409.99 at viofo.com)". Amazon now shows "Currently unavailable. We don't know when or if this item will be back in stock." for ASIN B0FNR7N74L ("VIOFO A229 Ultra 2CH Dash Cam Front and Rear, Dual 4K Dashcam HDR with GPS"); the offers view says "No featured offers available" and lists no seller. https://www.amazon.com/dp/B0FNR7N74L, read 10:11 and 10:14 UTC. The $325.98 sum rests on a price nobody can pay today. Corrected (together with F10): "Just over the line were the VIOFO A229 Ultra 2CH ($329.99 in viofo.com's cart after an automatic $80 off its $409.99 list price, or $355.98 with a $25.99 HK4, read 2026-12-11; unavailable on Amazon that day) and …".

**F10 (wrong; list price right, cart price lower).** Same sentence: "$409.99 at viofo.com", and Sources: "A229 Ultra 2CH price on Amazon (viofo.com $409.99 the same day)". viofo.com lists $409.99, but the cart takes $80.00 off under "Christmas Sale: Automatic US$80 Off": $329.99 to pay. https://www.viofo.com/products/viofo-a229-ultra-2ch-4k-front-4k-rear-dashcam-with-dual-sony-starvis-2-sensors, cart read 10:15 UTC. The page gives the cart price for the Pro and the Plus but the list price for the Ultra. The conclusion (over $300) still holds at $329.99. Corrected wording as in F9.

**F11 (wrong).** Use table, row "Rideshare, cabin camera needed": "Records front, cabin and rear; $359.99 at Vantrue's store". Vantrue's US store sells the Nexus 4S at $209.99 (regular price $359.99, "Save 42%"), in stock. https://www.vantrue.com/products/n4s, read 10:18 UTC in the United States view; offers.json also lists 209.99. At that price the three-camera kit is under the page's $300 line even with the $24.99 kit ($234.98). Corrected: "Records front, cabin and rear; $209.99 at Vantrue's store on 2026-12-11 (regular price $359.99), $234.98 with the $24.99 Universal ACC kit".

Notes, not counted:
- "Two 2K cameras for the least money" holds among the five cameras in the page's table. offers.json has a cheaper two-camera kit with a 2K-or-better rear that the page does not name: Botslab G980H 4K Front + 2K Rear Dual Dash Cam, $139.99 at Botslab's US store (catalog price verified 2026-12-10; I did not read Botslab's store).
- "if that sale ends and Amazon moves back toward $349.99": Amazon's own list price for the A229 Pro is $329.99, not $349.99.
- "(pre-order, ships Dec 20, 2026)": the store's words are "Order Now – Shipping Starts Around Dec. 20."; it does not say pre-order.
- Amazon quotes non-Prime delivery of the A229 Pro for January 14 - 29 (Prime: same day). The page makes no delivery claim.

---

## 6. fopo-s11-dual-16-inch-laptop-screen-extender

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | "$360 with code FOPO" | title | checkout discounted price $360.00 (10:21) | correct |
| 2 | "Code: FOPO — 10% off your whole order. Saving on this product: $39.99" | code block | checkout: "FOPO (-$39.99)", 10% percentage code, total savings $39.99 | correct |
| 3 | "Store price $399.99" | code block | $399.99, variant 62712053236082 (SKU S11), available, US/USD view (10:21) | correct |
| 4 | "(list $499.99)" | code block | compare-at $499.99, "SAVE 20%" | correct |
| 5 | "$360 after the code at FOPO's official US store" | code block | $360.00 | correct |
| 6 | "last passed 2026-12-11: the store accepted the code and took $39.99 off this product at $399.99" | code block | accepted 2026-12-11 10:21 UTC, −$39.99 on $399.99 | correct |
| 7 | link /go/fopo-s11-…: "opens FOPO's official US checkout with the FOPO S11 … in the cart and code FOPO already applied" | Buy line + button | 302 → awin → fopomonitor.com/cart/62712053236082:1?discount=FOPO; that variant is the S11 on merchant_url's product (link_opens: checkout with the code applied) | correct |

No findings.

---

## 7. redodo-36v-50ah-trolling-low-temp

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | "$331.20 with code DLECT" | title | cart total $331.20 (10:22) | correct |
| 2 | "Code: DLECT — 8% off … Saving on this product: $28.79" | code block | checkout: "Order discount DLECT − $28.79", 8% percentage code | correct |
| 3 | "Store price $359.99" | code block | $359.99, variant 42205264969818 "1 Pack", "Only 26 item(s) left in stock" (10:21) | correct |
| 4 | "(list $499.99)" | code block | compare-at $499.99, "SAVE 28%" | correct |
| 5 | "$331.20 after the code" | code block | $331.20 | correct |
| 6 | "last passed 2026-12-11: the store accepted the code and took $28.79 off this product at $359.99" | code block | accepted 2026-12-11 10:22 UTC, −$28.79 on $359.99 | correct |
| 7 | "Code AW8 — 8% off … On this product: $28.79 off, $331.20 after the code … (checked in Redodo's own cart on 2026-12-11 …)" | code block | checkout: "Order discount AW8 − $28.79", total $331.20 (10:22) | correct |
| 8 | "the first code saves the most" | code block | DLECT and AW8 each take $28.79; a tie, so no code saves more than the first | correct |
| 9 | link /go/redodo-…: "opens the … page on Redodo's official US store with code DLECT already applied" | Buy line + button | 302 → awin → redodopower.com/discount/DLECT?redirect=/products/redodo-36v-50ah-trolling-motor-battery-with-low-temp-cutoff?variant=42205264969818 = merchant_url behind the discount route; variant "1 Pack" | correct |

No findings.

---

## Totals

| Page | Checked | Correct | Wrong | Inconsistent | Could not verify | Pick problem |
|---|---|---|---|---|---|---|
| vankyo-discount-codes | 9 | 8 | 0 | 1 | 0 | 0 |
| best-nas-with-thunderbolt-4-direct-to-mac | 36 | 34 | 2 | 0 | 0 | 0 |
| best-smart-projector-for-outdoor-movies | 18 | 18 | 0 | 0 | 0 | 0 |
| fitness-tracker-with-blood-pressure-monitor | 10 | 7 | 3 | 0 | 0 | 0 |
| best-dash-cam-under-300 | 42 | 37 | 3 | 2 | 0 | 0 |
| fopo-s11-dual-16-inch-laptop-screen-extender | 7 | 7 | 0 | 0 | 0 | 0 |
| redodo-36v-50ah-trolling-low-temp | 9 | 9 | 0 | 0 | 0 | 0 |
| **All** | **131** | **120** | **8** | **3** | **0** | **0** |

```json
{"pages": [
 {"page": "vankyo-discount-codes", "checked": 9, "correct": 8, "wrong": 0, "inconsistent": 1, "cnv": 0, "pick": 0},
 {"page": "best-nas-with-thunderbolt-4-direct-to-mac", "checked": 36, "correct": 34, "wrong": 2, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-smart-projector-for-outdoor-movies", "checked": 18, "correct": 18, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "fitness-tracker-with-blood-pressure-monitor", "checked": 10, "correct": 7, "wrong": 3, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-dash-cam-under-300", "checked": 42, "correct": 37, "wrong": 3, "inconsistent": 2, "cnv": 0, "pick": 0},
 {"page": "fopo-s11-dual-16-inch-laptop-screen-extender", "checked": 7, "correct": 7, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "redodo-36v-50ah-trolling-low-temp", "checked": 9, "correct": 9, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0}],
 "findings": [
 {"page": "vankyo-discount-codes", "verdict": "inconsistent", "where": "prose, Product by product", "quote": "the verified store price of the VANKYO Leisure 3R Air Smart Projector with Built-in Roku TV is $119.99. Buy: https://dealectric.com/go/vankyo-leisure-3r-air-roku-tv", "store": "$119.99 – Sold Out, Notify me when available; the page's own table marks it sold out. VANKYO, https://ivankyo.com/products/vankyo-leisure-3r-air-smart-projector-with-built-in-roku-tv", "read_utc": "10:07", "fix": "Dealectric lists no VANKYO discount code; the VANKYO Leisure 3R Air Smart Projector with Built-in Roku TV is sold out at VANKYO's store (read 2026-12-11); its last listed price was $119.99."},
 {"page": "best-nas-with-thunderbolt-4-direct-to-mac", "verdict": "wrong", "where": "sources", "quote": "05S01 bundle 5,999", "store": "TBS-h574TX-i5UC-05S01-US $2,999.00, old price $5,999.00, In stock. QNAP Store, https://store.qnap.com/tbs-h574tx-i5uc-05s01-us.html (claim dated 2026-11-13)", "read_utc": "10:09", "fix": "05S01 bundle 2,999 (was 5,999; read 2026-12-11), or drop the bundle from the line"},
 {"page": "best-nas-with-thunderbolt-4-direct-to-mac", "verdict": "wrong", "where": "sources", "quote": "in stock, delivery quoted Dec 3-8 (read 2026-12-01)", "store": "In stock at $1,229.99; the Dec 3-8 window has passed; page now says 'Order Processing: Generally 1-3 business days. Shipping & Delivery: Generally 3-8 business days.' UGREEN, https://ai.ugreen.com/products/ugreen-nasync-dxp6800-ultra-nas-storage (claim dated 2026-12-01)", "read_utc": "10:08", "fix": "in stock (read 2026-12-11); UGREEN quotes 1-3 business days to process and 3-8 business days to deliver"},
 {"page": "fitness-tracker-with-blood-pressure-monitor", "verdict": "wrong", "where": "header Pick line", "quote": "Pick: Samsung Galaxy Watch 8, 40 mm, LTE, $299.99 on Amazon (checked 2026-12-10)", "store": "$338.00, ships from Amazon, sold by RhodyRetail; all six new offers $338.00 including Amazon.com; landed ASIN B0F7PX6RSB, 'Samsung Galaxy Watch 8 40mm LTE Smartwatch ... Graphite [US Version, Amazon Exclusive 2Yr Warranty]', https://www.amazon.com/dp/B0F7PX6RSB", "read_utc": "10:23", "fix": "Pick: Samsung Galaxy Watch 8, 40 mm, LTE, $338.00 on Amazon (checked 2026-12-11)"},
 {"page": "fitness-tracker-with-blood-pressure-monitor", "verdict": "wrong", "where": "short answer", "quote": "$299.99 on Amazon (checked 2026-12-07)", "store": "$338.00, ships from Amazon, sold by RhodyRetail; Amazon.com's own new offer also $338.00; ASIN B0F7PX6RSB, https://www.amazon.com/dp/B0F7PX6RSB", "read_utc": "10:23", "fix": "$338.00 on Amazon (checked 2026-12-11)"},
 {"page": "fitness-tracker-with-blood-pressure-monitor", "verdict": "wrong", "where": "table row Samsung Galaxy Watch 8, Price cell", "quote": "$299.99 on Amazon (checked 2026-12-10)", "store": "$338.00, ships from Amazon, sold by RhodyRetail; Amazon.com's own new offer also $338.00; ASIN B0F7PX6RSB, https://www.amazon.com/dp/B0F7PX6RSB", "read_utc": "10:23", "fix": "$338.00 on Amazon (checked 2026-12-11)"},
 {"page": "best-dash-cam-under-300", "verdict": "inconsistent", "where": "table row VIOFO A229 Pro 2CH, Price cell", "quote": "$349.99 (viofo.com, 2026-12-09); $230.99 (Amazon, 2026-12-09)", "store": "viofo.com lists $349.99; cart $249.99 after 'Christmas Sale: Automatic US$100 Off', which the page's short answer gives as the viofo.com price. https://www.viofo.com/products/viofo-a229-pro-2ch-front-and-rear-4k-2k-hdr-dual-dash-cam-with-sony-starvis-2-sensors", "read_utc": "10:12", "fix": "$249.99 in viofo.com's cart ($349.99 list, automatic $100 off, 2026-12-11); $230.99 (Amazon, 2026-12-11)"},
 {"page": "best-dash-cam-under-300", "verdict": "inconsistent", "where": "table row VIOFO A229 Plus 2CH, Price cell", "quote": "$229.99 (viofo.com, 2026-12-09); $167.99 (Amazon, 2026-12-09)", "store": "viofo.com lists $229.99; cart $169.99 after 'Christmas Sale: Automatic US$60 Off', which the page's prose gives as the viofo.com price. https://www.viofo.com/products/viofo-a229-plus-2ch-front-and-rear-2k2k-hdr-5ghz-wi-fi-gps-voice-control-dual-dash-camera-with-sony-starvis-2-sensor", "read_utc": "10:13", "fix": "$169.99 in viofo.com's cart ($229.99 list, automatic $60 off, 2026-12-11); $167.99 (Amazon, 2026-12-11)"},
 {"page": "best-dash-cam-under-300", "verdict": "wrong", "where": "prose, What the differences mean", "quote": "VIOFO A229 Ultra 2CH ($299.99 on Amazon, or $325.98 with a $25.99 HK4", "store": "Amazon: 'Currently unavailable. We don't know when or if this item will be back in stock.'; no featured offer, no other sellers; landed ASIN B0FNR7N74L 'VIOFO A229 Ultra 2CH Dash Cam Front and Rear, Dual 4K Dashcam HDR with GPS', https://www.amazon.com/dp/B0FNR7N74L", "read_utc": "10:14", "fix": "VIOFO A229 Ultra 2CH ($329.99 in viofo.com's cart after an automatic $80 off its $409.99 list price, or $355.98 with a $25.99 HK4, read 2026-12-11; unavailable on Amazon that day)"},
 {"page": "best-dash-cam-under-300", "verdict": "wrong", "where": "prose, What the differences mean; repeated in sources", "quote": "$409.99 at viofo.com", "store": "viofo.com lists $409.99 but the cart takes $80.00 off under 'Christmas Sale: Automatic US$80 Off': $329.99 to pay. https://www.viofo.com/products/viofo-a229-ultra-2ch-4k-front-4k-rear-dashcam-with-dual-sony-starvis-2-sensors", "read_utc": "10:15", "fix": "$329.99 in viofo.com's cart after an automatic $80 off its $409.99 list price (read 2026-12-11)"},
 {"page": "best-dash-cam-under-300", "verdict": "wrong", "where": "use table, row Rideshare, cabin camera needed", "quote": "Records front, cabin and rear; $359.99 at Vantrue's store", "store": "Nexus 4S $209.99, regular price $359.99, Save 42%, in stock. Vantrue US store, https://www.vantrue.com/products/n4s", "read_utc": "10:18", "fix": "Records front, cabin and rear; $209.99 at Vantrue's store on 2026-12-11 (regular price $359.99), $234.98 with the $24.99 Universal ACC kit"}
 ]}
```
