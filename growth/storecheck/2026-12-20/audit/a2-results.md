# Blind audit a2 — 2026-12-21 (UTC reads 04:22–04:48)

Pages fetched with curl (bot UA) at 04:22 UTC. Store reads: Shopify `.js`, product pages and carts/checkouts in Agent Chrome background tabs (US exit, New York IP); this Mac's own curl exits in Tokyo and was rate-limited (429) by Shopify, so no curl store reads were used. Every /go/ link was resolved as the linkcheck bot only (all 12 answered 302; every decoded store URL equals offers.json `merchant_url`). Amazon read without the tag. No payment, address or account details were entered anywhere.

Codes tested (one cart each, fresh cart):

| Code | Store / product | Result | UTC |
|---|---|---|---|
| ECTRIC15 | 3DMakerpro Seal Lite ($215) | −$15.00, total $200.00 | 04:30 |
| Save15 | 3DMakerpro Seal Lite | −$15.00, $200.00 | 04:30 |
| Save10 | 3DMakerpro Seal Lite | −$10.00, $205.00 | 04:31 |
| DZYJ10YHM | IMALENT MS32 ($637.46) | −$50.99, $586.47 | 04:32 |
| DEALECTRIC8 | LiTime 48V 100Ah GC BT ($999.99) | line sale CHRISTMAS POWER SALE – 10%OFF −$99.99 → $900.00; DEALECTRIC8 order discount −$90.00 → $810.00 + tax | 04:36 |
| (none) | LiTime same battery | 10% line sale → $900.00, plus automatic "CHRISTMAS POWER SALE — 6% OFF WITH $799 PURCHASE" order discount (6% of $900 = $54 → $846.00) | 04:32 |
| DEALECTRIC | BLUETTI MultiCooler ($669) | −$33.45, $635.55 | 04:33 |
| GK10 | Gamakay TK75HE V2 ANSI ($84.99) | −$8.49, $76.50 | 04:33 |
| GK10 | Gamakay TK75 TMR ANSI ($99.99) | −$9.99, $90.00 | 04:34 |
| GK10 | Gamakay NS75 ($69.99) | −$6.99, $63.00 | 04:34 |
| GK001 | Gamakay TK75 TMR ($99.99) | −$4.99, $95.00 | 04:35 |
| (auto) | EPOMAKER HE75 V2 ($76.49), cart (checkout needs sign-in) | "XMAS-SPEND60, SAVE5 (−$5.00)", $71.49 | 04:37 |

---

## imalent-ms32

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| $586.47 with code DZYJ10YHM | title/header | checkout $586.47 | correct |
| DZYJ10YHM 8% / $50.99 off | code block | −$50.99 at $637.46 | correct |
| Store price $637.46 (list $749.95) | code block | $637.46, compare $749.95 (variant 40739652763730) | correct |
| $586.47 after the code | code block | $586.47 | correct |
| In stock on IMALENT's US store | stock line | available, Add To Cart | correct |
| Buy link /go/imalent-ms32 | buy line | 302 → Awin → imalentstore.com MS32 variant 40739652763730 = offers.json | correct |

No findings.

## 3dmakerpro-seal-lite-3d-scanner

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| $200 with code ECTRIC15 | title | $200.00 | correct |
| ECTRIC15 $15 off | code block | −$15.00 | correct |
| Store price $215 (list $359) | code block | $215.00 / $359.00, available | correct |
| $200 after the code | code block | $200.00 | correct |
| Save15 $15 off, $200 | code block | −$15.00, $200.00 | correct |
| Save10 $10 off, $205 | code block | −$10.00, $205.00 | correct |
| "the first code saves the most" | code block | ECTRIC15 and Save15 tie at $15 | correct |
| In stock | stock line | available true, Add to cart | correct |
| Buy link applies ECTRIC15, opens Seal Lite page | buy line | 302 → Awin → store.3dmakerpro.com/discount/ECTRIC15?redirect=/products/seal-lite (offers.json merchant_url /products/seal-lite) | correct |

No findings.

## litime-48v-100ah-golf-cart-bluetooth

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| $810 with code DEALECTRIC8 | title | $810.00 before tax | correct |
| $999.99 on LiTime's product page (read 2026-11-29) | header prose, caveat | $999.99 (compare $1,529.99) | correct |
| "on 2026-12-10 the cart's automatic discount, Christmas Power Sale – 10%OFF, brought it to $846.00" | header prose | 10% sale alone gives $900.00; $846.00 needs the second automatic 6% order discount (over $799) | inconsistent |
| "DEALECTRIC8 — 8% off" | code block | took $90.00 off $900.00 = 10% | wrong |
| "Saving on this product: $90. Store price $999.99 … $810 after the code" | code block | $999.99 − $90 = $909.99, not $810; $810 = $900 sale price − $90 | inconsistent |
| "took $90 off this product at $999.99" | code block | took $90 off at $900.00 (after the automatic 10% sale) | wrong |
| In stock | stock line | available, Add to Cart | correct |
| Ships only within continental US; not AK, HI, PR | stock line | shipping policy says exactly that | correct |
| Buy link /go/… | buy line | 302 → Awin → litime.com variant 44768227786972 = offers.json | correct |
| Vatrer 48V 105Ah Club Car kit $1,499.99 with charger (checked 2026-11-21) | who it's for | $1,659.99 (battery + 18A charger + LCD, 1 pack) | wrong |
| Redodo 48V 100Ah $836.99 (checked 2026-11-21) | who it's for | $836.99 | correct |
| Redodo below this pack's $846.00 cart price | who it's for | $836.99 < $846.00 | correct |
| "the cart applied one automatic discount, Christmas Power Sale – 10%OFF … for a total of $846.00" | caveat | two automatic discounts today (10% line + 6% order) make $846.00 | inconsistent |
| "In the 2026-12-07 cart test, no LiTime discount code applied to this battery" | caveat | DEALECTRIC8 applied today; page's own code block says last passed 2026-12-21 | inconsistent |
| Golf Cart Essential Kit $1,161.48 before cart discounts | caveat | $1,161.48 | correct |

Findings:
1. **wrong** — code block: "DEALECTRIC8 — 8% off at LiTime's store". Checkout 04:36 UTC (litime.com/cart/44768227786972:1?discount=DEALECTRIC8): subtotal $900.00 after the line sale, order discount DEALECTRIC8 −$90.00 (10%). Fix: "DEALECTRIC8 — 10% off the sale price at LiTime's store (cart, 2026-12-21)".
2. **inconsistent** — code block: "Saving on this product: $90. Store price $999.99, verified 2026-12-20; $810 after the code". $999.99 − $90 ≠ $810. Fix: "Store price $999.99; the cart's automatic Christmas Power Sale takes it to $900.00, and the code takes $90 more: $810 after the code."
3. **wrong** — code block: "took $90 off this product at $999.99". Took $90 off at $900.00. Fix: "took $90 off this product at its $900.00 sale price".
4. **inconsistent** — header prose: "on 2026-12-10 the cart's automatic discount, Christmas Power Sale – 10%OFF, brought it to $846.00 with no code needed". Today the 10% line sale gives $900.00 and a second automatic order discount "CHRISTMAS POWER SALE — 6% OFF WITH $799 PURCHASE" gives $846.00 (04:32). Fix: "on 2026-12-21 the cart's two automatic Christmas Power Sale discounts (10% off, then 6% off orders over $799) brought it to $846.00 with no code".
5. **inconsistent** — caveat: "On 2026-12-10 the cart applied one automatic discount, Christmas Power Sale – 10%OFF (no code needed), for a total of $846.00". Same as 4. Fix as 4.
6. **inconsistent** — caveat: "In the 2026-12-07 cart test, no LiTime discount code applied to this battery." Contradicts the code block (DEALECTRIC8 last passed 2026-12-21; applied in today's checkout). Fix: drop it, or "DEALECTRIC8 applies on top of the automatic sale (cart, 2026-12-21)".
7. **wrong** — who it's for: "Vatrer's 48V 105Ah Club Car kit ($1,499.99 with charger at Vatrer, checked 2026-11-21)". vatrerpower.com/products/vatrer-48v-105ah-club-car-golf-cart-batteries, variant "1 Pack Lithium Battery+1*58.4V 18A Charger+1*LCD Screen+Others / 1 PACK" $1,659.99, available (04:46). Fix: "($1,659.99 with charger at Vatrer, checked 2026-12-21)".

## electric-cooler-with-wheels-battery-runtime

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| EverFrost 2 40L $799.99 on ankersolix.com | header Pick, table, use table, sources | $799.99, Add to Cart | correct |
| /go/anker-solix-everfrost-2-40l | header, table, use table | 302 → Rakuten → ankersolix.com everfrost-2-40l = offers.json | correct |
| EverFrost name link (internal) | table | 200 | correct |
| BLUETTI MultiCooler $669 (read 2026-12-20) | table, prose, use table, sources | US$669.00, available | correct |
| $635.55 with code DEALECTRIC | table, prose, use table | checkout −$33.45, $635.55 | correct |
| /go/bluetti-multicooler-42-qt | table, use table | 302 → Awin → bluettipower.com multicooler = offers.json | correct |
| B70 $399 discontinued / out of stock | table, prose, sources | US$399.00 "Discontinued", available false | correct |
| $1,098 MultiCooler+B70 bundle discontinued | prose, sources | US$1,098.00 "Discontinued" | correct |
| VEVOR T60 $343.99, sold out | table, use table, sources | $343.99 shown with "Discontinue", no add-to-cart | correct |
| /go/vevor-t60-… | table, use table | 302 → Awin → vevor.com product-p_010696724137 = offers.json | correct |
| Koolatron W65 $191.75 on Amazon | table, sources | B00267SQVK $191.75, sold by Koolatron Corporation, in stock | correct |
| Koolatron Amazon link | table | B00267SQVK, Koolatron 33 qt wheeled cooler/warmer | correct |
| Koolatron name link to koolatron.com while row price is Amazon's | table | koolatron.com W65 $239.88 | inconsistent |
| Koolatron $239.88 at Koolatron | sources | $239.88 | correct |
| Second 288 Wh pack $359.99 | prose | Anker shows the EverFrost 2 Removable Battery "Sold Out", Notify Me, no price | wrong |
| Add-on battery source link us.ankersolix.com/… | sources | redirects to ankersolix.com "404 Not Found" | wrong |
| Battery bundle $1,159.99 (read 2026-11-14) | sources | no EverFrost 2 40L + battery bundle listed; product page offers only the 1-battery cooler at $799.99; the battery is sold out | wrong |
| BODEGACOOLER 40 qt dual-compartment $269.99 | prose, sources | 40QT variant $449.99 | wrong |
| Anker sales: Christmas Sale and E10 Holiday Sale, Dec 15–28 | sales line | both banners on ankersolix.com | correct |
| EverFrost source link | sources | lands on the 40L product | correct |

Findings:
1. **inconsistent** — table row: "[Koolatron W65 Kargo Wheeler 31L (33 qt) Cooler/Warmer]" name links https://www.koolatron.com/products/w65-cooler-warmer-31l ($239.88) while the row's price is "$191.75 on Amazon (checked 2026-12-20)". Read 04:27 / 04:38. Fix: link the name to the Amazon listing, or show "$239.88 at Koolatron" beside the Koolatron link.
2. **wrong** — prose: "A second 288 Wh pack ($359.99, fits the EverFrost 2 40L and 58L only…)". ankersolix.com/products/everfrost-2-removable-battery-for-42-qt-61-qt-portable-refrigerator shows "Sold Out / Notify Me", no price (04:45). Fix: "A second 288 Wh pack (sold out at Anker on 2026-12-21; it fits the 40L and 58L only…)".
3. **wrong** — sources: "EverFrost 2 add-on battery: $359.99 … — us.ankersolix.com" link https://us.ankersolix.com/products/everfrost-2-removable-battery-for-40l-58l-electric-cooler-add-on lands on a 404 (04:26). Fix: link https://www.ankersolix.com/products/everfrost-2-removable-battery-for-42-qt-61-qt-portable-refrigerator, "sold out (read 2026-12-21)".
4. **wrong** — sources: "battery bundle $1,159.99 (read 2026-11-14)". No such bundle on the product page or in Anker's search (only S2000 + 40L $1,799.98 and C1000 Gen 2 + 40L $1,279.98); the battery itself is sold out (04:43–04:44). Fix: drop the bundle price.
5. **wrong** — prose: "BODEGACOOLER's $269.99 40 qt dual-compartment model" (sources "read 2026-11-14"). bodegacooler.com/products/12-volt-car-refrigerator-dual-zone-with-wheels, variant 40QT $449.99 (61QT $349.99), read 04:25. Fix: "BODEGACOOLER's 40 qt dual-compartment model ($449.99, read 2026-12-21)".

## best-nas-for-nextcloud-self-hosted-cloud

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| DXP4800 Plus $619.99 on ai.ugreen.com | header Pick, table | $619.99 (reg. $729.99) but every variant "Sold out", "EMAIL ME WHEN AVAILABLE" | correct (price) + pick problem |
| /go/ugreen-nasync-dxp4800-plus | header, table | 302 → CJ → ai.ugreen.com variant 45573994512578 = offers.json | correct |
| DXP2800 $379.99, in stock (read 2026-12-18) | table, use table, not recommended | $379.99, available, Add to cart | correct |
| /go/ugreen-nasync-dxp2800 | table, use table | 302 → CJ → variant 45574141509826 = offers.json | correct |
| TerraMaster F4-424 Pro $859.99 on Amazon | table | B0CPPD51B9 $859.99, sold by TERRAMASTER, ships from Amazon | correct |
| TerraMaster Amazon link | table | F4-424 Pro 32GB | correct |
| TerraMaster name link to terra-master.com while row price is Amazon's | table | terra-master.com 32GB $859.99 | inconsistent |
| $859.99 at TerraMaster (read 2026-12-18) | sources | $859.99, available | correct |
| QNAP TS-464-8G not sold by Amazon.com; others from $642.99 + $20 delivery, Platinum Micro | table, alt row | No featured offers; Platinum Micro $642.99 + $20 delivery | correct |
| QNAP Amazon link B0BQ5TWCL8 | table | QNAP TS-464-8G-US | correct |
| Second listing $639, sold by Amazon.com | alt row, use table | B0GN3ZW73Q $639.00, Amazon.com, 3 left | correct |
| Second listing link | alt row | QNAP TS-464-8G-US | correct |
| DS925+ "unavailable on Amazon (read 2026-12-20)" | table | B0F43SZHWV $886.00, sold by Holiday Electronics Deal, 15 in stock | wrong |
| DS925+ "(sold out, read 2026-12-20)" | use table | same | wrong |
| DS925+ Amazon link | table | Synology DS925+ | correct |
| DS225+ $364.99 on Amazon | table | B0FB7KQLR1 $364.99, Amazon.com, in stock | correct |
| DS225+ Amazon link | table | Synology DS225+ | correct |
| D4ES03-16G "$1,184.99 as a special order at Central Computer" | prose | Central Computer search: "No exact results found for: 'D4ES03'" | wrong |
| UGREEN sale "Save Up to $365" | sales line | banner present | correct |
| Sources link nas.ugreen.com DXP4800 Plus | sources | redirects to ai.ugreen.com DXP4800 Plus | correct |

Findings:
1. **pick** — header: "Pick: UGREEN NASync DXP4800 Plus: $619.99 on ai.ugreen.com (checked 2026-12-20)" and short answer. ai.ugreen.com/products/ugreen-nasync-dxp4800-plus-nas-storage?variant=45573994512578: DXP4800 Plus, + UPS3000 and + SSD variants all "Sold out", "EMAIL ME WHEN AVAILABLE" (04:26/04:28). The page links no other seller. Fix: "Pick: UGREEN NASync DXP4800 Plus: sold out at ai.ugreen.com (read 2026-12-21; last price $619.99)" and name an in-stock pick or alternative.
2. **inconsistent** — table row: "[TerraMaster F4-424 Pro]" name links terra-master.com while the row quotes "$859.99 on Amazon (checked 2026-12-20)". Both $859.99 now (04:24, 04:38). Fix: link the name to the Amazon listing, or say "$859.99 at TerraMaster and on Amazon".
3. **wrong** — table row: "unavailable on Amazon (read 2026-12-20)" (DS925+). Amazon B0F43SZHWV: $886.00, Shipper / Seller "Holiday Electronics Deal", "Only 15 left in stock"; other new offers from $886.00 (04:39). Fix: "not sold by Amazon.com (read 2026-12-21); new from $886.00 (Holiday Electronics Deal) on Amazon".
4. **wrong** — use table: "Synology DS925+ (sold out, read 2026-12-20)". Same reading. Fix: "Synology DS925+ ($886.00 from a third-party seller on Amazon, read 2026-12-21)".
5. **wrong** — prose: "Its own 16 GB module (D4ES03-16G) is listed at $1,184.99 as a special order at Central Computer". The linked search returns "No exact results found for: 'D4ES03'" (04:41). Fix: drop the Central Computer price or cite a seller that lists the module.

## hall-effect-keyboard-with-screen

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| Corsair Vanguard Pro 96 $149.99 on Amazon | header Pick, table, prose, use table, sources | B0FKHPRZ45 $149.99, Amazon.com, ships in 1–2 days | correct |
| Corsair Amazon link | header, table, use table | B0FKHPRZ45 CORSAIR VANGUARD PRO 96 Hall Effect | correct |
| Corsair name link (internal) | table | 200 | correct |
| "Of the in-stock Hall effect magnetic keyboards we checked, the Corsair … has the biggest built-in screen diagonal" | short answer | Turtle Beach KB7 (4.3-in, Hall effect per the page) now in stock at turtlebeach.com, $199.99 | wrong |
| TK75HE V2 $84.99, $76.50 with GK10, saves $8.49 | table, use table | $84.99; GK10 −$8.49 → $76.50 | correct |
| /go/gamakay-tk75he-v2 | table, use table | 302 → Awin → gamakay TK75HE V2 = offers.json | correct |
| SteelSeries Apex Pro Gen 3 full wired $161.99, in stock | table, use table, sources | JSON-LD price 161.99 USD InStock, Add to Cart | correct |
| /go/steelseries-… | table, use table | 302 → CJ → steelseries.com fullSize/wired = offers.json | correct |
| ASUS ROG Azoth 96 HE $234.99 on Amazon | table, use table | B0GJXBMY43 $234.99, Amazon.com, in stock | correct |
| ASUS Amazon link | table, use table | ROG Azoth 96 HE | correct |
| ASUS name link to rog.asus.com while row price is Amazon's | table | rog.asus.com "ASUS Store Price $259.99" | inconsistent |
| $259.99 at the ASUS US store | use table | $259.99 | correct |
| MelGeek Centauri 80 $399 | table | Centauri80 variant $399, available | correct |
| MelGeek link | table, links | Centauri hall-effect product | correct |
| TK75 TMR $99.99, $90 with GK10, saves $9.99 | table, use table | $99.99; GK10 −$9.99 → $90.00 | correct |
| /go/gamakay-tk75-tmr | table, use table | 302 → Awin → TK75 TMR = offers.json | correct |
| "$90 through our link with code GK001" | prose | GK001 takes $4.99 → $95.00 | wrong |
| "Corsair listed the Vanguard Pro 96 at $229.99 in its US store on 2026-12-01" | prose | corsair.com $149.99 (original $229.99) | wrong |
| Turtle Beach KB7 $149.99, "currently Not in stock" | prose, sources | $199.99, Add to Cart, "Estimated in 1-3 Business Days" | wrong |
| Vanguard 96 (no Pro) $119.99 on corsair.com, in stock | not recommended, sources | $119.99, ADD TO CART | correct |
| Gamakay Amazon listing source link | sources | B0FP3446PR GamaKay TK75HE V2 | correct |

Findings:
1. **wrong** — short answer: "Of the in-stock Hall effect magnetic keyboards we checked, the Corsair Vanguard Pro 96 has the biggest built-in screen diagonal". The KB7 that the page itself names (4.3-in touchscreen) is now in stock: turtlebeach.com/products/command-series-kb7-keyboard, $199.99, ADD TO CART, ships in 1–3 business days (04:41). Fix: "The Turtle Beach Command Series KB7 has the biggest screen (4.3-inch touchscreen, $199.99 at Turtle Beach, in stock 2026-12-21); among the rest, the Corsair Vanguard Pro 96 has the biggest…", or re-check the KB7's Hall-effect claim and the pick.
2. **wrong** — prose/sources: "Turtle Beach listed it at $149.99 on 2026-12-01, but the page read 'This product is currently Not in stock.'" and sources "$149.99 sale, 'currently Not in stock' (read 2026-12-01)". Now $199.99 and in stock (04:41). Fix: "Turtle Beach lists it at $199.99, in stock (read 2026-12-21)".
3. **wrong** — prose (price gap): "$90 through our link with code GK001 (tested daily in Gamakay's cart, last passed 2026-12-20)". GK001 in checkout: −$4.99, $95.00 (04:35); GK10 gives $90.00. Fix: "$90 through our link with code GK10".
4. **wrong** — prose: "Corsair listed the Vanguard Pro 96 at $229.99 in its US store on 2026-12-01." corsair.com now "Current price: $149.99 - Original price: $229.99" (04:40). Fix: "Corsair's US store also has it at $149.99 (list $229.99, read 2026-12-21)".
5. **inconsistent** — table row: "[ASUS ROG Azoth 96 HE]" name links rog.asus.com (ASUS Store Price $259.99) while the row's price is "$234.99 on Amazon (checked 2026-12-20)". Fix: link the name to the Amazon listing or show "$259.99 at ASUS" beside that link.

## does-8k-polling-rate-keyboard-have-lower-latency

| Claim | Where | Store now | Verdict |
|---|---|---|---|
| TK75 TMR $99.99, $90 with GK10 | header Pick, table, prose, sources | $99.99; GK10 → $90.00 | correct |
| /go/gamakay-tk75-tmr | header, table, prose | 302 → Awin → TK75 TMR = offers.json | correct |
| YUNZII RT75 PRO $66.39 on Amazon | table, prose | B0FS1TBYNC $66.39, sold by Yunzii Keyboard, ships from Amazon | correct |
| YUNZII Amazon link | table, prose | YUNZII RT75 PRO Dual 8K | correct |
| NS75 $69.99, $63 with GK10 | table | $69.99; GK10 −$6.99 → $63.00 | correct |
| /go/gamakay-ns75 | table | 302 → Awin → NS75 = offers.json | correct |
| TK75HE V2 $84.99, $76.50 | table | $84.99 → $76.50 | correct |
| /go/gamakay-tk75he-v2 | table | correct target | correct |
| EPOMAKER HE75 V2 $76.49, $71.49 with XMAS-SPEND60 and SAVE5 | table, sources | $76.49; cart "XMAS-SPEND60, SAVE5 (−$5.00)" $71.49 | correct |
| EPOMAKER HE75 V2 link | table | epomaker-he75-v2 | correct |
| EPOMAKER HE80 $59.49; "Wired-only 8K under $60" | table, use table, sources | $59.49 | correct |
| EPOMAKER HE80 link | table | epomaker-he80 | correct |
| Razer BlackWidow V4 75% $129.99 | table, not recommended, sources | "Starting from US$129.99" | correct |
| Razer link | table | BlackWidow V4 75% | correct |
| SteelSeries Apex Pro Gen 3 wired $161.99 | table, sources | 161.99 USD InStock | correct |
| /go/steelseries-… | table | correct target | correct |
| "8K under $90 with a published latency test" (YUNZII) | use table | $66.39 | correct |
| "Cheapest tri-mode board at Gamakay | Gamakay NS75" | use table | Gamakay TK101 (tri-mode) $47.99 in stock; NS68 Tri-mode $39.99 sold out | wrong |
| Internal product-name links (TK75 TMR, RT75 PRO, NS75, TK75HE V2, Apex Pro) | table | all 200 | correct |

Findings:
1. **wrong** — use table: "Cheapest tri-mode board at Gamakay | Gamakay NS75" ($69.99). Counterexample: Gamakay TK101 98% Wireless (page lists "Tri-mode connection"), White & Gray / Saturn Switch $47.99, available (gamakay.com/products/gamakay-tk101-98-wireless-custom-mechanical-keyboard-with-number-pad, offers.json id gamakay-tk101), read 04:44–04:46. The cheaper Hall-effect NS68 Tri-mode ($39.99) is sold out in every variant. Fix: "Cheapest in-stock tri-mode Hall effect board at Gamakay".

---

## Per-page totals

| Page | Checked | Correct | Wrong | Inconsistent | CNV | Pick |
|---|---|---|---|---|---|---|
| imalent-ms32 | 6 | 6 | 0 | 0 | 0 | 0 |
| best-nas-for-nextcloud-self-hosted-cloud | 20 | 16 | 3 | 1 | 0 | 1 |
| hall-effect-keyboard-with-screen | 21 | 16 | 4 | 1 | 0 | 0 |
| does-8k-polling-rate-keyboard-have-lower-latency | 19 | 18 | 1 | 0 | 0 | 0 |
| 3dmakerpro-seal-lite-3d-scanner | 9 | 9 | 0 | 0 | 0 | 0 |
| electric-cooler-with-wheels-battery-runtime | 20 | 15 | 4 | 1 | 0 | 0 |
| litime-48v-100ah-golf-cart-bluetooth | 15 | 8 | 3 | 4 | 0 | 0 |

```json
{"pages": [
 {"page": "imalent-ms32", "checked": 6, "correct": 6, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-nas-for-nextcloud-self-hosted-cloud", "checked": 20, "correct": 16, "wrong": 3, "inconsistent": 1, "cnv": 0, "pick": 1},
 {"page": "hall-effect-keyboard-with-screen", "checked": 21, "correct": 16, "wrong": 4, "inconsistent": 1, "cnv": 0, "pick": 0},
 {"page": "does-8k-polling-rate-keyboard-have-lower-latency", "checked": 19, "correct": 18, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "3dmakerpro-seal-lite-3d-scanner", "checked": 9, "correct": 9, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "electric-cooler-with-wheels-battery-runtime", "checked": 20, "correct": 15, "wrong": 4, "inconsistent": 1, "cnv": 0, "pick": 0},
 {"page": "litime-48v-100ah-golf-cart-bluetooth", "checked": 15, "correct": 8, "wrong": 3, "inconsistent": 4, "cnv": 0, "pick": 0}
],
 "findings": [
 {"page": "litime-48v-100ah-golf-cart-bluetooth", "verdict": "wrong", "where": "code block", "quote": "DEALECTRIC8 — 8% off at LiTime's store", "store": "LiTime checkout: subtotal $900.00 after automatic CHRISTMAS POWER SALE – 10%OFF; order discount DEALECTRIC8 −$90.00 (10%), litime.com/cart/44768227786972:1?discount=DEALECTRIC8", "read_utc": "04:36", "fix": "DEALECTRIC8 — 10% off the sale price at LiTime's store (cart, 2026-12-21)"},
 {"page": "litime-48v-100ah-golf-cart-bluetooth", "verdict": "inconsistent", "where": "code block", "quote": "Saving on this product: $90. Store price $999.99, verified 2026-12-20; $810 after the code", "store": "$999.99 − $90 = $909.99; the $810 comes from the $900.00 automatic-sale price minus $90", "read_utc": "04:36", "fix": "Store price $999.99; the cart's automatic Christmas Power Sale takes it to $900.00 and the code takes $90 more: $810 after the code"},
 {"page": "litime-48v-100ah-golf-cart-bluetooth", "verdict": "wrong", "where": "code block", "quote": "took $90 off this product at $999.99", "store": "DEALECTRIC8 took $90.00 off at $900.00 (after the automatic 10% sale)", "read_utc": "04:36", "fix": "took $90 off this product at its $900.00 sale price"},
 {"page": "litime-48v-100ah-golf-cart-bluetooth", "verdict": "inconsistent", "where": "header prose", "quote": "on 2026-12-10 the cart's automatic discount, Christmas Power Sale – 10%OFF, brought it to $846.00 with no code needed", "store": "10% line sale alone gives $900.00; $846.00 needs the second automatic order discount CHRISTMAS POWER SALE — 6% OFF WITH $799 PURCHASE", "read_utc": "04:32", "fix": "on 2026-12-21 the cart's two automatic Christmas Power Sale discounts (10% off, then 6% off orders over $799) brought it to $846.00 with no code"},
 {"page": "litime-48v-100ah-golf-cart-bluetooth", "verdict": "inconsistent", "where": "caveat", "quote": "On 2026-12-10 the cart applied one automatic discount, Christmas Power Sale – 10%OFF (no code needed), for a total of $846.00", "store": "two automatic discounts (10% line, 6% order over $799) make $846.00; 10% alone is $900.00", "read_utc": "04:32", "fix": "On 2026-12-21 the cart applied two automatic discounts (Christmas Power Sale 10% off, then 6% off orders over $799) for $846.00"},
 {"page": "litime-48v-100ah-golf-cart-bluetooth", "verdict": "inconsistent", "where": "caveat", "quote": "In the 2026-12-07 cart test, no LiTime discount code applied to this battery.", "store": "DEALECTRIC8 applied in today's checkout (−$90.00); the page's own code block says last passed 2026-12-21", "read_utc": "04:36", "fix": "DEALECTRIC8 applies on top of the automatic sale (cart, 2026-12-21)"},
 {"page": "litime-48v-100ah-golf-cart-bluetooth", "verdict": "wrong", "where": "who it's for", "quote": "Vatrer's 48V 105Ah Club Car kit ($1,499.99 with charger at Vatrer, checked 2026-11-21)", "store": "Vatrer 48V 105Ah Club Car, 1 pack + 58.4V 18A charger + LCD: $1,659.99, vatrerpower.com/products/vatrer-48v-105ah-club-car-golf-cart-batteries", "read_utc": "04:46", "fix": "Vatrer's 48V 105Ah Club Car kit ($1,659.99 with charger at Vatrer, checked 2026-12-21)"},
 {"page": "electric-cooler-with-wheels-battery-runtime", "verdict": "inconsistent", "where": "table row", "quote": "Koolatron W65 Kargo Wheeler 31L (33 qt) Cooler/Warmer", "store": "name links koolatron.com W65 ($239.88) while the row quotes $191.75 on Amazon (B00267SQVK $191.75, Koolatron Corporation)", "read_utc": "04:38", "fix": "link the name to the Amazon listing, or show $239.88 at Koolatron beside the Koolatron link"},
 {"page": "electric-cooler-with-wheels-battery-runtime", "verdict": "wrong", "where": "prose", "quote": "A second 288 Wh pack ($359.99, fits the EverFrost 2 40L and 58L only", "store": "Anker SOLIX EverFrost 2 Removable Battery: Sold Out, Notify Me, no price, ankersolix.com/products/everfrost-2-removable-battery-for-42-qt-61-qt-portable-refrigerator", "read_utc": "04:45", "fix": "A second 288 Wh pack (sold out at Anker on 2026-12-21; fits the EverFrost 2 40L and 58L only"},
 {"page": "electric-cooler-with-wheels-battery-runtime", "verdict": "wrong", "where": "sources", "quote": "EverFrost 2 add-on battery: $359.99, 288 Wh, fits the 40L/58L, not the first-generation EverFrost (read 2026-11-14)", "store": "link us.ankersolix.com/products/everfrost-2-removable-battery-for-40l-58l-electric-cooler-add-on redirects to a 404 Not Found page", "read_utc": "04:26", "fix": "link https://www.ankersolix.com/products/everfrost-2-removable-battery-for-42-qt-61-qt-portable-refrigerator; sold out (read 2026-12-21)"},
 {"page": "electric-cooler-with-wheels-battery-runtime", "verdict": "wrong", "where": "sources", "quote": "battery bundle $1,159.99 (read 2026-11-14)", "store": "no EverFrost 2 40L + battery bundle on ankersolix.com (product page offers only the 1-battery cooler at $799.99; search shows S2000 and C1000 bundles only); the battery is sold out", "read_utc": "04:44", "fix": "drop the bundle price"},
 {"page": "electric-cooler-with-wheels-battery-runtime", "verdict": "wrong", "where": "prose", "quote": "BODEGACOOLER's $269.99 40 qt dual-compartment model", "store": "bodegacooler.com 12-volt-car-refrigerator-dual-zone-with-wheels, 40QT variant $449.99", "read_utc": "04:25", "fix": "BODEGACOOLER's 40 qt dual-compartment model ($449.99, read 2026-12-21)"},
 {"page": "best-nas-for-nextcloud-self-hosted-cloud", "verdict": "pick", "where": "header", "quote": "Pick: UGREEN NASync DXP4800 Plus: $619.99 on ai.ugreen.com (checked 2026-12-20)", "store": "ai.ugreen.com DXP4800 Plus: all variants Sold out, EMAIL ME WHEN AVAILABLE; no other seller linked", "read_utc": "04:28", "fix": "Pick: UGREEN NASync DXP4800 Plus: sold out at ai.ugreen.com (read 2026-12-21; last price $619.99), with an in-stock pick or alternative named"},
 {"page": "best-nas-for-nextcloud-self-hosted-cloud", "verdict": "inconsistent", "where": "table row", "quote": "TerraMaster F4-424 Pro", "store": "name links terra-master.com ($859.99) while the row quotes $859.99 on Amazon", "read_utc": "04:38", "fix": "link the name to the Amazon listing, or say $859.99 at TerraMaster and on Amazon"},
 {"page": "best-nas-for-nextcloud-self-hosted-cloud", "verdict": "wrong", "where": "table row", "quote": "unavailable on Amazon (read 2026-12-20)", "store": "Amazon B0F43SZHWV Synology DS925+: $886.00, Shipper/Seller Holiday Electronics Deal, Only 15 left in stock", "read_utc": "04:39", "fix": "not sold by Amazon.com (read 2026-12-21); new from $886.00 (Holiday Electronics Deal) on Amazon"},
 {"page": "best-nas-for-nextcloud-self-hosted-cloud", "verdict": "wrong", "where": "use table", "quote": "Synology DS925+ (sold out, read 2026-12-20)", "store": "Amazon B0F43SZHWV $886.00 from Holiday Electronics Deal, in stock", "read_utc": "04:39", "fix": "Synology DS925+ ($886.00 from a third-party seller on Amazon, read 2026-12-21)"},
 {"page": "best-nas-for-nextcloud-self-hosted-cloud", "verdict": "wrong", "where": "prose", "quote": "is listed at $1,184.99 as a special order at", "store": "Central Computer search for D4ES03: No exact results found", "read_utc": "04:41", "fix": "drop the Central Computer price or cite a seller that lists D4ES03-16G"},
 {"page": "hall-effect-keyboard-with-screen", "verdict": "wrong", "where": "short answer", "quote": "Of the in-stock Hall effect magnetic keyboards we checked, the Corsair Vanguard Pro 96 has the biggest built-in screen diagonal", "store": "Turtle Beach Command Series KB7 (4.3-in touchscreen, named on the page) in stock at turtlebeach.com, $199.99, ships in 1-3 business days", "read_utc": "04:41", "fix": "The Turtle Beach KB7 has the biggest screen (4.3-inch, $199.99 at Turtle Beach, in stock 2026-12-21); among the rest, the Corsair Vanguard Pro 96 has the biggest"},
 {"page": "hall-effect-keyboard-with-screen", "verdict": "wrong", "where": "prose / sources", "quote": "Turtle Beach listed it at $149.99 on 2026-12-01, but the page read 'This product is currently Not in stock.'", "store": "turtlebeach.com KB7: $199.99, ADD TO CART, Estimated in 1-3 Business Days", "read_utc": "04:41", "fix": "Turtle Beach lists it at $199.99, in stock (read 2026-12-21)"},
 {"page": "hall-effect-keyboard-with-screen", "verdict": "wrong", "where": "prose", "quote": "$90 through our link with code GK001", "store": "GK001 on TK75 TMR: −$4.99, total $95.00; GK10 gives $90.00", "read_utc": "04:35", "fix": "$90 through our link with code GK10"},
 {"page": "hall-effect-keyboard-with-screen", "verdict": "wrong", "where": "prose", "quote": "Corsair listed the Vanguard Pro 96 at $229.99 in its US store on 2026-12-01.", "store": "corsair.com Vanguard Pro 96: current price $149.99, original $229.99", "read_utc": "04:40", "fix": "Corsair's US store also has it at $149.99 (list $229.99, read 2026-12-21)"},
 {"page": "hall-effect-keyboard-with-screen", "verdict": "inconsistent", "where": "table row", "quote": "ASUS ROG Azoth 96 HE", "store": "name links rog.asus.com (ASUS Store Price $259.99) while the row quotes $234.99 on Amazon", "read_utc": "04:41", "fix": "link the name to the Amazon listing, or show $259.99 at ASUS beside that link"},
 {"page": "does-8k-polling-rate-keyboard-have-lower-latency", "verdict": "wrong", "where": "use table", "quote": "Cheapest tri-mode board at Gamakay", "store": "Gamakay TK101 98% Wireless (Tri-mode connection) $47.99 in stock (White & Gray / Saturn); NS68 Tri-mode $39.99 sold out; NS75 is $69.99", "read_utc": "04:46", "fix": "Cheapest in-stock tri-mode Hall effect board at Gamakay"}
]}
```
