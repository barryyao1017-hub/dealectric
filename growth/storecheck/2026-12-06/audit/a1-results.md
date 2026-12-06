# Audit a1 — 2026-12-06 (reads 15:47–16:02 UTC)

Auditor a1, 7 pages. Live pages fetched with curl (link-check bot UA). Stores read directly: Shopify `/products/<handle>.js`, store page HTML, cart permalinks to the checkout page (no payment, address or account data), and background tabs in the agent's Chrome for BLUETTI, Nature's Generator and Anker SOLIX. No `/go/` link was opened or followed: each was asked for its 302 only, and the store URL in the Location was compared with `offers.json` and then read directly.

Counting: each claim is counted once per place it sits (header, short answer, table row, prose, sources). Each distinct link is counted once per page. Not counted: specs, review quotes, code expiry dates and "exclusive to Dealectric" statements (no store page shows them).

All 21 `/go/` links on these pages answered 302 to a network link whose store URL is the product's `offer.merchant_url` (or a cart permalink for a variant of that product, checked through the product's `.js`).

Totals: 207 claims checked, 192 correct, 12 wrong, 3 internally inconsistent, 0 could not verify, 0 pick problems.

---

## 1. anywherecam-discount-codes

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Cyber Monday "Black Friday Sale, until Nov 30: $125 off … (ended)" | BFCM paragraph | No sale on anywhere.cam home or product pages; Eagle 4G Pro $299.00, no compare price (15:49) | correct |
| 2 | "Black Friday: Nothing announced" next to "Cyber Monday: Black Friday Sale, until Nov 30" | BFCM paragraph | — | internally inconsistent |
| 3 | "The codes below are re-tested in AnywhereCam's cart every morning" | BFCM paragraph | Page lists no code ("no code applies" in both rows) | internally inconsistent |
| 4 | Trapper Edition (Standard) $457 | table row | $457.00, variant "Standard Trapper Edition" (15:48); cart $457.00 (16:00) | correct |
| 5 | Trapper "pre-order, ships Dec 20" | table row | Button "Pre-Order"; "Back Order. Ships in 2 weeks." (15:48). Dec 6 + 2 weeks = Dec 20; the store gives a rolling window, not a date | correct |
| 6 | Trapper after code $457, no code applies | table row | cart $457.00, no discount | correct |
| 7 | Trapper product-name link | table row | 200, page of the same product | correct |
| 8 | /go/anywherecam-eagle-4g-trapper-edition | table row, prose | 302 → awin → anywhere.cam/products/eagle-4g-trapper-edition = merchant_url; opens the Standard variant | correct |
| 9 | Eagle 4G Pro $299 | table row | $299.00, "In Stock. Ready to ship immediately." (15:49) | correct |
| 10 | Eagle 4G Pro after code $299 | table row | cart $299.00 (16:00) | correct |
| 11 | Eagle 4G Pro product-name link | table row | 200, same product | correct |
| 12 | /go/anywherecam-eagle-4g-pro | table row, prose | 302 → awin → anywhere.cam/products/eagle-4g-pro = merchant_url | correct |
| 13 | "verified store price of the … Trapper Edition … (Standard) is $457" | prose | $457.00 | correct |
| 14 | "verified store price of the … Eagle 4G Pro … is $299" | prose | $299.00 | correct |

Checked 14: 12 correct, 0 wrong, 2 inconsistent.

### Findings
**1.1 inconsistent — structure.** Quote: "The codes below are re-tested in AnywhereCam's cart every morning, at whatever price the store charges that day." Where: Black Friday / Cyber Monday paragraph. The page has no code below it: the opening line says no code was issued or tested, and both rows read "no code applies". Read 15:48 UTC. Fix: drop the sentence on a brand page with no code, or "Dealectric lists no AnywhereCam code; the prices below are re-read on AnywhereCam's store every morning."

**1.2 inconsistent — sale wording.** Quote: "Black Friday: Nothing announced on AnywhereCam's US site when we checked (2026-11-29). Cyber Monday: Black Friday Sale, until Nov 30: $125 off the Eagle 4G Pro, Owl 4G and Eagle WiFi cameras while stock lasts (ended)." Where: same paragraph. One sentence says nothing was announced for Black Friday, the next names a "Black Friday Sale". The store shows no sale today (anywhere.cam, 15:49 UTC), so "(ended)" holds. Fix: "Black Friday and Cyber Monday: AnywhereCam's Black Friday Sale ($125 off the Eagle 4G Pro, Owl 4G and Eagle WiFi) ran until Nov 30 and has ended."

Note (not counted): "ships Dec 20" is today's date plus the store's "Ships in 2 weeks"; it moves a day every day. "pre-order, ships about 2 weeks after ordering" would stay true.

---

## 2. best-triple-screen-laptop-extender-16-inch-1920x1200

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | S11 $399.99 on fopomonitor.com | header | $399.99 (15:49) | correct |
| 2 | S11 $360 through the link, discount already applied | header | checkout with FOPO: −$39.99, $360.00 (15:49) | correct |
| 3 | /go/fopo-s11-… | header, row, fit table | 302 → awin → fopomonitor.com/cart/62712053236082:1?discount=FOPO; variant is the S11 | correct |
| 4 | S11 row $399.99 | table | $399.99 | correct |
| 5 | S11 row $360 through this link | table | $360.00 | correct |
| 6 | S11 product-name link | table | 200, same product | correct |
| 7 | S9G row $399.99 | table | $399.99 (15:49) | correct |
| 8 | S9G $360 through this link | table | FOPO: −$39.99, $360.00 (15:49) | correct |
| 9 | S9G product-name link | table | 200 | correct |
| 10 | /go/fopo-s9g-… | table, fit table | 302 → cart/62712053006706 (S9G) with FOPO | correct |
| 11 | Trio 3 Pro $407.99 on mobilepixels.us | table | $407.99 (15:49); cart $407.99 (16:00) | correct |
| 12 | Trio product-name link | table | 200 | correct |
| 13 | /go/mobile-pixels-trio-3-pro | table, fit table | 302 → CJ → mobilepixels.us/products/trio = merchant_url, "TRIO 3 PRO" | correct |
| 14 | S788 row $499.99 | table | 16inch variant $499.99 (15:49) | correct |
| 15 | S788 $450 through this link | table | FOPO: −$49.99, $450.00 (15:49) | correct |
| 16 | S788 product-name link | table | 200 | correct |
| 17 | /go/fopo-s788-… | table, not recommended | 302 → cart/62934751248754 (16inch / S788) with FOPO | correct |
| 18 | S9G $399.99 ÷ 2 = $200.00 | prose | holds | correct |
| 19 | Trio $407.99 ÷ 2 = $204.00 | prose | holds | correct |
| 20 | S11 $399.99 ÷ 2 = $200.00 | prose | holds | correct |
| 21 | S788 $499.99 ÷ 3 = $166.66 | prose | holds | correct |
| 22 | S788C 16-inch $599.99 ÷ 3 = $200.00 | prose | S788C-16" $599.99 (15:49) | correct |
| 23 | Fit table S11 $399.99 / $360 | fit table | as above | correct |
| 24 | Fit table S9G $399.99 / $360 | fit table | as above | correct |
| 25 | S9G "same … maker price as the S11" | fit table | both $399.99 | correct |
| 26 | Fit table Trio $407.99 | fit table | $407.99 | correct |
| 27 | S788 $499.99 / $450 | not recommended | as above | correct |
| 28 | "$166.66 per screen … less than the S11's $200.00" | not recommended | holds | correct |
| 29 | "S788C 16-inch variant price of $599.99 (read 2026-11-18)" | sources | $599.99 | correct |
| 30 | "Mobile Pixels Trio 3 Pro price of $367.99 at the maker's store (read 2026-11-18)" | sources | $407.99 | wrong |

Checked 30: 29 correct, 1 wrong.

### Findings
**2.1 wrong — price, dated 2026-11-18.** Quote: "Mobile Pixels Trio 3 Pro price of $367.99 at the maker's store (read 2026-11-18)". Where: Sources. Store now: $407.99, "TRIO 3 PRO", variant "Trio 3 Pro (1400p)", compare-at $599.99, https://www.mobilepixels.us/products/trio, read 15:49 UTC (cart 16:00). The table and prose on the same page already say $407.99. Fix: "Mobile Pixels Trio 3 Pro price of $407.99 at the maker's store (read 2026-12-06)".

---

## 3. plug-in-solar-with-battery-for-apartments

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | ALLPOWERS P1800 + 400 W $698 on iallpowers.com | header | $698.00, variant "P1800 + 1x SP037" (15:50) | correct |
| 2 | 5% off a first order by itself ($663.10) | header | checkout, no code: "First Order" −$34.90, $663.10 (15:50) | correct |
| 3 | $628.20 through this link | header | DEALECTRIC10: −$69.80, $628.20; replaces the first-order discount (15:50) | correct |
| 4 | pre-order, ships Dec 7 | header | "PRE-ORDER", "SP-037 · Estimated dispatch: from Dec 7, 2026" (15:50) | correct |
| 5 | /go/allpowers-p1800-sp037-solar-kit | header, short answer, table, fit table | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=/products/…with-400w-solar-panel = merchant_url product | correct |
| 6 | Feeds-the-outlet storage "sold for plug-and-play use only in Utah (EcoFlow STREAM Ultra…)" | short answer | EcoFlow US page: "only available for sale and plug-and-play installation in Utah" (15:53) | correct |
| 7 | "Anker's Solarbank isn't on its US store" | short answer | No Solarbank link on ankersolix.com US; store search shows no Solarbank product (15:53) | correct |
| 8 | ALLPOWERS kit $698 / $628.20 | short answer | as 1, 3 | correct |
| 9 | "for delivery in December" | short answer | dispatch from Dec 7, 2026 | correct |
| 10 | AC180 + 200 W $769 / $730.55 | short answer | $769.00 (15:50); DEALECTRIC −$38.45, $730.55 (15:52) | correct |
| 11 | /go/bluetti-ac180-200w-solar-kit | short answer, table, fit table | 302 → awin → bluettipower.com/cart/45427542491355:1?discount=DEALECTRIC; variant "AC180+200W Solar" | correct |
| 12 | "pre-order whose 200 W panel ships Jan 20, 2027 (read 2026-11-29)" | short answer | "AC180 ships from 12.24. 200W and 350W Solar Panel ships from 1.20." (15:59) | correct |
| 13 | ALLPOWERS row $698 | table | $698.00 | correct |
| 14 | ALLPOWERS row pre-order, ships Dec 7 | table | as 4 | correct |
| 15 | ALLPOWERS row first-order 5% ($663.10) | table | $663.10 | correct |
| 16 | ALLPOWERS row $628.20 through this link | table | $628.20 | correct |
| 17 | ALLPOWERS product-name link | table | 200 | correct |
| 18 | AC180 + 200 W row $769 | table | $769.00 | correct |
| 19 | AC180 + 200 W pre-order, ships Jan 20 | table | panel ships from 1.20 | correct |
| 20 | AC180 + 200 W $730.55 | table | $730.55 | correct |
| 21 | AC180 + 200 W product-name link | table | 200 | correct |
| 22 | "Checked Dec 6: the 200 W solar panel ships Jan 20" | alternative line | 1.20 | correct |
| 23 | "ships sooner (Dec 7): ALLPOWERS P1800 + SP037…" | alternative line | dispatch from Dec 7 | correct |
| 24 | "$628.20 with code DEALECTRIC10" | alternative line | $628.20 | correct |
| 25 | Elite 200 V2 + 2× 200 W $1,499 | table | $1,499.00 (15:50) | correct |
| 26 | pre-order, ships Jan 19 | table | "Elite 200 V2 is expected to ship in early January…"; variant note "*200W panel ships from 1.19" (15:51) | correct |
| 27 | $1,424.05 through this link | table | DEALECTRIC −$74.95, $1,424.05 (15:52) | correct |
| 28 | product-name link | table | 200 | correct |
| 29 | /go/bluetti-elite-200-v2-2x200w-solar-kit | table, fit table | 302 → cart/46252055363803 ("Elite 200 V2+2*200W Solar") with DEALECTRIC | correct |
| 30 | "Checked Dec 6: the 200 W panel ships Jan 19" | alternative line | 1.19 | correct |
| 31 | Growatt INFINITY 2000 PRO + 3 × 200 W "ships now" | alternative line | available, no ship notice (15:52) | correct |
| 32 | Growatt + 3 × 200 W $1,349 | alternative line | $1,349.00; cart $1,349.00 (15:52) | correct |
| 33 | /go/growatt-infinity-2000-pro-3x200w-solar-kit | alternative line | 302 → awin → growattportable.com/…?variant=46405190582459 = merchant_url, "+ 3*200W Solar Panel" | correct |
| 34 | AC180 + 2× 200 W $1,232 | table | $1,232.00 (15:50) | correct |
| 35 | pre-order, ships Jan 20 | table | panels ship from 1.20 (15:59) | correct |
| 36 | $1,170.40 through this link | table | DEALECTRIC −$61.60, $1,170.40 (15:52) | correct |
| 37 | product-name link | table | 200 | correct |
| 38 | /go/bluetti-ac180-2x200w-solar-kit | table | 302 → cart/45791800885467 ("AC180+2*200W Solar") with DEALECTRIC | correct |
| 39 | Elite 200 V2 + 200 W $1,199 | table | $1,199.00 (15:50) | correct |
| 40 | pre-order, ships Jan 19 | table | "*200W panel ships from 1.19" (15:51) | correct |
| 41 | $1,139.05 through this link | table | DEALECTRIC −$59.95, $1,139.05 (15:52) | correct |
| 42 | product-name link | table | 200 | correct |
| 43 | /go/bluetti-elite-200-v2-200w-solar-kit | table | 302 → cart/46645791162587 ("Elite 200 V2+200W Solar") with DEALECTRIC | correct |
| 44 | "Checked Dec 6: the 200 W panel ships Jan 19" | alternative line | 1.19 | correct |
| 45 | Growatt + 1× 200 W "ships now" | alternative line | available, no ship notice | correct |
| 46 | "$151 less, $1,048" | alternative line | $1,048.00; 1,199 − 1,048 = 151 | correct |
| 47 | /go/growatt-infinity-2000-pro-1-200-w-solar-panel | alternative line | 302 → …?variant=46404481253563 = merchant_url, "+ 1*200W Solar Panel" | correct |
| 48 | AC180 + 200 W $769 ÷ 1,152 = $0.67/Wh | prose | holds | correct |
| 49 | Elite + 200 W $1,199 ÷ 2,073.6 = $0.58/Wh | prose | holds | correct |
| 50 | Elite + 2× 200 W $1,499 ÷ 2,073.6 = $0.72/Wh | prose | holds | correct |
| 51 | P1800 + 400 W $698 ÷ 1,024 = $0.68/Wh | prose | holds | correct |
| 52 | AC180 + 2× 200 W $1,232 ÷ 1,152 = $1.07/Wh | prose | holds | correct |
| 53 | Fit row 1: ALLPOWERS $698 / $628.20 | fit table | as above | correct |
| 54 | Fit row 1: "for delivery in December" | fit table | dispatch from Dec 7 | correct |
| 55 | Fit row 1: AC180 + 200 W $769 / $730.55 | fit table | as above | correct |
| 56 | Fit row 1: "the 200 W panel ships Jan 20, 2027, read 2026-11-29" | fit table | 1.20 | correct |
| 57 | Fit row 2: ALLPOWERS $698 / $628.20 | fit table | as above | correct |
| 58 | Fit row 2: "its 400 W panel ships Dec 7, 2026, read 2026-12-02" | fit table | Dec 7, 2026 | correct |
| 59 | Fit row 2: AC180 + 2× 200 W "200 W panels ship Jan 20, 2027" | fit table | 1.20 | correct |
| 60 | Fit row 3: Elite + 2× 200 W $1,499 / $1,424.05 | fit table | as above | correct |
| 61 | Fit row 3: pre-order, ships Jan 19 | fit table | 1.19 | correct |
| 62 | EcoFlow STREAM Ultra "Utah only (product page)" | availability table | as 6 | correct |
| 63 | "Utah and Maryland (EcoFlow tracker)" | availability table | tracker: "currently available for plug-and-play installation in Utah and Maryland" (16:01) | correct |
| 64 | Anker SOLIX Solarbank "Not on Anker's US SOLIX store" | availability table | as 7 | correct |
| 65 | Zendure SolarFlow Kit (US) $3,932 | availability table | $3,932.00 (15:52) | correct |
| 66 | Zendure "sold out" | availability table | "Sold Out", available false | correct |
| 67 | BLUETTI kits pre-orders, panels shipping Jan 19–20, 2027 | availability table | 1.19 (Elite kits), 1.20 (AC180 kits) | correct |
| 68 | ALLPOWERS kit pre-order, panel ships Dec 7, 2026 | availability table | Dec 7, 2026 | correct |
| 69 | "The BLUETTI Elite 200 V2 + 200 W kit is the cheapest per Wh here ($0.58)" | not recommended | Growatt INFINITY 2000 PRO + 1× 200 W, named in this page's table: $1,048 ÷ 2,048 Wh = $0.51/Wh | wrong |
| 70 | "For $300 more, the 2× 200 W version" | not recommended | 1,499 − 1,199 = 300 | correct |
| 71 | "its pair of 200 W panels ships Jan 19, 2027, read 2026-12-03" | not recommended | 1.19 | correct |
| 72 | AC180 kit prices $769 / $1,232 | sources | hold | correct |
| 73 | Elite + 200 W $1,199 | sources | holds | correct |
| 74 | Elite + 2× 200 W $1,499 | sources | holds | correct |
| 75 | ALLPOWERS $698, pre-order, panel ships Dec 7, 2026 | sources | holds | correct |
| 76 | Zendure $3,932, sold out | sources | holds | correct |
| 77 | "Anker SOLIX US store menu lists no Solarbank" | sources | holds | correct |
| 78 | EcoFlow "Utah-only sale" | sources | holds | correct |

Checked 78: 77 correct, 1 wrong.

### Findings
**3.1 wrong — superlative.** Quote: "The BLUETTI Elite 200 V2 + 200 W kit is the cheapest per Wh here ($0.58)". Where: Not recommended. Counterexample on the same page: the alternative line under that kit's own row names the Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit, 2,048 Wh, $1,048, ships now. Store: $1,048.00, variant "INFINITY 2000 PRO + 1*200W Solar Panel", available, https://growattportable.com/products/growatt-infinity-2000-pro-portable-power-station?variant=46404481253563, read 15:52 UTC. $1,048 ÷ 2,048 = $0.51/Wh, below $0.58. Fix: "The BLUETTI Elite 200 V2 + 200 W kit is the cheapest per Wh of the five kits in the table ($0.58; the Growatt alternative listed under its row is $0.51)".

Note (not counted): BLUETTI's Elite 200 V2 kit pages do not use the word "pre-order"; the button reads "Buy Now" and the notices are "expected to ship in early January" and "*200W panel ships from 1.19". The ship dates on the page are right.

---

## 4. bluetti-fridgepower-2-pack

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Title "$1,709.05 with code DEALECTRIC" | title | checkout $1,709.05 (15:52) | correct |
| 2 | $1,799 on bluettipower.com | where-to-buy line | "FridgePower × 2" $1,799.00 (15:50) | correct |
| 3 | $1,709.05, 5% off, saves $89.95, applied by the link | where-to-buy line | DEALECTRIC −$89.95, $1,709.05 (15:52) | correct |
| 4 | sold and shipped by BLUETTI | where-to-buy line | BLUETTI-US store checkout | correct |
| 5 | /go/bluetti-fridgepower-2-pack | where-to-buy, buy lines | 302 → awin → bluettipower.com/cart/48963182133467:1?discount=DEALECTRIC; variant "FridgePower × 2" of /products/fridgepower-2 | correct |
| 6 | "Saving on this product: $89.95" | code box | −$89.95 | correct |
| 7 | "Store price $1,799 …; $1,709.05 after the code" | code box | holds | correct |
| 8 | "took $89.95 off this product at $1,799" | code box | holds | correct |
| 9 | "Pre-order …: BLUETTI dispatches from late February 2027" | stock line | "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST)." (15:58) | correct |
| 10 | "Checked Nov 26: ships Jan 11." | alternative line | late February | wrong |
| 11 | Growatt INFINITY 2000 PRO "ships now" | alternative line | available, no ship notice (15:52) | correct |
| 12 | Growatt "$799" | alternative line | $799.00 each; cart $799.00 (15:52) | correct |
| 13 | /go/growatt-infinity-2000-pro | alternative line | 302 → awin → growattportable.com/products/growatt-infinity-2000-pro-portable-power-station = merchant_url | correct |
| 14 | "opens BLUETTI's official US checkout with the … Pack in the cart and code DEALECTRIC already applied" | buy line | checkout line "FridgePower × 2", DEALECTRIC applied | correct |
| 15 | "pre-order; the page says ships late February" | caveats | holds | correct |
| 16 | "two FridgePower units ($949 each) came to $1,898" | caveats | FridgePower $949.00 (15:58) | correct |
| 17 | "at the bundle's $1,799 …, it saves $99" | caveats | 1,898 − 1,799 = 99 | correct |

Checked 17: 16 correct, 1 wrong.

### Findings
**4.1 wrong — ship date, dated Nov 26 (also contradicts the line above it).** Quote: "Checked Nov 26: ships Jan 11. Close match that ships now: Growatt INFINITY 2000 PRO Portable Power Station, 2,048 Wh LiFePO4 and 2,400 W each; buy two, $799". Where: alternative line under the code box. Store now: "The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST).", https://www.bluettipower.com/products/fridgepower-2, read 15:58 UTC. The page's own stock line and caveat, both dated 2026-12-06, say late February. Fix: "Checked Dec 6: ships late February. Close match that ships now: Growatt INFINITY 2000 PRO Portable Power Station, 2,048 Wh LiFePO4 and 2,400 W each; $799 each, $1,598 for two". The current "buy two, $799" can be read as $799 for the pair; one unit is $799.00.

Note (not counted): the store page /products/fridgepower-2 opens on "FridgePower+Display 1" at $999.00; the buy link is a cart link for the 2-pack variant, so it lands right.

---

## 5. best-solar-and-wind-generator

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | L3600 $1,499.99 on naturesgenerator.com | header | $1,499.99, regular $1,999.99, Add to cart (15:54) | correct |
| 2 | $1,425 with code DEALECTRIC5 at checkout | header | DEALECTRIC5 −$74.99, $1,425.00 (15:56) | correct |
| 3 | /go/natures-generator-l3600-expandable-power-station | header, table | 302 → awin → naturesgenerator.com/products/lithium-3600-power-station = merchant_url | correct |
| 4 | L3600 row $1,499.99 | table | holds | correct |
| 5 | L3600 row $1,425 | table | holds | correct |
| 6 | L3600 product-name link | table | 200 | correct |
| 7 | L6000 row $2,399.99 | table | $2,399.99, Add to cart (15:54) | correct |
| 8 | L6000 $2,280 | table | DEALECTRIC5 −$119.99, $2,280.00 (15:56) | correct |
| 9 | L6000 product-name link | table | 200 | correct |
| 10 | /go/natures-generator-l6000-expandable-power-station | table, fit table | 302 → …/products/lithium-6000-power-station = merchant_url | correct |
| 11 | MyGrid 10K Gen 2 "$5,599.99 (maker, 2026-11-14)" | table | Station alone $6,299.99 (regular $6,999.99), ships around mid February 2027 (15:56; cart 16:00) | wrong |
| 12 | MyGrid link (name and "Nature's Generator's page", same URL) | table | Lands on the solar-and-wind bundles: $10,749.99 and $15,949.99; the station alone is sold on another page | internally inconsistent |
| 13 | Elite 200 V2 $949 | table | $949.00 (15:50) | correct |
| 14 | "BLUETTI expects orders placed since Nov. 17 to ship in early January" | table | "expected to ship in early January for orders placed on or after Nov. 17 (PST)" (15:51) | correct |
| 15 | $901.55 through this link | table | DEALECTRIC −$47.45, $901.55 (15:52) | correct |
| 16 | Elite 200 V2 product-name link | table | 200 | correct |
| 17 | /go/bluetti-elite-200-v2 | table, fit table | 302 → cart/46252054544603 (Elite 200 V2) with DEALECTRIC | correct |
| 18 | "Checked Dec 6: ships early January" | alternative line | holds | correct |
| 19 | Growatt INFINITY 2000 PRO "ships now" | alternative line | available, no ship notice (15:52) | correct |
| 20 | Growatt $799 | alternative line | $799.00 | correct |
| 21 | /go/growatt-infinity-2000-pro | alternative line | 302 → merchant_url | correct |
| 22 | WindSoleil kit "$1,950 (… on sale, regular $2,100)" | table | Sale Price $1,950.00, was $2,100.00, InStock (15:56) | correct |
| 23 | WindSoleil link | table | kit page, "Add To Cart" | correct |
| 24 | Elite 200 V2 0.46 (949 ÷ 2,073.6) | prose | holds | correct |
| 25 | L3600 0.49 (1,499.99 ÷ 3,072) | prose | holds | correct |
| 26 | "MyGrid 10K Gen 2: 0.53 (5,599.99 ÷ 10,496)" | prose | 6,299.99 ÷ 10,496 = 0.60 | wrong |
| 27 | L6000 0.62 (2,399.99 ÷ 3,840) | prose | holds | correct |
| 28 | WindSoleil 0.81 (1,950 ÷ 2,400) | prose | holds | correct |
| 29 | L3600 "Lowest cost per Wh of any unit here with a wind input" | fit table | 0.49 vs 0.60, 0.62, 0.81 | correct |
| 30 | L6000 $2,399.99 / $2,280 with DEALECTRIC5 | fit table | holds | correct |
| 31 | Elite 200 V2 $949 / $901.55 | fit table | holds | correct |
| 32 | Elite ships early January | fit table | holds | correct |
| 33 | Elite 200 V2 "the lowest price here" | fit table | Growatt INFINITY 2000 PRO, named in this page's table, $799.00 | wrong |
| 34 | L3600 Power Pod 1,299.99 | prose | $1,299.99 (15:56) | correct |
| 35 | 150 W turbine 549.99 | prose | $549.99 (15:54) | correct |
| 36 | /go/natures-generator-150w-wind-turbine | prose | 302 → …/products/natures-generator-wind-turbine = merchant_url | correct |
| 37 | Turbine "in stock …, with shipping in mid-December 2026" | prose | Add to cart; "orders are expected to ship around mid December 2026" (15:54) | correct |
| 38 | "turbines ship separately from the power station" | prose | bundle pages: "The wind turbine will ship separately in Mid December 2026" (15:55) | correct |
| 39 | "Every L3600 and L6000 solar-and-wind bundle showed sold out on 2026-11-14." | prose | All five bundles orderable (15:55; carts 16:00) | wrong |
| 40 | WindSoleil kit "costs 1,950" | not recommended | holds | correct |
| 41 | "Elite 200 V2 (949) … L3600 (1,499.99)" | not recommended | hold | correct |
| 42 | "Power Pod 1,299.99, 150 W turbine 549.99" | sources | hold | correct |
| 43 | L3600 "bundles sold out … (read 2026-11-14)" | sources | L3600 bundles orderable | wrong |
| 44 | "L3600 1,499.99 (read 2026-12-01)" | sources | holds | correct |
| 45 | "150 W turbine in stock, ships mid-December 2026" | sources | holds | correct |
| 46 | "L6000: 2,399.99 for the power station alone" | sources | holds | correct |
| 47 | L6000 "solar-and-wind bundles sold out (read 2026-11-14)" | sources | L6000 bundles orderable | wrong |
| 48 | "MyGrid 10K Gen 2: 5,599.99 for the power station alone" | sources | $6,299.99 | wrong |
| 49 | "BLUETTI Elite 200 V2: 949 for the station alone" | sources | holds | correct |
| 50 | "WindSoleil kit: 1,950 sale price" | sources | holds | correct |
| 51 | "The Nature's Generator prices are for the power station alone. Their turbines cost extra." | prose | station variants; turbine $549.99 | correct |

Checked 51: 43 correct, 7 wrong, 1 inconsistent.

### Findings
**5.1 wrong — price, dated 2026-11-14.** Quote: "$5,599.99 (maker, 2026-11-14)". Where: table row "Nature's Generator MyGrid 10K Gen 2". Store now: "MyGrid 10K Gen 2 Whole Home Generator", variant "MyGrid 10K Gen 2", sale price $6,299.99, regular $6,999.99, Add to cart, "Shipping Notice: Due to high demand, orders are expected to ship around mid February 2027", https://www.naturesgenerator.com/products/mygrid-10k-whole-home-generator, read 15:56 UTC (cart $6,299.99 at 16:00). Fix: "$6,299.99 (maker, 2026-12-06; ships around mid-February 2027)".

**5.2 inconsistent — link.** Quote: "Nature's Generator's page" (and the row's name link), both https://www.naturesgenerator.com/products/mygrid-10k-solar-and-wind-generator-for-home. Where: same table row. That page sells only bundles: "MyGrid 10K Gen 2 + 8x 440W Rigid Solar + 350W Wind" $10,749.99 and "+ Solar Battery + 12x 440W Rigid Solar + 350W Wind" $15,949.99, ships around mid February 2027 (read 15:55 UTC). The row's price is for the station alone, which is sold at /products/mygrid-10k-whole-home-generator. Fix: link the row to https://www.naturesgenerator.com/products/mygrid-10k-whole-home-generator, or keep the link and quote the bundle: "from $10,749.99 with 8 × 440 W panels and the 350 W turbine".

**5.3 wrong — arithmetic on a stale price.** Quote: "MyGrid 10K Gen 2: 0.53 (5,599.99 ÷ 10,496)". Where: cost-per-Wh list. With $6,299.99 it is 0.60. Read 15:56 UTC. Fix: "MyGrid 10K Gen 2: 0.60 (6,299.99 ÷ 10,496)", and move the read date for this row to 2026-12-06. The order of the list is unchanged.

**5.4 wrong — superlative.** Quote: "Solar only, 2,600 W, the lowest price here". Where: fit table, row "Home backup on a site averaging under 9 mph of wind". Counterexample on the same page: the alternative line under the Elite 200 V2's row names the Growatt INFINITY 2000 PRO at $799. Store: $799.00, available, https://www.growattportable.com/products/growatt-infinity-2000-pro-portable-power-station, read 15:52 UTC. Fix: "Solar only, 2,600 W, the lowest price of the five models in the table".

**5.5 wrong — stock, dated 2026-11-14.** Quote: "Every L3600 and L6000 solar-and-wind bundle showed sold out on 2026-11-14." Where: prose, "The turbine and the site". Store now: all three L3600 bundles ($2,539.99, $3,129.99, $5,229.99) and both L6000 bundles ($4,029.99, $6,729.99) are available with an active Add to cart; each went into a cart. Notice on both pages: "All other items will ship promptly. The wind turbine will ship separately in Mid December 2026 due to high demand." https://www.naturesgenerator.com/products/lithium-3600-solar-and-wind-generator and …/lithium-6000-solar-and-wind-generator, read 15:55 UTC (carts 16:00). Fix: "The L3600 and L6000 solar-and-wind bundles were orderable on 2026-12-06 (L3600 from $2,539.99, L6000 from $4,029.99); the turbine ships separately in mid-December 2026."

**5.6 wrong — stock in Sources, dated 2026-11-14.** Quote: "bundles sold out; turbines ship separately (read 2026-11-14)". Where: Sources, the L3600 product-page line. Store: as 5.5. Fix: "bundles orderable from $2,539.99 (read 2026-12-06); turbines ship separately".

**5.7 wrong — stock in Sources, dated 2026-11-14.** Quote: "solar-and-wind bundles sold out (read 2026-11-14)". Where: Sources, the L6000 line. Store: as 5.5. Fix: "solar-and-wind bundles orderable from $4,029.99 (read 2026-12-06)".

**5.8 wrong — price in Sources, dated 2026-11-14.** Quote: "MyGrid 10K Gen 2: 5,599.99 for the power station alone; bundles include a 350 W turbine (read 2026-11-14)". Where: Sources. Store: as 5.1. Fix: "MyGrid 10K Gen 2: 6,299.99 for the power station alone (read 2026-12-06, https://www.naturesgenerator.com/products/mygrid-10k-whole-home-generator); bundles include a 350 W turbine".

Note (not counted, spec): the 150 W turbine's product page now lists "Lithium 6000W ✔ Adapter required" in its compatibility chart; the page says the maker's documents disagree on whether the L6000 takes it.

---

## 6. imalent-ms32

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Title "$689.96 with code DZYJ10YHM" | title | checkout $689.96 (15:56) | correct |
| 2 | "Code DZYJ10YHM: $59.99 off at IMALENT" | code heading | −$59.99 | correct |
| 3 | "Code: DZYJ10YHM — 10% off IMALENT flashlights." | code box | $59.99 on $749.95 is 8.0%; SR16: $29.59 on $369.95, also 8.0% | wrong |
| 4 | Store price $749.95 | code box | MS32 $749.95, MS32W $749.95, Add To Cart (15:56) | correct |
| 5 | $689.96 after the code | code box | $689.96 | correct |
| 6 | "took $59.99 off this product at $749.95" | code box | holds | correct |
| 7 | /go/imalent-ms32 | buy lines | 302 → awin → imalentstore.com/products/imalent-ms32-200000-lumen-flashlight = merchant_url | correct |
| 8 | "listed an 'MS32 2nd grade' unit at $599.96 on 2026-11-17" | caveats | No MS32 2nd-grade listing in the store today | wrong |

Checked 8: 6 correct, 2 wrong.

### Findings
**6.1 wrong — code terms (and inconsistent with the saving on the same page).** Quote: "Code: DZYJ10YHM — 10% off IMALENT flashlights." Where: code box. Store: the checkout takes $59.99 off the MS32 at $749.95 (total $689.96), which is 8.0%; 10% would be $75.00 off, $674.95. The same code on the SR16 took $29.59 off $369.95, also 8.0%. https://www.imalentstore.com/cart/40739652763730:1?discount=DZYJ10YHM, read 15:56 UTC. The dollar saving and after-code price on the page are right. Fix: "Code: DZYJ10YHM — 8% off IMALENT flashlights in the cart ($59.99 off the MS32)".

**6.2 wrong — listing gone, dated 2026-11-17.** Quote: "The same store listed an 'MS32 2nd grade' unit at $599.96 on 2026-11-17 without saying what '2nd grade' means." Where: Caveats. Store now: the "2nd grade products" collection holds one product, "SR32 2nd grade products" at $577.95, sold out; the full catalog (69 products) has no MS32 2nd-grade listing. https://www.imalentstore.com/collections/2nd-grade-products, read 15:57 UTC. Fix: remove the caveat, or "IMALENT's store sells '2nd grade' units from time to time without saying what the grade means; none of the MS32 was listed on 2026-12-06."

---

## 7. sirui-astra-50mm-t1-8-1-33x-af-anamorphic

| # | Claim | Where | Store value (UTC) | Verdict |
|---|---|---|---|---|
| 1 | Title "$702.98 with code AFFSRBFBO" | title | checkout $702.98 (15:58) | correct |
| 2 | "Code AFFSRBFBO: $61.12 off" | code heading | −$61.12 | correct |
| 3 | "8% off SIRUI products sitewide" | code box | 61.12 ÷ 764.10 = 8.0% | correct |
| 4 | Store price $764.10 | code box | 50mm variants $764.10, compare-at $849.00, available (15:57) | correct |
| 5 | $702.98 after the code | code box | $702.98 | correct |
| 6 | "took $61.12 off this product at $764.10" | code box | holds | correct |
| 7 | /go/sirui-astra-50mm-t1-8-1-33x-af-anamorphic | buy lines | 302 → awin → store.sirui.com/products/sirui-astra-series-1-33x-full-frame-auto-focus-anamorphic-cine-lens = merchant_url; opens on 50mm / Neutral / E | correct |
| 8 | "the cheapest one with AF on sale today" | summary | No cheaper full-frame AF anamorphic on the page or in offers.json (the other two anamorphics there are manual); the 75mm and 100mm in the same listing cost the same $764.10. Wider market not surveyed | correct |
| 9 | "Four times the price of the manual 50mm 1.33x" | caveats | manual 50mm F1.8 1.33x $199.00; 764.10 ÷ 199 = 3.8 | correct |

Checked 9: 9 correct.

No findings.

---

```json
{"pages": [
  {"page": "anywherecam-discount-codes", "checked": 14, "correct": 12, "wrong": 0, "inconsistent": 2, "cnv": 0, "pick": 0},
  {"page": "best-triple-screen-laptop-extender-16-inch-1920x1200", "checked": 30, "correct": 29, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "plug-in-solar-with-battery-for-apartments", "checked": 78, "correct": 77, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "bluetti-fridgepower-2-pack", "checked": 17, "correct": 16, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "best-solar-and-wind-generator", "checked": 51, "correct": 43, "wrong": 7, "inconsistent": 1, "cnv": 0, "pick": 0},
  {"page": "imalent-ms32", "checked": 8, "correct": 6, "wrong": 2, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "sirui-astra-50mm-t1-8-1-33x-af-anamorphic", "checked": 9, "correct": 9, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0}
 ],
 "findings": [
  {"page": "anywherecam-discount-codes", "verdict": "inconsistent", "where": "Black Friday / Cyber Monday paragraph", "quote": "The codes below are re-tested in AnywhereCam's cart every morning, at whatever price the store charges that day.", "store": "The page lists no code: its opening line says none was issued or tested and both table rows read 'no code applies'. anywhere.cam shows no code or sale.", "read_utc": "15:48", "fix": "Dealectric lists no AnywhereCam code; the prices below are re-read on AnywhereCam's store every morning."},
  {"page": "anywherecam-discount-codes", "verdict": "inconsistent", "where": "Black Friday / Cyber Monday paragraph", "quote": "Black Friday: Nothing announced on AnywhereCam's US site when we checked (2026-11-29). Cyber Monday: Black Friday Sale, until Nov 30: $125 off the Eagle 4G Pro, Owl 4G and Eagle WiFi cameras while stock lasts (ended).", "store": "One sentence says nothing was announced for Black Friday, the next names a 'Black Friday Sale'. No sale on https://anywhere.cam today; Eagle 4G Pro $299.00.", "read_utc": "15:49", "fix": "Black Friday and Cyber Monday: AnywhereCam's Black Friday Sale ($125 off the Eagle 4G Pro, Owl 4G and Eagle WiFi) ran until Nov 30 and has ended."},
  {"page": "best-triple-screen-laptop-extender-16-inch-1920x1200", "verdict": "wrong", "where": "sources", "quote": "Mobile Pixels Trio 3 Pro price of $367.99 at the maker's store (read 2026-11-18)", "store": "$407.99, TRIO 3 PRO, variant 'Trio 3 Pro (1400p)', sold by Mobile Pixels, https://www.mobilepixels.us/products/trio; the page's own table says $407.99", "read_utc": "15:49", "fix": "Mobile Pixels Trio 3 Pro price of $407.99 at the maker's store (read 2026-12-06)"},
  {"page": "plug-in-solar-with-battery-for-apartments", "verdict": "wrong", "where": "prose, Not recommended", "quote": "The BLUETTI Elite 200 V2 + 200 W kit is the cheapest per Wh here ($0.58)", "store": "Counterexample named in this page's table: Growatt INFINITY 2000 PRO + 1x 200 W Solar Panel Kit, $1,048.00 for 2,048 Wh = $0.51/Wh, available, sold by Growatt, https://growattportable.com/products/growatt-infinity-2000-pro-portable-power-station?variant=46404481253563", "read_utc": "15:52", "fix": "The BLUETTI Elite 200 V2 + 200 W kit is the cheapest per Wh of the five kits in the table ($0.58; the Growatt alternative listed under its row is $0.51)"},
  {"page": "bluetti-fridgepower-2-pack", "verdict": "wrong", "where": "alternative line under the code box", "quote": "Checked Nov 26: ships Jan 11.", "store": "'The FridgePower is expected to ship in late February for orders placed on or after Nov. 30 (PST).' BLUETTI US, FridgePower x 2 $1,799.00, https://www.bluettipower.com/products/fridgepower-2; the page's own stock line and caveat say late February. 'buy two, $799' in the same line: the Growatt is $799.00 each.", "read_utc": "15:58", "fix": "Checked Dec 6: ships late February. Close match that ships now: Growatt INFINITY 2000 PRO Portable Power Station, 2,048 Wh LiFePO4 and 2,400 W each; $799 each, $1,598 for two"},
  {"page": "best-solar-and-wind-generator", "verdict": "wrong", "where": "table row, Nature's Generator MyGrid 10K Gen 2, Price", "quote": "$5,599.99 (maker, 2026-11-14)", "store": "MyGrid 10K Gen 2 Whole Home Generator, variant 'MyGrid 10K Gen 2': sale price $6,299.99, regular $6,999.99, Add to cart, 'orders are expected to ship around mid February 2027', sold by Nature's Generator, https://www.naturesgenerator.com/products/mygrid-10k-whole-home-generator", "read_utc": "15:56", "fix": "$6,299.99 (maker, 2026-12-06; ships around mid-February 2027)"},
  {"page": "best-solar-and-wind-generator", "verdict": "inconsistent", "where": "table row, Nature's Generator MyGrid 10K Gen 2, name link and Buy cell", "quote": "Nature's Generator's page", "store": "https://www.naturesgenerator.com/products/mygrid-10k-solar-and-wind-generator-for-home sells only bundles ($10,749.99 with 8x 440W panels + 350W wind; $15,949.99 with Solar Battery + 12x 440W + 350W wind), shipping around mid February 2027; the station alone that the row prices is at /products/mygrid-10k-whole-home-generator", "read_utc": "15:55", "fix": "Link the row to https://www.naturesgenerator.com/products/mygrid-10k-whole-home-generator, or keep the link and quote the bundle price: from $10,749.99 with 8 x 440 W panels and the 350 W turbine"},
  {"page": "best-solar-and-wind-generator", "verdict": "wrong", "where": "prose, cost per stored watt-hour list", "quote": "MyGrid 10K Gen 2: 0.53 (5,599.99 ÷ 10,496)", "store": "Station alone is $6,299.99 at Nature's Generator, so 6,299.99 / 10,496 = 0.60; https://www.naturesgenerator.com/products/mygrid-10k-whole-home-generator", "read_utc": "15:56", "fix": "MyGrid 10K Gen 2: 0.60 (6,299.99 ÷ 10,496), read 2026-12-06"},
  {"page": "best-solar-and-wind-generator", "verdict": "wrong", "where": "fit table, row 'Home backup on a site averaging under 9 mph of wind'", "quote": "Solar only, 2,600 W, the lowest price here", "store": "Counterexample named in this page's table (alternative line under the Elite 200 V2 row): Growatt INFINITY 2000 PRO $799.00, available, sold by Growatt, https://www.growattportable.com/products/growatt-infinity-2000-pro-portable-power-station; Elite 200 V2 is $949.00", "read_utc": "15:52", "fix": "Solar only, 2,600 W, the lowest price of the five models in the table"},
  {"page": "best-solar-and-wind-generator", "verdict": "wrong", "where": "prose, The turbine and the site", "quote": "Every L3600 and L6000 solar-and-wind bundle showed sold out on 2026-11-14.", "store": "All five bundles available with an active Add to cart and accepted in a cart: L3600 bundles $2,539.99, $3,129.99, $5,229.99 (https://www.naturesgenerator.com/products/lithium-3600-solar-and-wind-generator); L6000 bundles $4,029.99, $6,729.99 (https://www.naturesgenerator.com/products/lithium-6000-solar-and-wind-generator). Notice: 'The wind turbine will ship separately in Mid December 2026 due to high demand.'", "read_utc": "15:55", "fix": "The L3600 and L6000 solar-and-wind bundles were orderable on 2026-12-06 (L3600 from $2,539.99, L6000 from $4,029.99); the turbine ships separately in mid-December 2026."},
  {"page": "best-solar-and-wind-generator", "verdict": "wrong", "where": "sources, L3600 product-page line", "quote": "bundles sold out; turbines ship separately (read 2026-11-14)", "store": "L3600 solar-and-wind bundles orderable from $2,539.99, https://www.naturesgenerator.com/products/lithium-3600-solar-and-wind-generator", "read_utc": "15:55", "fix": "bundles orderable from $2,539.99 (read 2026-12-06); turbines ship separately"},
  {"page": "best-solar-and-wind-generator", "verdict": "wrong", "where": "sources, L6000 line", "quote": "solar-and-wind bundles sold out (read 2026-11-14)", "store": "L6000 solar-and-wind bundles orderable from $4,029.99, https://www.naturesgenerator.com/products/lithium-6000-solar-and-wind-generator", "read_utc": "15:55", "fix": "solar-and-wind bundles orderable from $4,029.99 (read 2026-12-06)"},
  {"page": "best-solar-and-wind-generator", "verdict": "wrong", "where": "sources, MyGrid 10K Gen 2 line", "quote": "MyGrid 10K Gen 2: 5,599.99 for the power station alone; bundles include a 350 W turbine (read 2026-11-14)", "store": "Station alone $6,299.99 (regular $6,999.99), Nature's Generator, https://www.naturesgenerator.com/products/mygrid-10k-whole-home-generator", "read_utc": "15:56", "fix": "MyGrid 10K Gen 2: 6,299.99 for the power station alone (read 2026-12-06); bundles include a 350 W turbine"},
  {"page": "imalent-ms32", "verdict": "wrong", "where": "code box", "quote": "Code: DZYJ10YHM — 10% off IMALENT flashlights.", "store": "IMALENT checkout takes $59.99 off the MS32 at $749.95 (total $689.96) = 8.0%; on the SR16, $29.59 off $369.95 = 8.0%. 10% would be $75.00 off. https://www.imalentstore.com/cart/40739652763730:1?discount=DZYJ10YHM", "read_utc": "15:56", "fix": "Code: DZYJ10YHM — 8% off IMALENT flashlights in the cart ($59.99 off the MS32)"},
  {"page": "imalent-ms32", "verdict": "wrong", "where": "caveats", "quote": "The same store listed an 'MS32 2nd grade' unit at $599.96 on 2026-11-17 without saying what '2nd grade' means.", "store": "No MS32 2nd-grade listing today: the collection holds only 'SR32 2nd grade products' at $577.95, sold out, and the 69-product catalog has no MS32 2nd-grade item. https://www.imalentstore.com/collections/2nd-grade-products", "read_utc": "15:57", "fix": "IMALENT's store sells '2nd grade' units from time to time without saying what the grade means; none of the MS32 was listed on 2026-12-06."}
 ]}
```
