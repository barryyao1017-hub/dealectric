# Blind audit a1 — live dealectric.com pages

Auditor a1. Pages fetched with curl 2026-12-17 01:17 UTC; stores read 01:17–01:31 UTC (2026-12-16 evening US time).
Store reads: curl where it answered (BLUETTI); LiTime, Vatrer, UGREEN answered curl with 429, so those and Amazon, ALLPOWERS, GardePro, Anker SOLIX were read in background tabs of the agent's Chrome (US view, USD confirmed via `Shopify.currency`/`Shopify.country` on each Shopify store; Amazon delivering to a US ZIP). Code tests ran in a fresh isolated browser context (no inherited cart or code), except BLUETTI where the code was in the cart URL. No /go/ link was opened: each was asked for its 302 only with the linkcheck-bot user agent, the store URL taken out of the Location and read directly. Scratch files: `a1-work/`.

Totals: 75 claims checked, 66 correct, 5 wrong, 2 internally inconsistent, 2 could not verify, 0 pick problems.

---

## 1. bluetti-elite-200-v2-coupon-code

| # | Claim | Where | Store value (01:17–01:22 UTC) | Verdict |
|---|---|---|---|---|
| 1 | Elite 200 V2 is $949 at BLUETTI | title, short answer, table row 1 | $949.00 (variant 46252054544603, `.js` and rendered page) | correct |
| 2 | $901.55 after the code; cart took $47.45 off | title, short answer, prose, row 1 | checkout: `DEALECTRIC (-$47.45)`, discounted price $901.55 | correct |
| 3 | Code DEALECTRIC, 5% off, passes in BLUETTI's cart | short answer | accepted on the station and on the Charger 1 bundle | correct |
| 4 | Elite 200 V2 is a pre-order that ships Jan 20, 2027 | short answer, row 1 | "The Elite 200 V2 is expected to ship on January 20 for orders placed on or after Dec. 13 (PST)." | correct |
| 5 | BLUETTI's Christmas Power Sale (Dec 6–19) | prose | home page: "Christmas Power Sale … Dec.6–19 (PST)" | correct |
| 6 | Charger 1 bundle $1,099 | row 2 | $1,099.00 (46252054347995) | correct |
| 7 | Charger 1 bundle ships Jan 20, 2027 | row 2 | station notice Jan 20; no later part notice | correct |
| 8 | Charger 1 bundle $1,044.05 with DEALECTRIC | row 2 | checkout: `DEALECTRIC (-$54.95)`, $1,044.05 | correct |
| 9 | 200 W kit $1,199 | row 3 | $1,199.00 (46645791162587) | correct |
| 10 | 200 W kit ships Jan 25, 2027 | row 3 | option footnote "*200W panel ships from 1.25" | correct |
| 11 | 200 W kit $1,139.05 after code | row 3 | 5% of $1,199 = $59.95 → $1,139.05 (arithmetic) | correct |
| 12 | Charger 2 bundle $1,299 | row 4 | $1,299.00 (48105312321755) | correct |
| 13 | Charger 2 bundle ships Jan 20, 2027 | row 4 | station notice Jan 20; no part footnote | correct |
| 14 | Charger 2 bundle $1,234.05 after code | row 4 | $64.95 off → $1,234.05 (arithmetic) | correct |
| 15 | Charger 1 + 200 W kit $1,448 | row 5 | $1,448.00 (46866600296667) | correct |
| 16 | Charger 1 + 200 W kit ships Jan 25, 2027 | row 5 | "*200W panel ships from 1.25" | correct |
| 17 | Charger 1 + 200 W kit $1,375.60 after code | row 5 | $72.40 off → $1,375.60 (arithmetic) | correct |
| 18 | 350 W kit $1,449 | row 6 | $1,449.00 (48163031548123) | correct |
| 19 | 350 W kit ships Jan 20, 2027 | row 6 | "*350W Panel ships on 1.20" | correct |
| 20 | 350 W kit $1,376.55 after code | row 6 | $72.45 off → $1,376.55 (arithmetic) | correct |
| 21 | 2× 200 W kit $1,499 | row 7 | $1,499.00 (46252055363803) | correct |
| 22 | 2× 200 W kit ships Jan 25, 2027 | row 7 | "*200W panel ships from 1.25" | correct |
| 23 | 2× 200 W kit $1,424.05 after code | row 7 | $74.95 off → $1,424.05 (arithmetic) | correct |
| 24 | 2× 350 W kit $2,148 | row 8 | $2,148.00 (46252055068891) | correct |
| 25 | 2× 350 W kit ships Jan 20, 2027 | row 8 | "*350W Panel ships on 1.20" | correct |
| 26 | 2× 350 W kit $2,040.60 after code | row 8 | $107.40 off → $2,040.60 (arithmetic) | correct |
| 27 | "on 7 of the 8 products with a code the buy link applies it at checkout" | table intro | 7 of 8 /go/ Locations carry `?discount=DEALECTRIC`; the 7 rows marked "applied by the buy link" are those 7 | correct |
| 28 | Buy link /go/bluetti-elite-200-v2 | short answer + row 1 | 302 → Awin → bluettipower.com/cart/46252054544603:1?discount=DEALECTRIC (station variant) | correct |
| 29 | Buy link /go/bluetti-elite-200-v2-charger-1-bundle | row 2 | 302 → Awin → bluettipower.com/products/elite-200-v2-charger-1-dc-input-cable (= offers.json merchant_url), which renders the Elite 200 V2 page with the bare station selected at US$949.00 | **wrong** |
| 30 | Buy link …-200w-solar-kit | row 3 | cart/46645791162587:1?discount=DEALECTRIC ("BLUETTI Elite 200 V2+200W Solar") | correct |
| 31 | Buy link …-charger-2-bundle | row 4 | cart/48105312321755:1?discount=DEALECTRIC ("Elite 200 V2 + Charger 2") | correct |
| 32 | Buy link …-charger-1-200w-solar-kit | row 5 | cart/46866600296667:1?discount=DEALECTRIC ("Elite 200 V2+200W+Charger 1") | correct |
| 33 | Buy link …-350w-solar-kit | row 6 | cart/48163031548123:1?discount=DEALECTRIC ("Elite 200 V2+350W") | correct |
| 34 | Buy link …-2x200w-solar-kit | row 7 | cart/46252055363803:1?discount=DEALECTRIC ("Elite 200 V2+2*200W Solar") | correct |
| 35 | Buy link …-2x350w-solar-kit | row 8 | cart/46252055068891:1?discount=DEALECTRIC ("Elite 200 V2+2*350W Solar") | correct |
| 36–43 | 8 product-name links (/bluetti-elite-200-v2 … /bluetti-elite-200-v2-2x350w-solar-kit) | table col 1 | each 200, H1 names the row's product | correct ×8 |

Checked 43: 42 correct, 1 wrong.

### Finding 1.1 (wrong, link) — Charger 1 bundle buy link opens the page with the bare station selected
- Quote (table row 2): `BLUETTI Elite 200 V2 + Charger 1 560 W Alternator Charger Bundle | $1,099 (pre-order, ships Jan 20, 2027) | $1,044.05 with DEALECTRIC | 2026-12-16 | https://dealectric.com/go/bluetti-elite-200-v2-charger-1-bundle`
- Store now: the /go/ link answers 302 to Awin with `ued=https://www.bluettipower.com/products/elite-200-v2-charger-1-dc-input-cable` (matches offers.json). That URL renders BLUETTI's combined Elite 200 V2 page (canonical `…/elite-200-v2-portable-power-station`, title "BLUETTI Elite 200 V2 Portable Power Station - 2,080Wh, 2600W - BLUETTI US") with the option "BLUETTI Elite 200 V2 — US$949.00" selected and "949 Reward BLUETTI BUCKS"; still so after a 22 s wait. "Elite 200 V2+Charger 1 US$1,099.00" is one of nine options further down the list. A shopper who presses Buy Now gets the $949 station, not the $1,099 bundle the row names. Every other row's link is a cart link that puts the exact kit in checkout.
- The bundle itself and the code are fine: `https://www.bluettipower.com/cart/46252054347995:1?discount=DEALECTRIC` opened checkout with the bundle and `DEALECTRIC (-$54.95)`, $1,044.05.
- Read 01:19 and 01:22 UTC.
- Fix: point the link at `https://www.bluettipower.com/cart/46252054347995:1?discount=DEALECTRIC` like the other seven rows (the row could then say "applied by the buy link" and the intro "8 of the 8"), or at `https://www.bluettipower.com/products/elite-200-v2-portable-power-station?id=672d8b034bd75caefb7af658&variant=46252054347995`, the URL BLUETTI's page takes when that option is selected.

---

## 2. anker-nano-charger-neo-a120m

| # | Claim | Where | Store value (01:22 UTC) | Verdict |
|---|---|---|---|---|
| 1 | "$19.99 on Amazon (checked 2026-12-15)"; "$19.99 (read 2026-12-01), up from $15.99" | title, price line, meta description, caveat | amazon.com/dp/B0H7C7BH83: "Prime Member Price $19.99 — This price is exclusively for Amazon Prime members." "Regular Price $25.99" (List Price $25.99, "Exclusive Prime price"); sold by AnkerDirect, ships from Amazon | **wrong** |
| 2 | Sold on Amazon.com | header line | In Stock, sold by AnkerDirect, ships from Amazon | correct |
| 3 | "Discount code: none … any Amazon coupon shows on the Amazon page itself" | code line | no coupon badge on the listing | correct |
| 4 | Buy link amazon.com/dp/B0H7C7BH83 (opened without the tag) | Buy line + button (same URL) | landed ASIN B0H7C7BH83, "Anker Nano Charger Neo, Dynamic 45W - 65W USB C Charger Block with 65W Max" (opens on colour Burgundy; all four colours show the same prices) | correct |

Checked 4: 3 correct, 1 wrong.

### Finding 2.1 (wrong, price) — $19.99 is a Prime-members-only price; everyone else pays $25.99
- Quotes: title `Anker Nano Charger Neo: $19.99 on Amazon`; price line `Price: $19.99 on Amazon (checked 2026-12-15); Amazon's price can change, and the Amazon page has the current one.`; caveat `That price has ended on Amazon: $19.99 (read 2026-12-01), up from $15.99.`; the meta description repeats `$19.99 on Amazon (checked 2026-12-15)`.
- Store now: https://www.amazon.com/dp/B0H7C7BH83 (untagged, US delivery address, account without Prime). Buy box: "Prime Member Price $19.99 … This price is exclusively for Amazon Prime members. Join Prime"; below it "Regular Price $25.99, FREE delivery Monday, December 21, Ships from: Amazon, Sold by: AnkerDirect". Price block: "$19.99 with 23 percent savings, List Price: $25.99, Exclusive Prime price". In stock.
- Read 01:22 UTC.
- Fix: `Price: $25.99 on Amazon; $19.99 for Prime members (Amazon's Prime Member Price), read 2026-12-17.` Title: `Anker Nano Charger Neo: $25.99 on Amazon, $19.99 with Prime`. Caveat: `… That price has ended on Amazon: $25.99 regular, $19.99 for Prime members (read 2026-12-17), up from $15.99.`

---

## 3. litime-12v-100ah-group-24-bluetooth

| # | Claim | Where | Store value (01:24–01:26 UTC) | Verdict |
|---|---|---|---|---|
| 1 | LiTime's price $365.99 | intro, price line, caveat, meta | $365.99 (variant 44829355016412 "1 PACK", compare-at $429.99) | correct |
| 2 | Automatic "Christmas Power Sale – 15%OFF" brings the cart to $311.10, no code; the $267.18 Black Friday total no longer applies | title, heading, intro, price line, caveat | page: "Christmas Power Sale – 15%OFF, Save $54.89"; checkout (no code in URL): `CHRISTMAS POWER SALE – 15%OFF (-$54.89)`, $311.10 | correct |
| 3 | In stock / "ships now (no pre-order label or ship date on the page)" | intro, caveat | available, Add to Cart, "FREE delivery Sat, Dec 19 - Tue, Dec 22", no pre-order label | correct |
| 4 | Buy link /go/litime-12v-100ah-group-24-bluetooth "opens LiTime's official US checkout with the … battery in the cart" | Buy line + button | 302 → Awin → litime.com/cart/44829355016412:1; that variant is the 1 PACK of offers.json's merchant_url product; checkout opened with it | correct |
| 5 | "Vatrer 12V 100Ah Group 24 Bluetooth, whose 150 A BMS gives 1,920 W ($246.99 at Vatrer, checked 2026-11-21)" | Who it's for | vatrerpower.com: $259.99 (1 PACK, compare-at $359.99); fresh-context checkout $259.99, no automatic discount | **wrong** |
| 6 | "ships only within the continental United States; it does not ship to Alaska, Hawaii or Puerto Rico" | caveat | shipping policy: "We only ship orders within the Continental United States … do not ship to Alaska, Hawaii, or Puerto Rico" | correct |

Checked 6: 5 correct, 1 wrong.

### Finding 3.1 (wrong, price) — Vatrer alternative is $259.99, not $246.99
- Quote (Who it's for): `Buyers running a 1,500 W inverter on one battery should look at the Vatrer 12V 100Ah Group 24 Bluetooth, whose 150 A BMS gives 1,920 W ($246.99 at Vatrer, checked 2026-11-21)`
- Store now: https://www.vatrerpower.com/products/vatrer-12v-100ah-group-24-lithium-battery — "【UL 1973】 Vatrer 12V 100Ah Group 24 Lithium Battery for RVs and Trolling Motors with Bluetooth and 150A BMS", 1 PACK (variant 45089890304158) $259.99 USD, was $359.99, in stock. Checkout via `/cart/45089890304158:1` in a fresh browser context: $259.99, no discount line. (In the shared Chrome profile the same cart link showed `VIPD2026 (-$12.99)` → $247.00, a code left attached by an earlier session, not something a new shopper gets; the store's banner code is XMAS26.) The dated figure no longer holds (dated 2026-11-21). Note: offers.json also still lists this Vatrer record at 246.99, "verified 2026-12-16".
- Read 01:24 (page) and 01:26 UTC (fresh checkout).
- Fix: `($259.99 at Vatrer, checked 2026-12-17)`.

---

## 4. anker-solix-ps200-bifacial

| # | Claim | Where | Store value (01:26–01:27 UTC) | Verdict |
|---|---|---|---|---|
| 1 | Sold out at Anker SOLIX; "returned a 404 and the store's search found no PS200" | title, stock line, caveat, meta | product URL answers HTTP 404, "404 Not Found - Anker SOLIX US / Oops! The Page Is Missing"; store search "PS200" and "bifacial" list no PS200 (only "Anker SOLIX PS100 Bifacial Portable Solar Panel", $299.99) | correct (cannot be ordered; "no longer listed" is the more exact wording) |
| 2 | "$399.99 at Anker SOLIX, no code needed"; "Price: $399.99 at Anker SOLIX's official US store, verified 2026-12-07." | heading, price line | no price on the store (404). The page's own caveat says "$399.99 is its last listed price at Anker SOLIX, read 2026-10-23, not a current price" | **internally inconsistent** |
| 3 | "$399.99 is its last listed price at Anker SOLIX, read 2026-10-23" | caveat | page gone; no listing to read | could not verify (store page is a 404) |
| 4 | Buy link /go/anker-solix-ps200-bifacial; "the buy link shows current stock"; "opens Anker SOLIX's official US store" | stock line, Buy line + button | 302 → Rakuten → ankersolix.com/products/ps200-bifacial-portable-solar-panel (= offers.json merchant_url) → HTTP 404 not-found page; shows no product, price or stock | **wrong** |

Checked 4: 1 correct, 1 wrong, 1 inconsistent, 1 could not verify.

### Finding 4.1 (wrong, link) — buy link lands on a 404 page
- Quotes: `Sold out on Anker SOLIX's US store when we checked on 2026-12-07; the buy link shows current stock.` and `Buy: https://dealectric.com/go/anker-solix-ps200-bifacial — opens Anker SOLIX's official US store at no extra cost.` plus the button `Buy at Anker SOLIX →`.
- Store now: /go/ answers 302 to `click.linksynergy.com/deeplink?…murl=https://www.ankersolix.com/products/ps200-bifacial-portable-solar-panel`. That store URL answers HTTP 404: title "404 Not Found - Anker SOLIX US", body "Oops! The Page Is Missing — We're sorry, but the page you are looking for can't be found." It does not show stock, and it does not say the product is sold out.
- Read 01:26 UTC.
- Fix: drop the Buy line and button (or the page) while the listing is gone, and reword the stock line: `No longer listed on Anker SOLIX's US store: its product page returns "page not found" (checked 2026-12-17).` If a link stays, it should go somewhere that exists, e.g. Anker SOLIX's solar-panel collection, labelled as such rather than as a buy link.

### Finding 4.2 (internally inconsistent, price) — heading and price line present $399.99 as a current, verified price
- Quotes: heading `$399.99 at Anker SOLIX, no code needed`; `Price: $399.99 at Anker SOLIX's official US store, verified 2026-12-07.` versus the caveat on the same page `$399.99 is its last listed price at Anker SOLIX, read 2026-10-23, not a current price.` (The JSON-LD offer also carries price 399.99 with OutOfStock.)
- Store now: no price; the listing is a 404 (see 4.1). A price cannot have been verified on 2026-12-07, the day the page itself says the listing returned a 404.
- Read 01:26 UTC.
- Fix: heading `No longer listed at Anker SOLIX (last price $399.99, 2026-10-23)`; price line `Price: none current; $399.99 was the last listed price at Anker SOLIX's US store (read 2026-10-23).`

### Note 4.3 (could not verify) — the $399.99 "last listed price, read 2026-10-23" cannot be checked against a store page that no longer exists.

---

## 5. ugreen-nexode-500w-6-port-desktop-charger

| # | Claim | Where | Store value (01:27–01:28 UTC) | Verdict |
|---|---|---|---|---|
| 1 | UGREEN's US store lists it at $249.99 | intro, saving line, meta | $249.99 (variant 41794890956862, SKU 55549), in stock | correct |
| 2 | Code UL55549 takes $50 off → $199.99 | title, heading, code/saving/test lines | fresh-context checkout via `/discount/UL55549?redirect=/cart/41794890956862:1`: `UL55549 (-$50.00)`, $199.99 | correct |
| 3 | UGREEN's page: 'Save 20%, Time-Limited Discount', no end date | code line | page shows "Save 20% / Code: UL55549" with tooltip "Time-Limited Discount"; no end date shown | correct |
| 4 | Buy link /go/ugreen-nexode-500w-6-port-desktop-charger "opens the … page … with code UL55549 already applied" | Buy line + button | 302 → CJ → us.ugreen.com/discount/UL55549?redirect=/products/ugreen-500w-usbc-desktop-charger (= merchant_url); page is "UGREEN Nexode 500W 6-Port Desktop Charger" at $249.99 | correct |

Checked 4: 4 correct. No findings. (For reference: the store's sitewide Christmas code 26XMAS, 15% off $219+, would give $212.49, so UL55549 is the better code.)

---

## 6. allpowers-s2000-pro-sf200-solar-kit

| # | Claim | Where | Store value (01:28–01:31 UTC) | Verdict |
|---|---|---|---|---|
| 1 | $731 on iallpowers.com | title/short answer, intro, saving line | $731.00 USD (variant 43450329661593 "S2000 PRO+SF200 200W Solar Panel") | correct |
| 2 | list $1,499 | saving line | regular price $1,499.00 | correct |
| 3 | DEALECTRIC10: 10% off, saves $73.10 → $657.90 | title, short answer, code/saving/test lines | fresh-context checkout: Subtotal $731.00, Order discount DEALECTRIC10 − $73.10 | correct |
| 4 | ALLPOWERS26: $73.10 off, $657.90 | second code line | fresh-context checkout: Order discount ALLPOWERS26 − $73.10 | correct |
| 5 | ALLPOWERS26 "Expires 2026-12-30" | second code line | no mention of the code or an end date on iallpowers.com (home or product page) | could not verify (not published by the store) |
| 6 | Pre-order; the S2000 Pro ships / dispatches from Dec 24, 2026 | intro, stock line, caveat | "PRE-ORDER … S2000P pro · Estimated dispatch: from Dec 24, 2026"; the SF200 panel's own notice is "Estimated dispatch from Nov 9, 2026" (past), so the station is the latest part | correct |
| 7 | "$66.95 more than the station alone was last listed at ($664.05 on 2026-11-17)" | intro | station page: $664.05 today (pre-order, same Dec 24 notice); $731 − $664.05 = $66.95 | correct |
| 8 | "ALLPOWERS sells the same station and panel on a second listing at $853.10; this listing is the cheaper one." | caveat | second listing "ALLPOWERS S2000 Pro + 200W Solar Panel", option "S2000 Pro + SF200 Flexible Panel" (variant 46377150021785, same SKU S2000-PLUS-US + AP-SF-200): $731.00 | **wrong** |
| 9 | "ALLPOWERS's checkout usually takes one code per order; the first code saves the most." | code block | both codes took the same $73.10 off | **internally inconsistent** (minor) |
| 10 | Buy link /go/allpowers-s2000-pro-sf200-solar-kit "opens the … Kit page … with code DEALECTRIC10 already applied" | short answer, Buy line + button | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=/products/allpowers-s2000-pro-solar-generator-…-sf200-200w-flexible-solar-panel?variant=43450329661593 (= merchant_url); page is that kit at $731 | correct |
| 11 | Station and panel ship as separate parcels (note on the kit page) | caveat | "Note 2: … the solar panels and power station will be shipped separately." | correct |

Checked 11: 8 correct, 1 wrong, 1 inconsistent, 1 could not verify.

### Finding 6.1 (wrong, price) — the second listing is no longer $853.10; it is the same $731
- Quote (caveat): `ALLPOWERS sells the same station and panel on a second listing at $853.10; this listing is the cheaper one.`
- Store now: https://iallpowers.com/products/s2000-pro-200w-solar-panel?variant=46377150021785 — "ALLPOWERS S2000 Pro + 200W Solar Panel | 2400W Solar Generator Kit", option "S2000 Pro + SF200 Flexible Panel": $731.00 USD (regular $1,499.00, Save $768.00), pre-order, in the store's `.js` and on the rendered page. The other options there are SE200 laminated $843.60 and SP033 foldable $709.00 (sold out). Neither listing is cheaper for the SF200 kit.
- Read 01:29 UTC.
- Fix: `ALLPOWERS also sells the same station and SF200 panel on a second listing ("S2000 Pro + 200W Solar Panel", SF200 Flexible Panel option) at the same $731 (read 2026-12-17).` Or drop the caveat.

### Finding 6.2 (internally inconsistent, code) — "the first code saves the most" while both codes save the same
- Quote: `ALLPOWERS's checkout usually takes one code per order; the first code saves the most.` The page itself gives `$73.10 off, $657.90 after the code` for both DEALECTRIC10 and ALLPOWERS26.
- Store now: both codes took − $73.10 off $731.00 in ALLPOWERS's checkout (01:30 UTC).
- Fix: `ALLPOWERS's checkout usually takes one code per order; both codes save the same $73.10 here.`

### Note 6.3 (could not verify) — `Expires 2026-12-30` for ALLPOWERS26: the store does not publish the code or an end date; the code worked today.

---

## 7. gardepro-a80-pro

| # | Claim | Where | Store value (01:31 UTC) | Verdict |
|---|---|---|---|---|
| 1 | Store price $94.99 | saving line, meta | $94.99 USD (variant 52551389413665 "1-Pack / None", compare-at $149.99), in stock | correct |
| 2 | DEALECTRIC15 takes $14.24 off → $80.75 | title, heading, saving/test lines, meta | fresh-context checkout: `DEALECTRIC15 (-$14.24)`, discounted price $80.75 | correct |
| 3 | Buy link /go/gardepro-a80-pro "opens GardePro's official US checkout with the A80 Pro in the cart and code DEALECTRIC15 already applied" | Buy line + button | 302 → Awin → gardepro.com/cart/52551389413665:1?discount=DEALECTRIC15; that variant belongs to offers.json's merchant_url product "GardePro A80 Pro Wi-Fi Trail Camera"; checkout opened with the code applied | correct |

Checked 3: 3 correct. No findings.

---

## Per-page totals

| Page | Checked | Correct | Wrong | Inconsistent | CNV | Pick |
|---|---|---|---|---|---|---|
| bluetti-elite-200-v2-coupon-code | 43 | 42 | 1 | 0 | 0 | 0 |
| anker-nano-charger-neo-a120m | 4 | 3 | 1 | 0 | 0 | 0 |
| litime-12v-100ah-group-24-bluetooth | 6 | 5 | 1 | 0 | 0 | 0 |
| anker-solix-ps200-bifacial | 4 | 1 | 1 | 1 | 1 | 0 |
| ugreen-nexode-500w-6-port-desktop-charger | 4 | 4 | 0 | 0 | 0 | 0 |
| allpowers-s2000-pro-sf200-solar-kit | 11 | 8 | 1 | 1 | 1 | 0 |
| gardepro-a80-pro | 3 | 3 | 0 | 0 | 0 | 0 |
| **Total** | **75** | **66** | **5** | **2** | **2** | **0** |

```json
{"pages": [
  {"page": "bluetti-elite-200-v2-coupon-code", "checked": 43, "correct": 42, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "anker-nano-charger-neo-a120m", "checked": 4, "correct": 3, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "litime-12v-100ah-group-24-bluetooth", "checked": 6, "correct": 5, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "anker-solix-ps200-bifacial", "checked": 4, "correct": 1, "wrong": 1, "inconsistent": 1, "cnv": 1, "pick": 0},
  {"page": "ugreen-nexode-500w-6-port-desktop-charger", "checked": 4, "correct": 4, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "allpowers-s2000-pro-sf200-solar-kit", "checked": 11, "correct": 8, "wrong": 1, "inconsistent": 1, "cnv": 1, "pick": 0},
  {"page": "gardepro-a80-pro", "checked": 3, "correct": 3, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0}
 ],
 "findings": [
  {"page": "bluetti-elite-200-v2-coupon-code", "verdict": "wrong", "where": "table row 2 (Charger 1 bundle), buy link",
   "quote": "https://dealectric.com/go/bluetti-elite-200-v2-charger-1-bundle",
   "store": "302 -> Awin -> https://www.bluettipower.com/products/elite-200-v2-charger-1-dc-input-cable, which renders BLUETTI's Elite 200 V2 page with the bare station selected at US$949.00 (949 Reward BLUETTI BUCKS); 'Elite 200 V2+Charger 1 US$1,099.00' is only one of nine options further down. The bundle and code work at https://www.bluettipower.com/cart/46252054347995:1?discount=DEALECTRIC (DEALECTRIC -$54.95, $1,044.05)",
   "read_utc": "01:22",
   "fix": "Point the link at https://www.bluettipower.com/cart/46252054347995:1?discount=DEALECTRIC like the other seven rows (then the row can say 'applied by the buy link'), or at https://www.bluettipower.com/products/elite-200-v2-portable-power-station?id=672d8b034bd75caefb7af658&variant=46252054347995"},
  {"page": "anker-nano-charger-neo-a120m", "verdict": "wrong", "where": "title, price line, meta description, caveat",
   "quote": "Price: $19.99 on Amazon (checked 2026-12-15); Amazon's price can change, and the Amazon page has the current one.",
   "store": "Amazon.com, sold by AnkerDirect, https://www.amazon.com/dp/B0H7C7BH83 (landed ASIN B0H7C7BH83, 'Anker Nano Charger Neo, Dynamic 45W - 65W USB C Charger Block with 65W Max'): 'Prime Member Price $19.99 - This price is exclusively for Amazon Prime members'; 'Regular Price $25.99'; in stock",
   "read_utc": "01:22",
   "fix": "Price: $25.99 on Amazon; $19.99 for Prime members (Amazon's Prime Member Price), read 2026-12-17. Title: 'Anker Nano Charger Neo: $25.99 on Amazon, $19.99 with Prime'. Caveat: '... $25.99 regular, $19.99 for Prime members (read 2026-12-17), up from $15.99.'"},
  {"page": "litime-12v-100ah-group-24-bluetooth", "verdict": "wrong", "where": "prose, Who it's for",
   "quote": "whose 150 A BMS gives 1,920 W ($246.99 at Vatrer, checked 2026-11-21)",
   "store": "Vatrer US store, https://www.vatrerpower.com/products/vatrer-12v-100ah-group-24-lithium-battery, '[UL 1973] Vatrer 12V 100Ah Group 24 Lithium Battery ... with Bluetooth and 150A BMS', 1 PACK $259.99 (was $359.99), in stock; fresh-context checkout $259.99 with no automatic discount",
   "read_utc": "01:26",
   "fix": "($259.99 at Vatrer, checked 2026-12-17)"},
  {"page": "anker-solix-ps200-bifacial", "verdict": "wrong", "where": "stock line, Buy line and button (buy link)",
   "quote": "Sold out on Anker SOLIX's US store when we checked on 2026-12-07; the buy link shows current stock.",
   "store": "/go/ answers 302 -> Rakuten -> https://www.ankersolix.com/products/ps200-bifacial-portable-solar-panel, which answers HTTP 404: '404 Not Found - Anker SOLIX US', 'Oops! The Page Is Missing'; no product, price or stock shown; store search lists no PS200 (only PS100 Bifacial, $299.99)",
   "read_utc": "01:26",
   "fix": "No longer listed on Anker SOLIX's US store: its product page returns 'page not found' (checked 2026-12-17). Remove the Buy line and button while the listing is gone."},
  {"page": "anker-solix-ps200-bifacial", "verdict": "inconsistent", "where": "heading and price line vs the page's own caveat",
   "quote": "Price: $399.99 at Anker SOLIX's official US store, verified 2026-12-07.",
   "store": "No price on the store: the product URL is a 404 (Anker SOLIX US). The page's own caveat says '$399.99 is its last listed price at Anker SOLIX, read 2026-10-23, not a current price', and that the listing returned a 404 on 2026-12-07",
   "read_utc": "01:26",
   "fix": "Heading: 'No longer listed at Anker SOLIX (last price $399.99, 2026-10-23)'. Price line: 'Price: none current; $399.99 was the last listed price at Anker SOLIX's US store (read 2026-10-23).'"},
  {"page": "anker-solix-ps200-bifacial", "verdict": "cnv", "where": "caveat",
   "quote": "$399.99 is its last listed price at Anker SOLIX, read 2026-10-23, not a current price.",
   "store": "Could not verify: https://www.ankersolix.com/products/ps200-bifacial-portable-solar-panel is a 404 and the store lists no PS200 Bifacial, so there is no price to read",
   "read_utc": "01:26",
   "fix": "No change needed if the 2026-10-23 read is on record"},
  {"page": "allpowers-s2000-pro-sf200-solar-kit", "verdict": "wrong", "where": "caveat",
   "quote": "ALLPOWERS sells the same station and panel on a second listing at $853.10; this listing is the cheaper one.",
   "store": "ALLPOWERS US store, https://iallpowers.com/products/s2000-pro-200w-solar-panel?variant=46377150021785, 'ALLPOWERS S2000 Pro + 200W Solar Panel | 2400W Solar Generator Kit', option 'S2000 Pro + SF200 Flexible Panel' (same SKU S2000-PLUS-US + AP-SF-200): $731.00 USD, regular $1,499.00, pre-order",
   "read_utc": "01:29",
   "fix": "ALLPOWERS also sells the same station and SF200 panel on a second listing ('S2000 Pro + 200W Solar Panel', SF200 Flexible Panel option) at the same $731 (read 2026-12-17)."},
  {"page": "allpowers-s2000-pro-sf200-solar-kit", "verdict": "inconsistent", "where": "code block, line after the second code",
   "quote": "ALLPOWERS's checkout usually takes one code per order; the first code saves the most.",
   "store": "ALLPOWERS checkout on https://iallpowers.com (variant 43450329661593, $731.00): DEALECTRIC10 - $73.10 and ALLPOWERS26 - $73.10, the same saving; the page itself lists $73.10 for both",
   "read_utc": "01:30",
   "fix": "ALLPOWERS's checkout usually takes one code per order; both codes save the same $73.10 here."},
  {"page": "allpowers-s2000-pro-sf200-solar-kit", "verdict": "cnv", "where": "second code line",
   "quote": "Code ALLPOWERS26 — 10% off sitewide. Expires 2026-12-30.",
   "store": "Could not verify the end date: iallpowers.com (home and product page) does not show the code or an expiry; the code itself worked in checkout today (- $73.10)",
   "read_utc": "01:31",
   "fix": "No change needed if the network lists 2026-12-30 as the end date"}
 ]}
```
