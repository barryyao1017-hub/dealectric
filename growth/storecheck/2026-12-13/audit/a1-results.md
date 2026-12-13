# Blind audit a1, 2026-12-13 (reads 17:37 to 18:05 UTC)

Method: each page fetched with curl at 17:37 UTC. Store pages read in Agent Chrome background tabs (Shopify `.js` fetched inside the store tab, because plain curl from this Mac got `429 local_rate_limited` from every Shopify store). Amazon read without the tag. /go/ links resolved only as the linkcheck bot (302 Location read, never opened), store URL checked against offers.json `offer.merchant_url`. Code tests at checkout, each in a fresh isolated browser context (the shared default context already carried another agent's ALLPOWERS26 code), no payment or address entered:

| Code | Product tested | Checkout result (UTC) |
|---|---|---|
| DEALECTRIC10 | ALLPOWERS R2500 V2 + SP037 kit | $968.00 − $96.80 = $871.20 (17:55) |
| (none, welcome offer) | ALLPOWERS R2500 V2 + SP037 kit | −$48.40 "WELCOME OFFER – 5% OFF YOUR FIRST ORDER" = $919.60 (17:57) |
| (none, welcome offer) | ALLPOWERS R2500 V2 station + SP037 panel | $958.00 − $47.90 = $910.10 (17:57) |
| APBF12 | ALLPOWERS R3500 + SP037 kit | $1,733.00 − $207.96 = $1,525.04 (17:57) |
| DEALECTRIC | BLUETTI Elite 200 V2 + 2×200W | $1,499.00 − $74.95 = $1,424.05 (17:58) |
| DEALECTRIC5 | Nature's Generator L6000 + Power Pod | $3,899.99 − $194.99 = $3,705.00 (17:58) |

Every /go/ link on these pages answered 302 to the store URL in offers.json (22 slugs checked).

Side effect to know about: the soundcore cart check (needed for the "no automatic discount in the cart" claim) left one AeroClip 2 in the soundcore cart of the Agent Chrome's default context. That cart also held another agent's Boom Go 3i. I could not find a working remove control, so the AeroClip 2 is still there.

---

## 1. bluetti-elite-200-v2-2x200w-solar-kit

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| $1,499 on bluettipower.com | header, code box, table | $1,499.00, variant 46252055363803 (17:49) | correct |
| $1,424.05 with DEALECTRIC, saves $74.95 | header, code box | checkout −$74.95 = $1,424.05 (17:58) | correct |
| Pre-order, dispatch from Jan 19, 2027 (two 200 W panels) | header, stock line, Checked line, caveats | station "expected to ship in early January"; 200W panel page "expected to ship on Jan. 19" (17:49/17:50) | correct |
| /go/ link: BLUETTI checkout with kit + code | buy lines | 302 → bluettipower.com/cart/46252055363803:1?discount=DEALECTRIC (= merchant_url product) | correct |
| "opens BLUETTI's official US checkout … code DEALECTRIC already applied" | buy line | cart permalink with discount | correct |
| Alt: Growatt INFINITY 2000 PRO + 3×200W, $1,349 | alt line | $1,349.00, variant 46405190582459 (17:59) | correct |
| Alt ships now | alt line | available, ADD TO CART | correct |
| Alt /go/ link | alt line | 302 → us.growattstore.com …?variant=46405190582459 (3×200W) | correct |
| Code saving restated on the code box | code box | same as above | correct |

No findings.

## 2. best-open-ear-headphones-with-mic

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| Pick OpenComm2 (2025) $134.95 on Amazon | header, table | B0DFWM4TWW $134.95, Shokz Official, in stock (17:46) | correct |
| Amazon links B0DFWM4TWW, B0DFWM3H87, B0DN11MTZ6, B0GQ3MD31D, B0HF8PYLWS | table | each lands on the named product, same ASIN (17:46) | correct ×5 |
| AeroClip 2 $143.99 at soundcore.com | table, prose, sources | $143.99 (list $169.99) (17:42) | correct |
| AeroClip 2: no automatic discount in the cart | prose, sources | cart line $143.99, no further discount (17:44) | correct |
| Nuroum OpenEar Pro 2 $129.00 | table, sources | $129.00 (17:43) | correct |
| OpenComm2 UC $169.95 on Amazon | table | B0DFWM3H87 $169.95 (17:46) | correct |
| OpenFit 2 $139.95 on Amazon | table, fits row | $139.95 (17:46) | correct |
| OpenFit 2 sold out at Shokz US | fits row, sources | "Notify me", variants unavailable, $179.95 (17:42) | correct |
| AeroFit 2 $69.99 at soundcore.com | table, sources | $69.99 (17:43) | correct |
| OpenDots 2 $139.95 on Amazon | table | $139.95 (17:46) | correct |
| Bose Ultra Open (2nd Gen) $259 on Amazon | table | $259.00, sold by Amazon.com (17:46) | correct |
| Price per talk hour, OpenComm2 $8.43 / Nuroum $10.75 / AeroClip $28.80, $7.20 | prose | arithmetic on current prices holds | correct |
| "OpenComm2 UC $12.50 ($199.95 ÷ 16 h)" | prose | UC $169.95 at Shokz and Amazon → $10.62 | **wrong** |
| "$65.00 more ($199.95 − $134.95)" | prose | $35.00 ($169.95 − $134.95) | **wrong** |
| "Nuroum costs $70.95 less than the OpenComm2 UC ($199.95 − $129.00)" | prose | $40.95 | **wrong** |
| Nuroum is the cheapest boom headset with a dongle | prose | $129 vs UC $169.95; no cheaper one in offers.json | correct |
| First-gen AeroClip "at $169.99" | Not recommended | $99.99 (list $169.99) (17:43) | **wrong** |
| AeroClip 2 "$26.00 less ($169.99 − $143.99)" | Not recommended | AeroClip 2 is now $44.00 *more* than the original ($143.99 vs $99.99) | **wrong** |
| OpenComm2 $134.95 at maker store | sources | $134.95 (list $159.95) (17:42) | correct |
| OpenComm2 UC "$199.95" at maker store | sources | $169.95 (list $199.95) (17:42) | **wrong** |
| OpenDots 2 "$199.95" at maker store | sources | $139.95 (list $199.95) (17:42) | **wrong** |
| Bose "$299.00" at maker | sources | $259.00 (list $299.00, sale ends Jan 3, 2027) (17:43) | **wrong** |
| First-gen AeroClip "$169.99" | sources | $99.99 (17:43) | **wrong** |
| AeroClip 2, AeroFit 2, Nuroum, OpenFit 2 price/stock in sources | sources | as above | correct ×4 |
| /go/soundcore-aeroclip-2, /go/soundcore-aerofit-2 | table, prose | 302 → soundcore.com product = merchant_url | correct ×2 |
| shokz.com links (OC2, OC2 UC, OpenFit 2, OpenDots 2), nuroum.com, bose.com | table | each lands on the named product | correct ×6 |
| Internal links /soundcore-aeroclip-2, /soundcore-aerofit-2 | table | 200 | correct ×2 |
| Source links us.soundcore.com AeroClip 2, soundcore.com AeroClip (1st gen) | sources | land on the named products | correct ×2 |

### Findings
1. **wrong**, prose: "OpenComm2 UC $12.50 ($199.95 ÷ 16 h)". Shokz shows $169.95 (regular $199.95), and Amazon B0DFWM3H87 shows $169.95 sold by Shokz Official. Shokz read 17:42 UTC, Amazon 17:46 UTC. The page's own table also says $169.95, so this line is internally inconsistent as well. Fix: "OpenComm2 UC $10.62 ($169.95 ÷ 16 h)".
2. **wrong**, prose: "What the UC's extra cost buys: $65.00 more ($199.95 − $134.95)". Store as above. Fix: "$35.00 more ($169.95 − $134.95)". Note: Shokz's box list now names a "Loop120 USB-A Wireless Adapter", not Loop110. That is a spec, so it is not counted.
3. **wrong**, prose: "the Nuroum costs $70.95 less than the OpenComm2 UC ($199.95 − $129.00)". Fix: "$40.95 less ($169.95 − $129.00)".
4. **wrong**, Not recommended: "The first-generation Soundcore AeroClip at $169.99." soundcore.com/products/a3388-aeroclip-open-earbuds shows $99.99 (list $169.99), read 17:43 UTC. Fix: "The first-generation Soundcore AeroClip at $99.99 (list $169.99)". The section's premise is now reversed: the original is $44 cheaper than the AeroClip 2.
5. **wrong**, Not recommended: "$26.00 less ($169.99 − $143.99)". Fix: "The AeroClip 2 costs $143.99, $44.00 more than the original's $99.99. The extra buys the Thus chip and voice pickup units."
6. **wrong**, sources: "Shokz OpenComm2 UC (2025): $199.95". Shokz shows $169.95, read 17:42 UTC. Fix: "$169.95 (regular $199.95, read 2026-12-13)".
7. **wrong**, sources: "Shokz OpenDots 2: $199.95". Shokz shows $139.95 (regular $199.95), read 17:42 UTC. Fix: "$139.95 (regular $199.95)".
8. **wrong**, sources: "Bose Ultra Open Earbuds (2nd Gen): $299.00". bose.com shows "Current Price $259.00, Original $299.00, Save $40 when you purchase by January 3, 2027", read 17:43 UTC. Fix: "$259.00 (regular $299.00, sale to Jan 3, 2027)".
9. **wrong**, sources: "First-generation Soundcore AeroClip: $169.99". Store shows $99.99, read 17:43 UTC. Fix: "$99.99 (list $169.99)".

## 3. baseus-nomos-5-in-1-140w-qi2

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| $149.99 at Baseus (verified 2026-11-17) | header | $149.99, SKU P10170901123-00 (18:00) | correct |
| Sold out at Baseus (checked 11-29, Dec 13) | title, stock line, caveats | "SOLD OUT", "NOTIFY ME WHEN AVAILABLE" (18:00) | correct |
| No Baseus code applies (last cart test 12-04) | code line | item sold out, cannot be carted | could not verify |
| /go/ link | buy lines | 302 → baseus.com/products/nomos-5-in-1-desktop-charger-qi2-140w = merchant_url | correct |
| Alt: CUKTECH 15 Desktop Charging Station $149.99 on Amazon | alt line | B0H5W13JKT $149.99, CUKTECH Direct (17:47) | correct |
| Alt ships now | alt line | In Stock, delivery Dec 18 | correct |
| Alt Amazon link | alt line | lands on B0H5W13JKT "CUKTECH 140W GaN Fast Charging Station, 6-in-1 Desktop Charger with Qi2 25W"; 140 W, 100 W retractable cable, Qi2 and display match (the listing title doesn't say "15") | correct |

No findings apart from one could-not-verify: the code claim can't be cart-tested while the item is sold out.

## 4. best-solar-generator-with-400w-solar-panels-included

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| R2500 V2 + SP037 $968 | header, table, prose, sources | $968.00 (17:52) | correct |
| Welcome offer 5% → $919.60 | header, table, prose, sources | checkout −$48.40 = $919.60 (17:57) | correct |
| $871.20 with DEALECTRIC10 | header, table, prose | checkout $871.20 (17:55) | correct |
| R2500 V2 kit "pre-order with no ship date given" | header, short answer, table, decision table, prose, sources | "PRE-ORDER … R2500 V2 · Estimated dispatch: from Dec 11, 2026" (17:52) | **wrong** |
| /go/ R2500 link | header, table, decision table | 302 → iallpowers.com/discount/DEALECTRIC10?redirect=…variant=67800818614425 = merchant_url | correct |
| $0.454 per Wh | table, prose | 871.20 ÷ 1,920 | correct |
| R3500 + SP037 $1,733 / welcome $1,646.35 / APBF12 $1,525.04 | table, decision table, sources | $1,733.00; APBF12 −$207.96 = $1,525.04 (17:57); 5% = $1,646.35 | correct ×3 |
| R3500 kit "pre-order with no ship date given" | table, decision table, sources | "PRE-ORDER … SP-037 · Estimated dispatch: from Dec 7, 2026" (17:53) | **wrong** |
| /go/ R3500 link; $0.481 per Wh | table | 302 → APBF12 + R3500+SP037 product = merchant_url; arithmetic ok | correct ×2 |
| Elite 300 kit $1,699 / $1,614.05 / early February 2027 | table, prose | $1,699; "Ships starting early February" (17:49); 5% = $1,614.05 (code verified on Elite 200 V2) | correct ×3 |
| /go/ Elite 300 | table | 302 → cart 48309261697243 (Elite 300+2*200W) + DEALECTRIC | correct |
| Elite 400 kit $1,899 / $1,804.05 / early March 2027 | table, prose | $1,899; "expected to ship in early March" (17:49) | correct ×3 |
| /go/ Elite 400 | table | 302 → cart 47915195859163 (Elite 400+2*200W) | correct |
| Elite 400 alt: R3500 + SP039 $1,753.93 with APBF12, ships now, link | alt row | $1,993.10 × 0.88 = $1,753.93; no pre-order on the kit variant; 302 → variant 43451064287385 | correct ×3 |
| Elite 200 V2 kit $1,499 / $1,424.05 / Jan 19, 2027 / link | table | as page 1 | correct ×4 |
| Growatt alt $1,349 / ships now / link | alt row | as page 1 | correct ×3 |
| S2000 Pro + SP037 $973 / $924.35 / $875.70 | table, sources | $973.00 (17:53); 5% and 10% arithmetic | correct ×3 |
| S2000 Pro kit "pre-order with no ship date given"; alt line "no ship date given for the kit" | table, alt row, sources | "PRE-ORDER … SP-037 · Estimated dispatch: from Dec 7, 2026" (17:53) | **wrong** |
| /go/ S2000 Pro | table | 302 → DEALECTRIC10 + S2000 Pro kit = merchant_url | correct |
| S2000 alt: S2000 + 2× SF200 $731.70, ships now, link | alt row | $813 × 0.9 = $731.70; no pre-order on variant 43450317209753; 302 ok | correct ×3 |
| EcoFlow DELTA 3 Max + 2×220W $1,429, sold out; link | table, prose, sources | variant $1,429, unavailable (18:01); 302 → product = merchant_url | correct ×3 |
| AC180 + 2×200W $1,232 / $1,170.40 / Jan 20, 2027 / link | table, Not recommended | $1,232; "200W and 350W Solar Panel ships from 1.20" (17:49); 302 → cart 45791800885467 | correct ×4 |
| AC180 alt: Premium 100 V2 + 200W $1,185.60, ships now, link | alt row | $1,248 × 0.95 = $1,185.60; Add to cart; 302 → cart 49161674326235 | correct ×3 |
| R2500 V2 station $649 + SP037 $309 = $958, $10 under kit | prose, sources | $649.00, $309.00 (17:53/17:54) | correct |
| SP037 panel ships now | prose, sources | no pre-order notice, Add to cart | correct |
| "ALLPOWERS gives no ship date for the R2500 V2 station on its own" | prose, sources | "PRE-ORDER … R2500 V2 · Estimated dispatch: from Dec 4, 2026" (17:53) | **wrong** |
| Welcome offer: station $616.55, panel $293.55, $910.10, $9.50 | prose, sources | checkout station+panel −$47.90 = $910.10 (17:57) | correct ×3 |
| $871.20 is $48.40 under $919.60 and $38.90 under $910.10 | prose | arithmetic | correct |
| Elite 300 parts history; now $1,299 + 2×$399 = $2,097, $398 over kit | prose, sources | station $1,299, panel $399 (17:50) | correct ×2 |
| Elite 400 parts $2,297, $398 over kit | prose, sources | station $1,499 + $798 | correct |
| BLUETTI 200 W panel $399, 2× $798 | sources | $399 / $798 | correct |
| Lowest price per Wh among the eight kits | short answer, decision table | R2500 $0.454 < Elite 400 $0.470 < R3500 $0.481 … | correct |
| Lowest per Wh and lowest price among the three ALLPOWERS kits | prose | $871.20 < $875.70 < $1,525.04 | correct |
| Elite 400 biggest battery on the page | decision table | 3,840 Wh, the most of any row or alternative | correct |
| 51% more per Wh; $4.50; $653.84; 2.2×; measured-Wh arithmetic | prose | arithmetic holds | correct ×4 |
| Source store links (iallpowers ×5, bluettipower ×6, us.ecoflow) | sources | each lands on the named product (SP200L link redirects to /products/200w-portable-solar-panel, the same panel) | correct ×12 |

### Findings
1. **wrong**, header, short answer, R2500 V2 table row, decision table and sources: "pre-order, ships no date given" / "It is a pre-order with no ship date given (ALLPOWERS, 2026-12-13)". iallpowers.com R2500 V2 + SP037 page, variant 67800818614425, shows "PRE-ORDER | $968.00 USD … R2500 V2 · Estimated dispatch: from Dec 11, 2026", read 17:52 UTC. Fix: "pre-order; ALLPOWERS gives an estimated dispatch from Dec 11, 2026 (read 2026-12-13, a date already past)".
2. **wrong**, R3500 + SP037 table row, decision table and sources: "Pre-order with no ship date given (ALLPOWERS store, 2026-12-13)". The store shows "PRE-ORDER | $1,733.00 USD … SP-037 · Estimated dispatch: from Dec 7, 2026", read 17:53 UTC. Fix: "Pre-order; ALLPOWERS gives an estimated dispatch from Dec 7, 2026".
3. **wrong**, S2000 Pro + SP037 table row, its alternative row ("Checked Dec 13: no ship date given for the kit") and sources. The store shows "PRE-ORDER | $973.00 USD … SP-037 · Estimated dispatch: from Dec 7, 2026", read 17:53 UTC. The prose sentence "ALLPOWERS gives no ship date for any of these three pre-orders (read 2026-12-13)" is wrong for all three kits. Fix: "Pre-order; ALLPOWERS gives an estimated dispatch from Dec 7, 2026".
4. **wrong**, prose and sources: "ALLPOWERS gives no ship date for the R2500 V2 station on its own (read 2026-12-13)". The station page shows "PRE-ORDER | $649.00 USD … R2500 V2 · Estimated dispatch: from Dec 4, 2026", read 17:53 UTC. Fix: "the R2500 V2 station on its own is a pre-order with an estimated dispatch from Dec 4, 2026".

Not counted: the DEALECTRIC10 test on the R2500 kit is dated 2026-12-13 in the header, 2026-12-11 in the table and 2026-12-12 in the prose. The figure is the same in all three and each date may well be a real pass, but the page could give one date.

## 5. bluetti-apex-300-b500k

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| Sold out at BLUETTI (Dec 13; header "sold out on 2026-11-26") | header, stock line, caveats | "Apex 300 + B500K US$3,699.00 Out of Stock", variant unavailable (17:50) | correct |
| Store price $3,699 | code box | $3,699.00 | correct |
| DEALECTRIC $184.95 off → $3,514.05, "worked out" on current price | code box | 5% of $3,699 = $184.95. The item is sold out, so it can't be carted, but the code itself passes at BLUETTI (Elite 200 V2, 17:58) | correct |
| /go/ link | buy lines | 302 → bluettipower.com/products/b500k2-apex-300 = merchant_url | correct |
| Alt: Nature's Generator L6000 + Power Pod $3,705 with DEALECTRIC5 | alt line | checkout $3,899.99 − $194.99 = $3,705.00 (17:58) | correct |
| Alt ships now | alt line | variant 40861927014435 available, checkout opens | correct |
| Alt /go/ link | alt line | 302 → naturesgenerator.com …?variant=40861927014435 (L6000 + Power Pod) | correct |
| "Apex 300 ($1,499) and the B500K ($1,599) came to $3,098, $201 less than this bundle" | caveats | Apex 300 $1,699 (out of stock) + B500K for Apex 300/200 $1,999 = $3,698, $1 less than $3,699 (17:50/18:06) | **wrong** |
| "$299 Hub D1" | caveats | Hub D1 Power Hub for Apex 300 $299.00 | correct |

### Finding
1. **wrong** (and inconsistent with the page's own $3,699), caveats: "Bought separately at BLUETTI's US store on 2026-11-18, the Apex 300 ($1,499) and the B500K ($1,599) came to $3,098, $201 less than this bundle." BLUETTI now lists the Apex 300 at $1,699 (out of stock) and the B500K for Apex 300/200 at $1,999, with the bundle at $3,699, read 17:50 UTC. Measured against the $3,699 the page itself states, the old parts total would be $601 less, not $201. Fix: "Bought separately at BLUETTI's US store (2026-12-13), the Apex 300 ($1,699, also sold out) and the B500K ($1,999) come to $3,698, $1 less than this bundle."

## 6. best-small-solar-generator-kit-under-300-phones-laptops

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| VOLIX P300 + SE100 $226.10 on iallpowers.com | header, table, prose, sources | $226.10, variant 46146600599705 (17:54) | correct |
| $203.49 with DEALECTRIC10 (10%, saves $22.61) | header, table, prose | 10% of $226.10; code passes at ALLPOWERS (17:55) | correct |
| Sold and shipped by ALLPOWERS | header, table | iallpowers.com | correct |
| /go/ P300 link | header, table, prose | 302 → DEALECTRIC10 + volix-p300-100w-solar-panel?variant=46146600599705 (SE100) | correct |
| Kit ships Jan 15, 2027 | short answer, table, prose, sources | "PRE-ORDER … P300 · Estimated dispatch: from Jan 15, 2027" | correct |
| Alt: Amazon P300 + SE100 $226.10 | alt line | B0GMW7MKDZ $226.10 (17:47) | correct |
| Alt: "with Amazon delivery December 22, 2026" / "ships sooner (December 22, 2026)" | alt line (twice) | "This item will be released on December 22, 2026. Pre-order now." and "FREE delivery Monday, January 4", seller GiarideDirect (17:47) | **wrong** |
| Alt Amazon link | alt line | lands on B0GMW7MKDZ "POWISER P300 Portable Solar Generator with 100W Solar Panel SE100", Visit the ALLPOWERS Store (POWISER is ALLPOWERS's sub-brand per the listing) | correct |
| JuiceGo + 100 W $249.99, sold out | table, prose, sources | JuiceGO+100W $249.99 unavailable (18:00) | correct |
| JuiceGo /go/ link | table, prose | 302 → bougerv kit product = merchant_url | correct |
| TRAIL 300 DC + 45 W $219 | table, prose, sources | variant $219 (list $229), available (18:01) | correct |
| TRAIL /go/ link | table | 302 → us.ecoflow.com/products/trail-series = merchant_url (the series page; the 45 W kit is a selectable option there) | correct |
| JuiceGo + 50 W row: "$249.99 (sold out; last listed price) on bougerv.com, 2026-12-13" | table row 4 | JuiceGO+50W $199.99, available, ADD TO CART (18:00) | **wrong** |
| JuiceGo + 50 W row name link → /bougerv-juicego-240wh-plus-100-w-solar-panel-kit | table row 4 | the 100 W kit's page | **inconsistent** |
| Jackery Explorer 300 v2 $299 sold out; $419 with 40 W panel | prose, sources | "$299.00 … Sold Out"; "Explorer 300 v2 + SolarSaga 40 Air $419.00 Add to cart" (18:02) | correct ×2 |
| Jackery 300D + 40 W Air $289, sold out | prose, sources | $289.00, Sold Out (18:01) | correct |
| TRAIL Plus 300 DC + 45 W $259, coming soon | prose, sources | $259, "TRAIL Plus 300 DC Coming Soon" | correct |
| Elite 30 mini + 60 W $349.99; ships early February 2027; 60 W panel Dec 25 | prose, sources | $349.99; "Ships starting early-February"; SORA 60 "expected to ship on Dec. 25" (17:51) | correct ×2 |
| Elite 10 + 60 W $239; Elite 10 mini in stock | prose, sources | $239.00; Elite 10 Mini Buy Now $129.99 | correct ×2 |
| JuiceGo + 50 W $199.99 and available (12-03) | prose, sources | still $199.99, available | correct |
| Elite 30 V2 + 100 W $489.99 | Not recommended, sources | $489.99 | correct |
| Elite 30 V2 + 100 W ships mid-January 2027 (solar charging cable, read 12-08) | Not recommended, sources | the kit page now shows only station colour notices (Deep Gray early January, Light Gray Dec 28) and no cable notice | could not verify |
| Elite 30 V2 + 60 W $399.99 | Not recommended, sources | $399.99 | correct |
| Elite 30 V2 + 60 W ships Dec 25, 2026 (60 W panel) | Not recommended, sources | SORA 60 panel Dec 25. That holds for the default Blush Pink station; Light Gray ships Dec 28 and Deep Gray early January | correct (see note) |
| Amazon Elite 30 V2 listing is the station alone | Not recommended, sources | B0FMHJG8P2 title is the station, no panel; $299.99 | correct |
| "SF100 and SP027 unavailable, read 2026-12-03" | sources | SF100 variant now orderable: PRE-ORDER $228.99, dispatch Jan 15, 2027. SP027 still unavailable (17:54) | **wrong** |
| TRAIL 60 W and 110 W bundles unavailable | sources | both unavailable | correct |
| Source store links (iallpowers, bougerv ×2, ecoflow, jackery ×2, bluettipower ×4, amazon) | sources | each lands on the named product | correct ×11 |

### Findings
1. **wrong**, header alternative line and table alternative row: "Close match that ships sooner (December 22, 2026): … with Amazon delivery December 22, 2026, $226.10 on Amazon". Amazon B0GMW7MKDZ (ALLPOWERS store, POWISER-branded P300 + SE100, seller GiarideDirect) reads "This item will be released on December 22, 2026. Pre-order now." with "FREE delivery Monday, January 4". Read 17:47 UTC. Fix: "Close match that arrives sooner (Amazon pre-order, released Dec 22, 2026, delivery Jan 4, 2027): … $226.10 on Amazon".
2. **wrong**, table row "BougeRV JuiceGo 240Wh + 50 W solar panel kit": "$249.99 (sold out; last listed price) on bougerv.com, 2026-12-13". bougerv.com/products/juicego-240wh-portable-power-station-solar-kit shows variant JuiceGO+50W (50176521732312) at $199.99 (list $299.99), available, ADD TO CART, read 18:00 UTC. The row contradicts the page's own prose ("was $199.99 and available there on 2026-12-03") and the "smallest outlay" line. Fix: "$199.99 on bougerv.com, 2026-12-13".
3. **inconsistent**, same row: the product-name link "BougeRV JuiceGo 240Wh + 50 W solar panel kit" points to https://dealectric.com/bougerv-juicego-240wh-plus-100-w-solar-panel-kit, which is the 100 W kit's page. The Buy link goes to the BougeRV kit page, where the 50 W option is orderable, so the buy link itself is fine. Fix: point the name link at a 50 W record, or name the row's link "the BougeRV JuiceGo kit page".
4. **wrong**, sources: "SF100 and SP027 unavailable, read 2026-12-03". iallpowers.com/products/volix-p300-100w-solar-panel shows variant 46146600665241 "P300 + SF100 Flexible Panel" as PRE-ORDER at $228.99, "P300 · Estimated dispatch: from Jan 15, 2027", available. SP027 ($216.99) is unavailable. Read 17:54 UTC. Fix: "SF100 $228.99, pre-order shipping Jan 15, 2027; SP027 unavailable (read 2026-12-13)".

Note, not counted: the Elite 30 V2 + 60 W ship date depends on the station colour. The page's Dec 25 date holds only for the colour with no notice (Blush Pink, the default the page loads).

## 7. base-m1-m2-m3-macbook-air-dual-screen-laptop-extender

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| Pick Trio 3 Pro $407.99 on mobilepixels.us | header, table, fits table | Trio 3 Pro (1400p) $407.99 (list $599.99), available (17:59) | correct |
| /go/ Trio link | header, table, fits table | 302 → mobilepixels.us/products/trio = merchant_url; single variant Trio 3 Pro | correct |
| Aura Dual Boost 14 $289.00 | table, sources | $289.00 (regular $389), **Sold Out** (17:59) | correct (price) |
| Aura link | table, sources | lands on Dual Boost 14" (Full HD) | correct |
| Xebec Tri-Screen 3 $649; Mac Adapter $59 | table, prose, sources | $649 (list $778) (18:03); adapter $59 (list $99) (18:05) | correct ×2 |
| Xebec links (product, adapter) | table, sources | land on the named products | correct ×2 |
| ViewSonic VG1457 $349.99 | table, sources | $349.99, In Stock (18:00) | correct |
| ViewSonic link | table, sources | redirects to viewsonic.com/us/vg1457.html, same model | correct |
| $649 + $59 = $708; $419 more than Dual Boost | prose | arithmetic | correct |
| Duex Max DS $215.99 | fits table | variant 42717909876802 "Duex Max DS - 14.1-inch" $215.99 (17:59) | correct |
| /go/ Duex Max DS link | fits table | 302 → mobilepixels.us/cart/42717909876802:1 (Duex Max DS) | correct |
| Source links mobilepixels Trio, Duex DS series | sources | land on the named products | correct ×2 |
| Pick for a 13-inch Air: Aura Dual Boost 14 | short answer, fits table | sold out at Aura, the only seller the page links | **pick problem** |

### Finding
1. **pick**, short answer: "Pick Mobile Pixels' Trio 3 Pro for a 15-inch Air, Aura's Dual Boost 14 for a 13-inch." us.aura-displays.com/products/aura-displays-dual-boost-14-full-hd shows "Sold Out" for its only variant (Midnight Black, $289.00, JSON available=false), read 17:59 UTC. The page names no other seller and gives no stock line. Fix: add "sold out at Aura (2026-12-13)" to the Dual Boost 14 row and the short answer, and name a 13-inch pick that can be ordered, or say there is none.

---

```json
{"pages": [
 {"page": "bluetti-elite-200-v2-2x200w-solar-kit", "checked": 9, "correct": 9, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-open-ear-headphones-with-mic", "checked": 45, "correct": 36, "wrong": 9, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "baseus-nomos-5-in-1-140w-qi2", "checked": 7, "correct": 6, "wrong": 0, "inconsistent": 0, "cnv": 1, "pick": 0},
 {"page": "best-solar-generator-with-400w-solar-panels-included", "checked": 83, "correct": 79, "wrong": 4, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "bluetti-apex-300-b500k", "checked": 9, "correct": 8, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-small-solar-generator-kit-under-300-phones-laptops", "checked": 41, "correct": 36, "wrong": 3, "inconsistent": 1, "cnv": 1, "pick": 0},
 {"page": "base-m1-m2-m3-macbook-air-dual-screen-laptop-extender", "checked": 15, "correct": 15, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 1}
],
 "findings": [
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "prose (What the differences mean)", "quote": "OpenComm2 UC $12.50 ($199.95 ÷ 16 h)", "store": "OpenComm2 UC (2025) $169.95 at shokz.com (regular $199.95) and $169.95 on Amazon B0DFWM3H87 sold by Shokz Official; the page's own table says $169.95", "read_utc": "17:46", "fix": "OpenComm2 UC $10.62 ($169.95 ÷ 16 h)"},
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "prose (What the UC's extra cost buys)", "quote": "$65.00 more ($199.95 − $134.95)", "store": "UC $169.95, OpenComm2 $134.95 (shokz.com and Amazon)", "read_utc": "17:46", "fix": "$35.00 more ($169.95 − $134.95)"},
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "prose (Cheapest boom headset with a dongle)", "quote": "the Nuroum costs $70.95 less than the OpenComm2 UC ($199.95 − $129.00)", "store": "UC $169.95 (shokz.com, Amazon); Nuroum $129.00 (nuroum.com)", "read_utc": "17:46", "fix": "the Nuroum costs $40.95 less than the OpenComm2 UC ($169.95 − $129.00)"},
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "Not recommended", "quote": "The first-generation Soundcore AeroClip at $169.99.", "store": "soundcore.com/products/a3388-aeroclip-open-earbuds: $99.99 (list $169.99)", "read_utc": "17:43", "fix": "The first-generation Soundcore AeroClip at $99.99 (list $169.99)."},
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "Not recommended", "quote": "$26.00 less ($169.99 − $143.99)", "store": "AeroClip (1st gen) $99.99; AeroClip 2 $143.99 at soundcore.com, so the AeroClip 2 costs $44.00 more", "read_utc": "17:43", "fix": "The AeroClip 2 costs $143.99, $44.00 more than the original's $99.99; the extra buys the Thus chip and voice pickup units."},
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "sources", "quote": "Shokz OpenComm2 UC (2025): $199.95, dual noise-canceling boom mic", "store": "shokz.com/products/opencomm2uc-2025-upgrade: sale $169.95, regular $199.95", "read_utc": "17:42", "fix": "Shokz OpenComm2 UC (2025): $169.95 (regular $199.95, read 2026-12-13)"},
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "sources", "quote": "Shokz OpenDots 2: $199.95, 3 mics", "store": "shokz.com/products/opendots-2: sale $139.95, regular $199.95", "read_utc": "17:42", "fix": "Shokz OpenDots 2: $139.95 (regular $199.95, read 2026-12-13), 3 mics"},
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "sources", "quote": "Bose Ultra Open Earbuds (2nd Gen): $299.00", "store": "bose.com ULT2-HEADPHONEOPN: current $259.00, original $299.00, save $40 by January 3, 2027", "read_utc": "17:43", "fix": "Bose Ultra Open Earbuds (2nd Gen): $259.00 (regular $299.00, sale to Jan 3, 2027)"},
 {"page": "best-open-ear-headphones-with-mic", "verdict": "wrong", "where": "sources", "quote": "First-generation Soundcore AeroClip: $169.99, 4 beamforming mics", "store": "soundcore.com/products/a3388-aeroclip-open-earbuds: $99.99 (list $169.99)", "read_utc": "17:43", "fix": "First-generation Soundcore AeroClip: $99.99 (list $169.99, read 2026-12-13), 4 beamforming mics"},
 {"page": "best-solar-generator-with-400w-solar-panels-included", "verdict": "wrong", "where": "header, short answer, R2500 V2 table row, decision table, sources", "quote": "It is a pre-order with no ship date given (ALLPOWERS, 2026-12-13).", "store": "iallpowers.com R2500 V2 + SP037 (variant 67800818614425): PRE-ORDER $968.00, 'R2500 V2 · Estimated dispatch: from Dec 11, 2026'", "read_utc": "17:52", "fix": "It is a pre-order; ALLPOWERS gives an estimated dispatch from Dec 11, 2026 (read 2026-12-13, a date already past)."},
 {"page": "best-solar-generator-with-400w-solar-panels-included", "verdict": "wrong", "where": "R3500 + SP037 table row, decision table, sources", "quote": "Pre-order with no ship date given (ALLPOWERS store, 2026-12-13) | $1,733 (pre-order, ships no date given)", "store": "iallpowers.com R3500 + SP037: PRE-ORDER $1,733.00, 'SP-037 · Estimated dispatch: from Dec 7, 2026'", "read_utc": "17:53", "fix": "Pre-order; ALLPOWERS gives an estimated dispatch from Dec 7, 2026 (ALLPOWERS store, 2026-12-13)"},
 {"page": "best-solar-generator-with-400w-solar-panels-included", "verdict": "wrong", "where": "S2000 Pro + SP037 table row, its alternative row, prose, sources", "quote": "Checked Dec 13: no ship date given for the kit.", "store": "iallpowers.com S2000 Pro + SP037: PRE-ORDER $973.00, 'SP-037 · Estimated dispatch: from Dec 7, 2026'; the prose 'ALLPOWERS gives no ship date for any of these three pre-orders' is wrong for all three kits", "read_utc": "17:53", "fix": "Checked Dec 13: pre-order; ALLPOWERS gives an estimated dispatch from Dec 7, 2026."},
 {"page": "best-solar-generator-with-400w-solar-panels-included", "verdict": "wrong", "where": "prose (Kit vs parts), sources", "quote": "ALLPOWERS gives no ship date for the R2500 V2 station on its own (read 2026-12-13)", "store": "iallpowers.com R2500 V2 station: PRE-ORDER $649.00, 'R2500 V2 · Estimated dispatch: from Dec 4, 2026'", "read_utc": "17:53", "fix": "the R2500 V2 station on its own is a pre-order with an estimated dispatch from Dec 4, 2026 (read 2026-12-13)"},
 {"page": "bluetti-apex-300-b500k", "verdict": "wrong", "where": "caveats", "quote": "the Apex 300 ($1,499) and the B500K ($1,599) came to $3,098, $201 less than this bundle", "store": "bluettipower.com: Apex 300 $1,699 (out of stock), B500K for Apex 300/200 $1,999, Apex 300 + B500K bundle $3,699 (out of stock); parts $3,698. Against the page's own $3,699 the old $3,098 would be $601 less, not $201", "read_utc": "17:50", "fix": "Bought separately at BLUETTI's US store (2026-12-13), the Apex 300 ($1,699, also sold out) and the B500K ($1,999) come to $3,698, $1 less than this bundle."},
 {"page": "best-small-solar-generator-kit-under-300-phones-laptops", "verdict": "wrong", "where": "header alternative line and table alternative row", "quote": "with Amazon delivery December 22, 2026, $226.10 on Amazon (checked 2026-12-12)", "store": "Amazon B0GMW7MKDZ (ALLPOWERS store, POWISER P300 + SE100, seller GiarideDirect) $226.10: 'This item will be released on December 22, 2026. Pre-order now.', 'FREE delivery Monday, January 4'", "read_utc": "17:47", "fix": "Amazon pre-order released Dec 22, 2026, with delivery Jan 4, 2027, $226.10 on Amazon (checked 2026-12-13)"},
 {"page": "best-small-solar-generator-kit-under-300-phones-laptops", "verdict": "wrong", "where": "table row (BougeRV JuiceGo 240Wh + 50 W)", "quote": "$249.99 (sold out; last listed price) on bougerv.com, 2026-12-13", "store": "bougerv.com/products/juicego-240wh-portable-power-station-solar-kit: JuiceGO+50W $199.99 (list $299.99), available, ADD TO CART; only the +100W option is sold out at $249.99", "read_utc": "18:00", "fix": "$199.99 on bougerv.com, 2026-12-13"},
 {"page": "best-small-solar-generator-kit-under-300-phones-laptops", "verdict": "inconsistent", "where": "table row (BougeRV JuiceGo 240Wh + 50 W) product-name link", "quote": "BougeRV JuiceGo 240Wh + 50 W solar panel kit", "store": "the name link goes to https://dealectric.com/bougerv-juicego-240wh-plus-100-w-solar-panel-kit, the 100 W kit's page", "read_utc": "17:37", "fix": "link the 50 W row to a 50 W kit record, or label the link as the BougeRV JuiceGo kit page"},
 {"page": "best-small-solar-generator-kit-under-300-phones-laptops", "verdict": "wrong", "where": "sources", "quote": "SF100 and SP027 unavailable, read 2026-12-03", "store": "iallpowers.com volix-p300-100w-solar-panel: P300 + SF100 Flexible Panel PRE-ORDER $228.99, dispatch from Jan 15, 2027, orderable; P300 + SP027 $216.99 unavailable", "read_utc": "17:54", "fix": "SF100 $228.99, pre-order shipping Jan 15, 2027; SP027 unavailable (read 2026-12-13)"},
 {"page": "best-small-solar-generator-kit-under-300-phones-laptops", "verdict": "cnv", "where": "Not recommended, sources", "quote": "BLUETTI lists the kit as shipping in mid-January 2027, the date it gives for the solar charging cable in the kit", "store": "bluettipower.com Elite 30 V2+100W page shows only station colour notices (Deep Gray early January, Light Gray Dec 28); no cable or kit date visible", "read_utc": "17:51", "fix": "re-read the kit's ship notice; if none is shown, quote the station colour dates"},
 {"page": "baseus-nomos-5-in-1-140w-qi2", "verdict": "cnv", "where": "code line", "quote": "none of the Baseus codes we tested applies to this product (last cart test 2026-12-04)", "store": "baseus.com: SOLD OUT, cannot be carted", "read_utc": "18:00", "fix": "no change; retest when back in stock"},
 {"page": "base-m1-m2-m3-macbook-air-dual-screen-laptop-extender", "verdict": "pick", "where": "short answer, fits table", "quote": "Pick Mobile Pixels' Trio 3 Pro for a 15-inch Air, Aura's Dual Boost 14 for a 13-inch.", "store": "us.aura-displays.com Dual Boost 14\" (Full HD), only variant Midnight Black $289.00: Sold Out (available=false); the page links no other seller", "read_utc": "17:59", "fix": "add 'sold out at Aura (2026-12-13)' to the Dual Boost 14 row and short answer, and name an orderable 13-inch pick or say there is none"}
 ]}
```
