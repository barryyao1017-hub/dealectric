# Store page audit a1 — read 2026-12-05, 22:54–23:14 UTC

How read: Shopify stores by curl (`.js`, page HTML, and a cookie-less `cart/add.js` + `cart.js` to see automatic
discounts) and rendered once in a background tab of the agent's Chrome; Amazon in background tabs only (signed-in,
non-Prime view, "Deliver to Bellevue 98004"), plus Amazon's all-offers panel for other sellers. Every cart line I added
was removed; all carts were left empty.

Three things a reader should know before the per-product notes:

1. **Amazon put up a bot check after my FiiO add-to-cart attempts** (about 23:01 UTC; "Check the box to continue. I am
   human", then "Click the button below to continue shopping"). I did not click through it. All seven Amazon pages and
   their offer panels had been read before that. Two things could not be re-read afterwards: the FiiO price inside the
   cart, and the Jackery stock line. The check was still showing in the agent's Chrome at 23:13 UTC.
2. **Three stores charge less in the cart than the product page shows**, through a discount applied with no code in a
   clean session: BougeRV ($249.99 on the page, $225.00 in cart), Rexing ($224.00 on the page, $204.00 in cart) and
   Autel ($4,399.00 regular, $4,199.00 "applied automatically", which the page does say). `price` below is the cart
   figure for these three; the page figure is in the evidence.
3. **Blackview's store opens in GBP / United Kingdom from this Mac** (both curl and the agent's Chrome). The figures
   below are from the United States market (`?country=US`, USD), where every variant is sold out.

## Per product

**oupes-mega-1-lite** — Amazon B0GTQ7BHVL is the OUPES Mega 1 Lite 1024Wh 2000W, set "Mega 1 Lite" selected (the other
set is "Mega 1 Lite+100W Panel", $649.00). $489.00, no crossed-out price. "In Stock", shipped and sold by OUPES-US, no
other offers. Delivery "Wednesday, December 16".

**fiio-dm13-bt** — Amazon B0DKXDKBG5 is the FiiO DM13, colour "Black Bluetooth" selected. The page hides the price
("Price: See price in cart") and shows "-12%" against a crossed-out "New Condition Price: $159.99". The New buy-box
form (seller PremierReward) carries a visible-price field of $141.00, which matches 12% off $159.99; I could not
confirm it in the cart (the add opened the protection-plan sheet, then Amazon's bot check appeared). Treat $141.00 as
read from the page's form, not from a cart. "Only 7 left in stock - order soon." Sold by PremierReward, ships from
Amazon. Other new offers start at $159.99; a Used - Like New offer is also $141.00.

**ecoflow-trail-300-dc** — Amazon B0FDQGHXP8 is the EcoFlow TRAIL 300 DC 288Wh 300W (no AC outlet), set "TRAIL 300"
selected. $158.07, list $199.00 (-21%). "In Stock", sold by ECOFLOW Direct, ships from Amazon, no other offers.

**hcalory-tb2s-plus** — Page sells the TB2S+ Toolbox 2S Plus 6L with wireless remote; opens on "Wireless Temperature
Sensing / US". $199.99, crossed-out $331.99. **Sold out**: all four Type variants (US, US Plug, EU Plug, UK Plug) are
unavailable, the page shows "Out of stock" and a notify-me form.

**autel-evo-ii-dual-640t-v3-rugged-bundle** — Page sells the EVO II Dual 640T V3 Rugged Bundle (single variant).
Regular price $4,399.00; "Winter Sale Save $200 SPECIAL PRICE $4,199.00 Discount applied automatically", and the cart
confirms $4,199.00 (discount "Q4_MEGASALE_640T_200USD"). In stock: "U.S. Stock | Free Delivery in 2-5 Days".

**tenways-cgo600-pro-c** — Page sells "TENWAYS CGO600 Pro"; the only Model is "8-Speed - Chain", colours Sky Blue and
Pebble Grey, size M; opens on Sky Blue / M. $1,599, crossed-out $1,899, cart $1,599.00 with no further discount. In
stock: "Ships in 3-5 business days from the United States".

**bougerv-arch2-200w** — Page sells the Arch 2.0 200W N-Type fiberglass flexible panel, 1PC selected. Page price
$249.99, crossed-out $279.99 ("Cyber Monday Encore Sale Save $30.00"). The cart takes a further 10% with no code
("GGP10 -$24.99"), so one panel is **$225.00** in a clean session; the product page does not mention this. In stock;
no shipping wording on the product page. In the browser the cart also auto-adds a $7.69 "Worry-Free Purchase" (Seel)
line that can be removed.

**blackview-active-10-pro** — Page sells the Active 10 Pro in 12GB+256GB and 12GB+512GB, Black or Orange, "EU Plug"
only. In the United States market the 12GB+256GB is $479.99, crossed-out $689.99, and **sold out** in both colours
(cart add returns "already sold out"); the 12GB+512GB is also unavailable there. The store's default view here was
GBP/United Kingdom, where only 12GB+512GB Black is orderable (£432.00).

**natures-generator-l6000-power-pod** — Page sells the L6000 with three options; "L6000 + Power Pod" is selected by the
URL. $3,899.99, crossed-out $4,499.98, cart $3,899.99 with no further discount. Orderable (Add to cart); the page
gives no shipping or dispatch wording.

**gamakay-tk75-tmr** — Page sells the TK75 TMR in ISO DE or ANSI, Black or White, Phoenix V3 or Mercury V3 switches;
opens on ISO DE / Black / Magnetic Phoenix Switch V3. Every variant is $99.99, crossed-out $159.99, all available;
ANSI / Black / Phoenix V3 is $99.99 in the cart with no further discount. Only shipping wording: "Shipping calculated
at checkout."

**ugreen-nexode-pro-160w-retractable-cable-charger** — Page sells the Nexode Pro 160W charger with retractable USB-C
cable (single variant). $149.99 with no crossed-out price; the "Save 33%" tag belongs to the coupon "Code: UL95127",
which is a code, not automatic. Cart $149.99. In stock: "Expected to be delivered within 5 days".

**avaccess-8ksw21dp-dm** — Page sells SKU 8KSW21DP-DM (no variants). $159.99 US$, no crossed-out price, in stock.
"*Free Shipping", "*3-Day Delivery from Local Warehouse (US/CA)". curl got a 520; read in the browser.

**marshall-minor-iv** — Page sells Minor IV, colour Black (SKU 1006653). $79.99, crossed-out $159.99, "SPECIAL
OFFERS" badge. In stock: "FREE DELIVERY Estimated: 2 Business Days".

**esun-tpu-lw** — The URL no longer reaches a store page: esun3dstore.com answers 301 to
`https://www.esun3d.com/etpu-lw-product`, eSUN's catalog page for TPU-LW (1.75mm, 0.75KG/Spool, colour BLACK). It has
no price and no add-to-cart, only an "Inquiry" button. Nothing can be ordered there.

**rexing-r4-pro** — Page sells the R4 Pro 4-channel dash cam (single variant). Page price $224.00, crossed-out
$319.99. The cart takes a further $20 with no code ("BUY MORE, SAVE MORE – $20 OFF -$20.00"), so one unit is
**$204.00** in a clean session; the product page does not state the condition. In stock; no shipping wording on the
product page (the cart says free standard shipping on eligible U.S. orders $100+).

**gardepro-e5s-non-cellular-trail-camera** — Amazon B09ZLLH64Q is the GardePro E5S, set "E5S" selected (the other is
"E5S 2-Pack", $139.99). $69.99, no crossed-out price. "In Stock", sold by NovaReach Global, ships from Amazon, no
other offers.

**jackery-explorer-5000-plus** — Amazon B0DFGLG35L is the Explorer 5000 Plus, style "Explorer 5000 Plus(5040Wh)"
selected. $3,499.00, no crossed-out price. Orderable (Add to cart), shipped and sold by Jackery Inc, but the page
showed **no "In Stock" line and delivery "January 7 - 11"**, about five weeks out. I recorded ships_later on that
basis; the bot check stopped a second look at the stock line.

**baseus-blade-hd-laptop-power-bank-amazon** — Amazon B0DK8V9LSV is the Baseus 100W 20000mAh Blade laptop power bank
(no variant picker). $53.95 "Limited time deal", list $89.99 (-40%). "In Stock", sold by Baseus Brand Store, ships
from Amazon. Three other new offers, all $89.99. The page text also held "You pay $44.99 with coupon", which I could
not tie to this item's buy box before the bot check; unverified.

**qidi-max4-3d-printer-amazon** — Amazon B0GF7YZ36Q is the QIDI Max4, size "MAX4" selected (the other is "MAX4
Combo", $1,229.00). $1,099.00, no crossed-out price. "In Stock", sold by Edify-Technology INC, ships from Amazon, no
other offers.

**litime-12v-100ah-xtra-mini** — Page sells the 12V 100Ah Xtra-Mini Bluetooth battery; "1 Pack" selected by the URL.
$338.39, crossed-out $469.99 ("28 % OFF", "Cyber Week Deals End In: 03D"), cart $338.39 with no further discount. In
stock: "FREE delivery Tue, Dec 8 - Fri, Dec 11".

```json
{"items": [
 {"slug": "oupes-mega-1-lite",
  "page_product": "OUPES Mega 1 Lite Portable Power Station 1024Wh 2000W (4500W Surge), ASIN B0GTQ7BHVL, Set name: Mega 1 Lite",
  "identity": "match",
  "identity_note": "Opens on set 'Mega 1 Lite'; the other set is 'Mega 1 Lite+100W Panel' ($649.00). No redirect, ASIN on page matches.",
  "price": 489.00, "list_price": null,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["In Stock", "FREE delivery Wednesday, December 16."],
  "ships_by": "delivery Wednesday, December 16",
  "sold_by_amazon": false, "seller": "OUPES-US (ships from OUPES-US)", "others_from": null,
  "usd_us_store": true,
  "evidence": "Title 'OUPES Mega 1 Lite Portable Power Station 1024Wh 2000W (4500W Surge)'; buy box '$489.00', no strikethrough in the price block; 'In Stock'; 'Shipper / Seller OUPES-US'; all-offers panel shows only the pinned offer (0 others).",
  "read_at": "2026-12-05T22:54:55Z"},

 {"slug": "fiio-dm13-bt",
  "page_product": "FiiO DM13 Multifunctional Portable Stereo CD Player (Black Bluetooth), ASIN B0DKXDKBG5",
  "identity": "match",
  "identity_note": "Opens on colour 'Black Bluetooth' (its swatch reads 'Price Hidden'). No redirect.",
  "price": 141.00, "list_price": 159.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["Only 7 left in stock - order soon.", "FREE delivery Saturday, December 12 Or Prime members get FREE delivery Tuesday, December 8."],
  "ships_by": "delivery Saturday, December 12",
  "sold_by_amazon": false, "seller": "PremierReward (ships from Amazon)", "others_from": 159.99,
  "usd_us_store": true,
  "evidence": "Price block 'Price: See price in cart', '-12%', crossed-out 'New Condition Price: $159.99'. PRICE NOT CART-CONFIRMED: $141.00 is the visible-price field of the New buy-box form (seller PremierReward); the add-to-cart opened the protection-plan sheet and Amazon then showed a bot check, so the cart was never reached. Offers panel: New from All About Office, FiiODirect, Zorro Sounds, Zentra at $159.99; Used - Like New (Sds audio) $141.00; page line 'New & Used (9) from $141.00'.",
  "read_at": "2026-12-05T22:57:26Z"},

 {"slug": "ecoflow-trail-300-dc",
  "page_product": "EF ECOFLOW Portable Power Bank Station TRAIL 300 DC, 288Wh 300W DC (No AC Outlet Included), ASIN B0FDQGHXP8, Set name: TRAIL 300",
  "identity": "match",
  "identity_note": "Opens on set 'TRAIL 300'; one other option has no featured offer. No redirect.",
  "price": 158.07, "list_price": 199.00,
  "auto_discounts": ["Free bonus item with $1000 purchase (Claim free item)"],
  "availability": "in_stock",
  "ship_words": ["In Stock", "FREE delivery Thursday, December 10 Or Prime members get FREE delivery Tomorrow, December 6."],
  "ships_by": "delivery Thursday, December 10",
  "sold_by_amazon": false, "seller": "ECOFLOW Direct (ships from Amazon)", "others_from": null,
  "usd_us_store": true,
  "evidence": "Buy box '$158.07 with 21 percent savings', 'List Price: $199.00'; 'In Stock'; 'Ships from Amazon / Sold by ECOFLOW Direct'; all-offers panel shows only the pinned offer.",
  "read_at": "2026-12-05T22:55:13Z"},

 {"slug": "hcalory-tb2s-plus",
  "page_product": "TB2S+ Diesel Heater Toolbox 2s Plus, 6L Wireless Remote Upgraded; Features: Wireless Temperature Sensing; Type: US",
  "identity": "match",
  "identity_note": "Opens on 'Wireless Temperature Sensing / US' (variant 43043859005483); Types US, US Plug, EU Plug, UK Plug.",
  "price": 199.99, "list_price": 331.99,
  "auto_discounts": ["'10% off your first order' (newsletter sign-up)", "Nav banner 'Cyber Monday Sale EXTRA 6% OFF' (condition not stated on this page; could not be cart-tested, item sold out)"],
  "availability": "sold_out",
  "ship_words": ["Out of stock", "Notify me when this product is available:"],
  "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "Price block '$331.99 $199.99 SAVE $132.00'; 'Out of stock' with a notify-me email form, no add-to-cart; products .js shows all 4 variants available:false; Shopify currency USD, country US.",
  "read_at": "2026-12-05T23:02:48Z"},

 {"slug": "autel-evo-ii-dual-640t-v3-rugged-bundle",
  "page_product": "Autel Robotics EVO II Dual 640T V3 Thermal Drone - Rugged Bundle (single variant, SKU B-M005-DG100+B-E001-DG041)",
  "identity": "match",
  "identity_note": "Single variant 40122647019566; no picker.",
  "price": 4199.00, "list_price": 4399.00,
  "auto_discounts": ["Winter Sale: Save $200, 'Discount applied automatically' (cart discount 'Q4_MEGASALE_640T_200USD', no code)"],
  "availability": "in_stock",
  "ship_words": ["U.S. Stock | Free Delivery in 2-5 Days", "Fast Delivery: Wed, Dec 09 – Fri, Dec 11", "Free Shipping from USA"],
  "ships_by": "delivery Wed, Dec 09 – Fri, Dec 11",
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "Page: 'Regular price $4,399.00 ... Winter Sale Save $200 SPECIAL PRICE $4,199.00 Discount applied automatically'; buy bar '$4,199.00 $4,399.00'. Cart (browser and cookie-less curl): line $4,399.00, discount -$200.00 'Q4_MEGASALE_640T_200USD', total $4,199.00.",
  "read_at": "2026-12-05T23:03:39Z"},

 {"slug": "tenways-cgo600-pro-c",
  "page_product": "TENWAYS CGO600 Pro, Model 8-Speed - Chain, Color Sky Blue, Size M",
  "identity": "match",
  "identity_note": "Opens on '8-Speed - Chain / Sky Blue / M' (variant 44815100084520). Only Model offered is 8-Speed - Chain; colours Sky Blue and Pebble Grey, size M only. The page title says 'CGO600 Pro', not 'Pro-C'.",
  "price": 1599.00, "list_price": 1899.00,
  "auto_discounts": ["'Exclusive Offer' free gifts listed on the page: Limited Edition TENWAYS Gift Box (Free, $79), Dupont Paper Tote Bag (Free, $19), Key Chain (Free, $12); none appeared as cart lines", "Mudguards and Kickstand ('Subscription Gift $118') for subscribing to the newsletter", "'$50 OFF your first e-bike order' for subscribing", "$150 non-stackable discount for medical providers, military, first responders and teachers (verification)"],
  "availability": "in_stock",
  "ship_words": ["Ships in 3-5 business days from the United States", "Free shipping & 14-day trial & 2-year warranty"],
  "ships_by": "ships in 3-5 business days",
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "Price block 'Sale price $1,599 / Regular price $1,899'; 'Add to cart' enabled; cart line 'TENWAYS CGO600 Pro - 8-Speed - Chain / Sky Blue / M' $1,599.00, no discount; Shopify currency USD, country US.",
  "read_at": "2026-12-05T23:03:20Z"},

 {"slug": "bougerv-arch2-200w",
  "page_product": "BougeRV Arch 2.0 200W N-Type Fiberglass Flexible Solar Panel, 1PC (SKU ISE230N)",
  "identity": "match",
  "identity_note": "URL selects variant 51532413927640 = '1PC'; other options are 2, 3, 4, 8 and 10 PCS.",
  "price": 225.00, "list_price": 279.99,
  "auto_discounts": ["Cart discount 'GGP10': 10% off (-$24.99) applied with no code in a clean session; not mentioned on the product page", "Cyber Monday Encore Sale: Save $30.00 (already in the $249.99 page price)", "Member price $237.49 after sign-in", "'Extra 6% OFF your first purchase' for subscribing", "Quantity tiers: 4PCS 'ONLY $239.99 EACH', 10PCS 'ONLY $229.99 EACH'"],
  "availability": "in_stock",
  "ship_words": [],
  "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "Product page: 'Cyber Monday Encore Sale Save $30.00 $249.99 ... Regular price $279.99', 'Unlock Your Member Price: $237.49'. Cart page: 'Sale price $225.00 Regular price $249.99 GGP10 -$24.99 ... You're saving $24.99'; same in a cookie-less curl cart (total 22500, discount 2499 'GGP10'). PRICE is the cart figure; the page buy box says $249.99. The browser cart also auto-adds 'Worry-Free Purchase' (Seel) $7.69, removable. No shipping or stock wording on the product page; 'ADD TO CART' enabled, .js available:true.",
  "read_at": "2026-12-05T23:05:57Z"},

 {"slug": "blackview-active-10-pro",
  "page_product": "Blackview Active 10 Pro 12+256GB/512GB 10.95\" 5G Rugged Tablet; 12GB+256GB / Black / EU Plug",
  "identity": "match",
  "identity_note": "The 12GB+256GB option exists (Black and Orange, 'EU Plug' is the only plug) and is the default variant in the US view, but it is sold out. From this Mac the store opened in GBP / United Kingdom, where the page opened on 12GB+512GB / Black (the only orderable variant there).",
  "price": 479.99, "list_price": 689.99,
  "auto_discounts": ["Christmas Sale badge (already in the sale price)"],
  "availability": "sold_out",
  "ship_words": ["Sold out", "Worldwide Free Shipping", "The order processing time usually takes about 2-7 business days except for the presale products."],
  "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "DEFAULT VIEW WAS NOT US: curl and the agent's Chrome both got Shopify.country GB, currency GBP ('Sale price £432.00 GBP / Regular price £589.00 GBP' for 12GB+512GB Black; 12GB+256GB 'Variant sold out or unavailable'). Figures recorded are the United States market (?country=US, Shopify.country US, USD): 'Sale price $479.99 USD / Regular price $689.99 USD', button 'Sold out'; page variant data shows all four variants available:false (12+256 $479.99/$689.99, 12+512 $549.99/$749.99); cart add of 12GB+256GB / Black returned 422 'already sold out'.",
  "read_at": "2026-12-05T23:07:18Z"},

 {"slug": "natures-generator-l6000-power-pod",
  "page_product": "Nature's Generator L6000 Expandable Power Station; Variant: L6000 + Power Pod (SKU NGLGNSXPD)",
  "identity": "match",
  "identity_note": "URL selects variant 40861927014435 = 'L6000 + Power Pod'; other options 'L6000 Power Station' ($2,399.99) and '2x L6000 + Combiner' ($4,989.99).",
  "price": 3899.99, "list_price": 4499.98,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [],
  "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "'SKU:NGLGNSXPD', 'Regular price $4,499.98 / Sale price $3,899.99 / Sale'; 'Add to cart' and 'Buy it now' enabled, .js available:true; cart line 'L6000 + Power Pod' $3,899.99 with no discount. No shipping, dispatch or pre-order wording anywhere on the product page.",
  "read_at": "2026-12-05T23:08:04Z"},

 {"slug": "gamakay-tk75-tmr",
  "page_product": "GamaKay TK75 TMR 75% Mechanical Keyboard – 8K Polling Rate, Magnetic Switch; ISO DE / Black / Magnetic Phoenix Switch V3",
  "identity": "match",
  "identity_note": "Opens on 'ISO DE / Black / Magnetic Phoenix Switch V3' (variant 46532525555901). Phoenix V3 is selectable in ANSI or ISO DE, Black or White; the list does not name a layout or colour.",
  "price": 99.99, "list_price": 159.99,
  "auto_discounts": ["'Save 8% buying these products together' (bundle with other items)", "'11% OFF your first order' for newsletter sign-up"],
  "availability": "in_stock",
  "ship_words": ["Shipping calculated at checkout."],
  "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "'Regular price $159.99 / Sale price $99.99 / –38%'; .js: all 8 variants 9999 / 15999, available:true; cookie-less cart of ANSI / Black / Phoenix V3 (46532525686973) $99.99, no discount; 'ADD TO CART' enabled.",
  "read_at": "2026-12-05T23:08:49Z"},

 {"slug": "ugreen-nexode-pro-160w-retractable-cable-charger",
  "page_product": "UGREEN Nexode Pro 160W Charger with Retractable USB-C Cable (single variant, SKU 95127)",
  "identity": "match",
  "identity_note": "Single variant 43080833269822; no picker.",
  "price": 149.99, "list_price": null,
  "auto_discounts": ["Free shipping over $79 until 16 Dec ('Worry-Free Shipping | Free Over $79 - Until 16 Dec')"],
  "availability": "in_stock",
  "ship_words": ["Expected to be delivered within 5 days", "Fast & Free Shipping"],
  "ships_by": "delivered within 5 days",
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "Price element '$149.99' with no strikethrough (.js price = compare_at = 14999). The 'Save 33%' tag sits with 'Code: UL95127' and the banner says 'Use code 26XMAS at checkout' (8% off $89+, 8% off $159+, 15% off $219+): both are coupon codes, not applied here. Cookie-less cart $149.99, no discount; 'Add to Cart' enabled.",
  "read_at": "2026-12-05T23:09:05Z"},

 {"slug": "avaccess-8ksw21dp-dm",
  "page_product": "8K DisplayPort KVM Switch for Two Computers, Supports Dual Monitors & 144hz/165hz/240hz, SKU 8KSW21DP-DM",
  "identity": "match",
  "identity_note": "No variant picker. Read on the US$ site (the header offers 'Switch to Europe Site').",
  "price": 159.99, "list_price": null,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["*Free Shipping", "*3-Day Delivery from Local Warehouse (US/CA)"],
  "ships_by": "3-day delivery",
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "'SKU: 8KSW21DP-DM', price '$159.99 US$' with no crossed-out figure; 'ADD TO CART' present; page schema offer 159.99 USD InStock and product class 'instock'. Notes say the 6x DP 1.4a cables are included. curl returned 520, so this was read in the browser; not cart-tested.",
  "read_at": "2026-12-05T23:11:58Z"},

 {"slug": "marshall-minor-iv",
  "page_product": "Marshall MINOR IV, Colour: Black (SKU 1006653)",
  "identity": "match",
  "identity_note": "Opens on Black, the only colour shown in the buy box.",
  "price": 79.99, "list_price": 159.99,
  "auto_discounts": ["'SPECIAL OFFERS' badge (already in the $79.99 price)"],
  "availability": "in_stock",
  "ship_words": ["FREE DELIVERY", "Estimated: 2 Business Days"],
  "ships_by": "2 business days",
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "Title 'Minor IV Black - Earbuds | Marshall.com' on /us/en/; buy box 'Colour Black $ 79.99 $ 159.99 ADD TO BAG FREE DELIVERY Estimated: 2 Business Days'; page schema: sku 1006653, color Black, price 79.99 USD, InStock. Not cart-tested.",
  "read_at": "2026-12-05T23:13:03Z"},

 {"slug": "esun-tpu-lw",
  "page_product": "eSUN catalog page 'TPU-LW Lightweight TPU Filament' on esun3d.com (1.75mm, 0.75KG/Spool, Color BLACK), with an 'Inquiry' button only",
  "identity": "not_a_product_page",
  "identity_note": "https://esun3dstore.com/products/tpu-lw answers 301 to https://www.esun3d.com/etpu-lw-product (the store's home page redirects to esun3d.com too). The landing page describes the same product but sells nothing: no price, no add-to-cart.",
  "price": null, "list_price": null,
  "auto_discounts": [],
  "availability": "unavailable",
  "ship_words": ["Delivery and Shipping To United States Via FedEX/USPS Estimated Delivery Time: Standard Shipping"],
  "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": null,
  "evidence": "curl: 'HTTP/2 301, location: https://www.esun3d.com/etpu-lw-product' (the target then gives curl a 403 challenge; read in the browser). Rendered page: title 'TPU-LW Lightweight TPU Filament | Flexible Foaming TPU for 3D Printing', 'ColorBLACK Inquiry', 'NET WEIGHT 0.75KG/Spool', '1.75mm'; no currency figure anywhere on the page and no cart button.",
  "read_at": "2026-12-05T23:11:38Z"},

 {"slug": "rexing-r4-pro",
  "page_product": "Rexing R4 Pro 2K Front + 1080p*3 4CH Dash Cam, WiFi, GPS, Loop Recording, Parking Mode, G-Sensor (single variant, SKU R4-Pro)",
  "identity": "match",
  "identity_note": "Single variant 47905134805182; no picker.",
  "price": 204.00, "list_price": 319.99,
  "auto_discounts": ["Cart discount 'BUY MORE, SAVE MORE – $20 OFF': -$20.00 applied with no code to a cart holding one R4 Pro; the product page does not state the condition", "Free standard shipping on eligible U.S. orders $100+ (cart)"],
  "availability": "in_stock",
  "ship_words": [],
  "ships_by": null,
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "Product page: 'Sale price $224.00 / Regular price $319.99 / SAVE $95.99', 'ADD TO CART' enabled. Cart page: 'Sale price $224.00 ... Total $204.00 USD / BUY MORE, SAVE MORE – $20 OFF -$20.00'; same in a cookie-less curl cart (total 20400, cart-level discount 'Buy More, Save More – $20 Off'). PRICE is the cart figure; the page buy box says $224.00. No shipping or stock wording on the product page; cart: 'Free standard shipping on eligible U.S. orders $100+. Final eligibility confirmed at checkout.'",
  "read_at": "2026-12-05T23:09:41Z"},

 {"slug": "gardepro-e5s-non-cellular-trail-camera",
  "page_product": "GardePro E5S Non-Cellular Trail Camera, 64MP Photo & 1296P HD Video, ASIN B09ZLLH64Q, Set name: E5S",
  "identity": "match",
  "identity_note": "Opens on set 'E5S' (single camera); the other set is 'E5S 2-Pack' ($139.99). No redirect.",
  "price": 69.99, "list_price": null,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["In Stock", "FREE delivery Thursday, December 10 Or Prime members get FREE delivery Today 5 PM - 8 PM."],
  "ships_by": "delivery Thursday, December 10",
  "sold_by_amazon": false, "seller": "NovaReach Global (ships from Amazon)", "others_from": null,
  "usd_us_store": true,
  "evidence": "Buy box '$69.99', no strikethrough in the price block; 'In Stock'; 'Ships from Amazon / Sold by NovaReach Global'; all-offers panel shows only the pinned offer.",
  "read_at": "2026-12-05T22:55:35Z"},

 {"slug": "jackery-explorer-5000-plus",
  "page_product": "Jackery Explorer 5000 Plus Power Station, 5040Wh, 7200W AC Output, ASIN B0DFGLG35L, Style: Explorer 5000 Plus(5040Wh)",
  "identity": "match",
  "identity_note": "Opens on style 'Explorer 5000 Plus(5040Wh)'; other styles are the battery pack and solar/expansion bundles. No redirect.",
  "price": 3499.00, "list_price": null,
  "auto_discounts": [],
  "availability": "ships_later",
  "ship_words": ["FREE delivery January 7 - 11.", "Arrives after Christmas."],
  "ships_by": "delivery January 7 - 11",
  "sold_by_amazon": false, "seller": "Jackery Inc (ships from Jackery Inc)", "others_from": null,
  "usd_us_store": true,
  "evidence": "Buy box '$3,499.00', no strikethrough; 'Add to cart' and 'Buy Now' present; 'Shipper / Seller Jackery Inc'; the availability block was empty (no 'In Stock' line) and the only timing is 'FREE delivery January 7 - 11. Details Arrives after Christmas'. ships_later is my reading of a five-week delivery window with no stock line; Amazon does not call it a pre-order or back-order. A second look was blocked by Amazon's bot check. All-offers panel shows only the pinned offer.",
  "read_at": "2026-12-05T22:55:44Z"},

 {"slug": "baseus-blade-hd-laptop-power-bank-amazon",
  "page_product": "Baseus Laptop Portable Charger 100W 20000mAh, Blade Travel Power Bank, 2 USB-C & 2 USB-A, ASIN B0DK8V9LSV",
  "identity": "match",
  "identity_note": "No variant picker on the page. The title does not say 'HD'; it is the 100W 20000mAh Blade. No redirect.",
  "price": 53.95, "list_price": 89.99,
  "auto_discounts": ["'Limited time deal' (-40%, already in the $53.95 price)", "'Save 5% on 2 select item(s)' (promotion, terms apply)", "'Free bonus item with $82.99 purchase' (Claim free item)"],
  "availability": "in_stock",
  "ship_words": ["In Stock", "FREE delivery Friday, December 11."],
  "ships_by": "delivery Friday, December 11",
  "sold_by_amazon": false, "seller": "Baseus Brand Store (ships from Amazon)", "others_from": 89.99,
  "usd_us_store": true,
  "evidence": "Buy box 'Limited time deal $53.95 with 40 percent savings', 'List Price: $89.99'; 'In Stock'; 'Ships from Amazon / Sold by Baseus Brand Store'. Page line 'New (4) from $53.95' counts the featured offer; the three other new offers in the panel are all $89.99 (Baseus Brand Store x2, Camp & Co.). UNVERIFIED: the page text also contained 'You pay $44.99 with coupon', not found in this item's price block; could not re-read after Amazon's bot check.",
  "read_at": "2026-12-05T22:55:53Z"},

 {"slug": "qidi-max4-3d-printer-amazon",
  "page_product": "QIDI Max4 3D Printer, 390×390×340mm Large Build Volume, 65℃ Heated Chamber, ASIN B0GF7YZ36Q, Size: MAX4",
  "identity": "match",
  "identity_note": "Opens on size 'MAX4'; the other size is 'MAX4 Combo' ($1,229.00, list $1,299.00). No redirect.",
  "price": 1099.00, "list_price": null,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": ["In Stock", "FREE scheduled delivery as soon as Tuesday, December 8, 8 AM - 8 PM Or fastest delivery Monday, December 7."],
  "ships_by": "delivery Tuesday, December 8",
  "sold_by_amazon": false, "seller": "Edify-Technology INC (ships from Amazon)", "others_from": null,
  "usd_us_store": true,
  "evidence": "Buy box '$1,099.00', no strikethrough in the price block; 'In Stock'; 'Ships from Amazon / Sold by Edify-Technology INC'; all-offers panel shows only the pinned offer.",
  "read_at": "2026-12-05T22:56:02Z"},

 {"slug": "litime-12v-100ah-xtra-mini",
  "page_product": "LiTime 12V 100Ah Xtra-Mini Bluetooth Small LiFePO4 Deep Cycle Battery for RV, Marine; Pack: 1 Pack",
  "identity": "match",
  "identity_note": "URL selects variant 46458555891932 = '1 Pack'; other options are 2 Pack and 1 Pack with a 20A or 10A charger.",
  "price": 338.39, "list_price": 469.99,
  "auto_discounts": ["Cyber Week Deals, '28 % OFF' (already in the $338.39 price; countdown 'Cyber Week Deals End In: 03D')"],
  "availability": "in_stock",
  "ship_words": ["FREE delivery Tue, Dec 8 - Fri, Dec 11", "US: Fast & Free Shipping | 2nd Day Delivery Available", "Free & Fast Shipping from Local Warehouses"],
  "ships_by": "delivery Tue, Dec 8 - Fri, Dec 11",
  "sold_by_amazon": null, "seller": null, "others_from": null,
  "usd_us_store": true,
  "evidence": "Price block '$338.39 $469.99 28 % OFF'; option row '1 Pack $338.39 $469.99'; breakpoints in title/bullets: 'Group 22NF', '19.13 lbs'; .js available:true; cookie-less cart '1 Pack' $338.39, no discount; Shopify currency USD, country US.",
  "read_at": "2026-12-05T23:10:39Z"}
]}
```
