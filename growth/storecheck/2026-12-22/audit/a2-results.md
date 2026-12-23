# Blind audit a2, 2026-12-23 (reads 11:56–12:18 UTC)

Live pages were fetched with curl. Stores were read with curl, or in the Agent Chrome on :9222 in background, minimized tabs inside my own browser context, which I disposed of at the end. Every Amazon read showed "Delivering to Ashburn 20149" and every Shopify store showed USD / US. /go/ links were resolved only with the linkcheck-bot curl. None was followed. Codes tested in the cart: THEDRYAIR23, MRCH20, ULX860 and WSPDV24OPXE1. Nothing was bought, and no address, payment or account details were entered.

Not counted: the "Discount code: none" lines (you can't prove a code doesn't exist). The BLUETTI Amazon coupon check was also dropped, because Amazon returned a checkpoint page on the second read. Sources-list links with no price or stock claim (the Amazon B0CBQQJ5J3 / B081B9RSC7 / B0773J79KC / B01GGKYKQM listings, Woot, ChargerLAB and similar) were not followed.

---

## 1. best-rechargeable-battery-kit-aa-aaa-charger

| # | Claim | Where | Store now | Verdict |
|---|---|---|---|---|
| 1 | TN480U + 8 AA + 8 AAA $49.99 on power.tenergy.com (2026-12-22) | header Pick | $49.99, og:availability instock, Add to Cart | correct |
| 2 | /go/tenergy-tn480u-combo-8-aa-8-aaa-premium-pro | header, table, prose | 302 CJ → power.tenergy.com 8+8 Premium Pro combo = offers.json merchant_url | correct |
| 3 | 8+8 $49.99 on power.tenergy.com, 2026-12-22 | table | $49.99 | correct |
| 4 | name link /tenergy-tn480u-combo-8-aa-8-aaa-premium-pro | table | 200, H1 TN480U + 8 Premium Pro AA + 8 AAA | correct |
| 5 | 4 AA + 4 AAA $32.49 on power.tenergy.com, 2026-12-22 | table | $32.49, instock | correct |
| 6 | /go/tenergy-tn480u-combo-4-aa-4-aaa | table, prose | 302 CJ → 4+4 combo page = merchant_url | correct |
| 7 | name link /tenergy-tn480u-combo-4-aa-4-aaa | table | 200, H1 matches | correct |
| 8 | IKEA STENKOL + 4 LADDA $18.98 (IKEA, 2026-11-17) | table | $18.98, InStock (ikea.com/us) | correct |
| 9 | IKEA link (name and "IKEA's page", same URL) | table | STENKOL / LADDA battery charger and 4 batteries, s89419631 | correct |
| 10 | 8+8 $49.99 at Tenergy's store (read 2026-12-08) | prose | $49.99 | correct |
| 11 | "$32.49 against $49.99" | prose | both hold | correct |
| 12 | 4+4 $32.49 (read 2026-12-08) | prose | $32.49 | correct |
| 13 | IKEA $18.98 | sources | $18.98 | correct |
| 14 | "IKEA's STENKOL with 4 LADDA AA costs least" | short answer | $18.98 is below $32.49 and $49.99; offers.json has no cheaper charger + cells kit | correct |

No findings.

## 2. bluetti-b300k-amazon

| # | Claim | Where | Store now | Verdict |
|---|---|---|---|---|
| 1 | $1,200.00 (read 2026-12-03) | header summary | $1,200.00 (B0FJ3XHFXP) | correct |
| 2 | "sold by Bluetti on Amazon" | header summary | Shipper / Seller: Amazon.com | **wrong** |
| 3 | "Amazon showed delivery Dec 28 on 2026-11-26" | header summary | FREE delivery Wednesday, December 30 | **wrong** (dated) |
| 4 | "BLUETTI's own Jan 20" | header summary | bluettipower.com: "ship on Jan. 20 for orders placed on or after Nov. 19", $1,199 | correct |
| 5 | "Sold on Amazon.com" | offer line | sold by Amazon.com | correct |
| 6 | $1,200 on Amazon (checked 2026-12-22) | price line | $1,200.00 | correct |
| 7 | In stock on Amazon 2026-12-22 | stock line | In Stock | correct |
| 8 | Buy link amazon.com/dp/B0FJ3XHFXP (both buttons) | buy | landed B0FJ3XHFXP "BLUETTI B300K, 2764.8Wh LiFePO4 Battery Pack for Power Station Apex 300" | correct |

Findings:
- **wrong, header.** Quote: "BLUETTI's B300K expansion battery, sold by Bluetti on Amazon: $1,200.00 (read 2026-12-03)". Amazon at 12:06 UTC: $1,200.00, "Shipper / Seller Amazon.com", https://www.amazon.com/dp/B0FJ3XHFXP. Fix: "BLUETTI's B300K expansion battery, sold by Amazon.com: $1,200.00 (read 2026-12-23)".
- **wrong (dated), header.** Quote: "Amazon showed delivery Dec 28 on 2026-11-26, earlier than BLUETTI's own Jan 20." Amazon at 12:06 UTC: "FREE delivery Wednesday, December 30" to Ashburn 20149. BLUETTI's US store still says it ships Jan 20. Fix: "Amazon showed delivery Dec 30 on 2026-12-23, earlier than BLUETTI's own Jan 20."

## 3. marshall-major-v

| # | Claim | Where | Store now | Verdict |
|---|---|---|---|---|
| 1 | $79.99 at Marshall, no code needed | header | $79.99 (was $159.99), Black | correct |
| 2 | $79.99 at Marshall's US store, verified 2026-11-07 | price line | $79.99 | correct |
| 3 | In stock 2026-11-07 | stock line | ADD TO BAG, delivery est. 2 business days | correct |
| 4 | /go/marshall-major-v | buy | 302 CJ → marshall.com/us/en/product/major-v?pid=1006832 = merchant_url; title "Major V Black" | correct |
| 5 | $79.99 (read 2026-12-06) | caveat | $79.99 | correct |
| 6 | "The link opens the Black colour." | caveat | pid 1006832 opens Black | correct |
| 7 | Marshall HOLIDAY SALE, no end date (on now) | sale line | HOLIDAY SALE banner on the page | correct |

No findings. One note: the price line says "verified 2026-11-07", while the caveat says "read 2026-12-06". Both figures still hold.

## 4. reolink-argus-4-pro-solar-kit

| # | Claim | Where | Store now | Verdict |
|---|---|---|---|---|
| 1 | Unavailable on Amazon when last checked | header | B0HP5JX5R8 "Currently unavailable" | correct |
| 2 | Sold out on this listing 2026-12-22 | stock line | Currently unavailable | correct |
| 3 | "Checked Dec 23: sold out." | alternative line | Currently unavailable | correct |
| 4 | Alternative: same Argus 4 Pro + 6 W panel, another Amazon listing, $169.99, ships now | alternative line | B0D8HY411D $169.99, In Stock, ships from Amazon, sold by ReolinkDirect, delivery Dec 28; bullets name Argus 4 Pro, box lists "6W Solar Panel" | correct |
| 5 | Alternative link amazon.com/dp/B0D8HY411D | alternative line | landed B0D8HY411D REOLINK 4K 180° Dual-Lens … Solar Camera | correct |
| 6 | Buy link amazon.com/dp/B0HP5JX5R8 | buy | landed B0HP5JX5R8 "Argus 4 Pro (Solar Panel Included)", unavailable, as the page says | correct |

No findings.

## 5. best-usb-c-charger-with-block-and-cable

| # | Claim | Where | Store now | Verdict |
|---|---|---|---|---|
| 1 | UGREEN 65W X605 $41.99 on us.ugreen.com (2026-12-22) | header | $41.99 (reg. $49.99), available | correct |
| 2 | /go/ugreen-nexode-65w-retractable-cable-charger | header, table, prose | 302 CJ → us.ugreen.com/products/ugreen-65w-retractable-cable-gan-charger-3port = merchant_url | correct |
| 3 | UGREEN 65W $41.99, 2026-12-22 | table | $41.99 | correct |
| 4 | name link /ugreen-nexode-65w-retractable-cable-charger | table | 200, H1 matches | correct |
| 5 | ESR Xtend 45W $42.99 on esrtech.com | table | $42.99 (Black, US plug) | correct |
| 6 | "$34.40 through this link", discount applied by link, tested 2026-12-22 | table | MRCH20 −$8.59 → $34.40 | correct |
| 7 | /go/esr-xtend-45w-retractable-charger | table, prose | 302 Awin → esrtech.com/discount/MRCH20 → Xtend 45W variant 69132271616227 = merchant_url | correct |
| 8 | name link /esr-xtend-45w-retractable-charger | table | 200, H1 matches | correct |
| 9 | Anker Nano 45W B2692 $25.99 on anker.com | table | $25.99, Add to Cart; checkout $25.99 | correct |
| 10 | /go/anker-nano-charger-45w-with-usb-c-to-usb-c-cable-b2692 | table | 302 impact → anker.com/products/a2692-45w-usb-c-fast-charger = merchant_url | correct |
| 11 | name link /anker-nano-charger-45w-…-b2692 | table | 200, H1 matches | correct |
| 12 | Belkin 45W + cable WCA013 $39.99 (maker, 2026-11-08) | table | WCA013dq1MWH-B6 $39.99, In Stock | correct |
| 13 | Belkin 45W row links (name and "Belkin's page") P-WCA009.html | table | lands on "BoostCharge 30W USB-C Wall Charger with USB-C Cable", $26.99 (variant WCA008dq1MWH-B6) | **wrong** |
| 14 | UGREEN 100W $47.24 on us.ugreen.com | table | $47.24 (reg. $59.99), available | correct |
| 15 | /go/ugreen-nexode-100w-retractable-cable-charger | table | 302 CJ → ugreen-100w-retractable-gan-charger = merchant_url | correct |
| 16 | name link /ugreen-nexode-100w-retractable-cable-charger | table | 200, H1 matches | correct |
| 17 | Anker 35W A2658 "sold out" on anker.com, 2026-12-22 | table | Shell White sold out; **Black Stone $29.99, Add to Cart, checkout $29.99** | **wrong** |
| 18 | A2658 last listed price $29.99 | table | $29.99 (Black Stone) | correct |
| 19 | /go/anker-nano-charger-35w-…-a2658 | table | 302 impact → anker.com/products/a2658-35w-retractable-usb-c-charger = merchant_url (opens Shell White, sold out) | correct |
| 20 | name link /anker-nano-charger-35w-…-a2658 | table | 200, H1 matches | correct |
| 21 | Belkin 30W + cable WCH001 $46.99 (maker, 2026-11-08) | table | $46.99, In Stock | correct |
| 22 | Belkin 30W link P-WCH001dq1MWH-B6 | table | "30W USB-C GaN Wall Charger + USB-C Cable" | correct |
| 23 | UGREEN Christmas Sale, up to 45% off (on now) | sale line | "Christmas Sale: Up to 45% Off" banner | correct |
| 24 | "$2.00 more" ($41.99 read 2026-11-27 − $39.99) | prose | 41.99 − 39.99 = 2.00 | correct |
| 25 | Price per watt line (0.47 / 0.58 / 0.65 / 0.86 / 0.89 / 0.96 / 1.57) | prose | arithmetic checks against today's prices | correct |
| 26 | $47.24 − $41.99 = $5.25 | prose | correct | correct |
| 27 | "Anker Nano 45W … $25.99 at Anker", lowest at the 40 W bar | use table | $25.99 is below ESR $34.40, Belkin $39.99, UGREEN $41.99 / $47.24 | correct |
| 28 | Nexode Air 65W X860 $39.99, $26.99 with ULX860 ($13.00 off) | use table | page lists AVS for iPhone 18 Pro; ULX860 −$13.00 → $26.99 | correct |
| 29 | /go/ugreen-nexode-air-65w-gan-charger | use table | 302 CJ → us.ugreen.com/discount/ULX860 → variant 42771520946238 = merchant_url | correct |
| 30 | UGREEN 65W ($41.99 + link) | prose | $41.99 | correct |
| 31 | ESR $42.99 on esrtech.com | prose | $42.99 | correct |
| 32 | ESR "$35.26 through this link" | prose | link cart $34.40 | **wrong** (it also contradicts the table's $34.40) |
| 33 | Belkin 30W $5.00 more than UGREEN; $1.57/W vs $0.65/W | not recommended | holds | correct |
| 34 | UGREEN 65W $41.99, in stock (read 2026-11-27) | sources | holds | correct |
| 35 | ESR $42.99 | sources | holds | correct |
| 36 | Anker B2692 $25.99, no automatic cart discount (read 2026-12-20) | sources | checkout $25.99, no discount line | correct |
| 37 | Belkin WCA013 $39.99 | sources | holds | correct |
| 38 | Belkin WCH001 $46.99 | sources | holds | correct |
| 39 | "Anker lists it as sold out (read 2026-12-22)" | sources | Black Stone orderable at $29.99 | **wrong** |
| 40 | UGREEN 100W $47.24 (read 2026-12-12), in stock | sources | holds | correct |
| 41 | Nexode Air $39.99, $26.99 with ULX860 | sources | holds | correct |

Findings:
- **wrong (link), table row.** Quote: "Belkin BoostCharge Compact USB-C Charger 45W + USB-C Cable (WCA013)". Both the name link and "Belkin's page" go to https://www.belkin.com/p/compact-usb-c-charger-20w%2F30w%2F45w%2F65w/P-WCA009.html, which opens the 30W + cable configuration: title "BoostCharge 30W USB-C Wall Charger with USB-C Cable", og price $26.99, variant WCA008dq1MWH-B6. The 45W + cable variant WCA013dq1MWH-B6 is $39.99 and in stock. Read 12:15 UTC. Fix: link the 45W + cable variant directly, for example https://www.belkin.com/p/compact-usb-c-charger-20w%2F30w%2F45w%2F65w/P-WCA009.html?dwvar_P-WCA009_varModel=45w-usbc-to-usbc&dwvar_P-WCA009_color=White, or Belkin's WCA013dq1MWH-B6 product URL.
- **wrong, table row.** Quote: "$29.99 (sold out; last listed price) on anker.com, 2026-12-22". At https://www.anker.com/products/a2658-35w-retractable-usb-c-charger, Shell White (the default) shows Sold Out. Black Stone (?variant=67549466231155) shows $29.99 with Add to Cart, and its checkout total is $29.99, subtotal before tax. Shopify JSON has A2658111 available=true. Read 12:14–12:15 UTC. Fix: "$29.99 on anker.com (Black Stone in stock; Shell White sold out), 2026-12-23". The price-per-watt line "at its last listed price" can then read "$29.99 ÷ 35".
- **wrong, sources.** Quote: "Anker lists it as sold out (read 2026-12-22)". Same store reading as above. Fix: "Anker lists Black Stone in stock at $29.99 and Shell White sold out (read 2026-12-23)".
- **wrong, prose.** Quote: "ESR Xtend 45W Retractable Charger ($42.99 on esrtech.com, $35.26 through this link". The link's cart (MRCH20) at 12:08 UTC shows $42.99 − $8.59 = $34.40, which matches the table. Fix: "($42.99 on esrtech.com, $34.40 through this link".

## 6. anker-nano-charger-neo-a120m

| # | Claim | Where | Store now | Verdict |
|---|---|---|---|---|
| 1 | $19.99 at Anker's checkout, no code needed | header | product page $19.99 "Saved $6.00"; Buy Now checkout $19.99 | correct |
| 2 | $25.99 at Anker's US store | price line | Shopify variant A120M111 $25.99 | correct |
| 3 | 23% off at checkout by itself → $19.99 | price line | −$6.00 auto-applied (23.1%) → $19.99 | correct |
| 4 | the sale is "Anker's WSPDV24OPXE1" | price line | checkout applies **WSPDV2IYDFMK** (−$6.00); WSPDV24OPXE1 on /discount/ gave no discount ($25.99) | **wrong** |
| 5 | In stock 2026-12-22 | stock line | Add to Cart; all 4 colours available | correct |
| 6 | /go/anker-nano-charger-neo-a120m | buy | 302 impact → anker.com/products/a120m = merchant_url, "Anker Nano Charger Neo" | correct |
| 7 | $25.99, or $19.99 through our link | caveat | holds | correct |
| 8 | "automatic discount WSPDV24OPXE1" | caveat | the code applied is WSPDV2IYDFMK | **wrong** |

Findings:
- **wrong (code), price line.** Quote: "Anker's WSPDV24OPXE1 sale takes 23% off at checkout by itself ($19.99), verified 2026-12-22." https://www.anker.com/products/a120m shows "$6.00 Off with Code WSPDV2IYDFMK". Buy Now opens checkout with "WSPDV2IYDFMK (−$6.00)", total $19.99 (12:13 UTC). In a fresh browser context, /discount/WSPDV24OPXE1?redirect=/cart/67549495722355:1 gave a checkout at $25.99 with no discount line (12:17 UTC). Fix: "Anker's automatic WSPDV2IYDFMK discount takes $6.00 (23%) off at checkout by itself ($19.99), verified 2026-12-23." Or leave the code unnamed, since it rotates.
- **wrong (code), caveat.** Quote: "or $19.99 through our link with the automatic discount WSPDV24OPXE1 (read 2026-12-22)". Same reading. Fix: "or $19.99 through our link with Anker's automatic $6.00 discount (read 2026-12-23)".

## 7. best-crawl-space-dehumidifier-with-pump

| # | Claim | Where | Store now | Verdict |
|---|---|---|---|---|
| 1 | HD55P $729.11 on thedryair.com | header, table | variant 44463434006767 $729.11, available | correct |
| 2 | HD55P $561.42 through the link, discount applied (tested 2026-12-23) | header, table | THEDRYAIR23 −$167.69 → $561.42 | correct |
| 3 | /go/alorair-sentinel-hd55p | header, table, use table | 302 Awin → thedryair.com/cart/44463434006767:1?discount=THEDRYAIR23 (HD55P) | correct |
| 4 | name link /alorair-sentinel-hd55p | table | 200, H1 matches | correct |
| 5 | HD35P WiFi $548.66 on thedryair.com | table | $548.66, available | correct |
| 6 | /go/alorair-sentinel-hd35p-wifi | table, prose | 302 Awin → thedryair.com/cart/46747220148463:1 = "Sentinel HD35P WIFI", checkout $548.66 | correct |
| 7 | name link /alorair-sentinel-hd35p-wifi | table | 200, H1 matches | correct |
| 8 | HDi65S Black WiFi $614.93 after automatic save20 (read 2026-12-20) | table | alorair.com $634.93; cart coupon save20 −$20.00 → $614.93 | correct |
| 9 | HDi65S link alorair.com …hdi65s-black-wifi-new | table | "AlorAir Sentinel HDi65S Black Wi-Fi", in stock | correct |
| 10 | SNS90 $752.98 after "$50 OFF $699+" ($802.98 list) | table | $802.98, checkout "$50 OFF $699+" −$50 → $752.98 | correct |
| 11 | SNS90 link abestorm.com | table | Guardian SNS90, available | correct |
| 12 | HDi90 $1,279.11 on thedryair.com | table | $1,279.11 | correct |
| 13 | HDi90 $984.92 with THEDRYAIR23 | table | −$294.19 → $984.92 | correct |
| 14 | /go/alorair-sentinel-hdi90-built-in-pump on the row "AlorAir Sentinel HDi90 (Built-in Pump)" | table | lands on "Sentinel HDi90 **Wifi**" (variant 46747300823279) | **wrong** |
| 15 | name link /alorair-sentinel-hdi90-built-in-pump | table | 200, H1 "Sentinel HDi90 (Built-in Pump)" | correct |
| 16 | HD55P $10.21/pint; $729.11 less $167.69 | prose | holds | correct |
| 17 | HDi65S $11.18/pint | prose | holds | correct |
| 18 | "HD35P WiFi: $438.92 ÷ 35 = $12.54" | prose | $438.92 is alorair.com's price; the table and link give $548.66 at thedryair.com | **inconsistent** |
| 19 | SNS90 $8.37/pint | prose | holds | correct |
| 20 | HDi90 in stock on thedryair.com; $1,279.11; $984.92 ÷ 90 = $10.94 | prose | holds | correct |
| 21 | HDi65S costs $53.51 more | prose | 614.93 − 561.42 = 53.51 | correct |
| 22 | SNS90 $231.94 less than HDi90 after code | prose | 984.92 − 752.98 = 231.94 | correct |
| 23 | Both in stock (SNS90 abestorm, HDi90 thedryair) | prose | both available | correct |
| 24 | plain HD35P $431.69 | prose | alorair.com $431.69 | correct |
| 25 | "The HD35P WiFi costs $7.23 more than the plain HD35P" | prose | true only at alorair.com ($438.92); against the page's $548.66 it is $116.97 | **inconsistent** |
| 26 | SN35P $349.58 | prose | $349.58, available | correct |
| 27 | HD55P $729.11 / $561.42 (tested 2026-12-07) | use table | figures hold (the test date is stale against the header's 12-23) | correct |
| 28 | Galaxy 85P back in stock on alorair.com; $899.11 on 11-17 | prose | $899.11, in stock (102) | correct |
| 29 | HD35P WiFi $548.66 + link | lift prose | holds | correct |
| 30 | HDi90 in stock thedryair, $1,279.11 / $984.92 | not recommended | holds | correct |
| 31 | "Its Wi-Fi version is out of stock on alorair.com." | not recommended | HDi90 Wi-Fi in stock (18), $1,167.40 (reg. $1,279.11) | **wrong** |
| 32 | SNS90 $231.94 less | not recommended | holds | correct |
| 33 | HDi65S $614.93 | sources | holds | correct |
| 34 | SNS90 $752.98 / $802.98, stock | sources | holds | correct |
| 35 | HDi90 in stock thedryair, $1,279.11 | sources | holds | correct |
| 36 | "HDi90 WiFi out of stock" | sources | in stock, $1,167.40 | **wrong** |
| 37 | Galaxy 85P $899.11, in stock | sources | holds | correct |
| 38 | HD35P $431.69 | sources | holds | correct |

Code THEDRYAIR23 passed on the HD55P and the HDi90 listing.

Findings:
- **wrong (link), table row.** Quote: "AlorAir Sentinel HDi90 (Built-in Pump)" with "$984.92 through this link". /go/alorair-sentinel-hdi90-built-in-pump → https://thedryair.com/products/alorair-wifi-198-ppd-crawl-space-dehumidifier-with-condensate-pump-sentinel-hdi90-wifi-size-for-2600-sq-ft, titled "AlorAir WiFi 198 PPD Crawl Space Dehumidifier with Condensate Pump | Sentinel HDi90 Wifi". That is the Wi-Fi model, which the page treats as a different product ("Its Wi-Fi version…"). On alorair.com the plain HDi90 is $1,032.39 and the HDi90 Wi-Fi is $1,167.40. Read 11:57 UTC. Fix: either name the row and prose "AlorAir Sentinel HDi90 WiFi (Built-in Pump)" and drop the "Wi-Fi version is out of stock" sentence, or point the link at a plain-HDi90 listing.
- **inconsistent, prose.** Quote: "HD35P WiFi: $438.92 ÷ 35 = $12.54." The table, the link and the lift paragraph all give $548.66 on thedryair.com (cart $548.66, 11:58 UTC). $438.92 is alorair.com's own price (12:00 UTC), but the sentence names no store. Fix: "HD35P WiFi: $548.66 ÷ 35 = $15.68 on thedryair.com ($438.92 ÷ 35 = $12.54 at alorair.com)".
- **inconsistent, prose.** Quote: "The HD35P WiFi costs $7.23 more than the plain HD35P ($431.69)." That holds only at alorair.com ($438.92 − $431.69). At the page's own $548.66 the gap is $116.97. Fix: "At alorair.com the HD35P WiFi ($438.92) costs $7.23 more than the plain HD35P ($431.69); through our thedryair.com link it is $548.66."
- **wrong, not recommended.** Quote: "Its Wi-Fi version is out of stock on alorair.com." https://www.alorair.com/product-details/alorair-sentinel-hdi90-wifi-build-in-pump shows Add to Cart, and the Woo store API gives is_in_stock=true, "18 in stock", $1,167.40 (regular $1,279.11). Read 12:01–12:02 UTC. Fix: "Its Wi-Fi version is in stock on alorair.com at $1,167.40 (read 2026-12-23)."
- **wrong, sources.** Quote: "HDi90 WiFi out of stock". Same reading. Fix: "HDi90 WiFi in stock, $1,167.40 (read 2026-12-23)".

---

```json
{"pages": [
 {"page": "best-rechargeable-battery-kit-aa-aaa-charger", "checked": 14, "correct": 14, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "bluetti-b300k-amazon", "checked": 8, "correct": 6, "wrong": 2, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "marshall-major-v", "checked": 7, "correct": 7, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "reolink-argus-4-pro-solar-kit", "checked": 6, "correct": 6, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-usb-c-charger-with-block-and-cable", "checked": 41, "correct": 37, "wrong": 4, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "anker-nano-charger-neo-a120m", "checked": 8, "correct": 6, "wrong": 2, "inconsistent": 0, "cnv": 0, "pick": 0},
 {"page": "best-crawl-space-dehumidifier-with-pump", "checked": 38, "correct": 33, "wrong": 3, "inconsistent": 2, "cnv": 0, "pick": 0}
],
 "findings": [
 {"page": "bluetti-b300k-amazon", "verdict": "wrong", "where": "header summary", "quote": "BLUETTI's B300K expansion battery, sold by Bluetti on Amazon: $1,200.00 (read 2026-12-03)", "store": "Amazon B0FJ3XHFXP $1,200.00, In Stock, Shipper / Seller Amazon.com, https://www.amazon.com/dp/B0FJ3XHFXP", "read_utc": "12:06", "fix": "BLUETTI's B300K expansion battery, sold by Amazon.com: $1,200.00 (read 2026-12-23)"},
 {"page": "bluetti-b300k-amazon", "verdict": "wrong", "where": "header summary", "quote": "Amazon showed delivery Dec 28 on 2026-11-26, earlier than BLUETTI's own Jan 20.", "store": "Amazon B0FJ3XHFXP: FREE delivery Wednesday, December 30 (Ashburn 20149); BLUETTI US store still ships Jan 20", "read_utc": "12:06", "fix": "Amazon showed delivery Dec 30 on 2026-12-23, earlier than BLUETTI's own Jan 20."},
 {"page": "best-usb-c-charger-with-block-and-cable", "verdict": "wrong", "where": "table row (Belkin 45W name link and Belkin's page link)", "quote": "Belkin BoostCharge Compact USB-C Charger 45W + USB-C Cable (WCA013)", "store": "https://www.belkin.com/p/compact-usb-c-charger-20w%2F30w%2F45w%2F65w/P-WCA009.html opens 'BoostCharge 30W USB-C Wall Charger with USB-C Cable' $26.99 (WCA008dq1MWH-B6); the 45W + cable WCA013dq1MWH-B6 is $39.99, in stock", "read_utc": "12:15", "fix": "Link the 45W + cable variant (P-WCA009.html?dwvar_P-WCA009_varModel=45w-usbc-to-usbc or the WCA013dq1MWH-B6 page)"},
 {"page": "best-usb-c-charger-with-block-and-cable", "verdict": "wrong", "where": "table row (Anker Nano 35W price/stock)", "quote": "$29.99 (sold out; last listed price) on anker.com, 2026-12-22", "store": "anker.com A2658: Shell White sold out; Black Stone (variant 67549466231155) $29.99, Add to Cart, checkout subtotal $29.99", "read_utc": "12:15", "fix": "$29.99 on anker.com (Black Stone in stock; Shell White sold out), 2026-12-23"},
 {"page": "best-usb-c-charger-with-block-and-cable", "verdict": "wrong", "where": "sources", "quote": "Anker lists it as sold out (read 2026-12-22)", "store": "anker.com A2658 Black Stone $29.99 orderable; Shell White sold out", "read_utc": "12:15", "fix": "Anker lists Black Stone in stock at $29.99 and Shell White sold out (read 2026-12-23)"},
 {"page": "best-usb-c-charger-with-block-and-cable", "verdict": "wrong", "where": "prose", "quote": "ESR Xtend 45W Retractable Charger ($42.99 on esrtech.com, $35.26 through this link", "store": "esrtech.com checkout via the /go/ link's MRCH20: $42.99 - $8.59 = $34.40 (the table also says $34.40)", "read_utc": "12:08", "fix": "ESR Xtend 45W Retractable Charger ($42.99 on esrtech.com, $34.40 through this link"},
 {"page": "anker-nano-charger-neo-a120m", "verdict": "wrong", "where": "price line", "quote": "Anker's WSPDV24OPXE1 sale takes 23% off at checkout by itself ($19.99), verified 2026-12-22.", "store": "anker.com/products/a120m shows '$6.00 Off with Code WSPDV2IYDFMK'; checkout applies WSPDV2IYDFMK -$6.00, total $19.99; WSPDV24OPXE1 via /discount/ gave no discount ($25.99)", "read_utc": "12:13", "fix": "Anker's automatic WSPDV2IYDFMK discount takes $6.00 (23%) off at checkout by itself ($19.99), verified 2026-12-23."},
 {"page": "anker-nano-charger-neo-a120m", "verdict": "wrong", "where": "caveat", "quote": "or $19.99 through our link with the automatic discount WSPDV24OPXE1 (read 2026-12-22)", "store": "checkout applies WSPDV2IYDFMK -$6.00 → $19.99; WSPDV24OPXE1 not applied", "read_utc": "12:17", "fix": "or $19.99 through our link with Anker's automatic $6.00 discount (read 2026-12-23)"},
 {"page": "best-crawl-space-dehumidifier-with-pump", "verdict": "wrong", "where": "table row (HDi90 buy link)", "quote": "AlorAir Sentinel HDi90 (Built-in Pump)", "store": "/go/alorair-sentinel-hdi90-built-in-pump → thedryair.com 'AlorAir WiFi 198 PPD Crawl Space Dehumidifier with Condensate Pump | Sentinel HDi90 Wifi' $1,279.11 (the Wi-Fi model); alorair.com plain HDi90 $1,032.39, HDi90 Wi-Fi $1,167.40", "read_utc": "11:57", "fix": "Name the row 'AlorAir Sentinel HDi90 WiFi (Built-in Pump)' and drop the 'Wi-Fi version is out of stock' sentence, or link a plain-HDi90 listing"},
 {"page": "best-crawl-space-dehumidifier-with-pump", "verdict": "inconsistent", "where": "prose (price per pint)", "quote": "HD35P WiFi: $438.92 ÷ 35 = $12.54.", "store": "Table/link: $548.66 on thedryair.com (cart $548.66); $438.92 is alorair.com's own price (unnamed here)", "read_utc": "12:00", "fix": "HD35P WiFi: $548.66 ÷ 35 = $15.68 on thedryair.com ($438.92 ÷ 35 = $12.54 at alorair.com)"},
 {"page": "best-crawl-space-dehumidifier-with-pump", "verdict": "inconsistent", "where": "prose (small crawl spaces)", "quote": "The HD35P WiFi costs $7.23 more than the plain HD35P ($431.69).", "store": "True only at alorair.com ($438.92 - $431.69); against the page's $548.66 thedryair price the gap is $116.97", "read_utc": "12:00", "fix": "At alorair.com the HD35P WiFi ($438.92) costs $7.23 more than the plain HD35P ($431.69); through our thedryair.com link it is $548.66."},
 {"page": "best-crawl-space-dehumidifier-with-pump", "verdict": "wrong", "where": "not recommended", "quote": "Its Wi-Fi version is out of stock on alorair.com.", "store": "alorair.com HDi90 Wi-Fi: Add to Cart, is_in_stock=true, 18 in stock, $1,167.40 (reg. $1,279.11), https://www.alorair.com/product-details/alorair-sentinel-hdi90-wifi-build-in-pump", "read_utc": "12:02", "fix": "Its Wi-Fi version is in stock on alorair.com at $1,167.40 (read 2026-12-23)."},
 {"page": "best-crawl-space-dehumidifier-with-pump", "verdict": "wrong", "where": "sources", "quote": "HDi90 WiFi out of stock", "store": "alorair.com HDi90 Wi-Fi in stock (18), $1,167.40", "read_utc": "12:02", "fix": "HDi90 WiFi in stock, $1,167.40 (read 2026-12-23)"}
 ]}
```
