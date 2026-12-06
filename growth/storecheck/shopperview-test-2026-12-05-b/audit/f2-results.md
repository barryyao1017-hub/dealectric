# f2 results: store pages as a US shopper sees them (read 2026-12-05 23:40 to 2026-12-06 00:05 UTC)

Method: Shopify stores refused curl ("Verifying your connection...", HTTP 403), so every Shopify page, its
`/products/<handle>.js` and the cart test were read in background tabs of the agent's Chrome (localhost:9222), one
tab at a time, each closed after use; Tenergy and its cart were read by curl with its own cookie jar. Every cart was
left as found. That Chrome's carts carry discount codes left by other work (ALLPOWERS26, WelcomeBack, AW8, VS3CJM);
those are codes, so they are named in evidence and not counted in price. Amazon: the first listing read normally,
then Amazon served its bot check ("Click the button below to continue shopping") on the second; it was not clicked
and Amazon reading stopped there, so the six later Amazon products are null with "bot check" in evidence.

**8849 Tank Pad (Amazon B0FBFKTFLM).** Listing is the 8849 Tank Pad 5G rugged tablet with projector, 512GB, no
variant picker; $529.99, no crossed-out price, "Only 12 left in stock - order soon.", ships from Amazon, sold by
8849 Mobile Phone. The all-offers list could not be read: the `?aod=1` URL opened the plain listing with no offers
panel, the listing has no other-sellers link, and Amazon's offers request returned an error page (HTTP 503), so
others_from is null (not confirmed as "none").

**ALLPOWERS S2000 Pro.** Exact item, single variant, $664.05 (crossed-out $1,399.00), in stock. Cart line $664.05
before codes; the only discount in the cart was the code ALLPOWERS26 already attached in this Chrome.

**Amazfit Bip Max.** Exact item; page opens on Silver ($99.99, in stock); Carbon Gray in stock, Dark Blue sold out.
Cart line $99.99, no discount. No crossed-out price.

**OSCAL PowerMax 6000 + 4x PM400 SE kit.** URL opens the 4PCS variant: $2,799.98 (crossed-out $3,999.98), button
"Sold Out", every variant unavailable; add to cart refused (422). Page still carries a "Pre-sale Notice" with a
December 14th ship date for the power station.

**TORRAS Ostand Q3 Air, iPhone 17 Pro Max.** Exact item; URL opens Forest Green, $65.99, all five colours in
stock at $65.99. Cart line $65.99 before codes (the code WelcomeBack was already attached in this Chrome). No
crossed-out price.

**Creality K2 Pro Combo.** Shared K2 Pro / K2 Pro Combo page, opens with "K2 Pro Combo" selected: $749.00
(crossed-out $1,099.00), "Estimated Shipping Date: Dec 5 - Dec 7". Cart line $749.00 / $1,099.00; the cart also
adds an optional Seel "Worry-Free Purchase" line of $15.89 (total $764.89), which is not part of the item price.

**Tenergy TN270.** Exact item, $18.99, no crossed-out price ("saved: $0"), "Order now to ship in 1 Business Day".
Clean-cart line $18.99, no discount.

**ANTHBOT M5 LiDAR.** Exact item; page opens on package "M5 LiDAR" (the mower alone): $759.00 (crossed-out
$949.00), in stock. Cart line $759.00, no discount. The other package, "M5 LiDAR + Garage", is $958.00.

**UGREEN 40Gbps M.2 enclosure (Amazon B0CLV3D3H6).** Bot check instead of the listing; not solved. All fields null.

**Phrozen Sonic Saber Blade Replacement Kit.** Exact item (20 blades, 2 collets, 3 setscrews), $10.00 (crossed-out
$20.00), "Sold out" with "Notify me when available"; add to cart refused (422 "already sold out").

**VIVIDSTORM S PRO floor rising screen.** Exact product; the page sells every size from 72 to 130 inch and opens
on 72inch / Black / Non-Perforated: page price $1,774.00 (crossed-out $2,174.00). The cart takes a further
automatic 22% ("VSBFC22FF", $390.28) with no code entered, so the 72-inch costs $1,383.72 before any code (a
separate code, VS3CJM, was already attached in this Chrome and is not counted). Other sizes, page price before the
automatic 22%: 84in $1,783, 92in $1,843, 100in $1,962, 110in $2,080, 120in $2,359, 130in $3,187 (Perforated +$20).
All variants in stock.

**Lofree Flow Lite 2 100.** Exact item; opens on White / US (ANSI), page price $119.00 with no crossed-out price.
The cart applies an automatic "15% Off Keyboards - December Holiday Sale" (-$17.85): cart shows sale price $101.15,
regular price $119.00. In stock, all colours and layouts.

**Synology DS124, Anker Nano 70W A121A, NuPhy Air75 V3, Kasa EP40A, XTAR AA 8-pack (Amazon).** Not read: Amazon
reading stopped at the bot check above. All fields null.

**Redodo 12V 100Ah trolling motor battery (low-temp).** Exact item; opens on "1 Pack": $233.99 (crossed-out
$359.99), "Only 29 item(s) left in stock!", "Free Shipping, expected to be delivered onDec 08 - Dec 12". Cart line
$233.99 before codes (the code AW8 was already attached in this Chrome). A "1 Pack (Class Look)" variant is $237.99.

**BLUETTI Apex 300 + B300K + Home Backup Kit (Single Apex 300).** URL opens the shared Apex 300 page with the
plain "Apex 300" option selected (US$1,699.00, Out of Stock). The kit is in the option list at US$3,399.00, "Out of
Stock"; page banner "Apex 300 is currently sold out", "TEMPORARILY OUT OF STOCK"; add to cart refused (422 "already
sold out"). No crossed-out price.

**Baseus Blade H1 20,000 mAh 100 W.** Exact item, single variant: $89.99 (regular $99.99), "SOLD OUT" with "NOTIFY
ME WHEN AVAILABLE"; add to cart refused (422 "already sold out").

```json
{"items": [
 {"slug": "8849-tank-pad-5g-rugged-tablet-with-projector-amazon",
  "page_product": "8849 Tank Pad 5G Android 15 Outdoor Rugged Tablet with Projector (21000mAh, 512GB), ASIN B0FBFKTFLM, no variant picker",
  "identity": "match", "identity_note": "Listing title and ASIN match; single listing with no variant picker. Title gives 512GB and 21000mAh; RAM and screen size not re-read from the detail bullets.",
  "price": 529.99, "list_price": null, "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Only 12 left in stock - order soon.", "FREE delivery Thursday, December 10 Or Prime members get FREE delivery Tomorrow, December 6."],
  "ships_by": "FREE delivery Thursday, December 10",
  "sold_by_amazon": false, "seller": "8849 Mobile Phone (ships from Amazon)", "others_from": null,
  "usd_us_store": true,
  "evidence": "page_product/identity: productTitle '8849 Tank Pad 5G Android 15 Outdoor Rugged Tablet with Projector', page ASIN B0FBFKTFLM. price: buy box '$529.99', no crossed-out figure, no coupon shown. availability: 'Only 12 left in stock - order soon.' seller: 'Ships from Amazon Sold by 8849 Mobile Phone'. others_from: all-offers list could not be read (aod=1 URL showed the listing with no offers panel, no other-sellers link on the listing, offers request returned HTTP 503 error page), so null means not read, not 'none'.",
  "read_at": "2026-12-05T23:56:23Z"},
 {"slug": "allpowers-s2000-pro-1451wh",
  "page_product": "ALLPOWERS S2000 Pro Portable Power Station | 2400W 1451Wh (single variant, SKU S2000-PLUS-US)",
  "identity": "match", "identity_note": "Single variant (Default Title); power station alone, solar panels are optional add-ons.",
  "price": 664.05, "list_price": 1399.00, "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Local delivery, 3-5 days delivery"], "ships_by": "3-5 days delivery",
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: 'Sale price $664.05 USD', cart line original_price 664.05. list_price: 'Regular price $1,399.00 USD'. auto_discounts: none; the cart's only discount was type discount_code 'ALLPOWERS26' (10%, -$66.40) already attached in this Chrome, not counted. availability: 'Add to cart', variant available true, add accepted. ship_words: 'Shipping Local delivery, 3-5 days delivery'. Add-on panels carry their own 'PRE-ORDER' notices, not this item.",
  "read_at": "2026-12-05T23:40:55Z"},
 {"slug": "amazfit-bip-max",
  "page_product": "Amazfit Bip Max, Silver selected (2.07\" display)",
  "identity": "match", "identity_note": "Page opens on Silver. Colours: Silver in stock, Carbon Gray in stock, Dark Blue sold out; all $99.99.",
  "price": 99.99, "list_price": null, "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Order within 9d 05h 17m for delivery by Christmas", "Ships to US & Canada only", "Order by Dec 14 For delivery by Dec 24."],
  "ships_by": "delivery by Dec 24 if ordered by Dec 14",
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: 'Regular price $99.99', 'Add to cart $99.99'; cart line 'Bip Max - Silver' 99.99, total_discount 0, no discount applications. list_price: no crossed-out figure, compare_at null. availability: Silver variant available true, add accepted. ship_words quoted from the buy box.",
  "read_at": "2026-12-05T23:41:22Z"},
 {"slug": "oscal-powermax-6000-4x-pm400-se-solar-kit",
  "page_product": "OSCAL Solar Generator Kit 6000W (PowerMax 6000 + PM400 SE 400W Solar Panel), variant 'US Standard / PowerMax 6000 + 4PCS PM400 SE Solar Panel 400W' selected",
  "identity": "match", "identity_note": "URL opens the 4PCS variant (id 68036591812828). Every variant of the product is sold out.",
  "price": 2799.98, "list_price": 3999.98, "auto_discounts": [],
  "availability": "sold_out",
  "ship_words": ["Pre-sale Notice", "Estimated shipping date for the power station: December 14th", "Bundle shipping: If you purchased a bundle, we will ship the solar panels first; the power station will be shipped later.", "Delivered in 3 to 10 days"],
  "ships_by": "December 14th (power station), per the page's pre-sale notice",
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: 'Sale price $2,799.98', variant price 2799.98. list_price: 'Regular price $3,999.98'. availability: badge 'Sold out', button 'Sold Out', 'Variant sold out or unavailable', variant available false, add to cart refused (HTTP 422), so no cart line could be read. ship_words: quoted from the page; the pre-sale notice is shown although the item cannot be ordered. Region picker shows 'United States (USD $)'.",
  "read_at": "2026-12-05T23:41:47Z"},
 {"slug": "ostand-q3-air-iphone-17-pro-max",
  "page_product": "TORRAS Ostand Q3 Air for iPhone 17 Pro Max, Style Basic, Color Forest Green selected",
  "identity": "match", "identity_note": "URL opens Forest Green. Colours Shadow Black, Glacier Sprint, Deep Blue, Energy Orange, Forest Green all in stock at $65.99.",
  "price": 65.99, "list_price": null, "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Free Shipping Over $29.99", "Shipping available to 100+ countries"], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: 'Regular price $65.99', 'Total $65.99'; cart line original_price 65.99. list_price: none shown, compare_at null. auto_discounts: none for one unit; the cart's only discount was type discount_code 'WelcomeBack' (15%, -$9.89) already attached in this Chrome, not counted. Not counted either: 'Add 3, Save 15%' accessory tier, 'Copy Code' deal, 'Join TORRAS Club ... Get 10% Off'. availability: variant available true, add accepted. Region 'United States / EN'.",
  "read_at": "2026-12-05T23:42:07Z"},
 {"slug": "creality-k2-pro-combo",
  "page_product": "Creality K2 Pro / K2 Pro Combo 3D Printer, option 'K2 Pro Combo' selected",
  "identity": "match", "identity_note": "Shared K2 Pro / K2 Pro Combo page; opens with 'K2 Pro Combo' active. Other options: K2 Pro $549.00, K2 Pro Combo V2 (CFS 2) $868.00 sold out, bundles.",
  "price": 749.00, "list_price": 1099.00, "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Estimated Shipping Date: Dec 5 - Dec 7", "Free Shipping"], "ships_by": "Dec 5 - Dec 7",
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: '$749.00 $1,099.00 Save $350.00'; cart line 'K2 Pro / K2 Pro Combo 3D Printer, Options: K2 Pro Combo, $1,099.00 $749.00'. list_price: crossed-out $1,099.00. auto_discounts: none beyond the sale price; cart also added an optional Seel 'Worry-Free Purchase' line $15.89 (cart total $764.89), not part of the item price. availability: 'Add To Cart' worked. ship_words quoted. Site 'US(English)'.",
  "read_at": "2026-12-05T23:43:26Z"},
 {"slug": "tenergy-tn270-li-ion-18650-charger",
  "page_product": "Tenergy TN270 Li-ion 18650/18500/14500 Fast Battery Charger (SKU 01270)",
  "identity": "match", "identity_note": "Single product, no variant picker.",
  "price": 18.99, "list_price": null, "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Order now to ship in 1 Business Day"], "ships_by": "ships in 1 business day",
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: 'you pay: $18.99', 'instant savings: $0.00'; clean-cart line listPrice 18.99, salePrice 18.99, discountAmount 0, cartAmount 18.99. list_price: none ('saved: $0'). availability: og:availability instock, purchasable true, add accepted. ship_words: 'Order now to ship in 1 Business Day'. Currency USD.",
  "read_at": "2026-12-05T23:44:04Z"},
 {"slug": "anthbot-m5-lidar",
  "page_product": "ANTHBOT M5 LiDAR, Package 'M5 LiDAR' selected",
  "identity": "match", "identity_note": "Page opens on package 'M5 LiDAR' (mower alone). Other package 'M5 LiDAR + Garage' is $958.00 (crossed-out $1,148.00).",
  "price": 759.00, "list_price": 949.00, "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Free Shipping On Orders Over $99", "Tax excluded. Shipping calculated at checkout"], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: 'Sale price $759.00'; cart line 'ANTHBOT M5 LiDAR - M5 LiDAR' 759.00, total_discount 0, no discount applications or codes. list_price: 'Regular price $949.00'. availability: variant available true, add accepted. ship_words: only general shipping lines, no dispatch date. Region 'US(English/$USD)'. Not counted: 'Enter the draw to win up to 50% off' sign-up.",
  "read_at": "2026-12-05T23:55:48Z"},
 {"slug": "ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon",
  "page_product": null, "identity": "blocked", "identity_note": "Amazon served its bot check instead of the listing; not solved.",
  "price": null, "list_price": null, "auto_discounts": [], "availability": null, "ship_words": [], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": null,
  "evidence": "bot check: https://www.amazon.com/dp/B0CLV3D3H6 showed 'Click the button below to continue shopping / Continue shopping' (page title 'Amazon.com'). Button not clicked; Amazon reading stopped.",
  "read_at": "2026-12-05T23:59:17Z"},
 {"slug": "phrozen-sonic-saber-blade-replacement-kit",
  "page_product": "Phrozen Sonic Saber - Blade Replacement Kit (20 blades, 2 collets, 3 setscrews), single variant",
  "identity": "match", "identity_note": "Single variant (Default Title).",
  "price": 10.00, "list_price": 20.00, "auto_discounts": [],
  "availability": "sold_out",
  "ship_words": ["Shipping calculated at checkout."], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: '$10.00 $20.00', variant price 10.00. list_price: crossed-out $20.00. availability: button 'Sold out', 'Notify me when available', variant available false, add to cart refused (422 'already sold out'), so no cart line. Store 'USA', currency USD.",
  "read_at": "2026-12-06T00:00:18Z"},
 {"slug": "vividstorm-s-pro-floor-rising-ust-alr",
  "page_product": "VIVIDSTORM S PRO Motorized Tension Floor Rising UST ALR Projector Screen, 72inch / Black / Non-Perforated selected (SKU VSDSTUST72H)",
  "identity": "match", "identity_note": "The product covers 72 to 130 inch; the page has all sizes (72, 84, 92, 100, 110, 120, 130), Black or White, Non-Perforated or Perforated, and opens on 72inch / Black / Non-Perforated. Price given is that variant. Page prices before the cart's automatic 22%: 84in $1,783.00, 92in $1,843.00, 100in $1,962.00, 110in $2,080.00, 120in $2,359.00, 130in $3,187.00; Perforated +$20.00.",
  "price": 1383.72, "list_price": 2174.00,
  "auto_discounts": ["22% off in the cart with no code entered (line discount titled 'VSBFC22FF', -$390.28 on the 72-inch); page banner '22% OFF Black Friday & Cyber Monday Deals, Add to Cart for Extra Savings & Rewards'"],
  "availability": "in_stock",
  "ship_words": ["Free Worldwide Shipping", "Delivery Lead-Time 2-14 working days；", "For screens larger than 121 inches, delivery lead-time is 30-45 working days by boat.；"],
  "ships_by": "2-14 working days (130-inch: 30-45 working days by boat)",
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: page '$2,174.00 $1,774.00'; cart line price 1774.00, final_price 1383.72 after line-level 22% 'VSBFC22FF' (-390.28) that is not in the cart's discount_codes list, i.e. applied without a code. A separate fixed $30 code 'VS3CJM' (type discount_code) was already attached in this Chrome and is not counted. list_price: crossed-out $2,174.00. Not counted: 'Buy 2 items get 21% discount' bundle tiers. availability: all variants available true, add accepted. ship_words quoted from 'About Price & Delivery Lead-Time'. Currency USD selected.",
  "read_at": "2026-12-06T00:00:41Z"},
 {"slug": "lofree-flow-lite-2-100",
  "page_product": "Lofree Flow Lite 2 100 Low-profile Mechanical Keyboard, 100 Keys / White / US (ANSI) selected",
  "identity": "match", "identity_note": "Page opens on White / US (ANSI). Black and UK/DE/FR/JP layouts also in stock at the same price. Page states 45g POM Echo switches, 96% layout / 100 keys.",
  "price": 101.15, "list_price": 119.00,
  "auto_discounts": ["15% Off Keyboards - December Holiday Sale: automatic in the cart, no code (-$17.85)"],
  "availability": "in_stock",
  "ship_words": [], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: product page shows 'Sale price $119.00'; cart page shows 'Sale price $101.15 / Regular price $119.00 / 15% Off Keyboards - December Holiday Sale (-$17.85)', subtotal $101.15, no code in the cart. list_price: $119.00 is crossed out only in the cart; the product page shows no compare-at. Banner: 'December Holiday Sale · 15% off keyboards · 20% off accessories'. availability: variant available true, add accepted. ship_words: no dispatch wording on the page, only a 'Shipping Requirements by Country' link.",
  "read_at": "2026-12-06T00:01:54Z"},
 {"slug": "synology-ds124",
  "page_product": null, "identity": "blocked", "identity_note": "Not opened: Amazon reading stopped after the bot check.",
  "price": null, "list_price": null, "auto_discounts": [], "availability": null, "ship_words": [], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": null,
  "evidence": "bot check on Amazon at 2026-12-05T23:59Z (seen on B0CLV3D3H6); not solved, Amazon reading stopped, so B0BYJ165RS was not read.",
  "read_at": "2026-12-05T23:59:17Z"},
 {"slug": "anker-nano-charger-70w-a121a",
  "page_product": null, "identity": "blocked", "identity_note": "Not opened: Amazon reading stopped after the bot check.",
  "price": null, "list_price": null, "auto_discounts": [], "availability": null, "ship_words": [], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": null,
  "evidence": "bot check on Amazon at 2026-12-05T23:59Z (seen on B0CLV3D3H6); not solved, Amazon reading stopped, so B0F8VN61KR was not read.",
  "read_at": "2026-12-05T23:59:17Z"},
 {"slug": "redodo-12v-100ah-trolling-motor-low-temp",
  "page_product": "Redodo 12V 100Ah Lithium Trolling Motor Battery With Low Temp Protection, Options '12V 100Ah Low Temp - 1280Wh', Quantity '1 Pack' selected",
  "identity": "match", "identity_note": "Page opens on '1 Pack'. Other variants: 1 Pack + 20A Charger $312.83, 2 Pack $463.30, 3 Pack $694.95, 4 Pack $917.24, 1 Pack (Class Look) $237.99. Group size not re-read from the page.",
  "price": 233.99, "list_price": 359.99, "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Free Shipping, expected to be delivered onDec 08 - Dec 12", "Only 29 item(s) left in stock!", "Free& Fast Delivery in 2-5 Days"],
  "ships_by": "delivered Dec 08 - Dec 12",
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: '$233.99 $359.99 SAVE 35%'; cart line original_price 233.99. list_price: crossed-out $359.99. auto_discounts: none; the cart's only discount was type discount_code 'AW8' (8%, -$18.71) already attached in this Chrome, not counted. Not counted: '10% Off for Your First Order' sign-up. availability: 'Only 29 item(s) left in stock!', add accepted. ship_words quoted. Country United States, USD.",
  "read_at": "2026-12-06T00:03:16Z"},
 {"slug": "bluetti-apex-300-b300k-home-backup-kit-single-apex-300",
  "page_product": "BLUETTI Apex 300 shared product page, opening with option 'Apex 300' selected (US$1,699.00, Out of Stock); the kit 'Apex 300 + B300K + Home Backup Kit（Single Apex 300）' is one of its options",
  "identity": "match", "identity_note": "URL keeps the kit's handle but renders the shared Apex 300 page with the plain 'Apex 300' option selected; the kit is selectable in the option list and is the handle's only variant (SKU APEX300-5-14-SPFUS-00).",
  "price": 3399.00, "list_price": null, "auto_discounts": [],
  "availability": "sold_out",
  "ship_words": ["Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>", "TEMPORARILY OUT OF STOCK", "2–5 Business Days Delivery (Except for pre-sale products)", "Each unit will be delivered separately."],
  "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: option list 'Apex 300 + B300K + Home Backup Kit（Single Apex 300） US$3,399.00 Out of Stock'; variant price 3399.00. list_price: none crossed out (compare_at equals price). availability: 'Out of Stock', 'TEMPORARILY OUT OF STOCK / Get notified when it's back in stock', variant available false, add to cart refused (422 'already sold out'), so no cart line. Site 'BLUETTI US', prices in US$, cart currency USD.",
  "read_at": "2026-12-06T00:04:15Z"},
 {"slug": "baseus-blade-h1-100w-20000mah",
  "page_product": "Baseus Blade H1 Digital Display Power Bank 20000mAh 100W (single variant, SKU P10021604123-00)",
  "identity": "match", "identity_note": "Single variant (Default Title).",
  "price": 89.99, "list_price": 99.99, "auto_discounts": [],
  "availability": "sold_out",
  "ship_words": ["Free Shipping Over $20"], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": true,
  "evidence": "price: 'Sale price $89.99 USD', variant price 89.99. list_price: 'Regular price $99.99 USD'. availability: 'SOLD OUT', 'NOTIFY ME WHEN AVAILABLE', variant available false, add to cart refused (422 'already sold out'), so no cart line. Region 'United States/English', USD.",
  "read_at": "2026-12-06T00:05:07Z"},
 {"slug": "nuphy-air75-v3",
  "page_product": null, "identity": "blocked", "identity_note": "Not opened: Amazon reading stopped after the bot check.",
  "price": null, "list_price": null, "auto_discounts": [], "availability": null, "ship_words": [], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": null,
  "evidence": "bot check on Amazon at 2026-12-05T23:59Z (seen on B0CLV3D3H6); not solved, Amazon reading stopped, so B0FFGD42TM was not read.",
  "read_at": "2026-12-05T23:59:17Z"},
 {"slug": "kasa-apple-homekit-outdoor-smart-plug-ep40a-amazon",
  "page_product": null, "identity": "blocked", "identity_note": "Not opened: Amazon reading stopped after the bot check.",
  "price": null, "list_price": null, "auto_discounts": [], "availability": null, "ship_words": [], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": null,
  "evidence": "bot check on Amazon at 2026-12-05T23:59Z (seen on B0CLV3D3H6); not solved, Amazon reading stopped, so B0BMWLH7X1 was not read.",
  "read_at": "2026-12-05T23:59:17Z"},
 {"slug": "xtar-1-5v-aa-4150mwh-8-pack",
  "page_product": null, "identity": "blocked", "identity_note": "Not opened: Amazon reading stopped after the bot check.",
  "price": null, "list_price": null, "auto_discounts": [], "availability": null, "ship_words": [], "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null, "usd_us_store": null,
  "evidence": "bot check on Amazon at 2026-12-05T23:59Z (seen on B0CLV3D3H6); not solved, Amazon reading stopped, so B0CF8WTYX4 was not read.",
  "read_at": "2026-12-05T23:59:17Z"}
]}
```
