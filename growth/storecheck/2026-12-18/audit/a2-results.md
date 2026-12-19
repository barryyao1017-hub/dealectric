# Blind audit a2, live pages read 2026-12-19 18:54-19:39 UTC

Auditor a2. Pages fetched from dealectric.com with curl at 18:54 UTC. Store reads in the agent Chrome (background tabs, US exit, United States / USD on every store). curl to the stores was not usable: every Shopify store answered 429 to this Mac's direct connection. /go/ links were asked for their redirect only, as the link-check bot; none was followed. Amazon listings were opened without the tag. Codes were tested in checkout with nothing entered; no order placed.

Counting: one row per claim per place it appears on the page, and each distinct link once per page. Specs, review quotes, warranty and return terms were not checked.


## best-smartwatch-without-phone

https://dealectric.com/best-smartwatch-without-phone : 23 checked, 20 correct, 3 wrong, 0 internally inconsistent, 0 could not verify, no pick problem.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | Pick: Apple Watch SE 3 GPS + Cellular, 40 mm, $229.99 on Amazon (checked 2026-12-17) | header | $229.99, shipper/seller Amazon.com, Add to cart / Buy Now (B0HJB73N19, 19:03) | correct |
| 2 | "in stock at $229.99 on Amazon (checked 2026-12-16)" | short answer | $229.99, orderable from Amazon.com | correct |
| 3 | Apple Watch SE 3 row: $229.99 on Amazon (checked 2026-12-17) | table row | $229.99 | correct |
| 4 | Galaxy Watch8 40 mm LTE row: $279.99 on Amazon (checked 2026-12-17) | table row | B0F7PX6RSB (Graphite): featured offer Used - Very Good $218.44 (Evergreen Renew Tech LLC); not sold new by Amazon itself; new from $338.00 (Lake Shore Sells). $279.99 is the Silver sibling B0F7QB2WM7 | wrong |
| 5 | TickTalk 6 row: $144.99 on Amazon (checked 2026-12-17) | table row | $144.99, In Stock, sold by MyTickTalk, ships from Amazon | correct |
| 6 | Pixel Watch 4 41 mm LTE row: $392.49 on Amazon (checked 2026-12-17) | table row | $393.83 at 19:03 (Forged Standard), $393.79 at 19:37 (Northwind Studio); third-party sellers, ships from Amazon | wrong |
| 7 | Amazfit Active Max row: $139.99 on us.amazfit.com, 2026-12-18 | table row | $139.99 (compare-at $169.99), in stock | correct |
| 8 | TickTalk plans start at $9.99 a month: 9.99 x 24 = $239.76 | prose | myticktalk.com FAQ: "U.S. plans start at $9.99/month"; arithmetic right | correct |
| 9 | Use table: Apple Watch SE 3 "in stock at $229.99 on Amazon (checked 2026-12-16)" | use table | $229.99, orderable | correct |
| 10 | Use table: Pixel Watch 4 "$392.49 on Amazon (checked 2026-12-18)" | use table | $393.79-$393.83 | wrong |
| 11 | Use table: Amazfit Active Max, $139.99 at Amazfit (read 2026-12-16) | use table | $139.99 | correct |
| 12 | Sources: Amazfit Active Max: $139.99 (read 2026-12-16) | sources | $139.99 | correct |
| 13 | Sources: TickTalk Wireless plan from $9.99/month | sources | $9.99/month (Essential) | correct |
| 14 | Link amazon.com/dp/B0HJB73N19 (Apple Watch SE 3) | header, table, use table | lands on "Apple Watch SE 3 GPS + Cellular 40mm Smartwatch", Starlight, same ASIN | correct |
| 15 | Link amazon.com/dp/B0F7PX6RSB (Galaxy Watch8 40 mm LTE) | table, use table | lands on "Samsung Galaxy Watch 8 40mm LTE ... Graphite", same ASIN; orderable (used, or new from third parties). Price claim judged separately | correct |
| 16 | Link amazon.com/dp/B0HCH3VMR4 (TickTalk 6) | table, use table | lands on "TickTalk6 Kids SmartWatch", same ASIN | correct |
| 17 | Link amazon.com/dp/B0FJWRJLXX (Pixel Watch 4 41 mm LTE) | table, use table | lands on "Google Pixel Watch 4 (41mm) ... Obsidian Active Band - LTE", same ASIN | correct |
| 18 | Link /go/amazfit-active-max | table, use table | 302 -> CJ link -> us.amazfit.com/products/active-max = offers.json merchant_url; right product | correct |
| 19 | Name link /apple-watch-se-3-gps-cellular-40mm | table | 200, "Apple Watch SE 3 GPS + Cellular, 40 mm" | correct |
| 20 | Name link /samsung-galaxy-watch-8-40mm-lte | table | 200, "Samsung Galaxy Watch 8, 40 mm, LTE" | correct |
| 21 | Name link /ticktalk-6-kids-smartwatch | table | 200, "TickTalk 6 Kids GPS Smartwatch..." | correct |
| 22 | Name link /google-pixel-watch-4-41mm-lte | table | 200, "Google Pixel Watch 4, 41 mm, LTE" | correct |
| 23 | Name link /amazfit-active-max | table | 200, "Amazfit Active Max, 48.5 mm" | correct |

### Findings

1. **wrong**, table row (Samsung Galaxy Watch8, 40 mm, LTE), Price cell
   - Page text: "$279.99 on Amazon (checked 2026-12-17)"
   - Store now: https://www.amazon.com/dp/B0F7PX6RSB lands on "Samsung Galaxy Watch 8 40mm LTE Smartwatch ... Graphite [US Version, Amazon Exclusive 2Yr Warranty]". Featured offer: Used - Very Good $218.44, sold by Evergreen Renew Tech LLC. Not sold new by Amazon itself; new from $338.00 (Lake Shore Sells, ships from Amazon). $279.99 new from Amazon.com is the Silver sibling, https://www.amazon.com/dp/B0F7QB2WM7 ("Available to ship in 1-2 days", delivery January 2-5).
   - Read: 19:04 UTC
   - Corrected wording: Either link the Silver listing and say "$279.99 on Amazon in Silver (checked 2026-12-19; ships in 1-2 days)", or keep the Graphite link and say "Graphite: not sold by Amazon itself; new from $338.00 (Lake Shore Sells), checked 2026-12-19".

2. **wrong**, table row (Google Pixel Watch 4, 41 mm, LTE), Price cell
   - Page text: "$392.49 on Amazon (checked 2026-12-17)"
   - Store now: https://www.amazon.com/dp/B0FJWRJLXX "Google Pixel Watch 4 (41mm) - Smartwatch - Obsidian Active Band - LTE": $393.83 at 19:03 (sold by Forged Standard), $393.79 at 19:37 (sold by Northwind Studio); ships from Amazon. Third-party sellers are repricing by cents.
   - Read: 19:37 UTC
   - Corrected wording: $393.79 on Amazon (checked 2026-12-19)

3. **wrong**, use table, row "Adult leaving an Android phone at home"
   - Page text: "Google Pixel Watch 4, 41 mm, LTE on the phone's carrier, $392.49 on Amazon (checked 2026-12-18)"
   - Store now: Same listing: $393.79 (Northwind Studio, ships from Amazon), In Stock. https://www.amazon.com/dp/B0FJWRJLXX
   - Read: 19:37 UTC
   - Corrected wording: Google Pixel Watch 4, 41 mm, LTE on the phone's carrier, $393.79 on Amazon (checked 2026-12-19)


## silent-hall-effect-keyboard

https://dealectric.com/silent-hall-effect-keyboard : 47 checked, 41 correct, 4 wrong, 1 internally inconsistent, 1 could not verify, no pick problem.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | Pick: TK75HE V2 (Phoenix V3 silent): $84.99 on gamakay.com, $76.50 with code GK10 (tested 2026-12-19) | header | $84.99 (compare-at $109.99); checkout with GK10: "GK10 (-$8.49)", total $76.50 (ANSI / White / Phoenix V3, 18:56) | correct |
| 2 | TK75HE V2, NS75 and TK75 TMR in stock on gamakay.com (2026-11-29) | short answer | all three available with Phoenix V3 (ANSI) today | correct |
| 3 | Phoenix V3 switches on their own from $13.99 | short answer | Phoenix V3 Switch $13.99 (compare-at $19.99), available | correct |
| 4 | TK75HE V2 row: $84.99 on gamakay.com, 2026-12-18 | table row | $84.99 | correct |
| 5 | TK75HE V2 row: $76.50 through this link, code GK10 | table row | $76.50 in checkout | correct |
| 6 | TK75HE V2 row: Phoenix V3 "same price as the Mercury V3 version" | table row | both $84.99 on every layout/colour | correct |
| 7 | NS75 row: $69.99 on gamakay.com, 2026-12-18 | table row | $69.99 (compare-at $99.99), Phoenix variant available | correct |
| 8 | NS75 row: $63 through this link, code GK10 | table row | 10% with the rounding the store used on the TK75HE V2 (8.499 -> $8.49): $6.99 off = $63.00; code tested once, on the TK75HE V2 | correct |
| 9 | TK75 TMR row: $99.99 on gamakay.com, 2026-12-18 | table row | $99.99 (compare-at $159.99), available | correct |
| 10 | TK75 TMR row: $90 through this link, code GK10 | table row | $9.99 off = $90.00 by the same rounding | correct |
| 11 | Wooting 80HE row: "$249.99 at Wooting, in stock, ships Dec 29, 2026 (read 2026-12-13)" | table row | Configurator: $249.99; only ANSI / Zinc Alloy / White offered, labelled "Back-order": "1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available." | wrong |
| 12 | NuPhy Air75 HE row: $103.96 on Amazon (checked 2026-12-18) | table row | $103.96, In Stock, sold by NuPhy, ships from Amazon (B0DP42TFQL, 19:02) | correct |
| 13 | Epomaker HE68 Lite row: $42.49 at Epomaker (read 2026-12-18) | table row | $42.49 (compare-at $49.99), ANSI / Black available | correct |
| 14 | Phoenix V3 vs Mercury V3 price difference $0 (2026-11-21) | prose | both $84.99 | correct |
| 15 | "on 2026-12-04 the store still sells the TK75HE V2 at $84.99 (list $109.99), with no end date shown"; in stock | prose | $84.99, compare-at $109.99, no end date on the page, in stock | correct |
| 16 | Price gaps: 84.99 - 69.99 = $15.00; 99.99 - 84.99 = $15.00 | prose | prices hold; arithmetic right | correct |
| 17 | "Wooting 80HE ($249.99 at Wooting, in stock, ships Dec 29, 2026, read 2026-12-13): 249.99 - 84.99 = $165.00 more" | prose | price and arithmetic right; store says back-order, expected at warehouse 29 Dec 2026 | wrong |
| 18 | Epomaker HE68 Lite $42.49 at Epomaker, $42.50 less than the TK75HE V2 | prose | $42.49; 84.99 - 42.49 = 42.50 | correct |
| 19 | "The earlier quote was $49.99 on Amazon (checked 2026-12-17)" | prose | Amazon B0F7R7QMZH "EPOMAKER HE68 Lite": $49.99, In Stock, sold by EPOMAKER (19:37) | correct |
| 20 | GK10 passed on all three: $76.50 / $63.00 / $90.00; gaps $13.50 and $13.50 | prose | $76.50 confirmed in checkout; the others follow by the same 10%; arithmetic right | correct |
| 21 | Phoenix V3 switches from $13.99: 13.99 / 45 = $0.31; two packs $27.98 | prose | $13.99; arithmetic right (45 per pack is HLPlanet's count, not checked) | correct |
| 22 | Use table: TK75HE V2 $84.99 / $76.50 with GK10; in stock | use table | as above | correct |
| 23 | Use table: NS75 $69.99 / $63 with GK10, "$15 less"; in stock | use table | as above | correct |
| 24 | Use table: TK75 TMR $99.99 / $90 with GK10; in stock | use table | as above | correct |
| 25 | Use table: Wooting 80HE "in stock at Wooting for $249.99, ships Dec 29, 2026 (read 2026-12-13)" | use table | back-order, expected at warehouse 29 Dec 2026 | wrong |
| 26 | Superlative: Epomaker HE68 Lite "Lowest price" / "the lowest-priced board here" | use table, not recommended | $42.49 is the lowest of the six rows; no cheaper Hall effect board named on the page | correct |
| 27 | Gamakay "Hall Effect v1" switches from $3.99 | not recommended | 10 Pcs $3.99; Phoenix available, Mercury sold out | correct |
| 28 | Sources: TK75HE V2 $84.99 (list $109.99), in stock, both versions same price | sources | holds | correct |
| 29 | Sources: NS75 $69.99 (list $99.99), in stock | sources | holds | correct |
| 30 | Sources: TK75 TMR $99.99 (list $159.99), in stock | sources | holds | correct |
| 31 | Sources: Hall Effect V3 switches from $13.99 | sources | holds | correct |
| 32 | Sources: "Wooting 80HE store listing: $249.99, in stock, ships Dec 29, 2026 (read 2026-12-13)" | sources | back-order, expected at warehouse 29 Dec 2026 | wrong |
| 33 | Sources: Epomaker $42.49 (read 2026-12-18); earlier $49.99 on Amazon | sources | holds | correct |
| 34 | Sources: NuPhy $103.96 on Amazon (checked 2026-12-16) | sources | $103.96 | correct |
| 35 | Sources: NuPhy "$110.46 at NuPhy after the cart applies Holiday Sale 2026 - Auto Discount 15% OFF" | sources | nuphy.com shows $129.95 with "SAVE $19 - Holiday Sale - Discount automatically applied" (15% of 129.95 = $19.49 -> $110.46), but the headless store would not put the item in a cart from a background tab, so the cart total was not read to the cent | could not verify |
| 36 | Sources: NuPhy $129.95 store price (read 2026-12-12) | sources | $129.95, InStock | correct |
| 37 | Sources: Gamakay Hall Effect v1 switches from $3.99 | sources | holds | correct |
| 38 | Link /go/gamakay-tk75he-v2 | header, table, use table | 302 -> Awin -> gamakay.com TK75HE V2 page = merchant_url. Opens on ISO DE / White / Phoenix V3 (same price); a US buyer has to pick ANSI | correct |
| 39 | Link /go/gamakay-ns75 | table, use table | 302 -> Awin -> NS75 page = merchant_url (opens on Outemu White Jade; the row says to choose Phoenix V3) | correct |
| 40 | Link /go/gamakay-tk75-tmr | table, use table | 302 -> Awin -> TK75 TMR page = merchant_url | correct |
| 41 | Link wooting.io/wooting-80he (name link and "Wooting's page") | table | Wooting 80HE product page, $249.99; banner "The Wooting 80HE has a successor! See the Wooting 80HE+" | correct |
| 42 | Name link nuphy.com/products/nuphy-air75-he-... on a row that quotes the Amazon price | table | right product on NuPhy's store ($129.95, 15% taken off automatically), while the row's only price is "$103.96 on Amazon" | internally inconsistent |
| 43 | Link amazon.com/dp/B0DP42TFQL (NuPhy Air75 HE) | table | lands on "nuphy Air75 HE ... (Magnetic Jade Switch)", same ASIN | correct |
| 44 | Link epomaker.com/products/epomaker-he68-lite?variant=48624030023988 | table | HE68 Lite, ANSI / Black / Clear Mag, $42.49 | correct |
| 45 | Name link /gamakay-tk75he-v2 | table | 200, right product | correct |
| 46 | Name link /gamakay-ns75 | table | 200, right product | correct |
| 47 | Name link /gamakay-tk75-tmr | table | 200, right product | correct |

### Findings

1. **wrong**, table row (Wooting 80HE), Price cell
   - Page text: "$249.99 at Wooting, in stock, ships Dec 29, 2026 (read 2026-12-13)"
   - Store now: https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled "Back-order": "1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available." (Batch NA-white-1.) The product page also carries "The Wooting 80HE has a successor! See the Wooting 80HE+".
   - Read: 18:58 UTC
   - Corrected wording: $249.99 at Wooting, on back-order: expected at Wooting's warehouse Dec 29, 2026 and ships after that (read 2026-12-19)

2. **wrong**, prose, "Price gaps to the TK75HE V2"
   - Page text: "Wooting 80HE ($249.99 at Wooting, in stock, ships Dec 29, 2026, read 2026-12-13)"
   - Store now: https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled "Back-order": "1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available." (Batch NA-white-1.) The product page also carries "The Wooting 80HE has a successor! See the Wooting 80HE+".
   - Read: 18:58 UTC
   - Corrected wording: Wooting 80HE ($249.99 at Wooting, on back-order, expected at the warehouse Dec 29, 2026, read 2026-12-19)

3. **wrong**, use table, row "Full 4.0 mm travel and Wooting's software, wired"
   - Page text: "in stock at Wooting for $249.99, ships Dec 29, 2026 (read 2026-12-13)"
   - Store now: https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled "Back-order": "1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available." (Batch NA-white-1.) The product page also carries "The Wooting 80HE has a successor! See the Wooting 80HE+".
   - Read: 18:58 UTC
   - Corrected wording: on back-order at Wooting for $249.99, expected at the warehouse Dec 29, 2026 (read 2026-12-19)

4. **wrong**, sources
   - Page text: "Wooting 80HE store listing: $249.99, in stock, ships Dec 29, 2026 (read 2026-12-13)"
   - Store now: https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled "Back-order": "1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available." (Batch NA-white-1.) The product page also carries "The Wooting 80HE has a successor! See the Wooting 80HE+".
   - Read: 18:58 UTC
   - Corrected wording: Wooting 80HE store listing: $249.99, back-order, expected at warehouse 29 Dec 2026 (read 2026-12-19)

5. **internally inconsistent**, table row (NuPhy Air75 HE): name link
   - Page text: "NuPhy Air75 HE"
   - Store now: The name link goes to https://nuphy.com/products/nuphy-air75-he-magnetic-switch-gaming-keyboard (right product; $129.95 with "Holiday Sale - Discount automatically applied, SAVE $19"), while the row's only price is "$103.96 on Amazon" and its Buy link is Amazon (B0DP42TFQL, $103.96, sold by NuPhy).
   - Read: 19:02 UTC
   - Corrected wording: Point the name link at the Amazon listing the price comes from, or keep it and add NuPhy's own price to the cell ("$103.96 on Amazon; $129.95 at NuPhy before its automatic 15% holiday discount").

6. **could not verify**, sources (NuPhy Air75 HE line)
   - Page text: "$110.46 at NuPhy after the cart applies "Holiday Sale 2026 - Auto Discount 15% OFF" (read 2026-12-18)"
   - Store now: nuphy.com shows $129.95 and "SAVE $19 - Holiday Sale - Discount automatically applied. Ends in 15 Days". 15% of 129.95 gives $110.46, but the cart total could not be read: the store is headless, its cart permalink and /cart/add.js return 404, and Add to Cart did nothing from a background tab.
   - Read: 19:01 UTC
   - Corrected wording: No change proposed; re-read the cart total when the store can be driven.


## natures-generator-l6000-power-pod-4x440w

https://dealectric.com/natures-generator-l6000-power-pod-4x440w : 8 checked, 5 correct, 1 wrong, 1 internally inconsistent, 1 could not verify, no pick problem.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | "in stock at Nature's Generator's US store for $6,199.99 on 2026-12-13" | summary | variant "L6000 + Power Pod + 4x 440W Rigid Bifacial Panel": $6,199.99 (compare-at $6,939.94), available (19:06) | correct |
| 2 | "$5,890.00 through our link with code DEALECTRIC5, which took $309.99 off" | summary | checkout: "DEALECTRIC5 (-$309.99)", $6,199.99 -> $5,890.00 | correct |
| 3 | "Saving on this product: $309.99. Store price $6,199.99, verified 2026-12-18; $5,890 after the code" | code block | same | correct |
| 4 | Code terms: 5% off ...; "Expires 2027-12-31"; exclusive to Dealectric | code block | 5% confirmed on this product; the store shows no expiry date or issue terms for the code | could not verify |
| 5 | "took $309.99 off this product at $6,249.98, its price that day; $309.99 is the same terms worked out on the current $6,199.99" | code block | 5% of $6,249.98 is $312.50, not $309.99; $309.99 is 5% of $6,199.99, the price the page itself gives for 12-13 and 12-18 and the store shows today | internally inconsistent |
| 6 | "Checked 2026-12-18 ...: ships now (no pre-order label or ship date on the page)" | caveats | no pre-order label, ship date or back-order note anywhere in the page text; Add to cart live | correct |
| 7 | "Nature's Generator: Holiday Deals, no end date given: Save Up to 25% (on now)" | store sales line | linked page: "Holiday Sale - December 8-22, 2026", up to 25% off | wrong |
| 8 | Link /go/natures-generator-l6000-power-pod-4x440w | buy line and button | 302 -> Awin -> naturesgenerator.com/products/lithium-6000-solar-generator?variant=44251158970403 = merchant_url; the variant is this kit | correct |

### Findings

1. **internally inconsistent**, code block, "Tested daily in Nature's Generator's cart" sentence
   - Page text: "took $309.99 off this product at $6,249.98, its price that day; $309.99 is the same terms worked out on the current $6,199.99"
   - Store now: https://www.naturesgenerator.com/products/lithium-6000-solar-generator?variant=44251158970403 is $6,199.99; checkout shows "DEALECTRIC5 (-$309.99)", $5,890.00. 5% of $6,249.98 would be $312.50, so $309.99 cannot have come off a $6,249.98 product, and the page itself gives $6,199.99 for 12-13 and 12-18. The $49.99 gap may be the free protective cover the store says it adds at checkout (not confirmed: the cart link carried one line only).
   - Read: 19:06 UTC
   - Corrected wording: Tested daily in Nature's Generator's cart; last passed 2026-12-19: the store accepted the code and took $309.99 off this product at $6,199.99.

2. **wrong**, store sales line under the code block
   - Page text: "Holiday Deals, no end date given: Save Up to 25% (on now)"
   - Store now: https://naturesgenerator.com/pages/power-through-the-holidays-sale: "Holiday Sale - December 8-22, 2026", "Up to 25% Off on select Nature's Generator systems"; the sale countdown on the site reads 00:00:00:00.
   - Read: 19:07 UTC
   - Corrected wording: Holiday Sale, December 8-22, 2026: Save Up to 25% (on now)

3. **could not verify**, code block
   - Page text: "Expires 2027-12-31. Exclusive to Dealectric: Nature's Generator issued it to Dealectric only."
   - Store now: The store's checkout accepts the code and shows the amount only; it gives no expiry date and nothing on who the code was issued to.
   - Read: 19:06 UTC
   - Corrected wording: No change proposed.


## creality-otter-lite-k2-plus-combo

https://dealectric.com/creality-otter-lite-k2-plus-combo : 10 checked, 9 correct, 1 wrong, 0 internally inconsistent, 0 could not verify, no pick problem.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | "At Creality's own prices on 2026-12-04 the two cost $100 less bought separately" | summary | today: Otter Lite $607.00 + K2 Plus (Without CFS) $899.00 = $1,506 vs combo $1,606 | correct |
| 2 | "the listing's K1 Max option is the one that saves money" | summary | K1 Max combo $1,054.20 vs $607 + $649 = $1,256; K1C 2025 combo $1,228 vs $607 + $499; K2 Plus Combo $1,806 vs $607 + $1,099 | correct |
| 3 | Code CREAFF5-US: $80.30 off; store price $1,606 (list $2,208); $1,525.70 after | code block | $1,606.00 / $2,208.00; checkout: "Order discount CREAFF5-US - $80.30" on this variant (19:13) | correct |
| 4 | Other options: K1 Max ($1,054.20), K1C 2025 ($1,228), K2 Plus Combo with CFS ($1,806), or Otter Lite Basic | spec row | listing variants priced $1,054.20, $1,228.00 and $1,806.00 (Otter Lite), plus four Otter Lite Basic variants | correct |
| 5 | "$607 (Otter Lite) + $899 (K2 Plus without CFS) = $1,506 on 2026-12-04, $100 less than this combo" | spec row | $607.00 and $899.00 today | correct |
| 6 | "$100 more than buying the Otter Lite ($607) and the K2 Plus ($899) separately" | caveats | holds | correct |
| 7 | "The store's 'Save $602' label is measured from list prices" | caveats | label "Save $602.00" = $2,208 - $1,606 | correct |
| 8 | "The store page opens on this K2 Plus option" | caveats | opens on Otter Lite + K2 Plus (Without CFS) | correct |
| 9 | "Creality: Christmas Sale, no end date given: Don't Miss Our Biggest Christmas Deals! (on now)" linked to crealityfalcon.com/pages/christmas-sale | store sales line | the link is CrealityFalcon's store (laser engravers), not store.creality.com where this combo is sold; that page says "Our Christmas Sale runs from December 1 to December 31, 2026" | wrong |
| 10 | Link /go/creality-otter-lite-k2-plus-combo | buy line and button | 302 -> CJ -> store.creality.com/products/otter-lite-3d-scanners-all-in-one-combo?variant=51915688477037 = merchant_url; right combo | correct |

### Findings

1. **wrong**, store sales line under the code block
   - Page text: "Creality: Christmas Sale, no end date given: Don't Miss Our Biggest Christmas Deals! (on now)"
   - Store now: The line links https://www.crealityfalcon.com/pages/christmas-sale, which is CrealityFalcon's store ("Christmas Sale - CrealityFalcon | US", laser engravers), not store.creality.com where this combo is sold. That page also gives dates: "Our Christmas Sale runs from December 1 to December 31, 2026". Creality's own store has https://store.creality.com/pages/christmas-sale ("Christmas 3D Printer Deals 2026 | Creality US").
   - Read: 19:14 UTC
   - Corrected wording: Creality: Christmas Sale (on now) linked to https://store.creality.com/pages/christmas-sale; drop the CrealityFalcon line from Creality printer and scanner pages.


## revopoint-metroy-ultra-standard

https://dealectric.com/revopoint-metroy-ultra-standard : 5 checked, 4 correct, 0 wrong, 0 internally inconsistent, 1 could not verify, no pick problem.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | Code SAS07: $30 off; store price $1,500, verified 2026-12-18; $1,470 after | code block | MetroY Ultra Standard Edition $1,500.00 (compare-at $1,899), In Stock; checkout: "SAS07 (-$30.00)", $1,470.00 (19:15) | correct |
| 2 | "last passed 2026-12-19: the store accepted the code and took $30 off this product at $1,500" | code block | same today | correct |
| 3 | Code terms: extra 2% on top of the Christmas sale (sale December 15-28, 2026); "Expires 2026-12-28" | code block | 2% confirmed; Revopoint's sale page (pages/best-sales) shows no start or end date | could not verify |
| 4 | Superlative: "tightest published volumetric formula under $2,000 and the largest scan volume of the Revopoint Metro scanners" | summary | no counterexample in offers.json (MetroY and MetroX Pro 0.02 + 0.04 mm/m; MetroX 1 m cube) | correct |
| 5 | Link /go/revopoint-metroy-ultra-standard | buy line and button | 302 -> Awin -> revopoint3d.com/products/metroy-ultra-metrology-solution = merchant_url; opens on the Standard Edition | correct |

### Findings

1. **could not verify**, code block
   - Page text: "Extra 2% off on top of Revopoint's Christmas sale prices (sale December 15-28, 2026). Expires 2026-12-28."
   - Store now: The 2% is confirmed (SAS07 took $30.00 off $1,500.00). https://www.revopoint3d.com/pages/best-sales ("Scan the Magic of Christmas - Up to 35% OFF") shows no start or end date, so the sale window and the expiry could not be read at the store.
   - Read: 19:16 UTC
   - Corrected wording: No change proposed.


## steelseries-discount-codes

https://dealectric.com/steelseries-discount-codes : 20 checked, 16 correct, 4 wrong, 0 internally inconsistent, 0 could not verify, no pick problem.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | Arctis Nova 5X: $119.99 | table row | $119.99 ("20% Off", MSRP $149.99), In Stock | correct |
| 2 | Arctis Nova 5X: "no code applies", after code $119.99 | table row | the store's banner code GIFT20 is accepted but the cart total stays $119.99 | correct |
| 3 | Arctis Nova 5X: "verified store price ... is $119.99" | prose | $119.99 | correct |
| 4 | Link /go/steelseries-arctis-nova-5x | table, prose | 302 -> CJ -> steelseries.com/gaming-headsets/arctis-nova-5?color=black&primaryPlatform=xbox = merchant_url; Arctis Nova 5X Wireless, black | correct |
| 5 | Arctis Nova Pro Omni: $399.99 | table row | $399.99, In Stock | correct |
| 6 | Arctis Nova Pro Omni: "no code applies", after code $399.99 | table row | SteelSeries prints "Save 20% Off Sitewide / Code GIFT20" on every page (campaign ends 2026-12-20 06:00 UTC); in the cart GIFT20 took $80.00 off: $319.99 | wrong |
| 7 | Arctis Nova Pro Omni: "verified store price ... is $399.99" | prose | $399.99 | correct |
| 8 | Link /go/steelseries-arctis-nova-pro-omni | table, prose | 302 -> CJ -> steelseries.com/gaming-headsets/arctis-nova-pro-omni = merchant_url; right product | correct |
| 9 | Arctis Nova Pro Wireless PC & PlayStation: $254.99 | table row | $299.99 (white, wireless, PC/PS), In Stock; the page's own price data: $254.99 from 12-09 to 12-15, $299.99 since 12-16 | wrong |
| 10 | Arctis Nova Pro Wireless PC & PlayStation: "no code applies", after code $254.99 | table row | store $299.99; with GIFT20 the cart shows -$60.00 = $239.99 (until 2026-12-20 06:00 UTC) | wrong |
| 11 | "the verified store price of the SteelSeries Arctis Nova Pro Wireless Gaming Headset for PC & PlayStation is $254.99" | prose | $299.99 | wrong |
| 12 | Link /go/steelseries-arctis-nova-pro-wireless-pc-ps | table, prose | 302 -> CJ -> steelseries.com/gaming-headsets/arctis-nova-pro?connectivityType=wireless&color=white&primaryPlatform=pc%2Fps = merchant_url; right product and configuration | correct |
| 13 | Apex Pro Gen 3 Full Size Wired: $161.99 | table row | $161.99 ("38% Off", MSRP $259.99), In Stock | correct |
| 14 | Apex Pro Gen 3: "no code applies", after code $161.99 | table row | GIFT20 replaces the 38% sale with 20% off MSRP ($207.99), so no code lowers $161.99 | correct |
| 15 | Apex Pro Gen 3: "verified store price ... is $161.99" | prose | $161.99 | correct |
| 16 | Link /go/steelseries-apex-pro-gen-3-full-size-wired | table, prose | 302 -> CJ -> steelseries.com/gaming-keyboards/apex-pro-gen-3?keyboardSize=fullSize&connectivityType=wired&keyboardLanguage=english&color=black = merchant_url; right configuration | correct |
| 17 | Name link /steelseries-arctis-nova-5x | table | 200, right product | correct |
| 18 | Name link /steelseries-arctis-nova-pro-omni | table | 200, right product | correct |
| 19 | Name link /steelseries-arctis-nova-pro-wireless-pc-ps | table | 200, right product | correct |
| 20 | Name link /steelseries-apex-pro-gen-3-full-size-wired | table | 200, right product | correct |

### Findings

1. **wrong**, table row (Arctis Nova Pro Omni), Code / After code cells
   - Page text: "no code applies"
   - Store now: SteelSeries prints "Save 20% Off Sitewide | Code GIFT20 | Terms Apply" on every page; "Campaign ends on 2026-12-20T06:00:00.000Z". In the cart GIFT20 was accepted on the Omni: "Discount - $80.00, Estimated Total $319.99 ... Success! Coupon has been applied to applicable items: Arctis Nova Pro Omni". https://steelseries.com/gaming-headsets/arctis-nova-pro-omni
   - Read: 19:33 UTC
   - Corrected wording: Until 2026-12-20 06:00 UTC: code GIFT20 (printed on SteelSeries's own site), saves $80.00, $319.99 after code. Once the campaign ends: no code applies, $399.99.

2. **wrong**, table row (Arctis Nova Pro Wireless for PC & PlayStation), Price cell
   - Page text: "$254.99"
   - Store now: https://steelseries.com/gaming-headsets/arctis-nova-pro?connectivityType=wireless&color=white&primaryPlatform=pc%2Fps shows $299.99 (MSRP), In Stock, and $299.99 in the cart. The page's own price data lists $254.99 for 2026-12-09 to 12-15 ("US Price Matching 1") and $299.99 from 2026-12-16, current.
   - Read: 19:34 UTC
   - Corrected wording: $299.99

3. **wrong**, table row (Arctis Nova Pro Wireless for PC & PlayStation), Code / After code cells
   - Page text: "no code applies"
   - Store now: Store price $299.99; SteelSeries prints "Save 20% Off Sitewide | Code GIFT20 | Terms Apply" on every page; "Campaign ends on 2026-12-20T06:00:00.000Z". With GIFT20 the cart shows "Discount - $60.00, Estimated Total $239.99". The page's after-code figure is $254.99.
   - Read: 19:35 UTC
   - Corrected wording: Until 2026-12-20 06:00 UTC: code GIFT20, saves $60.00, $239.99 after code. Afterwards: no code applies, $299.99.

4. **wrong**, prose, "Product by product"
   - Page text: "the verified store price of the SteelSeries Arctis Nova Pro Wireless Gaming Headset for PC & PlayStation is $254.99"
   - Store now: $299.99 on steelseries.com (white, wireless, PC|PS), since 2026-12-16.
   - Read: 19:34 UTC
   - Corrected wording: the verified store price of the SteelSeries Arctis Nova Pro Wireless Gaming Headset for PC & PlayStation is $299.99


## best-build-plate-for-pla

https://dealectric.com/best-build-plate-for-pla : 29 checked, 28 correct, 1 wrong, 0 internally inconsistent, 0 could not verify, no pick problem.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | Pick: BIQU Panda CryoGrip Pro Frostbite, 257 x 257 mm: $29.99 on biqu.equipment (checked 2026-12-18) | header | Blue / Frostbite / 256mm*256mm: $29.99 (compare-at $42.99), available (19:22) | correct |
| 2 | Frostbite 257 mm row: $29.99 on biqu.equipment, 2026-12-18 | table row | $29.99 | correct |
| 3 | Glacier 257 mm row: $22.99 on biqu.equipment, 2026-12-18 | table row | $22.99 (compare-at $32.99), available | correct |
| 4 | Frostbite 180 mm row: $23.99 on biqu.equipment, 2026-12-18 | table row | $23.99 (compare-at $33.93), available | correct |
| 5 | Prusa Smooth PEI row: $34.99 (maker, 2026-12-13) | table row | $34.99 in the buy box and in the cart, ship to United States / USD, In stock | correct |
| 6 | Prusa Satin row: $46.99 (maker, 2026-12-13) | table row | $46.99 in the buy box, In stock | correct |
| 7 | Prusa Textured row: $39.99 (maker, 2026-12-13) | table row | $39.99 in the buy box, In stock | correct |
| 8 | "BIQU: Christmas Sale, no end date given: 50% OFF + Free Gifts & Mystery Boxes (on now)" | store sales line | linked page: "End on Dec 31, 2026 (UTC+8)"; "The Christmas Sale runs from December 8, 2026 ... to December 31, 2026, at 23:59 (UTC+8)"; headline "Up to 50% Off" | wrong |
| 9 | Prusa sheet prices: Textured $5.00 more, Satin $12.00 more than Smooth | prose | 39.99 - 34.99 and 46.99 - 34.99; prices hold | correct |
| 10 | Glacier $22.99, "down from a $32.99 list price", about $11.50 per side | prose | holds | correct |
| 11 | Frostbite $29.99, about $15.00 per side | prose | holds | correct |
| 12 | Prusa Smooth PEI $34.99, about $17.50 per side | prose | holds | correct |
| 13 | Superlative: "Of the three, the Glacier costs the least per side, and the Frostbite costs $2.50 less per side than the Prusa Smooth PEI sheet" | prose | 11.50 < 15.00 < 17.50; difference $2.50 | correct |
| 14 | Use table: BIQU Frostbite 257 mm, $29.99 (read 2026-12-13) | use table | $29.99 | correct |
| 15 | Use table: BIQU Frostbite 180 mm, $23.99, list price $33.93 | use table | $23.99 / $33.93 | correct |
| 16 | Use table: BIQU Glacier 257 mm, $22.99 (list $32.99) | use table | $22.99 / $32.99 | correct |
| 17 | Sources: Frostbite 257 mm $29.99, Glacier 257 mm $22.99 (list $32.99), Frostbite 180 mm $23.99, list $33.93 | sources | holds | correct |
| 18 | Sources: Prusa Smooth PEI sheet $34.99 | sources | holds | correct |
| 19 | Sources: Prusa Textured sheet $39.99 | sources | holds | correct |
| 20 | Sources: Prusa Satin sheet $46.99 | sources | holds | correct |
| 21 | Link /go/biqu-panda-cryogrip-pro-frostbite-256 | header, table, prose, use table | 302 -> Awin -> biqu.equipment ...cryogrip-pro?variant=41446028902498 = merchant_url; Blue / Frostbite / 256 mm | correct |
| 22 | Link /go/biqu-panda-cryogrip-pro-glacier-256 | table, prose, use table | 302 -> Awin -> variant=41446028935266 = merchant_url; Blue / Glacier / 256 mm | correct |
| 23 | Link /go/biqu-panda-cryogrip-pro-frostbite-a1-mini | table, use table | 302 -> Awin -> variant=41574696157282 = merchant_url; Blue / Frostbite / 180 mm | correct |
| 24 | Link prusa3d.com/product/smooth-pei-print-sheet/ | table | Smooth PEI Print Sheet, US view | correct |
| 25 | Link prusa3d.com/product/satin-powder-coated-print-sheet/ | table | Satin Powder-coated Print Sheet | correct |
| 26 | Link prusa3d.com/product/double-sided-textured-pei-powder-coated-spring-steel-sheet/ | table | Textured Powder-coated Print Sheet | correct |
| 27 | Name link /biqu-panda-cryogrip-pro-frostbite-256 | table | 200, right product | correct |
| 28 | Name link /biqu-panda-cryogrip-pro-glacier-256 | table | 200, right product | correct |
| 29 | Name link /biqu-panda-cryogrip-pro-frostbite-a1-mini | table | 200, right product | correct |

### Findings

1. **wrong**, store sales line under the table
   - Page text: "BIQU: Christmas Sale, no end date given: 50% OFF + Free Gifts & Mystery Boxes (on now)"
   - Store now: https://biqu.equipment/pages/2026-biqu-shining-go-sale: "End on Dec 31, 2026 (UTC+8)"; "The Christmas Sale runs from December 8, 2026, at 00:00 to December 31, 2026, at 23:59 (UTC+8)"; headline "5 Festive Gifts | Unwrap & Win New Gear | Up to 50% Off".
   - Read: 19:22 UTC
   - Corrected wording: BIQU: Christmas Sale, December 8-31, 2026 (UTC+8): Up to 50% Off + Free Gifts & Mystery Boxes (on now)


## Notes outside the counts

- best-smartwatch-without-phone: the Pick line dates the Apple Watch price 2026-12-17 and the short answer dates the same price 2026-12-16; the Pixel Watch price is dated 12-17 in the table and 12-18 in the use table.
- silent-hall-effect-keyboard: the three Gamakay links open on a non-US or non-silent default (TK75HE V2 and TK75 TMR on ISO DE, NS75 on Outemu White Jade), all at the row's price; the store's NS75 listing now offers Phoenix or Outemu White Jade only, no Mercury V3.
- steelseries-discount-codes: GIFT20 ends 2026-12-20 06:00 UTC, so the two code findings expire then; the $254.99 price finding does not. GIFT20 must not be suggested for the Apex Pro Gen 3 (it replaces the 38% sale: $207.99 instead of $161.99) and changes nothing on the Nova 5X.
- steelseries.com failed to load about every other time ("This page couldn't load"); every figure above comes from a load that rendered, and the headset prices were also read from the page's structured data.
- prusa3d.com: the buy box and cart say $34.99 / $46.99 / $39.99 for a US shopper; the page's structured data carries $37.99 / $50.99 / $43.99 (a separate "gePricing" field). The buy box was taken as the price.
- creality-otter-lite-k2-plus-combo: the page says the code is "Not yet cart-tested on this product"; it passed on this variant at 19:13 UTC (-$80.30).

```json
{
 "pages": [
  {
   "page": "best-smartwatch-without-phone",
   "checked": 23,
   "correct": 20,
   "wrong": 3,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "silent-hall-effect-keyboard",
   "checked": 47,
   "correct": 41,
   "wrong": 4,
   "inconsistent": 1,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "natures-generator-l6000-power-pod-4x440w",
   "checked": 8,
   "correct": 5,
   "wrong": 1,
   "inconsistent": 1,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "creality-otter-lite-k2-plus-combo",
   "checked": 10,
   "correct": 9,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "revopoint-metroy-ultra-standard",
   "checked": 5,
   "correct": 4,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "steelseries-discount-codes",
   "checked": 20,
   "correct": 16,
   "wrong": 4,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "best-build-plate-for-pla",
   "checked": 29,
   "correct": 28,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "table row (Samsung Galaxy Watch8, 40 mm, LTE), Price cell",
   "quote": "$279.99 on Amazon (checked 2026-12-17)",
   "store": "https://www.amazon.com/dp/B0F7PX6RSB lands on \"Samsung Galaxy Watch 8 40mm LTE Smartwatch ... Graphite [US Version, Amazon Exclusive 2Yr Warranty]\". Featured offer: Used - Very Good $218.44, sold by Evergreen Renew Tech LLC. Not sold new by Amazon itself; new from $338.00 (Lake Shore Sells, ships from Amazon). $279.99 new from Amazon.com is the Silver sibling, https://www.amazon.com/dp/B0F7QB2WM7 (\"Available to ship in 1-2 days\", delivery January 2-5).",
   "read_utc": "19:04",
   "fix": "Either link the Silver listing and say \"$279.99 on Amazon in Silver (checked 2026-12-19; ships in 1-2 days)\", or keep the Graphite link and say \"Graphite: not sold by Amazon itself; new from $338.00 (Lake Shore Sells), checked 2026-12-19\"."
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "table row (Google Pixel Watch 4, 41 mm, LTE), Price cell",
   "quote": "$392.49 on Amazon (checked 2026-12-17)",
   "store": "https://www.amazon.com/dp/B0FJWRJLXX \"Google Pixel Watch 4 (41mm) - Smartwatch - Obsidian Active Band - LTE\": $393.83 at 19:03 (sold by Forged Standard), $393.79 at 19:37 (sold by Northwind Studio); ships from Amazon. Third-party sellers are repricing by cents.",
   "read_utc": "19:37",
   "fix": "$393.79 on Amazon (checked 2026-12-19)"
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "use table, row \"Adult leaving an Android phone at home\"",
   "quote": "Google Pixel Watch 4, 41 mm, LTE on the phone's carrier, $392.49 on Amazon (checked 2026-12-18)",
   "store": "Same listing: $393.79 (Northwind Studio, ships from Amazon), In Stock. https://www.amazon.com/dp/B0FJWRJLXX",
   "read_utc": "19:37",
   "fix": "Google Pixel Watch 4, 41 mm, LTE on the phone's carrier, $393.79 on Amazon (checked 2026-12-19)"
  },
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "wrong",
   "where": "table row (Wooting 80HE), Price cell",
   "quote": "$249.99 at Wooting, in stock, ships Dec 29, 2026 (read 2026-12-13)",
   "store": "https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled \"Back-order\": \"1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available.\" (Batch NA-white-1.) The product page also carries \"The Wooting 80HE has a successor! See the Wooting 80HE+\".",
   "read_utc": "18:58",
   "fix": "$249.99 at Wooting, on back-order: expected at Wooting's warehouse Dec 29, 2026 and ships after that (read 2026-12-19)"
  },
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "wrong",
   "where": "prose, \"Price gaps to the TK75HE V2\"",
   "quote": "Wooting 80HE ($249.99 at Wooting, in stock, ships Dec 29, 2026, read 2026-12-13)",
   "store": "https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled \"Back-order\": \"1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available.\" (Batch NA-white-1.) The product page also carries \"The Wooting 80HE has a successor! See the Wooting 80HE+\".",
   "read_utc": "18:58",
   "fix": "Wooting 80HE ($249.99 at Wooting, on back-order, expected at the warehouse Dec 29, 2026, read 2026-12-19)"
  },
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "wrong",
   "where": "use table, row \"Full 4.0 mm travel and Wooting's software, wired\"",
   "quote": "in stock at Wooting for $249.99, ships Dec 29, 2026 (read 2026-12-13)",
   "store": "https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled \"Back-order\": \"1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available.\" (Batch NA-white-1.) The product page also carries \"The Wooting 80HE has a successor! See the Wooting 80HE+\".",
   "read_utc": "18:58",
   "fix": "on back-order at Wooting for $249.99, expected at the warehouse Dec 29, 2026 (read 2026-12-19)"
  },
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "wrong",
   "where": "sources",
   "quote": "Wooting 80HE store listing: $249.99, in stock, ships Dec 29, 2026 (read 2026-12-13)",
   "store": "https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled \"Back-order\": \"1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available.\" (Batch NA-white-1.) The product page also carries \"The Wooting 80HE has a successor! See the Wooting 80HE+\".",
   "read_utc": "18:58",
   "fix": "Wooting 80HE store listing: $249.99, back-order, expected at warehouse 29 Dec 2026 (read 2026-12-19)"
  },
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "inconsistent",
   "where": "table row (NuPhy Air75 HE): name link",
   "quote": "NuPhy Air75 HE",
   "store": "The name link goes to https://nuphy.com/products/nuphy-air75-he-magnetic-switch-gaming-keyboard (right product; $129.95 with \"Holiday Sale - Discount automatically applied, SAVE $19\"), while the row's only price is \"$103.96 on Amazon\" and its Buy link is Amazon (B0DP42TFQL, $103.96, sold by NuPhy).",
   "read_utc": "19:02",
   "fix": "Point the name link at the Amazon listing the price comes from, or keep it and add NuPhy's own price to the cell (\"$103.96 on Amazon; $129.95 at NuPhy before its automatic 15% holiday discount\")."
  },
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "cnv",
   "where": "sources (NuPhy Air75 HE line)",
   "quote": "$110.46 at NuPhy after the cart applies \"Holiday Sale 2026 - Auto Discount 15% OFF\" (read 2026-12-18)",
   "store": "nuphy.com shows $129.95 and \"SAVE $19 - Holiday Sale - Discount automatically applied. Ends in 15 Days\". 15% of 129.95 gives $110.46, but the cart total could not be read: the store is headless, its cart permalink and /cart/add.js return 404, and Add to Cart did nothing from a background tab.",
   "read_utc": "19:01",
   "fix": "No change proposed; re-read the cart total when the store can be driven."
  },
  {
   "page": "natures-generator-l6000-power-pod-4x440w",
   "verdict": "inconsistent",
   "where": "code block, \"Tested daily in Nature's Generator's cart\" sentence",
   "quote": "took $309.99 off this product at $6,249.98, its price that day; $309.99 is the same terms worked out on the current $6,199.99",
   "store": "https://www.naturesgenerator.com/products/lithium-6000-solar-generator?variant=44251158970403 is $6,199.99; checkout shows \"DEALECTRIC5 (-$309.99)\", $5,890.00. 5% of $6,249.98 would be $312.50, so $309.99 cannot have come off a $6,249.98 product, and the page itself gives $6,199.99 for 12-13 and 12-18. The $49.99 gap may be the free protective cover the store says it adds at checkout (not confirmed: the cart link carried one line only).",
   "read_utc": "19:06",
   "fix": "Tested daily in Nature's Generator's cart; last passed 2026-12-19: the store accepted the code and took $309.99 off this product at $6,199.99."
  },
  {
   "page": "natures-generator-l6000-power-pod-4x440w",
   "verdict": "wrong",
   "where": "store sales line under the code block",
   "quote": "Holiday Deals, no end date given: Save Up to 25% (on now)",
   "store": "https://naturesgenerator.com/pages/power-through-the-holidays-sale: \"Holiday Sale - December 8-22, 2026\", \"Up to 25% Off on select Nature's Generator systems\"; the sale countdown on the site reads 00:00:00:00.",
   "read_utc": "19:07",
   "fix": "Holiday Sale, December 8-22, 2026: Save Up to 25% (on now)"
  },
  {
   "page": "natures-generator-l6000-power-pod-4x440w",
   "verdict": "cnv",
   "where": "code block",
   "quote": "Expires 2027-12-31. Exclusive to Dealectric: Nature's Generator issued it to Dealectric only.",
   "store": "The store's checkout accepts the code and shows the amount only; it gives no expiry date and nothing on who the code was issued to.",
   "read_utc": "19:06",
   "fix": "No change proposed."
  },
  {
   "page": "creality-otter-lite-k2-plus-combo",
   "verdict": "wrong",
   "where": "store sales line under the code block",
   "quote": "Creality: Christmas Sale, no end date given: Don't Miss Our Biggest Christmas Deals! (on now)",
   "store": "The line links https://www.crealityfalcon.com/pages/christmas-sale, which is CrealityFalcon's store (\"Christmas Sale - CrealityFalcon | US\", laser engravers), not store.creality.com where this combo is sold. That page also gives dates: \"Our Christmas Sale runs from December 1 to December 31, 2026\". Creality's own store has https://store.creality.com/pages/christmas-sale (\"Christmas 3D Printer Deals 2026 | Creality US\").",
   "read_utc": "19:14",
   "fix": "Creality: Christmas Sale (on now) linked to https://store.creality.com/pages/christmas-sale; drop the CrealityFalcon line from Creality printer and scanner pages."
  },
  {
   "page": "revopoint-metroy-ultra-standard",
   "verdict": "cnv",
   "where": "code block",
   "quote": "Extra 2% off on top of Revopoint's Christmas sale prices (sale December 15-28, 2026). Expires 2026-12-28.",
   "store": "The 2% is confirmed (SAS07 took $30.00 off $1,500.00). https://www.revopoint3d.com/pages/best-sales (\"Scan the Magic of Christmas - Up to 35% OFF\") shows no start or end date, so the sale window and the expiry could not be read at the store.",
   "read_utc": "19:16",
   "fix": "No change proposed."
  },
  {
   "page": "steelseries-discount-codes",
   "verdict": "wrong",
   "where": "table row (Arctis Nova Pro Omni), Code / After code cells",
   "quote": "no code applies",
   "store": "SteelSeries prints \"Save 20% Off Sitewide | Code GIFT20 | Terms Apply\" on every page; \"Campaign ends on 2026-12-20T06:00:00.000Z\". In the cart GIFT20 was accepted on the Omni: \"Discount - $80.00, Estimated Total $319.99 ... Success! Coupon has been applied to applicable items: Arctis Nova Pro Omni\". https://steelseries.com/gaming-headsets/arctis-nova-pro-omni",
   "read_utc": "19:33",
   "fix": "Until 2026-12-20 06:00 UTC: code GIFT20 (printed on SteelSeries's own site), saves $80.00, $319.99 after code. Once the campaign ends: no code applies, $399.99."
  },
  {
   "page": "steelseries-discount-codes",
   "verdict": "wrong",
   "where": "table row (Arctis Nova Pro Wireless for PC & PlayStation), Price cell",
   "quote": "$254.99",
   "store": "https://steelseries.com/gaming-headsets/arctis-nova-pro?connectivityType=wireless&color=white&primaryPlatform=pc%2Fps shows $299.99 (MSRP), In Stock, and $299.99 in the cart. The page's own price data lists $254.99 for 2026-12-09 to 12-15 (\"US Price Matching 1\") and $299.99 from 2026-12-16, current.",
   "read_utc": "19:34",
   "fix": "$299.99"
  },
  {
   "page": "steelseries-discount-codes",
   "verdict": "wrong",
   "where": "table row (Arctis Nova Pro Wireless for PC & PlayStation), Code / After code cells",
   "quote": "no code applies",
   "store": "Store price $299.99; SteelSeries prints \"Save 20% Off Sitewide | Code GIFT20 | Terms Apply\" on every page; \"Campaign ends on 2026-12-20T06:00:00.000Z\". With GIFT20 the cart shows \"Discount - $60.00, Estimated Total $239.99\". The page's after-code figure is $254.99.",
   "read_utc": "19:35",
   "fix": "Until 2026-12-20 06:00 UTC: code GIFT20, saves $60.00, $239.99 after code. Afterwards: no code applies, $299.99."
  },
  {
   "page": "steelseries-discount-codes",
   "verdict": "wrong",
   "where": "prose, \"Product by product\"",
   "quote": "the verified store price of the SteelSeries Arctis Nova Pro Wireless Gaming Headset for PC & PlayStation is $254.99",
   "store": "$299.99 on steelseries.com (white, wireless, PC|PS), since 2026-12-16.",
   "read_utc": "19:34",
   "fix": "the verified store price of the SteelSeries Arctis Nova Pro Wireless Gaming Headset for PC & PlayStation is $299.99"
  },
  {
   "page": "best-build-plate-for-pla",
   "verdict": "wrong",
   "where": "store sales line under the table",
   "quote": "BIQU: Christmas Sale, no end date given: 50% OFF + Free Gifts & Mystery Boxes (on now)",
   "store": "https://biqu.equipment/pages/2026-biqu-shining-go-sale: \"End on Dec 31, 2026 (UTC+8)\"; \"The Christmas Sale runs from December 8, 2026, at 00:00 to December 31, 2026, at 23:59 (UTC+8)\"; headline \"5 Festive Gifts | Unwrap & Win New Gear | Up to 50% Off\".",
   "read_utc": "19:22",
   "fix": "BIQU: Christmas Sale, December 8-31, 2026 (UTC+8): Up to 50% Off + Free Gifts & Mystery Boxes (on now)"
  }
 ]
}
```
