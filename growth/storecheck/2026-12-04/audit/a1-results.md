# Blind audit a1 — 2026-12-04

Auditor a1. Pages fetched from dealectric.com with curl at 18:42 UTC; store reads between 18:46 and 19:32 UTC on 2026-12-04. Stores were read directly (curl where the store allowed it, otherwise one background tab at a time in the agent's Chrome); no /go/ link was opened or followed (redirect targets were read with the link-check bot user agent), and Amazon listings were opened without the tag. Codes were tested through cart links to the store's checkout; nothing was ordered and no details were entered.

Verdicts: correct / wrong / inconsistent (internally inconsistent) / cnv (could not verify). One row per distinct claim per page; a fact repeated in several places on a page is one row with its places listed.


## qi2-car-charger-that-keeps-iphone-cool

https://dealectric.com/qi2-car-charger-that-keeps-iphone-cool — "Which Qi2 magnetic car charger keeps an iPhone cool and charging at full speed? (2026)"

Checked 21: 19 correct, 1 wrong, 1 inconsistent, 0 could not verify; pick problems: 0.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | ESR OmniLock CryoBoost 25W: $62.99 on esrtech.com | header Pick, table row, best-fit table, per-watt line | esrtech.com buy box $62.99 (was $74.99), Add to cart, 19:01 | correct |
| 2 | $51.66 through this link (discount attached by the link, comes off at checkout; tested 2026-12-04) | header Pick, table row, best-fit table | checkout with DEALECTRIC18: subtotal $62.99, order discount DEALECTRIC18 −$11.33, $51.66 before tax, 19:12 | correct |
| 3 | link /go/esr-omnilock-qi2-25w-cryoboost-car-charger | header, table row, best-fit table | 302 → tkqlhce (CJ) → esrtech.com/discount/DEALECTRIC18?redirect=/products/black-omnilock-magnetic-qi2-25w-air-vent-car-mount-charger = offers.json merchant_url; lands on "OmniLock Magnetic Car Charger (25W, CryoBoost, Air Vent) - Black" | correct |
| 4 | name link ESR OmniLock CryoBoost 25W → /esr-omnilock-qi2-25w-cryoboost-car-charger | table row | 200, Dealectric product page for the same model | correct |
| 5 | UGREEN MagFlow Pro Qi2 25W Car Charger with Cooling: $33.24 on us.ugreen.com, 2026-12-04 | table row, prose "($33.24: …)" | us.ugreen.com buy box $33.24 (was $49.99); checkout subtotal $33.24, 19:13 | correct |
| 6 | link /go/ugreen-magflow-pro-qi2-25w-car-charger-cooling | table row, prose | 302 → awin → us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-car-charger = merchant_url; lands on "UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling", Add to Cart | correct |
| 7 | name link UGREEN MagFlow Pro → /ugreen-magflow-pro-qi2-25w-car-charger-cooling | table row | 200, same model | correct |
| 8 | UGREEN MagFlow 25W Car Charger (no fan): $39.99 on us.ugreen.com, 2026-12-04 | table row, per-watt line | buy box $39.99 at 18:59; the same buy box prints "Save 27% · Code: UL55967", which takes $11.00 off at checkout: $28.99 (19:12) | correct |
| 9 | link /go/ugreen-magflow-25w-magnetic-car-charger | table row | 302 → awin → us.ugreen.com/products/25w-magnetic-car-charger = merchant_url; lands on "UGREEN MagFlow Magnetic Wireless Car Charger 25W (MagSafe compatible)" | correct |
| 10 | name link UGREEN MagFlow 25W → /ugreen-magflow-25w-magnetic-car-charger | table row | 200, same model | correct |
| 11 | Anker Prime Wireless Car Charger AirCool (A2933): $89.99 (maker, 2026-11-13); "$89.99 on anker.com today"; "costs the most here" | table row, Not recommended, per-watt line | anker.com $89.99, "In Stock—Estimated delivery in 3 - 7 business days", 18:52; dearest of the four rows ($62.99, $33.24, $39.99) | correct |
| 12 | link anker.com/products/a2933-anker-prime-25w-qi2-wireless-car-charger | table row (name and "Anker's page") | lands on "Anker Prime Qi2 25W Wireless Car Charger (MagGo, Air Cool, Pad)" on anker.com US, the store the row quotes | correct |
| 13 | Price per watt: ESR $62.99 ÷ 19.1 W = $3.30/W; UGREEN MagFlow $39.99 ÷ 13.5 W = $2.96/W; Anker $89.99 ÷ 11.7 W = $7.69/W | prose | 3.298, 2.962, 7.691: arithmetic holds at the listed prices | correct |
| 14 | ESR HaloLock CryoBoost 15 W: $39.99 on esrtech.com, $32.80 through this link | best-fit table | esrtech.com $39.99 (was $59.99) 19:00; checkout with DEALECTRIC18: −$7.19, $32.80 before tax, 19:12 | correct |
| 15 | link /go/esr-halolock-15w-wireless-car-charger-cryoboost | best-fit table | 302 → CJ → esrtech.com/discount/DEALECTRIC18?redirect=/products/15w-wireless-car-charger-with-cryoboost-halolock = merchant_url; lands on "15W Wireless Car Charger with CryoBoost (HaloLock) - Black" | correct |
| 16 | wording of the 15 W cell: "…the ESR HaloLock CryoBoost, $39.99 at ESR today ESR 15W car charger ($39.99 on esrtech.com, $32.80 through this link…" | best-fit table, third row | the price is said twice and the brand three times in one cell | inconsistent |
| 17 | Sources: ESR OmniLock price $62.99 on 2026-11-13 | sources | still $62.99 | correct |
| 18 | Sources: UGREEN MagFlow Pro car charger price $49.99 on 2026-11-13 | sources | us.ugreen.com now $33.24 ($49.99 is the struck-through price); the table on the same page says $33.24 | wrong |
| 19 | Sources: UGREEN MagFlow 25W car charger price $39.99 on 2026-11-13 | sources | still $39.99 listed | correct |
| 20 | Sources: Anker A2933 price $89.99 | sources | still $89.99 | correct |
| 21 | Sources: ESR HaloLock CryoBoost 15 W car charger price $39.99 on 2026-11-13 | sources | still $39.99 | correct |

### Findings (2)

1. **internally inconsistent** — best-fit table, row "iPhone 15 and earlier, 17e (15 W)"
   - Page text: "A cooled 15 W mount such as the ESR HaloLock CryoBoost, $39.99 at ESR today ESR 15W car charger ($39.99 on esrtech.com, $32.80 through this link"
   - Store now: esrtech.com: 15W Wireless Car Charger with CryoBoost (HaloLock) - Black, $39.99; $32.80 at checkout with DEALECTRIC18 (https://www.esrtech.com/products/15w-wireless-car-charger-with-cryoboost-halolock). The figures are right; the cell states the price twice and names ESR three times.
   - Read: 19:12 UTC
   - Corrected wording: A cooled 15 W mount such as the ESR HaloLock CryoBoost ($39.99 on esrtech.com, $32.80 through this link: https://dealectric.com/go/esr-halolock-15w-wireless-car-charger-cryoboost)

2. **wrong** — sources list
   - Page text: "UGREEN MagFlow Pro car charger price $49.99 on 2026-11-13"
   - Store now: us.ugreen.com sells the UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling at $33.24 (struck-through $49.99); checkout subtotal $33.24. https://us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-car-charger. Dated claim (2026-11-13) whose figure no longer holds, and it contradicts the $33.24 in the page's own table.
   - Read: 19:13 UTC
   - Corrected wording: UGREEN MagFlow Pro car charger price $33.24 on 2026-12-04 ($49.99 on 2026-11-13)

Notes:

- Not counted as a claim: ESR's own banner prints "20% off sitewide with code FLC20", which would make the OmniLock $50.39, $1.27 under the page's $51.66 link price (not cart-tested).
- Not counted as a claim: UGREEN prints code UL55967 in the MagFlow 25W buy box; it takes $11.00 off at checkout ($28.99). The page lists the charger at $39.99 with a plain Buy link.


## ecoflow-titan-5000-plus

https://dealectric.com/ecoflow-titan-5000-plus — "EcoFlow TITAN 5000 Plus"

Checked 6: 4 correct, 1 wrong, 0 inconsistent, 1 could not verify; pick problems: 0.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | EcoFlow TITAN 5000 Plus: $3,699 on Amazon (checked 2026-12-04) | title, lead line, price box, Price line | amazon.com/dp/B0HN1WCQNZ buy box $3,699.00, shipper/seller EcoFlow Inc., Add to cart, 19:04 | correct |
| 2 | link amazon.com/dp/B0HN1WCQNZ (lead, Buy line, button) | lead, Buy line, button | opened without the tag: stays on B0HN1WCQNZ, "EF EcoFlow TITAN 5000 Plus Power Station, 5017Wh LFP, 7.2kW Up to 10kW" | correct |
| 3 | Sold on Amazon.com, no code needed; "Discount code: none … any Amazon coupon shows on the Amazon page itself" | price box, Discount code line | no coupon or promo line in the Amazon buy box | correct |
| 4 | structure: "The return policy for this listing could not be read (see unsourced).." | Warranty / Returns line | the page has no "unsourced" section or list to see; the sentence ends with two full stops. Amazon's buy box for this listing reads "Returns: Non-returnable. Transportation of this item is subject to hazardous materials regulation" (19:04) | wrong |
| 5 | Caveat: costs more per Wh than the Jackery Explorer 5000 Plus on Amazon (arithmetic, read 2026-11-15) | caveats | TITAN $3,699.00 ÷ 5,017.6 Wh = $0.737/Wh; Jackery Explorer 5000 Plus (B0DFGLG35L) $3,499.00 ÷ 5,040 Wh = $0.694/Wh, 19:05 | correct |
| 6 | Caveat: costs more per Wh than the Anker SOLIX S5000 on Amazon (arithmetic, read 2026-11-15) | caveats | no Anker SOLIX S5000 listing in Amazon's first results page for "Anker SOLIX S5000 portable power station" (19:19); Anker's own store shows it sold out at $3,599.99 | could not verify |

### Findings (2)

1. **wrong** — Warranty / Returns line under the Buy button
   - Page text: "The return policy for this listing could not be read (see unsourced).."
   - Store now: Nothing on the page is headed or labelled "unsourced", so the pointer leads nowhere, and the sentence ends "..". Amazon's buy box for B0HN1WCQNZ shows the return terms: "Returns: Non-returnable. Transportation of this item is subject to hazardous materials regulation." https://www.amazon.com/dp/B0HN1WCQNZ
   - Read: 19:04 UTC
   - Corrected wording: Returns: Amazon lists this item as non-returnable (hazardous-materials shipping rules), read 2026-12-04.

2. **could not verify** — caveats, first bullet
   - Page text: "Costs more per Wh than the Jackery Explorer 5000 Plus and Anker SOLIX S5000 on Amazon (arithmetic, read 2026-11-15)"
   - Store now: Jackery half holds: Jackery Explorer 5000 Plus $3,499.00 on Amazon (seller Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L) = $0.694/Wh against the TITAN's $0.737/Wh. Anker half could not be verified: the page gives no Amazon listing for the S5000, Amazon's search showed none on its first page, and ankersolix.com lists the S5000 sold out at $3,599.99 ($0.717/Wh).
   - Read: 19:19 UTC
   - Corrected wording: Costs more per Wh than the Jackery Explorer 5000 Plus on Amazon ($3,499 for 5,040 Wh, read 2026-12-04); name the Anker S5000 only with a listing and price that can be read


## best-2000wh-solar-generator-kit-with-panels

https://dealectric.com/best-2000wh-solar-generator-kit-with-panels — "Best 2,000 Wh solar generator kits with panels included (2026)"

Checked 42: 41 correct, 1 wrong, 0 inconsistent, 0 could not verify; pick problems: 0.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | ALLPOWERS R2500 V2 + SP037 400 W: $1,038.05 on iallpowers.com | header Pick, short answer, table row, use table, prose | iallpowers.com variant "R2500 V2 + SP037 Solar Panel 400W" $1,038.05, 18:52 | correct |
| 2 | pre-order, ships Dec 11 ("dispatches from Dec 11") | header, short answer, table row, prose, use table, sources | store: PRE-ORDER, "R2500 V2 · Estimated dispatch: from Dec 11, 2026"; checkout accepts the item (19:23) | correct |
| 3 | "5% off at checkout in ALLPOWERS's Black Friday sale" / "ALLPOWERS's Black Friday sale takes 5% off at checkout by itself ($986.15)" | header Pick, table row | checkout with no code: subtotal $1,038.05, order discount "WELCOME OFFER – 5% OFF YOUR FIRST ORDER" −$51.90, total $986.15 (19:09 and 19:27). The figure holds; the checkout names the line a first-order offer, and the store's Black Friday page lists 5% off $1,000+ | correct |
| 4 | $913.49 through this link (discount applied by the link; tested 2026-12-04) | header, table row, use table | checkout with APBF12: −$124.56, total $913.49 (19:09, 19:23) | correct |
| 5 | link /go/allpowers-r2500-v2-sp037-solar-kit | header, table row, use table | 302 → CJ → iallpowers.com/discount/APBF12?redirect=/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818614425 = merchant_url; that variant is the one-panel kit | correct |
| 6 | name link ALLPOWERS R2500 V2 + SP037 400 W → /allpowers-r2500-v2-sp037-solar-kit | table row | 200, same kit | correct |
| 7 | panel cost $0.97/W ($1,038.05 − $649) and $0.54/Wh | short answer, table row, prose | (1038.05 − 649) ÷ 400 = 0.973; 1038.05 ÷ 1920 = 0.541; bare R2500 V2 is $649 today | correct |
| 8 | bare R2500 V2 $649, pre-order with estimated dispatch from Dec 4, 2026 | prose, sources | iallpowers.com "R2500 v2" $649.00, PRE-ORDER, "Estimated dispatch: from Dec 4, 2026", 18:52 | correct |
| 9 | BLUETTI Elite 200 V2 + 200 W: $1,199 on bluettipower.com | table row, prose, sources | bluettipower.com "BLUETTI Elite 200 V2+200W Solar" $1,199.00, 18:50 | correct |
| 10 | Elite 200 V2 + 200 W: pre-order, ships Jan 19; "Checked Dec 4: the 200 W panel ships Jan 19" | table row, alternative line | store: "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)" and, on this option, "*200W panel ships from 1.19" | correct |
| 11 | $1,139.05 through this link (Elite 200 V2 + 200 W) | table row | checkout: DEALECTRIC (−$59.95), $1,139.05 before tax, 19:11 | correct |
| 12 | link /go/bluetti-elite-200-v2-200w-solar-kit | table row | 302 → awin → bluettipower.com/cart/46645791162587:1?discount=DEALECTRIC; that variant is "BLUETTI Elite 200 V2+200W Solar" (the merchant_url product) | correct |
| 13 | name link BLUETTI Elite 200 V2 + 200 W → /bluetti-elite-200-v2-200w-solar-kit | table row | 200, same kit | correct |
| 14 | $1.25/W ($1,199 − $949) and $0.58/Wh; bare Elite 200 V2 $949 | table row, prose, sources | bare Elite 200 V2 $949.00 today; 250 ÷ 200 = 1.25; 1199 ÷ 2073.6 = 0.578 | correct |
| 15 | alternative under the 200 W row: Growatt INFINITY 2000 PRO + 1× 200 W kit, ships now, $1,048, "$151 less" | alternative line, prose ("What ships when", ALLPOWERS paragraph, use table) | growattportable.com variant "INFINITY 2000 PRO + 1*200W Solar Panel" $1,048.00, available, ADD TO CART, no ship notice, 18:56; 1,199 − 1,048 = 151; 1,048 − 1,038.05 = 9.95 | correct |
| 16 | link /go/growatt-infinity-2000-pro-1-200-w-solar-panel | alternative line | 302 → awin → growattportable.com/products/growatt-infinity-2000-pro-portable-power-station?variant=46404481253563 = merchant_url; that variant is the 1 × 200 W kit | correct |
| 17 | BLUETTI Elite 200 V2 + 2 × 200 W: $1,499 on bluettipower.com | table row, use table, prose, sources | bluettipower.com "BLUETTI Elite 200 V2+2*200W Solar" $1,499.00, 18:46 | correct |
| 18 | Elite 200 V2 + 2 × 200 W: pre-order, ships Jan 19; "the 200 W panel set ships Jan 19"; "the 200 W panels ship Jan 19, 2027" | table row, alternative line, use table | store: station early January; "*200W panel ships from 1.19"; SP200L page: "expected to ship on Jan. 19 for orders placed on or after Nov. 26 (PST)" | correct |
| 19 | $1,424.05 through this link (Elite 200 V2 + 2 × 200 W) | table row, use table | checkout: DEALECTRIC (−$74.95), $1,424.05 before tax, 19:11 | correct |
| 20 | link /go/bluetti-elite-200-v2-2x200w-solar-kit | table row, use table | 302 → awin → bluettipower.com/cart/46252055363803:1?discount=DEALECTRIC; that variant is "BLUETTI Elite 200 V2+2*200W Solar" | correct |
| 21 | name link BLUETTI Elite 200 V2 + 2 × 200 W → /bluetti-elite-200-v2-2x200w-solar-kit | table row | 200, same kit | correct |
| 22 | $1.38/W ($1,499 − $949) and $0.72/Wh | table row, prose | 550 ÷ 400 = 1.375; 1499 ÷ 2073.6 = 0.723 | correct |
| 23 | alternative under the 2 × 200 W and Growatt rows: Growatt INFINITY 2000 PRO + 3 × 200 W kit, ships now, $1,349 | two alternative lines | growattportable.com variant "INFINITY 2000 PRO + 3*200W Solar Panel" $1,349.00, available, ADD TO CART, 19:01 | correct |
| 24 | link /go/growatt-infinity-2000-pro-3x200w-solar-kit | two alternative lines | 302 → awin → …?variant=46405190582459 = merchant_url; that variant is the 3 × 200 W kit | correct |
| 25 | Growatt INFINITY 2000 PRO + 2 × 200 W: $1,199 (sold out; last listed price); bare station $799 | table row, prose, use table, sources | variant "INFINITY 2000 PRO + 2*200W Solar Panel" $1,199.00, SOLD OUT; bare $799.00, ADD TO CART, 19:01 | correct |
| 26 | link /go/growatt-infinity-2000-pro-2x200w-solar-kit | table row | 302 → awin → …?variant=46404481286331 = merchant_url; the 2 × 200 W kit, shown SOLD OUT by the store and by the page | correct |
| 27 | name link Growatt INFINITY 2000 PRO + 2 × 200 W → /growatt-infinity-2000-pro-2x200w-solar-kit | table row | 200, same kit | correct |
| 28 | Growatt $1.00/W ($1,199 − $799) and $0.59/Wh | table row, prose | 400 ÷ 400 = 1.00; 1199 ÷ 2048 = 0.585 | correct |
| 29 | Jackery Solar Generator 2000 v2 (2 × SolarSaga 200 W): $1,649 with Dune White panels, in stock; standard-panel option sold out | table row, prose, use table, sources | jackery.com: "Explorer 2000 v2 + SolarSaga 200W(Dune White) x 2" $1,649.00 (no stock notice); "Explorer 2000 v2 + SolarSaga 200W x 2" $1,649.00 Sold Out, 18:52 | correct |
| 30 | link jackery.com/products/jackery-solar-generator-2000-v2 (name and "Jackery's page") | table row | lands on Jackery's US "Jackery Solar Generator 2000 v2" page, the store the row quotes | correct |
| 31 | Jackery $1.63/W ($1,649 − $999) and $0.81/Wh; bare Explorer 2000 v2 $999, in stock | table row, prose, sources | bare $999.00, Add to cart; 650 ÷ 400 = 1.625; 1649 ÷ 2042 = 0.808 | correct |
| 32 | Jackery 2 × 100 W Air kit: $1,379, pre-order, ships by Feb. 1; $1.90/W; "$340.95 more than the ALLPOWERS kit" | prose, Not recommended, sources | jackery.com "Explorer 2000 v2 + 100W air x2" $1,379.00; "Bundles with 100Wair: Pre-order · Ships by Feb. 1"; 380 ÷ 200 = 1.90; 1379 − 1038.05 = 340.95 | correct |
| 33 | "of the five kits in the table's rows, only the Jackery kit ships now from its maker" | prose "What ships when" | ALLPOWERS pre-order (Dec 11), BLUETTI ×2 pre-order (Jan 19), Growatt 2 × 200 W sold out, Jackery Dune White kit orderable with no notice | correct |
| 34 | structure: Growatt 1 × 200 W kit "shown as the alternative under the BLUETTI Elite 200 V2 + 200 W row"; 3 × 200 W kit "as an alternative under the Growatt row" | prose, use table | both alternative lines sit under those rows | correct |
| 35 | BLUETTI: Elite 200 V2 ships in early January for orders on or after Nov. 17; its 200 W panel ships Jan 19, 2027 for orders on or after Nov. 26 | prose, sources | both notices on bluettipower.com today, same wording | correct |
| 36 | EcoFlow DELTA 2 Max + 2 × 220 W kit "still sold out"; $1,579; 2 × 100 W rigid kit $1,369, ships within 1 week | prose, sources | us.ecoflow.com: "With 2 × 220W Solar Panel - Sold out", $1,579 in the variant data; "With 2 x 100W Rigid Solar Panel" $1,369.00, "Ships Within 1 Week", 18:52 | correct |
| 37 | ALLPOWERS parts: $649 + $379.05 = $1,028.05, $10 less than the kit; SP037 alone $379.05, pre-order, dispatch from Dec 7 | prose, sources | SP037 flash-deal listing $379.05, PRE-ORDER, "Estimated dispatch: from Dec 7, 2026", 19:18; arithmetic holds | correct |
| 38 | ALLPOWERS R2500 V2 + 600 W kit: $1,228.05, "$190 more", $0.97/W, $0.64/Wh, pre-order with dispatch from Dec 11 | prose, sources | iallpowers.com $1,228.05, PRE-ORDER, "R2500 V2 · Estimated dispatch: from Dec 11, 2026", 18:52; 579.05 ÷ 600 = 0.965; 1228.05 ÷ 1920 = 0.640 | correct |
| 39 | BLUETTI SP200L $399 on its own; "two would be $798, $248 more than the 2 × 200 W kit charges for them" | prose, sources | bluettipower.com 200W panel $399.00, 2 × $798.00; 798 − 550 = 248 | correct |
| 40 | Sources: bare Elite 200 V2 $949; code DEALECTRIC takes 5% off, $47.45, for $901.55 | sources | $949.00 today; 5% = $47.45; DEALECTRIC accepted at BLUETTI's checkout today on nine other items | correct |
| 41 | superlative: "The lowest price for a 2 kWh-class kit with 400 W of panels" = ALLPOWERS R2500 V2 + SP037 at $1,038.05 | use table, first row | counterexample in Dealectric's own catalog and on the same store: ALLPOWERS R2500 V2 + 2× SE200 200 W kit (same 1,920 Wh station, 400 W of panels) $1,018.10 on iallpowers.com, pre-order with the same Dec 11 dispatch; $895.93 with APBF12 at checkout | wrong |
| 42 | superlative: Jackery Air kit is "the dearest panel watt on this page" ($1.90/W) | Not recommended | page figures: 0.97, 1.00, 1.25, 1.38, 1.63, 1.90 | correct |

### Findings (1)

1. **wrong** — use table ("If you want"), first row
   - Page text: "The lowest price for a 2 kWh-class kit with 400 W of panels"
   - Store now: ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit (offers.json id allpowers-r2500-v2-2x-se200-solar-kit): $1,018.10 on iallpowers.com, variant "R2500 v2 + 2 x SE200 Foldable Panel", PRE-ORDER, "Estimated dispatch: from Dec 11, 2026"; $895.93 at checkout with APBF12. Same 1,920 Wh station with 2 × 200 W = 400 W of panels, $19.95 below the $1,038.05 pick ($17.56 below after the code). https://iallpowers.com/products/allpowers-r2500-v2-200w-solar-panel-2500w-solar-generator-kit?variant=48908282331289
   - Read: 19:22 UTC
   - Corrected wording: The lowest price on this page for a 2 kWh-class kit with one 400 W panel (ALLPOWERS also sells the same station with two 200 W SE200 panels for $1,018.10)

Notes:

- Not counted (a spec): the ALLPOWERS listing the page cites for the SP037 on its own is now titled "Flash Deal-ALLPOWERS SP037 Monocrystalline Portable Solar Panel 400W"; the page calls the SP037 polycrystalline and builds its 55% output caveat on that.


## 1000wh-power-station-with-400w-solar-panel-bundle

https://dealectric.com/1000wh-power-station-with-400w-solar-panel-bundle — "1,000 Wh power stations sold with a 400 W solar panel (2026)"

Checked 28: 22 correct, 3 wrong, 1 inconsistent, 2 could not verify; pick problems: 1.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com | header Pick, short answer, table row, use table, sources | product page $698.00 (18:51, 19:20) | correct |
| 2 | P1800 + SP037: pre-order, ships Dec 7; "arrives in December"; "delivered in December" | header Pick, short answer, table row, use table, prose, sources | iallpowers.com checkout for variant 48279304044697 ("P1800 + 1x SP037"): "Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026" and an Add to cart button, and the variant data says available. | wrong |
| 3 | "5% off a first order at ALLPOWERS's checkout by itself ($663.10), which a code replaces" | header Pick, table row | cannot reach a total: the checkout removes the kit as sold out. (On other ALLPOWERS items the no-code line is "WELCOME OFFER – 5% OFF YOUR FIRST ORDER", and a code replaces it.) | could not verify |
| 4 | $628.20 through this link / "$628.20 with code DEALECTRIC10" | header, short answer, table row, use table, alternative line | cannot reach a total: checkout with DEALECTRIC10 removes the kit as sold out (19:10, 19:25, 19:29). DEALECTRIC10 itself works on 21 other ALLPOWERS items today | could not verify |
| 5 | link /go/allpowers-p1800-sp037-solar-kit | header, short answer, table row, use table, alternative line | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel = merchant_url; lands on the right kit (which then cannot be checked out) | correct |
| 6 | name link ALLPOWERS P1800 + SP037 400 W → /allpowers-p1800-sp037-solar-kit | table row | 200, same kit | correct |
| 7 | superlative: P1800 kit is "the lowest outlay for 1 kWh + 400 W on this page" | short answer, use table | $698 against $1,232, $1,168 and $1,043.10 on the page (the kit itself fails at checkout, see the stock finding) | correct |
| 8 | BLUETTI AC180 + 2 × 200 W: $1,232 on bluettipower.com | table row, prose, sources | bluettipower.com variant "AC180+2*200W Solar \| 1800W,1152Wh,400W Solar Kit" US$1,232.00, 19:13 | correct |
| 9 | AC180 + 2 × 200 W: pre-order, ships Jan 20, the date given for the 200 W panel | short answer, table row, use table, sources | store: "AC180 ships from 12.24. 200W and 350W Solar Panel ships from 1.20. All others ship as normal." | correct |
| 10 | link /go/bluetti-ac180-2x200w-solar-kit | table row | 302 → awin → bluettipower.com/cart/45791800885467:1; that variant is the AC180 + 2 × 200 W kit | correct |
| 11 | name link BLUETTI AC180 + 2 × 200 W → /bluetti-ac180-2x200w-solar-kit | table row | 200, same kit | correct |
| 12 | ALLPOWERS S2000 Pro + SP037 400 W: $1,043.10 on iallpowers.com; pre-order, ships Dec 7 | table row, use table, prose, sources | iallpowers.com $1,043.10, PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026", 18:54; checkout accepts it | correct |
| 13 | "ALLPOWERS's Black Friday sale takes 5% off at checkout by itself ($990.95)" (S2000 Pro kit) | table row | checkout with no code: "WELCOME OFFER – 5% OFF YOUR FIRST ORDER" −$52.15, total $990.95 (19:26). The figure holds, but the row two lines up calls the same checkout line "5% off a first order" | inconsistent |
| 14 | $917.93 through this link (S2000 Pro + SP037) | table row, use table | checkout with APBF12: −$125.17, total $917.93 (19:10, 19:22) | correct |
| 15 | link /go/allpowers-s2000-pro-sp037-solar-kit | table row, use table | 302 → CJ → iallpowers.com/discount/APBF12?redirect=/products/allpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w-solar-panel = merchant_url | correct |
| 16 | name link ALLPOWERS S2000 Pro + SP037 400 W → /allpowers-s2000-pro-sp037-solar-kit | table row | 200, same kit | correct |
| 17 | BLUETTI AC180 + 200 W kit: $769 on bluettipower.com; pre-order, ships Jan 20 | table row, prose | variant "AC180+200W Solar" $769.00; "200W and 350W Solar Panel ships from 1.20" | correct |
| 18 | $730.55 through this link (AC180 + 200 W) | table row, prose | checkout: DEALECTRIC (−$38.45), $730.55 before tax, 19:11 | correct |
| 19 | link /go/bluetti-ac180-200w-solar-kit | table row, prose | 302 → awin → bluettipower.com/cart/45427542491355:1?discount=DEALECTRIC; that variant is "AC180+200W Solar" | correct |
| 20 | name link "BLUETTI AC180 + 200 W kit, plus a second SP200L" → /bluetti-ac180-200w-solar-kit | table row | 200, the AC180 + 200 W kit page | correct |
| 21 | "add a $399 SP200L (read 2026-11-18) for 400 W ($1,168 total)" | table row, prose, sources | SP200L $399.00 today; 769 + 399 = 1,168 | correct |
| 22 | alternative line: "Close match that ships sooner (Dec 7): ALLPOWERS P1800 + SP037 400 W Solar Generator Kit … $628.20 with code DEALECTRIC10" | alternative line under the BLUETTI AC180 + 200 W row | iallpowers.com checkout for variant 48279304044697 ("P1800 + 1x SP037"): "Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026" and an Add to cart button, and the variant data says available. | wrong |
| 23 | Cost per delivered Wh: $1,232 ÷ 980 = $1.26; $1,168 ÷ 980 = $1.19; $1,043.10 ÷ 920 = $1.13 ("the lowest of the three priced above") | prose, use table | 1.257, 1.192, 1.134 | correct |
| 24 | Bundle against parts (BLUETTI): $499 AC180 + 2 × $399 = $1,297, bundle saves $65; $769 + $399 = $1,168, $64 under the bundle | prose, sources | AC180 $499.00 and SP200L $399.00 today; arithmetic holds | correct |
| 25 | Bundle against parts (ALLPOWERS): $439 P1800 + $379.05 SP037 = $818.05, the $698 kit saves $120.05; SP037 alone is a pre-order shipping Dec 7 | prose, use table, sources | P1800 $439.00 (18:51), SP037 $379.05, PRE-ORDER, dispatch from Dec 7; arithmetic holds | correct |
| 26 | The Anker kit: "Anker's US page lists the C1000 Gen 2 + 400 W bifacial bundle as shipping from early December, but showed no price on 2026-11-08" | prose, sources | ankersolix.com/products/c1000-gen2 today: one option only (the station, $699.99, "Go Without Solar"), and "Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks." (18:59) | wrong |
| 27 | Sources: AC180 $499 (read 2026-12-01); AC180 + 200W kit $769; both kits listed as shipping Jan 20, 2027 | sources | all three hold today | correct |
| 28 | Sources: ALLPOWERS P1800 alone $439; SP037 400 W $379.05, pre-order shipping Dec 7; S2000 Pro + SP037 kit $1,043.10, pre-order shipping Dec 7 | sources | all hold today | correct |

### Findings (7)

1. **wrong** — header Pick line; table row "ALLPOWERS P1800 + SP037 400 W"; short answer; use table row "Lowest outlay…"
   - Page text: "ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com, 5% off a first order at ALLPOWERS's checkout by itself ($663.10), which a code replaces, $628.20 through this link; pre-order, ships Dec 7"
   - Store now: iallpowers.com checkout for variant 48279304044697 ("P1800 + 1x SP037"): "Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026" and an Add to cart button, and the variant data says available. https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel
   - Read: 19:29 UTC
   - Corrected wording: ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com; the product page takes it as a pre-order (dispatch from Dec 7) but ALLPOWERS's checkout rejects it as sold out (checked 2026-12-04)

2. **could not verify** — header Pick line; table row "ALLPOWERS P1800 + SP037 400 W"
   - Page text: "5% off a first order at ALLPOWERS's checkout by itself ($663.10), which a code replaces"
   - Store now: The checkout shows no total for this kit: it lists "P1800 + 1x SP037" as SOLD OUT and removes it. 698 × 0.95 = 663.10 is right as arithmetic.
   - Read: 19:27 UTC
   - Corrected wording: Hold the figure until the kit can be checked out again

3. **could not verify** — header Pick line; short answer; table row; alternative line under the BLUETTI AC180 + 200 W row
   - Page text: "$628.20 through this link"
   - Store now: ALLPOWERS's checkout with DEALECTRIC10 shows "P1800 + 1x SP037 — SOLD OUT" and no total. 698 × 0.90 = 628.20 is right as arithmetic, and DEALECTRIC10 took 10% off 21 other ALLPOWERS items at checkout today.
   - Read: 19:29 UTC
   - Corrected wording: Hold the after-code price until the kit can be checked out again

4. **internally inconsistent** — table rows "ALLPOWERS P1800 + SP037 400 W" and "ALLPOWERS S2000 Pro + SP037 400 W"
   - Page text: "ALLPOWERS's Black Friday sale takes 5% off at checkout by itself ($990.95)"
   - Store now: ALLPOWERS's checkout with no code: subtotal $1,043.10, order discount "WELCOME OFFER – 5% OFF YOUR FIRST ORDER" −$52.15, total $990.95. The amount is right. The page describes the same checkout line two ways: "5% off a first order" on the P1800 row and "Black Friday sale" on the S2000 Pro row; the checkout's own name for it is the first-order welcome offer (its Black Friday line reads "SPEND $1,500+ – GET AN EXTRA 7% OFF" and starts at $1,500).
   - Read: 19:26 UTC
   - Corrected wording: ALLPOWERS's checkout takes 5% off a first order by itself ($990.95)

5. **wrong** — alternative line under the table row "BLUETTI AC180 + 200 W kit, plus a second SP200L"
   - Page text: "Close match that ships sooner (Dec 7): ALLPOWERS P1800 + SP037 400 W Solar Generator Kit, same 1,800 W LiFePO4, 1,024 Wh vs 1,152 Wh, 400 W panel vs 200 W, $628.20 with code DEALECTRIC10"
   - Store now: iallpowers.com checkout for variant 48279304044697 ("P1800 + 1x SP037"): "Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026" and an Add to cart button, and the variant data says available.
   - Read: 19:29 UTC
   - Corrected wording: Drop the alternative, or name one that passes checkout (for example ALLPOWERS P1800 + SP039 600 W kit, $798, pre-order with dispatch from Dec 7, $718.20 with DEALECTRIC10 at checkout today)

6. **wrong** — prose, paragraph "The Anker kit."; sources line for ankersolix.com
   - Page text: "Anker's US page lists the C1000 Gen 2 + 400 W bifacial bundle as shipping from early December, but showed no price on 2026-11-08"
   - Store now: ankersolix.com/products/c1000-gen2: the Select Options list shows only "Anker SOLIX C1000 Gen 2 Portable Power Station $699.99"; no 400 W bundle option is offered, and the page says "Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks." Dated claim (2026-11-08) that no longer holds: early December has arrived and the store gives a 5–9 week wait.
   - Read: 18:59 UTC
   - Corrected wording: Anker's US page no longer offers a C1000 Gen 2 + 400 W bundle (2026-12-04); the station alone is $699.99 and all C1000 Gen 2 orders ship within 5–9 weeks

7. **pick problem** — title pick: header Pick line and short answer
   - Page text: "Pick: ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com"
   - Store now: The page links one seller for its pick, iallpowers.com, and that store's checkout rejects the kit: "Out of stock — These items are no longer available and will be removed from your cart. ALLPOWERS 1800W Solar Generator P1800 1024Wh with 400W Solar Panel · P1800 + 1x SP037 · SOLD OUT" (19:10, 19:10, 19:25, 19:27, 19:29). The product page still shows PRE-ORDER with dispatch from Dec 7 and an Add to cart button, and adding to the cart works; only the checkout refuses.
   - Read: 19:29 UTC
   - Corrected wording: Pick a kit that passes checkout today, or say plainly that ALLPOWERS's checkout shows the P1800 + SP037 kit sold out (2026-12-04). On the page, the S2000 Pro + SP037 kit ($1,043.10, $917.93 with APBF12, dispatch from Dec 7) passes checkout; on the store, the P1800 + SP039 600 W kit ($798, $718.20 with DEALECTRIC10) does too.

Notes:

- Not counted as a claim: the BLUETTI AC180 + 2 × 200 W row gives no code price and a plain Buy link, but DEALECTRIC took 5% off that kit at checkout today (−$61.60, $1,170.40, 19:11). The same kit is marked "no code applies" on the Black Friday page, where it is counted.


## black-friday-power-station-deals

https://dealectric.com/black-friday-power-station-deals — "Portable power station deals after Black Friday 2026"

Checked 1073: 1034 correct, 24 wrong, 4 inconsistent, 11 could not verify; pick problems: 0.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: store price $1,463.00 | table row "ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit", Store price | $1,463.00 ("R3500 +2PCS SF200 200W Solar Panel"), 18:53 | correct |
| 2 | ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit", Store price cell | PRE-ORDER, "SF200 · Estimated dispatch: from Nov 9, 2026"; checkout accepts it (19:21) | correct |
| 3 | ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: APBF12 takes $175.56 (12%), $1,287.44 after code | table row "ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,287.44 with APBF12 (19:21) | correct |
| 4 | ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: buy link /go/allpowers-r3500-2x-sf200-solar-kit | table row "ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-solar-generator-power-station-3200w-3168 (product page through /discount/APBF12); matches offers.json merchant_url; "R3500 +2PCS SF200 200W Solar Panel" | correct |
| 5 | ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit: name link /allpowers-r3500-2x-sf200-solar-kit | table row "ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R3500 + 2× SF200 200 W Solar Generator Kit (3,168 Wh, 3,200 " | correct |
| 6 | ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: store price $1,331.00 | table row "ALLPOWERS R3500 + SF200 200 W Solar Generator Kit", Store price | $1,331.00 ("R3500 +SF200 200W Solar Panel"), 18:53 | correct |
| 7 | ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "ALLPOWERS R3500 + SF200 200 W Solar Generator Kit", Store price cell | PRE-ORDER, "SF200 · Estimated dispatch: from Nov 9, 2026"; checkout accepts it (19:21) | correct |
| 8 | ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: APBF12 takes $159.72 (12%), $1,171.28 after code | table row "ALLPOWERS R3500 + SF200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,171.28 with APBF12 (19:21) | correct |
| 9 | ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: buy link /go/allpowers-r3500-sf200-solar-kit | table row "ALLPOWERS R3500 + SF200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-solar-generator-power-station-3200w-3168 (product page through /discount/APBF12); matches offers.json merchant_url; "R3500 +SF200 200W Solar Panel" | correct |
| 10 | ALLPOWERS R3500 + SF200 200 W Solar Generator Kit: name link /allpowers-r3500-sf200-solar-kit | table row "ALLPOWERS R3500 + SF200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R3500 + SF200 200 W Solar Generator Kit (3,168 Wh, 3,200 W)" | correct |
| 11 | ALLPOWERS R3500 Home Backup Power Station: store price $1,199.00 | table row "ALLPOWERS R3500 Home Backup Power Station", Store price | $1,199.00 ("Default Title"), 18:52 | correct |
| 12 | ALLPOWERS R3500 Home Backup Power Station: no stock note (orderable now) | table row "ALLPOWERS R3500 Home Backup Power Station", Store price cell | no pre-order tag, Add to cart; checkout accepts it (19:21) | correct |
| 13 | ALLPOWERS R3500 Home Backup Power Station: APBF12 takes $143.88 (12%), $1,055.12 after code | table row "ALLPOWERS R3500 Home Backup Power Station", Best tested code / Price after code | checkout total $1,055.12 with APBF12 (19:21) | correct |
| 14 | ALLPOWERS R3500 Home Backup Power Station: buy link /go/allpowers-r3500-3168wh | table row "ALLPOWERS R3500 Home Backup Power Station", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-portable-power-station-3200w-3168wh (product page through /discount/APBF12); matches offers.json merchant_url; "Default Title" | correct |
| 15 | ALLPOWERS R3500 Home Backup Power Station: name link /allpowers-r3500-3168wh | table row "ALLPOWERS R3500 Home Backup Power Station", Product | 200, Dealectric page "ALLPOWERS R3500 Home Backup Power Station, 3,168 Wh LiFePO4, 3,200 W" | correct |
| 16 | ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: store price $1,993.10 | table row "ALLPOWERS R3500 + SP039 600 W Solar Generator Kit", Store price | $1,993.10 ("R3500+SP039 600W Solar Panel"), 18:53 | correct |
| 17 | ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: pre-order, ships Dec 7 | table row "ALLPOWERS R3500 + SP039 600 W Solar Generator Kit", Store price cell | kit option "R3500+SP039 600W Solar Panel" carries no PRE-ORDER tag; the SP039 panel on the same page: "PRE-ORDER · Estimated dispatch from Dec 7, 2026" (kit ships with its latest part); checkout accepts it | correct |
| 18 | ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: APBF12 takes $239.17 (12%), $1,753.93 after code | table row "ALLPOWERS R3500 + SP039 600 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,753.93 with APBF12 (19:22) | correct |
| 19 | ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: buy link /go/allpowers-r3500-sp039-solar-kit | table row "ALLPOWERS R3500 + SP039 600 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-solar-generator-power-station-3200w-3168 (product page through /discount/APBF12); matches offers.json merchant_url; "R3500+SP039 600W Solar Panel" | correct |
| 20 | ALLPOWERS R3500 + SP039 600 W Solar Generator Kit: name link /allpowers-r3500-sp039-solar-kit | table row "ALLPOWERS R3500 + SP039 600 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R3500 + SP039 600 W Solar Generator Kit (3,168 Wh, 3,200 W)" | correct |
| 21 | ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: store price $1,803.10 | table row "ALLPOWERS R3500 + SP037 400 W Solar Generator Kit", Store price | $1,803.10 ("R3500 + SP037 Solar Panel 400W"), 18:53 | correct |
| 22 | ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: pre-order, ships Dec 7 | table row "ALLPOWERS R3500 + SP037 400 W Solar Generator Kit", Store price cell | PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026"; checkout accepts it (19:22) | correct |
| 23 | ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: APBF12 takes $216.37 (12%), $1,586.73 after code | table row "ALLPOWERS R3500 + SP037 400 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,586.73 with APBF12 (19:22) | correct |
| 24 | ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: buy link /go/allpowers-r3500-sp037-solar-kit | table row "ALLPOWERS R3500 + SP037 400 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-solar-generator-power-station-3200w-3168 (product page through /discount/APBF12); matches offers.json merchant_url; "R3500 + SP037 Solar Panel 400W" | correct |
| 25 | ALLPOWERS R3500 + SP037 400 W Solar Generator Kit: name link /allpowers-r3500-sp037-solar-kit | table row "ALLPOWERS R3500 + SP037 400 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R3500 + SP037 400 W Solar Generator Kit (3,168 Wh, 3,200 W)" | correct |
| 26 | ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: store price $1,417.10 | table row "ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit", Store price | $1,417.10 ("R2500 V2+ 2PCS SP037 Solar Panel 400W"), 18:52 | correct |
| 27 | ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 V2 · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:22) | correct |
| 28 | ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: APBF12 takes $170.05 (12%), $1,247.05 after code | table row "ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,247.05 with APBF12 (19:22) | correct |
| 29 | ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-2x-sp037-solar-kit | table row "ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-ge (product page through /discount/APBF12); matches offers.json merchant_url; "R2500 V2+ 2PCS SP037 Solar Panel 400W" | correct |
| 30 | ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit: name link /allpowers-r2500-v2-2x-sp037-solar-kit | table row "ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + 2× SP037 400 W Solar Generator Kit (1,920 Wh, 2,5" | correct |
| 31 | ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: store price $1,043.10 | table row "ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit", Store price | $1,043.10 ("S2000 Pro+SP037 400W Solar Panel"), 18:54 | correct |
| 32 | ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: pre-order, ships Dec 7 | table row "ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit", Store price cell | PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026"; checkout accepts it (19:22) | correct |
| 33 | ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: APBF12 takes $125.17 (12%), $917.93 after code | table row "ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit", Best tested code / Price after code | checkout total $917.93 with APBF12 (19:22) | correct |
| 34 | ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: buy link /go/allpowers-s2000-pro-sp037-solar-kit | table row "ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w (product page through /discount/APBF12); matches offers.json merchant_url; "S2000 Pro+SP037 400W Solar Panel" | correct |
| 35 | ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit: name link /allpowers-s2000-pro-sp037-solar-kit | table row "ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 Pro + SP037 400 W Solar Generator Kit (1,451 Wh, 2,400" | correct |
| 36 | ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: store price $1,043.10 | table row "ALLPOWERS S2000 + SP037 400 W Solar Generator Kit", Store price | $1,043.10 ("Default Title"), 18:54 | correct |
| 37 | ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: pre-order, ships Dec 7 | table row "ALLPOWERS S2000 + SP037 400 W Solar Generator Kit", Store price cell | PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026"; checkout accepts it (19:22) | correct |
| 38 | ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: APBF12 takes $125.17 (12%), $917.93 after code | table row "ALLPOWERS S2000 + SP037 400 W Solar Generator Kit", Best tested code / Price after code | checkout total $917.93 with APBF12 (19:22) | correct |
| 39 | ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: buy link /go/allpowers-s2000-sp037-solar-kit | table row "ALLPOWERS S2000 + SP037 400 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-s2000-solar-generator-portable-power-station-2 (product page through /discount/APBF12); matches offers.json merchant_url; "Default Title" | correct |
| 40 | ALLPOWERS S2000 + SP037 400 W Solar Generator Kit: name link /allpowers-s2000-sp037-solar-kit | table row "ALLPOWERS S2000 + SP037 400 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 + SP037 400 W Solar Generator Kit (1,500 Wh, 2,000 W)" | correct |
| 41 | ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: store price $1,018.10 | table row "ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit", Store price | $1,018.10 ("R2500 v2 + 2 x SE200 Foldable Panel"), 18:51 | correct |
| 42 | ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 v2 + 2 x SE200 Foldable Panel · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:22) | correct |
| 43 | ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: APBF12 takes $122.17 (12%), $895.93 after code | table row "ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $895.93 with APBF12 (19:22) | correct |
| 44 | ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-2x-se200-solar-kit | table row "ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r2500-v2-200w-solar-panel-2500w-solar-generato (product page through /discount/APBF12); matches offers.json merchant_url; "R2500 v2 + 2 x SE200 Foldable Panel" | correct |
| 45 | ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit: name link /allpowers-r2500-v2-2x-se200-solar-kit | table row "ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit (1,920 Wh, 2,5" | correct |
| 46 | ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: store price $2,562.15 | table row "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit", Store price | $2,562.15 ("R3500+2PCS SP039 600W Solar Panel"), 18:53 | correct |
| 47 | ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: no stock note (orderable now) | table row "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit", Store price cell | kit option "R3500+2PCS SP039 600W Solar Panel" carries no PRE-ORDER tag, but the SP039 panel on the same store page reads "PRE-ORDER · Estimated dispatch from Dec 7, 2026", and the page's own one-panel row says "pre-order, ships Dec 7" | inconsistent |
| 48 | ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: APBF12 takes $307.45 (12%), $2,254.70 after code | table row "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit", Best tested code / Price after code | checkout total $2,254.70 with APBF12 (19:22) | correct |
| 49 | ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: buy link /go/allpowers-r3500-2x-sp039-solar-kit | table row "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-solar-generator-power-station-3200w-3168 (product page through /discount/APBF12); matches offers.json merchant_url; "R3500+2PCS SP039 600W Solar Panel" | correct |
| 50 | ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit: name link /allpowers-r3500-2x-sp039-solar-kit | table row "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit (3,168 Wh, 3,200 " | correct |
| 51 | ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: store price $2,182.15 | table row "ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit", Store price | $2,182.15 ("R3500 + 2PCS SP037 Solar Panel 400W"), 18:53 | correct |
| 52 | ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: pre-order, ships Dec 7 | table row "ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit", Store price cell | PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026"; checkout accepts it (19:23) | correct |
| 53 | ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: APBF12 takes $261.85 (12%), $1,920.30 after code | table row "ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,920.30 with APBF12 (19:23) | correct |
| 54 | ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: buy link /go/allpowers-r3500-2x-sp037-solar-kit | table row "ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-solar-generator-power-station-3200w-3168 (product page through /discount/APBF12); matches offers.json merchant_url; "R3500 + 2PCS SP037 Solar Panel 400W" | correct |
| 55 | ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit: name link /allpowers-r3500-2x-sp037-solar-kit | table row "ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R3500 + 2× SP037 400 W Solar Generator Kit (3,168 Wh, 3,200 " | correct |
| 56 | ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: store price $1,228.05 | table row "ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit", Store price | $1,228.05 ("Default Title"), 18:52 | correct |
| 57 | ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 V2 · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:23) | correct |
| 58 | ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: APBF12 takes $147.36 (12%), $1,080.69 after code | table row "ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,080.69 with APBF12 (19:23) | correct |
| 59 | ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-sp039-solar-kit | table row "ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r2500-v2-600w-solar-panel-2500w-solar-generato (product page through /discount/APBF12); matches offers.json merchant_url; "Default Title" | correct |
| 60 | ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit: name link /allpowers-r2500-v2-sp039-solar-kit | table row "ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + SP039 600 W Solar Generator Kit (1,920 Wh, 2,500 " | correct |
| 61 | ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: store price $1,398.98 | table row "ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit", Store price | $1,398.98 ("R3500+2PCS SF100 100W Solar Panel"), 18:52 | correct |
| 62 | ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit", Store price cell | PRE-ORDER, "SF100 · Estimated dispatch: from Nov 9, 2026"; checkout accepts it (19:23) | correct |
| 63 | ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: APBF12 takes $167.87 (12%), $1,231.11 after code | table row "ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,231.11 with APBF12 (19:23) | correct |
| 64 | ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: buy link /go/allpowers-r3500-2x-sf100-solar-kit | table row "ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-solar-generator-power-station-3200w-3168 (product page through /discount/APBF12); matches offers.json merchant_url; "R3500+2PCS SF100 100W Solar Panel" | correct |
| 65 | ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit: name link /allpowers-r3500-2x-sf100-solar-kit | table row "ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R3500 + 2× SF100 100 W Solar Generator Kit (3,168 Wh, 3,200 " | correct |
| 66 | ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: store price $1,038.05 | table row "ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit", Store price | $1,038.05 ("R2500 V2 + SP037 Solar Panel 400W"), 18:52 | correct |
| 67 | ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 V2 · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:23) | correct |
| 68 | ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: APBF12 takes $124.56 (12%), $913.49 after code | table row "ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit", Best tested code / Price after code | checkout total $913.49 with APBF12 (19:23) | correct |
| 69 | ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-sp037-solar-kit | table row "ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-ge (product page through /discount/APBF12); matches offers.json merchant_url; "R2500 V2 + SP037 Solar Panel 400W" | correct |
| 70 | ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit: name link /allpowers-r2500-v2-sp037-solar-kit | table row "ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + SP037 400 W Solar Generator Kit (1,920 Wh, 2,500 " | correct |
| 71 | ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: store price $1,298.99 | table row "ALLPOWERS R3500 + SF100 100 W Solar Generator Kit", Store price | $1,298.99 ("R3500+SF100 100W Solar Panel"), 18:52 | correct |
| 72 | ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "ALLPOWERS R3500 + SF100 100 W Solar Generator Kit", Store price cell | PRE-ORDER, "SF100 · Estimated dispatch: from Nov 9, 2026"; checkout accepts it (19:23) | correct |
| 73 | ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: APBF12 takes $155.87 (12%), $1,143.12 after code | table row "ALLPOWERS R3500 + SF100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $1,143.12 with APBF12 (19:23) | correct |
| 74 | ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: buy link /go/allpowers-r3500-sf100-solar-kit | table row "ALLPOWERS R3500 + SF100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r3500-solar-generator-power-station-3200w-3168 (product page through /discount/APBF12); matches offers.json merchant_url; "R3500+SF100 100W Solar Panel" | correct |
| 75 | ALLPOWERS R3500 + SF100 100 W Solar Generator Kit: name link /allpowers-r3500-sf100-solar-kit | table row "ALLPOWERS R3500 + SF100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R3500 + SF100 100 W Solar Generator Kit (3,168 Wh, 3,200 W)" | correct |
| 76 | ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: store price $828.10 | table row "ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit", Store price | $828.10 ("R2500 v2 + 2 x SE100 Foldable Panel"), 18:50 | correct |
| 77 | ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 v2 + 2 x SE100 Foldable Panel · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:23) | correct |
| 78 | ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: DEALECTRIC10 takes $82.81 (10%), $745.29 after code | table row "ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $745.29 with DEALECTRIC10 (19:23) | correct |
| 79 | ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-2x-se100-solar-kit | table row "ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpower-r2500-plus-100w-solar-panel-2500w-solar-g (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "R2500 v2 + 2 x SE100 Foldable Panel" | correct |
| 80 | ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit: name link /allpowers-r2500-v2-2x-se100-solar-kit | table row "ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + 2× SE100 100 W Solar Generator Kit (1,920 Wh, 2,5" | correct |
| 81 | ALLPOWERS R2500 V2 Portable Power Station: store price $649.00 | table row "ALLPOWERS R2500 V2 Portable Power Station", Store price | $649.00 ("R2500 v2"), 18:52 | correct |
| 82 | ALLPOWERS R2500 V2 Portable Power Station: pre-order, ships Dec 4 | table row "ALLPOWERS R2500 V2 Portable Power Station", Store price cell | PRE-ORDER, "R2500 V2 · Estimated dispatch: from Dec 4, 2026"; checkout accepts it (19:23) | correct |
| 83 | ALLPOWERS R2500 V2 Portable Power Station: DEALECTRIC10 takes $64.90 (10%), $584.10 after code | table row "ALLPOWERS R2500 V2 Portable Power Station", Best tested code / Price after code | checkout total $584.10 with DEALECTRIC10 (19:23) | correct |
| 84 | ALLPOWERS R2500 V2 Portable Power Station: buy link /go/allpowers-r2500-v2-1920wh | table row "ALLPOWERS R2500 V2 Portable Power Station", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-r2500-v2-portable-power-station-2500w-19 (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "R2500 v2" | correct |
| 85 | ALLPOWERS R2500 V2 Portable Power Station: name link /allpowers-r2500-v2-1920wh | table row "ALLPOWERS R2500 V2 Portable Power Station", Product | 200, Dealectric page "ALLPOWERS R2500 V2 Portable Power Station (1,920 Wh, 2,500 W)" | correct |
| 86 | ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: store price $226.10 | table row "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit", Store price | $226.10 ("P300 + SE100 Laminated Panel"), 18:55 | correct |
| 87 | ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: no stock note (orderable now) | table row "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit", Store price cell | kit option "P300 + SE100 Laminated Panel" carries no PRE-ORDER tag, but the VOLIX P300 station in it is "PRE-ORDER · Estimated dispatch: from Dec 15, 2026" on its own listing, as the page's own VOLIX P300 row says | inconsistent |
| 88 | ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: DEALECTRIC10 takes $22.61 (10%), $203.49 after code | table row "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit", Best tested code / Price after code | checkout total $203.49 with DEALECTRIC10 (19:23) | correct |
| 89 | ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: buy link /go/allpowers-volix-p300-100w-solar-kit | table row "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fvolix-p300-100w-solar-panel%3Fvariant%3D4614660059 (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "P300 + SE100 Laminated Panel" | correct |
| 90 | ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit: name link /allpowers-volix-p300-100w-solar-kit | table row "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit", Product | 200, Dealectric page "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit (256 Wh, 300 W)" | correct |
| 91 | ALLPOWERS VOLIX P300 Portable Power Station: store price $139.00 | table row "ALLPOWERS VOLIX P300 Portable Power Station", Store price | $139.00 ("Default Title"), 18:55 | correct |
| 92 | ALLPOWERS VOLIX P300 Portable Power Station: pre-order, ships Dec 15 | table row "ALLPOWERS VOLIX P300 Portable Power Station", Store price cell | PRE-ORDER, "P300 · Estimated dispatch: from Dec 15, 2026"; checkout accepts it (19:24) | correct |
| 93 | ALLPOWERS VOLIX P300 Portable Power Station: DEALECTRIC10 takes $13.90 (10%), $125.10 after code | table row "ALLPOWERS VOLIX P300 Portable Power Station", Best tested code / Price after code | checkout total $125.10 with DEALECTRIC10 (19:24) | correct |
| 94 | ALLPOWERS VOLIX P300 Portable Power Station: buy link /go/allpowers-volix-p300-256wh | table row "ALLPOWERS VOLIX P300 Portable Power Station", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-volix-p300-portable-power-station (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "Default Title" | correct |
| 95 | ALLPOWERS VOLIX P300 Portable Power Station: name link /allpowers-volix-p300-256wh | table row "ALLPOWERS VOLIX P300 Portable Power Station", Product | 200, Dealectric page "ALLPOWERS VOLIX P300 Portable Power Station, 256 Wh LiFePO4, 300 W" | correct |
| 96 | ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: store price $843.60 | table row "ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit", Store price | $843.60 ("S2000 Pro + SE200 laminated Panel"), 18:55 | correct |
| 97 | ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: no stock note (orderable now) | table row "ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit", Store price cell | no pre-order tag, Add to cart; checkout accepts it (19:24) | correct |
| 98 | ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: DEALECTRIC10 takes $84.36 (10%), $759.24 after code | table row "ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $759.24 with DEALECTRIC10 (19:24) | correct |
| 99 | ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: buy link /go/allpowers-s2000-pro-se200-solar-kit | table row "ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fs2000-pro-200w-solar-panel%3Fvariant%3D46377149989 (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "S2000 Pro + SE200 laminated Panel" | correct |
| 100 | ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit: name link /allpowers-s2000-pro-se200-solar-kit | table row "ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 Pro + SE200 200 W Solar Generator Kit (1,451 Wh, 2,400" | correct |
| 101 | ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: store price $813.00 | table row "ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit", Store price | $813.00 ("S2000 PRO+2PCS SF200 200W Solar Panel"), 18:54 | correct |
| 102 | ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit", Store price cell | PRE-ORDER, "SF200 · Estimated dispatch: from Nov 19, 2026"; checkout accepts it (19:24) | correct |
| 103 | ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: DEALECTRIC10 takes $81.30 (10%), $731.70 after code | table row "ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $731.70 with DEALECTRIC10 (19:24) | correct |
| 104 | ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: buy link /go/allpowers-s2000-pro-2x-sf200-solar-kit | table row "ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-s2000-pro-solar-generator-portable-power (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "S2000 PRO+2PCS SF200 200W Solar Panel" | correct |
| 105 | ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit: name link /allpowers-s2000-pro-2x-sf200-solar-kit | table row "ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 Pro + 2× SF200 200 W Solar Generator Kit (1,451 Wh, 2," | correct |
| 106 | ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: store price $813.00 | table row "ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit", Store price | $813.00 ("S2000+2PCS SF200 200W Solar Panel"), 18:54 | correct |
| 107 | ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: no stock note (orderable now) | table row "ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit", Store price cell | no pre-order tag, Add to cart; checkout accepts it (19:24) | correct |
| 108 | ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: DEALECTRIC10 takes $81.30 (10%), $731.70 after code | table row "ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $731.70 with DEALECTRIC10 (19:24) | correct |
| 109 | ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: buy link /go/allpowers-s2000-2x-sf200-solar-kit | table row "ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-s2000-solar-generator-portable-power-sta (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "S2000+2PCS SF200 200W Solar Panel" | correct |
| 110 | ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit: name link /allpowers-s2000-2x-sf200-solar-kit | table row "ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 + 2× SF200 200 W Solar Generator Kit (1,500 Wh, 2,000 " | correct |
| 111 | ALLPOWERS P1800 + 600 W Solar Generator Kit: store price $798.00 | table row "ALLPOWERS P1800 + 600 W Solar Generator Kit", Store price | $798.00 ("P1800 + 1x SP039"), 18:51 | correct |
| 112 | ALLPOWERS P1800 + 600 W Solar Generator Kit: pre-order, ships Dec 7 | table row "ALLPOWERS P1800 + 600 W Solar Generator Kit", Store price cell | PRE-ORDER, "SP-039 · Estimated dispatch: from Dec 7, 2026"; checkout accepts it (19:24) | correct |
| 113 | ALLPOWERS P1800 + 600 W Solar Generator Kit: DEALECTRIC10 takes $79.80 (10%), $718.20 after code | table row "ALLPOWERS P1800 + 600 W Solar Generator Kit", Best tested code / Price after code | checkout total $718.20 with DEALECTRIC10 (19:24) | correct |
| 114 | ALLPOWERS P1800 + 600 W Solar Generator Kit: buy link /go/allpowers-p1800-600w-solar-kit | table row "ALLPOWERS P1800 + 600 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-1800w-solar-generator-p1800-1024wh-with- (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "P1800 + 1x SP039" | correct |
| 115 | ALLPOWERS P1800 + 600 W Solar Generator Kit: name link /allpowers-p1800-600w-solar-kit | table row "ALLPOWERS P1800 + 600 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS P1800 + 600 W Solar Generator Kit (1,024 Wh, 1,800 W)" | correct |
| 116 | ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: store price $777.10 | table row "ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit", Store price | $777.10 ("S2000 Pro + SF100 Flexible Panel"), 18:55 | correct |
| 117 | ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit", Store price cell | PRE-ORDER, "SF100 · Estimated dispatch: from Nov 16, 2026"; checkout accepts it (19:24) | correct |
| 118 | ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: DEALECTRIC10 takes $77.71 (10%), $699.39 after code | table row "ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $699.39 with DEALECTRIC10 (19:24) | correct |
| 119 | ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: buy link /go/allpowers-s2000-pro-sf100-solar-kit | table row "ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fs2000-pro-100w-solar-panel%3Fvariant%3D46377155330 (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "S2000 Pro + SF100 Flexible Panel" | correct |
| 120 | ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit: name link /allpowers-s2000-pro-sf100-solar-kit | table row "ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 Pro + SF100 100 W Solar Generator Kit (1,451 Wh, 2,400" | correct |
| 121 | ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: store price $748.60 | table row "ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit", Store price | $748.60 ("S2000 Pro + SE100 laminated Panel"), 18:55 | correct |
| 122 | ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: no stock note (orderable now) | table row "ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit", Store price cell | no pre-order tag, Add to cart; checkout accepts it (19:24) | correct |
| 123 | ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: DEALECTRIC10 takes $74.86 (10%), $673.74 after code | table row "ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $673.74 with DEALECTRIC10 (19:24) | correct |
| 124 | ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: buy link /go/allpowers-s2000-pro-se100-solar-kit | table row "ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fs2000-pro-100w-solar-panel%3Fvariant%3D43450328678 (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "S2000 Pro + SE100 laminated Panel" | correct |
| 125 | ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit: name link /allpowers-s2000-pro-se100-solar-kit | table row "ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 Pro + SE100 100 W Solar Generator Kit (1,451 Wh, 2,400" | correct |
| 126 | ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: store price $698.00 | table row "ALLPOWERS P1800 + SP037 400 W Solar Generator Kit", Store price | $698.00 ("P1800 + 1x SP037"), 18:51 | correct |
| 127 | ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: pre-order, ships Dec 7 | table row "ALLPOWERS P1800 + SP037 400 W Solar Generator Kit", Store price cell | product page: PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026", Add to cart; checkout: "Out of stock … P1800 + 1x SP037 SOLD OUT", five times 19:10–19:29 | wrong |
| 128 | ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: DEALECTRIC10 takes $69.80 (10%), $628.20 after code | table row "ALLPOWERS P1800 + SP037 400 W Solar Generator Kit", Best tested code / Price after code | checkout removes the kit as sold out, so no after-code total can be read; arithmetic holds | could not verify |
| 129 | ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: buy link /go/allpowers-p1800-sp037-solar-kit | table row "ALLPOWERS P1800 + SP037 400 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-1800w-solar-generator-p1800-1024wh-with- (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "P1800 + 1x SP037" | correct |
| 130 | ALLPOWERS P1800 + SP037 400 W Solar Generator Kit: name link /allpowers-p1800-sp037-solar-kit | table row "ALLPOWERS P1800 + SP037 400 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS P1800 + SP037 400 W Solar Generator Kit (1,024 Wh, 1,800 W)" | correct |
| 131 | ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: store price $681.00 | table row "ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit", Store price | $681.00 ("S2000 PRO+SF200 200W Solar Panel"), 18:53 | correct |
| 132 | ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit", Store price cell | PRE-ORDER, "SF200 · Estimated dispatch: from Nov 19, 2026"; checkout accepts it (19:25) | correct |
| 133 | ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: DEALECTRIC10 takes $68.10 (10%), $612.90 after code | table row "ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $612.90 with DEALECTRIC10 (19:25) | correct |
| 134 | ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: buy link /go/allpowers-s2000-pro-sf200-solar-kit | table row "ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-s2000-pro-solar-generator-portable-power (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "S2000 PRO+SF200 200W Solar Panel" | correct |
| 135 | ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit: name link /allpowers-s2000-pro-sf200-solar-kit | table row "ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 Pro + SF200 200 W Solar Generator Kit (1,451 Wh, 2,400" | correct |
| 136 | ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: store price $681.00 | table row "ALLPOWERS S2000 + SF200 200 W Solar Generator Kit", Store price | $681.00 ("S2000+SF200 200W Solar Panel"), 18:54 | correct |
| 137 | ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: no stock note (orderable now) | table row "ALLPOWERS S2000 + SF200 200 W Solar Generator Kit", Store price cell | no pre-order tag, Add to cart; checkout accepts it (19:25) | correct |
| 138 | ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: DEALECTRIC10 takes $68.10 (10%), $612.90 after code | table row "ALLPOWERS S2000 + SF200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $612.90 with DEALECTRIC10 (19:25) | correct |
| 139 | ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: buy link /go/allpowers-s2000-sf200-solar-kit | table row "ALLPOWERS S2000 + SF200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-s2000-solar-generator-portable-power-sta (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "S2000+SF200 200W Solar Panel" | correct |
| 140 | ALLPOWERS S2000 + SF200 200 W Solar Generator Kit: name link /allpowers-s2000-sf200-solar-kit | table row "ALLPOWERS S2000 + SF200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 + SF200 200 W Solar Generator Kit (1,500 Wh, 2,000 W)" | correct |
| 141 | ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: store price $638.00 | table row "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", Store price | $638.00 ("P1800 + 1x SF200"), 18:50 | correct |
| 142 | ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: no stock note (orderable now) | table row "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", Store price cell | product page: no notice, Add to cart; checkout: "Out of stock … P1800 + 1x SF200 SOLD OUT" at 19:25 and 19:29 | wrong |
| 143 | ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: DEALECTRIC10 takes $63.80 (10%), $574.20 after code | table row "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", Best tested code / Price after code | checkout removes the kit as sold out, so no after-code total can be read; arithmetic holds | could not verify |
| 144 | ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: buy link /go/allpowers-p1800-sf200-solar-kit | table row "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-1800w-solar-generator-p1800-1024wh-with- (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "P1800 + 1x SF200" | correct |
| 145 | ALLPOWERS P1800 + SF200 200 W Solar Generator Kit: name link /allpowers-p1800-sf200-solar-kit | table row "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit (1,024 Wh, 1,800 W)" | correct |
| 146 | ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: store price $548.00 | table row "ALLPOWERS R1500 + SF100 100 W Solar Generator Kit", Store price | $548.00 ("R1500 + SF100 100W Solar Panel"), 18:54 | correct |
| 147 | ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "ALLPOWERS R1500 + SF100 100 W Solar Generator Kit", Store price cell | PRE-ORDER, "SF100 · Estimated dispatch: from Oct 30, 2026"; checkout accepts it (19:25) | correct |
| 148 | ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: DEALECTRIC10 takes $54.80 (10%), $493.20 after code | table row "ALLPOWERS R1500 + SF100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $493.20 with DEALECTRIC10 (19:25) | correct |
| 149 | ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: buy link /go/allpowers-r1500-sf100-solar-kit | table row "ALLPOWERS R1500 + SF100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-solar-generator-kit-1800w-r1500-sf100-10 (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "R1500 + SF100 100W Solar Panel" | correct |
| 150 | ALLPOWERS R1500 + SF100 100 W Solar Generator Kit: name link /allpowers-r1500-sf100-solar-kit | table row "ALLPOWERS R1500 + SF100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R1500 + SF100 100 W Solar Generator Kit (1,152 Wh, 1,800 W)" | correct |
| 151 | ALLPOWERS P1800 Portable Power Station: store price $439.00 | table row "ALLPOWERS P1800 Portable Power Station", Store price | $439.00 ("Default Title"), 18:51 | correct |
| 152 | ALLPOWERS P1800 Portable Power Station: no stock note (orderable now) | table row "ALLPOWERS P1800 Portable Power Station", Store price cell | no pre-order tag, Add to cart; checkout accepts it (19:25) | correct |
| 153 | ALLPOWERS P1800 Portable Power Station: DEALECTRIC10 takes $43.90 (10%), $395.10 after code | table row "ALLPOWERS P1800 Portable Power Station", Best tested code / Price after code | checkout total $395.10 with DEALECTRIC10 (19:25) | correct |
| 154 | ALLPOWERS P1800 Portable Power Station: buy link /go/allpowers-p1800-1024wh | table row "ALLPOWERS P1800 Portable Power Station", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-p1800-portable-power-station-1024wh-1800 (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "Default Title" | correct |
| 155 | ALLPOWERS P1800 Portable Power Station: name link /allpowers-p1800-1024wh | table row "ALLPOWERS P1800 Portable Power Station", Product | 200, Dealectric page "ALLPOWERS P1800 Portable Power Station, 1,024 Wh, 1,800 W" | correct |
| 156 | ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: store price $848.05 | table row "ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit", Store price | $848.05 ("R2500 v2 + 1 x SF200 Foldable Panel"), 18:52 | correct |
| 157 | ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 v2 + 1 x SF200 Foldable Panel · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:25) | correct |
| 158 | ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: DEALECTRIC10 takes $84.80 (10%), $763.25 after code | table row "ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $763.25 with DEALECTRIC10 (19:25) | correct |
| 159 | ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-sf200-solar-kit | table row "ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-r2500-v2-200w-solar-panel-2500w-solar-ge (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "R2500 v2 + 1 x SF200 Foldable Panel" | correct |
| 160 | ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit: name link /allpowers-r2500-v2-sf200-solar-kit | table row "ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + SF200 200 W Solar Generator Kit (1,920 Wh, 2,500 " | correct |
| 161 | ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: store price $838.55 | table row "ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit", Store price | $838.55 ("R2500 v2 + 1 x SE200 Foldable Panel"), 18:51 | correct |
| 162 | ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 v2 + 1 x SE200 Foldable Panel · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:26) | correct |
| 163 | ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: DEALECTRIC10 takes $83.85 (10%), $754.70 after code | table row "ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit", Best tested code / Price after code | checkout total $754.70 with DEALECTRIC10 (19:26) | correct |
| 164 | ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-se200-solar-kit | table row "ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-r2500-v2-200w-solar-panel-2500w-solar-ge (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "R2500 v2 + 1 x SE200 Foldable Panel" | correct |
| 165 | ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit: name link /allpowers-r2500-v2-se200-solar-kit | table row "ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + SE200 200 W Solar Generator Kit (1,920 Wh, 2,500 " | correct |
| 166 | ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: store price $833.15 | table row "ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit", Store price | $833.15 ("S2000 Pro + 2 x SE100 laminated Panel"), 18:55 | correct |
| 167 | ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: no stock note (orderable now) | table row "ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit", Store price cell | no pre-order tag, Add to cart; checkout accepts it (19:26) | correct |
| 168 | ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: DEALECTRIC10 takes $83.31 (10%), $749.84 after code | table row "ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $749.84 with DEALECTRIC10 (19:26) | correct |
| 169 | ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: buy link /go/allpowers-s2000-pro-2x-se100-solar-kit | table row "ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fs2000-pro-100w-solar-panel%3Fvariant%3D46377155297 (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "S2000 Pro + 2 x SE100 laminated Panel" | correct |
| 170 | ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit: name link /allpowers-s2000-pro-2x-se100-solar-kit | table row "ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS S2000 Pro + 2× SE100 100 W Solar Generator Kit (1,451 Wh, 2," | correct |
| 171 | ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: store price $772.05 | table row "ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit", Store price | $772.05 ("R2500 v2 + 1 x SF100 Foldable Panel"), 18:50 | correct |
| 172 | ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 v2 + 1 x SF100 Foldable Panel · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:26) | correct |
| 173 | ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: DEALECTRIC10 takes $77.20 (10%), $694.85 after code | table row "ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $694.85 with DEALECTRIC10 (19:26) | correct |
| 174 | ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-sf100-solar-kit | table row "ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpower-r2500-plus-100w-solar-panel-2500w-solar-g (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "R2500 v2 + 1 x SF100 Foldable Panel" | correct |
| 175 | ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit: name link /allpowers-r2500-v2-sf100-solar-kit | table row "ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + SF100 100 W Solar Generator Kit (1,920 Wh, 2,500 " | correct |
| 176 | ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: store price $743.55 | table row "ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit", Store price | $743.55 ("R2500 v2 + 1 x SE100 Foldable Panel"), 18:50 | correct |
| 177 | ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: pre-order, ships Dec 11 | table row "ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit", Store price cell | PRE-ORDER, "R2500 v2 + 1 x SE100 Foldable Panel · Estimated dispatch: from Dec 11, 2026"; checkout accepts it (19:26) | correct |
| 178 | ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: DEALECTRIC10 takes $74.35 (10%), $669.20 after code | table row "ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit", Best tested code / Price after code | checkout total $669.20 with DEALECTRIC10 (19:26) | correct |
| 179 | ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: buy link /go/allpowers-r2500-v2-se100-solar-kit | table row "ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpower-r2500-plus-100w-solar-panel-2500w-solar-g (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "R2500 v2 + 1 x SE100 Foldable Panel" | correct |
| 180 | ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit: name link /allpowers-r2500-v2-se100-solar-kit | table row "ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit", Product | 200, Dealectric page "ALLPOWERS R2500 V2 + SE100 100 W Solar Generator Kit (1,920 Wh, 2,500 " | correct |
| 181 | ALLPOWERS S2000 Pro Portable Power Station: store price $664.05 | table row "ALLPOWERS S2000 Pro Portable Power Station", Store price | $664.05 ("Default Title"), 18:51 | correct |
| 182 | ALLPOWERS S2000 Pro Portable Power Station: no stock note (orderable now) | table row "ALLPOWERS S2000 Pro Portable Power Station", Store price cell | no pre-order tag, Add to cart; checkout accepts it (19:26) | correct |
| 183 | ALLPOWERS S2000 Pro Portable Power Station: DEALECTRIC10 takes $66.40 (10%), $597.65 after code | table row "ALLPOWERS S2000 Pro Portable Power Station", Best tested code / Price after code | checkout total $597.65 with DEALECTRIC10 (19:26) | correct |
| 184 | ALLPOWERS S2000 Pro Portable Power Station: buy link /go/allpowers-s2000-pro-1451wh | table row "ALLPOWERS S2000 Pro Portable Power Station", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-2400w-portable-power-station (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "Default Title" | correct |
| 185 | ALLPOWERS S2000 Pro Portable Power Station: name link /allpowers-s2000-pro-1451wh | table row "ALLPOWERS S2000 Pro Portable Power Station", Product | 200, Dealectric page "ALLPOWERS S2000 Pro Portable Power Station, 1,451 Wh, 2,400 W" | correct |
| 186 | ALLPOWERS SP037 400 W Foldable Solar Panel: store price $379.05 | table row "ALLPOWERS SP037 400 W Foldable Solar Panel", Store price | $379.05 ("Default Title"), 18:51 | correct |
| 187 | ALLPOWERS SP037 400 W Foldable Solar Panel: pre-order, ships Dec 7 | table row "ALLPOWERS SP037 400 W Foldable Solar Panel", Store price cell | PRE-ORDER, "ALLPOWERS 400W Foldable Solar Panel SP037 · Estimated dispatch: from Dec 7, 2026"; checkout accepts it (19:26) | correct |
| 188 | ALLPOWERS SP037 400 W Foldable Solar Panel: DEALECTRIC10 takes $37.90 (10%), $341.15 after code | table row "ALLPOWERS SP037 400 W Foldable Solar Panel", Best tested code / Price after code | checkout total $341.15 with DEALECTRIC10 (19:26) | correct |
| 189 | ALLPOWERS SP037 400 W Foldable Solar Panel: buy link /go/allpowers-sp037-400w-solar-panel | table row "ALLPOWERS SP037 400 W Foldable Solar Panel", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-400w-portable-solar-panel (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "Default Title" | correct |
| 190 | ALLPOWERS SP037 400 W Foldable Solar Panel: name link /allpowers-sp037-400w-solar-panel | table row "ALLPOWERS SP037 400 W Foldable Solar Panel", Product | 200, Dealectric page "ALLPOWERS SP037 400 W Foldable Solar Panel" | correct |
| 191 | BougeRV 200W N-Type ShadePower Rigid Solar Panel: store price $239.99 | table row "BougeRV 200W N-Type ShadePower Rigid Solar Panel", Store price | $239.99 ("1PC"), 19:00 | correct |
| 192 | BougeRV 200W N-Type ShadePower Rigid Solar Panel: no stock note (orderable now) | table row "BougeRV 200W N-Type ShadePower Rigid Solar Panel", Store price cell | orderable (Add to cart), no ship notice | correct |
| 193 | BougeRV 200W N-Type ShadePower Rigid Solar Panel: BK08 takes $19.19 (8%), $220.80 after code | table row "BougeRV 200W N-Type ShadePower Rigid Solar Panel", Best tested code / Price after code | checkout: BK08 (−$19.19), discounted price $220.80 (19:11) | correct |
| 194 | BougeRV 200W N-Type ShadePower Rigid Solar Panel: buy link /go/bougerv-shadepower-200w | table row "BougeRV 200W N-Type ShadePower Rigid Solar Panel", Buy link | 302 → awin → www.bougerv.com/cart/51544147656920:1?discount=BK08 (cart link holding the row's variant); matches offers.json merchant_url; "1PC" | correct |
| 195 | BougeRV 200W N-Type ShadePower Rigid Solar Panel: name link /bougerv-shadepower-200w | table row "BougeRV 200W N-Type ShadePower Rigid Solar Panel", Product | 200, Dealectric page "BougeRV 200W N-Type ShadePower Rigid Solar Panel, 25% TOPCon cells, 24" | correct |
| 196 | BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery: store price $389.99 | table row "BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery", Store price | $389.99 ("Fridge+Battery"), 19:00 | correct |
| 197 | BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery: no stock note (orderable now) | table row "BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery", Store price cell | orderable (Add to cart), no ship notice | correct |
| 198 | BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery: BVBF07 takes $28.20 (7%), $361.79 after code | table row "BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery", Best tested code / Price after code | checkout (19:11): the store adds a $12.89 "Worry-Free Purchase" line, subtotal $402.88, BVBF07 −$28.20; 7% of the $389.99 fridge alone is $27.30, so $362.69 after the code | wrong |
| 199 | BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery: buy link /go/bougerv-crx3-30qt-240wh | table row "BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery", Buy link | 302 → awin → www.bougerv.com/cart/51695006154968:1?discount=BVBF07 (cart link holding the row's variant); matches offers.json merchant_url; "Fridge+Battery" | correct |
| 200 | BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery: name link /bougerv-crx3-30qt-240wh | table row "BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery", Product | 200, Dealectric page "BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Batte" | correct |
| 201 | BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery: store price $479.99 | table row "BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery", Store price | $479.99 ("Fridge with Battery"), 19:00 | correct |
| 202 | BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery: no stock note (orderable now) | table row "BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery", Store price cell | orderable (Add to cart), no ship notice | correct |
| 203 | BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery: BVBF07 takes $34.31 (7%), $445.68 after code | table row "BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery", Best tested code / Price after code | checkout (19:12): the store adds a $9.29 "Worry-Free Purchase" line, subtotal $489.28, BVBF07 −$34.24; 7% of the $479.99 fridge alone is $33.60, so $446.39 after the code | wrong |
| 204 | BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery: buy link /go/bougerv-crd2-v2-43qt-240wh | table row "BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery", Buy link | 302 → awin → www.bougerv.com/cart/51565874151640:1?discount=BVBF07 (cart link holding the row's variant); matches offers.json merchant_url; "Fridge with Battery" | correct |
| 205 | BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery: name link /bougerv-crd2-v2-43qt-240wh | table row "BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery", Product | 200, Dealectric page "BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery" | correct |
| 206 | BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer: store price $479.99 | table row "BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer", Store price | $479.99 ("Fridge Only"), 19:00 | correct |
| 207 | BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer: no stock note (orderable now) | table row "BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer", Store price cell | orderable (Add to cart), no ship notice | correct |
| 208 | BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer: BVBF07 takes $33.59 (7%), $446.40 after code | table row "BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer", Best tested code / Price after code | checkout (19:28): BVBF07 accepted; with the store's auto-added protection line the discount reads −$34.24 on $489.28; 7% of the item alone matches the row within a cent | correct |
| 209 | BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer: buy link /go/bougerv-crs-79qt-dual-zone | table row "BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer", Buy link | 302 → awin → www.bougerv.com/cart/51995422195928:1?discount=BVBF07 (cart link holding the row's variant); matches offers.json merchant_url; "Fridge Only" | correct |
| 210 | BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer: name link /bougerv-crs-79qt-dual-zone | table row "BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer", Product | 200, Dealectric page "BougeRV CRS 79QT Dual-Zone 12V Car Fridge Freezer (75 L, -4 to 68 °F, " | correct |
| 211 | BougeRV CR 23QT 12V Portable Fridge Freezer: store price $151.99 | table row "BougeRV CR 23QT 12V Portable Fridge Freezer", Store price | $151.99 ("Fridge Only"), 19:00 | correct |
| 212 | BougeRV CR 23QT 12V Portable Fridge Freezer: no stock note (orderable now) | table row "BougeRV CR 23QT 12V Portable Fridge Freezer", Store price cell | orderable (Add to cart), no ship notice | correct |
| 213 | BougeRV CR 23QT 12V Portable Fridge Freezer: BVBF07 takes $10.63 (7%), $141.36 after code | table row "BougeRV CR 23QT 12V Portable Fridge Freezer", Best tested code / Price after code | checkout (19:28): BVBF07 accepted; with the store's auto-added protection line the discount reads −$11.12 on $158.88; 7% of the item alone matches the row within a cent | correct |
| 214 | BougeRV CR 23QT 12V Portable Fridge Freezer: buy link /go/bougerv-23qt-portable-fridge | table row "BougeRV CR 23QT 12V Portable Fridge Freezer", Buy link | 302 → awin → www.bougerv.com/cart/44563071271128:1?discount=BVBF07 (cart link holding the row's variant); matches offers.json merchant_url; "Fridge Only" | correct |
| 215 | BougeRV CR 23QT 12V Portable Fridge Freezer: name link /bougerv-23qt-portable-fridge | table row "BougeRV CR 23QT 12V Portable Fridge Freezer", Product | 200, Dealectric page "BougeRV CR 23QT 12V Portable Fridge Freezer (22 L, single compartment," | correct |
| 216 | JJNSOLAR 425W N-type Bifacial Solar Panel: store price $315.00 | table row "JJNSOLAR 425W N-type Bifacial Solar Panel", Store price | $315.00 ("425Wx1"), 18:56 | correct |
| 217 | JJNSOLAR 425W N-type Bifacial Solar Panel: no stock note (orderable now) | table row "JJNSOLAR 425W N-type Bifacial Solar Panel", Store price cell | orderable (Add to cart), no ship notice | correct |
| 218 | JJNSOLAR 425W N-type Bifacial Solar Panel: BS7HMBHPDPYF takes $18.90 (6%), $296.10 after code | table row "JJNSOLAR 425W N-type Bifacial Solar Panel", Best tested code / Price after code | 6% of $315.00 = $18.90; $315.00 − $18.90 = $296.10; BS7HMBHPDPYF accepted at JJNSOLAR's checkout on the 200 W panel (−$8.94, $140.06, 19:12) | correct |
| 219 | JJNSOLAR 425W N-type Bifacial Solar Panel: buy link /go/jjnsolar-425w-n-type-bifacial-solar-panel | table row "JJNSOLAR 425W N-type Bifacial Solar Panel", Buy link | 302 → awin → jjnsolar.com/products/425w-n-type-bifacial-solar-panels-2pcs (product page); matches offers.json merchant_url; "425Wx1" | correct |
| 220 | JJNSOLAR 425W N-type Bifacial Solar Panel: name link /jjnsolar-425w-n-type-bifacial-solar-panel | table row "JJNSOLAR 425W N-type Bifacial Solar Panel", Product | 200, Dealectric page "JJNSOLAR 425W N-type Bifacial Solar Panel (Updated Packaging)" | correct |
| 221 | JJNSOLAR 200W N-type Bifacial Solar Panel: store price $149.00 | table row "JJNSOLAR 200W N-type Bifacial Solar Panel", Store price | $149.00 ("200Wx1"), 18:56 | correct |
| 222 | JJNSOLAR 200W N-type Bifacial Solar Panel: no stock note (orderable now) | table row "JJNSOLAR 200W N-type Bifacial Solar Panel", Store price cell | orderable (Add to cart), no ship notice | correct |
| 223 | JJNSOLAR 200W N-type Bifacial Solar Panel: BS7HMBHPDPYF takes $8.94 (6%), $140.06 after code | table row "JJNSOLAR 200W N-type Bifacial Solar Panel", Best tested code / Price after code | checkout: BS7HMBHPDPYF takes $8.94, $140.06 before tax | correct |
| 224 | JJNSOLAR 200W N-type Bifacial Solar Panel: buy link /go/jjnsolar-200w-n-type-bifacial-solar-panel | table row "JJNSOLAR 200W N-type Bifacial Solar Panel", Buy link | 302 → awin → jjnsolar.com/products/200w-n-type-bifacial-solar-panels-2pcs (product page); matches offers.json merchant_url; "200Wx1" | correct |
| 225 | JJNSOLAR 200W N-type Bifacial Solar Panel: name link /jjnsolar-200w-n-type-bifacial-solar-panel | table row "JJNSOLAR 200W N-type Bifacial Solar Panel", Product | 200, Dealectric page "JJNSOLAR 200W N-type Bifacial Solar Panel (single panel)" | correct |
| 226 | BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel: store price $15,430.00 | table row "BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel", Store price | the product URL redirects to the EnergyPro 6K overview page, which shows no price; the store's variant data for "3*EnergyPro 6K + AT1" says $15,430.00, 18:46–18:52 | could not verify |
| 227 | BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel: no stock note (orderable now) | table row "BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel", Store price cell | variant data: available; no ship notice (the product URL redirects to the EnergyPro 6K overview page) | correct |
| 228 | BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel: DEALECTRIC takes $771.50 (5%), $14,658.50 after code | table row "BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel", Best tested code / Price after code | 5% of $15,430.00 = $771.50; $15,430.00 − $771.50 = $14,658.50; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 229 | BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel: buy link /go/bluetti-3-energypro-6k-at1-smart-distribution-panel | table row "BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel", Buy link | 302 → awin → bluettipower.com/products/3-energypro-6k-at1 = merchant_url, but the store redirects that address to /pages/energypro-6k-home-energy-storage-system, an overview page with "Order Now" and "Free Consultation" and no price or 3-unit bundle | wrong |
| 230 | BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel: name link /bluetti-3-energypro-6k-at1-smart-distribution-panel | table row "BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel", Product | 200, Dealectric page "BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel" | correct |
| 231 | BLUETTI FridgePower + 3× BC200 Bundle: store price $3,596.00 | table row "BLUETTI FridgePower + 3× BC200 Bundle", Store price | $3,596.00 ("FridgePower + 3 × BC200"), 18:46–18:52 | correct |
| 232 | BLUETTI FridgePower + 3× BC200 Bundle: pre-order, ships late February 2027 (FridgePower) | table row "BLUETTI FridgePower + 3× BC200 Bundle", Store price cell | "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST)."; "*BC200 ships from mid-February"; orderable | correct |
| 233 | BLUETTI FridgePower + 3× BC200 Bundle: DEALECTRIC takes $179.80 (5%), $3,416.20 after code | table row "BLUETTI FridgePower + 3× BC200 Bundle", Best tested code / Price after code | 5% of $3,596.00 = $179.80; $3,596.00 − $179.80 = $3,416.20; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 234 | BLUETTI FridgePower + 3× BC200 Bundle: buy link /go/bluetti-fridgepower-3-bc200 | table row "BLUETTI FridgePower + 3× BC200 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/48876301091035:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "FridgePower + 3 × BC200" | correct |
| 235 | BLUETTI FridgePower + 3× BC200 Bundle: name link /bluetti-fridgepower-3-bc200 | table row "BLUETTI FridgePower + 3× BC200 Bundle", Product | 200, Dealectric page "BLUETTI FridgePower + 3× BC200 Bundle (8,064 Wh, 1,800 W)" | correct |
| 236 | BLUETTI Apex 200 + 500 W Solar Panel Kit: store price $2,199.00 | table row "BLUETTI Apex 200 + 500 W Solar Panel Kit", Store price | $2,199.00 ("Apex 200 + 500W"), 18:46–18:52 | correct |
| 237 | BLUETTI Apex 200 + 500 W Solar Panel Kit: pre-order, ships mid-February 2027 (Apex 200 power station) | table row "BLUETTI Apex 200 + 500 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*500W panel ships 1.20"; orderable | correct |
| 238 | BLUETTI Apex 200 + 500 W Solar Panel Kit: DEALECTRIC takes $109.95 (5%), $2,089.05 after code | table row "BLUETTI Apex 200 + 500 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,199.00 = $109.95; $2,199.00 − $109.95 = $2,089.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 239 | BLUETTI Apex 200 + 500 W Solar Panel Kit: buy link /go/bluetti-apex-200-500w-solar-kit | table row "BLUETTI Apex 200 + 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/50988811092187:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + 500W" | correct |
| 240 | BLUETTI Apex 200 + 500 W Solar Panel Kit: name link /bluetti-apex-200-500w-solar-kit | table row "BLUETTI Apex 200 + 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + 500 W Solar Panel Kit (2,560 Wh, 3,200 W)" | correct |
| 241 | BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit: store price $2,148.00 | table row "BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit", Store price | $2,148.00 ("Default Title"), 18:46–18:52 | correct |
| 242 | BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit: pre-order, ships Jan 20 | table row "BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit", Store price cell | "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)."; "*350W Panel ships on 1.20"; orderable | correct |
| 243 | BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit: DEALECTRIC takes $107.40 (5%), $2,040.60 after code | table row "BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,148.00 = $107.40; $2,148.00 − $107.40 = $2,040.60; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 244 | BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit: buy link /go/bluetti-elite-200-v2-2x350w-solar-kit | table row "BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/46252055068891:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Default Title" | correct |
| 245 | BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit: name link /bluetti-elite-200-v2-2x350w-solar-kit | table row "BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 200 V2 + 2× 350 W Solar Panel Kit (2,073.6 Wh, 2,600 W, " | correct |
| 246 | BLUETTI Apex 200 + 2× 200 W Solar Panel Kit: store price $2,099.00 | table row "BLUETTI Apex 200 + 2× 200 W Solar Panel Kit", Store price | $2,099.00 ("Apex 200 + 2 x 200W"), 18:46–18:52 | correct |
| 247 | BLUETTI Apex 200 + 2× 200 W Solar Panel Kit: pre-order, ships mid-February 2027 (Apex 200 power station) | table row "BLUETTI Apex 200 + 2× 200 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*200W panel ships from 1.19"; orderable | correct |
| 248 | BLUETTI Apex 200 + 2× 200 W Solar Panel Kit: DEALECTRIC takes $104.95 (5%), $1,994.05 after code | table row "BLUETTI Apex 200 + 2× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,099.00 = $104.95; $2,099.00 − $104.95 = $1,994.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 249 | BLUETTI Apex 200 + 2× 200 W Solar Panel Kit: buy link /go/bluetti-apex-200-2x200w-solar-kit | table row "BLUETTI Apex 200 + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/51037250060507:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + 2 x 200W" | correct |
| 250 | BLUETTI Apex 200 + 2× 200 W Solar Panel Kit: name link /bluetti-apex-200-2x200w-solar-kit | table row "BLUETTI Apex 200 + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + 2× 200 W Solar Panel Kit (2,560 Wh, 3,200 W, 400 W " | correct |
| 251 | BLUETTI Elite 300 + 500 W Solar Panel Kit: store price $2,048.00 | table row "BLUETTI Elite 300 + 500 W Solar Panel Kit", Store price | $2,048.00 ("Elite 300+500W"), 18:46–18:52 | correct |
| 252 | BLUETTI Elite 300 + 500 W Solar Panel Kit: pre-order, ships early February 2027 (Elite 300 power station) | table row "BLUETTI Elite 300 + 500 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 30 (PST): Ships starting early February (in order of purchase)."; "*500W panel ships 1.20"; orderable | correct |
| 253 | BLUETTI Elite 300 + 500 W Solar Panel Kit: DEALECTRIC takes $102.40 (5%), $1,945.60 after code | table row "BLUETTI Elite 300 + 500 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,048.00 = $102.40; $2,048.00 − $102.40 = $1,945.60; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 254 | BLUETTI Elite 300 + 500 W Solar Panel Kit: buy link /go/bluetti-elite-300-500w-solar-kit | table row "BLUETTI Elite 300 + 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/49004091605211:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 300+500W" | correct |
| 255 | BLUETTI Elite 300 + 500 W Solar Panel Kit: name link /bluetti-elite-300-500w-solar-kit | table row "BLUETTI Elite 300 + 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 300 + 500 W Solar Panel Kit (3,014.4 Wh, 2,400 W)" | correct |
| 256 | BLUETTI Apex 200 + 350 W Solar Panel Kit: store price $1,999.00 | table row "BLUETTI Apex 200 + 350 W Solar Panel Kit", Store price | $1,999.00 ("Apex 200 + 350W"), 18:46–18:52 | correct |
| 257 | BLUETTI Apex 200 + 350 W Solar Panel Kit: pre-order, ships mid-February 2027 (Apex 200 power station) | table row "BLUETTI Apex 200 + 350 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*350W Panel ships on 1.20"; orderable | correct |
| 258 | BLUETTI Apex 200 + 350 W Solar Panel Kit: DEALECTRIC takes $99.95 (5%), $1,899.05 after code | table row "BLUETTI Apex 200 + 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,999.00 = $99.95; $1,999.00 − $99.95 = $1,899.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 259 | BLUETTI Apex 200 + 350 W Solar Panel Kit: buy link /go/bluetti-apex-200-350w-solar-kit | table row "BLUETTI Apex 200 + 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/51037247144155:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + 350W" | correct |
| 260 | BLUETTI Apex 200 + 350 W Solar Panel Kit: name link /bluetti-apex-200-350w-solar-kit | table row "BLUETTI Apex 200 + 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + 350 W Solar Panel Kit (2,560 Wh, 3,200 W)" | correct |
| 261 | BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit: store price $1,999.00 | table row "BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit", Store price | $1,999.00 ("FridgePower + Charger 2 + DC Hub + 200W"), 18:46–18:52 | correct |
| 262 | BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit: pre-order, ships late February 2027 (FridgePower) | table row "BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit", Store price cell | "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST)."; "*200W panel ships from 1.19"; orderable | correct |
| 263 | BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit: DEALECTRIC takes $99.95 (5%), $1,899.05 after code | table row "BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,999.00 = $99.95; $1,999.00 − $99.95 = $1,899.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 264 | BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit: buy link /go/bluetti-fridgepower-charger-2-dc-hub-200w-solar-kit | table row "BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/50539156668635:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "FridgePower + Charger 2 + DC Hub + 200W" | correct |
| 265 | BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit: name link /bluetti-fridgepower-charger-2-dc-hub-200w-solar-kit | table row "BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI FridgePower + Charger 2 + DC Hub + 200 W Solar Panel Kit (2,01" | correct |
| 266 | BLUETTI Elite 400 + 2× 200 W Solar Panel Kit: store price $1,899.00 | table row "BLUETTI Elite 400 + 2× 200 W Solar Panel Kit", Store price | $1,899.00 ("Elite 400+2*200W"), 18:46–18:52 | correct |
| 267 | BLUETTI Elite 400 + 2× 200 W Solar Panel Kit: pre-order, ships early March 2027 (Elite 400 power station) | table row "BLUETTI Elite 400 + 2× 200 W Solar Panel Kit", Store price cell | "The Elite 400 is expected to ship in early March for orders placed on or after Nov. 29 (PST)."; "The Elite 400 is expected to ship in early-March for orders placed on or after Nov. 29 (PST)."; "*200W panel ships from 1.19"; orderable | correct |
| 268 | BLUETTI Elite 400 + 2× 200 W Solar Panel Kit: DEALECTRIC takes $94.95 (5%), $1,804.05 after code | table row "BLUETTI Elite 400 + 2× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,899.00 = $94.95; $1,899.00 − $94.95 = $1,804.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 269 | BLUETTI Elite 400 + 2× 200 W Solar Panel Kit: buy link /go/bluetti-elite-400-2x200w-solar-kit | table row "BLUETTI Elite 400 + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47915195859163:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 400+2*200W" | correct |
| 270 | BLUETTI Elite 400 + 2× 200 W Solar Panel Kit: name link /bluetti-elite-400-2x200w-solar-kit | table row "BLUETTI Elite 400 + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 400 + 2× 200 W Solar Panel Kit (3,840 Wh, 2,600 W, 400 W" | correct |
| 271 | BLUETTI Elite 400 + 350 W Solar Panel Kit: store price $1,849.00 | table row "BLUETTI Elite 400 + 350 W Solar Panel Kit", Store price | $1,849.00 ("Elite 400+350W"), 18:46–18:52 | correct |
| 272 | BLUETTI Elite 400 + 350 W Solar Panel Kit: pre-order, ships early March 2027 (Elite 400 power station) | table row "BLUETTI Elite 400 + 350 W Solar Panel Kit", Store price cell | "The Elite 400 is expected to ship in early March for orders placed on or after Nov. 29 (PST)."; "The Elite 400 is expected to ship in early-March for orders placed on or after Nov. 29 (PST)."; "*350W Panel ships on 1.20"; orderable | correct |
| 273 | BLUETTI Elite 400 + 350 W Solar Panel Kit: DEALECTRIC takes $92.45 (5%), $1,756.55 after code | table row "BLUETTI Elite 400 + 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,849.00 = $92.45; $1,849.00 − $92.45 = $1,756.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 274 | BLUETTI Elite 400 + 350 W Solar Panel Kit: buy link /go/bluetti-elite-400-350w-solar-kit | table row "BLUETTI Elite 400 + 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47915195760859:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 400+350W" | correct |
| 275 | BLUETTI Elite 400 + 350 W Solar Panel Kit: name link /bluetti-elite-400-350w-solar-kit | table row "BLUETTI Elite 400 + 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 400 + 350 W Solar Panel Kit (3,840 Wh, 2,600 W)" | correct |
| 276 | BLUETTI Apex 200 + Charger 2 Bundle: store price $1,799.00 | table row "BLUETTI Apex 200 + Charger 2 Bundle", Store price | $1,799.00 ("Apex 200 + Charger 2"), 18:46–18:52 | correct |
| 277 | BLUETTI Apex 200 + Charger 2 Bundle: pre-order, ships mid-February 2027 (Apex 200) | table row "BLUETTI Apex 200 + Charger 2 Bundle", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; orderable | correct |
| 278 | BLUETTI Apex 200 + Charger 2 Bundle: DEALECTRIC takes $89.95 (5%), $1,709.05 after code | table row "BLUETTI Apex 200 + Charger 2 Bundle", Best tested code / Price after code | 5% of $1,799.00 = $89.95; $1,799.00 − $89.95 = $1,709.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 279 | BLUETTI Apex 200 + Charger 2 Bundle: buy link /go/bluetti-apex-200-charger-2-bundle | table row "BLUETTI Apex 200 + Charger 2 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/50988802375899:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + Charger 2" | correct |
| 280 | BLUETTI Apex 200 + Charger 2 Bundle: name link /bluetti-apex-200-charger-2-bundle | table row "BLUETTI Apex 200 + Charger 2 Bundle", Product | 200, Dealectric page "BLUETTI Apex 200 + Charger 2 Bundle (2,560 Wh, 3,200 W)" | correct |
| 281 | BLUETTI Elite 400 + Charger 2 Bundle: store price $1,799.00 | table row "BLUETTI Elite 400 + Charger 2 Bundle", Store price | $1,799.00 ("Elite 400 + Charger 2"), 18:46–18:52 | correct |
| 282 | BLUETTI Elite 400 + Charger 2 Bundle: pre-order, ships early March 2027 (Elite 400) | table row "BLUETTI Elite 400 + Charger 2 Bundle", Store price cell | "The Elite 400 is expected to ship in early March for orders placed on or after Nov. 29 (PST)."; "The Elite 400 is expected to ship in early-March for orders placed on or after Nov. 29 (PST)."; orderable | correct |
| 283 | BLUETTI Elite 400 + Charger 2 Bundle: DEALECTRIC takes $89.95 (5%), $1,709.05 after code | table row "BLUETTI Elite 400 + Charger 2 Bundle", Best tested code / Price after code | 5% of $1,799.00 = $89.95; $1,799.00 − $89.95 = $1,709.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 284 | BLUETTI Elite 400 + Charger 2 Bundle: buy link /go/bluetti-elite-400-charger-2-bundle | table row "BLUETTI Elite 400 + Charger 2 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/48104621736155:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 400 + Charger 2" | correct |
| 285 | BLUETTI Elite 400 + Charger 2 Bundle: name link /bluetti-elite-400-charger-2-bundle | table row "BLUETTI Elite 400 + Charger 2 Bundle", Product | 200, Dealectric page "BLUETTI Elite 400 + Charger 2 Bundle (3,840 Wh, 2,600 W)" | correct |
| 286 | BLUETTI 2× FridgePower Pack: store price $1,799.00 | table row "BLUETTI 2× FridgePower Pack", Store price | $1,799.00 ("FridgePower × 2"), 18:46–18:52 | correct |
| 287 | BLUETTI 2× FridgePower Pack: pre-order, ships late February 2027 (FridgePower) | table row "BLUETTI 2× FridgePower Pack", Store price cell | "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST)."; orderable | correct |
| 288 | BLUETTI 2× FridgePower Pack: DEALECTRIC takes $89.95 (5%), $1,709.05 after code | table row "BLUETTI 2× FridgePower Pack", Best tested code / Price after code | 5% of $1,799.00 = $89.95; $1,799.00 − $89.95 = $1,709.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 289 | BLUETTI 2× FridgePower Pack: buy link /go/bluetti-fridgepower-2-pack | table row "BLUETTI 2× FridgePower Pack", Buy link | 302 → awin → www.bluettipower.com/cart/48963182133467:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "FridgePower × 2" | correct |
| 290 | BLUETTI 2× FridgePower Pack: name link /bluetti-fridgepower-2-pack | table row "BLUETTI 2× FridgePower Pack", Product | 200, Dealectric page "BLUETTI 2× FridgePower Pack (2× 2,016 Wh, 1,800 W)" | correct |
| 291 | BLUETTI FridgePower + BC200 Bundle: store price $1,799.00 | table row "BLUETTI FridgePower + BC200 Bundle", Store price | $1,799.00 ("FridgePower + BC200"), 18:46–18:52 | correct |
| 292 | BLUETTI FridgePower + BC200 Bundle: pre-order, ships late February 2027 (FridgePower) | table row "BLUETTI FridgePower + BC200 Bundle", Store price cell | "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST)."; "*BC200 ships from mid-February"; orderable | correct |
| 293 | BLUETTI FridgePower + BC200 Bundle: DEALECTRIC takes $89.95 (5%), $1,709.05 after code | table row "BLUETTI FridgePower + BC200 Bundle", Best tested code / Price after code | 5% of $1,799.00 = $89.95; $1,799.00 − $89.95 = $1,709.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 294 | BLUETTI FridgePower + BC200 Bundle: buy link /go/bluetti-fridgepower-bc200 | table row "BLUETTI FridgePower + BC200 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/48876295160027:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "FridgePower + BC200" | correct |
| 295 | BLUETTI FridgePower + BC200 Bundle: name link /bluetti-fridgepower-bc200 | table row "BLUETTI FridgePower + BC200 Bundle", Product | 200, Dealectric page "BLUETTI FridgePower + BC200 Bundle (4,032 Wh, 1,800 W)" | correct |
| 296 | BLUETTI Apex 200 + 200 W Solar Panel Kit: store price $1,699.00 | table row "BLUETTI Apex 200 + 200 W Solar Panel Kit", Store price | $1,699.00 ("Apex 200 + 200W"), 18:46–18:52 | correct |
| 297 | BLUETTI Apex 200 + 200 W Solar Panel Kit: pre-order, ships mid-February 2027 (Apex 200 power station) | table row "BLUETTI Apex 200 + 200 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*200W panel ships from 1.19"; orderable | correct |
| 298 | BLUETTI Apex 200 + 200 W Solar Panel Kit: DEALECTRIC takes $84.95 (5%), $1,614.05 after code | table row "BLUETTI Apex 200 + 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,699.00 = $84.95; $1,699.00 − $84.95 = $1,614.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 299 | BLUETTI Apex 200 + 200 W Solar Panel Kit: buy link /go/bluetti-apex-200-200w-solar-kit | table row "BLUETTI Apex 200 + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/51037246816475:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + 200W" | correct |
| 300 | BLUETTI Apex 200 + 200 W Solar Panel Kit: name link /bluetti-apex-200-200w-solar-kit | table row "BLUETTI Apex 200 + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + 200 W Solar Panel Kit (2,560 Wh, 3,200 W)" | correct |
| 301 | BLUETTI Elite 300 + 2× 200 W Solar Panel Kit: store price $1,699.00 | table row "BLUETTI Elite 300 + 2× 200 W Solar Panel Kit", Store price | $1,699.00 ("Elite 300+2*200W"), 18:46–18:52 | correct |
| 302 | BLUETTI Elite 300 + 2× 200 W Solar Panel Kit: pre-order, ships early February 2027 (Elite 300 power station) | table row "BLUETTI Elite 300 + 2× 200 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 30 (PST): Ships starting early February (in order of purchase)."; "*200W panel ships from 1.19"; orderable | correct |
| 303 | BLUETTI Elite 300 + 2× 200 W Solar Panel Kit: DEALECTRIC takes $84.95 (5%), $1,614.05 after code | table row "BLUETTI Elite 300 + 2× 200 W Solar Panel Kit", Best tested code / Price after code | checkout: DEALECTRIC takes $84.95, $1,614.05 before tax | correct |
| 304 | BLUETTI Elite 300 + 2× 200 W Solar Panel Kit: buy link /go/bluetti-elite-300-2x200w-solar-kit | table row "BLUETTI Elite 300 + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/48309261697243:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 300+2*200W" | correct |
| 305 | BLUETTI Elite 300 + 2× 200 W Solar Panel Kit: name link /bluetti-elite-300-2x200w-solar-kit | table row "BLUETTI Elite 300 + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 300 + 2× 200 W Solar Panel Kit (3,014.4 Wh, 2,400 W, 400" | correct |
| 306 | BLUETTI FridgePower + Charger 2 + DC Hub Bundle: store price $1,699.00 | table row "BLUETTI FridgePower + Charger 2 + DC Hub Bundle", Store price | $1,699.00 ("FridgePower + Charger 2 + DC Hub"), 18:46–18:52 | correct |
| 307 | BLUETTI FridgePower + Charger 2 + DC Hub Bundle: pre-order, ships late February 2027 (FridgePower) | table row "BLUETTI FridgePower + Charger 2 + DC Hub Bundle", Store price cell | "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST)."; orderable | correct |
| 308 | BLUETTI FridgePower + Charger 2 + DC Hub Bundle: DEALECTRIC takes $84.95 (5%), $1,614.05 after code | table row "BLUETTI FridgePower + Charger 2 + DC Hub Bundle", Best tested code / Price after code | 5% of $1,699.00 = $84.95; $1,699.00 − $84.95 = $1,614.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 309 | BLUETTI FridgePower + Charger 2 + DC Hub Bundle: buy link /go/bluetti-fridgepower-charger-2-dc-hub | table row "BLUETTI FridgePower + Charger 2 + DC Hub Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/50539093917915:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "FridgePower + Charger 2 + DC Hub" | correct |
| 310 | BLUETTI FridgePower + Charger 2 + DC Hub Bundle: name link /bluetti-fridgepower-charger-2-dc-hub | table row "BLUETTI FridgePower + Charger 2 + DC Hub Bundle", Product | 200, Dealectric page "BLUETTI FridgePower + Charger 2 + DC Hub Bundle (2,016 Wh, 1,800 W)" | correct |
| 311 | BLUETTI Elite 300 + 350 W Solar Panel Kit: store price $1,649.00 | table row "BLUETTI Elite 300 + 350 W Solar Panel Kit", Store price | $1,649.00 ("Elite 300+350W"), 18:46–18:52 | correct |
| 312 | BLUETTI Elite 300 + 350 W Solar Panel Kit: pre-order, ships early February 2027 (Elite 300 power station) | table row "BLUETTI Elite 300 + 350 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 30 (PST): Ships starting early February (in order of purchase)."; "*350W Panel ships on 1.20"; orderable | correct |
| 313 | BLUETTI Elite 300 + 350 W Solar Panel Kit: DEALECTRIC takes $82.45 (5%), $1,566.55 after code | table row "BLUETTI Elite 300 + 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,649.00 = $82.45; $1,649.00 − $82.45 = $1,566.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 314 | BLUETTI Elite 300 + 350 W Solar Panel Kit: buy link /go/bluetti-elite-300-350w-solar-kit | table row "BLUETTI Elite 300 + 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/48309261664475:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 300+350W" | correct |
| 315 | BLUETTI Elite 300 + 350 W Solar Panel Kit: name link /bluetti-elite-300-350w-solar-kit | table row "BLUETTI Elite 300 + 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 300 + 350 W Solar Panel Kit (3,014.4 Wh, 2,400 W)" | correct |
| 316 | BLUETTI Elite 400 + Charger 1 Bundle: store price $1,599.00 | table row "BLUETTI Elite 400 + Charger 1 Bundle", Store price | $1,599.00 ("Elite 400+Charger 1"), 18:46–18:52 | correct |
| 317 | BLUETTI Elite 400 + Charger 1 Bundle: pre-order, ships early March 2027 (Elite 400) | table row "BLUETTI Elite 400 + Charger 1 Bundle", Store price cell | "The Elite 400 is expected to ship in early March for orders placed on or after Nov. 29 (PST)."; "The Elite 400 is expected to ship in early-March for orders placed on or after Nov. 29 (PST)."; orderable | correct |
| 318 | BLUETTI Elite 400 + Charger 1 Bundle: DEALECTRIC takes $79.95 (5%), $1,519.05 after code | table row "BLUETTI Elite 400 + Charger 1 Bundle", Best tested code / Price after code | 5% of $1,599.00 = $79.95; $1,599.00 − $79.95 = $1,519.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 319 | BLUETTI Elite 400 + Charger 1 Bundle: buy link /go/bluetti-elite-400-charger-1-bundle | table row "BLUETTI Elite 400 + Charger 1 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/47915196776667:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 400+Charger 1" | correct |
| 320 | BLUETTI Elite 400 + Charger 1 Bundle: name link /bluetti-elite-400-charger-1-bundle | table row "BLUETTI Elite 400 + Charger 1 Bundle", Product | 200, Dealectric page "BLUETTI Elite 400 + Charger 1 Bundle (3,840 Wh, 2,600 W)" | correct |
| 321 | BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit: store price $1,499.00 | table row "BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit", Store price | $1,499.00 ("Default Title"), 18:46–18:52 | correct |
| 322 | BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit: pre-order, ships Jan 19 | table row "BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit", Store price cell | "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)."; "*200W panel ships from 1.19"; orderable | correct |
| 323 | BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit: DEALECTRIC takes $74.95 (5%), $1,424.05 after code | table row "BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit", Best tested code / Price after code | checkout: DEALECTRIC takes $74.95, $1,424.05 before tax | correct |
| 324 | BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit: buy link /go/bluetti-elite-200-v2-2x200w-solar-kit | table row "BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/46252055363803:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Default Title" | correct |
| 325 | BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit: name link /bluetti-elite-200-v2-2x200w-solar-kit | table row "BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 200 V2 + 2× 200 W Solar Panel Kit (2,073.6 Wh, 2,600 W, " | correct |
| 326 | BLUETTI Elite 400 Portable Power Station: store price $1,499.00 | table row "BLUETTI Elite 400 Portable Power Station", Store price | $1,499.00 ("Elite 400"), 18:46–18:52 | correct |
| 327 | BLUETTI Elite 400 Portable Power Station: pre-order, ships early March 2027 | table row "BLUETTI Elite 400 Portable Power Station", Store price cell | "The Elite 400 is expected to ship in early March for orders placed on or after Nov. 29 (PST)."; "The Elite 400 is expected to ship in early-March for orders placed on or after Nov. 29 (PST)."; orderable | correct |
| 328 | BLUETTI Elite 400 Portable Power Station: DEALECTRIC takes $74.95 (5%), $1,424.05 after code | table row "BLUETTI Elite 400 Portable Power Station", Best tested code / Price after code | 5% of $1,499.00 = $74.95; $1,499.00 − $74.95 = $1,424.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 329 | BLUETTI Elite 400 Portable Power Station: buy link /go/bluetti-elite-400 | table row "BLUETTI Elite 400 Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/products/elite-400-portable-power-station (product page); matches offers.json merchant_url; "Elite 400" | correct |
| 330 | BLUETTI Elite 400 Portable Power Station: name link /bluetti-elite-400 | table row "BLUETTI Elite 400 Portable Power Station", Product | 200, Dealectric page "BLUETTI Elite 400 Portable Power Station, 3,840 Wh, 2,600 W" | correct |
| 331 | BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit: store price $1,498.00 | table row "BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit", Store price | $1,498.00 ("Pioneer Na+2*200W"), 18:46–18:52 | correct |
| 332 | BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit: pre-order, ships Jan 19 | table row "BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit", Store price cell | orderable; the page data carries the 200 W panel notice "expected to ship on Jan. 19 for orders placed on or after Nov. 26 (PST)" | correct |
| 333 | BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit: DEALECTRIC takes $74.90 (5%), $1,423.10 after code | table row "BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,498.00 = $74.90; $1,498.00 − $74.90 = $1,423.10; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 334 | BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit: buy link /go/bluetti-pioneer-na-2x200w-solar-kit | table row "BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47699996737755:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Pioneer Na+2*200W" | correct |
| 335 | BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit: name link /bluetti-pioneer-na-2x200w-solar-kit | table row "BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Pioneer Na + 2× 200 W Solar Panel Kit (900 Wh, 1,500 W, 400 W " | correct |
| 336 | BLUETTI Elite 200 V2 + 350 W Solar Panel Kit: store price $1,449.00 | table row "BLUETTI Elite 200 V2 + 350 W Solar Panel Kit", Store price | $1,449.00 ("Elite 200 V2+350W"), 18:46–18:52 | correct |
| 337 | BLUETTI Elite 200 V2 + 350 W Solar Panel Kit: pre-order, ships Jan 20 | table row "BLUETTI Elite 200 V2 + 350 W Solar Panel Kit", Store price cell | "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)."; "*350W Panel ships on 1.20"; orderable | correct |
| 338 | BLUETTI Elite 200 V2 + 350 W Solar Panel Kit: DEALECTRIC takes $72.45 (5%), $1,376.55 after code | table row "BLUETTI Elite 200 V2 + 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,449.00 = $72.45; $1,449.00 − $72.45 = $1,376.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 339 | BLUETTI Elite 200 V2 + 350 W Solar Panel Kit: buy link /go/bluetti-elite-200-v2-350w-solar-kit | table row "BLUETTI Elite 200 V2 + 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/48163031548123:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 200 V2+350W" | correct |
| 340 | BLUETTI Elite 200 V2 + 350 W Solar Panel Kit: name link /bluetti-elite-200-v2-350w-solar-kit | table row "BLUETTI Elite 200 V2 + 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 200 V2 + 350 W Solar Panel Kit (2,073.6 Wh, 2,600 W)" | correct |
| 341 | BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit: store price $1,448.00 | table row "BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit", Store price | $1,448.00 ("Elite 200 V2+200W+Charger 1"), 18:46–18:52 | correct |
| 342 | BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit: pre-order, ships Jan 19 | table row "BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit", Store price cell | station: "expected to ship in early January for orders placed on or after Nov. 17"; 200 W panel "ships from 1.19" | correct |
| 343 | BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit: DEALECTRIC takes $72.40 (5%), $1,375.60 after code | table row "BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,448.00 = $72.40; $1,448.00 − $72.40 = $1,375.60; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 344 | BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit: buy link /go/bluetti-elite-200-v2-charger-1-200w-solar-kit | table row "BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/46866600296667:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 200 V2+200W+Charger 1" | correct |
| 345 | BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit: name link /bluetti-elite-200-v2-charger-1-200w-solar-kit | table row "BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 200 V2 + Charger 1 + 200 W Solar Panel Kit (2,073.6 Wh, " | correct |
| 346 | BLUETTI Elite 300 Portable Power Station: store price $1,299.00 | table row "BLUETTI Elite 300 Portable Power Station", Store price | $1,299.00 ("Elite 300"), 18:46–18:52 | correct |
| 347 | BLUETTI Elite 300 Portable Power Station: BLUETTI says orders placed since Nov. 30 ship starting early February | table row "BLUETTI Elite 300 Portable Power Station", Store price cell | "Orders placed on or after Nov. 30 (PST): Ships starting early February (in order of purchase)."; orderable | correct |
| 348 | BLUETTI Elite 300 Portable Power Station: DEALECTRIC takes $64.95 (5%), $1,234.05 after code | table row "BLUETTI Elite 300 Portable Power Station", Best tested code / Price after code | 5% of $1,299.00 = $64.95; $1,299.00 − $64.95 = $1,234.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 349 | BLUETTI Elite 300 Portable Power Station: buy link /go/bluetti-elite-300 | table row "BLUETTI Elite 300 Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/48309260058843:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 300" | correct |
| 350 | BLUETTI Elite 300 Portable Power Station: name link /bluetti-elite-300 | table row "BLUETTI Elite 300 Portable Power Station", Product | 200, Dealectric page "BLUETTI Elite 300 Portable Power Station" | correct |
| 351 | BLUETTI Pioneer Na + 350 W Solar Panel Kit: store price $1,299.00 | table row "BLUETTI Pioneer Na + 350 W Solar Panel Kit", Store price | $1,299.00 ("Pioneer Na+350W"), 18:46–18:52 | correct |
| 352 | BLUETTI Pioneer Na + 350 W Solar Panel Kit: pre-order, ships Jan 20 | table row "BLUETTI Pioneer Na + 350 W Solar Panel Kit", Store price cell | "*350W Panel ships on 1.20"; orderable | correct |
| 353 | BLUETTI Pioneer Na + 350 W Solar Panel Kit: DEALECTRIC takes $64.95 (5%), $1,234.05 after code | table row "BLUETTI Pioneer Na + 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,299.00 = $64.95; $1,299.00 − $64.95 = $1,234.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 354 | BLUETTI Pioneer Na + 350 W Solar Panel Kit: buy link /go/bluetti-pioneer-na-350w-solar-kit | table row "BLUETTI Pioneer Na + 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47699995492571:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Pioneer Na+350W" | correct |
| 355 | BLUETTI Pioneer Na + 350 W Solar Panel Kit: name link /bluetti-pioneer-na-350w-solar-kit | table row "BLUETTI Pioneer Na + 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Pioneer Na + 350 W Solar Panel Kit (900 Wh, 1,500 W)" | correct |
| 356 | BLUETTI Elite 200 V2 + Charger 2 Bundle: store price $1,299.00 | table row "BLUETTI Elite 200 V2 + Charger 2 Bundle", Store price | $1,299.00 ("Elite 200 V2 + Charger 2"), 18:46–18:52 | correct |
| 357 | BLUETTI Elite 200 V2 + Charger 2 Bundle: pre-order, ships early January 2027 (Elite 200 V2) | table row "BLUETTI Elite 200 V2 + Charger 2 Bundle", Store price cell | "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)."; orderable | correct |
| 358 | BLUETTI Elite 200 V2 + Charger 2 Bundle: DEALECTRIC takes $64.95 (5%), $1,234.05 after code | table row "BLUETTI Elite 200 V2 + Charger 2 Bundle", Best tested code / Price after code | 5% of $1,299.00 = $64.95; $1,299.00 − $64.95 = $1,234.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 359 | BLUETTI Elite 200 V2 + Charger 2 Bundle: buy link /go/bluetti-elite-200-v2-charger-2-bundle | table row "BLUETTI Elite 200 V2 + Charger 2 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/48105312321755:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 200 V2 + Charger 2" | correct |
| 360 | BLUETTI Elite 200 V2 + Charger 2 Bundle: name link /bluetti-elite-200-v2-charger-2-bundle | table row "BLUETTI Elite 200 V2 + Charger 2 Bundle", Product | 200, Dealectric page "BLUETTI Elite 200 V2 + Charger 2 Bundle (2,073.6 Wh, 2,600 W)" | correct |
| 361 | BLUETTI Elite 200 V2 + 200 W Solar Panel Kit: store price $1,199.00 | table row "BLUETTI Elite 200 V2 + 200 W Solar Panel Kit", Store price | $1,199.00 ("BLUETTI Elite 200 V2+200W Solar"), 18:46–18:52 | correct |
| 362 | BLUETTI Elite 200 V2 + 200 W Solar Panel Kit: pre-order, ships Jan 19 | table row "BLUETTI Elite 200 V2 + 200 W Solar Panel Kit", Store price cell | "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)."; "*200W panel ships from 1.19"; orderable | correct |
| 363 | BLUETTI Elite 200 V2 + 200 W Solar Panel Kit: DEALECTRIC takes $59.95 (5%), $1,139.05 after code | table row "BLUETTI Elite 200 V2 + 200 W Solar Panel Kit", Best tested code / Price after code | checkout: DEALECTRIC takes $59.95, $1,139.05 before tax | correct |
| 364 | BLUETTI Elite 200 V2 + 200 W Solar Panel Kit: buy link /go/bluetti-elite-200-v2-200w-solar-kit | table row "BLUETTI Elite 200 V2 + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/46645791162587:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "BLUETTI Elite 200 V2+200W Solar" | correct |
| 365 | BLUETTI Elite 200 V2 + 200 W Solar Panel Kit: name link /bluetti-elite-200-v2-200w-solar-kit | table row "BLUETTI Elite 200 V2 + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 200 V2 + 200 W Solar Panel Kit (2,073.6 Wh, 2,600 W)" | correct |
| 366 | BLUETTI Apex 200 Expandable Power Station: store price $1,199.00 | table row "BLUETTI Apex 200 Expandable Power Station", Store price | $1,199.00 ("Apex 200"), 18:46–18:52 | correct |
| 367 | BLUETTI Apex 200 Expandable Power Station: pre-order, ships mid-February 2027 | table row "BLUETTI Apex 200 Expandable Power Station", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; orderable | correct |
| 368 | BLUETTI Apex 200 Expandable Power Station: DEALECTRIC takes $59.95 (5%), $1,139.05 after code | table row "BLUETTI Apex 200 Expandable Power Station", Best tested code / Price after code | 5% of $1,199.00 = $59.95; $1,199.00 − $59.95 = $1,139.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 369 | BLUETTI Apex 200 Expandable Power Station: buy link /go/bluetti-apex-200 | table row "BLUETTI Apex 200 Expandable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/50933675655387:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200" | correct |
| 370 | BLUETTI Apex 200 Expandable Power Station: name link /bluetti-apex-200 | table row "BLUETTI Apex 200 Expandable Power Station", Product | 200, Dealectric page "BLUETTI Apex 200 Expandable Power Station (2,560 Wh, 3,200 W, 120 V)" | correct |
| 371 | BLUETTI Pioneer Na + Charger 2 Bundle: store price $1,199.00 | table row "BLUETTI Pioneer Na + Charger 2 Bundle", Store price | $1,199.00 ("Pioneer Na+Charger 2"), 18:46–18:52 | correct |
| 372 | BLUETTI Pioneer Na + Charger 2 Bundle: no stock note (orderable now) | table row "BLUETTI Pioneer Na + Charger 2 Bundle", Store price cell | no ship notice; orderable | correct |
| 373 | BLUETTI Pioneer Na + Charger 2 Bundle: DEALECTRIC takes $59.95 (5%), $1,139.05 after code | table row "BLUETTI Pioneer Na + Charger 2 Bundle", Best tested code / Price after code | 5% of $1,199.00 = $59.95; $1,199.00 − $59.95 = $1,139.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 374 | BLUETTI Pioneer Na + Charger 2 Bundle: buy link /go/bluetti-pioneer-na-charger-2-bundle | table row "BLUETTI Pioneer Na + Charger 2 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/50539069145307:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Pioneer Na+Charger 2" | correct |
| 375 | BLUETTI Pioneer Na + Charger 2 Bundle: name link /bluetti-pioneer-na-charger-2-bundle | table row "BLUETTI Pioneer Na + Charger 2 Bundle", Product | 200, Dealectric page "BLUETTI Pioneer Na + Charger 2 Bundle (900 Wh, 1,500 W)" | correct |
| 376 | BLUETTI Elite 100 V2 + 350 W Solar Panel Kit: store price $1,099.00 | table row "BLUETTI Elite 100 V2 + 350 W Solar Panel Kit", Store price | $1,099.00 ("Elite 100 V2+350W Solar"), 18:46–18:52 | correct |
| 377 | BLUETTI Elite 100 V2 + 350 W Solar Panel Kit: pre-order, ships Jan 20 | table row "BLUETTI Elite 100 V2 + 350 W Solar Panel Kit", Store price cell | "The Elite 100 V2 is expected to begin shipping in late December for orders placed on or after Nov. 19 (PST)."; "*350W Panel ships on 1.20"; orderable | correct |
| 378 | BLUETTI Elite 100 V2 + 350 W Solar Panel Kit: DEALECTRIC takes $54.95 (5%), $1,044.05 after code | table row "BLUETTI Elite 100 V2 + 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,099.00 = $54.95; $1,099.00 − $54.95 = $1,044.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 379 | BLUETTI Elite 100 V2 + 350 W Solar Panel Kit: buy link /go/bluetti-elite-100-v2-350w-solar-kit | table row "BLUETTI Elite 100 V2 + 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47048303444187:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 V2+350W Solar" | correct |
| 380 | BLUETTI Elite 100 V2 + 350 W Solar Panel Kit: name link /bluetti-elite-100-v2-350w-solar-kit | table row "BLUETTI Elite 100 V2 + 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 100 V2 + 350 W Solar Panel Kit (1,024 Wh, 1,800 W)" | correct |
| 381 | BLUETTI Pioneer Na + 200 W Solar Panel Kit: store price $1,099.00 | table row "BLUETTI Pioneer Na + 200 W Solar Panel Kit", Store price | $1,099.00 ("Pioneer Na+200W"), 18:46–18:52 | correct |
| 382 | BLUETTI Pioneer Na + 200 W Solar Panel Kit: pre-order, ships Jan 19 | table row "BLUETTI Pioneer Na + 200 W Solar Panel Kit", Store price cell | "*200W panel ships from 1.19"; orderable | correct |
| 383 | BLUETTI Pioneer Na + 200 W Solar Panel Kit: DEALECTRIC takes $54.95 (5%), $1,044.05 after code | table row "BLUETTI Pioneer Na + 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,099.00 = $54.95; $1,099.00 − $54.95 = $1,044.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 384 | BLUETTI Pioneer Na + 200 W Solar Panel Kit: buy link /go/bluetti-pioneer-na-200w-solar-kit | table row "BLUETTI Pioneer Na + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47699995295963:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Pioneer Na+200W" | correct |
| 385 | BLUETTI Pioneer Na + 200 W Solar Panel Kit: name link /bluetti-pioneer-na-200w-solar-kit | table row "BLUETTI Pioneer Na + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Pioneer Na + 200 W Solar Panel Kit (900 Wh, 1,500 W)" | correct |
| 386 | BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle: store price $1,099.00 | table row "BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle", Store price | $1,099.00 ("Default Title"), 18:46–18:52 | correct |
| 387 | BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle: pre-order, ships early January 2027 (Elite 200 V2) | table row "BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle", Store price cell | "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)."; orderable | correct |
| 388 | BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle: DEALECTRIC takes $54.95 (5%), $1,044.05 after code | table row "BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle", Best tested code / Price after code | 5% of $1,099.00 = $54.95; $1,099.00 − $54.95 = $1,044.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 389 | BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle: buy link /go/bluetti-elite-200-v2-charger-1-bundle | table row "BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle", Buy link | 302 → awin → www.bluettipower.com/products/elite-200-v2-charger-1-dc-input-cable (product page); matches offers.json merchant_url; "Default Title" | correct |
| 390 | BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle: name link /bluetti-elite-200-v2-charger-1-bundle | table row "BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle", Product | 200, Dealectric page "BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle (2,07" | correct |
| 391 | BLUETTI Elite 100 mini + 350 W Solar Panel Kit: store price $999.00 | table row "BLUETTI Elite 100 mini + 350 W Solar Panel Kit", Store price | $999.00 ("Elite 100 mini + 350W"), 18:46–18:52 | correct |
| 392 | BLUETTI Elite 100 mini + 350 W Solar Panel Kit: pre-order, ships Jan 20 | table row "BLUETTI Elite 100 mini + 350 W Solar Panel Kit", Store price cell | "*350W Panel ships on 1.20"; orderable | correct |
| 393 | BLUETTI Elite 100 mini + 350 W Solar Panel Kit: DEALECTRIC takes $49.95 (5%), $949.05 after code | table row "BLUETTI Elite 100 mini + 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $999.00 = $49.95; $999.00 − $49.95 = $949.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 394 | BLUETTI Elite 100 mini + 350 W Solar Panel Kit: buy link /go/bluetti-elite-100-mini-350w-solar-kit | table row "BLUETTI Elite 100 mini + 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/49212170731739:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 mini + 350W" | correct |
| 395 | BLUETTI Elite 100 mini + 350 W Solar Panel Kit: name link /bluetti-elite-100-mini-350w-solar-kit | table row "BLUETTI Elite 100 mini + 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 100 mini + 350 W Solar Panel Kit (1,004.8 Wh, 700 W)" | correct |
| 396 | BLUETTI Elite 200 V2 Portable Power Station: store price $949.00 | table row "BLUETTI Elite 200 V2 Portable Power Station", Store price | $949.00 ("Default Title"), 18:46–18:52 | correct |
| 397 | BLUETTI Elite 200 V2 Portable Power Station: BLUETTI expects orders placed since Nov. 17 to ship in early January | table row "BLUETTI Elite 200 V2 Portable Power Station", Store price cell | "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)."; orderable | correct |
| 398 | BLUETTI Elite 200 V2 Portable Power Station: DEALECTRIC takes $47.45 (5%), $901.55 after code | table row "BLUETTI Elite 200 V2 Portable Power Station", Best tested code / Price after code | 5% of $949.00 = $47.45; $949.00 − $47.45 = $901.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 399 | BLUETTI Elite 200 V2 Portable Power Station: buy link /go/bluetti-elite-200-v2 | table row "BLUETTI Elite 200 V2 Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/46252054544603:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Default Title" | correct |
| 400 | BLUETTI Elite 200 V2 Portable Power Station: name link /bluetti-elite-200-v2 | table row "BLUETTI Elite 200 V2 Portable Power Station", Product | 200, Dealectric page "BLUETTI Elite 200 V2 Portable Power Station" | correct |
| 401 | BLUETTI Pioneer Na + 100 W Solar Panel Kit: store price $949.00 | table row "BLUETTI Pioneer Na + 100 W Solar Panel Kit", Store price | $949.00 ("Pioneer Na+100W"), 18:46–18:52 | correct |
| 402 | BLUETTI Pioneer Na + 100 W Solar Panel Kit: no stock note (orderable now) | table row "BLUETTI Pioneer Na + 100 W Solar Panel Kit", Store price cell | no ship notice; orderable | correct |
| 403 | BLUETTI Pioneer Na + 100 W Solar Panel Kit: DEALECTRIC takes $47.45 (5%), $901.55 after code | table row "BLUETTI Pioneer Na + 100 W Solar Panel Kit", Best tested code / Price after code | 5% of $949.00 = $47.45; $949.00 − $47.45 = $901.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 404 | BLUETTI Pioneer Na + 100 W Solar Panel Kit: buy link /go/bluetti-pioneer-na-100w-solar-kit | table row "BLUETTI Pioneer Na + 100 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47699993657563:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Pioneer Na+100W" | correct |
| 405 | BLUETTI Pioneer Na + 100 W Solar Panel Kit: name link /bluetti-pioneer-na-100w-solar-kit | table row "BLUETTI Pioneer Na + 100 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Pioneer Na + 100 W Solar Panel Kit (900 Wh, 1,500 W)" | correct |
| 406 | BLUETTI Pioneer Na Sodium-Ion Portable Power Station: store price $899.00 | table row "BLUETTI Pioneer Na Sodium-Ion Portable Power Station", Store price | $899.00 ("Pioneer Na"), 18:46–18:52 | correct |
| 407 | BLUETTI Pioneer Na Sodium-Ion Portable Power Station: no stock note (orderable now) | table row "BLUETTI Pioneer Na Sodium-Ion Portable Power Station", Store price cell | no ship notice; orderable | correct |
| 408 | BLUETTI Pioneer Na Sodium-Ion Portable Power Station: DEALECTRIC takes $44.95 (5%), $854.05 after code | table row "BLUETTI Pioneer Na Sodium-Ion Portable Power Station", Best tested code / Price after code | 5% of $899.00 = $44.95; $899.00 − $44.95 = $854.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 409 | BLUETTI Pioneer Na Sodium-Ion Portable Power Station: buy link /go/bluetti-pioneer-na | table row "BLUETTI Pioneer Na Sodium-Ion Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/47699009143003:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Pioneer Na" | correct |
| 410 | BLUETTI Pioneer Na Sodium-Ion Portable Power Station: name link /bluetti-pioneer-na | table row "BLUETTI Pioneer Na Sodium-Ion Portable Power Station", Product | 200, Dealectric page "BLUETTI Pioneer Na Sodium-Ion Portable Power Station, 900Wh / 1,500W" | correct |
| 411 | BLUETTI AC180 + Charger 2 Bundle: store price $899.00 | table row "BLUETTI AC180 + Charger 2 Bundle", Store price | $899.00 ("AC180+Charger 2"), 18:46–18:52 | correct |
| 412 | BLUETTI AC180 + Charger 2 Bundle: pre-order, ships Dec 24 | table row "BLUETTI AC180 + Charger 2 Bundle", Store price cell | "AC180 ships from 12.24. … All others ship as normal."; orderable | correct |
| 413 | BLUETTI AC180 + Charger 2 Bundle: DEALECTRIC takes $44.95 (5%), $854.05 after code | table row "BLUETTI AC180 + Charger 2 Bundle", Best tested code / Price after code | 5% of $899.00 = $44.95; $899.00 − $44.95 = $854.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 414 | BLUETTI AC180 + Charger 2 Bundle: buy link /go/bluetti-ac180-charger-2-bundle | table row "BLUETTI AC180 + Charger 2 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/48115658752219:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "AC180+Charger 2" | correct |
| 415 | BLUETTI AC180 + Charger 2 Bundle: name link /bluetti-ac180-charger-2-bundle | table row "BLUETTI AC180 + Charger 2 Bundle", Product | 200, Dealectric page "BLUETTI AC180 + Charger 2 Bundle (1,152 Wh, 1,800 W)" | correct |
| 416 | BLUETTI Elite 100 V2 + Charger 2 Bundle: store price $899.00 | table row "BLUETTI Elite 100 V2 + Charger 2 Bundle", Store price | $899.00 ("Elite 100 V2 + Charger 2"), 18:46–18:52 | correct |
| 417 | BLUETTI Elite 100 V2 + Charger 2 Bundle: pre-order, ships late December 2026 (Elite 100 V2) | table row "BLUETTI Elite 100 V2 + Charger 2 Bundle", Store price cell | "The Elite 100 V2 is expected to begin shipping in late December for orders placed on or after Nov. 19 (PST)."; orderable | correct |
| 418 | BLUETTI Elite 100 V2 + Charger 2 Bundle: DEALECTRIC takes $44.95 (5%), $854.05 after code | table row "BLUETTI Elite 100 V2 + Charger 2 Bundle", Best tested code / Price after code | 5% of $899.00 = $44.95; $899.00 − $44.95 = $854.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 419 | BLUETTI Elite 100 V2 + Charger 2 Bundle: buy link /go/bluetti-elite-100-v2-charger-2-bundle | table row "BLUETTI Elite 100 V2 + Charger 2 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/48105312157915:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 V2 + Charger 2" | correct |
| 420 | BLUETTI Elite 100 V2 + Charger 2 Bundle: name link /bluetti-elite-100-v2-charger-2-bundle | table row "BLUETTI Elite 100 V2 + Charger 2 Bundle", Product | 200, Dealectric page "BLUETTI Elite 100 V2 + Charger 2 Bundle (1,024 Wh, 1,800 W)" | correct |
| 421 | BLUETTI SORA 500 Portable Solar Panel: store price $849.00 | table row "BLUETTI SORA 500 Portable Solar Panel", Store price | $849.00 ("500W Solar Panel \| SORA 500"), 18:46–18:52 | correct |
| 422 | BLUETTI SORA 500 Portable Solar Panel: pre-order, ships Jan 20 | table row "BLUETTI SORA 500 Portable Solar Panel", Store price cell | "The 500W Solar Panel is expected to ship in 1.20 for orders placed on or after Nov. 17 (PST)."; orderable | correct |
| 423 | BLUETTI SORA 500 Portable Solar Panel: DEALECTRIC takes $42.45 (5%), $806.55 after code | table row "BLUETTI SORA 500 Portable Solar Panel", Best tested code / Price after code | 5% of $849.00 = $42.45; $849.00 − $42.45 = $806.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 424 | BLUETTI SORA 500 Portable Solar Panel: buy link /go/bluetti-sora-500-solar-panel | table row "BLUETTI SORA 500 Portable Solar Panel", Buy link | 302 → awin → www.bluettipower.com/products/500w-portable-solar-panel (product page); matches offers.json merchant_url; "500W Solar Panel \| SORA 500" | correct |
| 425 | BLUETTI SORA 500 Portable Solar Panel: name link /bluetti-sora-500-solar-panel | table row "BLUETTI SORA 500 Portable Solar Panel", Product | 200, Dealectric page "BLUETTI SORA 500 Portable Solar Panel, 500 W" | correct |
| 426 | BLUETTI AC180 + 200 W Solar Panel Kit: store price $769.00 | table row "BLUETTI AC180 + 200 W Solar Panel Kit", Store price | $769.00 ("AC180+200W Solar"), 18:46–18:52 | correct |
| 427 | BLUETTI AC180 + 200 W Solar Panel Kit: pre-order, ships Jan 20 | table row "BLUETTI AC180 + 200 W Solar Panel Kit", Store price cell | "AC180 ships from 12.24."; "200W and 350W Solar Panel ships from 1.20."; "All others ship as normal."; orderable | correct |
| 428 | BLUETTI AC180 + 200 W Solar Panel Kit: DEALECTRIC takes $38.45 (5%), $730.55 after code | table row "BLUETTI AC180 + 200 W Solar Panel Kit", Best tested code / Price after code | checkout: DEALECTRIC takes $38.45, $730.55 before tax | correct |
| 429 | BLUETTI AC180 + 200 W Solar Panel Kit: buy link /go/bluetti-ac180-200w-solar-kit | table row "BLUETTI AC180 + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/45427542491355:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "AC180+200W Solar" | correct |
| 430 | BLUETTI AC180 + 200 W Solar Panel Kit: name link /bluetti-ac180-200w-solar-kit | table row "BLUETTI AC180 + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI AC180 + 200 W Solar Panel Kit (1,152 Wh, 1,800 W)" | correct |
| 431 | BLUETTI Elite 100 V2 + 200 W Solar Panel Kit: store price $699.00 | table row "BLUETTI Elite 100 V2 + 200 W Solar Panel Kit", Store price | $699.00 ("Elite 100 V2 + 200W"), 18:46–18:52 | correct |
| 432 | BLUETTI Elite 100 V2 + 200 W Solar Panel Kit: pre-order, ships Jan 19 | table row "BLUETTI Elite 100 V2 + 200 W Solar Panel Kit", Store price cell | "The Elite 100 V2 is expected to begin shipping in late December for orders placed on or after Nov. 19 (PST)."; "*200W panel ships from 1.19"; orderable | correct |
| 433 | BLUETTI Elite 100 V2 + 200 W Solar Panel Kit: DEALECTRIC takes $34.95 (5%), $664.05 after code | table row "BLUETTI Elite 100 V2 + 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $699.00 = $34.95; $699.00 − $34.95 = $664.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 434 | BLUETTI Elite 100 V2 + 200 W Solar Panel Kit: buy link /go/bluetti-elite-100-v2-200w-solar-kit | table row "BLUETTI Elite 100 V2 + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47048301347035:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 V2 + 200W" | correct |
| 435 | BLUETTI Elite 100 V2 + 200 W Solar Panel Kit: name link /bluetti-elite-100-v2-200w-solar-kit | table row "BLUETTI Elite 100 V2 + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 100 V2 + 200 W Solar Panel Kit (1,024 Wh, 1,800 W)" | correct |
| 436 | BLUETTI Elite 100 V2 + 100 W Solar Panel Kit: store price $679.00 | table row "BLUETTI Elite 100 V2 + 100 W Solar Panel Kit", Store price | $679.00 ("Elite 100 V2+100W Solar"), 18:46–18:52 | correct |
| 437 | BLUETTI Elite 100 V2 + 100 W Solar Panel Kit: pre-order, ships mid-January 2027 (solar charging cable) | table row "BLUETTI Elite 100 V2 + 100 W Solar Panel Kit", Store price cell | "The Elite 100 V2 is expected to begin shipping in late December for orders placed on or after Nov. 19 (PST)."; "*Solar Charging Cable ships in mid-January."; orderable | correct |
| 438 | BLUETTI Elite 100 V2 + 100 W Solar Panel Kit: DEALECTRIC takes $33.95 (5%), $645.05 after code | table row "BLUETTI Elite 100 V2 + 100 W Solar Panel Kit", Best tested code / Price after code | 5% of $679.00 = $33.95; $679.00 − $33.95 = $645.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 439 | BLUETTI Elite 100 V2 + 100 W Solar Panel Kit: buy link /go/bluetti-elite-100-v2-100w-solar-kit | table row "BLUETTI Elite 100 V2 + 100 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47048300232923:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 V2+100W Solar" | correct |
| 440 | BLUETTI Elite 100 V2 + 100 W Solar Panel Kit: name link /bluetti-elite-100-v2-100w-solar-kit | table row "BLUETTI Elite 100 V2 + 100 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 100 V2 + 100 W Solar Panel Kit (1,024 Wh, 1,800 W)" | correct |
| 441 | BLUETTI AC180 + 100 W Solar Panel Kit: store price $679.00 | table row "BLUETTI AC180 + 100 W Solar Panel Kit", Store price | $679.00 ("AC180+100W \| 1800W,1152Wh,100W Solar Kit"), 18:46–18:52 | correct |
| 442 | BLUETTI AC180 + 100 W Solar Panel Kit: pre-order, ships Dec 24 | table row "BLUETTI AC180 + 100 W Solar Panel Kit", Store price cell | "AC180 ships from 12.24. 200W and 350W Solar Panel ships from 1.20. All others ship as normal." (the 100 W panel is not named); orderable | correct |
| 443 | BLUETTI AC180 + 100 W Solar Panel Kit: DEALECTRIC takes $33.95 (5%), $645.05 after code | table row "BLUETTI AC180 + 100 W Solar Panel Kit", Best tested code / Price after code | 5% of $679.00 = $33.95; $679.00 − $33.95 = $645.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 444 | BLUETTI AC180 + 100 W Solar Panel Kit: buy link /go/bluetti-ac180-100w-solar-kit | table row "BLUETTI AC180 + 100 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/44868697620699:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "AC180+100W \| 1800W,1152Wh,100W Solar Kit" | correct |
| 445 | BLUETTI AC180 + 100 W Solar Panel Kit: name link /bluetti-ac180-100w-solar-kit | table row "BLUETTI AC180 + 100 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI AC180 + 100 W Solar Panel Kit (1,152 Wh, 1,800 W)" | correct |
| 446 | BLUETTI Elite 100 mini + 200 W Solar Panel Kit: store price $649.00 | table row "BLUETTI Elite 100 mini + 200 W Solar Panel Kit", Store price | $649.00 ("Elite 100 mini + 200W"), 18:46–18:52 | correct |
| 447 | BLUETTI Elite 100 mini + 200 W Solar Panel Kit: pre-order, ships Jan 19 | table row "BLUETTI Elite 100 mini + 200 W Solar Panel Kit", Store price cell | "*200W panel ships from 1.19"; orderable | correct |
| 448 | BLUETTI Elite 100 mini + 200 W Solar Panel Kit: DEALECTRIC takes $32.45 (5%), $616.55 after code | table row "BLUETTI Elite 100 mini + 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $649.00 = $32.45; $649.00 − $32.45 = $616.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 449 | BLUETTI Elite 100 mini + 200 W Solar Panel Kit: buy link /go/bluetti-elite-100-mini-200w-solar-kit | table row "BLUETTI Elite 100 mini + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/49212173091035:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 mini + 200W" | correct |
| 450 | BLUETTI Elite 100 mini + 200 W Solar Panel Kit: name link /bluetti-elite-100-mini-200w-solar-kit | table row "BLUETTI Elite 100 mini + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 100 mini + 200 W Solar Panel Kit (1,004.8 Wh, 700 W)" | correct |
| 451 | BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle: store price $6,299.00 | table row "BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle", Store price | $6,299.00 ("2 × Apex 200 + 2 × B300K + Hub A1 + Home Backup Kit"), 18:46–18:52 | correct |
| 452 | BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle: pre-order, ships mid-February 2027 (Apex 200 units) | table row "BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*B300K ships from 1.20"; "*Hub A1 ships from late January"; orderable | correct |
| 453 | BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle: DEALECTRIC takes $314.95 (5%), $5,984.05 after code | table row "BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle", Best tested code / Price after code | 5% of $6,299.00 = $314.95; $6,299.00 − $314.95 = $5,984.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 454 | BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle: buy link /go/bluetti-2-apex-200-2-b300k-hub-a1-home-backup-kit | table row "BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/50988800770267:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "2 × Apex 200 + 2 × B300K + Hub A1 + Home Backup Kit" | correct |
| 455 | BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle: name link /bluetti-2-apex-200-2-b300k-hub-a1-home-backup-kit | table row "BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle", Product | 200, Dealectric page "BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle" | correct |
| 456 | BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle: store price $5,999.00 | table row "BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle", Store price | $5,999.00 ("RV5+2*B4810+Epanel+Epad"), 18:46–18:52 | correct |
| 457 | BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle: no stock note (orderable now) | table row "BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle", Store price cell | no ship notice; orderable | correct |
| 458 | BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle: DEALECTRIC takes $299.95 (5%), $5,699.05 after code | table row "BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle", Best tested code / Price after code | 5% of $5,999.00 = $299.95; $5,999.00 − $299.95 = $5,699.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 459 | BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle: buy link /go/bluetti-10kwh-rv-kit | table row "BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/47637191393499:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "RV5+2*B4810+Epanel+Epad" | correct |
| 460 | BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle: name link /bluetti-10kwh-rv-kit | table row "BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle", Product | 200, Dealectric page "BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle (10,240 Wh, 5,000 W)" | correct |
| 461 | BLUETTI 5kWh RV Kit + 6 × 100W: store price $4,999.00 | table row "BLUETTI 5kWh RV Kit + 6 × 100W", Store price | $4,999.00 ("RV5+B4810+Epanel+Epad+6 × 100W"), 18:46–18:52 | correct |
| 462 | BLUETTI 5kWh RV Kit + 6 × 100W: no stock note (orderable now) | table row "BLUETTI 5kWh RV Kit + 6 × 100W", Store price cell | no ship notice; orderable | correct |
| 463 | BLUETTI 5kWh RV Kit + 6 × 100W: DEALECTRIC takes $249.95 (5%), $4,749.05 after code | table row "BLUETTI 5kWh RV Kit + 6 × 100W", Best tested code / Price after code | 5% of $4,999.00 = $249.95; $4,999.00 − $249.95 = $4,749.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 464 | BLUETTI 5kWh RV Kit + 6 × 100W: buy link /go/bluetti-5kwh-rv-kit-6x100w | table row "BLUETTI 5kWh RV Kit + 6 × 100W", Buy link | 302 → awin → www.bluettipower.com/products/rv5-b4810-epanel-epad-3-200w (product page); matches offers.json merchant_url; "RV5+B4810+Epanel+Epad+6 × 100W" | correct |
| 465 | BLUETTI 5kWh RV Kit + 6 × 100W: name link /bluetti-5kwh-rv-kit-6x100w | table row "BLUETTI 5kWh RV Kit + 6 × 100W", Product | 200, Dealectric page "BLUETTI 5kWh RV Kit + 6 × 100W (RV5 Power Hub, B4810 51.2 V 100 Ah bat" | correct |
| 466 | BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit: store price $4,999.00 | table row "BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit", Store price | $4,999.00 ("Apex 200 + B500K + 2 × 500W"), 18:46–18:52 | correct |
| 467 | BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit: pre-order, ships mid-February 2027 | table row "BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*500W panel ships 1.20"; orderable | correct |
| 468 | BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit: DEALECTRIC takes $249.95 (5%), $4,749.05 after code | table row "BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit", Best tested code / Price after code | 5% of $4,999.00 = $249.95; $4,999.00 − $249.95 = $4,749.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 469 | BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit: buy link /go/bluetti-apex-200-b500k-2x500w-solar-kit | table row "BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/50988816236763:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + B500K + 2 × 500W" | correct |
| 470 | BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit: name link /bluetti-apex-200-b500k-2x500w-solar-kit | table row "BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + B500K + 2× 500 W Solar Panel Kit (7,680 Wh, 3,200 W" | correct |
| 471 | BLUETTI 5kWh RV Kit + 4 × 100W: store price $4,699.00 | table row "BLUETTI 5kWh RV Kit + 4 × 100W", Store price | $4,699.00 ("RV5+B4810+Epanel+Epad+4 × 100W"), 18:46–18:52 | correct |
| 472 | BLUETTI 5kWh RV Kit + 4 × 100W: no stock note (orderable now) | table row "BLUETTI 5kWh RV Kit + 4 × 100W", Store price cell | no ship notice; orderable | correct |
| 473 | BLUETTI 5kWh RV Kit + 4 × 100W: DEALECTRIC takes $234.95 (5%), $4,464.05 after code | table row "BLUETTI 5kWh RV Kit + 4 × 100W", Best tested code / Price after code | 5% of $4,699.00 = $234.95; $4,699.00 − $234.95 = $4,464.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 474 | BLUETTI 5kWh RV Kit + 4 × 100W: buy link /go/bluetti-5kwh-rv-kit-4x100w | table row "BLUETTI 5kWh RV Kit + 4 × 100W", Buy link | 302 → awin → www.bluettipower.com/cart/47637303886043:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "RV5+B4810+Epanel+Epad+4 × 100W" | correct |
| 475 | BLUETTI 5kWh RV Kit + 4 × 100W: name link /bluetti-5kwh-rv-kit-4x100w | table row "BLUETTI 5kWh RV Kit + 4 × 100W", Product | 200, Dealectric page "BLUETTI 5kWh RV Kit + 4 × 100W (RV5 Power Hub, B4810 51.2 V 100 Ah bat" | correct |
| 476 | BLUETTI 5kWh RV Kit + 2 × 100W: store price $4,399.00 | table row "BLUETTI 5kWh RV Kit + 2 × 100W", Store price | $4,399.00 ("RV5+B4810+Epanel+Epad+2 × 100W"), 18:46–18:52 | correct |
| 477 | BLUETTI 5kWh RV Kit + 2 × 100W: no stock note (orderable now) | table row "BLUETTI 5kWh RV Kit + 2 × 100W", Store price cell | no ship notice; orderable | correct |
| 478 | BLUETTI 5kWh RV Kit + 2 × 100W: DEALECTRIC takes $219.95 (5%), $4,179.05 after code | table row "BLUETTI 5kWh RV Kit + 2 × 100W", Best tested code / Price after code | 5% of $4,399.00 = $219.95; $4,399.00 − $219.95 = $4,179.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 479 | BLUETTI 5kWh RV Kit + 2 × 100W: buy link /go/bluetti-5kwh-rv-kit-2x100w | table row "BLUETTI 5kWh RV Kit + 2 × 100W", Buy link | 302 → awin → www.bluettipower.com/cart/47637297955035:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "RV5+B4810+Epanel+Epad+2 × 100W" | correct |
| 480 | BLUETTI 5kWh RV Kit + 2 × 100W: name link /bluetti-5kwh-rv-kit-2x100w | table row "BLUETTI 5kWh RV Kit + 2 × 100W", Product | 200, Dealectric page "BLUETTI 5kWh RV Kit + 2 × 100W (RV5 Power Hub, B4810 51.2 V 100 Ah bat" | correct |
| 481 | BLUETTI RV5 + B4810 + Epanel + Epad Bundle: store price $3,999.00 | table row "BLUETTI RV5 + B4810 + Epanel + Epad Bundle", Store price | $3,999.00 ("RV5+B4810+Epanel+Epad"), 18:46–18:52 | correct |
| 482 | BLUETTI RV5 + B4810 + Epanel + Epad Bundle: no stock note (orderable now) | table row "BLUETTI RV5 + B4810 + Epanel + Epad Bundle", Store price cell | no ship notice; orderable | correct |
| 483 | BLUETTI RV5 + B4810 + Epanel + Epad Bundle: DEALECTRIC takes $199.95 (5%), $3,799.05 after code | table row "BLUETTI RV5 + B4810 + Epanel + Epad Bundle", Best tested code / Price after code | 5% of $3,999.00 = $199.95; $3,999.00 − $199.95 = $3,799.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 484 | BLUETTI RV5 + B4810 + Epanel + Epad Bundle: buy link /go/bluetti-5kwh-rv-kit | table row "BLUETTI RV5 + B4810 + Epanel + Epad Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/47637171503323:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "RV5+B4810+Epanel+Epad" | correct |
| 485 | BLUETTI RV5 + B4810 + Epanel + Epad Bundle: name link /bluetti-5kwh-rv-kit | table row "BLUETTI RV5 + B4810 + Epanel + Epad Bundle", Product | 200, Dealectric page "BLUETTI RV5 + B4810 + Epanel + Epad Bundle (5,120 Wh, 5,000 W)" | correct |
| 486 | BLUETTI Apex 200 + 2× B300K Bundle: store price $3,699.00 | table row "BLUETTI Apex 200 + 2× B300K Bundle", Store price | $3,699.00 ("Apex 200 + 2 × B300K"), 18:46–18:52 | correct |
| 487 | BLUETTI Apex 200 + 2× B300K Bundle: pre-order, ships mid-February 2027 (Apex 200) | table row "BLUETTI Apex 200 + 2× B300K Bundle", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*B300K ships from 1.20"; orderable | correct |
| 488 | BLUETTI Apex 200 + 2× B300K Bundle: DEALECTRIC takes $184.95 (5%), $3,514.05 after code | table row "BLUETTI Apex 200 + 2× B300K Bundle", Best tested code / Price after code | 5% of $3,699.00 = $184.95; $3,699.00 − $184.95 = $3,514.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 489 | BLUETTI Apex 200 + 2× B300K Bundle: buy link /go/bluetti-apex-200-2-b300k | table row "BLUETTI Apex 200 + 2× B300K Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/50988790874331:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + 2 × B300K" | correct |
| 490 | BLUETTI Apex 200 + 2× B300K Bundle: name link /bluetti-apex-200-2-b300k | table row "BLUETTI Apex 200 + 2× B300K Bundle", Product | 200, Dealectric page "BLUETTI Apex 200 + 2× B300K Bundle (8,089.6 Wh, 3,200 W)" | correct |
| 491 | BLUETTI 2× FridgePower + 2× BC200 Bundle: store price $3,499.00 | table row "BLUETTI 2× FridgePower + 2× BC200 Bundle", Store price | $3,499.00 ("2 × FridgePower + 2 × BC200"), 18:46–18:52 | correct |
| 492 | BLUETTI 2× FridgePower + 2× BC200 Bundle: pre-order, ships late February 2027 (FridgePower units) | table row "BLUETTI 2× FridgePower + 2× BC200 Bundle", Store price cell | "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST)."; "*BC200 ships from mid-February"; orderable | correct |
| 493 | BLUETTI 2× FridgePower + 2× BC200 Bundle: DEALECTRIC takes $174.95 (5%), $3,324.05 after code | table row "BLUETTI 2× FridgePower + 2× BC200 Bundle", Best tested code / Price after code | 5% of $3,499.00 = $174.95; $3,499.00 − $174.95 = $3,324.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 494 | BLUETTI 2× FridgePower + 2× BC200 Bundle: buy link /go/bluetti-2-fridgepower-2-bc200 | table row "BLUETTI 2× FridgePower + 2× BC200 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/48956366815451:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "2 × FridgePower + 2 × BC200" | correct |
| 495 | BLUETTI 2× FridgePower + 2× BC200 Bundle: name link /bluetti-2-fridgepower-2-bc200 | table row "BLUETTI 2× FridgePower + 2× BC200 Bundle", Product | 200, Dealectric page "BLUETTI 2× FridgePower + 2× BC200 Bundle (2× 2,016 Wh, 1,800 W)" | correct |
| 496 | BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit: store price $3,399.00 | table row "BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit", Store price | $3,399.00 ("Apex 200 + Charger 2 + 2 × 500W"), 18:46–18:52 | correct |
| 497 | BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit: pre-order, ships mid-February 2027 (Apex 200) | table row "BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*500W panel ships 1.20"; orderable | correct |
| 498 | BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit: DEALECTRIC takes $169.95 (5%), $3,229.05 after code | table row "BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit", Best tested code / Price after code | 5% of $3,399.00 = $169.95; $3,399.00 − $169.95 = $3,229.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 499 | BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit: buy link /go/bluetti-apex-200-charger-2-2x500w-solar-kit | table row "BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/50988808798427:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + Charger 2 + 2 × 500W" | correct |
| 500 | BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit: name link /bluetti-apex-200-charger-2-2x500w-solar-kit | table row "BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + Charger 2 + 2× 500 W Solar Panel Kit (2,560 Wh, 3,2" | correct |
| 501 | BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit: store price $3,299.00 | table row "BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit", Store price | $3,299.00 ("Apex 200 + B300K + 2 x 200W"), 18:46–18:52 | correct |
| 502 | BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit: pre-order, ships mid-February 2027 | table row "BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*200W panel ships from 1.19"; "*B300K ships from 1.20"; orderable | correct |
| 503 | BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit: DEALECTRIC takes $164.95 (5%), $3,134.05 after code | table row "BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $3,299.00 = $164.95; $3,299.00 − $164.95 = $3,134.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 504 | BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit: buy link /go/bluetti-apex-200-b300k-2x200w-solar-kit | table row "BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/51037249011931:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + B300K + 2 x 200W" | correct |
| 505 | BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit: name link /bluetti-apex-200-b300k-2x200w-solar-kit | table row "BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + B300K + 2× 200 W Solar Panel Kit (5,324.8 Wh, 3,200" | correct |
| 506 | BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle: store price $3,299.00 | table row "BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle", Store price | $3,299.00 ("Apex 200 + B500K + 30A TT-30 AC Charging Cable"), 18:46–18:52 | correct |
| 507 | BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle: pre-order, ships mid-February 2027 (Apex 200) | table row "BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*Cable ships late Nov"; orderable | correct |
| 508 | BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle: DEALECTRIC takes $164.95 (5%), $3,134.05 after code | table row "BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle", Best tested code / Price after code | 5% of $3,299.00 = $164.95; $3,299.00 − $164.95 = $3,134.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 509 | BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle: buy link /go/bluetti-apex-200-b500k-30a-tt-30-cable | table row "BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/50988795822299:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + B500K + 30A TT-30 AC Charging Cable" | correct |
| 510 | BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle: name link /bluetti-apex-200-b500k-30a-tt-30-cable | table row "BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle", Product | 200, Dealectric page "BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle (7,680 Wh, 3,200 W)" | correct |
| 511 | BLUETTI RV5 + B4810 Bundle: store price $3,299.00 | table row "BLUETTI RV5 + B4810 Bundle", Store price | $3,299.00 ("RV5+B4810"), 18:46–18:52 | correct |
| 512 | BLUETTI RV5 + B4810 Bundle: no stock note (orderable now) | table row "BLUETTI RV5 + B4810 Bundle", Store price cell | no ship notice; orderable | correct |
| 513 | BLUETTI RV5 + B4810 Bundle: DEALECTRIC takes $164.95 (5%), $3,134.05 after code | table row "BLUETTI RV5 + B4810 Bundle", Best tested code / Price after code | 5% of $3,299.00 = $164.95; $3,299.00 − $164.95 = $3,134.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 514 | BLUETTI RV5 + B4810 Bundle: buy link /go/bluetti-rv5-b4810 | table row "BLUETTI RV5 + B4810 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/47637165342939:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "RV5+B4810" | correct |
| 515 | BLUETTI RV5 + B4810 Bundle: name link /bluetti-rv5-b4810 | table row "BLUETTI RV5 + B4810 Bundle", Product | 200, Dealectric page "BLUETTI RV5 + B4810 Bundle (5,120 Wh, 5,000 W)" | correct |
| 516 | BLUETTI Apex 200 + B500K Bundle: store price $3,199.00 | table row "BLUETTI Apex 200 + B500K Bundle", Store price | $3,199.00 ("Apex 200 + B500K"), 18:46–18:52 | correct |
| 517 | BLUETTI Apex 200 + B500K Bundle: pre-order, ships mid-February 2027 (Apex 200) | table row "BLUETTI Apex 200 + B500K Bundle", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; orderable | correct |
| 518 | BLUETTI Apex 200 + B500K Bundle: DEALECTRIC takes $159.95 (5%), $3,039.05 after code | table row "BLUETTI Apex 200 + B500K Bundle", Best tested code / Price after code | 5% of $3,199.00 = $159.95; $3,199.00 − $159.95 = $3,039.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 519 | BLUETTI Apex 200 + B500K Bundle: buy link /go/bluetti-apex-200-b500k | table row "BLUETTI Apex 200 + B500K Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/51033777897691:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + B500K" | correct |
| 520 | BLUETTI Apex 200 + B500K Bundle: name link /bluetti-apex-200-b500k | table row "BLUETTI Apex 200 + B500K Bundle", Product | 200, Dealectric page "BLUETTI Apex 200 + B500K Bundle (7,680 Wh, 3,200 W)" | correct |
| 521 | BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit: store price $3,049.00 | table row "BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit", Store price | $3,049.00 ("Apex 200 + Charger 2 + 2 × 350W"), 18:46–18:52 | correct |
| 522 | BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit: pre-order, ships mid-February 2027 (Apex 200) | table row "BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*350W Panel ships on 1.20"; orderable | correct |
| 523 | BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit: DEALECTRIC takes $152.45 (5%), $2,896.55 after code | table row "BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $3,049.00 = $152.45; $3,049.00 − $152.45 = $2,896.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 524 | BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit: buy link /go/bluetti-apex-200-charger-2-2x350w-solar-kit | table row "BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/50988804210907:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + Charger 2 + 2 × 350W" | correct |
| 525 | BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit: name link /bluetti-apex-200-charger-2-2x350w-solar-kit | table row "BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + Charger 2 + 2× 350 W Solar Panel Kit (2,560 Wh, 3,2" | correct |
| 526 | BLUETTI FridgePower + 2× BC200 Bundle: store price $2,697.00 | table row "BLUETTI FridgePower + 2× BC200 Bundle", Store price | $2,697.00 ("FridgePower + 2 × BC200"), 18:46–18:52 | correct |
| 527 | BLUETTI FridgePower + 2× BC200 Bundle: pre-order, ships late February 2027 (FridgePower) | table row "BLUETTI FridgePower + 2× BC200 Bundle", Store price cell | "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST)."; "*BC200 ships from mid-February"; orderable | correct |
| 528 | BLUETTI FridgePower + 2× BC200 Bundle: DEALECTRIC takes $134.85 (5%), $2,562.15 after code | table row "BLUETTI FridgePower + 2× BC200 Bundle", Best tested code / Price after code | 5% of $2,697.00 = $134.85; $2,697.00 − $134.85 = $2,562.15; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 529 | BLUETTI FridgePower + 2× BC200 Bundle: buy link /go/bluetti-fridgepower-2-bc200 | table row "BLUETTI FridgePower + 2× BC200 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/48876298731739:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "FridgePower + 2 × BC200" | correct |
| 530 | BLUETTI FridgePower + 2× BC200 Bundle: name link /bluetti-fridgepower-2-bc200 | table row "BLUETTI FridgePower + 2× BC200 Bundle", Product | 200, Dealectric page "BLUETTI FridgePower + 2× BC200 Bundle (6,048 Wh, 1,800 W)" | correct |
| 531 | BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit: store price $2,599.00 | table row "BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit", Store price | $2,599.00 ("Apex 200 + Charger 2 + 2 x 200W"), 18:46–18:52 | correct |
| 532 | BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit: pre-order, ships mid-February 2027 (Apex 200) | table row "BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*200W panel ships from 1.19"; orderable | correct |
| 533 | BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit: DEALECTRIC takes $129.95 (5%), $2,469.05 after code | table row "BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,599.00 = $129.95; $2,599.00 − $129.95 = $2,469.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 534 | BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit: buy link /go/bluetti-apex-200-charger-2-2x200w-solar-kit | table row "BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/51037248684251:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Apex 200 + Charger 2 + 2 x 200W" | correct |
| 535 | BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit: name link /bluetti-apex-200-charger-2-2x200w-solar-kit | table row "BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 200 + Charger 2 + 2× 200 W Solar Panel Kit (2,560 Wh, 3,2" | correct |
| 536 | BLUETTI Apex 200 + B300K Expansion Battery Bundle: store price $2,599.00 | table row "BLUETTI Apex 200 + B300K Expansion Battery Bundle", Store price | $2,599.00 ("Apex 200 + B300K"), 18:46–18:52 | correct |
| 537 | BLUETTI Apex 200 + B300K Expansion Battery Bundle: pre-order, ships mid-February 2027 (Apex 200) | table row "BLUETTI Apex 200 + B300K Expansion Battery Bundle", Store price cell | "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase)."; "*B300K ships from 1.20"; orderable | correct |
| 538 | BLUETTI Apex 200 + B300K Expansion Battery Bundle: DEALECTRIC takes $129.95 (5%), $2,469.05 after code | table row "BLUETTI Apex 200 + B300K Expansion Battery Bundle", Best tested code / Price after code | 5% of $2,599.00 = $129.95; $2,599.00 − $129.95 = $2,469.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 539 | BLUETTI Apex 200 + B300K Expansion Battery Bundle: buy link /go/bluetti-apex-200-b300k | table row "BLUETTI Apex 200 + B300K Expansion Battery Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-200-b300k (product page); matches offers.json merchant_url; "Apex 200 + B300K" | correct |
| 540 | BLUETTI Apex 200 + B300K Expansion Battery Bundle: name link /bluetti-apex-200-b300k | table row "BLUETTI Apex 200 + B300K Expansion Battery Bundle", Product | 200, Dealectric page "BLUETTI Apex 200 + B300K Expansion Battery Bundle (5,324.8 Wh LiFePO4," | correct |
| 541 | BLUETTI Premium 100 V2 + 200 W Solar Panel Kit: store price $1,248.00 | table row "BLUETTI Premium 100 V2 + 200 W Solar Panel Kit", Store price | $1,248.00 ("Premium 100 V2+200W Solar\| 2,000W 1,024Wh,200W Solar Kit"), 18:46–18:52 | correct |
| 542 | BLUETTI Premium 100 V2 + 200 W Solar Panel Kit: pre-order, ships an unannounced date; the store's dispatch date has passed | table row "BLUETTI Premium 100 V2 + 200 W Solar Panel Kit", Store price cell | "200W Solar Panel ships Nov. 18th; 350W Solar Panel ships Nov. 9th. All others ship as normal." and a Pre-Order label; Add to cart | correct |
| 543 | BLUETTI Premium 100 V2 + 200 W Solar Panel Kit: DEALECTRIC takes $62.40 (5%), $1,185.60 after code | table row "BLUETTI Premium 100 V2 + 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,248.00 = $62.40; $1,248.00 − $62.40 = $1,185.60; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 544 | BLUETTI Premium 100 V2 + 200 W Solar Panel Kit: buy link /go/bluetti-premium-100-v2-200w-solar-kit | table row "BLUETTI Premium 100 V2 + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/49161674326235:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Premium 100 V2+200W Solar\| 2,000W 1,024Wh,200W Solar Kit" | correct |
| 545 | BLUETTI Premium 100 V2 + 200 W Solar Panel Kit: name link /bluetti-premium-100-v2-200w-solar-kit | table row "BLUETTI Premium 100 V2 + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Premium 100 V2 + 200 W Solar Panel Kit (1,024 Wh, 2,000 W)" | correct |
| 546 | BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit: store price $1,018.00 | table row "BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit", Store price | $1,018.00 ("AC180+200W+Charger 1"), 18:46–18:52 | correct |
| 547 | BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit: pre-order, ships Jan 20 | table row "BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit", Store price cell | "AC180 ships from 12.24."; "200W and 350W Solar Panel ships from 1.20."; "All others ship as normal."; orderable | correct |
| 548 | BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit: DEALECTRIC takes $50.90 (5%), $967.10 after code | table row "BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $1,018.00 = $50.90; $1,018.00 − $50.90 = $967.10; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 549 | BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit: buy link /go/bluetti-ac180-charger-1-200w-solar-kit | table row "BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/46866602885339:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "AC180+200W+Charger 1" | correct |
| 550 | BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit: name link /bluetti-ac180-charger-1-200w-solar-kit | table row "BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI AC180 + Charger 1 + 200 W Solar Panel Kit (1,152 Wh, 1,800 W)" | correct |
| 551 | BLUETTI 2× AC180 Pack: store price $998.00 | table row "BLUETTI 2× AC180 Pack", Store price | $998.00 ("AC180 × 2"), 18:46–18:52 | correct |
| 552 | BLUETTI 2× AC180 Pack: pre-order, ships Dec 24 | table row "BLUETTI 2× AC180 Pack", Store price cell | "AC180 ships from 12.24. … All others ship as normal."; orderable | correct |
| 553 | BLUETTI 2× AC180 Pack: DEALECTRIC takes $49.90 (5%), $948.10 after code | table row "BLUETTI 2× AC180 Pack", Best tested code / Price after code | 5% of $998.00 = $49.90; $998.00 − $49.90 = $948.10; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 554 | BLUETTI 2× AC180 Pack: buy link /go/bluetti-ac180-2-pack | table row "BLUETTI 2× AC180 Pack", Buy link | 302 → awin → www.bluettipower.com/cart/48975305965787:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "AC180 × 2" | correct |
| 555 | BLUETTI 2× AC180 Pack: name link /bluetti-ac180-2-pack | table row "BLUETTI 2× AC180 Pack", Product | 200, Dealectric page "BLUETTI 2× AC180 Pack (2× 1,152 Wh, 1,800 W)" | correct |
| 556 | BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle: store price $748.00 | table row "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle", Store price | $748.00 ("AC180+Charger 1"), 18:46–18:52 | correct |
| 557 | BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle: no stock note (orderable now) | table row "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle", Store price cell | bundle option "AC180+BLUETTI Charger 1" US$748.00, orderable, no ship notice on its page; BLUETTI's AC180 page says "AC180 ships from 12.24", which the page repeats on the AC180, AC180 × 2, AC180 + Charger 2 and AC180 + 100 W rows but not here | inconsistent |
| 558 | BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle: DEALECTRIC takes $37.40 (5%), $710.60 after code | table row "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle", Best tested code / Price after code | checkout: DEALECTRIC takes $37.40, $710.60 before tax | correct |
| 559 | BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle: buy link /go/bluetti-ac180-charger-1-bundle | table row "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle", Buy link | 302 → awin → www.bluettipower.com/products/ac180-bluetti-charger-1-dc-input-cable (product page); matches offers.json merchant_url; "AC180+Charger 1" | correct |
| 560 | BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle: name link /bluetti-ac180-charger-1-bundle | table row "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle", Product | 200, Dealectric page "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle (1,152 Wh, 1" | correct |
| 561 | BLUETTI Elite 100 mini + Charger 1 Bundle: store price $629.00 | table row "BLUETTI Elite 100 mini + Charger 1 Bundle", Store price | $629.00 ("Elite 100 mini + Charger 1"), 18:46–18:52 | correct |
| 562 | BLUETTI Elite 100 mini + Charger 1 Bundle: no stock note (orderable now) | table row "BLUETTI Elite 100 mini + Charger 1 Bundle", Store price cell | no ship notice; orderable | correct |
| 563 | BLUETTI Elite 100 mini + Charger 1 Bundle: DEALECTRIC takes $31.45 (5%), $597.55 after code | table row "BLUETTI Elite 100 mini + Charger 1 Bundle", Best tested code / Price after code | 5% of $629.00 = $31.45; $629.00 − $31.45 = $597.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 564 | BLUETTI Elite 100 mini + Charger 1 Bundle: buy link /go/bluetti-elite-100-mini-charger-1-bundle | table row "BLUETTI Elite 100 mini + Charger 1 Bundle", Buy link | 302 → awin → www.bluettipower.com/cart/49212172009691:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 mini + Charger 1" | correct |
| 565 | BLUETTI Elite 100 mini + Charger 1 Bundle: name link /bluetti-elite-100-mini-charger-1-bundle | table row "BLUETTI Elite 100 mini + Charger 1 Bundle", Product | 200, Dealectric page "BLUETTI Elite 100 mini + Charger 1 Bundle (1,004.8 Wh, 700 W)" | correct |
| 566 | BLUETTI Elite 100 mini + 100 W Solar Panel Kit: store price $599.00 | table row "BLUETTI Elite 100 mini + 100 W Solar Panel Kit", Store price | $599.00 ("Elite 100 mini + 100W"), 18:46–18:52 | correct |
| 567 | BLUETTI Elite 100 mini + 100 W Solar Panel Kit: pre-order, ships mid-January 2027 (solar charging cable) | table row "BLUETTI Elite 100 mini + 100 W Solar Panel Kit", Store price cell | "*Solar Charging Cable ships in mid-January."; orderable | correct |
| 568 | BLUETTI Elite 100 mini + 100 W Solar Panel Kit: DEALECTRIC takes $29.95 (5%), $569.05 after code | table row "BLUETTI Elite 100 mini + 100 W Solar Panel Kit", Best tested code / Price after code | 5% of $599.00 = $29.95; $599.00 − $29.95 = $569.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 569 | BLUETTI Elite 100 mini + 100 W Solar Panel Kit: buy link /go/bluetti-elite-100-mini-100w-solar-kit | table row "BLUETTI Elite 100 mini + 100 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/49212165259483:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 mini + 100W" | correct |
| 570 | BLUETTI Elite 100 mini + 100 W Solar Panel Kit: name link /bluetti-elite-100-mini-100w-solar-kit | table row "BLUETTI Elite 100 mini + 100 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 100 mini + 100 W Solar Panel Kit (1,004.8 Wh, 700 W)" | correct |
| 571 | BLUETTI Elite 100 V2 Portable Power Station: store price $549.00 | table row "BLUETTI Elite 100 V2 Portable Power Station", Store price | $549.00 ("Elite 100 V2"), 18:46–18:52 | correct |
| 572 | BLUETTI Elite 100 V2 Portable Power Station: BLUETTI expects orders placed since Nov. 19 to begin shipping in late December | table row "BLUETTI Elite 100 V2 Portable Power Station", Store price cell | "The Elite 100 V2 is expected to begin shipping in late December for orders placed on or after Nov. 19 (PST)."; orderable | correct |
| 573 | BLUETTI Elite 100 V2 Portable Power Station: DEALECTRIC takes $27.45 (5%), $521.55 after code | table row "BLUETTI Elite 100 V2 Portable Power Station", Best tested code / Price after code | 5% of $549.00 = $27.45; $549.00 − $27.45 = $521.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 574 | BLUETTI Elite 100 V2 Portable Power Station: buy link /go/bluetti-elite-100-v2 | table row "BLUETTI Elite 100 V2 Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/47048282177755:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 V2" | correct |
| 575 | BLUETTI Elite 100 V2 Portable Power Station: name link /bluetti-elite-100-v2 | table row "BLUETTI Elite 100 V2 Portable Power Station", Product | 200, Dealectric page "BLUETTI Elite 100 V2 Portable Power Station, 1,024 Wh LiFePO4, 1,800 W" | correct |
| 576 | BLUETTI AC180 Portable Power Station: store price $499.00 | table row "BLUETTI AC180 Portable Power Station", Store price | $499.00 ("AC180 \| 1800W, 1152Wh, Portable Power Station"), 18:46–18:52 | correct |
| 577 | BLUETTI AC180 Portable Power Station: pre-order, ships Dec 24 | table row "BLUETTI AC180 Portable Power Station", Store price cell | "AC180 ships from 12.24. 200W and 350W Solar Panel ships from 1.20. All others ship as normal."; orderable | correct |
| 578 | BLUETTI AC180 Portable Power Station: DEALECTRIC takes $24.95 (5%), $474.05 after code | table row "BLUETTI AC180 Portable Power Station", Best tested code / Price after code | 5% of $499.00 = $24.95; $499.00 − $24.95 = $474.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 579 | BLUETTI AC180 Portable Power Station: buy link /go/bluetti-ac180 | table row "BLUETTI AC180 Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/44099774480603:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "AC180 \| 1800W, 1152Wh, Portable Power Station" | correct |
| 580 | BLUETTI AC180 Portable Power Station: name link /bluetti-ac180 | table row "BLUETTI AC180 Portable Power Station", Product | 200, Dealectric page "BLUETTI AC180 Portable Power Station" | correct |
| 581 | BLUETTI Elite 100 mini Portable Power Station: store price $429.00 | table row "BLUETTI Elite 100 mini Portable Power Station", Store price | $429.00 ("Elite 100 mini"), 18:46–18:52 | correct |
| 582 | BLUETTI Elite 100 mini Portable Power Station: no stock note (orderable now) | table row "BLUETTI Elite 100 mini Portable Power Station", Store price cell | no ship notice; orderable | correct |
| 583 | BLUETTI Elite 100 mini Portable Power Station: DEALECTRIC takes $21.45 (5%), $407.55 after code | table row "BLUETTI Elite 100 mini Portable Power Station", Best tested code / Price after code | 5% of $429.00 = $21.45; $429.00 − $21.45 = $407.55; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 584 | BLUETTI Elite 100 mini Portable Power Station: buy link /go/bluetti-elite-100-mini | table row "BLUETTI Elite 100 mini Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/49212162277595:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 100 mini" | correct |
| 585 | BLUETTI Elite 100 mini Portable Power Station: name link /bluetti-elite-100-mini | table row "BLUETTI Elite 100 mini Portable Power Station", Product | 200, Dealectric page "BLUETTI Elite 100 mini Portable Power Station, 1,004.8 Wh, 700 W" | correct |
| 586 | BLUETTI Elite 10 + 100 W Solar Panel Kit: store price $368.00 | table row "BLUETTI Elite 10 + 100 W Solar Panel Kit", Store price | $368.00 ("Gray"), 18:46–18:52 | correct |
| 587 | BLUETTI Elite 10 + 100 W Solar Panel Kit: pre-order, ships mid-January 2027 (solar charging cable) | table row "BLUETTI Elite 10 + 100 W Solar Panel Kit", Store price cell | "*Solar Charging Cable ships in mid-January."; orderable | correct |
| 588 | BLUETTI Elite 10 + 100 W Solar Panel Kit: DEALECTRIC takes $18.40 (5%), $349.60 after code | table row "BLUETTI Elite 10 + 100 W Solar Panel Kit", Best tested code / Price after code | 5% of $368.00 = $18.40; $368.00 − $18.40 = $349.60; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 589 | BLUETTI Elite 10 + 100 W Solar Panel Kit: buy link /go/bluetti-elite-10-100w-solar-kit | table row "BLUETTI Elite 10 + 100 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47917131006171:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Gray" | correct |
| 590 | BLUETTI Elite 10 + 100 W Solar Panel Kit: name link /bluetti-elite-10-100w-solar-kit | table row "BLUETTI Elite 10 + 100 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 10 + 100 W Solar Panel Kit (128 Wh, 200 W)" | correct |
| 591 | Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels: store price $6,199.99 | table row "Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Store price | $6,199.99 ("L6000 + Power Pod + 4x 440W Rigid Bifacial Panel"), 19:03 | correct |
| 592 | Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels: no stock note (orderable now) | table row "Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Store price cell | orderable (Add to cart), no ship notice | correct |
| 593 | Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels: DEALECTRIC5 takes $309.99 (5%), $5,890.00 after code | table row "Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Best tested code / Price after code | 5% of $6,199.99 = $310.00; $6,199.99 − $309.99 = $5,890.00; DEALECTRIC5 accepted at Nature's Generator's checkout on the L3600 (−$74.99, $1,425.00, 19:12) | correct |
| 594 | Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels: buy link /go/natures-generator-l6000-power-pod-4x440w | table row "Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Buy link | 302 → awin → www.naturesgenerator.com/products/lithium-6000-solar-generator?variant=44251158970403 (product page); matches offers.json merchant_url; "L6000 + Power Pod + 4x 440W Rigid Bifacial Panel" | correct |
| 595 | Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels: name link /natures-generator-l6000-power-pod-4x440w | table row "Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Product | 200, Dealectric page "Nature's Generator L6000 + Power Pod + 4 × 440 W Rigid Bifacial Panels" | correct |
| 596 | Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels: store price $4,999.99 | table row "Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Store price | $4,999.99 ("L3600 + Power Pod + 4x 440W Rigid Bifacial Panel"), 19:02 | correct |
| 597 | Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels: no stock note (orderable now) | table row "Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Store price cell | orderable (Add to cart), no ship notice | correct |
| 598 | Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels: DEALECTRIC5 takes $249.99 (5%), $4,750.00 after code | table row "Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Best tested code / Price after code | 5% of $4,999.99 = $250.00; $4,999.99 − $249.99 = $4,750.00; DEALECTRIC5 accepted at Nature's Generator's checkout on the L3600 (−$74.99, $1,425.00, 19:12) | correct |
| 599 | Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels: buy link /go/natures-generator-l3600-power-pod-4x440w | table row "Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Buy link | 302 → awin → www.naturesgenerator.com/products/lithium-3600-solar-generator?variant=40678056099875 (product page); matches offers.json merchant_url; "L3600 + Power Pod + 4x 440W Rigid Bifacial Panel" | correct |
| 600 | Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels: name link /natures-generator-l3600-power-pod-4x440w | table row "Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels", Product | 200, Dealectric page "Nature's Generator L3600 + Power Pod + 4 × 440 W Rigid Bifacial Panels" | correct |
| 601 | Nature's Generator L6000 + Power Pod: store price $3,899.99 | table row "Nature's Generator L6000 + Power Pod", Store price | $3,899.99 ("L6000 + Power Pod"), 19:02 | correct |
| 602 | Nature's Generator L6000 + Power Pod: no stock note (orderable now) | table row "Nature's Generator L6000 + Power Pod", Store price cell | orderable (Add to cart), no ship notice | correct |
| 603 | Nature's Generator L6000 + Power Pod: DEALECTRIC5 takes $194.99 (5%), $3,705.00 after code | table row "Nature's Generator L6000 + Power Pod", Best tested code / Price after code | 5% of $3,899.99 = $195.00; $3,899.99 − $194.99 = $3,705.00; DEALECTRIC5 accepted at Nature's Generator's checkout on the L3600 (−$74.99, $1,425.00, 19:12) | correct |
| 604 | Nature's Generator L6000 + Power Pod: buy link /go/natures-generator-l6000-power-pod | table row "Nature's Generator L6000 + Power Pod", Buy link | 302 → awin → www.naturesgenerator.com/products/lithium-6000-power-station?variant=40861927014435 (product page); matches offers.json merchant_url; "L6000 + Power Pod" | correct |
| 605 | Nature's Generator L6000 + Power Pod: name link /natures-generator-l6000-power-pod | table row "Nature's Generator L6000 + Power Pod", Product | 200, Dealectric page "Nature's Generator L6000 + Power Pod, 7,680 Wh LiFePO4, 6,000 W, 120/2" | correct |
| 606 | Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels: store price $3,499.99 | table row "Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels", Store price | $3,499.99 ("L6000 + 2x 440W Rigid Bifacial Panel"), 19:03 | correct |
| 607 | Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels: no stock note (orderable now) | table row "Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels", Store price cell | orderable (Add to cart), no ship notice | correct |
| 608 | Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels: DEALECTRIC5 takes $174.99 (5%), $3,325.00 after code | table row "Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels", Best tested code / Price after code | 5% of $3,499.99 = $175.00; $3,499.99 − $174.99 = $3,325.00; DEALECTRIC5 accepted at Nature's Generator's checkout on the L3600 (−$74.99, $1,425.00, 19:12) | correct |
| 609 | Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels: buy link /go/natures-generator-l6000-2x440w | table row "Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels", Buy link | 302 → awin → www.naturesgenerator.com/products/lithium-6000-solar-generator?variant=40861969416227 (product page); matches offers.json merchant_url; "L6000 + 2x 440W Rigid Bifacial Panel" | correct |
| 610 | Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels: name link /natures-generator-l6000-2x440w | table row "Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels", Product | 200, Dealectric page "Nature's Generator L6000 + 2 × 440 W Rigid Bifacial Panels, 3,840 Wh L" | correct |
| 611 | Nature's Generator L6000 + 2 × 200 W Folding Solar Panels: store price $3,199.99 | table row "Nature's Generator L6000 + 2 × 200 W Folding Solar Panels", Store price | $3,199.99 ("L6000 + 2x 200W Folding Solar Panel"), 19:03 | correct |
| 612 | Nature's Generator L6000 + 2 × 200 W Folding Solar Panels: no stock note (orderable now) | table row "Nature's Generator L6000 + 2 × 200 W Folding Solar Panels", Store price cell | orderable (Add to cart), no ship notice | correct |
| 613 | Nature's Generator L6000 + 2 × 200 W Folding Solar Panels: DEALECTRIC5 takes $159.99 (5%), $3,040.00 after code | table row "Nature's Generator L6000 + 2 × 200 W Folding Solar Panels", Best tested code / Price after code | 5% of $3,199.99 = $160.00; $3,199.99 − $159.99 = $3,040.00; DEALECTRIC5 accepted at Nature's Generator's checkout on the L3600 (−$74.99, $1,425.00, 19:12) | correct |
| 614 | Nature's Generator L6000 + 2 × 200 W Folding Solar Panels: buy link /go/natures-generator-l6000-2x200w | table row "Nature's Generator L6000 + 2 × 200 W Folding Solar Panels", Buy link | 302 → awin → www.naturesgenerator.com/products/lithium-6000-solar-generator?variant=40861969383459 (product page); matches offers.json merchant_url; "L6000 + 2x 200W Folding Solar Panel" | correct |
| 615 | Nature's Generator L6000 + 2 × 200 W Folding Solar Panels: name link /natures-generator-l6000-2x200w | table row "Nature's Generator L6000 + 2 × 200 W Folding Solar Panels", Product | 200, Dealectric page "Nature's Generator L6000 + 2 × 200 W Folding Solar Panels, 3,840 Wh Li" | correct |
| 616 | Nature's Generator L6000 Expandable Power Station: store price $2,399.99 | table row "Nature's Generator L6000 Expandable Power Station", Store price | $2,399.99 ("L6000 Power Station"), 19:02 | correct |
| 617 | Nature's Generator L6000 Expandable Power Station: no stock note (orderable now) | table row "Nature's Generator L6000 Expandable Power Station", Store price cell | orderable (Add to cart), no ship notice | correct |
| 618 | Nature's Generator L6000 Expandable Power Station: DEALECTRIC5 takes $119.99 (5%), $2,280.00 after code | table row "Nature's Generator L6000 Expandable Power Station", Best tested code / Price after code | 5% of $2,399.99 = $120.00; $2,399.99 − $119.99 = $2,280.00; DEALECTRIC5 accepted at Nature's Generator's checkout on the L3600 (−$74.99, $1,425.00, 19:12) | correct |
| 619 | Nature's Generator L6000 Expandable Power Station: buy link /go/natures-generator-l6000-expandable-power-station | table row "Nature's Generator L6000 Expandable Power Station", Buy link | 302 → awin → www.naturesgenerator.com/products/lithium-6000-power-station (product page); matches offers.json merchant_url; "L6000 Power Station" | correct |
| 620 | Nature's Generator L6000 Expandable Power Station: name link /natures-generator-l6000-expandable-power-station | table row "Nature's Generator L6000 Expandable Power Station", Product | 200, Dealectric page "Nature's Generator L6000 Expandable Power Station, 3,840 Wh LiFePO4, 6" | correct |
| 621 | Nature's Generator L3600 + 200 W Folding Panel: store price $1,949.99 | table row "Nature's Generator L3600 + 200 W Folding Panel", Store price | $1,949.99 ("L3600 + 200W Folding Panel"), 19:02 | correct |
| 622 | Nature's Generator L3600 + 200 W Folding Panel: no stock note (orderable now) | table row "Nature's Generator L3600 + 200 W Folding Panel", Store price cell | orderable (Add to cart), no ship notice | correct |
| 623 | Nature's Generator L3600 + 200 W Folding Panel: DEALECTRIC5 takes $97.49 (5%), $1,852.50 after code | table row "Nature's Generator L3600 + 200 W Folding Panel", Best tested code / Price after code | 5% of $1,949.99 = $97.50; $1,949.99 − $97.49 = $1,852.50; DEALECTRIC5 accepted at Nature's Generator's checkout on the L3600 (−$74.99, $1,425.00, 19:12) | correct |
| 624 | Nature's Generator L3600 + 200 W Folding Panel: buy link /go/natures-generator-l3600-200w | table row "Nature's Generator L3600 + 200 W Folding Panel", Buy link | 302 → awin → www.naturesgenerator.com/products/lithium-3600-solar-generator?variant=40832329089059 (product page); matches offers.json merchant_url; "L3600 + 200W Folding Panel" | correct |
| 625 | Nature's Generator L3600 + 200 W Folding Panel: name link /natures-generator-l3600-200w | table row "Nature's Generator L3600 + 200 W Folding Panel", Product | 200, Dealectric page "Nature's Generator L3600 + 200 W Folding Panel, 3,072 Wh LiFePO4, 3,60" | correct |
| 626 | Nature's Generator L3600 Expandable Power Station: store price $1,499.99 | table row "Nature's Generator L3600 Expandable Power Station", Store price | $1,499.99 ("L3600 Power Station"), 19:02 | correct |
| 627 | Nature's Generator L3600 Expandable Power Station: no stock note (orderable now) | table row "Nature's Generator L3600 Expandable Power Station", Store price cell | orderable (Add to cart), no ship notice | correct |
| 628 | Nature's Generator L3600 Expandable Power Station: DEALECTRIC5 takes $74.99 (5%), $1,425.00 after code | table row "Nature's Generator L3600 Expandable Power Station", Best tested code / Price after code | checkout: DEALECTRIC5 takes $74.99, $1,425.00 before tax | correct |
| 629 | Nature's Generator L3600 Expandable Power Station: buy link /go/natures-generator-l3600-expandable-power-station | table row "Nature's Generator L3600 Expandable Power Station", Buy link | 302 → awin → www.naturesgenerator.com/products/lithium-3600-power-station (product page); matches offers.json merchant_url; "L3600 Power Station" | correct |
| 630 | Nature's Generator L3600 Expandable Power Station: name link /natures-generator-l3600-expandable-power-station | table row "Nature's Generator L3600 Expandable Power Station", Product | 200, Dealectric page "Nature's Generator L3600 Expandable Power Station, 3,072 Wh LiFePO4, 3" | correct |
| 631 | BLUETTI Elite 30 V2 + 100 W Solar Panel Kit: store price $489.99 | table row "BLUETTI Elite 30 V2 + 100 W Solar Panel Kit", Store price | $489.99 ("Elite 30 V2+100W Solar"), 18:46–18:52 | correct |
| 632 | BLUETTI Elite 30 V2 + 100 W Solar Panel Kit: pre-order, ships mid-January 2027 (solar charging cable) | table row "BLUETTI Elite 30 V2 + 100 W Solar Panel Kit", Store price cell | "Deep Gray: Ships in early January / Light Gray: Ships on Dec. 28."; "*Solar Charging Cable ships in mid-January." | correct |
| 633 | BLUETTI Elite 30 V2 + 100 W Solar Panel Kit: DEALECTRIC takes $24.49 (5%), $465.50 after code | table row "BLUETTI Elite 30 V2 + 100 W Solar Panel Kit", Best tested code / Price after code | 5% of $489.99 = $24.50; $489.99 − $24.49 = $465.50; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 634 | BLUETTI Elite 30 V2 + 100 W Solar Panel Kit: buy link /go/bluetti-elite-30-v2-100w-solar-kit | table row "BLUETTI Elite 30 V2 + 100 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47282470027483:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 30 V2+100W Solar" | correct |
| 635 | BLUETTI Elite 30 V2 + 100 W Solar Panel Kit: name link /bluetti-elite-30-v2-100w-solar-kit | table row "BLUETTI Elite 30 V2 + 100 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 30 V2 + 100 W Solar Panel Kit (288 Wh, 600 W)" | correct |
| 636 | BLUETTI Elite 30 mini + 100 W Solar Panel Kit: store price $429.99 | table row "BLUETTI Elite 30 mini + 100 W Solar Panel Kit", Store price | $429.99 ("Elite 30 mini + 100W"), 18:46–18:52 | correct |
| 637 | BLUETTI Elite 30 mini + 100 W Solar Panel Kit: pre-order, ships mid-January 2027 (solar charging cable) | table row "BLUETTI Elite 30 mini + 100 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 30 (PST): Ships starting early-January (in order of purchase)."; "*Solar Charging Cable ships in mid-January."; orderable | correct |
| 638 | BLUETTI Elite 30 mini + 100 W Solar Panel Kit: DEALECTRIC takes $21.49 (5%), $408.50 after code | table row "BLUETTI Elite 30 mini + 100 W Solar Panel Kit", Best tested code / Price after code | 5% of $429.99 = $21.50; $429.99 − $21.49 = $408.50; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 639 | BLUETTI Elite 30 mini + 100 W Solar Panel Kit: buy link /go/bluetti-elite-30-mini-100w-solar-kit | table row "BLUETTI Elite 30 mini + 100 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/50948257186011:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 30 mini + 100W" | correct |
| 640 | BLUETTI Elite 30 mini + 100 W Solar Panel Kit: name link /bluetti-elite-30-mini-100w-solar-kit | table row "BLUETTI Elite 30 mini + 100 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 30 mini + 100 W Solar Panel Kit (288 Wh, 300 W)" | correct |
| 641 | BLUETTI Elite 30 V2 + 60 W Solar Panel Kit: store price $399.99 | table row "BLUETTI Elite 30 V2 + 60 W Solar Panel Kit", Store price | $399.99 ("Elite 30 V2+60W Solar"), 18:46–18:52 | correct |
| 642 | BLUETTI Elite 30 V2 + 60 W Solar Panel Kit: pre-order, ships early January 2027 (Elite 30 V2 station (Deep Gray)) | table row "BLUETTI Elite 30 V2 + 60 W Solar Panel Kit", Store price cell | "Deep Gray: Ships in early January / Light Gray: Ships on Dec. 28."; "*60W Solar Panel ships from 12.25" | correct |
| 643 | BLUETTI Elite 30 V2 + 60 W Solar Panel Kit: DEALECTRIC takes $19.99 (5%), $380.00 after code | table row "BLUETTI Elite 30 V2 + 60 W Solar Panel Kit", Best tested code / Price after code | 5% of $399.99 = $20.00; $399.99 − $19.99 = $380.00; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 644 | BLUETTI Elite 30 V2 + 60 W Solar Panel Kit: buy link /go/bluetti-elite-30-v2-60w-solar-kit | table row "BLUETTI Elite 30 V2 + 60 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/elite-30-v2-60w-solar (product page); matches offers.json merchant_url; "Elite 30 V2+60W Solar" | correct |
| 645 | BLUETTI Elite 30 V2 + 60 W Solar Panel Kit: name link /bluetti-elite-30-v2-60w-solar-kit | table row "BLUETTI Elite 30 V2 + 60 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 30 V2 + 60 W Solar Panel Kit (288 Wh, 600 W)" | correct |
| 646 | BLUETTI Elite 30 mini + 60 W Solar Panel Kit: store price $349.99 | table row "BLUETTI Elite 30 mini + 60 W Solar Panel Kit", Store price | $349.99 ("Elite 30 mini + 60W"), 18:46–18:52 | correct |
| 647 | BLUETTI Elite 30 mini + 60 W Solar Panel Kit: pre-order, ships early January 2027 | table row "BLUETTI Elite 30 mini + 60 W Solar Panel Kit", Store price cell | "Orders placed on or after Nov. 30 (PST): Ships starting early-January (in order of purchase)."; "*60W Solar Panel ships from 12.25"; orderable | correct |
| 648 | BLUETTI Elite 30 mini + 60 W Solar Panel Kit: DEALECTRIC takes $17.49 (5%), $332.50 after code | table row "BLUETTI Elite 30 mini + 60 W Solar Panel Kit", Best tested code / Price after code | 5% of $349.99 = $17.50; $349.99 − $17.49 = $332.50; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 649 | BLUETTI Elite 30 mini + 60 W Solar Panel Kit: buy link /go/bluetti-elite-30-mini-60w-solar-kit | table row "BLUETTI Elite 30 mini + 60 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/50948240900315:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 30 mini + 60W" | correct |
| 650 | BLUETTI Elite 30 mini + 60 W Solar Panel Kit: name link /bluetti-elite-30-mini-60w-solar-kit | table row "BLUETTI Elite 30 mini + 60 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 30 mini + 60 W Solar Panel Kit (288 Wh, 300 W)" | correct |
| 651 | BLUETTI Elite 30 V2 Portable Power Station: store price $299.99 | table row "BLUETTI Elite 30 V2 Portable Power Station", Store price | $299.99 ("Elite 30 V2"), 18:46–18:52 | correct |
| 652 | BLUETTI Elite 30 V2 Portable Power Station: pre-order, ships early January 2027 | table row "BLUETTI Elite 30 V2 Portable Power Station", Store price cell | "Deep Gray: Ships in early January / Light Gray: Ships on Dec. 28."; the linked variant "Elite 30 V2" is $299.99 and checks out | correct |
| 653 | BLUETTI Elite 30 V2 Portable Power Station: DEALECTRIC takes $14.99 (5%), $285.00 after code | table row "BLUETTI Elite 30 V2 Portable Power Station", Best tested code / Price after code | checkout: DEALECTRIC takes $14.99, $285.00 before tax | correct |
| 654 | BLUETTI Elite 30 V2 Portable Power Station: buy link /go/bluetti-elite-30-v2 | table row "BLUETTI Elite 30 V2 Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/47190054568155:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 30 V2" | correct |
| 655 | BLUETTI Elite 30 V2 Portable Power Station: name link /bluetti-elite-30-v2 | table row "BLUETTI Elite 30 V2 Portable Power Station", Product | 200, Dealectric page "BLUETTI Elite 30 V2 Portable Power Station" | correct |
| 656 | BLUETTI Elite 30 mini Portable Power Station: store price $249.99 | table row "BLUETTI Elite 30 mini Portable Power Station", Store price | $249.99 ("Elite 30 mini"), 18:46–18:52 | correct |
| 657 | BLUETTI Elite 30 mini Portable Power Station: pre-order, ships early January 2027 | table row "BLUETTI Elite 30 mini Portable Power Station", Store price cell | "Orders placed on or after Nov. 30 (PST): Ships starting early-January (in order of purchase)."; orderable | correct |
| 658 | BLUETTI Elite 30 mini Portable Power Station: DEALECTRIC takes $12.49 (5%), $237.50 after code | table row "BLUETTI Elite 30 mini Portable Power Station", Best tested code / Price after code | 5% of $249.99 = $12.50; $249.99 − $12.49 = $237.50; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 659 | BLUETTI Elite 30 mini Portable Power Station: buy link /go/bluetti-elite-30-mini | table row "BLUETTI Elite 30 mini Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/cart/50885594087643:1?discount=DEALECTRIC (cart link holding the row's variant); matches offers.json merchant_url; "Elite 30 mini" | correct |
| 660 | BLUETTI Elite 30 mini Portable Power Station: name link /bluetti-elite-30-mini | table row "BLUETTI Elite 30 mini Portable Power Station", Product | 200, Dealectric page "BLUETTI Elite 30 mini Portable Power Station (288 Wh, 300 W)" | correct |
| 661 | BLUETTI Elite 10 Mini Portable Power Station: store price $129.99 | table row "BLUETTI Elite 10 Mini Portable Power Station", Store price | $129.99 ("Gray"), 18:46–18:52 | correct |
| 662 | BLUETTI Elite 10 Mini Portable Power Station: no stock note (orderable now) | table row "BLUETTI Elite 10 Mini Portable Power Station", Store price cell | no ship notice; orderable | correct |
| 663 | BLUETTI Elite 10 Mini Portable Power Station: DEALECTRIC takes $6.49 (5%), $123.50 after code | table row "BLUETTI Elite 10 Mini Portable Power Station", Best tested code / Price after code | 5% of $129.99 = $6.50; $129.99 − $6.49 = $123.50; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each | correct |
| 664 | BLUETTI Elite 10 Mini Portable Power Station: buy link /go/bluetti-elite-10-mini | table row "BLUETTI Elite 10 Mini Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/products/elite-10-mini-portable-power-station (product page); matches offers.json merchant_url; "Gray" | correct |
| 665 | BLUETTI Elite 10 Mini Portable Power Station: name link /bluetti-elite-10-mini | table row "BLUETTI Elite 10 Mini Portable Power Station", Product | 200, Dealectric page "BLUETTI Elite 10 Mini Portable Power Station, 128 Wh LiFePO4, 200 W (D" | correct |
| 666 | Tenergy T320 Portable Power Station: store price $225.99 | table row "Tenergy T320 Portable Power Station", Store price | "You Pay: $225.99", 18:57 | correct |
| 667 | Tenergy T320 Portable Power Station: no stock note (orderable now) | table row "Tenergy T320 Portable Power Station", Store price cell | "In Stock (Free Shipping) · Order now to ship in 1 Business Day" | correct |
| 668 | Tenergy T320 Portable Power Station: buy link /go/tenergy-t320-300wh-power-station | table row "Tenergy T320 Portable Power Station", Buy link | 302 → CJ → power.tenergy.com/tenergy-t320-portable-power-station-300wh-battery-110v-200w-surge-400w-two-pure-sine-wave-ac (product page); matches offers.json merchant_url; "None" | correct |
| 669 | Tenergy T320 Portable Power Station: name link /tenergy-t320-300wh-power-station | table row "Tenergy T320 Portable Power Station", Product | 200, Dealectric page "Tenergy T320 Portable Power Station, 300 Wh LiFePO4, 200 W" | correct |
| 670 | Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery: store price $799.99 | table row "Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery", Store price | $799.99, 18:59 | correct |
| 671 | Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery: no stock note (orderable now) | table row "Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery", Store price cell | Add to Cart, "Estimated dispatch time varies by product", no notice | correct |
| 672 | Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery: buy link /go/anker-solix-everfrost-2-40l | table row "Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery", Buy link | 302 → Rakuten → www.ankersolix.com/products/everfrost-2-40l-electric-cooler (product page); matches offers.json merchant_url; "None" | correct |
| 673 | Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery: name link /anker-solix-everfrost-2-40l | table row "Anker SOLIX EverFrost 2 40L Electric Cooler with 288 Wh Removable Battery", Product | 200, Dealectric page "Anker SOLIX EverFrost 2 40L Electric Cooler (42 qt) with 288 Wh Remova" | correct |
| 674 | Nature's Generator 150 W Wind Turbine with controller and 100 ft cable: store price $549.99 | table row "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable", Store price | $549.99 ("Default Title"), 19:03 | correct |
| 675 | Nature's Generator 150 W Wind Turbine with controller and 100 ft cable: pre-order, ships mid-December 2026 | table row "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable", Store price cell | "Shipping Notice: Due to high demand, orders are expected to ship around mid December 2026." Add to cart (the store does not call it a pre-order; the date matches) | correct |
| 676 | Nature's Generator 150 W Wind Turbine with controller and 100 ft cable: no code applies, $549.99 | table row "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable", Best tested code / Price after code | checkout (19:28): DEALECTRIC5 (−$27.49), discounted price $522.50 | wrong |
| 677 | Nature's Generator 150 W Wind Turbine with controller and 100 ft cable: buy link /go/natures-generator-150w-wind-turbine | table row "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable", Buy link | 302 → awin → www.naturesgenerator.com/products/natures-generator-wind-turbine (product page); matches offers.json merchant_url; "Default Title" | correct |
| 678 | Nature's Generator 150 W Wind Turbine with controller and 100 ft cable: name link /natures-generator-150w-wind-turbine | table row "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable", Product | 200, Dealectric page "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable" | correct |
| 679 | Growatt INFINITY 2000 PRO Portable Power Station: store price $799.00 | table row "Growatt INFINITY 2000 PRO Portable Power Station", Store price | $799.00 ("INFINITY 2000 PRO"), 19:01 | correct |
| 680 | Growatt INFINITY 2000 PRO Portable Power Station: no stock note (orderable now) | table row "Growatt INFINITY 2000 PRO Portable Power Station", Store price cell | orderable (Add to cart), no ship notice | correct |
| 681 | Growatt INFINITY 2000 PRO Portable Power Station: buy link /go/growatt-infinity-2000-pro | table row "Growatt INFINITY 2000 PRO Portable Power Station", Buy link | 302 → awin → www.growattportable.com/products/growatt-infinity-2000-pro-portable-power-station (product page); matches offers.json merchant_url; "INFINITY 2000 PRO" | correct |
| 682 | Growatt INFINITY 2000 PRO Portable Power Station: name link /growatt-infinity-2000-pro | table row "Growatt INFINITY 2000 PRO Portable Power Station", Product | 200, Dealectric page "Growatt INFINITY 2000 PRO Portable Power Station, 2,048 Wh LiFePO4, 2," | correct |
| 683 | Growatt HELIOS 3600 Portable Power Station: store price $1,599.00 | table row "Growatt HELIOS 3600 Portable Power Station", Store price | $1,599.00 ("HELIOS 3600"), 19:01 | correct |
| 684 | Growatt HELIOS 3600 Portable Power Station: no stock note (orderable now) | table row "Growatt HELIOS 3600 Portable Power Station", Store price cell | orderable (Add to cart), no ship notice | correct |
| 685 | Growatt HELIOS 3600 Portable Power Station: buy link /go/growatt-helios-3600 | table row "Growatt HELIOS 3600 Portable Power Station", Buy link | 302 → awin → www.growattportable.com/products/growatt-helios-3600-portable-power-station (product page); matches offers.json merchant_url; "HELIOS 3600" | correct |
| 686 | Growatt HELIOS 3600 Portable Power Station: name link /growatt-helios-3600 | table row "Growatt HELIOS 3600 Portable Power Station", Product | 200, Dealectric page "Growatt HELIOS 3600 Portable Power Station, 3,686 Wh LiFePO4, 3,600 W," | correct |
| 687 | Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger: store price $1,355.00 | table row "Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger", Store price | $1,355.00 ("6KW 48V Inverter UL1741"), 18:58 | correct |
| 688 | Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger: no stock note (orderable now) | table row "Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger", Store price cell | orderable (Add to cart), no ship notice | correct |
| 689 | Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger: buy link /go/sungoldpower-6000w-48v-split-phase-inverter-charger | table row "Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger", Buy link | 302 → awin → sungoldpower.com/products/6000w-peak-18000w-dc-48v-split-pure-sine-wave-inverter-with-charger?variant=39652614 (product page); matches offers.json merchant_url; "6KW 48V Inverter UL1741" | correct |
| 690 | Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger: name link /sungoldpower-6000w-48v-split-phase-inverter-charger | table row "Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Charger", Product | 200, Dealectric page "Sun Gold Power 6000W 48V Split Phase Pure Sine Wave Inverter With Char" | correct |
| 691 | Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P: store price $1,150.00 | table row "Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P", Store price | $1,150.00 ("Only Inverter"), 18:58 | correct |
| 692 | Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P: no stock note (orderable now) | table row "Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P", Store price cell | orderable (Add to cart), no ship notice | correct |
| 693 | Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P: buy link /go/sungoldpower-sph6548p-6-5kw-48v-hybrid-inverter | table row "Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P", Buy link | 302 → awin → sungoldpower.com/products/6500w-48v-solar-charge-inverter-parallel-wifi-monitor?variant=42959435038857 (product page); matches offers.json merchant_url; "Only Inverter" | correct |
| 694 | Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P: name link /sungoldpower-sph6548p-6-5kw-48v-hybrid-inverter | table row "Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P", Product | 200, Dealectric page "Sun Gold Power 6.5KW 48V Split Phase Solar Inverter SPH6548P (Wi-Fi mo" | correct |
| 695 | BLUETTI AC180 + 2× 200 W Solar Panel Kit: store price $1,232.00 | table row "BLUETTI AC180 + 2× 200 W Solar Panel Kit", Store price | $1,232.00 ("AC180+2*200W Solar \| 1800W,1152Wh,400W Solar Kit"), 18:46–18:52 | correct |
| 696 | BLUETTI AC180 + 2× 200 W Solar Panel Kit: pre-order, ships Jan 20 | table row "BLUETTI AC180 + 2× 200 W Solar Panel Kit", Store price cell | "AC180 ships from 12.24."; "200W and 350W Solar Panel ships from 1.20."; "All others ship as normal."; orderable | correct |
| 697 | BLUETTI AC180 + 2× 200 W Solar Panel Kit: no code applies, $1,232.00 | table row "BLUETTI AC180 + 2× 200 W Solar Panel Kit", Best tested code / Price after code | checkout (19:11): DEALECTRIC (−$61.60), discounted price $1,170.40 | wrong |
| 698 | BLUETTI AC180 + 2× 200 W Solar Panel Kit: buy link /go/bluetti-ac180-2x200w-solar-kit | table row "BLUETTI AC180 + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/45791800885467:1 (cart link holding the row's variant); matches offers.json merchant_url; "AC180+2*200W Solar \| 1800W,1152Wh,400W Solar Kit" | correct |
| 699 | BLUETTI AC180 + 2× 200 W Solar Panel Kit: name link /bluetti-ac180-2x200w-solar-kit | table row "BLUETTI AC180 + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI AC180 + 2× 200 W Solar Panel Kit (1,152 Wh, 1,800 W, 400 W of " | correct |
| 700 | Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit: store price $5,499.00 | table row "Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit", Store price | $5,499.00 ("2 X SG48100P [10.24kwh]"), 18:58 | correct |
| 701 | Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit: no stock note (orderable now) | table row "Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit", Store price cell | orderable (Add to cart), no ship notice | correct |
| 702 | Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit: buy link /go/sungoldpower-sgr-8k10e-off-grid-solar-kit | table row "Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit", Buy link | 302 → awin → sungoldpower.com/products/off-grid-solar-kit-8000w-48vdc-120v-240v-lifepo4-10-24kwh-lithium-battery-8-x-415-wa (product page); matches offers.json merchant_url; "2 X SG48100P [10.24kwh]" | correct |
| 703 | Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit: name link /sungoldpower-sgr-8k10e-off-grid-solar-kit | table row "Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit", Product | 200, Dealectric page "Sun Gold Power SGR-8K10E Complete Off-Grid Solar Kit, 8,000 W 120/240 " | correct |
| 704 | Anker SOLIX E10 + Power Dock: store price $13,798.00 | table row "Anker SOLIX E10 + Power Dock", Store price | $13,798.00 (was $14,098.00) on the selected option, 18:59 | correct |
| 705 | Anker SOLIX E10 + Power Dock: Anker ships the system now in California and Texas (the Power Dock follows in early January) and in mid-January elsewhere | table row "Anker SOLIX E10 + Power Dock", Store price cell | "With Power Dock: CA/TX — system ships now, Dock follows early Jan. Other states — ships together mid-Jan" | correct |
| 706 | Anker SOLIX E10 + Power Dock: buy link /go/anker-solix-e10-2-power-module-4-battery-power-dock | table row "Anker SOLIX E10 + Power Dock", Buy link | 302 → Rakuten → www.ankersolix.com/products/e10-b?o_c=&s_main=B17E114D&varId=61010492555594 (product page); matches offers.json merchant_url; "None" | correct |
| 707 | Anker SOLIX E10 + Power Dock: name link /anker-solix-e10-2-power-module-4-battery-power-dock | table row "Anker SOLIX E10 + Power Dock", Product | 200, Dealectric page "Anker SOLIX E10 (2× Power Module + 4× B6000 Battery) + Power Dock, 24." | correct |
| 708 | Sun Gold Power SGM-5K5E Off-Grid Solar Kit: store price $3,145.00 | table row "Sun Gold Power SGM-5K5E Off-Grid Solar Kit", Store price | $3,145.00 ("Default Title"), 18:58 | correct |
| 709 | Sun Gold Power SGM-5K5E Off-Grid Solar Kit: no stock note (orderable now) | table row "Sun Gold Power SGM-5K5E Off-Grid Solar Kit", Store price cell | orderable (Add to cart), no ship notice | correct |
| 710 | Sun Gold Power SGM-5K5E Off-Grid Solar Kit: buy link /go/sungoldpower-sgm-5k5e-off-grid-solar-kit | table row "Sun Gold Power SGM-5K5E Off-Grid Solar Kit", Buy link | 302 → awin → sungoldpower.com/products/off-grid-solar-kit-5000w-48vdc-120v-5-12kwh-powerwall-battery-6-x-200-watts-solar-pa (product page); matches offers.json merchant_url; "Default Title" | correct |
| 711 | Sun Gold Power SGM-5K5E Off-Grid Solar Kit: name link /sungoldpower-sgm-5k5e-off-grid-solar-kit | table row "Sun Gold Power SGM-5K5E Off-Grid Solar Kit", Product | 200, Dealectric page "Sun Gold Power SGM-5K5E Off-Grid Solar Kit, 5,000 W 48 V 120 V inverte" | correct |
| 712 | Sun Gold Power SGR-10K20E Off-Grid Solar Kit: store price $8,390.00 | table row "Sun Gold Power SGR-10K20E Off-Grid Solar Kit", Store price | $8,390.00 ("Default Title"), 18:58 | correct |
| 713 | Sun Gold Power SGR-10K20E Off-Grid Solar Kit: no stock note (orderable now) | table row "Sun Gold Power SGR-10K20E Off-Grid Solar Kit", Store price cell | orderable (Add to cart), no ship notice | correct |
| 714 | Sun Gold Power SGR-10K20E Off-Grid Solar Kit: buy link /go/sungoldpower-sgr-10k20e-off-grid-solar-kit | table row "Sun Gold Power SGR-10K20E Off-Grid Solar Kit", Buy link | 302 → awin → sungoldpower.com/products/off-grid-solar-kit-10kw-48vdc-120v-240v-lifepo4-20-48kwh-lithium-battery-12-x-450-wa (product page); matches offers.json merchant_url; "Default Title" | correct |
| 715 | Sun Gold Power SGR-10K20E Off-Grid Solar Kit: name link /sungoldpower-sgr-10k20e-off-grid-solar-kit | table row "Sun Gold Power SGR-10K20E Off-Grid Solar Kit", Product | 200, Dealectric page "Sun Gold Power SGR-10K20E Off-Grid Solar Kit, 10,000 W 120/240 V inver" | correct |
| 716 | Anker SOLIX E10: store price $5,999.00 | table row "Anker SOLIX E10", Store price | $5,999.00 (was $6,299.00) on the selected option, 18:59 | correct |
| 717 | Anker SOLIX E10: pre-order, ships mid-January 2027 | table row "Anker SOLIX E10", Store price cell | ankersolix.com: "E10 system (No Power Dock): in stock in CA/TX only; other states ship mid-Jan." Add to Cart | wrong |
| 718 | Anker SOLIX E10: buy link /go/anker-solix-e10-power-module-2-battery | table row "Anker SOLIX E10", Buy link | 302 → Rakuten → www.ankersolix.com/products/e10-b?o_c=&s_main=B17E1144&varId=61010423873866 (product page); matches offers.json merchant_url; "None" | correct |
| 719 | Anker SOLIX E10: name link /anker-solix-e10-power-module-2-battery | table row "Anker SOLIX E10", Product | 200, Dealectric page "Anker SOLIX E10 (1× Power Module + 2× B6000 Battery), 12.288 kWh, 7.68" | correct |
| 720 | Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger: store price $1,355.00 | table row "Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger", Store price | $1,355.00 ("Only Inverter"), 18:58 | correct |
| 721 | Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger: no stock note (orderable now) | table row "Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger", Store price cell | orderable (Add to cart), no ship notice | correct |
| 722 | Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger: buy link /go/sungoldpower-6000w-24v-split-phase-inverter-charger | table row "Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger", Buy link | 302 → awin → sungoldpower.com/products/6000w-peak-18000w-dc-24v-split-pure-sine-wave-inverter-with-charger?variant=39652618 (product page); matches offers.json merchant_url; "Only Inverter" | correct |
| 723 | Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger: name link /sungoldpower-6000w-24v-split-phase-inverter-charger | table row "Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Charger", Product | 200, Dealectric page "Sun Gold Power 6000W 24V Split Phase Pure Sine Wave Inverter With Char" | correct |
| 724 | Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger: store price $1,040.00 | table row "Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger", Store price | $1,040.00 ("Only Inverter"), 18:58 | correct |
| 725 | Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger: no stock note (orderable now) | table row "Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger", Store price cell | orderable (Add to cart), no ship notice | correct |
| 726 | Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger: buy link /go/sungoldpower-4000w-12v-split-phase-inverter-charger | table row "Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger", Buy link | 302 → awin → sungoldpower.com/products/4000w-peak-12000w-dc-12v-split-pure-sine-wave-inverter-with-charger?variant=39652705 (product page); matches offers.json merchant_url; "Only Inverter" | correct |
| 727 | Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger: name link /sungoldpower-4000w-12v-split-phase-inverter-charger | table row "Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With Charger", Product | 200, Dealectric page "Sun Gold Power 4000W DC 12V Split Phase Pure Sine Wave Inverter With C" | correct |
| 728 | Anker SOLIX S2000 Portable Power Station: store price $999.99 | table row "Anker SOLIX S2000 Portable Power Station", Store price | $999.99, 18:59 | correct |
| 729 | Anker SOLIX S2000 Portable Power Station: orders placed since Nov. 26 ship within 7–13 weeks | table row "Anker SOLIX S2000 Portable Power Station", Store price cell | "Orders placed on or after Nov. 26 will ship within 7-13 weeks." Add to Cart | correct |
| 730 | Anker SOLIX S2000 Portable Power Station: buy link /go/anker-solix-s2000 | table row "Anker SOLIX S2000 Portable Power Station", Buy link | 302 → Rakuten → www.ankersolix.com/products/s2000-portable-power-station (product page); matches offers.json merchant_url; "None" | correct |
| 731 | Anker SOLIX S2000 Portable Power Station: name link /anker-solix-s2000 | table row "Anker SOLIX S2000 Portable Power Station", Product | 200, Dealectric page "Anker SOLIX S2000 Portable Power Station, 2,010 Wh LFP, 1,500 W" | correct |
| 732 | Anker SOLIX C1000 Gen 2 Portable Power Station: store price $699.99 | table row "Anker SOLIX C1000 Gen 2 Portable Power Station", Store price | $699.99, 18:59 | correct |
| 733 | Anker SOLIX C1000 Gen 2 Portable Power Station: pre-order, ships early February 2027 | table row "Anker SOLIX C1000 Gen 2 Portable Power Station", Store price cell | ankersolix.com: "Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks." Add to Cart; no pre-order label and no February date | wrong |
| 734 | Anker SOLIX C1000 Gen 2 Portable Power Station: buy link /go/anker-solix-c1000-gen-2-ankersolix | table row "Anker SOLIX C1000 Gen 2 Portable Power Station", Buy link | 302 → Rakuten → www.ankersolix.com/products/c1000-gen2 (product page); matches offers.json merchant_url; "None" | correct |
| 735 | Anker SOLIX C1000 Gen 2 Portable Power Station: name link /anker-solix-c1000-gen-2-ankersolix | table row "Anker SOLIX C1000 Gen 2 Portable Power Station", Product | 200, Dealectric page "Anker SOLIX C1000 Gen 2 Portable Power Station, 1,024 Wh LiFePO4, 2,00" | correct |
| 736 | BLUETTI Elite 400 + 500 W Solar Panel Kit: store price $2,249.00 | table row "BLUETTI Elite 400 + 500 W Solar Panel Kit", Store price | $2,249.00 ("Elite 400+500W"), 18:46–18:52 | correct |
| 737 | BLUETTI Elite 400 + 500 W Solar Panel Kit: pre-order, ships early March 2027 (Elite 400 power station) | table row "BLUETTI Elite 400 + 500 W Solar Panel Kit", Store price cell | "The Elite 400 is expected to ship in early March for orders placed on or after Nov. 29 (PST)."; "The Elite 400 is expected to ship in early-March for orders placed on or after Nov. 29 (PST)."; "*500W panel ships 1.20"; orderable | correct |
| 738 | BLUETTI Elite 400 + 500 W Solar Panel Kit: no code applies, $2,249.00 | table row "BLUETTI Elite 400 + 500 W Solar Panel Kit", Best tested code / Price after code | checkout (19:31): DEALECTRIC (−$112.45), discounted price $2,136.55 | wrong |
| 739 | BLUETTI Elite 400 + 500 W Solar Panel Kit: buy link /go/bluetti-elite-400-500w-solar-kit | table row "BLUETTI Elite 400 + 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/49004795953371:1 (cart link holding the row's variant); matches offers.json merchant_url; "Elite 400+500W" | correct |
| 740 | BLUETTI Elite 400 + 500 W Solar Panel Kit: name link /bluetti-elite-400-500w-solar-kit | table row "BLUETTI Elite 400 + 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 400 + 500 W Solar Panel Kit (3,840 Wh, 2,600 W)" | correct |
| 741 | BLUETTI Elite 400 + 2× 350 W Solar Panel Kit: store price $2,448.00 | table row "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit", Store price | $2,448.00 ("Elite 400+2*350W"), 18:46–18:52 | correct |
| 742 | BLUETTI Elite 400 + 2× 350 W Solar Panel Kit: pre-order, ships early March 2027 (Elite 400 power station) | table row "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit", Store price cell | "The Elite 400 is expected to ship in early March for orders placed on or after Nov. 29 (PST)."; "The Elite 400 is expected to ship in early-March for orders placed on or after Nov. 29 (PST)."; "*350W Panel ships on 1.20"; orderable | correct |
| 743 | BLUETTI Elite 400 + 2× 350 W Solar Panel Kit: no code applies, $2,448.00 | table row "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit", Best tested code / Price after code | checkout (19:32): DEALECTRIC (−$122.40), discounted price $2,325.60 | wrong |
| 744 | BLUETTI Elite 400 + 2× 350 W Solar Panel Kit: buy link /go/bluetti-elite-400-2x350w-solar-kit | table row "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/cart/47915195957467:1 (cart link holding the row's variant); matches offers.json merchant_url; "Elite 400+2*350W" | correct |
| 745 | BLUETTI Elite 400 + 2× 350 W Solar Panel Kit: name link /bluetti-elite-400-2x350w-solar-kit | table row "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit (3,840 Wh, 2,600 W, 700 W" | correct |
| 746 | Sun Gold Power 8KW 48V Split Phase Solar Inverter: store price $1,450.00 | table row "Sun Gold Power 8KW 48V Split Phase Solar Inverter", Store price | $1,450.00 ("Only Inverter"), 18:58 | correct |
| 747 | Sun Gold Power 8KW 48V Split Phase Solar Inverter: no stock note (orderable now) | table row "Sun Gold Power 8KW 48V Split Phase Solar Inverter", Store price cell | orderable (Add to cart), no ship notice | correct |
| 748 | Sun Gold Power 8KW 48V Split Phase Solar Inverter: buy link /go/sungoldpower-8kw-48v-split-phase-inverter | table row "Sun Gold Power 8KW 48V Split Phase Solar Inverter", Buy link | 302 → awin → sungoldpower.com/products/8kw-off-grid-solar-inverter-ul1741?variant=42834839634057 (product page); matches offers.json merchant_url; "Only Inverter" | correct |
| 749 | Sun Gold Power 8KW 48V Split Phase Solar Inverter: name link /sungoldpower-8kw-48v-split-phase-inverter | table row "Sun Gold Power 8KW 48V Split Phase Solar Inverter", Product | 200, Dealectric page "Sun Gold Power 8KW 48V Split Phase Solar Inverter (UL 1741 by ETL, 6 H" | correct |
| 750 | BougeRV Arch 2.0 200W N-Type Flexible Solar Panel: store price $249.99 | table row "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel", Store price | $249.99 ("1PC"), 19:00 | correct |
| 751 | BougeRV Arch 2.0 200W N-Type Flexible Solar Panel: no stock note (orderable now) | table row "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel", Store price cell | orderable (Add to cart), no ship notice | correct |
| 752 | BougeRV Arch 2.0 200W N-Type Flexible Solar Panel: no code applies, $249.99 | table row "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel", Best tested code / Price after code | checkout (19:28, 19:28, 19:31): "Discount code GGP10 (−$24.99)", discounted price $225.00, whatever code was passed in | wrong |
| 753 | BougeRV Arch 2.0 200W N-Type Flexible Solar Panel: buy link /go/bougerv-arch2-200w | table row "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel", Buy link | 302 → awin → www.bougerv.com/cart/51532413927640:1 (cart link holding the row's variant); matches offers.json merchant_url; "1PC" | correct |
| 754 | BougeRV Arch 2.0 200W N-Type Flexible Solar Panel: name link /bougerv-arch2-200w | table row "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel", Product | 200, Dealectric page "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel, fiberglass back, be" | correct |
| 755 | Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit: store price $1,349.00 | table row "Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit", Store price | $1,349.00 ("INFINITY 2000 PRO + 3*200W Solar Panel"), 19:01 | correct |
| 756 | Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit: no stock note (orderable now) | table row "Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit", Store price cell | orderable (Add to cart), no ship notice | correct |
| 757 | Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit: buy link /go/growatt-infinity-2000-pro-3x200w-solar-kit | table row "Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit", Buy link | 302 → awin → www.growattportable.com/products/growatt-infinity-2000-pro-portable-power-station?variant=46405190582459 (product page); matches offers.json merchant_url; "INFINITY 2000 PRO + 3*200W Solar Panel" | correct |
| 758 | Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit: name link /growatt-infinity-2000-pro-3x200w-solar-kit | table row "Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit", Product | 200, Dealectric page "Growatt INFINITY 2000 PRO + 3 × 200 W Solar Panel Kit (2,048 Wh, 2,400" | correct |
| 759 | Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit: store price $1,699.00 | table row "Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit", Store price | $1,699.00 ("INFINITY 2000 PRO + 4*200W Solar Panel"), 19:01 | correct |
| 760 | Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit: no stock note (orderable now) | table row "Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit", Store price cell | orderable (Add to cart), no ship notice | correct |
| 761 | Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit: buy link /go/growatt-infinity-2000-pro-4x200w-solar-kit | table row "Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit", Buy link | 302 → awin → www.growattportable.com/products/growatt-infinity-2000-pro-portable-power-station?variant=46405190746299 (product page); matches offers.json merchant_url; "INFINITY 2000 PRO + 4*200W Solar Panel" | correct |
| 762 | Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit: name link /growatt-infinity-2000-pro-4x200w-solar-kit | table row "Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit", Product | 200, Dealectric page "Growatt INFINITY 2000 PRO + 4 × 200 W Solar Panel Kit (2,048 Wh, 2,400" | correct |
| 763 | Growatt HELIOS 3600 ×2 + Double Voltage Hub: store price $2,899.00 | table row "Growatt HELIOS 3600 ×2 + Double Voltage Hub", Store price | $2,899.00 ("HELIOS 3600*2 +Double Voltage Hub"), 19:01 | correct |
| 764 | Growatt HELIOS 3600 ×2 + Double Voltage Hub: no stock note (orderable now) | table row "Growatt HELIOS 3600 ×2 + Double Voltage Hub", Store price cell | orderable (Add to cart), no ship notice | correct |
| 765 | Growatt HELIOS 3600 ×2 + Double Voltage Hub: buy link /go/growatt-helios-3600-x2-hub | table row "Growatt HELIOS 3600 ×2 + Double Voltage Hub", Buy link | 302 → awin → www.growattportable.com/products/growatt-helios-3600-portable-power-station?variant=46387070894267 (product page); matches offers.json merchant_url; "HELIOS 3600*2 +Double Voltage Hub" | correct |
| 766 | Growatt HELIOS 3600 ×2 + Double Voltage Hub: name link /growatt-helios-3600-x2-hub | table row "Growatt HELIOS 3600 ×2 + Double Voltage Hub", Product | 200, Dealectric page "Growatt HELIOS 3600 ×2 + Double Voltage Hub, 7,372 Wh LiFePO4, 120/240" | correct |
| 767 | Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit: store price $1,048.00 | table row "Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit", Store price | $1,048.00 ("INFINITY 2000 PRO + 1*200W Solar Panel"), 18:56 | correct |
| 768 | Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit: no stock note (orderable now) | table row "Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit", Store price cell | orderable (Add to cart), no ship notice | correct |
| 769 | Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit: buy link /go/growatt-infinity-2000-pro-1-200-w-solar-panel | table row "Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit", Buy link | 302 → awin → growattportable.com/products/growatt-infinity-2000-pro-portable-power-station?variant=46404481253563 (product page); matches offers.json merchant_url; "INFINITY 2000 PRO + 1*200W Solar Panel" | correct |
| 770 | Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit: name link /growatt-infinity-2000-pro-1-200-w-solar-panel | table row "Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit", Product | 200, Dealectric page "Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit (2,048 Wh, 2,400 " | correct |
| 771 | ALLPOWERS R4000 Portable Power Station: store price $1,499.00 | table row "ALLPOWERS R4000 Portable Power Station", Store price | $1,499.00 ("Default Title"), 18:53 | correct |
| 772 | ALLPOWERS R4000 Portable Power Station: sold out; last listed price | table row "ALLPOWERS R4000 Portable Power Station", Store price cell | Sold out on the product page; variant not available | correct |
| 773 | ALLPOWERS R4000 Portable Power Station: APBF12 takes $179.88 (12%), $1,319.12 after code | table row "ALLPOWERS R4000 Portable Power Station", Best tested code / Price after code | 12% of $1,499.00 = $179.88; $1,499.00 − $179.88 = $1,319.12; APBF12 accepted at ALLPOWERS's checkout on every available $1,000+ row (19:21–19:23) (this item is sold out and cannot be carted) | correct |
| 774 | ALLPOWERS R4000 Portable Power Station: buy link /go/allpowers-r4000-3456wh | table row "ALLPOWERS R4000 Portable Power Station", Buy link | 302 → CJ → iallpowers.com/discount/APBF12?redirect=%2Fproducts%2Fallpowers-r4000-power-station (product page through /discount/APBF12); matches offers.json merchant_url; "Default Title" | correct |
| 775 | ALLPOWERS R4000 Portable Power Station: name link /allpowers-r4000-3456wh | table row "ALLPOWERS R4000 Portable Power Station", Product | 200, Dealectric page "ALLPOWERS R4000 Portable Power Station, 3,456 Wh, 3,600 W" | correct |
| 776 | OSCAL PowerMax 3600 SE Portable Power Station: store price $1,199.00 | table row "OSCAL PowerMax 3600 SE Portable Power Station", Store price | $1,199.00 ("US Standard / PowerMax 3600 SE"), 18:57 | correct |
| 777 | OSCAL PowerMax 3600 SE Portable Power Station: sold out; last listed price | table row "OSCAL PowerMax 3600 SE Portable Power Station", Store price cell | Sold out on the store page; variant not available | correct |
| 778 | OSCAL PowerMax 3600 SE Portable Power Station: RKNZF5TVK1F2 takes $119.90 (10%), $1,079.10 after code | table row "OSCAL PowerMax 3600 SE Portable Power Station", Best tested code / Price after code | 10% of $1,199.00 = $119.90 holds as arithmetic; every OSCAL power station is sold out, so the code cannot be put through a cart | could not verify |
| 779 | OSCAL PowerMax 3600 SE Portable Power Station: buy link /go/oscal-powermax-3600-se-3600wh | table row "OSCAL PowerMax 3600 SE Portable Power Station", Buy link | 302 → awin → store.oscal.hk/products/oscal-powermax-3600-se-price (product page); matches offers.json merchant_url; "US Standard / PowerMax 3600 SE" | correct |
| 780 | OSCAL PowerMax 3600 SE Portable Power Station: name link /oscal-powermax-3600-se-3600wh | table row "OSCAL PowerMax 3600 SE Portable Power Station", Product | 200, Dealectric page "OSCAL PowerMax 3600 SE Portable Power Station, 3,600 Wh, 3,600 W AC" | correct |
| 781 | ALLPOWERS R600 Portable Power Station: store price $219.00 | table row "ALLPOWERS R600 Portable Power Station", Store price | $219.00 ("R600 Black"), 18:55 | correct |
| 782 | ALLPOWERS R600 Portable Power Station: sold out; last listed price | table row "ALLPOWERS R600 Portable Power Station", Store price cell | Sold out on the product page; variant not available | correct |
| 783 | ALLPOWERS R600 Portable Power Station: DEALECTRIC10 takes $21.90 (10%), $197.10 after code | table row "ALLPOWERS R600 Portable Power Station", Best tested code / Price after code | 10% of $219.00 = $21.90; $219.00 − $21.90 = $197.10; DEALECTRIC10 accepted at ALLPOWERS's checkout (19:23–19:26) (this item is sold out and cannot be carted) | correct |
| 784 | ALLPOWERS R600 Portable Power Station: buy link /go/allpowers-r600-299wh | table row "ALLPOWERS R600 Portable Power Station", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowersportable-power-station-r600-600w-299wh-wi (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "R600 Black" | correct |
| 785 | ALLPOWERS R600 Portable Power Station: name link /allpowers-r600-299wh | table row "ALLPOWERS R600 Portable Power Station", Product | 200, Dealectric page "ALLPOWERS R600 Portable Power Station, 299 Wh, 600 W" | correct |
| 786 | ALLPOWERS SP033 200 W Foldable Solar Panel: store price $199.00 | table row "ALLPOWERS SP033 200 W Foldable Solar Panel", Store price | $199.00 ("Default Title"), 18:54 | correct |
| 787 | ALLPOWERS SP033 200 W Foldable Solar Panel: sold out; last listed price | table row "ALLPOWERS SP033 200 W Foldable Solar Panel", Store price cell | Sold out on the product page; variant not available | correct |
| 788 | ALLPOWERS SP033 200 W Foldable Solar Panel: DEALECTRIC10 takes $19.90 (10%), $179.10 after code | table row "ALLPOWERS SP033 200 W Foldable Solar Panel", Best tested code / Price after code | 10% of $199.00 = $19.90; $199.00 − $19.90 = $179.10; DEALECTRIC10 accepted at ALLPOWERS's checkout (19:23–19:26) (this item is sold out and cannot be carted) | correct |
| 789 | ALLPOWERS SP033 200 W Foldable Solar Panel: buy link /go/allpowers-sp033-200w-solar-panel | table row "ALLPOWERS SP033 200 W Foldable Solar Panel", Buy link | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=%2Fproducts%2Fallpowers-sp033-portable-polycrystalline-solar-pan (product page through /discount/DEALECTRIC10); matches offers.json merchant_url; "Default Title" | correct |
| 790 | ALLPOWERS SP033 200 W Foldable Solar Panel: name link /allpowers-sp033-200w-solar-panel | table row "ALLPOWERS SP033 200 W Foldable Solar Panel", Product | 200, Dealectric page "ALLPOWERS SP033 200 W Foldable Solar Panel" | correct |
| 791 | OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit: store price $2,799.98 | table row "OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit", Store price | $2,799.98 ("US Standard / PowerMax 6000 + 4PCS PM400 SE Solar Panel 400W"), 18:58 | correct |
| 792 | OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit: sold out; last listed price | table row "OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit", Store price cell | Sold out on the store page; variant not available | correct |
| 793 | OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit: RKNZF5TVK1F2 takes $279.99 (10%), $2,519.99 after code | table row "OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit", Best tested code / Price after code | 10% of $2,799.98 = $280.00 holds as arithmetic; every OSCAL power station is sold out, so the code cannot be put through a cart | could not verify |
| 794 | OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit: buy link /go/oscal-powermax-6000-4x-pm400-se-solar-kit | table row "OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit", Buy link | 302 → awin → store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=680365918128 (product page); matches offers.json merchant_url; "US Standard / PowerMax 6000 + 4PCS PM400 SE Solar Panel 400W" | correct |
| 795 | OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit: name link /oscal-powermax-6000-4x-pm400-se-solar-kit | table row "OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit", Product | 200, Dealectric page "OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit (3,600 Wh," | correct |
| 796 | OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit: store price $2,499.98 | table row "OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit", Store price | $2,499.98 ("US Standard / PowerMax 6000 + 3PCS PM400 SE Solar Panel 400W"), 18:57 | correct |
| 797 | OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit: sold out; last listed price | table row "OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit", Store price cell | Sold out on the store page; variant not available | correct |
| 798 | OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit: RKNZF5TVK1F2 takes $249.99 (10%), $2,249.99 after code | table row "OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit", Best tested code / Price after code | 10% of $2,499.98 = $250.00 holds as arithmetic; every OSCAL power station is sold out, so the code cannot be put through a cart | could not verify |
| 799 | OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit: buy link /go/oscal-powermax-6000-3x-pm400-se-solar-kit | table row "OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit", Buy link | 302 → awin → store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=680365917800 (product page); matches offers.json merchant_url; "US Standard / PowerMax 6000 + 3PCS PM400 SE Solar Panel 400W" | correct |
| 800 | OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit: name link /oscal-powermax-6000-3x-pm400-se-solar-kit | table row "OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit", Product | 200, Dealectric page "OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit (3,600 Wh," | correct |
| 801 | OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit: store price $2,269.98 | table row "OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit", Store price | $2,269.98 ("US Standard / PowerMax 6000 + 2PCS PM400 SE Solar Panel 400W"), 18:57 | correct |
| 802 | OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit: sold out; last listed price | table row "OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit", Store price cell | Sold out on the store page; variant not available | correct |
| 803 | OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit: RKNZF5TVK1F2 takes $226.99 (10%), $2,042.99 after code | table row "OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit", Best tested code / Price after code | 10% of $2,269.98 = $227.00 holds as arithmetic; every OSCAL power station is sold out, so the code cannot be put through a cart | could not verify |
| 804 | OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit: buy link /go/oscal-powermax-6000-2x-pm400-se-solar-kit | table row "OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit", Buy link | 302 → awin → store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=680365917472 (product page); matches offers.json merchant_url; "US Standard / PowerMax 6000 + 2PCS PM400 SE Solar Panel 400W" | correct |
| 805 | OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit: name link /oscal-powermax-6000-2x-pm400-se-solar-kit | table row "OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit", Product | 200, Dealectric page "OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit (3,600 Wh," | correct |
| 806 | OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit: store price $1,969.98 | table row "OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit", Store price | $1,969.98 ("US Standard / PowerMax 6000 + PM400 SE Solar Panel 400W"), 18:57 | correct |
| 807 | OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit: sold out; last listed price | table row "OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit", Store price cell | Sold out on the store page; variant not available | correct |
| 808 | OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit: RKNZF5TVK1F2 takes $196.99 (10%), $1,772.99 after code | table row "OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit", Best tested code / Price after code | 10% of $1,969.98 = $197.00 holds as arithmetic; every OSCAL power station is sold out, so the code cannot be put through a cart | could not verify |
| 809 | OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit: buy link /go/oscal-powermax-6000-pm400-se-solar-kit | table row "OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit", Buy link | 302 → awin → store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=680365917145 (product page); matches offers.json merchant_url; "US Standard / PowerMax 6000 + PM400 SE Solar Panel 400W" | correct |
| 810 | OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit: name link /oscal-powermax-6000-pm400-se-solar-kit | table row "OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit", Product | 200, Dealectric page "OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit (3,600 Wh, 6," | correct |
| 811 | OSCAL PowerMax 6000 Portable Power Station: store price $1,659.99 | table row "OSCAL PowerMax 6000 Portable Power Station", Store price | $1,659.99 ("US Standard / PowerMax 6000 Portable Power Station"), 18:57 | correct |
| 812 | OSCAL PowerMax 6000 Portable Power Station: sold out; last listed price | table row "OSCAL PowerMax 6000 Portable Power Station", Store price cell | Sold out on the store page; variant not available | correct |
| 813 | OSCAL PowerMax 6000 Portable Power Station: RKNZF5TVK1F2 takes $165.99 (10%), $1,494.00 after code | table row "OSCAL PowerMax 6000 Portable Power Station", Best tested code / Price after code | 10% of $1,659.99 = $166.00 holds as arithmetic; every OSCAL power station is sold out, so the code cannot be put through a cart | could not verify |
| 814 | OSCAL PowerMax 6000 Portable Power Station: buy link /go/oscal-powermax-6000-3600wh-240v | table row "OSCAL PowerMax 6000 Portable Power Station", Buy link | 302 → awin → store.oscal.hk/products/oscal-powermax-6000-price (product page); matches offers.json merchant_url; "US Standard / PowerMax 6000 Portable Power Station" | correct |
| 815 | OSCAL PowerMax 6000 Portable Power Station: name link /oscal-powermax-6000-3600wh-240v | table row "OSCAL PowerMax 6000 Portable Power Station", Product | 200, Dealectric page "OSCAL PowerMax 6000 Portable Power Station, 3,600 Wh, 6,000 W, 120/240" | correct |
| 816 | OSCAL PowerMax 1800 SE Portable Power Station: store price $439.98 | table row "OSCAL PowerMax 1800 SE Portable Power Station", Store price | $439.98 ("US Standard / PowerMax 1800 SE Portable Power Station"), 18:57 | correct |
| 817 | OSCAL PowerMax 1800 SE Portable Power Station: sold out; last listed price | table row "OSCAL PowerMax 1800 SE Portable Power Station", Store price cell | Sold out on the store page; variant not available | correct |
| 818 | OSCAL PowerMax 1800 SE Portable Power Station: RKNZF5TVK1F2 takes $43.99 (10%), $395.99 after code | table row "OSCAL PowerMax 1800 SE Portable Power Station", Best tested code / Price after code | 10% of $439.98 = $44.00 holds as arithmetic; every OSCAL power station is sold out, so the code cannot be put through a cart | could not verify |
| 819 | OSCAL PowerMax 1800 SE Portable Power Station: buy link /go/oscal-powermax-1800-se-1024wh | table row "OSCAL PowerMax 1800 SE Portable Power Station", Buy link | 302 → awin → store.oscal.hk/products/oscal-powermax-1800-se (product page); matches offers.json merchant_url; "US Standard / PowerMax 1800 SE Portable Power Station" | correct |
| 820 | OSCAL PowerMax 1800 SE Portable Power Station: name link /oscal-powermax-1800-se-1024wh | table row "OSCAL PowerMax 1800 SE Portable Power Station", Product | 200, Dealectric page "OSCAL PowerMax 1800 SE Portable Power Station, 1,024 Wh, 1,800 W, 100 " | correct |
| 821 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit: store price $4,895.00 | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit", Store price | $4,895.00 ("Apex 300 + B300K + Charger 2 + DC Hub + 2 × 350W"), 18:46–18:52 | correct |
| 822 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit", Store price cell | "The Apex 300 is expected to ship in late January."; not available (Out of Stock) | correct |
| 823 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit: DEALECTRIC takes $244.75 (5%), $4,650.25 after code | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit", Best tested code / Price after code | 5% of $4,895.00 = $244.75; $4,895.00 − $244.75 = $4,650.25; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 824 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit: buy link /go/bluetti-apex-300-b300k-charger-2-dc-hub-2x350w-solar-kit | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k-charger-2-hub-d1-2-350w (product page); matches offers.json merchant_url; "Apex 300 + B300K + Charger 2 + DC Hub + 2 × 350W" | correct |
| 825 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit: name link /bluetti-apex-300-b300k-charger-2-dc-hub-2x350w-solar-kit | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub + 2× 350 W Kit" | correct |
| 826 | BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle: store price $4,498.00 | table row "BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle", Store price | $4,498.00 ("Apex 300 + 2*B300K + SolarX 4K"), 18:46–18:52 | correct |
| 827 | BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 828 | BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle: DEALECTRIC takes $224.90 (5%), $4,273.10 after code | table row "BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle", Best tested code / Price after code | 5% of $4,498.00 = $224.90; $4,498.00 − $224.90 = $4,273.10; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 829 | BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle: buy link /go/bluetti-apex-300-2-b300k-solarx-4k | table row "BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-2-b300k-solarx-4k (product page); matches offers.json merchant_url; "Apex 300 + 2*B300K + SolarX 4K" | correct |
| 830 | BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle: name link /bluetti-apex-300-2-b300k-solarx-4k | table row "BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× B300K + SolarX 4K Bundle (8,294.4 Wh, 3,840 W)" | correct |
| 831 | BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit: store price $3,998.00 | table row "BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit", Store price | $3,998.00 ("Apex 300+B300K+2*350W"), 18:46–18:52 | correct |
| 832 | BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 833 | BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit: DEALECTRIC takes $199.90 (5%), $3,798.10 after code | table row "BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $3,998.00 = $199.90; $3,998.00 − $199.90 = $3,798.10; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 834 | BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit: buy link /go/bluetti-apex-300-b300k-2x350w-solar-kit | table row "BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k-2-200w (product page); matches offers.json merchant_url; "Apex 300+B300K+2*350W" | correct |
| 835 | BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit: name link /bluetti-apex-300-b300k-2x350w-solar-kit | table row "BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + 2× 350 W Solar Panel Kit (5,529.6 Wh, 3,840" | correct |
| 836 | BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit: store price $3,598.00 | table row "BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit", Store price | $3,598.00 ("Apex 300 + B300K + 500W"), 18:46–18:52 | correct |
| 837 | BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 838 | BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit: DEALECTRIC takes $179.90 (5%), $3,418.10 after code | table row "BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit", Best tested code / Price after code | 5% of $3,598.00 = $179.90; $3,598.00 − $179.90 = $3,418.10; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 839 | BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit: buy link /go/bluetti-apex-300-b300k-500w-solar-kit | table row "BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k-500w (product page); matches offers.json merchant_url; "Apex 300 + B300K + 500W" | correct |
| 840 | BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit: name link /bluetti-apex-300-b300k-500w-solar-kit | table row "BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + 500 W Solar Panel Kit (5,529.6 Wh, 3,840 W)" | correct |
| 841 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle: store price $3,398.00 | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle", Store price | $3,398.00 ("Apex 300 + B300K + Charger 2 + DC Hub"), 18:46–18:52 | correct |
| 842 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle", Store price cell | "The Apex 300 is expected to ship in late January."; not available (Out of Stock) | correct |
| 843 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle: DEALECTRIC takes $169.90 (5%), $3,228.10 after code | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle", Best tested code / Price after code | 5% of $3,398.00 = $169.90; $3,398.00 − $169.90 = $3,228.10; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 844 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle: buy link /go/bluetti-apex-300-b300k-charger-2-dc-hub | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle", Buy link | 302 → awin → www.bluettipower.com/products/charger-2-apex-300-b300k2-dc-hub (product page); matches offers.json merchant_url; "Apex 300 + B300K + Charger 2 + DC Hub" | correct |
| 845 | BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle: name link /bluetti-apex-300-b300k-charger-2-dc-hub | table row "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + Charger 2 + DC Hub Bundle (5,529.6 Wh, 3,84" | correct |
| 846 | BLUETTI Apex 300 + B300K + 50A Cable Bundle: store price $2,928.00 | table row "BLUETTI Apex 300 + B300K + 50A Cable Bundle", Store price | $2,928.00 ("Apex 300 + B300K + 50A AC charging cable"), 18:46–18:52 | correct |
| 847 | BLUETTI Apex 300 + B300K + 50A Cable Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + 50A Cable Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 848 | BLUETTI Apex 300 + B300K + 50A Cable Bundle: DEALECTRIC takes $146.40 (5%), $2,781.60 after code | table row "BLUETTI Apex 300 + B300K + 50A Cable Bundle", Best tested code / Price after code | 5% of $2,928.00 = $146.40; $2,928.00 − $146.40 = $2,781.60; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 849 | BLUETTI Apex 300 + B300K + 50A Cable Bundle: buy link /go/bluetti-apex-300-b300k-50a-cable | table row "BLUETTI Apex 300 + B300K + 50A Cable Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k-50a-ac-charging-cable (product page); matches offers.json merchant_url; "Apex 300 + B300K + 50A AC charging cable" | correct |
| 850 | BLUETTI Apex 300 + B300K + 50A Cable Bundle: name link /bluetti-apex-300-b300k-50a-cable | table row "BLUETTI Apex 300 + B300K + 50A Cable Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + 50A Cable Bundle (5,529.6 Wh, 3,840 W)" | correct |
| 851 | BLUETTI Apex 300 + 500 W Solar Panel Kit: store price $2,499.00 | table row "BLUETTI Apex 300 + 500 W Solar Panel Kit", Store price | $2,499.00 ("Apex 300 + 500W"), 18:46–18:52 | correct |
| 852 | BLUETTI Apex 300 + 500 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + 500 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 853 | BLUETTI Apex 300 + 500 W Solar Panel Kit: DEALECTRIC takes $124.95 (5%), $2,374.05 after code | table row "BLUETTI Apex 300 + 500 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,499.00 = $124.95; $2,499.00 − $124.95 = $2,374.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 854 | BLUETTI Apex 300 + 500 W Solar Panel Kit: buy link /go/bluetti-apex-300-500w-solar-kit | table row "BLUETTI Apex 300 + 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-500w (product page); matches offers.json merchant_url; "Apex 300 + 500W" | correct |
| 855 | BLUETTI Apex 300 + 500 W Solar Panel Kit: name link /bluetti-apex-300-500w-solar-kit | table row "BLUETTI Apex 300 + 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + 500 W Solar Panel Kit (2,764.8 Wh, 3,840 W)" | correct |
| 856 | BLUETTI Apex 300 + 2× 200 W Solar Panel Kit: store price $2,399.00 | table row "BLUETTI Apex 300 + 2× 200 W Solar Panel Kit", Store price | $2,399.00 ("Apex 300+2*200W"), 18:46–18:52 | correct |
| 857 | BLUETTI Apex 300 + 2× 200 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + 2× 200 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 858 | BLUETTI Apex 300 + 2× 200 W Solar Panel Kit: DEALECTRIC takes $119.95 (5%), $2,279.05 after code | table row "BLUETTI Apex 300 + 2× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,399.00 = $119.95; $2,399.00 − $119.95 = $2,279.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 859 | BLUETTI Apex 300 + 2× 200 W Solar Panel Kit: buy link /go/bluetti-apex-300-2x200w-solar-kit | table row "BLUETTI Apex 300 + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-2-200w (product page); matches offers.json merchant_url; "Apex 300+2*200W" | correct |
| 860 | BLUETTI Apex 300 + 2× 200 W Solar Panel Kit: name link /bluetti-apex-300-2x200w-solar-kit | table row "BLUETTI Apex 300 + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× 200 W Solar Panel Kit (2,764.8 Wh, 3,840 W, 400 " | correct |
| 861 | BLUETTI Apex 300 + 350 W Solar Panel Kit: store price $2,348.00 | table row "BLUETTI Apex 300 + 350 W Solar Panel Kit", Store price | $2,348.00 ("Apex 300+350W"), 18:46–18:52 | correct |
| 862 | BLUETTI Apex 300 + 350 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + 350 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 863 | BLUETTI Apex 300 + 350 W Solar Panel Kit: DEALECTRIC takes $117.40 (5%), $2,230.60 after code | table row "BLUETTI Apex 300 + 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,348.00 = $117.40; $2,348.00 − $117.40 = $2,230.60; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 864 | BLUETTI Apex 300 + 350 W Solar Panel Kit: buy link /go/bluetti-apex-300-350w-solar-kit | table row "BLUETTI Apex 300 + 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-350w (product page); matches offers.json merchant_url; "Apex 300+350W" | correct |
| 865 | BLUETTI Apex 300 + 350 W Solar Panel Kit: name link /bluetti-apex-300-350w-solar-kit | table row "BLUETTI Apex 300 + 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + 350 W Solar Panel Kit (2,764.8 Wh, 3,840 W)" | correct |
| 866 | BLUETTI Apex 300 + SolarX 4K Bundle: store price $2,299.00 | table row "BLUETTI Apex 300 + SolarX 4K Bundle", Store price | $2,299.00 ("Apex 300+SolarX 4K"), 18:46–18:52 | correct |
| 867 | BLUETTI Apex 300 + SolarX 4K Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + SolarX 4K Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 868 | BLUETTI Apex 300 + SolarX 4K Bundle: DEALECTRIC takes $114.95 (5%), $2,184.05 after code | table row "BLUETTI Apex 300 + SolarX 4K Bundle", Best tested code / Price after code | 5% of $2,299.00 = $114.95; $2,299.00 − $114.95 = $2,184.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 869 | BLUETTI Apex 300 + SolarX 4K Bundle: buy link /go/bluetti-apex-300-solarx-4k | table row "BLUETTI Apex 300 + SolarX 4K Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-solarx-4k (product page); matches offers.json merchant_url; "Apex 300+SolarX 4K" | correct |
| 870 | BLUETTI Apex 300 + SolarX 4K Bundle: name link /bluetti-apex-300-solarx-4k | table row "BLUETTI Apex 300 + SolarX 4K Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + SolarX 4K Bundle (2,764.8 Wh, 3,840 W)" | correct |
| 871 | BLUETTI Apex 300 + Charger 2 + DC Hub Bundle: store price $2,299.00 | table row "BLUETTI Apex 300 + Charger 2 + DC Hub Bundle", Store price | $2,299.00 ("Apex 300 + Charger 2 + DC Hub"), 18:46–18:52 | correct |
| 872 | BLUETTI Apex 300 + Charger 2 + DC Hub Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + Charger 2 + DC Hub Bundle", Store price cell | "The Apex 300 is expected to ship in late January."; not available (Out of Stock) | correct |
| 873 | BLUETTI Apex 300 + Charger 2 + DC Hub Bundle: DEALECTRIC takes $114.95 (5%), $2,184.05 after code | table row "BLUETTI Apex 300 + Charger 2 + DC Hub Bundle", Best tested code / Price after code | 5% of $2,299.00 = $114.95; $2,299.00 − $114.95 = $2,184.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 874 | BLUETTI Apex 300 + Charger 2 + DC Hub Bundle: buy link /go/bluetti-apex-300-charger-2-dc-hub | table row "BLUETTI Apex 300 + Charger 2 + DC Hub Bundle", Buy link | 302 → awin → www.bluettipower.com/products/charger-2-apex-300-dc-hub (product page); matches offers.json merchant_url; "Apex 300 + Charger 2 + DC Hub" | correct |
| 875 | BLUETTI Apex 300 + Charger 2 + DC Hub Bundle: name link /bluetti-apex-300-charger-2-dc-hub | table row "BLUETTI Apex 300 + Charger 2 + DC Hub Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + Charger 2 + DC Hub Bundle (2,764.8 Wh, 3,840 W)" | correct |
| 876 | BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle: store price $2,148.00 | table row "BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle", Store price | $2,148.00 ("Apex 300+Charger 1+Hub D1"), 18:46–18:52 | correct |
| 877 | BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 878 | BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle: DEALECTRIC takes $107.40 (5%), $2,040.60 after code | table row "BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle", Best tested code / Price after code | 5% of $2,148.00 = $107.40; $2,148.00 − $107.40 = $2,040.60; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 879 | BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle: buy link /go/bluetti-apex-300-charger-1-hub-d1 | table row "BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-charger-1-hub-d1 (product page); matches offers.json merchant_url; "Apex 300+Charger 1+Hub D1" | correct |
| 880 | BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle: name link /bluetti-apex-300-charger-1-hub-d1 | table row "BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + Charger 1 + Hub D1 Bundle (2,764.8 Wh, 3,840 W)" | correct |
| 881 | BLUETTI Apex 300 + Hub D1 Bundle: store price $1,899.00 | table row "BLUETTI Apex 300 + Hub D1 Bundle", Store price | $1,899.00 ("Apex 300+Hub D1"), 18:46–18:52 | correct |
| 882 | BLUETTI Apex 300 + Hub D1 Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + Hub D1 Bundle", Store price cell | "The Apex 300 is expected to ship in late January."; not available (Out of Stock) | correct |
| 883 | BLUETTI Apex 300 + Hub D1 Bundle: DEALECTRIC takes $94.95 (5%), $1,804.05 after code | table row "BLUETTI Apex 300 + Hub D1 Bundle", Best tested code / Price after code | 5% of $1,899.00 = $94.95; $1,899.00 − $94.95 = $1,804.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 884 | BLUETTI Apex 300 + Hub D1 Bundle: buy link /go/bluetti-apex-300-hub-d1 | table row "BLUETTI Apex 300 + Hub D1 Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-rv-power-solution (product page); matches offers.json merchant_url; "Apex 300+Hub D1" | correct |
| 885 | BLUETTI Apex 300 + Hub D1 Bundle: name link /bluetti-apex-300-hub-d1 | table row "BLUETTI Apex 300 + Hub D1 Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + Hub D1 Bundle (2,764.8 Wh, 3,840 W)" | correct |
| 886 | BLUETTI Apex 300 Home Battery Backup: store price $1,699.00 | table row "BLUETTI Apex 300 Home Battery Backup", Store price | $1,699.00 ("Apex 300"), 18:46–18:52 | correct |
| 887 | BLUETTI Apex 300 Home Battery Backup: sold out; last listed price | table row "BLUETTI Apex 300 Home Battery Backup", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 888 | BLUETTI Apex 300 Home Battery Backup: DEALECTRIC takes $84.95 (5%), $1,614.05 after code | table row "BLUETTI Apex 300 Home Battery Backup", Best tested code / Price after code | 5% of $1,699.00 = $84.95; $1,699.00 − $84.95 = $1,614.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 889 | BLUETTI Apex 300 Home Battery Backup: buy link /go/bluetti-apex-300 | table row "BLUETTI Apex 300 Home Battery Backup", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-home-battery-backup (product page); matches offers.json merchant_url; "Apex 300" | correct |
| 890 | BLUETTI Apex 300 Home Battery Backup: name link /bluetti-apex-300 | table row "BLUETTI Apex 300 Home Battery Backup", Product | 200, Dealectric page "BLUETTI Apex 300 Home Battery Backup (2,764.8 Wh, 3,840 W, 120/240 V)" | correct |
| 891 | BLUETTI PV100 FX 100 W Flexible Solar Panel: store price $987.00 | table row "BLUETTI PV100 FX 100 W Flexible Solar Panel", Store price | $987.00 ("PV100 FX Flexible Solar Panel \| 600W (Set of 6)"), 18:46–18:52 | correct |
| 892 | BLUETTI PV100 FX 100 W Flexible Solar Panel: sold out; last listed price | table row "BLUETTI PV100 FX 100 W Flexible Solar Panel", Store price cell | no ship notice; not available (Out of Stock) | correct |
| 893 | BLUETTI PV100 FX 100 W Flexible Solar Panel: DEALECTRIC takes $49.35 (5%), $937.65 after code | table row "BLUETTI PV100 FX 100 W Flexible Solar Panel", Best tested code / Price after code | 5% of $987.00 = $49.35; $987.00 − $49.35 = $937.65; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 894 | BLUETTI PV100 FX 100 W Flexible Solar Panel: buy link /go/bluetti-pv100-fx-flexible-solar-panel-6-pack | table row "BLUETTI PV100 FX 100 W Flexible Solar Panel", Buy link | 302 → awin → www.bluettipower.com/products/pv100fx-flexible-solar-panel?variant=47607050436827 (product page); matches offers.json merchant_url; "PV100 FX Flexible Solar Panel \| 600W (Set of 6)" | correct |
| 895 | BLUETTI PV100 FX 100 W Flexible Solar Panel: name link /bluetti-pv100-fx-flexible-solar-panel-6-pack | table row "BLUETTI PV100 FX 100 W Flexible Solar Panel", Product | 200, Dealectric page "BLUETTI PV100 FX 100 W Flexible Solar Panel, Set of 6 (600 W)" | correct |
| 896 | BLUETTI AC200L Portable Power Station: store price $899.00 | table row "BLUETTI AC200L Portable Power Station", Store price | $899.00 ("AC200L"), 18:46–18:52 | correct |
| 897 | BLUETTI AC200L Portable Power Station: sold out; last listed price | table row "BLUETTI AC200L Portable Power Station", Store price cell | bluettipower.com labels the AC200L "Discontinued" under its $899.00 option (rendered 19:16); variant data: not available | wrong |
| 898 | BLUETTI AC200L Portable Power Station: DEALECTRIC takes $44.95 (5%), $854.05 after code | table row "BLUETTI AC200L Portable Power Station", Best tested code / Price after code | 5% of $899.00 = $44.95; $899.00 − $44.95 = $854.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 899 | BLUETTI AC200L Portable Power Station: buy link /go/bluetti-ac200l | table row "BLUETTI AC200L Portable Power Station", Buy link | 302 → awin → www.bluettipower.com/products/ac200l-portable-power-station (product page); matches offers.json merchant_url; "AC200L" | correct |
| 900 | BLUETTI AC200L Portable Power Station: name link /bluetti-ac200l | table row "BLUETTI AC200L Portable Power Station", Product | 200, Dealectric page "BLUETTI AC200L Portable Power Station" | correct |
| 901 | BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle: store price $6,099.00 | table row "BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle", Store price | $6,099.00 ("2*Apex 300+2*B300K+Hub A1"), 18:46–18:52 | correct |
| 902 | BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle: sold out; last listed price | table row "BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 903 | BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle: DEALECTRIC takes $304.95 (5%), $5,794.05 after code | table row "BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle", Best tested code / Price after code | 5% of $6,099.00 = $304.95; $6,099.00 − $304.95 = $5,794.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 904 | BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle: buy link /go/bluetti-2-apex-300-2-b300k-hub-a1 | table row "BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle", Buy link | 302 → awin → www.bluettipower.com/products/2-apex-300-2-b300k-hub-a1 (product page); matches offers.json merchant_url; "2*Apex 300+2*B300K+Hub A1" | correct |
| 905 | BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle: name link /bluetti-2-apex-300-2-b300k-hub-a1 | table row "BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle", Product | 200, Dealectric page "BLUETTI 2× Apex 300 + 2× B300K + Hub A1 Bundle (11,059.2 Wh, 7,680 W)" | correct |
| 906 | BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle: store price $5,899.00 | table row "BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle", Store price | $5,899.00 ("Apex 300+2*B500K+SolarX 4K"), 18:46–18:52 | correct |
| 907 | BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 908 | BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle: DEALECTRIC takes $294.95 (5%), $5,604.05 after code | table row "BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle", Best tested code / Price after code | 5% of $5,899.00 = $294.95; $5,899.00 − $294.95 = $5,604.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 909 | BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle: buy link /go/bluetti-apex-300-2-b500k-solarx-4k | table row "BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle", Buy link | 302 → awin → www.bluettipower.com/products/b500k2-2-apex-300-solarx-4k (product page); matches offers.json merchant_url; "Apex 300+2*B500K+SolarX 4K" | correct |
| 910 | BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle: name link /bluetti-apex-300-2-b500k-solarx-4k | table row "BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× B500K + SolarX 4K Bundle (13,004.8 Wh, 3,840 W)" | correct |
| 911 | BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit: store price $5,724.00 | table row "BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit", Store price | $5,724.00 ("Apex 300 + B500K + Charger 2 + DC Hub + 2 × 350W + 50A Cable"), 18:46–18:52 | correct |
| 912 | BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit: sold out; last listed price | table row "BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit", Store price cell | "The Apex 300 is expected to ship in late January."; not available (Out of Stock) | correct |
| 913 | BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit: DEALECTRIC takes $286.20 (5%), $5,437.80 after code | table row "BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit", Best tested code / Price after code | 5% of $5,724.00 = $286.20; $5,724.00 − $286.20 = $5,437.80; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 914 | BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit: buy link /go/bluetti-apex-300-b500k-charger-2-dc-hub-2x350w-50a-kit | table row "BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b500k-charger-2-hub-d1-2-350w-50a-cable (product page); matches offers.json merchant_url; "Apex 300 + B500K + Charger 2 + DC Hub + 2 × 350W + 50A Cable" | correct |
| 915 | BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit: name link /bluetti-apex-300-b500k-charger-2-dc-hub-2x350w-50a-kit | table row "BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + B500K + Charger 2 + DC Hub + 2× 350 W + 50A Cable K" | correct |
| 916 | BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels: store price $5,499.00 | table row "BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels", Store price | $5,499.00 ("Apex 300 + 2*B300K + 2*500W"), 18:46–18:52 | correct |
| 917 | BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels: sold out; last listed price | table row "BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 918 | BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels: DEALECTRIC takes $274.95 (5%), $5,224.05 after code | table row "BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels", Best tested code / Price after code | 5% of $5,499.00 = $274.95; $5,499.00 − $274.95 = $5,224.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 919 | BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels: buy link /go/bluetti-apex-300-2-b300k-2-500w | table row "BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-2-b300k-2-500w (product page); matches offers.json merchant_url; "Apex 300 + 2*B300K + 2*500W" | correct |
| 920 | BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels: name link /bluetti-apex-300-2-b300k-2-500w | table row "BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× B300K + 2× 500 W Solar Panels, 8,294.4 Wh, 3,840" | correct |
| 921 | BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle: store price $5,399.00 | table row "BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle", Store price | $5,399.00 ("Apex 300 + 2*B500K"), 18:46–18:52 | correct |
| 922 | BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 923 | BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle: DEALECTRIC takes $269.95 (5%), $5,129.05 after code | table row "BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle", Best tested code / Price after code | 5% of $5,399.00 = $269.95; $5,399.00 − $269.95 = $5,129.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 924 | BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle: buy link /go/bluetti-apex-300-2-b500k | table row "BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle", Buy link | 302 → awin → www.bluettipower.com/products/b500k2-2-apex-300 (product page); matches offers.json merchant_url; "Apex 300 + 2*B500K" | correct |
| 925 | BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle: name link /bluetti-apex-300-2-b500k | table row "BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× B500K Home Battery Backup Bundle (13,004.8 Wh Li" | correct |
| 926 | BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit: store price $4,599.00 | table row "BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit", Store price | $4,599.00 ("Apex 300+2*B300K+2*200W"), 18:46–18:52 | correct |
| 927 | BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 928 | BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit: DEALECTRIC takes $229.95 (5%), $4,369.05 after code | table row "BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $4,599.00 = $229.95; $4,599.00 − $229.95 = $4,369.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 929 | BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit: buy link /go/bluetti-apex-300-2-b300k-2x200w-solar-kit | table row "BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-2-b300k-2-200w (product page); matches offers.json merchant_url; "Apex 300+2*B300K+2*200W" | correct |
| 930 | BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit: name link /bluetti-apex-300-2-b300k-2x200w-solar-kit | table row "BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× B300K + 2× 200 W Solar Panel Kit (8,294.4 Wh, 3," | correct |
| 931 | BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit: store price $4,399.00 | table row "BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit", Store price | $4,399.00 ("Apex 300 + B500K + 500W"), 18:46–18:52 | correct |
| 932 | BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 933 | BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit: DEALECTRIC takes $219.95 (5%), $4,179.05 after code | table row "BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit", Best tested code / Price after code | 5% of $4,399.00 = $219.95; $4,399.00 − $219.95 = $4,179.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 934 | BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit: buy link /go/bluetti-apex-300-b500k-500w-solar-kit | table row "BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b500k-350w (product page); matches offers.json merchant_url; "Apex 300 + B500K + 500W" | correct |
| 935 | BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit: name link /bluetti-apex-300-b500k-500w-solar-kit | table row "BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + B500K + 500 W Solar Panel Kit (7,884.8 Wh, 3,840 W)" | correct |
| 936 | BLUETTI Apex 300 + B500K + Home Backup Kit Bundle: store price $4,099.00 | table row "BLUETTI Apex 300 + B500K + Home Backup Kit Bundle", Store price | $4,099.00 ("Apex 300 + B500K + Home Backup Kit"), 18:46–18:52 | correct |
| 937 | BLUETTI Apex 300 + B500K + Home Backup Kit Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + B500K + Home Backup Kit Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 938 | BLUETTI Apex 300 + B500K + Home Backup Kit Bundle: DEALECTRIC takes $204.95 (5%), $3,894.05 after code | table row "BLUETTI Apex 300 + B500K + Home Backup Kit Bundle", Best tested code / Price after code | 5% of $4,099.00 = $204.95; $4,099.00 − $204.95 = $3,894.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 939 | BLUETTI Apex 300 + B500K + Home Backup Kit Bundle: buy link /go/bluetti-apex-300-b500k-home-backup-kit | table row "BLUETTI Apex 300 + B500K + Home Backup Kit Bundle", Buy link | 302 → awin → www.bluettipower.com/products/b500k2-apex-300-home-integration-kit (product page); matches offers.json merchant_url; "Apex 300 + B500K + Home Backup Kit" | correct |
| 940 | BLUETTI Apex 300 + B500K + Home Backup Kit Bundle: name link /bluetti-apex-300-b500k-home-backup-kit | table row "BLUETTI Apex 300 + B500K + Home Backup Kit Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + B500K + Home Backup Kit Bundle (7,884.8 Wh, 3,840 W" | correct |
| 941 | BLUETTI Apex 300 + B500K + SolarX 4K Bundle: store price $3,999.00 | table row "BLUETTI Apex 300 + B500K + SolarX 4K Bundle", Store price | $3,999.00 ("Apex 300 + B500K + SolarX 4K"), 18:46–18:52 | correct |
| 942 | BLUETTI Apex 300 + B500K + SolarX 4K Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + B500K + SolarX 4K Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 943 | BLUETTI Apex 300 + B500K + SolarX 4K Bundle: DEALECTRIC takes $199.95 (5%), $3,799.05 after code | table row "BLUETTI Apex 300 + B500K + SolarX 4K Bundle", Best tested code / Price after code | 5% of $3,999.00 = $199.95; $3,999.00 − $199.95 = $3,799.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 944 | BLUETTI Apex 300 + B500K + SolarX 4K Bundle: buy link /go/bluetti-apex-300-b500k-solarx-4k | table row "BLUETTI Apex 300 + B500K + SolarX 4K Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b500k-solarx-4k (product page); matches offers.json merchant_url; "Apex 300 + B500K + SolarX 4K" | correct |
| 945 | BLUETTI Apex 300 + B500K + SolarX 4K Bundle: name link /bluetti-apex-300-b500k-solarx-4k | table row "BLUETTI Apex 300 + B500K + SolarX 4K Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + B500K + SolarX 4K Bundle (7,884.8 Wh, 3,840 W)" | correct |
| 946 | BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle: store price $3,899.00 | table row "BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle", Store price | $3,899.00 ("Apex 300+2*B300K"), 18:46–18:52 | correct |
| 947 | BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 948 | BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle: DEALECTRIC takes $194.95 (5%), $3,704.05 after code | table row "BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle", Best tested code / Price after code | 5% of $3,899.00 = $194.95; $3,899.00 − $194.95 = $3,704.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 949 | BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle: buy link /go/bluetti-apex-300-2-b300k | table row "BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-2-b300k (product page); matches offers.json merchant_url; "Apex 300+2*B300K" | correct |
| 950 | BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle: name link /bluetti-apex-300-2-b300k | table row "BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× B300K Home Battery Backup Bundle (8,294.4 Wh LiF" | correct |
| 951 | BLUETTI Apex 300 + B500K Bundle: store price $3,699.00 | table row "BLUETTI Apex 300 + B500K Bundle", Store price | $3,699.00 ("Apex 300+B500K"), 18:46–18:52 | correct |
| 952 | BLUETTI Apex 300 + B500K Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + B500K Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 953 | BLUETTI Apex 300 + B500K Bundle: DEALECTRIC takes $184.95 (5%), $3,514.05 after code | table row "BLUETTI Apex 300 + B500K Bundle", Best tested code / Price after code | 5% of $3,699.00 = $184.95; $3,699.00 − $184.95 = $3,514.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 954 | BLUETTI Apex 300 + B500K Bundle: buy link /go/bluetti-apex-300-b500k | table row "BLUETTI Apex 300 + B500K Bundle", Buy link | 302 → awin → www.bluettipower.com/products/b500k2-apex-300 (product page); matches offers.json merchant_url; "Apex 300+B500K" | correct |
| 955 | BLUETTI Apex 300 + B500K Bundle: name link /bluetti-apex-300-b500k | table row "BLUETTI Apex 300 + B500K Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + B500K Bundle (7,884.8 Wh, 3,840 W)" | correct |
| 956 | BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit: store price $3,499.00 | table row "BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit", Store price | $3,499.00 ("Apex 300+B300K+2*200W"), 18:46–18:52 | correct |
| 957 | BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 958 | BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit: DEALECTRIC takes $174.95 (5%), $3,324.05 after code | table row "BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $3,499.00 = $174.95; $3,499.00 − $174.95 = $3,324.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 959 | BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit: buy link /go/bluetti-apex-300-b300k-2x200w-solar-kit | table row "BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k-2-200w-1 (product page); matches offers.json merchant_url; "Apex 300+B300K+2*200W" | correct |
| 960 | BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit: name link /bluetti-apex-300-b300k-2x200w-solar-kit | table row "BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + 2× 200 W Solar Panel Kit (5,529.6 Wh, 3,840" | correct |
| 961 | BLUETTI Apex 300 + B300K + Home Backup Kit: store price $3,399.00 | table row "BLUETTI Apex 300 + B300K + Home Backup Kit", Store price | $3,399.00 ("Apex 300 + B300K + Home Backup Kit（Single Apex 300）"), 18:46–18:52 | correct |
| 962 | BLUETTI Apex 300 + B300K + Home Backup Kit: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + Home Backup Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 963 | BLUETTI Apex 300 + B300K + Home Backup Kit: DEALECTRIC takes $169.95 (5%), $3,229.05 after code | table row "BLUETTI Apex 300 + B300K + Home Backup Kit", Best tested code / Price after code | 5% of $3,399.00 = $169.95; $3,399.00 − $169.95 = $3,229.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 964 | BLUETTI Apex 300 + B300K + Home Backup Kit: buy link /go/bluetti-apex-300-b300k-home-backup-kit-single | table row "BLUETTI Apex 300 + B300K + Home Backup Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k-home-backup-kit-single-apex-300 (product page); matches offers.json merchant_url; "Apex 300 + B300K + Home Backup Kit（Single Apex 300）" | correct |
| 965 | BLUETTI Apex 300 + B300K + Home Backup Kit: name link /bluetti-apex-300-b300k-home-backup-kit-single | table row "BLUETTI Apex 300 + B300K + Home Backup Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + Home Backup Kit (Single Apex 300), 5,529.6 " | correct |
| 966 | BLUETTI Apex 300 + B300K + SolarX 4K Bundle: store price $3,299.00 | table row "BLUETTI Apex 300 + B300K + SolarX 4K Bundle", Store price | $3,299.00 ("Apex 300+B300K+SolarX 4K"), 18:46–18:52 | correct |
| 967 | BLUETTI Apex 300 + B300K + SolarX 4K Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + SolarX 4K Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 968 | BLUETTI Apex 300 + B300K + SolarX 4K Bundle: DEALECTRIC takes $164.95 (5%), $3,134.05 after code | table row "BLUETTI Apex 300 + B300K + SolarX 4K Bundle", Best tested code / Price after code | 5% of $3,299.00 = $164.95; $3,299.00 − $164.95 = $3,134.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 969 | BLUETTI Apex 300 + B300K + SolarX 4K Bundle: buy link /go/bluetti-apex-300-b300k-solarx-4k | table row "BLUETTI Apex 300 + B300K + SolarX 4K Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k-solarx-4k (product page); matches offers.json merchant_url; "Apex 300+B300K+SolarX 4K" | correct |
| 970 | BLUETTI Apex 300 + B300K + SolarX 4K Bundle: name link /bluetti-apex-300-b300k-solarx-4k | table row "BLUETTI Apex 300 + B300K + SolarX 4K Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + SolarX 4K Bundle (5,529.6 Wh, 3,840 W, up t" | correct |
| 971 | BLUETTI Apex 300 + 2× 500 W Solar Panel Kit: store price $3,299.00 | table row "BLUETTI Apex 300 + 2× 500 W Solar Panel Kit", Store price | $3,299.00 ("Apex 300 + 2 × 500W"), 18:46–18:52 | correct |
| 972 | BLUETTI Apex 300 + 2× 500 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + 2× 500 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 973 | BLUETTI Apex 300 + 2× 500 W Solar Panel Kit: DEALECTRIC takes $164.95 (5%), $3,134.05 after code | table row "BLUETTI Apex 300 + 2× 500 W Solar Panel Kit", Best tested code / Price after code | 5% of $3,299.00 = $164.95; $3,299.00 − $164.95 = $3,134.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 974 | BLUETTI Apex 300 + 2× 500 W Solar Panel Kit: buy link /go/bluetti-apex-300-2x500w-solar-kit | table row "BLUETTI Apex 300 + 2× 500 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-2-500w (product page); matches offers.json merchant_url; "Apex 300 + 2 × 500W" | correct |
| 975 | BLUETTI Apex 300 + 2× 500 W Solar Panel Kit: name link /bluetti-apex-300-2x500w-solar-kit | table row "BLUETTI Apex 300 + 2× 500 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× 500 W Solar Panel Kit (2,764.8 Wh, 3,840 W, 1,00" | correct |
| 976 | BLUETTI Apex 300 + B300K + Hub D1 Bundle: store price $2,999.00 | table row "BLUETTI Apex 300 + B300K + Hub D1 Bundle", Store price | $2,999.00 ("Apex 300+B300K+Hub D1"), 18:46–18:52 | correct |
| 977 | BLUETTI Apex 300 + B300K + Hub D1 Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + B300K + Hub D1 Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 978 | BLUETTI Apex 300 + B300K + Hub D1 Bundle: DEALECTRIC takes $149.95 (5%), $2,849.05 after code | table row "BLUETTI Apex 300 + B300K + Hub D1 Bundle", Best tested code / Price after code | 5% of $2,999.00 = $149.95; $2,999.00 − $149.95 = $2,849.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 979 | BLUETTI Apex 300 + B300K + Hub D1 Bundle: buy link /go/bluetti-apex-300-b300k-hub-d1 | table row "BLUETTI Apex 300 + B300K + Hub D1 Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k-hub-d1 (product page); matches offers.json merchant_url; "Apex 300+B300K+Hub D1" | correct |
| 980 | BLUETTI Apex 300 + B300K + Hub D1 Bundle: name link /bluetti-apex-300-b300k-hub-d1 | table row "BLUETTI Apex 300 + B300K + Hub D1 Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K + Hub D1 Bundle (5,529.6 Wh, 3,840 W)" | correct |
| 981 | BLUETTI Apex 300 + 3× 200 W Solar Panel Kit: store price $2,899.00 | table row "BLUETTI Apex 300 + 3× 200 W Solar Panel Kit", Store price | $2,899.00 ("Apex 300+3*200W"), 18:46–18:52 | correct |
| 982 | BLUETTI Apex 300 + 3× 200 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + 3× 200 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 983 | BLUETTI Apex 300 + 3× 200 W Solar Panel Kit: DEALECTRIC takes $144.95 (5%), $2,754.05 after code | table row "BLUETTI Apex 300 + 3× 200 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,899.00 = $144.95; $2,899.00 − $144.95 = $2,754.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 984 | BLUETTI Apex 300 + 3× 200 W Solar Panel Kit: buy link /go/bluetti-apex-300-3x200w-solar-kit | table row "BLUETTI Apex 300 + 3× 200 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-3-200w (product page); matches offers.json merchant_url; "Apex 300+3*200W" | correct |
| 985 | BLUETTI Apex 300 + 3× 200 W Solar Panel Kit: name link /bluetti-apex-300-3x200w-solar-kit | table row "BLUETTI Apex 300 + 3× 200 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + 3× 200 W Solar Panel Kit (2,764.8 Wh, 3,840 W, 600 " | correct |
| 986 | BLUETTI Apex 300 + 2× 350 W Solar Panel Kit: store price $2,899.00 | table row "BLUETTI Apex 300 + 2× 350 W Solar Panel Kit", Store price | $2,899.00 ("Apex 300+2*350W"), 18:46–18:52 | correct |
| 987 | BLUETTI Apex 300 + 2× 350 W Solar Panel Kit: sold out; last listed price | table row "BLUETTI Apex 300 + 2× 350 W Solar Panel Kit", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 988 | BLUETTI Apex 300 + 2× 350 W Solar Panel Kit: DEALECTRIC takes $144.95 (5%), $2,754.05 after code | table row "BLUETTI Apex 300 + 2× 350 W Solar Panel Kit", Best tested code / Price after code | 5% of $2,899.00 = $144.95; $2,899.00 − $144.95 = $2,754.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 989 | BLUETTI Apex 300 + 2× 350 W Solar Panel Kit: buy link /go/bluetti-apex-300-2x350w-solar-kit | table row "BLUETTI Apex 300 + 2× 350 W Solar Panel Kit", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-2-350w (product page); matches offers.json merchant_url; "Apex 300+2*350W" | correct |
| 990 | BLUETTI Apex 300 + 2× 350 W Solar Panel Kit: name link /bluetti-apex-300-2x350w-solar-kit | table row "BLUETTI Apex 300 + 2× 350 W Solar Panel Kit", Product | 200, Dealectric page "BLUETTI Apex 300 + 2× 350 W Solar Panel Kit (2,764.8 Wh, 3,840 W, 700 " | correct |
| 991 | BLUETTI Apex 300 + B300K Home Battery Backup Bundle: store price $2,799.00 | table row "BLUETTI Apex 300 + B300K Home Battery Backup Bundle", Store price | $2,799.00 ("Apex 300+B300K"), 18:46–18:52 | correct |
| 992 | BLUETTI Apex 300 + B300K Home Battery Backup Bundle: sold out; last listed price | table row "BLUETTI Apex 300 + B300K Home Battery Backup Bundle", Store price cell | "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>"; not available (Out of Stock) | correct |
| 993 | BLUETTI Apex 300 + B300K Home Battery Backup Bundle: DEALECTRIC takes $139.95 (5%), $2,659.05 after code | table row "BLUETTI Apex 300 + B300K Home Battery Backup Bundle", Best tested code / Price after code | 5% of $2,799.00 = $139.95; $2,799.00 − $139.95 = $2,659.05; DEALECTRIC accepted at BLUETTI's checkout on nine items today (19:10–19:32), 5% each (this item is sold out and cannot be carted) | correct |
| 994 | BLUETTI Apex 300 + B300K Home Battery Backup Bundle: buy link /go/bluetti-apex-300-b300k | table row "BLUETTI Apex 300 + B300K Home Battery Backup Bundle", Buy link | 302 → awin → www.bluettipower.com/products/apex-300-b300k (product page); matches offers.json merchant_url; "Apex 300+B300K" | correct |
| 995 | BLUETTI Apex 300 + B300K Home Battery Backup Bundle: name link /bluetti-apex-300-b300k | table row "BLUETTI Apex 300 + B300K Home Battery Backup Bundle", Product | 200, Dealectric page "BLUETTI Apex 300 + B300K Home Battery Backup Bundle (5,529.6 Wh LiFePO" | correct |
| 996 | Anker SOLIX S5000 Portable Power Station: store price $3,599.99 | table row "Anker SOLIX S5000 Portable Power Station", Store price | "Total Price $3,599.99" under a Sold Out button, 19:00 | correct |
| 997 | Anker SOLIX S5000 Portable Power Station: sold out; last listed price | table row "Anker SOLIX S5000 Portable Power Station", Store price cell | Sold Out, Notify Me | correct |
| 998 | Anker SOLIX S5000 Portable Power Station: buy link /go/anker-solix-s5000 | table row "Anker SOLIX S5000 Portable Power Station", Buy link | 302 → Rakuten → www.ankersolix.com/products/s5000-portable-power-station (product page); matches offers.json merchant_url; "None" | correct |
| 999 | Anker SOLIX S5000 Portable Power Station: name link /anker-solix-s5000 | table row "Anker SOLIX S5000 Portable Power Station", Product | 200, Dealectric page "Anker SOLIX S5000 Portable Power Station, 5,024 Wh LFP, 4,500 W, 120/2" | correct |
| 1000 | Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit: store price $1,199.00 | table row "Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit", Store price | $1,199.00 ("INFINITY 2000 PRO + 2*200W Solar Panel"), 19:01 | correct |
| 1001 | Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit: sold out; last listed price | table row "Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit", Store price cell | Sold out on the store page; variant not available | correct |
| 1002 | Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit: buy link /go/growatt-infinity-2000-pro-2x200w-solar-kit | table row "Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit", Buy link | 302 → awin → www.growattportable.com/products/growatt-infinity-2000-pro-portable-power-station?variant=46404481286331 (product page); matches offers.json merchant_url; "INFINITY 2000 PRO + 2*200W Solar Panel" | correct |
| 1003 | Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit: name link /growatt-infinity-2000-pro-2x200w-solar-kit | table row "Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit", Product | 200, Dealectric page "Growatt INFINITY 2000 PRO + 2 × 200 W Solar Panel Kit (2,048 Wh, 2,400" | correct |
| 1004 | Growatt 200 W Foldable Solar Panel: store price $199.00 | table row "Growatt 200 W Foldable Solar Panel", Store price | $199.00 ("1 pc"), 19:01 | correct |
| 1005 | Growatt 200 W Foldable Solar Panel: sold out; last listed price | table row "Growatt 200 W Foldable Solar Panel", Store price cell | Sold out on the store page; variant not available | correct |
| 1006 | Growatt 200 W Foldable Solar Panel: buy link /go/growatt-200w-solar-panel | table row "Growatt 200 W Foldable Solar Panel", Buy link | 302 → awin → www.growattportable.com/products/growatt-200w-solar-panel (product page); matches offers.json merchant_url; "1 pc" | correct |
| 1007 | Growatt 200 W Foldable Solar Panel: name link /growatt-200w-solar-panel | table row "Growatt 200 W Foldable Solar Panel", Product | 200, Dealectric page "Growatt 200 W Foldable Solar Panel, MC4, IP67" | correct |
| 1008 | Anker SOLIX F3800 Plus Portable Power Station: store price $2,999.99 | table row "Anker SOLIX F3800 Plus Portable Power Station", Store price | the store shows no price while sold out, 18:59 | could not verify |
| 1009 | Anker SOLIX F3800 Plus Portable Power Station: sold out; last listed price | table row "Anker SOLIX F3800 Plus Portable Power Station", Store price cell | Sold Out on all three options | correct |
| 1010 | Anker SOLIX F3800 Plus Portable Power Station: buy link /go/anker-solix-f3800-plus | table row "Anker SOLIX F3800 Plus Portable Power Station", Buy link | 302 → Rakuten → www.ankersolix.com/products/f3800-plus (product page); matches offers.json merchant_url; "None" | correct |
| 1011 | Anker SOLIX F3800 Plus Portable Power Station: name link /anker-solix-f3800-plus | table row "Anker SOLIX F3800 Plus Portable Power Station", Product | 200, Dealectric page "Anker SOLIX F3800 Plus Portable Power Station, 3,840 Wh LFP, 6,000 W, " | correct |
| 1012 | Mango Power E Home Backup and Portable Power Station: store price $1,499.00 | table row "Mango Power E Home Backup and Portable Power Station", Store price | $1,499.00 ("Mango Power E"), 18:56 | correct |
| 1013 | Mango Power E Home Backup and Portable Power Station: sold out; last listed price | table row "Mango Power E Home Backup and Portable Power Station", Store price cell | Sold out on the store page; variant not available | correct |
| 1014 | Mango Power E Home Backup and Portable Power Station: buy link /go/mango-power-e-3533wh | table row "Mango Power E Home Backup and Portable Power Station", Buy link | 302 → awin → mangopower.com/products/mango-power-e-home-backup-and-portable-power-station (product page); matches offers.json merchant_url; "Mango Power E" | correct |
| 1015 | Mango Power E Home Backup and Portable Power Station: name link /mango-power-e-3533wh | table row "Mango Power E Home Backup and Portable Power Station", Product | 200, Dealectric page "Mango Power E Home Backup and Portable Power Station, 3,533 Wh CATL LF" | correct |
| 1016 | Mango Power E Solar Generator Kit Pro: store price $2,499.00 | table row "Mango Power E Solar Generator Kit Pro", Store price | $2,499.00 ("Solar Generator Kit Pro"), 18:56 | correct |
| 1017 | Mango Power E Solar Generator Kit Pro: sold out; last listed price | table row "Mango Power E Solar Generator Kit Pro", Store price cell | Sold out on the store page; variant not available | correct |
| 1018 | Mango Power E Solar Generator Kit Pro: buy link /go/mango-power-e-solar-generator-kit-pro | table row "Mango Power E Solar Generator Kit Pro", Buy link | 302 → awin → mangopower.com/products/mango-power-e-home-backup-and-portable-power-station?variant=52072702411066 (product page); matches offers.json merchant_url; "Solar Generator Kit Pro" | correct |
| 1019 | Mango Power E Solar Generator Kit Pro: name link /mango-power-e-solar-generator-kit-pro | table row "Mango Power E Solar Generator Kit Pro", Product | 200, Dealectric page "Mango Power E Solar Generator Kit Pro, 3,533 Wh LiFePO4, 3,000 W, 2 × " | correct |
| 1020 | FOSSiBOT F2400 Portable Power Station: Amazon link /dp/B0H4W51ZMH | paragraph "Sold on Amazon.com…" under the table | redirects to /dp/B0C864NQN2: "Fossibot F2400 pink", $2,999.00, sold by HK Hongli Tech, only 1 left (19:04, same at 19:29) | wrong |
| 1021 | DYNESS 1536Wh Portable Power Station: Amazon link /dp/B0GYD6V3JW | paragraph "Sold on Amazon.com…" under the table | stays on B0GYD6V3JW: "DYNESS 1536Wh Portable Power Station, 1800W AC Output (3600W Surge), 50 Min to 8", $499.99, In Stock (19:05) | correct |
| 1022 | Jackery Explorer 5000 Plus Power Station: Amazon link /dp/B0DFGLG35L | paragraph "Sold on Amazon.com…" under the table | stays on B0DFGLG35L: "Jackery Explorer 5000 Plus Power Station, 5040Wh, 7200W AC Output", $3,499.00, Add to cart (19:05) | correct |
| 1023 | EcoFlow DELTA 3 Ultra Portable Power Station: Amazon link /dp/B0FQVBFLHL | paragraph "Sold on Amazon.com…" under the table | stays on B0FQVBFLHL: "EF ECOFLOW Delta 3 Ultra 3072Wh Portable Power Station, 3600W AC Output", $1,369.00, Add to cart (19:05) | correct |
| 1024 | OUPES Mega 1 Portable Power Station: Amazon link /dp/B0DG8JQNS4 | paragraph "Sold on Amazon.com…" under the table | stays on B0DG8JQNS4: "OUPES Mega 1 Portable Power Station 1024Wh 2000W (4500W Surge)", $529.00, In Stock (19:05) | correct |
| 1025 | Dabbsson 2000L Portable Power Station: Amazon link /dp/B0DTTVWHBG | paragraph "Sold on Amazon.com…" under the table | stays on B0DTTVWHBG: "DABBSSON Portable Power Station 2000L, 2048Wh Semi-Solid LiFePO4 Battery, 2200W ", $659.00, Add to cart (19:05) | correct |
| 1026 | DJI Power 1000 V2 Portable Power Station: Amazon link /dp/B0H2MFBDZL | paragraph "Sold on Amazon.com…" under the table | stays on B0H2MFBDZL: "DJI Power 1000 V2 Portable Power Station, 1024Wh LFP Battery", $439.00, In Stock (19:05) | correct |
| 1027 | EcoFlow TITAN 5000 Plus: Amazon link /dp/B0HN1WCQNZ | paragraph "Sold on Amazon.com…" under the table | stays on B0HN1WCQNZ: "EF EcoFlow TITAN 5000 Plus Power Station, 5017Wh LFP, 7.2kW Up to 10kW", $3,699.00, Add to cart (19:04) | correct |
| 1028 | Anker SOLIX C300 DC Portable Power Station: Amazon link /dp/B0D62PMB3R | paragraph "Sold on Amazon.com…" under the table | stays on B0D62PMB3R: "Anker SOLIX C300 DC Portable Power Station, 288Wh, 300W, Outdoor Camping", $249.99, In Stock (19:05) | correct |
| 1029 | EcoFlow TRAIL 300 DC Portable Power Station: Amazon link /dp/B0FDQGHXP8 | paragraph "Sold on Amazon.com…" under the table | stays on B0FDQGHXP8: "EF ECOFLOW Portable Power Bank Station TRAIL 300 DC, 288Wh 300W DC", $158.07, In Stock (19:05) | correct |
| 1030 | EcoFlow RIVER 2 Portable Power Station: Amazon link /dp/B0B8MXPRDB | paragraph "Sold on Amazon.com…" under the table | stays on B0B8MXPRDB: "EF ECOFLOW Portable Power Station RIVER 2, 256Wh 300W", $229.00, In Stock (19:05) | correct |
| 1031 | Anker SOLIX F3000 + 400 W Bifacial Solar Panel Kit: Amazon link /dp/B0GYP2LQQG | paragraph "Sold on Amazon.com…" under the table | stays on B0GYP2LQQG: "Anker SOLIX F3000 Portable Power Station and 400W Bifacial Panel, 3,072Wh", $2,599.99, Add to cart (19:06) | correct |
| 1032 | Jackery HomePower 3600 Plus + 2× 200 W Solar Panels: Amazon link /dp/B0FMXCPWBN | paragraph "Sold on Amazon.com…" under the table | stays on B0FMXCPWBN: "Jackery HomePower 3600 Plus & 2x200W Solar Panels, 3584Wh, 3600W AC Output", $2,549.00, Add to cart (19:06) | correct |
| 1033 | Jackery Solar Generator 5000 Plus + 2× 200 W Solar Panels: Amazon link /dp/B0GWM1V7P6 | paragraph "Sold on Amazon.com…" under the table | stays on B0GWM1V7P6: "Jackery Solar Generator 5000 Plus and 2x200W Panels, 5040Wh,7200W AC Output", $4,144.00, Add to cart (19:06) | correct |
| 1034 | OUPES Mega 1 Lite Portable Power Station: Amazon link /dp/B0GTQ7BHVL | paragraph "Sold on Amazon.com…" under the table | stays on B0GTQ7BHVL: "OUPES Mega 1 Lite Portable Power Station 1024Wh 2000W (4500W Surge)", $489.00, In Stock (19:06) | correct |
| 1035 | VTOMAN FlashSpeed 2400 Portable Power Station with Jumper Cable: Amazon link /dp/B0GTLLYDQT | paragraph "Sold on Amazon.com…" under the table | stays on B0GTLLYDQT: "VTOMAN FlashSpeed 2400 Portable Power Station, 1408Wh LiFePO4 (LFP) Battery", $699.99, In stock Usually ships within 4 to 5 days. (19:06) | correct |
| 1036 | EcoFlow RIVER 3 Portable Power Station: Amazon link /dp/B0DB1S36YP | paragraph "Sold on Amazon.com…" under the table | redirects to /dp/B0B8MXPRDB: "EF ECOFLOW Portable Power Station RIVER 2, 256Wh 300W", $229.00, ECOFLOW Direct (19:06, same at 19:29) | wrong |
| 1037 | Jackery Explorer 1000 v2 Portable Power Station: Amazon link /dp/B0D7PPG25F | paragraph "Sold on Amazon.com…" under the table | stays on B0D7PPG25F: "Jackery Explorer 1000 v2 Portable Power Station, 1024Wh LiFePO4 Battery", $559.00, Add to cart (19:06) | correct |
| 1038 | Anker SOLIX C1000 Gen 2 Portable Power Station: Amazon link /dp/B0FN7MSY4L | paragraph "Sold on Amazon.com…" under the table | stays on B0FN7MSY4L: "Anker SOLIX C1000 Gen 2 Solar Powered Generator", $549.99, Add to cart (19:06) | correct |
| 1039 | EcoFlow DELTA 3 Portable Power Station: Amazon link /dp/B0DCBYMC9D | paragraph "Sold on Amazon.com…" under the table | stays on B0DCBYMC9D: "EF ECOFLOW Delta 3 Portable Power Station, 1024Wh 1800W", $599.00, In Stock (19:07) | correct |
| 1040 | EcoFlow DELTA 3 Plus Portable Power Station: Amazon link /dp/B0DCC2BVFW | paragraph "Sold on Amazon.com…" under the table | stays on B0DCC2BVFW: "EF ECOFLOW Portable Power Station DELTA 3 Plus 1024Wh, 1800W, LFP Battery", $719.00, In Stock (19:07) | correct |
| 1041 | EcoFlow DELTA 2 Max Portable Power Station: Amazon link /dp/B0C4DW17PD | paragraph "Sold on Amazon.com…" under the table | stays on B0C4DW17PD: "EF ECOFLOW Portable Power Station DELTA 2 Max 2048Wh, 2400W LiFePO4 Battery", $1,028.99, Add to cart (19:07) | correct |
| 1042 | Growatt HELIOS 3600 Portable Power Station: Amazon link /dp/B0DF7SZJWY | paragraph "Sold on Amazon.com…" under the table | stays on B0DF7SZJWY: "GROWATT HELIOS 3600 Portable Power Station, 3600Wh LFP Solar Generator", no price, Currently unavailable. We don't know when or if this item wi (19:07) | correct |
| 1043 | EcoFlow TITAN 5000 Classic Power Station: Amazon link /dp/B0HJZSDJZP | paragraph "Sold on Amazon.com…" under the table | stays on B0HJZSDJZP: "EF EcoFlow TITAN 5000 Classic Power Station, 5017Wh, 4000W AC Output", $2,399.00, In Stock (19:07) | correct |
| 1044 | EcoFlow DELTA 2 Max + 800 W Alternator Charger: Amazon link /dp/B0D1CN8MLS | paragraph "Sold on Amazon.com…" under the table | stays on B0D1CN8MLS: "EF EcoFlow Delta 2 Max Portable Power Station with 800W Alternator Charger", $1,249.00, In Stock (19:07) | correct |
| 1045 | BLUETTI Elite 30 V2 Portable Power Station: Amazon link /dp/B0FMHJG8P2 | paragraph "Sold on Amazon.com…" under the table | stays on B0FMHJG8P2: "BLUETTI Elite 30 V2 Portable Power Station 288Wh 600W LFP Solar Generator", $299.99, In Stock (19:07) | correct |
| 1046 | ALLPOWERS S2000 Pro + SE100 100 W Solar Panel Kit: Amazon link /dp/B0CHYH3VT7 | paragraph "Sold on Amazon.com…" under the table | stays on B0CHYH3VT7: "ALLPOWERS S2000 Pro Solar Generator with SE100 100W Foldable Solar Panel", $749.55, This item will be released on December 20, 2026. Pre-order n (19:07) | correct |
| 1047 | ALLPOWERS S2000 Pro + 2 × 100 W Folding Solar Panels: Amazon link /dp/B09SWSGLQZ | paragraph "Sold on Amazon.com…" under the table | stays on B09SWSGLQZ: "ALLPOWERS S2000 Pro Solar Generator with 2Pcs 100W Foldable Solar Panel", $833.15, This item will be released on December 20, 2026. Pre-order n (19:08) | correct |
| 1048 | ALLPOWERS P1800 + 100 W Solar Panel: Amazon link /dp/B0CLXSJ1YQ | paragraph "Sold on Amazon.com…" under the table | stays on B0CLXSJ1YQ: "ALLPOWERS P1800 1800W Portable Power Station with 100W Solar Panel, 1024Wh", $488.00, In stock Usually ships within 2 to 3 days. (19:08) | correct |
| 1049 | BLUETTI SORA 500 500 W Portable Solar Panel: Amazon link /dp/B0GXTVVHS3 | paragraph "Sold on Amazon.com…" under the table | stays on B0GXTVVHS3: "BLUETTI 500W Portable Solar Panel, 25% High Efficiency, IP67 Waterproof", $899.00, Add to cart (19:08) | correct |
| 1050 | BLUETTI PV100 FX Flexible Solar Panel: Amazon link /dp/B0FS67DKV5 | paragraph "Sold on Amazon.com…" under the table | redirects to /dp/B0BNN9M6ZP: "BLUETTI 60W Portable Solar Panel", $139.00, sold by Bluetti (19:08, same at 19:29) | wrong |
| 1051 | EcoFlow EF ECOFLOW Portable Power Station DELTA 3 Max with 2x100W Solar Panel: Amazon link /dp/B0G1T1HKYQ | paragraph "Sold on Amazon.com…" under the table | redirects to /dp/B0C4DW17PD: "EF ECOFLOW Portable Power Station DELTA 2 Max 2048Wh", $1,028.99, EcoFlow Inc. (19:08, same at 19:29) | wrong |
| 1052 | Dabbsson 3000L Portable Power Station: Amazon link /dp/B0F2TKY83D | paragraph "Sold on Amazon.com…" under the table | stays on B0F2TKY83D: "DABBSSON Portable Power Station 3000L, 3072Wh, 3000W AC Output 6, 3600W Power Bo", $1,069.00, In Stock (19:08) | correct |
| 1053 | BLUETTI Elite 30 mini + 100 W Solar Panel Kit: Amazon link /dp/B0HMKR7119 | paragraph "Sold on Amazon.com…" under the table | redirects to /dp/B0HMKBHW25: "BLUETTI Elite 30 Mini Portable Power Station 288Wh Pink", $249.99, usually ships within 4 to 5 weeks (19:08, same at 19:29) | wrong |
| 1054 | BLUETTI AC180 Solar Generator with 200W Solar Panel: Amazon link /dp/B0C2ZCPTNB | paragraph "Sold on Amazon.com…" under the table | stays on B0C2ZCPTNB: "BLUETTI AC180 Solar Generator with 200W Solar Panel Included, 1152Wh 1800W", $879.55, In Stock (19:08) | correct |
| 1055 | BLUETTI Apex 300 Portable Power Station: Amazon link /dp/B0F42JY551 | paragraph "Sold on Amazon.com…" under the table | stays on B0F42JY551: "BLUETTI Apex 300 Portable Power Station 2764.8Wh 3840W LFP Solar Generator", $1,699.00, In Stock (19:08) | correct |
| 1056 | BLUETTI Apex 300 Portable Power Station + B300K Expansion Battery: Amazon link /dp/B0FJ1SV6JR | paragraph "Sold on Amazon.com…" under the table | stays on B0FJ1SV6JR: "BLUETTI Apex 300 Portable Power Station & B300K Expansion Battery 5529.6Wh", $2,999.00, Only 1 left in stock - order soon. (19:09) | correct |
| 1057 | "Sold on Amazon.com, where today's price shows on the Amazon page" (all 37 listings) | paragraph under the table | 36 of 37 show a price and can be ordered or pre-ordered; Growatt HELIOS 3600 (B0DF7SZJWY): "Currently unavailable. We don't know when or if this item will be back in stock.", no price | wrong |
| 1058 | ALLPOWERS: sale now — Black Friday Finale, Nov 27–Dec 4: extra 5% off $1,000+, 7% off $1,500+, 10% off $2,500+ (on now) | "Sale dates for these brands" table and the "Brand's sale now" cell of its 41 rows (counted once) | iallpowers.com/pages/black-friday-sale-2026: "NOV 27–DEC 4 · BLACK FRIDAY FINALE", 5% / 7% / 10% tiers at $1,000 / $1,500 / $2,500 (19:16). At checkout a $2,562.15 cart drew "SPEND $1,500+ – GET AN EXTRA 7% OFF" (−$179.35), not 10%, and a $1,038.05 cart drew the first-order welcome 5% | correct |
| 1059 | BougeRV: sale now — Nothing announced on BougeRV's US site when we checked (2026-11-29). | "Sale dates for these brands" table and the "Brand's sale now" cell of its 6 rows (counted once) | bougerv.com home: "Cyber Monday Encore Sale · UP TO 72% OFF · The Biggest Sale is Still On", "Encore Flash Deals Are Live"; product pages carry a "Cyber Monday Encore Sale" badge and a countdown with about 3 days left (19:17) | wrong |
| 1060 | JJNSOLAR: sale now — Nothing announced on JJNSOLAR's US site when we checked (2026-11-29). | "Sale dates for these brands" table and the "Brand's sale now" cell of its 2 rows (counted once) | jjnsolar.com home: no dated sale; "GET 5% OFF YOUR FIRST ORDER" (19:17) | correct |
| 1061 | BLUETTI: sale now — Nothing announced on BLUETTI's US site when we checked (2026-12-03). | "Sale dates for these brands" table and the "Brand's sale now" cell of its 118 rows (counted once) | bluettipower.com home: no sitewide sale banner; a "Pre-Launch Deal" sign-up and "5% off your first order" (19:17) | correct |
| 1062 | Nature's Generator: sale now — Nothing announced on Nature's Generator's US site when we checked (2026-11-29). | "Sale dates for these brands" table and the "Brand's sale now" cell of its 9 rows (counted once) | naturesgenerator.com home: "Best Deals" and per-product % OFF badges, no named or dated sale (19:17) | correct |
| 1063 | Tenergy: sale now — Nothing announced on Tenergy's US site when we checked (2026-11-29). | "Sale dates for these brands" table and the "Brand's sale now" cell of its 1 rows (counted once) | power.tenergy.com home: only "FREE GROUND SHIPPING On Orders Over $50 - Enter Coupon Code: THANKS" (19:17) | correct |
| 1064 | Anker SOLIX: sale now — Nothing announced on Anker SOLIX's US site when we checked (2026-11-29). | "Sale dates for these brands" table and the "Brand's sale now" cell of its 7 rows (counted once) | ankersolix.com home: "Cyber Week Sale \| Dec. 1st - 7th", "E10 Cyber Week Deal: Up to $2,717 in Free Gifts + 60 Monthly Installments \| Dec. 1st - 7th", "Save up to 55%" (19:17) | wrong |
| 1065 | Growatt: sale now — Nothing announced on Growatt's US site when we checked (2026-11-29). | "Sale dates for these brands" table and the "Brand's sale now" cell of its 8 rows (counted once) | growattportable.com home: "Spend $3,000, Save $100 \| Spend $5,000, Save $300", "Growatt Black Friday Sale · 15% OFF on All Inverters & Solar Batteries", "Dec.1, 2026 ~ Jan 7, 2027 · HOPE Christmas Sale" (19:17) | wrong |
| 1066 | Sun Gold Power: sale now — Nothing announced on Sun Gold Power's US site when we checked (2026-11-29). | "Sale dates for these brands" table and the "Brand's sale now" cell of its 8 rows (counted once) | sungoldpower.com: "🎄 CHRISTMAS GIFT SALE - UP TO 25% OFF \| GET $50 OFF YOUR FIRST ORDER \| FREE SHIPPING" on every page (18:58, 19:18) | wrong |
| 1067 | OSCAL: sale now — Black Friday Sale: up to 50% off; the power stations on the sale page showed sold out (on when we checked, Dec 3; no end date given) | "Sale dates for these brands" table and the "Brand's sale now" cell of its 7 rows (counted once) | store.oscal.hk/pages/black-friday: "Up To 50% Off", products Sold out (19:18) | correct |
| 1068 | Mango Power: sale now — Black Friday Mega Sale: up to 70% off with 60-day price protection (on when we checked, Dec 3; no end date given) | "Sale dates for these brands" table and the "Brand's sale now" cell of its 2 rows (counted once) | mangopower.com home: "UP TO 70%OFF", "60-Day Price Protection"; the banner now reads "Christmas Sale" (19:18) | correct |
| 1069 | short answer: "3 of these 11 brands still have a sale running; still running today: ALLPOWERS Nov 27–Dec 4…" | short answer | seven of the eleven show a sale on their US sites today: ALLPOWERS, BougeRV, Anker SOLIX, Growatt, Sun Gold Power, OSCAL, Mango Power | wrong |
| 1070 | short answer: R3500 Home Backup Power Station at $1,055.12 through this link (APBF12 takes $143.88, 12%, off $1,199; last passed 2026-12-04) | short answer | checkout with APBF12: −$143.88, total $1,055.12 (19:10, 19:21) | correct |
| 1071 | short answer: "the biggest discount confirmed at checkout is the ALLPOWERS R3500 Home Backup Power Station" | short answer | APBF12's 12% is on 15 other rows too, with larger savings (R3500 + 2× SP039: $307.45 off, no pre-order note on its row), and the table headed "biggest discount first" opens with the R3500 + 2× SF200 kit | inconsistent |
| 1072 | short answer: BLUETTI Elite 300 + 2× 200 W kit (pre-order, ships early February 2027) at $1,614.05 (DEALECTRIC takes $84.95, 5%, off $1,699) | short answer | store: $1,699.00, "Orders placed on or after Nov. 30 (PST): Ships starting early February"; checkout: DEALECTRIC (−$84.95), $1,614.05 (19:10) | correct |
| 1073 | structure: "178 of the 246 power stations, solar kits and panels below have a code" | line under the short answer | 209 table rows + 37 Amazon listings = 246; 178 rows carry a code | correct |

### Findings (39)

1. **could not verify** — table row "BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel", Store price
   - Page text: "$15,430"
   - Store now: the product URL redirects to the EnergyPro 6K overview page, which shows no price; the store's variant data for "3*EnergyPro 6K + AT1" says $15,430.00 (https://www.bluettipower.com/products/3-energypro-6k-at1)
   - Read: 18:46 UTC
   - Corrected wording: State the price with the page a shopper can see it on, or link the EnergyPro order page

2. **could not verify** — table row "Anker SOLIX F3800 Plus Portable Power Station", Store price
   - Page text: "$2,999.99 (sold out; last listed price)"
   - Store now: the store shows no price while sold out (https://www.ankersolix.com/products/f3800-plus)
   - Read: 18:59 UTC
   - Corrected wording: Keep "last listed price" only with the date it was last read

3. **wrong** — table row "ALLPOWERS P1800 + SP037 400 W Solar Generator Kit", Store price cell (stock)
   - Page text: "$698 (pre-order, ships Dec 7)"
   - Store now: iallpowers.com checkout for variant 48279304044697 ("P1800 + 1x SP037"): "Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026" and an Add to cart button, and the variant data says available. https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel
   - Read: 19:29 UTC
   - Corrected wording: $698 (the product page takes it as a pre-order with dispatch from Dec 7, but ALLPOWERS's checkout rejects it as sold out, checked 2026-12-04)

4. **wrong** — table row "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", Store price cell (stock) (the cell reads "$638" with no stock note)
   - Page text: "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit"
   - Store now: iallpowers.com checkout for variant 48279218028697 ("P1800 + 1x SF200"): "Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT" at 19:25 and 19:29. The product page shows $638.00 with an Add to cart button and no notice. https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel
   - Read: 19:29 UTC
   - Corrected wording: $638 (ALLPOWERS's checkout rejects it as sold out, checked 2026-12-04)

5. **internally inconsistent** — table row "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit", Store price cell (stock) (the cell reads "$2,562.15" with no stock note)
   - Page text: "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit"
   - Store now: iallpowers.com, kit page: neither "R3500+SP039 600W Solar Panel" ($1,993.10) nor "R3500+2PCS SP039 600W Solar Panel" ($2,562.15) carries a PRE-ORDER tag; the SP039 panel listed on the same page reads "PRE-ORDER · Estimated dispatch from Dec 7, 2026". The page's one-panel row says "$1,993.10 (pre-order, ships Dec 7)" and this two-panel row, with the same panel, says nothing. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153
   - Read: 18:53 UTC
   - Corrected wording: $2,562.15 (pre-order, ships Dec 7), to match the one-panel row; or drop the note from both if ALLPOWERS confirms the kits ship now

6. **internally inconsistent** — table row "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit", Store price cell (stock) (the cell reads "$226.10" with no stock note)
   - Page text: "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit"
   - Store now: iallpowers.com, kit page: "P300 + SE100 Laminated Panel" $226.10 with no PRE-ORDER tag; the VOLIX P300 station on its own listing: "PRE-ORDER · P300 · Estimated dispatch: from Dec 15, 2026", which the page's own VOLIX P300 row repeats ("$139 (pre-order, ships Dec 15)"). The kit contains that station. https://iallpowers.com/products/volix-p300-100w-solar-panel?variant=46146600599705
   - Read: 18:55 UTC
   - Corrected wording: $226.10 (the P300 station in the kit is a pre-order, ships Dec 15)

7. **wrong** — table row "BLUETTI AC200L Portable Power Station", Store price cell (stock)
   - Page text: "$899 (sold out; last listed price)"
   - Store now: bluettipower.com/products/ac200l-portable-power-station: the $899.00 option is labelled "Discontinued" (as are the AC200L + B300K bundles); variant data says not available.
   - Read: 19:16 UTC
   - Corrected wording: $899 (discontinued; last listed price)

8. **internally inconsistent** — table row "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle", Store price cell (stock) (the cell reads "$748" with no stock note)
   - Page text: "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle"
   - Store now: bluettipower.com: bundle option "AC180+BLUETTI Charger 1" US$748.00 is orderable (checkout took it with DEALECTRIC at $710.60) and its page shows no ship notice; BLUETTI's AC180 page says "AC180 ships from 12.24. … All others ship as normal." The page marks the AC180, AC180 × 2, AC180 + Charger 2 and AC180 + 100 W rows "pre-order, ships Dec 24" but leaves this AC180 bundle unmarked. https://www.bluettipower.com/products/ac180-bluetti-charger-1-dc-input-cable
   - Read: 19:27 UTC
   - Corrected wording: $748 (pre-order, ships Dec 24)

9. **wrong** — table row "Anker SOLIX C1000 Gen 2 Portable Power Station", Store price cell (stock)
   - Page text: "$699.99 (pre-order, ships early February 2027)"
   - Store now: ankersolix.com/products/c1000-gen2: "Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks." $699.99, Add to Cart. The store does not call it a pre-order and gives no February date (5–9 weeks from Dec 4 runs Jan 8 to Feb 5).
   - Read: 18:59 UTC
   - Corrected wording: $699.99 (all C1000 Gen 2 orders ship within 5–9 weeks)

10. **wrong** — table row "Anker SOLIX E10", Store price cell (stock)
   - Page text: "$5,999 (pre-order, ships mid-January 2027)"
   - Store now: ankersolix.com/products/e10-b: "Shipping Update: E10 system (No Power Dock): in stock in CA/TX only; other states ship mid-Jan." $5,999.00, Add to Cart. The row leaves out that the system is in stock in California and Texas, which the page's own E10 + Power Dock row states.
   - Read: 18:59 UTC
   - Corrected wording: $5,999 (in stock in California and Texas; other states ship mid-January)

11. **wrong** — table row "BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery", Best tested code / Price after code
   - Page text: "BVBF07, $28.20 (7%)"
   - Store now: bougerv.com checkout for "CRX3 30QT … Fridge+Battery": the store adds a "Worry-Free Purchase" line ($12.89), subtotal $402.88, order discount BVBF07 −$28.20, which is 7% of $402.88. On the $389.99 fridge alone 7% is $27.30, so the price after code is $362.69, not $361.79.
   - Read: 19:11 UTC
   - Corrected wording: BVBF07, $27.30 (7%) and $362.69 after code

12. **wrong** — table row "BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery", Best tested code / Price after code
   - Page text: "BVBF07, $34.31 (7%)"
   - Store now: bougerv.com checkout for "CRD2 V2.0 43QT … Fridge with Battery": the store adds a "Worry-Free Purchase" line ($9.29), subtotal $489.28, order discount BVBF07 −$34.24. On the $479.99 fridge alone 7% is $33.60, so the price after code is $446.39, not $445.68 (the row's $34.31 is 7% of neither figure).
   - Read: 19:12 UTC
   - Corrected wording: BVBF07, $33.60 (7%) and $446.39 after code

13. **wrong** — table row "BLUETTI AC180 + 2× 200 W Solar Panel Kit", Best tested code cell, which reads "no code applies" (price after code $1,232.00)
   - Page text: "BLUETTI AC180 + 2× 200 W Solar Panel Kit"
   - Store now: bluettipower.com checkout for "AC180+2*200W Solar | 1800W,1152Wh,400W Solar Kit": Discount code DEALECTRIC (−$61.60), original price $1,232.00, discounted price $1,170.40.
   - Read: 19:11 UTC
   - Corrected wording: DEALECTRIC, $61.60 (5%) → $1,170.40

14. **wrong** — table row "BLUETTI Elite 400 + 500 W Solar Panel Kit", Best tested code cell, which reads "no code applies" (price after code $2,249.00)
   - Page text: "BLUETTI Elite 400 + 500 W Solar Panel Kit"
   - Store now: bluettipower.com checkout for "Elite 400+500W": Discount code DEALECTRIC (−$112.45), original price $2,249.00, discounted price $2,136.55.
   - Read: 19:31 UTC
   - Corrected wording: DEALECTRIC, $112.45 (5%) → $2,136.55

15. **wrong** — table row "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit", Best tested code cell, which reads "no code applies" (price after code $2,448.00)
   - Page text: "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit"
   - Store now: bluettipower.com checkout for "Elite 400+2*350W": Discount code DEALECTRIC (−$122.40), original price $2,448.00, discounted price $2,325.60.
   - Read: 19:32 UTC
   - Corrected wording: DEALECTRIC, $122.40 (5%) → $2,325.60

16. **wrong** — table row "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable", Best tested code cell, which reads "no code applies" (price after code $549.99)
   - Page text: "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable"
   - Store now: naturesgenerator.com checkout for "Nature's Generator 150W Wind Turbine": Discount code DEALECTRIC5 (−$27.49), original price $549.99, discounted price $522.50.
   - Read: 19:28 UTC
   - Corrected wording: DEALECTRIC5, $27.49 (5%) → $522.50

17. **wrong** — table row "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel", Best tested code cell, which reads "no code applies" (price after code $249.99)
   - Page text: "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel"
   - Store now: bougerv.com checkout for "BougeRV Arch 2.0 200W N-Type Fiberglass Flexible Solar Panel | 1PC": "Discount code GGP10 (−$24.99)", original price $249.99, discounted price $225.00, in three tests with three different codes passed in (BK08, BVBF07, none). GGP10 is the store's own product code; the tests ran in a browser profile other agents share, so a code left in the checkout session cannot be ruled out.
   - Read: 19:31 UTC
   - Corrected wording: GGP10 (the store applies it at checkout), $24.99 (10%) → $225.00

18. **could not verify** — table row "ALLPOWERS P1800 + SP037 400 W Solar Generator Kit", Best tested code / Price after code
   - Page text: "DEALECTRIC10, $69.80 (10%)"
   - Store now: ALLPOWERS's checkout removes the kit as SOLD OUT, so no after-code total can be read; DEALECTRIC10 works on other ALLPOWERS items and the arithmetic holds.
   - Read: 19:29 UTC
   - Corrected wording: Hold the after-code price until the kit can be checked out again

19. **could not verify** — table row "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit", Best tested code / Price after code
   - Page text: "DEALECTRIC10, $63.80 (10%)"
   - Store now: ALLPOWERS's checkout removes the kit as SOLD OUT, so no after-code total can be read; DEALECTRIC10 works on other ALLPOWERS items and the arithmetic holds.
   - Read: 19:29 UTC
   - Corrected wording: Hold the after-code price until the kit can be checked out again

20. **could not verify** — table row "OSCAL PowerMax 3600 SE Portable Power Station", Best tested code / Price after code
   - Page text: "RKNZF5TVK1F2, $119.90 (10%)"
   - Store now: store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-powermax-3600-se-price
   - Read: 18:57 UTC
   - Corrected wording: Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock

21. **could not verify** — table row "OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit", Best tested code / Price after code
   - Page text: "RKNZF5TVK1F2, $279.99 (10%)"
   - Store now: store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=68036591812828
   - Read: 18:57 UTC
   - Corrected wording: Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock

22. **could not verify** — table row "OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit", Best tested code / Price after code
   - Page text: "RKNZF5TVK1F2, $249.99 (10%)"
   - Store now: store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=68036591780060
   - Read: 18:57 UTC
   - Corrected wording: Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock

23. **could not verify** — table row "OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit", Best tested code / Price after code
   - Page text: "RKNZF5TVK1F2, $226.99 (10%)"
   - Store now: store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=68036591747292
   - Read: 18:57 UTC
   - Corrected wording: Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock

24. **could not verify** — table row "OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit", Best tested code / Price after code
   - Page text: "RKNZF5TVK1F2, $196.99 (10%)"
   - Store now: store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=68036591714524
   - Read: 18:57 UTC
   - Corrected wording: Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock

25. **could not verify** — table row "OSCAL PowerMax 6000 Portable Power Station", Best tested code / Price after code
   - Page text: "RKNZF5TVK1F2, $165.99 (10%)"
   - Store now: store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-powermax-6000-price
   - Read: 18:57 UTC
   - Corrected wording: Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock

26. **could not verify** — table row "OSCAL PowerMax 1800 SE Portable Power Station", Best tested code / Price after code
   - Page text: "RKNZF5TVK1F2, $43.99 (10%)"
   - Store now: store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-powermax-1800-se
   - Read: 18:57 UTC
   - Corrected wording: Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock

27. **wrong** — table row "BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel", Buy link
   - Page text: "https://dealectric.com/go/bluetti-3-energypro-6k-at1-smart-distribution-panel"
   - Store now: https://dealectric.com/go/bluetti-3-energypro-6k-at1-smart-distribution-panel answers 302 to awin with ued=https://www.bluettipower.com/products/3-energypro-6k-at1 (the offers.json merchant_url). BLUETTI redirects that address to https://www.bluettipower.com/pages/energypro-6k-home-energy-storage-system, the EnergyPro 6K overview page: "Order Now", "Free Consultation", no price, no "3 × EnergyPro 6K + AT1" option; its Buy Now button did not open a product or cart. The store's variant data still lists "3*EnergyPro 6K + AT1" at $15,430.00.
   - Read: 19:31 UTC
   - Corrected wording: Link the page BLUETTI sells this system from, or mark the row "by consultation; price from BLUETTI's product data"

28. **wrong** — paragraph "Sold on Amazon.com…" under the table, link https://www.amazon.com/dp/B0H4W51ZMH?tag=dealectric-20
   - Page text: "FOSSiBOT F2400 Portable Power Station (Amazon)"
   - Store now: Opened without the tag, https://www.amazon.com/dp/B0H4W51ZMH redirects to https://www.amazon.com/dp/B0C864NQN2: "Fossibot F2400 pink", $2,999.00, sold by HK Hongli Tech, only 1 left. That is another listing in the family, not the F2400 station at its normal price. Same result on a second read.
   - Read: 19:04 UTC
   - Corrected wording: Find the live ASIN for the FOSSiBOT F2400 Portable Power Station or drop it from the list

29. **wrong** — paragraph "Sold on Amazon.com…" under the table, link https://www.amazon.com/dp/B0DB1S36YP?tag=dealectric-20
   - Page text: "EcoFlow RIVER 3 Portable Power Station (Amazon)"
   - Store now: Opened without the tag, https://www.amazon.com/dp/B0DB1S36YP redirects to https://www.amazon.com/dp/B0B8MXPRDB: "EF ECOFLOW Portable Power Station RIVER 2, 256Wh 300W", $229.00, ECOFLOW Direct. That is the RIVER 2, not the RIVER 3. Same result on a second read.
   - Read: 19:06 UTC
   - Corrected wording: Find the live ASIN for the EcoFlow RIVER 3 Portable Power Station or drop it from the list

30. **wrong** — paragraph "Sold on Amazon.com…" under the table, link https://www.amazon.com/dp/B0FS67DKV5?tag=dealectric-20
   - Page text: "BLUETTI PV100 FX Flexible Solar Panel (Amazon)"
   - Store now: Opened without the tag, https://www.amazon.com/dp/B0FS67DKV5 redirects to https://www.amazon.com/dp/B0BNN9M6ZP: "BLUETTI 60W Portable Solar Panel", $139.00, sold by Bluetti. That is a 60 W folding panel, not the PV100 FX flexible panel. Same result on a second read.
   - Read: 19:08 UTC
   - Corrected wording: Find the live ASIN for the BLUETTI PV100 FX Flexible Solar Panel or drop it from the list

31. **wrong** — paragraph "Sold on Amazon.com…" under the table, link https://www.amazon.com/dp/B0G1T1HKYQ?tag=dealectric-20
   - Page text: "EcoFlow EF ECOFLOW Portable Power Station DELTA 3 Max with 2x100W Solar Panel (Amazon)"
   - Store now: Opened without the tag, https://www.amazon.com/dp/B0G1T1HKYQ redirects to https://www.amazon.com/dp/B0C4DW17PD: "EF ECOFLOW Portable Power Station DELTA 2 Max 2048Wh", $1,028.99, EcoFlow Inc.. That is the DELTA 2 Max alone, not the DELTA 3 Max with 2 × 100 W panels. Same result on a second read.
   - Read: 19:08 UTC
   - Corrected wording: Find the live ASIN for the EcoFlow EF ECOFLOW Portable Power Station DELTA 3 Max with 2x100W Solar Panel or drop it from the list

32. **wrong** — paragraph "Sold on Amazon.com…" under the table, link https://www.amazon.com/dp/B0HMKR7119?tag=dealectric-20
   - Page text: "BLUETTI Elite 30 mini + 100 W Solar Panel Kit (Amazon)"
   - Store now: Opened without the tag, https://www.amazon.com/dp/B0HMKR7119 redirects to https://www.amazon.com/dp/B0HMKBHW25: "BLUETTI Elite 30 Mini Portable Power Station 288Wh Pink", $249.99, usually ships within 4 to 5 weeks. That is the pink station alone, not the Elite 30 mini + 100 W panel kit. Same result on a second read.
   - Read: 19:08 UTC
   - Corrected wording: Find the live ASIN for the BLUETTI Elite 30 mini + 100 W Solar Panel Kit or drop it from the list

33. **wrong** — paragraph "Sold on Amazon.com…" under the table, link https://www.amazon.com/dp/B0DF7SZJWY?tag=dealectric-20
   - Page text: "Growatt HELIOS 3600 Portable Power Station (Amazon)"
   - Store now: amazon.com/dp/B0DF7SZJWY, "GROWATT HELIOS 3600 Portable Power Station, 3600Wh LFP Solar Generator": "Currently unavailable. We don't know when or if this item will be back in stock." No price, no offers. (Growatt's own store sells it at $1,599, in the table above.)
   - Read: 19:07 UTC
   - Corrected wording: Take the HELIOS 3600 out of the Amazon list while Amazon shows it unavailable; the Growatt store row already covers it

34. **wrong** — "Sale dates for these brands" table, row BougeRV; repeated in the "Brand's sale now" cell of 6 rows
   - Page text: "Nothing announced on BougeRV's US site when we checked (2026-11-29)."
   - Store now: bougerv.com home: "Cyber Monday Encore Sale · UP TO 72% OFF · The Biggest Sale is Still On", "Encore Flash Deals Are Live"; product pages carry a "Cyber Monday Encore Sale" badge and a countdown with about 3 days left (19:17) https://www.bougerv.com/
   - Read: 19:17 UTC
   - Corrected wording: Cyber Monday Encore Sale: up to 72% off (on when we checked, Dec 4; the product-page timer ends about Dec 7)

35. **wrong** — "Sale dates for these brands" table, row Anker SOLIX; repeated in the "Brand's sale now" cell of 7 rows
   - Page text: "Nothing announced on Anker SOLIX's US site when we checked (2026-11-29)."
   - Store now: ankersolix.com home: "Cyber Week Sale | Dec. 1st - 7th", "E10 Cyber Week Deal: Up to $2,717 in Free Gifts + 60 Monthly Installments | Dec. 1st - 7th", "Save up to 55%" (19:17) https://www.ankersolix.com/
   - Read: 19:17 UTC
   - Corrected wording: Cyber Week Sale, Dec 1–7: up to 55% off; E10 deal with up to $2,717 in free gifts (on now)

36. **wrong** — "Sale dates for these brands" table, row Growatt; repeated in the "Brand's sale now" cell of 8 rows
   - Page text: "Nothing announced on Growatt's US site when we checked (2026-11-29)."
   - Store now: growattportable.com home: "Spend $3,000, Save $100 | Spend $5,000, Save $300", "Growatt Black Friday Sale · 15% OFF on All Inverters & Solar Batteries", "Dec.1, 2026 ~ Jan 7, 2027 · HOPE Christmas Sale" (19:17) https://growattportable.com/
   - Read: 19:17 UTC
   - Corrected wording: Spend $3,000 save $100, spend $5,000 save $300; 15% off inverters and solar batteries; HOPE Christmas Sale Dec 1–Jan 7 (on when we checked, Dec 4)

37. **wrong** — "Sale dates for these brands" table, row Sun Gold Power; repeated in the "Brand's sale now" cell of 8 rows
   - Page text: "Nothing announced on Sun Gold Power's US site when we checked (2026-11-29)."
   - Store now: sungoldpower.com: "🎄 CHRISTMAS GIFT SALE - UP TO 25% OFF | GET $50 OFF YOUR FIRST ORDER | FREE SHIPPING" on every page (18:58, 19:18) https://sungoldpower.com/
   - Read: 19:17 UTC
   - Corrected wording: Christmas Gift Sale: up to 25% off, $50 off a first order (on when we checked, Dec 4; no end date given)

38. **wrong** — short answer, last sentence
   - Page text: "3 of these 11 brands still have a sale running; still running today: ALLPOWERS Nov 27–Dec 4 (extra 5% off $1,000+, 7% off $1,500+, 10% off $2,500+)."
   - Store now: Sales showing on the brands' US sites at 19:16–19:18 UTC: ALLPOWERS (Black Friday Finale, Nov 27–Dec 4), BougeRV (Cyber Monday Encore Sale, up to 72% off), Anker SOLIX (Cyber Week Sale, Dec 1–7), Growatt (spend-and-save, 15% off inverters and batteries, HOPE Christmas Sale to Jan 7), Sun Gold Power (Christmas Gift Sale, up to 25% off), OSCAL (Black Friday, up to 50% off), Mango Power (Christmas Sale, up to 70% off). That is 7 of 11.
   - Read: 19:18 UTC
   - Corrected wording: 7 of these 11 brands have a sale running today: ALLPOWERS (Nov 27–Dec 4), BougeRV, Anker SOLIX (Dec 1–7), Growatt, Sun Gold Power, OSCAL and Mango Power.

39. **internally inconsistent** — short answer, second sentence
   - Page text: "the biggest discount confirmed at checkout is the ALLPOWERS R3500 Home Backup Power Station at $1,055.12 through this link (code APBF12 takes $143.88, 12%"
   - Store now: On the page itself APBF12 takes the same 12% off 15 other ALLPOWERS rows, several with bigger savings: R3500 + 2× SP039 600 W kit $307.45 off ($2,254.70 at checkout, 19:22), R3500 + 2× SP037 $261.85, R3500 + SP039 $239.17. The table headed "biggest discount first" opens with the R3500 + 2× SF200 kit ($175.56), not the R3500 station.
   - Read: 19:22 UTC
   - Corrected wording: the biggest discount on a power station that ships now is the ALLPOWERS R3500 … (12%, $143.88); the same code takes 12% off every ALLPOWERS kit over $1,000 below

Notes:

- "No code applies" rows were counted only where the brand has a published code and it was put through checkout (5 rows: all five took a discount). The other 26 are brands with no code on the page.
- Code claims on sold-out rows (35 BLUETTI, 3 ALLPOWERS) were judged on arithmetic plus the code passing on other items of the brand; they cannot be carted.
- Every available ALLPOWERS row was put through checkout with its own code (38 rows); 36 totals matched to the cent and 2 kits were refused as sold out.
- Code end dates ("ends 2026-12-14") and the "Its Cyber Monday (Nov 30) sale" column are history or cannot be read from the store, and were not counted.


## best-usb-xlr-microphone

https://dealectric.com/best-usb-xlr-microphone — "Best USB XLR microphone"

Checked 23: 20 correct, 0 wrong, 3 inconsistent, 0 could not verify; pick problems: 0.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | Shure MV7+: $255 on Amazon (checked 2026-12-04) | header Pick, table row | amazon.com/dp/B0CTJ7PVN1 $255.00, In Stock, ships from Amazon, 19:04 | correct |
| 2 | link amazon.com/dp/B0CTJ7PVN1 | header, table row "Buy on Amazon" | stays on B0CTJ7PVN1, "Shure MV7+ USB-C & XLR Podcast Dynamic Microphone - Black" | correct |
| 3 | name link Shure MV7+ → soundpro.com/products/shure-mv7-k | table row | right product (Shure MV7+ Black, $255.00, in stock at SoundPro) but the row quotes Amazon's price and its Buy link goes to Amazon | inconsistent |
| 4 | Maono PD400X: $154.99 on maono.com, 2026-12-04 (also "$154.99 at Maono (2026-11-30)", prose "($154.99: …)") | table row, use table, prose | maono.com variant "Black / PD400X【Desktop Stand】" $154.99, available, 19:02 | correct |
| 5 | link /go/maono-pd400x-usb-xlr-dynamic-microphone | table row, prose | 302 → awin → maono.com/cart/40470569287745:1; that variant is "Black / PD400X【Desktop Stand】" on the merchant_url product | correct |
| 6 | name link Maono PD400X → /maono-pd400x-usb-xlr-dynamic-microphone | table row | 200, same model | correct |
| 7 | Maono PD200X: $80.99 on maono.com, 2026-12-04; "$80.99 at Maono with its BA20 boom arm (2026-12-01)"; listed as 'PD200X【BA20 Boom Arm】' at $80.99 | table row, use table, prose | maono.com variant "USB/XLR / Black / PD200X【BA20 Boom Arm】" $80.99, available, 19:02 | correct |
| 8 | link /go/maono-pd200x-usb-xlr-dynamic-microphone | table row, prose | 302 → awin → maono.com/cart/41944228692033:1; that variant is "USB/XLR / Black / PD200X【BA20 Boom Arm】" | correct |
| 9 | name link Maono PD200X → /maono-pd200x-usb-xlr-dynamic-microphone | table row | 200, same model | correct |
| 10 | RØDE PodMic USB: $184 on Amazon (checked 2026-12-04) | table row | amazon.com/dp/B0BQM4TKF7 $184.00, In Stock, seller Kellards, 19:04 | correct |
| 11 | link amazon.com/dp/B0BQM4TKF7 | table row "Buy on Amazon" | stays on B0BQM4TKF7, "RØDE PodMic USB Dynamic Broadcast Microphone, XLR + USB-C" | correct |
| 12 | name link RØDE PodMic USB → micheomusic.com/products/rode-podmic-usb-dynamic-broadcast-microphone | table row | right product ($209.00, in stock at Micheo Music) but the row quotes Amazon's $184 | inconsistent |
| 13 | Samson Q9U: $149.99 (SoundPro, 2026-11-21) | table row, price gap line | soundpro.com/products/samson-saq9u $149.99, available (the "Sold out" badge in the page source is hidden), 19:21 | correct |
| 14 | link soundpro.com/products/samson-saq9u (name and "SoundPro") | table row | lands on "Samson Q9U USB/Analog Dynamic Broadcasting Mic" at SoundPro, the store the row quotes | correct |
| 15 | Price gap: MV7+ $255 − PD400X $154.99 = $100.01 | prose | 255.00 − 154.99 = 100.01; both prices hold today | correct |
| 16 | Price gap: PodMic USB $209 − PD400X $154.99 = $54.01 | prose | arithmetic holds, but $209 is Micheo Music's price; the table on the same page prices the PodMic USB at $184 on Amazon (184 − 154.99 = $29.01) | inconsistent |
| 17 | Price gap: Q9U $149.99 is $5 below the PD400X | prose | 154.99 − 149.99 = 5.00 | correct |
| 18 | Not recommended: Samson's own page shows the Q9U as "Coming Soon" and says "this item is unavailable" | Not recommended | samsontech.com Q9U page: "Coming Soon", "We're sorry, but this item is unavailable.", 18:52 | correct |
| 19 | Not recommended: the Maono PD400X "costs $5 more at Maono and is in stock" | Not recommended | $154.99 vs $149.99; PD400X available on maono.com | correct |
| 20 | Sources: Shure MV7+ black $255.00 at SoundPro (read 2026-11-17) | sources | SoundPro $255.00 | correct |
| 21 | Sources: RØDE PodMic USB $209.00 at Micheo Music (read 2026-11-17) | sources | Micheo Music $209.00, in stock | correct |
| 22 | Sources: Samson Q9U $149.99 at SoundPro (read 2026-11-17) | sources | SoundPro $149.99 | correct |
| 23 | Sources: Maono PD400X $154.99 (read 2026-11-30); Maono PD200X $80.99 (read 2026-11-30) | sources | both hold | correct |

### Findings (3)

1. **internally inconsistent** — table row "Shure MV7+": the product name links to SoundPro while the row reads "$255 on Amazon (checked 2026-12-04)" and "Buy on Amazon"
   - Page text: "https://soundpro.com/products/shure-mv7-k"
   - Store now: The name link lands on SoundPro's "Shure MV7+ XLR/USB-C Hybrid Cardioid Dynamic Microphone | Color: Black", $255.00, available; the row's price and buy link are Amazon's (B0CTJ7PVN1, $255.00). Right product, different store than the one the row quotes.
   - Read: 19:21 UTC
   - Corrected wording: Link the name to the Amazon listing the row prices (or to a Dealectric product page), and keep SoundPro in the sources

2. **internally inconsistent** — table row "RØDE PodMic USB": the product name links to Micheo Music while the row reads "$184 on Amazon (checked 2026-12-04)"
   - Page text: "https://www.micheomusic.com/products/rode-podmic-usb-dynamic-broadcast-microphone"
   - Store now: The name link lands on Micheo Music's "Rode Podmic USB Dynamic Broadcast Microphone", $209.00, in stock; the row's price and buy link are Amazon's (B0BQM4TKF7, $184.00, seller Kellards). Right product, different store and a different price than the row quotes.
   - Read: 18:52 UTC
   - Corrected wording: Link the name to the Amazon listing the row prices, and keep Micheo Music in the sources

3. **internally inconsistent** — prose, "Price gap"
   - Page text: "PodMic USB $209 − PD400X $154.99 = $54.01"
   - Store now: The page's own table prices the RØDE PodMic USB at "$184 on Amazon (checked 2026-12-04)", and Amazon shows $184.00 (B0BQM4TKF7); $209.00 is Micheo Music's price. With the table's figure the gap is $184 − $154.99 = $29.01.
   - Read: 19:04 UTC
   - Corrected wording: PodMic USB $184 on Amazon (2026-12-04) − PD400X $154.99 = $29.01


## glinet-beryl-ax-gl-mt3000

https://dealectric.com/glinet-beryl-ax-gl-mt3000 — "GL.iNet Beryl AX (GL-MT3000) Wi-Fi 6 Travel Router"

Checked 4: 4 correct, 0 wrong, 0 inconsistent, 0 could not verify; pick problems: 0.

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | $98.99 at GL.iNet's official US store, verified 2026-12-04 (also title and price box) | title, price box, Price line | gl-inet.com/en-us/products/gl-mt3000: $98.99, variant "US warehouse - US+EU+UK plug", available, ADD TO CART, 19:01 | correct |
| 2 | "…$98.99 on 2026-11-05" | summary line | still $98.99 | correct |
| 3 | Discount code: none listed | Discount code line | no code printed on the store page | correct |
| 4 | link /go/glinet-beryl-ax-gl-mt3000 — "opens GL.iNet's official US store" | Buy line, button | 302 → awin → https://www.gl-inet.com/products/gl-mt3000/ = merchant_url; the store sends it to /en-us/products/gl-mt3000, "Beryl AX (GL-MT3000) Pocket-sized AX3000 Wi-Fi 6 Travel Router", orderable | correct |

### Findings (0)

None.


## Totals

| Page | Checked | Correct | Wrong | Inconsistent | Could not verify | Pick problems |
|---|---|---|---|---|---|---|
| qi2-car-charger-that-keeps-iphone-cool | 21 | 19 | 1 | 1 | 0 | 0 |
| ecoflow-titan-5000-plus | 6 | 4 | 1 | 0 | 1 | 0 |
| best-2000wh-solar-generator-kit-with-panels | 42 | 41 | 1 | 0 | 0 | 0 |
| 1000wh-power-station-with-400w-solar-panel-bundle | 28 | 22 | 3 | 1 | 2 | 1 |
| black-friday-power-station-deals | 1073 | 1034 | 24 | 4 | 11 | 0 |
| best-usb-xlr-microphone | 23 | 20 | 0 | 3 | 0 | 0 |
| glinet-beryl-ax-gl-mt3000 | 4 | 4 | 0 | 0 | 0 | 0 |
| **All 7** | 1197 | 1144 | 30 | 9 | 14 | 1 |

```json
{
 "pages": [
  {
   "page": "qi2-car-charger-that-keeps-iphone-cool",
   "checked": 21,
   "correct": 19,
   "wrong": 1,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "ecoflow-titan-5000-plus",
   "checked": 6,
   "correct": 4,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "best-2000wh-solar-generator-kit-with-panels",
   "checked": 42,
   "correct": 41,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "1000wh-power-station-with-400w-solar-panel-bundle",
   "checked": 28,
   "correct": 22,
   "wrong": 3,
   "inconsistent": 1,
   "cnv": 2,
   "pick": 1
  },
  {
   "page": "black-friday-power-station-deals",
   "checked": 1073,
   "correct": 1034,
   "wrong": 24,
   "inconsistent": 4,
   "cnv": 11,
   "pick": 0
  },
  {
   "page": "best-usb-xlr-microphone",
   "checked": 23,
   "correct": 20,
   "wrong": 0,
   "inconsistent": 3,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "glinet-beryl-ax-gl-mt3000",
   "checked": 4,
   "correct": 4,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "qi2-car-charger-that-keeps-iphone-cool",
   "verdict": "inconsistent",
   "where": "best-fit table, row \"iPhone 15 and earlier, 17e (15 W)\"",
   "quote": "A cooled 15 W mount such as the ESR HaloLock CryoBoost, $39.99 at ESR today ESR 15W car charger ($39.99 on esrtech.com, $32.80 through this link",
   "store": "esrtech.com: 15W Wireless Car Charger with CryoBoost (HaloLock) - Black, $39.99; $32.80 at checkout with DEALECTRIC18 (https://www.esrtech.com/products/15w-wireless-car-charger-with-cryoboost-halolock). The figures are right; the cell states the price twice and names ESR three times.",
   "read_utc": "19:12",
   "fix": "A cooled 15 W mount such as the ESR HaloLock CryoBoost ($39.99 on esrtech.com, $32.80 through this link: https://dealectric.com/go/esr-halolock-15w-wireless-car-charger-cryoboost)"
  },
  {
   "page": "qi2-car-charger-that-keeps-iphone-cool",
   "verdict": "wrong",
   "where": "sources list",
   "quote": "UGREEN MagFlow Pro car charger price $49.99 on 2026-11-13",
   "store": "us.ugreen.com sells the UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling at $33.24 (struck-through $49.99); checkout subtotal $33.24. https://us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-car-charger. Dated claim (2026-11-13) whose figure no longer holds, and it contradicts the $33.24 in the page's own table.",
   "read_utc": "19:13",
   "fix": "UGREEN MagFlow Pro car charger price $33.24 on 2026-12-04 ($49.99 on 2026-11-13)"
  },
  {
   "page": "ecoflow-titan-5000-plus",
   "verdict": "wrong",
   "where": "Warranty / Returns line under the Buy button",
   "quote": "The return policy for this listing could not be read (see unsourced)..",
   "store": "Nothing on the page is headed or labelled \"unsourced\", so the pointer leads nowhere, and the sentence ends \"..\". Amazon's buy box for B0HN1WCQNZ shows the return terms: \"Returns: Non-returnable. Transportation of this item is subject to hazardous materials regulation.\" https://www.amazon.com/dp/B0HN1WCQNZ",
   "read_utc": "19:04",
   "fix": "Returns: Amazon lists this item as non-returnable (hazardous-materials shipping rules), read 2026-12-04."
  },
  {
   "page": "ecoflow-titan-5000-plus",
   "verdict": "cnv",
   "where": "caveats, first bullet",
   "quote": "Costs more per Wh than the Jackery Explorer 5000 Plus and Anker SOLIX S5000 on Amazon (arithmetic, read 2026-11-15)",
   "store": "Jackery half holds: Jackery Explorer 5000 Plus $3,499.00 on Amazon (seller Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L) = $0.694/Wh against the TITAN's $0.737/Wh. Anker half could not be verified: the page gives no Amazon listing for the S5000, Amazon's search showed none on its first page, and ankersolix.com lists the S5000 sold out at $3,599.99 ($0.717/Wh).",
   "read_utc": "19:19",
   "fix": "Costs more per Wh than the Jackery Explorer 5000 Plus on Amazon ($3,499 for 5,040 Wh, read 2026-12-04); name the Anker S5000 only with a listing and price that can be read"
  },
  {
   "page": "best-usb-xlr-microphone",
   "verdict": "inconsistent",
   "where": "table row \"Shure MV7+\": the product name links to SoundPro while the row reads \"$255 on Amazon (checked 2026-12-04)\" and \"Buy on Amazon\"",
   "quote": "https://soundpro.com/products/shure-mv7-k",
   "store": "The name link lands on SoundPro's \"Shure MV7+ XLR/USB-C Hybrid Cardioid Dynamic Microphone | Color: Black\", $255.00, available; the row's price and buy link are Amazon's (B0CTJ7PVN1, $255.00). Right product, different store than the one the row quotes.",
   "read_utc": "19:21",
   "fix": "Link the name to the Amazon listing the row prices (or to a Dealectric product page), and keep SoundPro in the sources"
  },
  {
   "page": "best-usb-xlr-microphone",
   "verdict": "inconsistent",
   "where": "table row \"RØDE PodMic USB\": the product name links to Micheo Music while the row reads \"$184 on Amazon (checked 2026-12-04)\"",
   "quote": "https://www.micheomusic.com/products/rode-podmic-usb-dynamic-broadcast-microphone",
   "store": "The name link lands on Micheo Music's \"Rode Podmic USB Dynamic Broadcast Microphone\", $209.00, in stock; the row's price and buy link are Amazon's (B0BQM4TKF7, $184.00, seller Kellards). Right product, different store and a different price than the row quotes.",
   "read_utc": "18:52",
   "fix": "Link the name to the Amazon listing the row prices, and keep Micheo Music in the sources"
  },
  {
   "page": "best-usb-xlr-microphone",
   "verdict": "inconsistent",
   "where": "prose, \"Price gap\"",
   "quote": "PodMic USB $209 − PD400X $154.99 = $54.01",
   "store": "The page's own table prices the RØDE PodMic USB at \"$184 on Amazon (checked 2026-12-04)\", and Amazon shows $184.00 (B0BQM4TKF7); $209.00 is Micheo Music's price. With the table's figure the gap is $184 − $154.99 = $29.01.",
   "read_utc": "19:04",
   "fix": "PodMic USB $184 on Amazon (2026-12-04) − PD400X $154.99 = $29.01"
  },
  {
   "page": "best-2000wh-solar-generator-kit-with-panels",
   "verdict": "wrong",
   "where": "use table (\"If you want\"), first row",
   "quote": "The lowest price for a 2 kWh-class kit with 400 W of panels",
   "store": "ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit (offers.json id allpowers-r2500-v2-2x-se200-solar-kit): $1,018.10 on iallpowers.com, variant \"R2500 v2 + 2 x SE200 Foldable Panel\", PRE-ORDER, \"Estimated dispatch: from Dec 11, 2026\"; $895.93 at checkout with APBF12. Same 1,920 Wh station with 2 × 200 W = 400 W of panels, $19.95 below the $1,038.05 pick ($17.56 below after the code). https://iallpowers.com/products/allpowers-r2500-v2-200w-solar-panel-2500w-solar-generator-kit?variant=48908282331289",
   "read_utc": "19:22",
   "fix": "The lowest price on this page for a 2 kWh-class kit with one 400 W panel (ALLPOWERS also sells the same station with two 200 W SE200 panels for $1,018.10)"
  },
  {
   "page": "1000wh-power-station-with-400w-solar-panel-bundle",
   "verdict": "wrong",
   "where": "header Pick line; table row \"ALLPOWERS P1800 + SP037 400 W\"; short answer; use table row \"Lowest outlay…\"",
   "quote": "ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com, 5% off a first order at ALLPOWERS's checkout by itself ($663.10), which a code replaces, $628.20 through this link; pre-order, ships Dec 7",
   "store": "iallpowers.com checkout for variant 48279304044697 (\"P1800 + 1x SP037\"): \"Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT\", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, \"SP-037 · Estimated dispatch: from Dec 7, 2026\" and an Add to cart button, and the variant data says available. https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel",
   "read_utc": "19:29",
   "fix": "ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com; the product page takes it as a pre-order (dispatch from Dec 7) but ALLPOWERS's checkout rejects it as sold out (checked 2026-12-04)"
  },
  {
   "page": "1000wh-power-station-with-400w-solar-panel-bundle",
   "verdict": "cnv",
   "where": "header Pick line; table row \"ALLPOWERS P1800 + SP037 400 W\"",
   "quote": "5% off a first order at ALLPOWERS's checkout by itself ($663.10), which a code replaces",
   "store": "The checkout shows no total for this kit: it lists \"P1800 + 1x SP037\" as SOLD OUT and removes it. 698 × 0.95 = 663.10 is right as arithmetic.",
   "read_utc": "19:27",
   "fix": "Hold the figure until the kit can be checked out again"
  },
  {
   "page": "1000wh-power-station-with-400w-solar-panel-bundle",
   "verdict": "cnv",
   "where": "header Pick line; short answer; table row; alternative line under the BLUETTI AC180 + 200 W row",
   "quote": "$628.20 through this link",
   "store": "ALLPOWERS's checkout with DEALECTRIC10 shows \"P1800 + 1x SP037 — SOLD OUT\" and no total. 698 × 0.90 = 628.20 is right as arithmetic, and DEALECTRIC10 took 10% off 21 other ALLPOWERS items at checkout today.",
   "read_utc": "19:29",
   "fix": "Hold the after-code price until the kit can be checked out again"
  },
  {
   "page": "1000wh-power-station-with-400w-solar-panel-bundle",
   "verdict": "inconsistent",
   "where": "table rows \"ALLPOWERS P1800 + SP037 400 W\" and \"ALLPOWERS S2000 Pro + SP037 400 W\"",
   "quote": "ALLPOWERS's Black Friday sale takes 5% off at checkout by itself ($990.95)",
   "store": "ALLPOWERS's checkout with no code: subtotal $1,043.10, order discount \"WELCOME OFFER – 5% OFF YOUR FIRST ORDER\" −$52.15, total $990.95. The amount is right. The page describes the same checkout line two ways: \"5% off a first order\" on the P1800 row and \"Black Friday sale\" on the S2000 Pro row; the checkout's own name for it is the first-order welcome offer (its Black Friday line reads \"SPEND $1,500+ – GET AN EXTRA 7% OFF\" and starts at $1,500).",
   "read_utc": "19:26",
   "fix": "ALLPOWERS's checkout takes 5% off a first order by itself ($990.95)"
  },
  {
   "page": "1000wh-power-station-with-400w-solar-panel-bundle",
   "verdict": "wrong",
   "where": "alternative line under the table row \"BLUETTI AC180 + 200 W kit, plus a second SP200L\"",
   "quote": "Close match that ships sooner (Dec 7): ALLPOWERS P1800 + SP037 400 W Solar Generator Kit, same 1,800 W LiFePO4, 1,024 Wh vs 1,152 Wh, 400 W panel vs 200 W, $628.20 with code DEALECTRIC10",
   "store": "iallpowers.com checkout for variant 48279304044697 (\"P1800 + 1x SP037\"): \"Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT\", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, \"SP-037 · Estimated dispatch: from Dec 7, 2026\" and an Add to cart button, and the variant data says available.",
   "read_utc": "19:29",
   "fix": "Drop the alternative, or name one that passes checkout (for example ALLPOWERS P1800 + SP039 600 W kit, $798, pre-order with dispatch from Dec 7, $718.20 with DEALECTRIC10 at checkout today)"
  },
  {
   "page": "1000wh-power-station-with-400w-solar-panel-bundle",
   "verdict": "wrong",
   "where": "prose, paragraph \"The Anker kit.\"; sources line for ankersolix.com",
   "quote": "Anker's US page lists the C1000 Gen 2 + 400 W bifacial bundle as shipping from early December, but showed no price on 2026-11-08",
   "store": "ankersolix.com/products/c1000-gen2: the Select Options list shows only \"Anker SOLIX C1000 Gen 2 Portable Power Station $699.99\"; no 400 W bundle option is offered, and the page says \"Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks.\" Dated claim (2026-11-08) that no longer holds: early December has arrived and the store gives a 5–9 week wait.",
   "read_utc": "18:59",
   "fix": "Anker's US page no longer offers a C1000 Gen 2 + 400 W bundle (2026-12-04); the station alone is $699.99 and all C1000 Gen 2 orders ship within 5–9 weeks"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel\", Store price",
   "quote": "$15,430",
   "store": "the product URL redirects to the EnergyPro 6K overview page, which shows no price; the store's variant data for \"3*EnergyPro 6K + AT1\" says $15,430.00 (https://www.bluettipower.com/products/3-energypro-6k-at1)",
   "read_utc": "18:46",
   "fix": "State the price with the page a shopper can see it on, or link the EnergyPro order page"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"Anker SOLIX F3800 Plus Portable Power Station\", Store price",
   "quote": "$2,999.99 (sold out; last listed price)",
   "store": "the store shows no price while sold out (https://www.ankersolix.com/products/f3800-plus)",
   "read_utc": "18:59",
   "fix": "Keep \"last listed price\" only with the date it was last read"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"ALLPOWERS P1800 + SP037 400 W Solar Generator Kit\", Store price cell (stock)",
   "quote": "$698 (pre-order, ships Dec 7)",
   "store": "iallpowers.com checkout for variant 48279304044697 (\"P1800 + 1x SP037\"): \"Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT\", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, \"SP-037 · Estimated dispatch: from Dec 7, 2026\" and an Add to cart button, and the variant data says available. https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel",
   "read_utc": "19:29",
   "fix": "$698 (the product page takes it as a pre-order with dispatch from Dec 7, but ALLPOWERS's checkout rejects it as sold out, checked 2026-12-04)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"ALLPOWERS P1800 + SF200 200 W Solar Generator Kit\", Store price cell (stock) (the cell reads \"$638\" with no stock note)",
   "quote": "ALLPOWERS P1800 + SF200 200 W Solar Generator Kit",
   "store": "iallpowers.com checkout for variant 48279218028697 (\"P1800 + 1x SF200\"): \"Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT\" at 19:25 and 19:29. The product page shows $638.00 with an Add to cart button and no notice. https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel",
   "read_utc": "19:29",
   "fix": "$638 (ALLPOWERS's checkout rejects it as sold out, checked 2026-12-04)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row \"ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit\", Store price cell (stock) (the cell reads \"$2,562.15\" with no stock note)",
   "quote": "ALLPOWERS R3500 + 2× SP039 600 W Solar Generator Kit",
   "store": "iallpowers.com, kit page: neither \"R3500+SP039 600W Solar Panel\" ($1,993.10) nor \"R3500+2PCS SP039 600W Solar Panel\" ($2,562.15) carries a PRE-ORDER tag; the SP039 panel listed on the same page reads \"PRE-ORDER · Estimated dispatch from Dec 7, 2026\". The page's one-panel row says \"$1,993.10 (pre-order, ships Dec 7)\" and this two-panel row, with the same panel, says nothing. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153",
   "read_utc": "18:53",
   "fix": "$2,562.15 (pre-order, ships Dec 7), to match the one-panel row; or drop the note from both if ALLPOWERS confirms the kits ship now"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row \"ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit\", Store price cell (stock) (the cell reads \"$226.10\" with no stock note)",
   "quote": "ALLPOWERS VOLIX P300 + 100 W Solar Panel Kit",
   "store": "iallpowers.com, kit page: \"P300 + SE100 Laminated Panel\" $226.10 with no PRE-ORDER tag; the VOLIX P300 station on its own listing: \"PRE-ORDER · P300 · Estimated dispatch: from Dec 15, 2026\", which the page's own VOLIX P300 row repeats (\"$139 (pre-order, ships Dec 15)\"). The kit contains that station. https://iallpowers.com/products/volix-p300-100w-solar-panel?variant=46146600599705",
   "read_utc": "18:55",
   "fix": "$226.10 (the P300 station in the kit is a pre-order, ships Dec 15)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"BLUETTI AC200L Portable Power Station\", Store price cell (stock)",
   "quote": "$899 (sold out; last listed price)",
   "store": "bluettipower.com/products/ac200l-portable-power-station: the $899.00 option is labelled \"Discontinued\" (as are the AC200L + B300K bundles); variant data says not available.",
   "read_utc": "19:16",
   "fix": "$899 (discontinued; last listed price)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "table row \"BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle\", Store price cell (stock) (the cell reads \"$748\" with no stock note)",
   "quote": "BLUETTI AC180 + Charger 1 560 W Alternator Charger Bundle",
   "store": "bluettipower.com: bundle option \"AC180+BLUETTI Charger 1\" US$748.00 is orderable (checkout took it with DEALECTRIC at $710.60) and its page shows no ship notice; BLUETTI's AC180 page says \"AC180 ships from 12.24. … All others ship as normal.\" The page marks the AC180, AC180 × 2, AC180 + Charger 2 and AC180 + 100 W rows \"pre-order, ships Dec 24\" but leaves this AC180 bundle unmarked. https://www.bluettipower.com/products/ac180-bluetti-charger-1-dc-input-cable",
   "read_utc": "19:27",
   "fix": "$748 (pre-order, ships Dec 24)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"Anker SOLIX C1000 Gen 2 Portable Power Station\", Store price cell (stock)",
   "quote": "$699.99 (pre-order, ships early February 2027)",
   "store": "ankersolix.com/products/c1000-gen2: \"Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks.\" $699.99, Add to Cart. The store does not call it a pre-order and gives no February date (5–9 weeks from Dec 4 runs Jan 8 to Feb 5).",
   "read_utc": "18:59",
   "fix": "$699.99 (all C1000 Gen 2 orders ship within 5–9 weeks)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"Anker SOLIX E10\", Store price cell (stock)",
   "quote": "$5,999 (pre-order, ships mid-January 2027)",
   "store": "ankersolix.com/products/e10-b: \"Shipping Update: E10 system (No Power Dock): in stock in CA/TX only; other states ship mid-Jan.\" $5,999.00, Add to Cart. The row leaves out that the system is in stock in California and Texas, which the page's own E10 + Power Dock row states.",
   "read_utc": "18:59",
   "fix": "$5,999 (in stock in California and Texas; other states ship mid-January)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"BougeRV CRX3 30QT 12V Portable Fridge Freezer with 240Wh LiFePO4 Battery\", Best tested code / Price after code",
   "quote": "BVBF07, $28.20 (7%)",
   "store": "bougerv.com checkout for \"CRX3 30QT … Fridge+Battery\": the store adds a \"Worry-Free Purchase\" line ($12.89), subtotal $402.88, order discount BVBF07 −$28.20, which is 7% of $402.88. On the $389.99 fridge alone 7% is $27.30, so the price after code is $362.69, not $361.79.",
   "read_utc": "19:11",
   "fix": "BVBF07, $27.30 (7%) and $362.69 after code"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"BougeRV CRD2 V2.0 43QT Dual-Zone 12V Fridge Freezer with 240Wh Battery\", Best tested code / Price after code",
   "quote": "BVBF07, $34.31 (7%)",
   "store": "bougerv.com checkout for \"CRD2 V2.0 43QT … Fridge with Battery\": the store adds a \"Worry-Free Purchase\" line ($9.29), subtotal $489.28, order discount BVBF07 −$34.24. On the $479.99 fridge alone 7% is $33.60, so the price after code is $446.39, not $445.68 (the row's $34.31 is 7% of neither figure).",
   "read_utc": "19:12",
   "fix": "BVBF07, $33.60 (7%) and $446.39 after code"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"BLUETTI AC180 + 2× 200 W Solar Panel Kit\", Best tested code cell, which reads \"no code applies\" (price after code $1,232.00)",
   "quote": "BLUETTI AC180 + 2× 200 W Solar Panel Kit",
   "store": "bluettipower.com checkout for \"AC180+2*200W Solar | 1800W,1152Wh,400W Solar Kit\": Discount code DEALECTRIC (−$61.60), original price $1,232.00, discounted price $1,170.40.",
   "read_utc": "19:11",
   "fix": "DEALECTRIC, $61.60 (5%) → $1,170.40"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"BLUETTI Elite 400 + 500 W Solar Panel Kit\", Best tested code cell, which reads \"no code applies\" (price after code $2,249.00)",
   "quote": "BLUETTI Elite 400 + 500 W Solar Panel Kit",
   "store": "bluettipower.com checkout for \"Elite 400+500W\": Discount code DEALECTRIC (−$112.45), original price $2,249.00, discounted price $2,136.55.",
   "read_utc": "19:31",
   "fix": "DEALECTRIC, $112.45 (5%) → $2,136.55"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"BLUETTI Elite 400 + 2× 350 W Solar Panel Kit\", Best tested code cell, which reads \"no code applies\" (price after code $2,448.00)",
   "quote": "BLUETTI Elite 400 + 2× 350 W Solar Panel Kit",
   "store": "bluettipower.com checkout for \"Elite 400+2*350W\": Discount code DEALECTRIC (−$122.40), original price $2,448.00, discounted price $2,325.60.",
   "read_utc": "19:32",
   "fix": "DEALECTRIC, $122.40 (5%) → $2,325.60"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"Nature's Generator 150 W Wind Turbine with controller and 100 ft cable\", Best tested code cell, which reads \"no code applies\" (price after code $549.99)",
   "quote": "Nature's Generator 150 W Wind Turbine with controller and 100 ft cable",
   "store": "naturesgenerator.com checkout for \"Nature's Generator 150W Wind Turbine\": Discount code DEALECTRIC5 (−$27.49), original price $549.99, discounted price $522.50.",
   "read_utc": "19:28",
   "fix": "DEALECTRIC5, $27.49 (5%) → $522.50"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"BougeRV Arch 2.0 200W N-Type Flexible Solar Panel\", Best tested code cell, which reads \"no code applies\" (price after code $249.99)",
   "quote": "BougeRV Arch 2.0 200W N-Type Flexible Solar Panel",
   "store": "bougerv.com checkout for \"BougeRV Arch 2.0 200W N-Type Fiberglass Flexible Solar Panel | 1PC\": \"Discount code GGP10 (−$24.99)\", original price $249.99, discounted price $225.00, in three tests with three different codes passed in (BK08, BVBF07, none). GGP10 is the store's own product code; the tests ran in a browser profile other agents share, so a code left in the checkout session cannot be ruled out.",
   "read_utc": "19:31",
   "fix": "GGP10 (the store applies it at checkout), $24.99 (10%) → $225.00"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"ALLPOWERS P1800 + SP037 400 W Solar Generator Kit\", Best tested code / Price after code",
   "quote": "DEALECTRIC10, $69.80 (10%)",
   "store": "ALLPOWERS's checkout removes the kit as SOLD OUT, so no after-code total can be read; DEALECTRIC10 works on other ALLPOWERS items and the arithmetic holds.",
   "read_utc": "19:29",
   "fix": "Hold the after-code price until the kit can be checked out again"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"ALLPOWERS P1800 + SF200 200 W Solar Generator Kit\", Best tested code / Price after code",
   "quote": "DEALECTRIC10, $63.80 (10%)",
   "store": "ALLPOWERS's checkout removes the kit as SOLD OUT, so no after-code total can be read; DEALECTRIC10 works on other ALLPOWERS items and the arithmetic holds.",
   "read_utc": "19:29",
   "fix": "Hold the after-code price until the kit can be checked out again"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"OSCAL PowerMax 3600 SE Portable Power Station\", Best tested code / Price after code",
   "quote": "RKNZF5TVK1F2, $119.90 (10%)",
   "store": "store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-powermax-3600-se-price",
   "read_utc": "18:57",
   "fix": "Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"OSCAL PowerMax 6000 + 4× PM400 SE 400 W Solar Generator Kit\", Best tested code / Price after code",
   "quote": "RKNZF5TVK1F2, $279.99 (10%)",
   "store": "store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=68036591812828",
   "read_utc": "18:57",
   "fix": "Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"OSCAL PowerMax 6000 + 3× PM400 SE 400 W Solar Generator Kit\", Best tested code / Price after code",
   "quote": "RKNZF5TVK1F2, $249.99 (10%)",
   "store": "store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=68036591780060",
   "read_utc": "18:57",
   "fix": "Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"OSCAL PowerMax 6000 + 2× PM400 SE 400 W Solar Generator Kit\", Best tested code / Price after code",
   "quote": "RKNZF5TVK1F2, $226.99 (10%)",
   "store": "store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=68036591747292",
   "read_utc": "18:57",
   "fix": "Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"OSCAL PowerMax 6000 + PM400 SE 400 W Solar Generator Kit\", Best tested code / Price after code",
   "quote": "RKNZF5TVK1F2, $196.99 (10%)",
   "store": "store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-solar-generator-kit-6000wpowermax-6000-pm-400se-solar-panel?variant=68036591714524",
   "read_utc": "18:57",
   "fix": "Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"OSCAL PowerMax 6000 Portable Power Station\", Best tested code / Price after code",
   "quote": "RKNZF5TVK1F2, $165.99 (10%)",
   "store": "store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-powermax-6000-price",
   "read_utc": "18:57",
   "fix": "Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "cnv",
   "where": "table row \"OSCAL PowerMax 1800 SE Portable Power Station\", Best tested code / Price after code",
   "quote": "RKNZF5TVK1F2, $43.99 (10%)",
   "store": "store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. https://store.oscal.hk/products/oscal-powermax-1800-se",
   "read_utc": "18:57",
   "fix": "Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "table row \"BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel\", Buy link",
   "quote": "https://dealectric.com/go/bluetti-3-energypro-6k-at1-smart-distribution-panel",
   "store": "https://dealectric.com/go/bluetti-3-energypro-6k-at1-smart-distribution-panel answers 302 to awin with ued=https://www.bluettipower.com/products/3-energypro-6k-at1 (the offers.json merchant_url). BLUETTI redirects that address to https://www.bluettipower.com/pages/energypro-6k-home-energy-storage-system, the EnergyPro 6K overview page: \"Order Now\", \"Free Consultation\", no price, no \"3 × EnergyPro 6K + AT1\" option; its Buy Now button did not open a product or cart. The store's variant data still lists \"3*EnergyPro 6K + AT1\" at $15,430.00.",
   "read_utc": "19:31",
   "fix": "Link the page BLUETTI sells this system from, or mark the row \"by consultation; price from BLUETTI's product data\""
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "paragraph \"Sold on Amazon.com…\" under the table, link https://www.amazon.com/dp/B0H4W51ZMH?tag=dealectric-20",
   "quote": "FOSSiBOT F2400 Portable Power Station (Amazon)",
   "store": "Opened without the tag, https://www.amazon.com/dp/B0H4W51ZMH redirects to https://www.amazon.com/dp/B0C864NQN2: \"Fossibot F2400 pink\", $2,999.00, sold by HK Hongli Tech, only 1 left. That is another listing in the family, not the F2400 station at its normal price. Same result on a second read.",
   "read_utc": "19:04",
   "fix": "Find the live ASIN for the FOSSiBOT F2400 Portable Power Station or drop it from the list"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "paragraph \"Sold on Amazon.com…\" under the table, link https://www.amazon.com/dp/B0DB1S36YP?tag=dealectric-20",
   "quote": "EcoFlow RIVER 3 Portable Power Station (Amazon)",
   "store": "Opened without the tag, https://www.amazon.com/dp/B0DB1S36YP redirects to https://www.amazon.com/dp/B0B8MXPRDB: \"EF ECOFLOW Portable Power Station RIVER 2, 256Wh 300W\", $229.00, ECOFLOW Direct. That is the RIVER 2, not the RIVER 3. Same result on a second read.",
   "read_utc": "19:06",
   "fix": "Find the live ASIN for the EcoFlow RIVER 3 Portable Power Station or drop it from the list"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "paragraph \"Sold on Amazon.com…\" under the table, link https://www.amazon.com/dp/B0FS67DKV5?tag=dealectric-20",
   "quote": "BLUETTI PV100 FX Flexible Solar Panel (Amazon)",
   "store": "Opened without the tag, https://www.amazon.com/dp/B0FS67DKV5 redirects to https://www.amazon.com/dp/B0BNN9M6ZP: \"BLUETTI 60W Portable Solar Panel\", $139.00, sold by Bluetti. That is a 60 W folding panel, not the PV100 FX flexible panel. Same result on a second read.",
   "read_utc": "19:08",
   "fix": "Find the live ASIN for the BLUETTI PV100 FX Flexible Solar Panel or drop it from the list"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "paragraph \"Sold on Amazon.com…\" under the table, link https://www.amazon.com/dp/B0G1T1HKYQ?tag=dealectric-20",
   "quote": "EcoFlow EF ECOFLOW Portable Power Station DELTA 3 Max with 2x100W Solar Panel (Amazon)",
   "store": "Opened without the tag, https://www.amazon.com/dp/B0G1T1HKYQ redirects to https://www.amazon.com/dp/B0C4DW17PD: \"EF ECOFLOW Portable Power Station DELTA 2 Max 2048Wh\", $1,028.99, EcoFlow Inc.. That is the DELTA 2 Max alone, not the DELTA 3 Max with 2 × 100 W panels. Same result on a second read.",
   "read_utc": "19:08",
   "fix": "Find the live ASIN for the EcoFlow EF ECOFLOW Portable Power Station DELTA 3 Max with 2x100W Solar Panel or drop it from the list"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "paragraph \"Sold on Amazon.com…\" under the table, link https://www.amazon.com/dp/B0HMKR7119?tag=dealectric-20",
   "quote": "BLUETTI Elite 30 mini + 100 W Solar Panel Kit (Amazon)",
   "store": "Opened without the tag, https://www.amazon.com/dp/B0HMKR7119 redirects to https://www.amazon.com/dp/B0HMKBHW25: \"BLUETTI Elite 30 Mini Portable Power Station 288Wh Pink\", $249.99, usually ships within 4 to 5 weeks. That is the pink station alone, not the Elite 30 mini + 100 W panel kit. Same result on a second read.",
   "read_utc": "19:08",
   "fix": "Find the live ASIN for the BLUETTI Elite 30 mini + 100 W Solar Panel Kit or drop it from the list"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "paragraph \"Sold on Amazon.com…\" under the table, link https://www.amazon.com/dp/B0DF7SZJWY?tag=dealectric-20",
   "quote": "Growatt HELIOS 3600 Portable Power Station (Amazon)",
   "store": "amazon.com/dp/B0DF7SZJWY, \"GROWATT HELIOS 3600 Portable Power Station, 3600Wh LFP Solar Generator\": \"Currently unavailable. We don't know when or if this item will be back in stock.\" No price, no offers. (Growatt's own store sells it at $1,599, in the table above.)",
   "read_utc": "19:07",
   "fix": "Take the HELIOS 3600 out of the Amazon list while Amazon shows it unavailable; the Growatt store row already covers it"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "\"Sale dates for these brands\" table, row BougeRV; repeated in the \"Brand's sale now\" cell of 6 rows",
   "quote": "Nothing announced on BougeRV's US site when we checked (2026-11-29).",
   "store": "bougerv.com home: \"Cyber Monday Encore Sale · UP TO 72% OFF · The Biggest Sale is Still On\", \"Encore Flash Deals Are Live\"; product pages carry a \"Cyber Monday Encore Sale\" badge and a countdown with about 3 days left (19:17) https://www.bougerv.com/",
   "read_utc": "19:17",
   "fix": "Cyber Monday Encore Sale: up to 72% off (on when we checked, Dec 4; the product-page timer ends about Dec 7)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "\"Sale dates for these brands\" table, row Anker SOLIX; repeated in the \"Brand's sale now\" cell of 7 rows",
   "quote": "Nothing announced on Anker SOLIX's US site when we checked (2026-11-29).",
   "store": "ankersolix.com home: \"Cyber Week Sale | Dec. 1st - 7th\", \"E10 Cyber Week Deal: Up to $2,717 in Free Gifts + 60 Monthly Installments | Dec. 1st - 7th\", \"Save up to 55%\" (19:17) https://www.ankersolix.com/",
   "read_utc": "19:17",
   "fix": "Cyber Week Sale, Dec 1–7: up to 55% off; E10 deal with up to $2,717 in free gifts (on now)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "\"Sale dates for these brands\" table, row Growatt; repeated in the \"Brand's sale now\" cell of 8 rows",
   "quote": "Nothing announced on Growatt's US site when we checked (2026-11-29).",
   "store": "growattportable.com home: \"Spend $3,000, Save $100 | Spend $5,000, Save $300\", \"Growatt Black Friday Sale · 15% OFF on All Inverters & Solar Batteries\", \"Dec.1, 2026 ~ Jan 7, 2027 · HOPE Christmas Sale\" (19:17) https://growattportable.com/",
   "read_utc": "19:17",
   "fix": "Spend $3,000 save $100, spend $5,000 save $300; 15% off inverters and solar batteries; HOPE Christmas Sale Dec 1–Jan 7 (on when we checked, Dec 4)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "\"Sale dates for these brands\" table, row Sun Gold Power; repeated in the \"Brand's sale now\" cell of 8 rows",
   "quote": "Nothing announced on Sun Gold Power's US site when we checked (2026-11-29).",
   "store": "sungoldpower.com: \"🎄 CHRISTMAS GIFT SALE - UP TO 25% OFF | GET $50 OFF YOUR FIRST ORDER | FREE SHIPPING\" on every page (18:58, 19:18) https://sungoldpower.com/",
   "read_utc": "19:17",
   "fix": "Christmas Gift Sale: up to 25% off, $50 off a first order (on when we checked, Dec 4; no end date given)"
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "wrong",
   "where": "short answer, last sentence",
   "quote": "3 of these 11 brands still have a sale running; still running today: ALLPOWERS Nov 27–Dec 4 (extra 5% off $1,000+, 7% off $1,500+, 10% off $2,500+).",
   "store": "Sales showing on the brands' US sites at 19:16–19:18 UTC: ALLPOWERS (Black Friday Finale, Nov 27–Dec 4), BougeRV (Cyber Monday Encore Sale, up to 72% off), Anker SOLIX (Cyber Week Sale, Dec 1–7), Growatt (spend-and-save, 15% off inverters and batteries, HOPE Christmas Sale to Jan 7), Sun Gold Power (Christmas Gift Sale, up to 25% off), OSCAL (Black Friday, up to 50% off), Mango Power (Christmas Sale, up to 70% off). That is 7 of 11.",
   "read_utc": "19:18",
   "fix": "7 of these 11 brands have a sale running today: ALLPOWERS (Nov 27–Dec 4), BougeRV, Anker SOLIX (Dec 1–7), Growatt, Sun Gold Power, OSCAL and Mango Power."
  },
  {
   "page": "black-friday-power-station-deals",
   "verdict": "inconsistent",
   "where": "short answer, second sentence",
   "quote": "the biggest discount confirmed at checkout is the ALLPOWERS R3500 Home Backup Power Station at $1,055.12 through this link (code APBF12 takes $143.88, 12%",
   "store": "On the page itself APBF12 takes the same 12% off 15 other ALLPOWERS rows, several with bigger savings: R3500 + 2× SP039 600 W kit $307.45 off ($2,254.70 at checkout, 19:22), R3500 + 2× SP037 $261.85, R3500 + SP039 $239.17. The table headed \"biggest discount first\" opens with the R3500 + 2× SF200 kit ($175.56), not the R3500 station.",
   "read_utc": "19:22",
   "fix": "the biggest discount on a power station that ships now is the ALLPOWERS R3500 … (12%, $143.88); the same code takes 12% off every ALLPOWERS kit over $1,000 below"
  },
  {
   "page": "1000wh-power-station-with-400w-solar-panel-bundle",
   "verdict": "pick",
   "where": "title pick: header Pick line and short answer",
   "quote": "Pick: ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com",
   "store": "The page links one seller for its pick, iallpowers.com, and that store's checkout rejects the kit: \"Out of stock — These items are no longer available and will be removed from your cart. ALLPOWERS 1800W Solar Generator P1800 1024Wh with 400W Solar Panel · P1800 + 1x SP037 · SOLD OUT\" (19:10, 19:10, 19:25, 19:27, 19:29). The product page still shows PRE-ORDER with dispatch from Dec 7 and an Add to cart button, and adding to the cart works; only the checkout refuses.",
   "read_utc": "19:29",
   "fix": "Pick a kit that passes checkout today, or say plainly that ALLPOWERS's checkout shows the P1800 + SP037 kit sold out (2026-12-04). On the page, the S2000 Pro + SP037 kit ($1,043.10, $917.93 with APBF12, dispatch from Dec 7) passes checkout; on the store, the P1800 + SP039 600 W kit ($798, $718.20 with DEALECTRIC10) does too."
  }
 ]
}
```
