# Blind audit a2, 2026-12-13 (reads 17:37 to 18:09 UTC)

Pages fetched with curl at 17:37 UTC. Store pages read in the agent's Chrome (background tabs; Shopify answered curl with 429), Amazon without the tag, /go/ links resolved as the linkcheck bot only (all 302; every store URL matches offers.json merchant_url). Codes tested in the store's own cart (cart.js) and, for soundcore, in the checkout via `us.soundcore.com/cart/<variant>:1?discount=...`. Nothing bought.

Housekeeping note: my soundcore test briefly added the Boom Go 3i and Select 4 Go to the www.soundcore.com cart that the shared Chrome profile already held (it also holds an AeroClip 2 that was not mine). I removed both of my items afterwards. The AeroClip 2 is still there.

---

## sabrent-discount-codes

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| SABRENT USB4 NVMe enclosure $89.99 on Amazon (checked 2026-12-13) | table Price / After code | $89.99, Amazon.com seller, B0FVPMBYCS "SABRENT USB4 NVMe SSD Enclosure ... (EC-U4TN)", in stock (17:47) | correct |
| Same $89.99 | prose | same | correct |
| Amazon link B0FVPMBYCS | table + prose | lands on the EC-U4TN, same ASIN | correct |
| Product-name link /sabrent-ec-u4tn-usb4-nvme-enclosure-amazon | table | 200, the EC-U4TN product page | correct |

No findings.

## anywherecam-eagle-4g-pro

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $299 at AnywhereCam, verified 2026-12-13 | title, price line | anywhere.cam Eagle 4G Pro $299.00, "In Stock. Ready to ship immediately." (17:39) | correct |
| /go/anywherecam-eagle-4g-pro | buy link + button | 302 Awin → anywhere.cam/products/eagle-4g-pro (= merchant_url), the Eagle 4G Pro | correct |
| Data plan $18.67 a month per camera | spec row + caveat | "$18.67 monthly", "$18.67 per camera for unlimited usage" | correct |
| $80 Outpost Kit | spec row | Outpost Kit $80.00, available (17:52) | correct |

No findings.

## phrozen-sonic-saber-blade-replacement-kit

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $10 at Phrozen, verified 2026-12-13 | title, price line | us.phrozen3d.com $10.00 (compare $20.00), USD (17:39) | correct |
| Sold out on Phrozen's US store, 2026-12-13 | header + caveat | variant available: false | correct |
| About 50 cents a blade | intro | $10 / 20 = $0.50 | correct |
| /go/phrozen-sonic-saber-blade-replacement-kit | buy link | 302 Awin → us.phrozen3d.com/products/sonic-saber-blade-replacement-kit (= merchant_url) | correct |

No findings. (The product is sold out, but this is a product page that says so in its title; I did not count it as a pick problem.)

## 3dmakerpro-mole-3d-scanner

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Store price $194 (list $649), Standard | price line | Mole Standard $194.00, compare $649.00, available (17:39) | correct |
| MO15: $15 off, $179 after | title, code line | cart: MO15 applicable, -$15.00, total $179.00 (17:41) | correct |
| Save15: $15 off, $179 | code list | cart: -$15.00, $179.00 (17:41) | correct |
| TSMC: $15 off, $179 | code list | cart: -$15.00, $179.00 (17:55) | correct |
| Buy link applies MO15 | buy line | 302 Awin → store.3dmakerpro.com/discount/MO15?redirect=/products/mole (= merchant_url product) | correct |
| "now its cheapest" | intro | Mole $194 < Fox $199, Seal Lite $215 (both read 17:51-17:52), others in offers.json higher | correct |
| "the first code saves the most" | code note | all three take $15; none saves more | correct |

No findings.

## best-75-percent-hall-effect-keyboard-under-100

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | TK75 TMR $99.99, $90 with GK10 (saves $9.99) | header Pick, table, choice table | gamakay.com $99.99 (list $159.99) all variants in stock; cart GK10 -$9.99 → $90.00 (17:42) | correct |
| 2 | /go/gamakay-tk75-tmr | header, table, choice table | 302 Awin → TK75 TMR product page (= merchant_url) | correct |
| 3 | TK75 TMR name link /gamakay-tk75-tmr | table | 200, TK75 TMR page | correct |
| 4 | TK75 TMR in stock 2026-11-29 | short answer, choice table | still in stock | correct |
| 5 | Yunzii RT75 Pro $79.99, $76.00 in cart with "5% OFF ON ALL" | table, choice table, sources | $79.99 (list $94.99); cart auto discount "5% OFF ON ALL" -$3.99 → $76.00 (17:55) | correct |
| 6 | RT75 Pro ships now (read 2026-12-08) | table, choice table | Add to cart, no pre-order notice, "2 Business Day Shipping" | correct |
| 7 | Yunzii links (name + "Yunzii's page", variant 48044292899058) | table | Black / Outemu Magnetic Red Switch | correct |
| 8 | RT75 Pro $82.99 on Amazon | choice table, sources | B0FS1TBYNC $82.99, sold by Yunzii Keyboard, in stock (17:54) | correct |
| 9 | Amazon link B0FS1TBYNC | sources | RT75 PRO Black, Red Switch | correct |
| 10 | HE75 V2 $89.99 on Amazon | table, choice table, sources | B0GVJ8DM2C $89.99, sold by EPOMAKER (17:54) | correct |
| 11 | Amazon link B0GVJ8DM2C | table | HE75 V2 | correct |
| 12 | HE75 V2 name link epomaker.com | table | HE75 V2 product | correct |
| 13 | HE75 V2 $89.99 at Epomaker | choice table, sources | $89.99, in stock (17:50) | correct |
| 14 | NS75 $69.99, $63 with GK10 (saves $6.99) | table, choice table, prose | $69.99 (list $99.99); cart GK10 -$6.99 → $63.00 (17:55) | correct |
| 15 | /go/gamakay-ns75 | table, choice table | 302 Awin → NS75 (= merchant_url) | correct |
| 16 | NS75 name link | table | 200 | correct |
| 17 | NS75 in stock 2026-11-29 | choice table | in stock | correct |
| 18 | TK75HE V2 $84.99, $76.50 with GK10 (saves $8.49) | table, choice table, prose | $84.99 (list $109.99); cart GK10 -$8.49 → $76.50 (17:42) | correct |
| 19 | /go/gamakay-tk75he-v2 | table, choice table | 302 Awin → TK75HE V2 (= merchant_url) | correct |
| 20 | TK75HE V2 name link | table | 200 | correct |
| 21 | TK75HE V2 in stock 2026-11-29; sold in ANSI or ISO | choice table | in stock; ANSI, ISO DE, ISO UK variants | correct |
| 22 | MCHOSE Jet 75 (Black Topographic) link newegg.com/p/N82E16823942020 | table (name + buy) | lands on Item N82E16823942019, "MCHOSE Jet 75 ... Hall Effect Black Gaming Keyboard ... Black", colour options Black / White only | wrong |
| 23 | Jet 75 $79.99 on newegg.com (read 2026-12-08) | table, choice table, prose | $76.99, sold and shipped by Newegg, for the plain Black; no Black Topographic offered (17:46) | wrong |
| 24 | MCHOSE's own page gone on 2026-12-04 | table | past state | could not verify (historical) |
| 25 | Jet 75 $84.79 on amazon.com on 2026-11-21 | prose, sources | B0F9Y2SFSN (right product, Black Topographic) now shows no featured offer, "See All Buying Options" (17:47) | could not verify (past price; listing has no buy box now) |
| 26 | Amazon link B0F9Y2SFSN | sources | lands on Jet 75 Black Topographic | correct |
| 27 | HE80 $62.99 on Amazon | table, choice table | B0F63CW4HT $62.99, sold by EPOMAKER, in stock (17:54) | correct |
| 28 | Amazon link B0F63CW4HT | table | HE80 | correct |
| 29 | HE80 name link (variant 48617034121524) | table | HE80 Black | correct |
| 30 | HE80 $69.99 at Epomaker | choice table, sources | $69.99 (17:50) | correct |
| 31 | HE80 lower of the two wired-only boards and lowest price on the page | choice table | $62.99 is below Jet 75 ($76.99), NS75 via link ($63.00), AULA ($69.99) | correct |
| 32 | HE75 V2 TMR $129.99 on Amazon | prose, sources | B0H3TYQGH6 $129.99, sold by EPOMAKER | correct |
| 33 | Amazon link B0H3TYQGH6 | prose, sources | HE75 V2 TMR | correct |
| 34 | HE75 V2 TMR $129 at Epomaker (2026-12-12) | prose, sources | $129.00 (17:51) | correct |
| 35 | AULA Hero 75 HE $69.99 on Amazon (2026-12-08) | prose | B0HBWXT7HK $69.99, sold by i.VALUX (18:09) | correct |
| 36 | Every row cost $100 or less on 2026-11-21 | prose | past state | could not verify (historical) |
| 37 | NS75 and TK75HE V2 cost less than HE75 V2 | choice table | $69.99 / $84.99 < $89.99 | correct |

### Findings

1. **wrong, link.** Table row "[MCHOSE Jet 75 (Black Topographic)](https://www.newegg.com/p/N82E16823942020)" and its "newegg.com" buy link. Newegg opens Item N82E16823942019, titled "MCHOSE Jet 75 Rapid Trigger Keyboard 75%, Hall Effect Black Gaming Keyboard ... Black". The colour picker offers Black and White only, with no Black Topographic. Read 17:46 and 17:48 UTC. Fix: link a Black Topographic listing that exists, or rename the row "MCHOSE Jet 75 (Black)" to match what Newegg sells.
2. **wrong, price.** "$79.99 on newegg.com (read 2026-12-08)" (table), "the MCHOSE Jet 75 is $79.99 on newegg.com, read 2026-12-08" (choice table) and "the Black Topographic version, $79.99 on 2026-12-08" (prose). Newegg now shows $76.99, sold and shipped by Newegg, for the plain Black Jet 75. Black Topographic is not offered. Read 17:46 UTC. Fix: "$76.99 on newegg.com for the Black version (read 2026-12-13); Newegg no longer offers the Black Topographic".

## silent-hall-effect-keyboard

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | TK75HE V2 (Phoenix V3) $84.99, $76.50 with GK10 | header Pick, table, use table, prose | ANSI Black Phoenix V3 $84.99; cart GK10 → $76.50 (17:42) | correct |
| 2 | /go/gamakay-tk75he-v2 | header, table, use table | 302 → TK75HE V2 (= merchant_url) | correct |
| 3 | TK75HE V2 name link | table | 200 | correct |
| 4 | TK75HE V2, NS75, TK75 TMR in stock 2026-11-29 | short answer, use table, prose | all three in stock | correct |
| 5 | Phoenix V3 switches from $13.99 | short answer, prose, sources | Hall Effect V3 switches, Phoenix V3 $13.99 (list $19.99), available | correct |
| 6 | Phoenix V3 and Mercury V3 versions same price ($0 difference) | table, prose, sources | every TK75HE V2 variant $84.99 | correct |
| 7 | TK75HE V2 $84.99, list $109.99, no end date (2026-12-04) | prose, sources | $84.99, compare $109.99 | correct |
| 8 | NS75 $69.99, $63 with GK10 | table, use table, prose, sources | $69.99 (list $99.99); cart → $63.00 (17:55) | correct |
| 9 | /go/gamakay-ns75 | table, use table | 302 → NS75 | correct |
| 10 | NS75 name link | table | 200 | correct |
| 11 | TK75 TMR $99.99, $90 with GK10, list $159.99 | table, use table, prose, sources | $99.99 (list $159.99); cart → $90.00 | correct |
| 12 | /go/gamakay-tk75-tmr | table, use table | 302 → TK75 TMR | correct |
| 13 | TK75 TMR name link | table | 200 | correct |
| 14 | Wooting 80HE $249.99 at Wooting, in stock (read 2026-12-13) | table, prose, use table, sources | configurator "Prebuilt From $249.99"; US store: ANSI / Zinc Alloy / White $249.99 available (17:49) | correct |
| 15 | Wooting 80HE "ships Dec 29, 2026" | table, prose, use table, sources | no ship date shown before a layout and style are picked | could not verify |
| 16 | Wooting links wooting.io/wooting-80he | table (name + "Wooting's page") | Wooting 80HE page, $249.99 | correct |
| 17 | Wooting store listing link wooting.store/products/wooting-80he | sources | redirects to https://wooting.io/cart ("It's empty in here!") | wrong |
| 18 | NuPhy Air75 HE $103.96 on Amazon | table, sources | B0DP42TFQL $103.96, sold by NuPhy, in stock (17:54) | correct |
| 19 | Amazon link B0DP42TFQL | table | Air75 HE, Magnetic Jade | correct |
| 20 | NuPhy name link nuphy.com | table | Air75 HE page | correct |
| 21 | NuPhy $129.95 at NuPhy (2026-12-12) | sources | $129.95, available (17:53) | correct |
| 22 | HE68 Lite $40.49 on Amazon | table, prose, sources | B0F7R5G19S $40.49, sold by EPOMAKER (17:54) | correct |
| 23 | Amazon link B0F7R5G19S | table | HE68 Lite | correct |
| 24 | HE68 Lite name link epomaker.com | table | HE68 Lite | correct |
| 25 | Gaps: NS75 $15.00 less, TK75 TMR $15.00 more | prose, use table | 84.99-69.99, 99.99-84.99 | correct |
| 26 | Wooting gap $165.00 | prose | 249.99-84.99 | correct |
| 27 | HE68 Lite gap $44.50 | prose | 84.99-40.49 | correct |
| 28 | Through-link gaps $13.50 / $13.50 | prose | 76.50-63.00, 90.00-76.50 | correct |
| 29 | $0.31 a switch; 2 packs $27.98 | prose | 13.99/45, 2×13.99 | correct |
| 30 | V1 Phoenix switches from $3.99 | not recommended, sources | Phoenix 10 pcs $3.99, available | correct |
| 31 | HE68 Lite is the lowest-priced board here | not recommended | $40.49, next lowest $63.00 | correct |

### Findings

1. **wrong, link.** Sources: "Wooting 80HE store listing: $249.99, in stock, ships Dec 29, 2026 (read 2026-12-13) — [wooting.store](https://wooting.store/products/wooting-80he)". The link redirects to https://wooting.io/cart, an empty cart page, not the 80HE. Read 17:40 UTC. Fix: point it at https://wooting.io/configurator/wooting-80he (or wooting.io/wooting-80he).
2. **cnv.** "ships Dec 29, 2026": the 80HE configurator shows no ship date before a layout and style are picked, and the US product data holds none. Only ANSI / Zinc Alloy / White is available, at $249.99. Read 17:49 UTC.

## best-bluetooth-speaker-for-car

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | Tribit StormBox Micro 3 $49.98 on Amazon (checked 2026-12-12) | header Pick | B0GF6PPS4S Black $59.99, sold by Thousandshores Inc, ships from Amazon, in stock (17:47) | wrong |
| 2 | Same $49.98 | table | same | wrong |
| 3 | Amazon link B0GF6PPS4S | header, table, use table | Tribit StormBox Micro 3, Black | correct |
| 4 | Tribit name link /tribit-stormbox-micro-3 | table | 200 | correct |
| 5 | Boom Go 3i $49.99 on soundcore.com | table, use table, sources | product page $49.99 (strike $79.99); checkout with the store's deal code WSTD5103US $49.99 (17:39, 18:07) | correct |
| 6 | Boom Go 3i "$40 through this link", AFSC20 at checkout, tested 2026-12-13 | table | checkout: AFSC20 alone $79.99 -$15.99 = $64.00; AFSC20 with the deal code: deal only, $49.99 (17:58-18:07) | wrong |
| 7 | "$40.00 through our link, where code AFSC20 takes $9.99 off ($49.99 − $9.99 = $40.00)" | use table | same | wrong |
| 8 | "$40.00 after code AFSC20 takes $9.99 off, read 2026-12-12" | sources | same | wrong |
| 9 | /go/soundcore-boom-go-3i | table | 302 CJ → www.soundcore.com Boom Go 3i (= merchant_url) | correct |
| 10 | Boom Go 3i name link | table | 200 | correct |
| 11 | JBL Clip 5 $49.95 on Amazon | table | B0CTNMJL8G Blue $49.95, sold by Amazon.com, in stock (17:47) | correct |
| 12 | Amazon link B0CTNMJL8G | table | JBL Clip 5 | correct |
| 13 | JBL name link | table | 200 | correct |
| 14 | Select 4 Go $23.99 on soundcore.com | table, use table, sources | page $23.99 (strike $34.99); checkout with deal code WSTD31X1USC $23.99 | correct |
| 15 | Select 4 Go "$19.20 through this link", AFSC20 | table | checkout: AFSC20 alone $34.99 -$6.99 = $28.00; with the deal code: $23.99, AFSC20 not applied | wrong |
| 16 | "$19.20 through our link, where code AFSC20 takes $4.79 off" | use table | same | wrong |
| 17 | "$19.20 after code AFSC20 takes $4.79 off, read 2026-12-12" | sources | same | wrong |
| 18 | /go/soundcore-select-4-go | table | 302 CJ → www.soundcore.com/products/a31x1021 (= merchant_url) | correct |
| 19 | Select 4 Go name link | table | 200 | correct |
| 20 | Jabra Drive $29.99 on Amazon (checked 2026-12-12) | table | B005A0B7CA $34.99, sold by JUST-FOR-THE-DEAL, ships from Amazon; other new offers from $34.99 (17:47) | wrong |
| 21 | Amazon link B005A0B7CA | table, use table | Jabra Drive | correct |
| 22 | Jabra name link | table | 200 | correct |
| 23 | Avantree Roadtrip $64.99 (maker, 2026-11-17) | table | avantree.com $69.99, available (17:51) | wrong |
| 24 | Roadtrip links | table | Roadtrip page | correct |
| 25 | Avantree CK11 $49.99 (maker, 2026-12-08) | table, sources | titanium variant $49.99 (blue $44.99) | correct |
| 26 | CK11 link (variant 50376792604965) | table | CK11 titanium | correct |
| 27 | "Tribit now costs less: $49.98 (read 2026-12-13) against the Roadtrip's $64.99 ... $15.01" | prose "What the differences mean" | tribit.com $64.99 (Black), Roadtrip $69.99: Tribit $5.00 less | wrong |
| 28 | "costs $15.01 less on its maker's store ($49.98, read 2026-12-13, against the Roadtrip's $64.99" | not recommended | same | wrong |
| 29 | "Tribit StormBox Micro 3 price on the maker's US store, $49.98, read 2026-12-13" | sources | tribit.com Black $64.99, Grayish White / Blue $66.99 (17:40) | wrong |
| 30 | Select 4 Go "Music only, lowest price" | use table | $23.99, lowest on the page | correct |

### Findings

1. **wrong, price (header).** "Pick: Tribit StormBox Micro 3, $49.98 on Amazon (checked 2026-12-12)". Amazon B0GF6PPS4S (Tribit StormBox Micro 3, Black) is now $59.99, sold by Thousandshores Inc, ships from Amazon, in stock. Other sellers from $38.99. Read 17:47 UTC. Fix: "$59.99 on Amazon (checked 2026-12-13)".
2. **wrong, price (table).** Tribit row "$49.98 on Amazon (checked 2026-12-12)". Same store value. Same fix.
3. **wrong, code.** Boom Go 3i row "[$40 through this link]" / "code AFSC20 at checkout; tested 2026-12-13". The $49.99 on www.soundcore.com comes from a store deal code (WSTD5103US, $30 off $79.99) that the cart applies. AFSC20 does not stack with it. With AFSC20 alone the checkout reads $79.99 - $15.99 = $64.00. With both codes the checkout applies only the deal: subtotal $49.99, total savings $30.00. Checkouts on us.soundcore.com read 17:58 to 18:07 UTC. The code's own terms say "not valid on items already on sale". Fix: "$49.99 at soundcore.com (the store's own sale price); code AFSC20 does not combine with the sale, so it gives no further saving".
4. **wrong, code.** Use table: "$40.00 through our link, where code AFSC20 takes $9.99 off in the soundcore.com cart ($49.99 − $9.99 = $40.00, tested 2026-12-13)". Same reading. Same fix.
5. **wrong, code.** Sources: "price $49.99 with no automatic discount in the cart, $40.00 after code AFSC20 takes $9.99 off, read 2026-12-12". Same reading. The $49.99 itself is an auto-applied deal code in the cart.
6. **wrong, code.** Select 4 Go row "[$19.20 through this link]" / "code AFSC20 at checkout; tested 2026-12-13". The cart's deal code WSTD31X1USC takes $11 off $34.99, giving $23.99. AFSC20 alone gives $34.99 - $6.99 = $28.00. With both codes the checkout applies only the deal ($23.99, savings $11.00). Read 17:59 and 18:08 UTC. Fix: "$23.99 at soundcore.com (sale price); code AFSC20 does not combine with the sale".
7. **wrong, code.** Use table: "$19.20 through our link, where code AFSC20 takes $4.79 off in the soundcore.com cart ($23.99 − $4.79 = $19.20, tested 2026-12-13)". Same.
8. **wrong, code.** Sources: "price $23.99 with no automatic discount in the cart, $19.20 after code AFSC20 takes $4.79 off, read 2026-12-12". Same.
9. **wrong, price.** Jabra Drive row "$29.99 on Amazon (checked 2026-12-12)". B005A0B7CA is now $34.99, sold by JUST-FOR-THE-DEAL and shipped from Amazon. Other new offers start at $34.99. Read 17:47 UTC. Fix: "$34.99 on Amazon, sold by JUST-FOR-THE-DEAL (checked 2026-12-13)".
10. **wrong, price.** Avantree Roadtrip row "$64.99 (maker, 2026-11-17)". avantree.com now shows $69.99 (Default Title, available). Read 17:51 UTC. Fix: "$69.99 (maker, 2026-12-13)".
11. **wrong, price + arithmetic.** "On each maker's store the Tribit now costs less: $49.98 (read 2026-12-13) against the Roadtrip's $64.99 (read 2026-11-17), a difference of $64.99 − $49.98 = $15.01." tribit.com sells the Micro 3 at $64.99 (Black; other colours $66.99), and the Roadtrip is $69.99. Read 17:40 and 17:51 UTC. Fix: "On each maker's store the Tribit costs less: $64.99 against the Roadtrip's $69.99 (both read 2026-12-13), a difference of $5.00."
12. **wrong, price + arithmetic.** Not recommended: "The Tribit StormBox Micro 3 costs $15.01 less on its maker's store ($49.98, read 2026-12-13, against the Roadtrip's $64.99, read 2026-11-17)". Same values. Fix: "costs $5.00 less on its maker's store ($64.99 against the Roadtrip's $69.99, both read 2026-12-13)".
13. **wrong, price.** Sources: "Tribit StormBox Micro 3 price on the maker's US store, $49.98, read 2026-12-13 — tribit.com". tribit.com shows $64.99 for Black. Read 17:40 UTC. Fix: "$64.99 (Black), read 2026-12-13".

---

```json
{"pages": [
 {"page": "sabrent-discount-codes", "checked": 4, "correct": 4, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "anywherecam-eagle-4g-pro", "checked": 4, "correct": 4, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "phrozen-sonic-saber-blade-replacement-kit", "checked": 4, "correct": 4, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-75-percent-hall-effect-keyboard-under-100", "checked": 37, "correct": 32, "wrong": 2, "inconsistent": 0, "cnv": 3, "pick": 0},
 {"page": "silent-hall-effect-keyboard", "checked": 31, "correct": 29, "wrong": 1, "inconsistent": 0, "cnv": 1, "pick": 0},
 {"page": "3dmakerpro-mole-3d-scanner", "checked": 7, "correct": 7, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-bluetooth-speaker-for-car", "checked": 30, "correct": 17, "wrong": 13, "inconsistent": 0, "cnv": 0, "pick": 0}
],
 "findings": [
 {"page": "best-75-percent-hall-effect-keyboard-under-100", "verdict": "wrong", "where": "table row MCHOSE Jet 75 (name + buy link)", "quote": "MCHOSE Jet 75 (Black Topographic)", "store": "https://www.newegg.com/p/N82E16823942020 opens Item N82E16823942019 'MCHOSE Jet 75 ... Hall Effect Black Gaming Keyboard ... Black'; colours offered Black / White only, no Black Topographic", "read_utc": "17:46", "fix": "Link a Black Topographic listing that exists, or rename the row 'MCHOSE Jet 75 (Black)'"},
 {"page": "best-75-percent-hall-effect-keyboard-under-100", "verdict": "wrong", "where": "table price, choice table, prose", "quote": "$79.99 on newegg.com (read 2026-12-08)", "store": "Newegg $76.99, sold and shipped by Newegg, for the plain Black Jet 75; Black Topographic not offered (https://www.newegg.com/p/N82E16823942020)", "read_utc": "17:46", "fix": "$76.99 on newegg.com for the Black version (read 2026-12-13); Newegg no longer offers the Black Topographic"},
 {"page": "best-75-percent-hall-effect-keyboard-under-100", "verdict": "cnv", "where": "table", "quote": "MCHOSE's own page for it was gone on 2026-12-04", "store": "past state, not checkable", "read_utc": "17:46", "fix": "none"},
 {"page": "best-75-percent-hall-effect-keyboard-under-100", "verdict": "cnv", "where": "prose + sources", "quote": "it was $84.79 on amazon.com on 2026-11-21", "store": "Amazon B0F9Y2SFSN (Jet 75 Black Topographic) now has no featured offer, 'See All Buying Options'", "read_utc": "17:47", "fix": "Drop the Amazon figure or say Amazon shows no featured offer (2026-12-13)"},
 {"page": "best-75-percent-hall-effect-keyboard-under-100", "verdict": "cnv", "where": "prose", "quote": "Every row cost $100 or less on 2026-11-21", "store": "past state, not checkable", "read_utc": "17:50", "fix": "none"},
 {"page": "silent-hall-effect-keyboard", "verdict": "wrong", "where": "sources link", "quote": "Wooting 80HE store listing: $249.99, in stock, ships Dec 29, 2026 (read 2026-12-13)", "store": "https://wooting.store/products/wooting-80he redirects to https://wooting.io/cart (empty cart page)", "read_utc": "17:40", "fix": "Link https://wooting.io/configurator/wooting-80he"},
 {"page": "silent-hall-effect-keyboard", "verdict": "cnv", "where": "table, prose, use table, sources", "quote": "ships Dec 29, 2026", "store": "Wooting configurator shows no ship date before layout/style are chosen; US store: only ANSI / Zinc Alloy / White available at $249.99", "read_utc": "17:49", "fix": "none (price and in-stock hold)"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "header Pick", "quote": "Pick: Tribit StormBox Micro 3, $49.98 on Amazon (checked 2026-12-12)", "store": "Amazon B0GF6PPS4S Black $59.99, sold by Thousandshores Inc, ships from Amazon, in stock", "read_utc": "17:47", "fix": "Pick: Tribit StormBox Micro 3, $59.99 on Amazon (checked 2026-12-13)"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "table row Tribit", "quote": "$49.98 on Amazon (checked 2026-12-12)", "store": "Amazon B0GF6PPS4S $59.99, Thousandshores Inc", "read_utc": "17:47", "fix": "$59.99 on Amazon (checked 2026-12-13)"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "table row Boom Go 3i", "quote": "$40 through this link", "store": "us.soundcore.com checkout: AFSC20 alone $79.99-$15.99=$64.00; with the store deal code WSTD5103US the checkout applies only the deal, $49.99 (AFSC20 does not combine)", "read_utc": "18:07", "fix": "$49.99 at soundcore.com (sale price); code AFSC20 does not combine with the sale"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "use table", "quote": "$40.00 through our link, where code AFSC20 takes $9.99 off in the soundcore.com cart ($49.99 − $9.99 = $40.00, tested 2026-12-13)", "store": "same: AFSC20 alone $64.00; with deal $49.99, AFSC20 not applied", "read_utc": "18:07", "fix": "$49.99 at soundcore.com; AFSC20 gives no further saving on the sale price"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "sources", "quote": "$40.00 after code AFSC20 takes $9.99 off, read 2026-12-12", "store": "same", "read_utc": "18:07", "fix": "price $49.99 (sale, applied in the cart as a store deal code); AFSC20 does not combine"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "table row Select 4 Go", "quote": "$19.20 through this link", "store": "us.soundcore.com checkout: AFSC20 alone $34.99-$6.99=$28.00; with deal code WSTD31X1USC only the deal applies, $23.99", "read_utc": "18:08", "fix": "$23.99 at soundcore.com (sale price); code AFSC20 does not combine with the sale"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "use table", "quote": "$19.20 through our link, where code AFSC20 takes $4.79 off in the soundcore.com cart ($23.99 − $4.79 = $19.20, tested 2026-12-13)", "store": "same", "read_utc": "18:08", "fix": "$23.99 at soundcore.com; AFSC20 gives no further saving"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "sources", "quote": "$19.20 after code AFSC20 takes $4.79 off, read 2026-12-12", "store": "same", "read_utc": "18:08", "fix": "price $23.99 (sale); AFSC20 does not combine"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "table row Jabra Drive", "quote": "$29.99 on Amazon (checked 2026-12-12)", "store": "Amazon B005A0B7CA $34.99, sold by JUST-FOR-THE-DEAL, ships from Amazon; other new offers from $34.99", "read_utc": "17:47", "fix": "$34.99 on Amazon, sold by JUST-FOR-THE-DEAL (checked 2026-12-13)"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "table row Avantree Roadtrip", "quote": "$64.99 (maker, 2026-11-17)", "store": "avantree.com Roadtrip $69.99, available", "read_utc": "17:51", "fix": "$69.99 (maker, 2026-12-13)"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "prose (What the differences mean)", "quote": "On each maker's store the Tribit now costs less: $49.98 (read 2026-12-13) against the Roadtrip's $64.99 (read 2026-11-17), a difference of $64.99 − $49.98 = $15.01.", "store": "tribit.com Micro 3 Black $64.99; avantree.com Roadtrip $69.99", "read_utc": "17:51", "fix": "On each maker's store the Tribit costs less: $64.99 against the Roadtrip's $69.99 (both read 2026-12-13), a difference of $5.00."},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "not recommended", "quote": "The Tribit StormBox Micro 3 costs $15.01 less on its maker's store ($49.98, read 2026-12-13, against the Roadtrip's $64.99, read 2026-11-17)", "store": "tribit.com $64.99; Roadtrip $69.99", "read_utc": "17:51", "fix": "The Tribit StormBox Micro 3 costs $5.00 less on its maker's store ($64.99 against the Roadtrip's $69.99, both read 2026-12-13)"},
 {"page": "best-bluetooth-speaker-for-car", "verdict": "wrong", "where": "sources", "quote": "Tribit StormBox Micro 3 price on the maker's US store, $49.98, read 2026-12-13", "store": "https://tribit.com/products/tribit-stormbox-micro-3-portable-speaker Black $64.99 (Grayish White / Blue $66.99), in stock", "read_utc": "17:40", "fix": "Tribit StormBox Micro 3 price on the maker's US store, $64.99 (Black), read 2026-12-13"}
 ]}
```
