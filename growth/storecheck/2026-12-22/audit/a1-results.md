# Blind audit a1, 2026-12-22 run (read 2026-12-23, 11:56–12:30 UTC)

Auditor: independent agent. Method per BRIEF.md: pages fetched with curl (bot UA); /go/ links resolved with the linkcheck-bot curl (never followed) and matched to offers.json `merchant_url`; store pages read in Agent Chrome background tabs through the US exit (Shopify `.js` for variants, rendered text for ship notices); Amazon read untagged; codes tested once each in the store's cart/checkout (no payment, address or account details). The Mac is in Tokyo; plain curl to stores went out from a JP IP and Shopify answered 429, so every store read below was taken in Agent Chrome through the US relay (Bellevue 98004 on Amazon, US/USD on Shopify).

Not verifiable: Wurkkos (gopirates.wurkkos.com / store.wurkkos.com / wurkkos.com) answered a Cloudflare challenge to curl and WebFetch (403), and nginx "404 Not Found" for every path, the store home included, in Agent Chrome. I could not tell whether the store is down or blocking the US exit IP.

---

## 1. [cd-player-with-am-fm-radio](https://dealectric.com/cd-player-with-am-fm-radio)

| # | Claim | Where | Store now (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | Sony CFD-S70 Amazon link B01LXOEZGH | header Pick, table, prose | lands on ASIN B01LXOEZGH "Sony CD Cassette Radio CFD-S70 B" (12:05) | correct |
| 2 | GPX BC112B "sold out at Target (read 2026-12-20)" | short answer | Target A-53791664: $26.49, Add to cart enabled, Shipping "Arrives by Wed, Jan 6" (12:09) | wrong |
| 3 | GPX last listed $26.49 | short answer | $26.49 at Target (12:09) | correct |
| 4 | GPX price cell "Sold out at Target (read 2026-12-20)" | table | as #2 | wrong |
| 5 | GPX Target links (name + buy) | table | GPX BC112B page, Target (12:09) | correct |
| 6 | Jensen CD-560 $49.99 at Target | table, prose, sources | $49.99 "When purchased online", ships (12:09) | correct |
| 7 | CD-560 "was $65.99 (Target, 2026-11-08)" | table | Target shows $49.99 with no reg/was price (12:09) | wrong |
| 8 | CD-560 Target link | table | Jensen CD-560 page (12:09) | correct |
| 9 | Sony "$135 on Amazon (checked 2026-12-22)" | table | no new offer in buy box: "Buy Used: $134.99" + $12.61 delivery (THB Electronics, Used – Very Good); new only from third parties from $353.00 (Topussd) (12:05) | wrong |
| 10 | Sony name link → porterelectronics.com (refurb) while row quotes Amazon and buys on Amazon | table | Porter: refurbished $159.99, in stock | inconsistent |
| 11 | Sony Amazon buy link | table | correct ASIN/title | correct |
| 12 | Jensen CD-490 "$50.52 on Amazon (checked 2026-12-22)" | table | $50.52, Shipper/Seller Amazon.com, "Only 4 left in stock" (12:05) | correct |
| 13 | CD-490 name link → Target while row quotes Amazon | table | Target: $62.99 reg $69.29, sold & shipped by Diddly Deals | inconsistent |
| 14 | CD-490 Amazon link B09V3FZS3Q | table | JENSEN CD-490-BK (12:05) | correct |
| 15 | Panasonic SC-PM270 "unavailable on Amazon (read 2026-11-07)" | table | no featured offer; new from $194.47 (Whole Premium Store), also $225.99 (12:07) | wrong |
| 16 | Panasonic Amazon link B0CZ9Q8332 | table, prose | Panasonic SC-PM270PP-K (Black) (12:05) | correct |
| 17 | Philips TAZ4300 $69.99, reg $79.99 at Target | table, sources | $69.99 reg $79.99, sold by B&L Photo (12:09) | correct |
| 18 | Philips Target link | table | right product (12:09) | correct |
| 19 | "$23.50 more than the sold-out GPX BC112B’s last listed Target price" | prose | arithmetic right; GPX not sold out | wrong |
| 20 | C cells $12.99 8-pack, $1.62 a cell, 6 × $12.99 ÷ 8 ≈ $9.74 | prose, sources | $12.99, "$1.62/count" (12:09) | correct |
| 21 | $9.74 ÷ 10 h ≈ $0.97 per hour | prose | arithmetic holds | correct |
| 22 | "the Sony CFD-S70 is $135 on Amazon (checked 2026-12-08)" … "about 5.1 times" | prose | as #9 (used $134.99; new from $353.00) | wrong |
| 23 | Porter refurbished $159.99 | prose, sources | $159.99 refurbished, in stock (12:09) | correct |
| 24 | Use table GPX "Sold out at Target (read 2026-12-20)" | use table | as #2 | wrong |
| 25 | Use table Sony "$135 on Amazon (checked 2026-12-08)" | use table | as #9 | wrong |
| 26 | "The GPX BC112B also receives AM and is sold out at Target" | prose | as #2 | wrong |
| 27 | CD-490 $62.99 third-party at Target, $13.00 more | Not recommended | $62.99, Diddly Deals; 62.99 − 49.99 = 13.00 | correct |
| 28 | Sources: "GPX BC112B: sold out at Target (read 2026-12-20)" | sources | as #2 | wrong |
| 29 | Sources: "Sony CFD-S70: $135 on Amazon (checked 2026-12-08)" | sources | as #9 | wrong |
| 30 | Panasonic sold out at Panasonic's US store | sources | shop.panasonic.com: $139.99 "Sold out" (12:08) | correct |
| P | Header Pick Sony CFD-S70 vs short answer GPX BC112B | header / short answer | names different products | pick |

### Findings
- **GPX shown as sold out in seven places, but it is orderable.** Target (A-53791664) shows $26.49, an enabled Add to cart, and Shipping "Arrives by Wed, Jan 6" (Pickup not available), read 12:09 UTC. The quotes are: short answer "It is sold out at Target (read 2026-12-20), where it was last listed at $26.49 (read 2026-12-18)"; table cell "Sold out at Target (read 2026-12-20). Last listed at $26.49 (read 2026-12-18)"; prose "costs $23.50 more than the sold-out GPX BC112B’s last listed Target price of $26.49"; prose "about 5.1 times the sold-out GPX BC112B’s last listed Target price"; use table "Both bands and 6 C cells. Sold out at Target (read 2026-12-20)"; AM section "The GPX BC112B also receives AM and is sold out at Target (read 2026-12-20)"; sources "GPX BC112B: sold out at Target (read 2026-12-20)". Fix: "$26.49 at Target, ships by Jan 6 (read 2026-12-23)".
- **Sony is $135 on Amazon only as a used unit.** B01LXOEZGH's buy box is "Buy Used: $134.99" + $12.61 delivery (THB Electronics, Used – Very Good). No new offer is featured, and new units come only from third-party sellers starting at $353.00 (Topussd), read 12:05 UTC. Quoted in the table "$135 on Amazon (checked 2026-12-22)", in the prose and use table "$135 on Amazon (checked 2026-12-08)", and in the sources. Fix: "Amazon: used from $134.99 + $12.61 shipping (THB Electronics); new from $353.00 from third-party sellers (read 2026-12-23)". The 5.1× line should then compare like with like (new $353.00 ÷ $26.49 ≈ 13.3×) or say the $135 is used.
- **Panasonic is not "unavailable" on Amazon.** The table says "unavailable on Amazon (read 2026-11-07)". Amazon shows no featured offer but sells it new through Whole Premium Store from $194.47 (12:07 UTC). Fix: "not sold by Amazon itself; new from $194.47 (Whole Premium Store, read 2026-12-23)".
- **CD-560's "was $65.99" is no longer shown.** The table says "$49.99, was $65.99 (Target, 2026-11-08)". Target shows $49.99 with no reg price (12:09). Fix: "$49.99 at Target (read 2026-12-23)".
- **Inconsistent:** the Sony row's name link goes to porterelectronics.com (refurbished, $159.99), while the row's price and buy link are Amazon. The Jensen CD-490 row's name link goes to Target ($62.99, Diddly Deals), while the row quotes "$50.52 on Amazon" and links Amazon. Fix: point the name links at the store the row prices, or the product page.
- **Pick problem:** the header says "Pick: Sony CFD-S70, buy on Amazon", but the short answer says "the GPX BC112B boombox is the best fit for most shoppers". Fix: make the header Pick the GPX BC112B at Target ($26.49), now that it ships again.

## 2. [magnetic-work-light-under-30-300-lumens-for-an-hour](https://dealectric.com/magnetic-work-light-under-30-300-lumens-for-an-hour)

| # | Claim | Where | Store now (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | Wuben E7 (6500 K base kit) $23.99 on wubenlight.com | header Pick | variant Black-6500K / E7 $23.99, available (11:56) | correct |
| 2 | /go/wuben-e7-1800-lumen-headlamp | header, table, use table | 302 → wubenlight.com E7 product = offers.json merchant_url | correct |
| 3 | Wuben row $23.99 | table | as #1 | correct |
| 4 | IMALENT GR36 $23.98 on imalentstore.com | table | $23.98 (cmp $59.95), available, USD/US (11:57) | correct |
| 5 | Code DZYJ10YHM → $22.07 (8% off, saves $1.91; tested 2026-12-20) | table | checkout: permalink `?discount=` applied nothing; typed in the discount box → "Enter a valid discount code", total $23.98 (12:19–12:21) | wrong |
| 6 | /go/imalent-gr36 | table, use table | 302 → GR36 product = merchant_url | correct |
| 7 | Wurkkos FC11C $19.99 (Wurkkos, 2026-12-13) | table | Cloudflare 403 / nginx 404 on every Wurkkos host | cnv |
| 8 | Wurkkos FC11C link (gopirates.wurkkos.com) | table | as #7 | cnv |
| 9 | GEARWRENCH GWSL1000 $27.80 (The Home Depot) | table | Home Depot 330804357 GWSL1000: $27.80 (12:12) | correct |
| 10 | GEARWRENCH row links gearwrench.com while the price is Home Depot's | table | gearwrench.com GWSL1000 page (maker, no price) | inconsistent |
| 11 | Braun 59536 $29.99 (Harbor Freight) | table | $29.99, InStock, BRAUN (12:11) | correct |
| 12 | Braun Harbor Freight link | table | right product | correct |
| 13 | "the FC11C fit the cap at their sale prices. Wurkkos showed a December 18, 2026 sale end." | prose | as #7; the stated sale end has passed | cnv |
| 14 | "The E7 headband bundle is over the cap." | prose | E7 + Headband $31.98 | correct |
| 15 | Use table Wuben $23.99 | use table | as #1 | correct |
| 16 | Use table "$22.07 through this link with code DZYJ10YHM (tested daily in IMALENT's cart, last passed 2026-12-20)" | use table | as #5 | wrong |

### Findings
- **IMALENT code DZYJ10YHM is refused.** Quoted in the table as "$22.07 with code DZYJ10YHM entered at checkout (8% off, saves $1.91; tested in IMALENT's cart 2026-12-20)" and in the use table as "$22.07 through this link with code DZYJ10YHM (tested daily in IMALENT's cart, last passed 2026-12-20)". Tested 12:19–12:21 UTC in imalentstore.com checkout with variant 42125897039954 (GR36, $23.98):
  - The `/cart/…:1?discount=` and `/discount/DZYJ10YHM?redirect=` links attached nothing.
  - Typing the code into the discount box gave "Enter a valid discount code", and the total stayed $23.98.
  - The same typing method applied Vantrue's AFECTRIC correctly, so the method works.
  - Even if the code were valid, 8% of $23.98 is $1.92, giving $22.06, not $22.07.
  - Fix: "$23.98 on imalentstore.com; no working code (DZYJ10YHM refused in IMALENT's checkout 2026-12-23)".
- **Inconsistent:** the GEARWRENCH row quotes "$27.80 (The Home Depot, 2026-12-13)" but links "GEARWRENCH's page". Fix: link the Home Depot listing (homedepot.com/p/…/330804357), or label the price as Home Depot's next to a Home Depot link.
- **Could not verify:** Wurkkos FC11C price, link and the "December 18, 2026 sale end" sentence, because the Wurkkos store was unreachable (see top note). That sale-end date has passed, so the "fit the cap at their sale prices" sentence needs a fresh read.

## 3. [xgimi-horizon-20](https://dealectric.com/xgimi-horizon-20)

| # | Claim | Where | Store now (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | "$1,559 at XGIMI's official US store, verified 2026-11-14" | header | HORIZON 20 $1,559.00 (cmp $1,699), USD/US (11:59) | correct |
| 2 | "Discount code: none listed" | header | n/a | correct |
| 3 | In stock on XGIMI's US store | header | available true | correct |
| 4 | /go/xgimi-horizon-20 | buy | 302 → us.xgimi.com/products/horizon-20 = merchant_url | correct |

No findings.

## 4. [how-much-usable-energy-do-4-kwh-power-stations-deliver-measured](https://dealectric.com/how-much-usable-energy-do-4-kwh-power-stations-deliver-measured)

| # | Claim | Where | Store now (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | Elite 400 "$1,599 on bluettipower.com (checked 2026-12-22)" | header, table | US$1,599.00, "Out of Stock", product.js available false (12:01) | correct |
| 2 | /go/bluetti-elite-400 | header, table, prose | 302 → Elite 400 product = merchant_url | correct |
| 3 | "worked out to $0.49 per measured Wh at its last listed price" | short answer | last listed is $1,599: 1,599 / 3,070 = $0.52 | wrong |
| 4 | DELTA Pro 3 every variant sold out, last listed $2,799, $0.74 | short answer, table, prose | all 25 variants available false, DELTA Pro 3 $2,799 "Sold Out – Restock Date TBD"; 2,799 / 3,790 = 0.739 (12:02) | correct |
| 5 | Elite 400 sold out at BLUETTI | short answer | Out of Stock | correct |
| 6 | "$0.49 at the last listed price (1,499 / 3,070)" | table | as #3 | wrong |
| 7 | "Sold out (BLUETTI, read 2026-12-18)" | table | Out of Stock | correct |
| 8 | Elite 400 row: "$1,599 (sold out; last listed price)" beside "$0.49 at the last listed price (1,499 / 3,070)" | table | same row, two last-listed prices | inconsistent |
| 9 | DELTA Pro 3 link us.ecoflow.com | table | DELTA Pro 3 product page | correct |
| 10 | DELTA Pro 3 $2,799 last listed, sold out | table | as #4 | correct |
| 11 | DELTA Pro 3 Amazon "Currently unavailable" | table, sources | B0D14FMFZD "Currently unavailable" (12:05) | correct |
| 12 | Jackery link | table, use table | HomePower 3600 Plus page | correct |
| 13 | "Station alone sold out" | table | HomePower 3600 Plus $1,899 "Sold Out" | correct |
| 14 | "2× 200 W kit: Pre-order · Ships by Jan. 23 (Jackery, read 2026-12-18)" | table | "1. HP3600Plus: Pre-order · Ships by Jan. 15 / 2. 200W (x2): Pre-order · Ships by Mar. 22 … If your order is a bundle, it will be split into separate parcels." (12:03) | wrong |
| 15 | $2,549 with 2× 200 W, $0.80/Wh | table, prose | $2,549.00, Add to cart; 2,549 / 3,190 = 0.799 | correct |
| 16 | Elite 300 $1,299; $1,234.05 through the link | table, bottom line | $1,299; checkout with DEALECTRIC: −$64.95, subtotal $1,234.05 (12:24) | correct |
| 17 | Elite 300 ships from early February for orders from Nov 30 | table | "Orders placed on or after Nov. 30 (PST): Ships starting early February" | correct |
| 18 | /go/bluetti-elite-300 | table, bottom line | 302 → cart 48309260058843 (= Elite 300 variant) ?discount=DEALECTRIC | correct |
| 19 | Elite 300 $0.49 (1,299 / 2,670) | table, prose | 0.487 | correct |
| 20 | Dabbsson 3000L $962 on Amazon, ships now | alt line | B0F2TKY83D $962.00, In Stock, Dabbsson-US, delivery Jan 5 (12:05) | correct |
| 21 | Dabbsson Amazon link | alt line | DABBSSON 3000L 3072Wh | correct |
| 22 | "The Elite 400 worked out to $0.49 per measured Wh ($1,499 last listed / 3,070 Wh)" | prose | as #3 | wrong |
| 23 | "Jackery lists it as “Pre-order · Ships by Jan. 23” (read 2026-12-18)" | prose | as #14 | wrong |
| 24 | "cost $200 more at its last listed price ($1,499 − $1,299), or $0.50 per extra Wh" | prose | 1,599 − 1,299 = $300; 300 / 400 = $0.75 | wrong |
| 25 | "Both round to $0.49 per measured Wh using the Elite 400’s last listed price" | use table | Elite 400 is $0.52 | wrong |
| 26 | Use table Jackery "“Pre-order · Ships by Jan. 23” (read 2026-12-18)" | use table | as #14 | wrong |
| 27 | Jackery Inc. offer $2,549 on Amazon | use table | B0FMXCPWBN $2,549.00, Jackery Inc (12:06) | correct |
| 28 | "with delivery Feb. 10–12" | use table | "FREE delivery February 3 - 5" (12:06) | wrong |
| 29 | "BLUETTI Elite 400 (last listed at $1,499 on bluettipower.com (read 2026-12-16), sold out" | bottom line | listed $1,599, Out of Stock | wrong |
| 30 | F3800 Plus Sold Out | prose, sources | ankersolix.com "Sold Out" (12:27) | correct |
| 31 | Sources "Elite 400 sold out at BLUETTI (read 2026-12-18), last listed at $1,499 (read 2026-12-16)" | sources | as #29 | wrong |
| 32 | Sources "HomePower 3600 Plus + 2× 200 W $2,549, “Pre-order · Ships by Jan. 23”" | sources | as #14 | wrong |
| P | Pick Elite 400 | header / short answer | out of stock at BLUETTI, the only seller the page links for it | pick |

### Findings
- **The Elite 400's "last listed" price is $1,599, not $1,499.** BLUETTI's US store lists the Elite 400 at US$1,599.00, Out of Stock (product.js $1,599.00, available false), read 12:01 UTC. The page's own header and price cell already say $1,599, but every per-Wh figure uses $1,499:
  - short answer: "worked out to $0.49 per measured Wh at its last listed price" → "$0.52 per measured Wh at its last listed $1,599".
  - table: "$0.49 at the last listed price (1,499 / 3,070)" → "$0.52 at the last listed price (1,599 / 3,070)".
  - prose: "($1,499 last listed / 3,070 Wh)" → "$0.52 ($1,599 last listed / 3,070 Wh)".
  - prose: "cost $200 more at its last listed price ($1,499 − $1,299), or $0.50 per extra Wh" → "$300 more ($1,599 − $1,299), or $0.75 per extra Wh".
  - use table: "Both round to $0.49 per measured Wh using the Elite 400’s last listed price" → "Elite 300 $0.49, Elite 400 $0.52 at its last listed price".
  - bottom line: "last listed at $1,499 on bluettipower.com (read 2026-12-16)" → "$1,599 on bluettipower.com, sold out (read 2026-12-23)".
  - sources line, same fix.
  - The row also carries "$1,599 … last listed price" and "1,499 / 3,070" side by side (internally inconsistent).
- **Jackery kit ship date moved, and the kit ships split.** Jackery's page for HomePower 3600 Plus + SolarSaga 200W ×2 ($2,549) now reads "HP3600Plus: Pre-order · Ships by Jan. 15", "200W (x2): Pre-order · Ships by Mar. 22", "If your order is a bundle, it will be split into separate parcels" (read 12:03 UTC). The panels finish arriving by Mar. 22. Quoted as "Pre-order · Ships by Jan. 23" in the table, prose, use table and sources. Fix: "Pre-order: station ships by Jan. 15, the two 200 W panels by Mar. 22 (Jackery, read 2026-12-23)".
- **Jackery on Amazon:** "with delivery Feb. 10–12" → Amazon B0FMXCPWBN (Jackery Inc, $2,549.00) now shows "FREE delivery February 3 - 5" (12:06 UTC).
- **Pick problem:** the page's pick (header "Pick: BLUETTI Elite 400" and the short answer) is out of stock at BLUETTI, the only seller the page links for it. The header line gives "$1,599 … (checked 2026-12-22)" with no sold-out note.

## 5. [bluetti-elite-200-v2-200w-solar-kit](https://dealectric.com/bluetti-elite-200-v2-200w-solar-kit)

| # | Claim | Where | Store now (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | $1,299 on bluettipower.com | header, code block | variant 46645791162587 "Elite 200 V2 + 200W Solar" US$1,299.00 (12:00) | correct |
| 2 | DEALECTRIC → $1,234.05, saves $64.95 (5%), last passed 2026-12-23 | header, code block | checkout: "DEALECTRIC (-$64.95)", subtotal $1,234.05 (12:24) | correct |
| 3 | "BLUETTI dispatches from Jan 25, 2027 (200 W panel)" / "the 200 W panel ships Jan 25" | stock line, alt line | kit selected: station "expected to ship on January 20 for orders placed on or after Dec. 13", option note "*200W panel ships from 1.25" (12:00) | correct |
| 4 | Growatt INFINITY 2000 PRO + 1× 200 W $1,048 | alt line | variant 46404481253563 $1,048.00, available, "US Local Warehouse, Free Shipping" (12:01) | correct |
| 5 | Growatt "$151 less" | alt line | $1,299 − $1,048 = $251 (or $186.05 against the after-code $1,234.05) | wrong |
| 6 | Growatt "ships now" | alt line | Add to cart, no pre-order note | correct |
| 7 | /go/growatt-infinity-2000-pro-1-200-w-solar-panel | alt line | 302 → growattstore variant 46404481253563 (1*200W) = merchant_url | correct |
| 8 | /go/bluetti-elite-200-v2-200w-solar-kit opens checkout with kit + DEALECTRIC | buy | 302 → bluettipower.com/cart/46645791162587:1?discount=DEALECTRIC; the variant is the kit | correct |

### Findings
- **Arithmetic is wrong on the alternative line.** "Close match that ships now: Growatt INFINITY 2000 PRO + 1× 200 W Solar Panel Kit, … one 200 W panel, $151 less, $1,048". Growatt shows $1,048.00 and BLUETTI $1,299.00, a $251 difference (read 12:00–12:01 UTC). Fix: "$251 less than the kit's $1,299 store price ($186.05 less than $1,234.05 with code DEALECTRIC), $1,048".

## 6. [best-3-channel-dash-cam-under-200](https://dealectric.com/best-3-channel-dash-cam-under-200)

| # | Claim | Where | Store now (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | N4S $209.99 on vantrue.com | header, table, SA, use table | Nexus 4S $209.99 (cmp $359.99), available (11:59) | correct |
| 2 | AFECTRIC → $189, saves $20.99 | header, table | checkout: Order discount −$20.99, total $189.00 (12:22) | correct |
| 3 | /go/vantrue-nexus-4s | header, table, use table | 302 → vantrue.com/cart/50840465441077:1?discount=AFECTRIC (N4S variant) | correct |
| 4 | "$209.99 on vantrue.com on 2026-12-16, $9.99 over budget" | SA | still $209.99 | correct |
| 5 | "Vantrue lists Dec 25, 2026 as the ship date" | SA, use table, sources | "United States: Order Now – Shipping Starts Around Dec. 25." (12:00) | correct |
| 6 | Redtiger F17 $149.99, $142.50 in the cart after the automatic discount | SA, table, use table, sources | "No sd card" variant $149.99; checkout Order discount −$7.49, total $142.50 (12:25) | correct |
| 7 | Vantrue OnDash N4 in stock at $99.99 | SA, use table, sources | $99.99, available, "Ships Fast from Local Warehouses" (12:00) | correct |
| 8 | N4S "(pre-order, ships Dec 25, 2026)" | table | as #5 | correct |
| 9 | Redtiger F17 link | table | F17 3-Channel 4K page on redtigercam.com | correct |
| 10 | Rexing C3 $129.99; Buy More, Save More – $8 Off → $121.99 | table, Not recommended, sources | $129.99; checkout "BUY MORE, SAVE MORE – $8 OFF −$8.00" (12:25) | correct |
| 11 | Rexing C3 GPS Logger $29.99 | table, prose | $29.99, available | correct |
| 12 | /go/rexing-c3 | table | 302 → C3 product = merchant_url | correct |
| 13 | N4 $99.99, $90 with AFECTRIC (saves $9.99) | table | checkout −$9.99, total $90.00 (12:22) | correct |
| 14 | /go/vantrue-ondash-n4 | table, use table | 302 → cart 44453310464309 (N4) ?discount=AFECTRIC | correct |
| 15 | Vantrue GPS mount $21.99 | table | Suction Cup / Adhesive GPS Mount $21.99 | correct |
| 16 | Botslab G980H $239.99, $196.80 with AA18 (saves $43.19) | table, use table | checkout −$43.19, total $196.80 (12:24) | correct |
| 17 | /go/botslab-g980h-4-camera-dash-cam | table, use table | 302 → cart 50741246689572 (G980H) ?discount=AA18 | correct |
| 18 | "Botslab's Save $10 On $100+ sale takes 4% off at checkout by itself ($229.99)" | table | plain cart: subtotal $239.99, no discount line, total $239.99 (12:25) | wrong |
| 19 | "Botslab: Christmas Extra Savings, no end date given: $10 off $100+, $30 off $250+, $90 off $600+ (on now)" | store sales line | sale page no longer has these tiers; it shows "13% OFF" item deals, some with a code (e.g. "Code: mch13") (12:27) | wrong |
| 20 | Vantrue Voltage Display Hardwire Kit $29.99; $209.99 + $29.99 = $239.98 | prose | $29.99 | correct |
| 21 | Redtiger hardwire kit $35.99; $142.50 + $35.99 = $178.49; $185.98 before | prose, use table | RTH30GS $35.99 | correct |
| 22 | "without the code Botslab's cart takes its automatic “Save $10 On $100+” discount, to $229.99 (read 2026-12-06)" | use table | as #18 | wrong |
| 23 | Botslab "tested in Botslab's cart 2026-12-22" (row) vs "last passed 2026-12-23" (use table) | table / use table | two different test dates for the same code | inconsistent |
| 24 | Vantrue N4 Pro S at $294.99 | prose | Nexus 4 Pro S $294.99 | correct |
| 25 | "the Redtiger F17 Elite at $227.98 on Redtiger's store" | prose | cheapest orderable F17 Elite variant $289.99 ("the Basic: F17 Elite + Hardwire Kit"); "F17ELITE 4" $259.99 unavailable (12:16) | wrong |

### Findings
- **Botslab's automatic $10 discount is gone.** The table says "Botslab's Save $10 On $100+ sale takes 4% off at checkout by itself ($229.99) on botslab.com, 2026-12-22", and the use table says "without the code Botslab's cart takes its automatic “Save $10 On $100+” discount, to $229.99 (read 2026-12-06)". A plain cart for variant 50741246689572 (G980H, no code) shows subtotal $239.99, no discount line, total $239.99 (12:25 UTC). Fix: "$239.99 on botslab.com; no automatic discount in the cart (read 2026-12-23)". The use table's conclusion still holds (over $200 without AA18).
- **The Botslab store-sales line is stale.** "Botslab: Christmas Extra Savings, no end date given: $10 off $100+, $30 off $250+, $90 off $600+ (on now)". botslab.com/pages/botslab-christmas-sale (12:27 UTC) has none of those tiers ("Extra Savings", "$100+", "$250", "$600" not on the page). It now shows "Merry Christmas, Merry Savings, 13% OFF" item deals, e.g. "G980H 4-Camera Bundle … $256.99, Christmas Savings: $38". Fix: drop the tier line, or restate it as the page's current item deals.
- **F17 Elite price is stale.** "Left out for being over: the Vantrue N4 Pro S at $294.99, and the Redtiger F17 Elite at $227.98 on Redtiger's store." Redtiger now lists the F17 Elite from $289.99 (Basic: F17 Elite + Hardwire Kit, orderable). The $259.99 "F17ELITE 4" is unavailable (12:16 UTC). Fix: "the Redtiger F17 Elite at $289.99 (with hardwire kit) on Redtiger's store". It is still over budget.
- **Inconsistent:** the Botslab row says "tested in Botslab's cart 2026-12-22" and "tested 2026-12-22", while the use table says "(tested daily in Botslab's cart, last passed 2026-12-23)". The code did pass today (12:24 UTC); fix one date to match the other.

## 7. [birdbuddy-home-alternatives-selectable-native-4k-video](https://dealectric.com/birdbuddy-home-alternatives-selectable-native-4k-video)

| # | Claim | Where | Store now (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | Birdfy Feeder Metal 2 4K $199.99 on birdfy.com | header, table, prose | $199.99 (cmp $279.99), available, single variant (12:17) | correct |
| 2 | /go/birdfy-feeder-metal-2-4k | header, table | 302 → birdfy-feeder-metal-4k = merchant_url | correct |
| 3 | Kiwibit 2 Pro (AI by Subscription) $199.99 | table, prose | variant 54309405589787 "AI by Subscription" $199.99, available | correct |
| 4 | /go/kiwibit-bird-feeder-2-pro-ai-by-subscription | table | 302 → Impact link, u= kiwibit …?variant=54309405589787 = merchant_url | correct |
| 5 | Birdfy Cam 2 4K $99.99; $90 with DEALECTRIC10 (saves $9.99) | table | $99.99; checkout −$9.99 → $90.00 (12:26) | correct |
| 6 | /go/birdfy-cam-2-4k | table | 302 → birdfy-cam-2-4k = merchant_url | correct |
| 7 | Kiwibit 2 Pro Lifetime AI $269.99 | table | variant 54309405622555 $269.99; cart $269.99, no automatic discount (12:30) | correct |
| 8 | /go/kiwibit-bird-feeder-2-pro-bw513-lifetime-ai-included | table | 302 → Impact, u= …?variant=54309405622555 = merchant_url | correct |
| 9 | Kiwibit 2 Mini Green AI by Subscription $109.99 | table | variant 52370986926363 "AI by Subscription / Green" $109.99, available | correct |
| 10 | /go/kiwibit-bird-feeder-2-mini-bw514-ai-by-subscription | table | 302 → Impact, u= …?variant=52370986926363 = merchant_url | correct |
| 11 | Kiwibit BW511 Solar Panel Kit Lifetime AI $179.99 | table | $179.99, available | correct |
| 12 | /go/kiwibit-bird-feeder-4k-solar-panel-kit-lifetime-ai | table | 302 → Impact, u= kiwibit.com/products/bird-feeder-solar-panel-kit-lifetime-ai = merchant_url | correct |
| 13 | Birdbuddy Home (Basic) $199, manual identification | table | "Basic … Manual bird identification … Birdbuddy Home only $199" (12:18) | correct |
| 14 | Birdbuddy link ?plan=basic | table | Birdbuddy Home page with the Basic plan | correct |
| 15 | Birdfy: Christmas Sales, Dec 1–28: FREE Gift Packaging (on now) | store sales line | "Enjoy FREE Gift Packaging This Christmas!", "December 01 - December 28" (12:28) | correct |
| 16 | "the same price at their US stores … $199.99 and $199.99" | prose | both $199.99 | correct |

No findings. The header Pick and the short answer name the same product, and it is in stock.

---

## Totals

| Page | Checked | Correct | Wrong | Inconsistent | CNV | Pick |
|---|---|---|---|---|---|---|
| cd-player-with-am-fm-radio | 30 | 16 | 12 | 2 | 0 | 1 |
| magnetic-work-light-under-30-300-lumens-for-an-hour | 16 | 10 | 2 | 1 | 3 | 0 |
| xgimi-horizon-20 | 4 | 4 | 0 | 0 | 0 | 0 |
| how-much-usable-energy-do-4-kwh-power-stations-deliver-measured | 32 | 19 | 12 | 1 | 0 | 1 |
| bluetti-elite-200-v2-200w-solar-kit | 8 | 7 | 1 | 0 | 0 | 0 |
| best-3-channel-dash-cam-under-200 | 25 | 20 | 4 | 1 | 0 | 0 |
| birdbuddy-home-alternatives-selectable-native-4k-video | 16 | 16 | 0 | 0 | 0 | 0 |
| **All** | **131** | **92** | **31** | **5** | **3** | **2** |

```json
{"pages": [
 {"page": "cd-player-with-am-fm-radio", "checked": 30, "correct": 16, "wrong": 12, "inconsistent": 2, "cnv": 0, "pick": 1},
 {"page": "magnetic-work-light-under-30-300-lumens-for-an-hour", "checked": 16, "correct": 10, "wrong": 2, "inconsistent": 1, "cnv": 3, "pick": 0},
 {"page": "xgimi-horizon-20", "checked": 4, "correct": 4, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "checked": 32, "correct": 19, "wrong": 12, "inconsistent": 1, "cnv": 0, "pick": 1},
 {"page": "bluetti-elite-200-v2-200w-solar-kit", "checked": 8, "correct": 7, "wrong": 1, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-3-channel-dash-cam-under-200", "checked": 25, "correct": 20, "wrong": 4, "inconsistent": 1, "cnv": 0, "pick": 0},
 {"page": "birdbuddy-home-alternatives-selectable-native-4k-video", "checked": 16, "correct": 16, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0}
],
 "findings": [
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "short answer", "quote": "It is sold out at Target (read 2026-12-20), where it was last listed at $26.49 (read 2026-12-18)", "store": "Target A-53791664 GPX BC112B: $26.49, Add to cart enabled, Shipping arrives by Wed, Jan 6 (pickup not available)", "read_utc": "12:09", "fix": "It is $26.49 at Target and ships by Jan 6 (read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "table row GPX BC112B, price cell", "quote": "Sold out at Target (read 2026-12-20). Last listed at $26.49 (read 2026-12-18)", "store": "Target: $26.49, ships, Add to cart enabled", "read_utc": "12:09", "fix": "$26.49 at Target (read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "table row Jensen CD-560, price cell", "quote": "$49.99, was $65.99 (Target, 2026-11-08)", "store": "Target A-15118122: $49.99, no reg/was price shown", "read_utc": "12:09", "fix": "$49.99 at Target (read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "table row Sony CFD-S70, price cell", "quote": "$135 on Amazon (checked 2026-12-22)", "store": "Amazon B01LXOEZGH: buy box 'Buy Used: $134.99' + $12.61 delivery (THB Electronics, Used - Very Good); no new featured offer; new from $353.00 (Topussd, third party)", "read_utc": "12:05", "fix": "Amazon: used from $134.99 + $12.61 shipping; new from $353.00 from third-party sellers (read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "inconsistent", "where": "table row Sony CFD-S70, name link", "quote": "Sony CFD-S70", "store": "name link goes to porterelectronics.com (refurbished $159.99, in stock) while the row's price and buy link are Amazon", "read_utc": "12:09", "fix": "Link the name to the Amazon listing or the product page; keep Porter in the sources"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "inconsistent", "where": "table row Jensen CD-490, name link", "quote": "$50.52 on Amazon (checked 2026-12-22)", "store": "name link goes to Target A-1009964438 ($62.99 reg $69.29, sold & shipped by Diddly Deals) while the row quotes and links Amazon ($50.52, sold by Amazon.com)", "read_utc": "12:09", "fix": "Link the name to the Amazon listing B09V3FZS3Q"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "table row Panasonic SC-PM270, price cell", "quote": "unavailable on Amazon (read 2026-11-07)", "store": "Amazon B0CZ9Q8332: no featured offer; new from $194.47 (Whole Premium Store), also $225.99", "read_utc": "12:07", "fix": "not sold by Amazon itself; new from $194.47 (Whole Premium Store, read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "prose, Bluetooth price comparison", "quote": "costs $23.50 more than the sold-out GPX BC112B’s last listed Target price of $26.49 (read 2026-12-18)", "store": "GPX BC112B $26.49 at Target, ships", "read_utc": "12:09", "fix": "costs $23.50 more than the GPX BC112B's $26.49 at Target (read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "prose, Sony's price", "quote": "the Sony CFD-S70 is $135 on Amazon (checked 2026-12-08)", "store": "Amazon B01LXOEZGH: used $134.99 + $12.61 (THB Electronics); new from $353.00 (third party); GPX also not sold out", "read_utc": "12:05", "fix": "the Sony CFD-S70 is $134.99 used on Amazon (new from $353.00 from third-party sellers, read 2026-12-23); new, that is about 13.3 times the GPX BC112B's $26.49 at Target"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "use table, GPX row", "quote": "Both bands and 6 C cells. Sold out at Target (read 2026-12-20). Last listed at $26.49 (read 2026-12-18)", "store": "Target: $26.49, ships", "read_utc": "12:09", "fix": "Both bands and 6 C cells. $26.49 at Target (read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "use table, Sony row", "quote": "has a cassette deck; $135 on Amazon (checked 2026-12-08)", "store": "Amazon: used $134.99 + shipping; new from $353.00 (third party)", "read_utc": "12:05", "fix": "has a cassette deck; used from $134.99 on Amazon, new from $353.00 (read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "prose, AM or FM section", "quote": "The GPX BC112B also receives AM and is sold out at Target (read 2026-12-20).", "store": "Target: $26.49, ships", "read_utc": "12:09", "fix": "The GPX BC112B also receives AM and is $26.49 at Target (read 2026-12-23)."},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "sources", "quote": "GPX BC112B: sold out at Target (read 2026-12-20). Last listed at $26.49 (read 2026-12-18).", "store": "Target: $26.49, ships", "read_utc": "12:09", "fix": "GPX BC112B: $26.49 at Target, ships (read 2026-12-23)."},
 {"page": "cd-player-with-am-fm-radio", "verdict": "wrong", "where": "sources", "quote": "Sony CFD-S70: $135 on Amazon (checked 2026-12-08)", "store": "Amazon: used $134.99 + $12.61; new from $353.00 (third party)", "read_utc": "12:05", "fix": "Sony CFD-S70: used from $134.99 on Amazon, new from $353.00 from third-party sellers (read 2026-12-23)"},
 {"page": "cd-player-with-am-fm-radio", "verdict": "pick", "where": "header Pick vs short answer", "quote": "Pick: Sony CFD-S70, buy on Amazon", "store": "short answer names the GPX BC112B as the best fit; header names the Sony", "read_utc": "11:56", "fix": "Pick: GPX BC112B, $26.49 at Target"},
 {"page": "magnetic-work-light-under-30-300-lumens-for-an-hour", "verdict": "wrong", "where": "table row IMALENT GR36, buy cell", "quote": "$22.07 with code DZYJ10YHM entered at checkout (8% off, saves $1.91; tested in IMALENT's cart 2026-12-20)", "store": "imalentstore.com checkout, variant 42125897039954 ($23.98): code via link attached nothing; typed in the discount box -> 'Enter a valid discount code', total $23.98", "read_utc": "12:21", "fix": "$23.98 on imalentstore.com; no working code (DZYJ10YHM refused in IMALENT's checkout 2026-12-23)"},
 {"page": "magnetic-work-light-under-30-300-lumens-for-an-hour", "verdict": "wrong", "where": "use table, IMALENT row", "quote": "$22.07 through this link with code DZYJ10YHM (tested daily in IMALENT's cart, last passed 2026-12-20)", "store": "code refused: 'Enter a valid discount code', total $23.98", "read_utc": "12:21", "fix": "$23.98 on imalentstore.com through this link"},
 {"page": "magnetic-work-light-under-30-300-lumens-for-an-hour", "verdict": "inconsistent", "where": "table row GEARWRENCH GWSL1000", "quote": "$27.80 (The Home Depot, 2026-12-13)", "store": "price is Home Depot's ($27.80, homedepot.com/p/.../330804357, correct today) but the row links GEARWRENCH's own page", "read_utc": "12:12", "fix": "Link the Home Depot listing beside its $27.80 price"},
 {"page": "magnetic-work-light-under-30-300-lumens-for-an-hour", "verdict": "cnv", "where": "table row Wurkkos FC11C, price", "quote": "$19.99 (Wurkkos, 2026-12-13)", "store": "every Wurkkos host: Cloudflare 403 to curl/WebFetch, nginx 404 in Agent Chrome (store home too)", "read_utc": "12:10", "fix": "re-read when the store answers"},
 {"page": "magnetic-work-light-under-30-300-lumens-for-an-hour", "verdict": "cnv", "where": "table row Wurkkos FC11C, link", "quote": "Wurkkos's page", "store": "gopirates.wurkkos.com product URL returns nginx 404 / Cloudflare challenge; could not tell outage from block", "read_utc": "12:10", "fix": "re-check the link"},
 {"page": "magnetic-work-light-under-30-300-lumens-for-an-hour", "verdict": "cnv", "where": "prose", "quote": "Wurkkos showed a December 18, 2026 sale end.", "store": "Wurkkos unreachable; the stated sale end has passed, so 'fit the cap at their sale prices' needs a fresh read", "read_utc": "12:10", "fix": "re-read the FC11C price; drop the passed sale-end date"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "short answer", "quote": "worked out to $0.49 per measured Wh at its last listed price", "store": "bluettipower.com Elite 400: US$1,599.00, Out of Stock; 1,599 / 3,070 = $0.52", "read_utc": "12:01", "fix": "worked out to $0.52 per measured Wh at its last listed $1,599"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "table row Elite 400, price per measured Wh", "quote": "$0.49 at the last listed price (1,499 / 3,070)", "store": "last listed US$1,599.00 (Out of Stock)", "read_utc": "12:01", "fix": "$0.52 at the last listed price (1,599 / 3,070)"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "inconsistent", "where": "table row Elite 400", "quote": "$1,599 (sold out; last listed price) on bluettipower.com, 2026-12-22", "store": "same row computes per-Wh from 1,499 while the price cell says $1,599 last listed", "read_utc": "12:01", "fix": "use $1,599 in both cells"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "table row Jackery HomePower 3600 Plus, order state", "quote": "2× 200 W kit: Pre-order · Ships by Jan. 23 (Jackery, read 2026-12-18)", "store": "jackery.com: 'HP3600Plus: Pre-order · Ships by Jan. 15', '200W (x2): Pre-order · Ships by Mar. 22', 'If your order is a bundle, it will be split into separate parcels.'", "read_utc": "12:03", "fix": "2× 200 W kit: pre-order; station ships by Jan. 15, the two panels by Mar. 22 (Jackery, read 2026-12-23)"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "prose, price per usable Wh", "quote": "The Elite 400 worked out to $0.49 per measured Wh ($1,499 last listed / 3,070 Wh).", "store": "last listed US$1,599.00", "read_utc": "12:01", "fix": "The Elite 400 worked out to $0.52 per measured Wh ($1,599 last listed / 3,070 Wh)."},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "prose, price per usable Wh", "quote": "Jackery lists it as “Pre-order · Ships by Jan. 23” (read 2026-12-18).", "store": "station ships by Jan. 15, 200W (x2) by Mar. 22, split parcels", "read_utc": "12:03", "fix": "Jackery lists the station as shipping by Jan. 15 and the two panels by Mar. 22 (read 2026-12-23)."},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "prose, Elite 400 over Elite 300", "quote": "cost $200 more at its last listed price ($1,499 − $1,299), or $0.50 per extra Wh", "store": "Elite 400 last listed $1,599, Elite 300 $1,299", "read_utc": "12:01", "fix": "cost $300 more at its last listed price ($1,599 − $1,299), or $0.75 per extra Wh"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "use table, low cost per usable Wh", "quote": "Both round to $0.49 per measured Wh using the Elite 400’s last listed price", "store": "Elite 400 $1,599 / 3,070 = $0.52; Elite 300 $0.49", "read_utc": "12:01", "fix": "Elite 300 $0.49 per measured Wh; Elite 400 $0.52 at its last listed $1,599"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "use table, need panels included", "quote": "$2,549 at Jackery, “Pre-order · Ships by Jan. 23” (read 2026-12-18)", "store": "station ships by Jan. 15, 200W (x2) by Mar. 22", "read_utc": "12:03", "fix": "$2,549 at Jackery, pre-order: station by Jan. 15, panels by Mar. 22 (read 2026-12-23)"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "use table, need panels included", "quote": "with delivery Feb. 10–12", "store": "Amazon B0FMXCPWBN Jackery HomePower 3600 Plus & 2x200W, $2,549.00, Jackery Inc: 'FREE delivery February 3 - 5'", "read_utc": "12:06", "fix": "with delivery Feb. 3–5 (read 2026-12-23)"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "bottom buy line", "quote": "BLUETTI Elite 400 (last listed at $1,499 on bluettipower.com (read 2026-12-16), sold out (read 2026-12-18)", "store": "US$1,599.00, Out of Stock", "read_utc": "12:01", "fix": "BLUETTI Elite 400 (last listed at $1,599 on bluettipower.com, sold out, read 2026-12-23)"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "sources", "quote": "Elite 400 sold out at BLUETTI (read 2026-12-18), last listed at $1,499 (read 2026-12-16)", "store": "US$1,599.00, Out of Stock", "read_utc": "12:01", "fix": "Elite 400 sold out at BLUETTI, last listed at $1,599 (read 2026-12-23)"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "wrong", "where": "sources", "quote": "HomePower 3600 Plus + 2× 200 W $2,549, “Pre-order · Ships by Jan. 23”", "store": "station ships by Jan. 15, 200W (x2) by Mar. 22, split parcels", "read_utc": "12:03", "fix": "HomePower 3600 Plus + 2× 200 W $2,549, pre-order: station by Jan. 15, panels by Mar. 22 (read 2026-12-23)"},
 {"page": "how-much-usable-energy-do-4-kwh-power-stations-deliver-measured", "verdict": "pick", "where": "header Pick / short answer", "quote": "Pick: BLUETTI Elite 400: $1,599 on bluettipower.com (checked 2026-12-22)", "store": "Elite 400 Out of Stock at BLUETTI, the only seller the page links for it", "read_utc": "12:01", "fix": "Pick a product that can be ordered (e.g. the Elite 300 on pre-order at $1,234.05 through the link), or label the header pick as sold out"},
 {"page": "bluetti-elite-200-v2-200w-solar-kit", "verdict": "wrong", "where": "alternative line", "quote": "one 200 W panel, $151 less, $1,048", "store": "Growatt INFINITY 2000 PRO + 1*200W $1,048.00 (us.growattstore.com); BLUETTI kit $1,299.00: difference $251 ($186.05 vs the after-code $1,234.05)", "read_utc": "12:01", "fix": "one 200 W panel, $251 less, $1,048"},
 {"page": "best-3-channel-dash-cam-under-200", "verdict": "wrong", "where": "table row Botslab G980H, price cell", "quote": "Botslab's Save $10 On $100+ sale takes 4% off at checkout by itself ($229.99)", "store": "botslab.com plain cart, variant 50741246689572: subtotal $239.99, no discount line, total $239.99", "read_utc": "12:25", "fix": "$239.99 on botslab.com; no automatic discount in the cart (read 2026-12-23)"},
 {"page": "best-3-channel-dash-cam-under-200", "verdict": "wrong", "where": "store sales line", "quote": "Botslab: Christmas Extra Savings, no end date given: $10 off $100+, $30 off $250+, $90 off $600+", "store": "botslab.com/pages/botslab-christmas-sale: no tiers; shows '13% OFF' item deals (e.g. G980H 4-Camera Bundle $256.99, some with a code such as mch13)", "read_utc": "12:27", "fix": "drop the tier line or restate the page's current item deals"},
 {"page": "best-3-channel-dash-cam-under-200", "verdict": "wrong", "where": "use table, side-window coverage", "quote": "without the code Botslab's cart takes its automatic “Save $10 On $100+” discount, to $229.99 (read 2026-12-06)", "store": "plain cart $239.99, no discount", "read_utc": "12:25", "fix": "without the code Botslab's cart stays at $239.99 (read 2026-12-23)"},
 {"page": "best-3-channel-dash-cam-under-200", "verdict": "inconsistent", "where": "table row Botslab vs use table", "quote": "last passed 2026-12-23); the store", "store": "the table row says 'tested in Botslab's cart 2026-12-22' for the same AA18 code; AA18 passed today ($196.80)", "read_utc": "12:24", "fix": "use one test date in both places"},
 {"page": "best-3-channel-dash-cam-under-200", "verdict": "wrong", "where": "prose, where the line was drawn", "quote": "and the Redtiger F17 Elite at $227.98 on Redtiger's store", "store": "redtigercam.com F17 Elite: cheapest orderable $289.99 (the Basic: F17 Elite + Hardwire Kit); F17ELITE 4 $259.99 unavailable", "read_utc": "12:16", "fix": "and the Redtiger F17 Elite at $289.99 (with hardwire kit) on Redtiger's store"}
 ]}
```
