# Store page audit a2: what a US shopper sees, read 2026-12-05 22:54-23:04 UTC

Method: Shopify stores read from `products/<handle>.js` (curl) plus the rendered page in a background tab of the agent Chrome; cart prices read with curl and a fresh cookie jar (add one unit, read `cart.js`, nothing else), so no browser coupon state is involved. Amazon read in a background tab (the browser's Amazon session delivers to ZIP 98004 and is not a Prime account), with the all-offers panel read for other sellers. Tenergy read by curl and in a tab; Creality in a tab only. No checkout started anywhere.

Things a reader should not miss:
- Three stores charge less in the cart than on the page, with no code: Redodo ($233.99 -> $222.30), Lofree ($119.00 -> $101.15), VIVIDSTORM (72 inch $1,774.00 -> $1,383.72). ALLPOWERS does the same under a first-order label ($664.05 -> $630.85).
- UGREEN on Amazon: $75.99 is a Prime-member price; the regular price is $109.99.
- Sold out: Baseus Blade H1, BLUETTI Apex 300 kit, Phrozen blade kit, OSCAL PowerMax 6000 kit.
- Anker Nano 70W listing prints model B121A (cable-included package), not A121A.

**xtar-1-5v-aa-4150mwh-8-pack** (Amazon B0CF8WTYX4). The listing stays on its ASIN and opens with size "8pcs 1.5V AA 4150mWh" selected (the other size is the 4-pack at $25.99). Buy box $45.99 ($5.75 per count), no crossed-out price, "In Stock", ships from Amazon, sold by AllmaybeDirect (not Amazon.com). No clip coupon on this item. Subscribe & Save shows $43.69. The other-offers panel holds no offer besides the featured one.

**kasa-apple-homekit-outdoor-smart-plug-ep40a-amazon** (Amazon B0BMWLH7X1). Same ASIN, title "Kasa Apple HomeKit Outdoor Smart Plug, EP40A, 2 Sockets, No Hub Required", pattern "Apple HomeKit, 2-Socket" selected (the other pattern, plain "2-Socket", is $47.32). Buy box $25.11, no list price, shipper and seller Amazon.com. Stock line reads "Only 15 left in stock (more on the way)." with delivery December 13 - 18. No coupon, no other offers.

**nuphy-air75-v3** (Amazon B0FFGD42TM). Same ASIN, title "NuPhy Air75 V3 Mechanical Keyboard with Knob, Black-Brown Nano Switches"; opens on Color Black, switch "Brown nano Switch" (Blush and Red nano are the other switch choices). Buy New $139.95, no list price, "In Stock", ships from Amazon, sold by NuPhy-Store. "New & Used (14) from $119.95": every other offer in the panel is Used ($119.95 to $151.95), so there is no second New offer.

**baseus-blade-h1-100w-20000mah** (baseus.com). The page sells "Baseus Blade H1 Digital Display Power Bank 20000mAh 100W" (single variant, SKU P10021604123-00) and shows it **sold out**: badge "SOLD OUT" and the only button is "NOTIFY ME WHEN AVAILABLE" (disabled). Sale price $89.99, regular price $99.99 (crossed out). Site banner "Black Friday Sale | Up to 60% off". No ship date for this item. Side note: a clean cart built through the store's cart endpoint attached an automatic $15 discount titled "26BFCM15" (total $74.99), but a shopper cannot add the item from the page today.

**bluetti-apex-300-b300k-home-backup-kit-single** (bluettipower.com). The URL keeps the kit handle but renders the Apex 300 family page (h1 "BLUETTI Apex 300 Versatile Power Station | 3,840W, 2,764.8Wh", page title "Apex 300 + B300K + Home Backup Kit（Single Apex 300） - BLUETTI US") with a "Select Options" list and nothing selected ("Your System ... Cash Price US$0.00"). The kit row reads "Apex 300 + B300K + Home Backup Kit（Single Apex 300） US$3,399.00 Out of Stock"; every option on the page is "Out of Stock", with the banner "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>" and "TEMPORARILY OUT OF STOCK ... Notify Me". No crossed-out price (compare-at equals price in the product data).

**redodo-12v-100ah-trolling-motor-low-temp** (redodopower.com). Page title "[BFCM EXTENDED] Redodo 12V 100Ah Lithium Trolling Motor Battery With Low Temp Protection"; opens on "12V 100Ah Low Temp - 1280Wh", Quantity "1 Pack" (SKU R12V100-100-LOW-TEMP-4-A100N). Page price $233.99 with $359.99 crossed out ("SAVE 35%"), "Only 29 item(s) left in stock!", "Free Shipping, expected to be delivered onDec 08 - Dec 12". **A clean cart takes a further automatic discount titled "5% OFF Auto-Applied": $222.30**, which the product page does not mention. The page never says "Group 31" for this battery (it uses the phrase for sibling products); the spec table gives size L13*W6.77*H8.43 inch. (In the agent Chrome's own session the cart instead carried a discount code, AW8, left over in that browser; I did not count it.)

**anker-nano-charger-70w-a121a** (Amazon B0F8VN61KR). Same ASIN, title "Anker Nano 70W Max 3-Port Fast Charger USB C ... (White, Cable Included)", Color White selected (four colours, all $39.99). The listing is the cable-included package: "What You Get: Anker Nano Charger (70W, 3 Ports), 4.9 ft USB-C to USB-C Cable", and the brand section prints **"Model Number: B121A"**; "A121A" appears nowhere on the page. Ports are USB-C1, USB-C2 and USB-A1. Buy New $39.99, no list price, "In Stock", ships from Amazon, sold by AnkerDirect. Other offers: one more New offer at $39.99 (also AnkerDirect) and Used from $31.99.

**synology-ds124** (Amazon B0BYJ165RS). Same ASIN, title "Synology DS124 Personal Backup & File Hub - Protect Photos, Secure Home Surveillance (1-Bay Diskless NAS)"; Size DS124, Style "1-bay; 1GB DDR4" selected. Buy box $159.99, no list price, "In Stock", shipper and seller Amazon.com. "New & Used (43) from $159.99"; the cheapest New offer from another seller is $169.99 plus $9.99 delivery (Neutron USA), and the cheapest with free delivery is $179.92 (Technology Galaxy).

**lofree-flow-lite-2-100** (lofree.co). Page "LOFREE Flow Lite 2 100"; opens on Number of Keys "100 Keys", Color White, Keyboard layout US (ANSI) (variant 50958948991195); Black and four other layouts are selectable, all in stock at the same price. The page shows one price, "Sale price $119.00", with no crossed-out figure. The site banner says "December Holiday Sale · 15% off keyboards · 20% off accessories", and **a clean cart applies it with no code: "15% Off Keyboards - December Holiday Sale", $101.15**. No ship-date wording on the page.

**vividstorm-s-pro-floor-rising-ust-alr** (vividstormscreen.com). Page "VIVIDSTORM S PRO Motorized Tension Floor Rising UST ALR Projector Screen"; opens on 72inch / Black / Non-Perforated (SKU VSDSTUST72H) with sizes 72, 84, 92, 100, 110, 120 and 130 inch, Black or White housing, Non-perforated or Perforated, all in stock. Page price for the 72 inch is $1,774.00 with $2,174.00 crossed out, under a badge "22% OFF Black Friday & Cyber Monday Deals / Add to Cart for Extra Savings & Rewards". **A clean cart takes that 22% automatically (line discount "VSBFC22FF"): 72 inch $1,383.72; 130 inch $2,485.86** (page price $3,187.00, list $3,587.00). Page prices by size, non-perforated: 72 $1,774, 84 $1,783, 92 $1,843, 100 $1,962, 110 $2,080, 120 $2,359, 130 $3,187; perforated is $20 more. Delivery note: "Delivery Lead-Time 2-14 working days" and "For screens larger than 121 inches, delivery lead-time is 30-45 working days by boat." (so the 130 inch ships later). The agent Chrome's own cart also carried a leftover code (VS3CJM, $30); not counted.

**phrozen-sonic-saber-blade-replacement-kit** (us.phrozen3d.com). Page "Phrozen Sonic Saber - Blade Replacement Kit", single variant; text "Include 20 blades, 2 collets, and 3 setscrews." Price $10.00 with $20.00 crossed out. **Sold out**: the button reads "Sold out" (disabled) with "Notify me when available". "Shipping calculated at checkout." A pop-up offers 10% off for joining the email list.

**ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon** (Amazon B0CLV3D3H6). Same ASIN, title "UGREEN 40Gbps M.2 NVMe Enclosure with Cooling Fan, Aluminum", no variant picker. **The $75.99 shown beside the title is a Prime-only price**: the buy box reads "Prime Member Price $75.99 ... This price is exclusively for Amazon Prime members." and below it "Regular Price $109.99". The title area shows "-31% $75.99, List Price: $109.99". So a shopper without Prime pays $109.99. "In Stock", ships from Amazon, sold by UGREEN GROUP LIMITED. Other offers are all Used (from $93.49). The page also says "There is a newer model of this item" (an 80Gbps Thunderbolt 5 enclosure, $219.99).

**anthbot-m5-lidar** (anthbot.com). Page "ANTHBOT M5 LiDAR" (title "ANTHBOT M5 LiDAR Robot Lawn Mower | ANTHBOT US"); opens on Package "M5 LiDAR" (the other package, "M5 LiDAR + Garage", is $958.00). Sale price $759.00, regular price $949.00, "Save $190.00". Add to cart is live; a clean cart shows $759.00 with no further discount. No ship-date wording, only "Free & Fast Shipping" and "Free Shipping On Orders Over $99". Copy says "no wires, no RTK required".

**tenergy-tn270-li-ion-18650-charger** (power.tenergy.com). Page "Tenergy TN270 Li-ion 18650/18500/14500 Fast Battery Charger", P/N 01270, Model TN270, no variants. "You Pay: $18.99" (instant savings $0.00, no crossed-out price). "In Stock" and "Order now to ship in 1 Business Day". Top banner: "FREE GROUND SHIPPING* On Orders Over $50 - Enter Coupon Code: THANKS" (a code, and this item alone is under $50).

**creality-k2-pro-combo** (store.creality.com). Page "K2 Pro / K2 Pro Combo 3D Printer" (300 × 300 × 300 mm); the option "K2 Pro Combo" is the one selected on load. Price $749.00 with $1,099.00 crossed out, "Save $350.00". "Estimated Shipping Date: Dec 5 - Dec 7", Add To Cart live, "Free Shipping". Other options: K2 Pro $549.00; "K2 Pro Combo V2(K2 Pro + 1*CFS 2)" $868.00, Sold Out; bundles from $869.00. I did not put it in a cart on this store (not Shopify; the page shows the price), so a cart-only discount, if any, is unread.

**ostand-q3-air-iphone-17-pro-max** (torraslife.com, ?variant=43938998222890). Page "Ostand Q3 Air for iPhone 17 Pro Max"; the URL's variant is Color "Forest Green" and the page shows it selected (four other colours, all $65.99, all in stock). "Regular price $65.99", no crossed-out price; a clean cart shows $65.99 with no discount. Add to Cart live. No ship date; "Free Shipping Over $29.99". Offers on the page: "Add 3, Save 15%" on accessories added with the case, a "40% OFF Special Deals / Copy Code" box (a code, "selected items"), and "Join TORRAS Club ... Get 10% Off".

**oscal-powermax-6000-4x-pm400-se-solar-kit** (store.oscal.hk, ?variant=68036591812828). Page "OSCAL Solar Generator Kit 6000W(PowerMax 6000+PM400 SE 400W Solar Panel)"; the URL's variant, US Standard / "PowerMax 6000 + 4PCS PM400 SE Solar Panel 400W", is selected. Sale price $2,799.98, regular price $3,999.98. **Sold out**: badge "Sold out", the buy button reads "Sold Out" (disabled), and every option carries "Variant sold out or unavailable". The page still shows a "Pre-sale Notice": "Estimated shipping date for the power station: December 14th" and "Bundle shipping: If you purchased a bundle, we will ship the solar panels first; the power station will be shipped later."

**amazfit-bip-max** (us.amazfit.com). Page "Bip Max" (title "Amazfit Bip Max Smartwatch with 2" AMOLED & 20-Day Battery"; body says 2.07" AMOLED display); opens on Color Silver. Dark Blue is marked SOLD OUT; Carbon Gray is in stock. "Regular price $99.99", no crossed-out price; clean cart $99.99, no discount. "Add to cart $99.99" live. Shipping words: "Order within 9d 05h 55m for delivery by Christmas", "Order by Dec 14 For delivery by Dec 24.", "Ships to US & Canada only", "Free shipping Orders over $99".

**allpowers-s2000-pro-1451wh** (iallpowers.com). Page "ALLPOWERS S2000 Pro Portable Power Station | 2400W 1451Wh", single variant. Sale price $664.05, regular price $1,399.00, "Save 53%". Add to cart live; "Shipping: Local delivery, 3-5 days delivery". **A clean cart attaches an automatic "Welcome Offer – 5% Off Your First Order": $630.85**; I left the price at $664.05 because the offer is labelled first-order. The "PRE-ORDER · Estimated dispatch from Dec 7, 2026" lines on the page belong to optional add-on solar panels, not to the S2000 Pro. A pop-up shows "8% OFF" (email sign-up).

**8849-tank-pad-5g-rugged-tablet-with-projector-amazon** (Amazon B0FBFKTFLM). Same ASIN, title "8849 Tank Pad 5G Android 15 Outdoor Rugged Tablet with Projector | 21000mAh ... 512GB", no variant picker. Bullets: "The original 16GB operating memory has been expanded up to 32GB" with 512GB ROM, and a 10.95" display. Buy box $529.99, no list price, "Only 12 left in stock - order soon.", ships from Amazon, sold by 8849 Mobile Phone. No coupon, no other offers.

```json
{
 "items": [
  {
   "slug": "xtar-1-5v-aa-4150mwh-8-pack",
   "page_product": "XTAR 4150mWh (2500mAh) 1.5V AA Rechargeable Batteries, size \"8pcs 1.5V AA 4150mWh\" selected (ASIN B0CF8WTYX4)",
   "identity": "match",
   "identity_note": "Opens on the 8pcs size; the picker's other size is 4pcs ($25.99).",
   "price": 45.99,
   "list_price": null,
   "auto_discounts": [
    "Subscribe & Save: $43.69 (only with a subscription)",
    "Amazon Store Card sign-up offer: $10 gift card on approval (\"pay $35.99 if approved\")"
   ],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "FREE delivery Thursday, December 10"
   ],
   "ships_by": "delivery Thursday, December 10 (to ZIP 98004)",
   "sold_by_amazon": false,
   "seller": "AllmaybeDirect (ships from Amazon)",
   "others_from": null,
   "usd_us_store": true,
   "evidence": "title: \"...(8pcs 1.5V AA 4150mWh)\"; ASIN field B0CF8WTYX4; price: buy box \"One-time purchase $45.99 / $5.75 per count\"; no List Price line near the price; availability: \"In Stock\"; seller: \"Ships from Amazon / Sold by AllmaybeDirect\"; others: all-offers panel total 0 beyond the pinned offer; US: \"Deliver to ... Bellevue 98004\", prices in $.",
   "read_at": "2026-12-05T22:54Z"
  },
  {
   "slug": "kasa-apple-homekit-outdoor-smart-plug-ep40a-amazon",
   "page_product": "Kasa Apple HomeKit Outdoor Smart Plug, EP40A, 2 Sockets, No Hub Required; pattern \"Apple HomeKit, 2-Socket\" selected (ASIN B0BMWLH7X1)",
   "identity": "match",
   "identity_note": "Opens on pattern \"Apple HomeKit, 2-Socket\"; the other pattern \"2-Socket\" ($47.32) is a different plug.",
   "price": 25.11,
   "list_price": null,
   "auto_discounts": [
    "Amazon Store Card sign-up offer: $10 gift card on approval (\"pay $15.11 if approved\")"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Only 15 left in stock (more on the way).",
    "FREE delivery December 13 - 18",
    "Or fastest delivery December 13 - 16"
   ],
   "ships_by": "delivery December 13 - 18 (to ZIP 98004)",
   "sold_by_amazon": true,
   "seller": "Amazon.com",
   "others_from": null,
   "usd_us_store": true,
   "evidence": "title and ASIN field B0BMWLH7X1; price: buy box \"$25.11\"; no List Price line; availability: \"Only 15 left in stock (more on the way).\"; seller: \"Shipper / Seller Amazon.com\"; others: all-offers panel total 0; US: \"Deliver to ... Bellevue 98004\".",
   "read_at": "2026-12-05T22:55Z"
  },
  {
   "slug": "nuphy-air75-v3",
   "page_product": "NuPhy Air75 V3 Mechanical Keyboard with Knob, 75% low profile, wireless; Color Black, \"Brown nano Switch\" selected (ASIN B0FFGD42TM)",
   "identity": "match",
   "identity_note": "Opens on Black / Brown nano Switch; Blush nano and Red nano switches selectable. The product name gives no colour or switch.",
   "price": 139.95,
   "list_price": null,
   "auto_discounts": [
    "Amazon Visa sign-up offer: $60 gift card on approval"
   ],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "FREE delivery Thursday, December 10"
   ],
   "ships_by": "delivery Thursday, December 10 (to ZIP 98004)",
   "sold_by_amazon": false,
   "seller": "NuPhy-Store (ships from Amazon)",
   "others_from": null,
   "usd_us_store": true,
   "evidence": "title and ASIN field B0FFGD42TM; price: \"Buy New $139.95\"; no List Price line; availability: \"In Stock\"; seller: \"Ships from Amazon / Sold by NuPhy-Store\"; others: \"Other sellers on Amazon New & Used (14) from $119.95\", all 13 non-featured offers in the panel are Used (lowest Used $119.95), no other New offer.",
   "read_at": "2026-12-05T22:56Z"
  },
  {
   "slug": "baseus-blade-h1-100w-20000mah",
   "page_product": "Baseus Blade H1 Digital Display Power Bank 20000mAh 100W (single variant, SKU P10021604123-00)",
   "identity": "match",
   "identity_note": "Single variant (41896220622925); no picker.",
   "price": 89.99,
   "list_price": 99.99,
   "auto_discounts": [
    "Site banner: \"Black Friday Sale | Up to 60% off\" (already in the $89.99 sale price)",
    "Cart-only automatic discount \"26BFCM15\": $15 off, seen when the variant was put in a clean cart via the cart endpoint (total $74.99); not reachable from the page while sold out",
    "\"Free Shipping Over $20\""
   ],
   "availability": "sold_out",
   "ship_words": [
    "SOLD OUT",
    "NOTIFY ME WHEN AVAILABLE"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1 and SKU line \"SKU: P10021604123-00\"; price: \"Sale price $89.99 USD / Regular price $99.99 USD\"; availability: badge \"SOLD OUT\", button \"NOTIFY ME WHEN AVAILABLE\" disabled, products/<handle>.js available=false; US: \"United States/English\", Shopify currency USD.",
   "read_at": "2026-12-05T22:57Z"
  },
  {
   "slug": "bluetti-apex-300-b300k-home-backup-kit-single",
   "page_product": "Apex 300 family page; option \"Apex 300 + B300K + Home Backup Kit（Single Apex 300）\" listed at US$3,399.00, Out of Stock (variant 47845029871835, SKU APEX300-5-14-SPFUS-00)",
   "identity": "match",
   "identity_note": "Page opens with no option selected (Cash Price US$0.00); the kit is one row of the Select Options list and is marked Out of Stock, as is every other row.",
   "price": 3399.0,
   "list_price": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Apex 300 is currently sold out. Looking for a great alternative? Check out the Apex 200>>",
    "Out of Stock",
    "TEMPORARILY OUT OF STOCK",
    "Get notified when it's back in stock",
    "2–5 Business Days Delivery (Except for pre-sale products)",
    "Each unit will be delivered separately."
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: options row \"Apex 300 + B300K + Home Backup Kit（Single Apex 300） / US$3,399.00 / Out of Stock\"; price: same row, and products/<handle>.js price 339900 = compare_at 339900; availability: row \"Out of Stock\", banner \"Apex 300 is currently sold out\", footer bar \"TEMPORARILY OUT OF STOCK ... Notify Me\", .js available=false; US: title \"BLUETTI US\", prices \"US$\".",
   "read_at": "2026-12-05T22:58Z"
  },
  {
   "slug": "redodo-12v-100ah-trolling-motor-low-temp",
   "page_product": "Redodo 12V 100Ah Lithium Trolling Motor Battery With Low Temp Protection; \"12V 100Ah Low Temp - 1280Wh\", Quantity \"1 Pack\" selected (variant 41538217672794)",
   "identity": "match",
   "identity_note": "Opens on 1 Pack. Other quantities: 1 Pack + 20A Charger ($312.83), 2 Pack ($463.30), 3 Pack ($694.95), 4 Pack ($917.24), 1 Pack (Class Look) ($237.99). The page does not print \"Group 31\" for this item; spec size L13*W6.77*H8.43 inch.",
   "price": 222.3,
   "list_price": 359.99,
   "auto_discounts": [
    "Cart, automatic, no code: \"5% OFF Auto-Applied\" takes $11.69 off the $233.99 page price (clean cart total $222.30)",
    "Sale price $233.99 vs $359.99 under \"BFCM EXTENDED SALE! Last Chance to Save!\" with a countdown of about 1 day 5 hours at read time",
    "First-order offer: \"Get Limited-time 10% Off for Your First Order\" for subscribing (gives a code, not automatic)",
    "Free shipping"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free Shipping, expected to be delivered onDec 08 - Dec 12",
    "Only 29 item(s) left in stock!",
    "Free& Fast Delivery in 2-5 Days"
   ],
   "ships_by": "delivered Dec 08 - Dec 12",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1 and selected swatches \"Options: 12V 100Ah Low Temp - 1280Wh\", \"Quantity: 1 Pack\"; page price: \"$233.99 $359.99 SAVE 35%\"; cart price: clean-cookie cart.js line discount \"5% OFF Auto-Applied\" 1169 cents, total 22230; availability: \"Add to cart\" live, \"Only 29 item(s) left in stock!\"; US: Shopify country US, currency USD.",
   "read_at": "2026-12-05T22:58Z"
  },
  {
   "slug": "anker-nano-charger-70w-a121a",
   "page_product": "Anker Nano 70W Max 3-Port Fast Charger USB C (White, Cable Included); Color White selected (ASIN B0F8VN61KR)",
   "identity": "match",
   "identity_note": "Same 70 W, 2x USB-C + 1x USB-A charger, but the page is the cable-included package and prints \"Model Number: B121A\"; \"A121A\" is not on the page. Opens on White; three other colours at the same price.",
   "price": 39.99,
   "list_price": null,
   "auto_discounts": [
    "Amazon Store Card sign-up offer: $10 gift card on approval (\"pay $29.99 if approved\")"
   ],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "FREE delivery Thursday, December 10"
   ],
   "ships_by": "delivery Thursday, December 10 (to ZIP 98004)",
   "sold_by_amazon": false,
   "seller": "AnkerDirect (ships from Amazon)",
   "others_from": 39.99,
   "usd_us_store": true,
   "evidence": "title \"...(White, Cable Included)\", ASIN field B0F8VN61KR, A+ text \"Model Number: B121A\", spec lines \"USB-A1: ...\" and \"Three-Port Output: USB-C1 + USB-C2 + USB-A1\"; price: \"Buy New $39.99\"; no List Price line for this item; availability: \"In Stock\"; seller: \"Ships from Amazon / Sold by AnkerDirect\"; others: \"New & Used (7) from $31.99\", panel shows Used $31.99-$33.99 and one more New at $39.99.",
   "read_at": "2026-12-05T22:56Z"
  },
  {
   "slug": "synology-ds124",
   "page_product": "Synology DS124 Personal Backup & File Hub (1-Bay Diskless NAS); Size DS124, Style \"1-bay; 1GB DDR4\" selected (ASIN B0BYJ165RS)",
   "identity": "match",
   "identity_note": "Opens on DS124 / 1-bay; 1GB DDR4. The style picker also lists 2-bay and 4-bay models.",
   "price": 159.99,
   "list_price": null,
   "auto_discounts": [
    "Amazon Store Card sign-up offer: $10 gift card on approval (\"pay $149.99 if approved\")"
   ],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "FREE delivery Thursday, December 10"
   ],
   "ships_by": "delivery Thursday, December 10 (to ZIP 98004)",
   "sold_by_amazon": true,
   "seller": "Amazon.com",
   "others_from": 169.99,
   "usd_us_store": true,
   "evidence": "title and ASIN field B0BYJ165RS; price: buy box \"$159.99\"; no List Price line; availability: \"In Stock\"; seller: \"Shipper / Seller Amazon.com\"; others: \"Other sellers on Amazon New & Used (43) from $159.99\"; all-offers panel lowest other New = $169.99 + $9.99 delivery (Neutron USA), next $172.39 + $16.63, lowest with free delivery $179.92 (Technology Galaxy).",
   "read_at": "2026-12-05T22:56Z"
  },
  {
   "slug": "lofree-flow-lite-2-100",
   "page_product": "Lofree Flow Lite 2 100 Low-profile Mechanical Keyboard; 100 Keys, White, US (ANSI) selected (variant 50958948991195)",
   "identity": "match",
   "identity_note": "Opens on White / US (ANSI). Black and UK, DE, FR, JP layouts selectable at the same $119.00. Page text: \"96% layout / 100 keys\", \"45g POM Echo switches\".",
   "price": 101.15,
   "list_price": 119.0,
   "auto_discounts": [
    "Cart, automatic, no code: \"15% Off Keyboards - December Holiday Sale\" takes $17.85 off (banner: \"December Holiday Sale · 15% off keyboards · 20% off accessories\")"
   ],
   "availability": "in_stock",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: heading \"Flow Lite 2 100\", pickers \"Number of Keys: 100 Keys\", \"Color: White\", \"Keyboard layout: US (ANSI)\"; page price: \"Sale price $119.00\" (not crossed out; entered as list_price because the cart charges less); cart price: clean-cookie cart.js line discount \"15% Off Keyboards - December Holiday Sale\" 1785 cents, total 10115; availability: \"Add to cart\" live, .js available=true for all ten variants; US: Shopify country US, currency USD.",
   "read_at": "2026-12-05T22:59Z"
  },
  {
   "slug": "vividstorm-s-pro-floor-rising-ust-alr",
   "page_product": "VIVIDSTORM S PRO Motorized Tension Floor Rising UST ALR Projector Screen; 72inch / Black / Non-Perforated selected (variant 34087705018508, SKU VSDSTUST72H)",
   "identity": "match",
   "identity_note": "Opens on 72inch / Black / Non-perforated. All seven sizes 72-130 inch selectable in Black or White, Non-perforated or Perforated; the price entered is for the 72 inch default. Page prices (non-perforated): 72 $1,774, 84 $1,783, 92 $1,843, 100 $1,962, 110 $2,080, 120 $2,359, 130 $3,187; after the automatic 22% the 130 inch is $2,485.86.",
   "price": 1383.72,
   "list_price": 2174.0,
   "auto_discounts": [
    "Cart, automatic, no code: 22% off, line discount titled \"VSBFC22FF\" (page badge: \"22% OFF Black Friday & Cyber Monday Deals\", \"Add to Cart for Extra Savings & Rewards\"); 72 inch $1,774.00 -> $1,383.72",
    "Sale price $1,774.00 vs $2,174.00 crossed out (72 inch)",
    "\"Free Worldwide Shipping\"; \"This price includes shipping (tax excluded)\"",
    "Bundle offers: \"Buy products from these collections and save 21%\" / 14% / 18% when bought with listed projectors or cabinets"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Delivery Lead-Time 2-14 working days；",
    "For screens larger than 121 inches, delivery lead-time is 30-45 working days by boat.；"
   ],
   "ships_by": "2-14 working days (72-120 inch); 30-45 working days by boat for the 130 inch",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1, \"SKU: VSDSTUST72H\", pickers \"Screen Diagonal Size: 72inch\", \"Screen Housing Color: Black\", \"Version: Non-Perforated\"; page price: \"$2,174.00 $1,774.00\"; cart price: clean-cookie cart.js line discount \"VSBFC22FF\" 39028 cents, total 138372 (130 inch: 70114 off, total 248586); availability: \"Add To Cart\" live, .js available=true on all 28 variants; ship words under \"About Price & Delivery Lead-Time:\"; US: Shopify country US, currency USD.",
   "read_at": "2026-12-05T23:00Z"
  },
  {
   "slug": "phrozen-sonic-saber-blade-replacement-kit",
   "page_product": "Phrozen Sonic Saber - Blade Replacement Kit (20 blades, 2 collets, 3 setscrews), single variant (SKU 53010150232001)",
   "identity": "match",
   "identity_note": "Single variant (44804973461782); no picker.",
   "price": 10.0,
   "list_price": 20.0,
   "auto_discounts": [
    "Sale price $10.00 vs $20.00",
    "Email sign-up pop-up: \"Subscribe and Enjoy 10% OFF\" (needs sign-up)"
   ],
   "availability": "sold_out",
   "ship_words": [
    "Sold out",
    "Notify me when available",
    "Shipping calculated at checkout."
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1 and \"Include 20 blades, 2 collets, and 3 setscrews.\"; price: \"$10.00 $20.00\"; availability: button \"Sold out\" disabled, \"Notify me when available\", .js available=false; US: \"Phrozen US\", \"United States (USD $)\".",
   "read_at": "2026-12-05T23:01Z"
  },
  {
   "slug": "ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon",
   "page_product": "UGREEN 40Gbps M.2 NVMe Enclosure with Cooling Fan, Aluminum (ASIN B0CLV3D3H6), no variant picker",
   "identity": "match",
   "identity_note": "No variants. Page notes \"There is a newer model of this item\" (UGREEN 80Gbps Thunderbolt 5 enclosure).",
   "price": 109.99,
   "list_price": 109.99,
   "auto_discounts": [
    "Prime members only: \"Prime Member Price $75.99\" (\"This price is exclusively for Amazon Prime members.\"), shown as \"-31%\" against List Price $109.99",
    "Amazon Visa sign-up offer: $60 gift card on approval"
   ],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "FREE delivery Thursday, December 10",
    "Join Prime to get FREE delivery Tomorrow, December 6"
   ],
   "ships_by": "delivery Thursday, December 10 at the regular price (to ZIP 98004)",
   "sold_by_amazon": false,
   "seller": "UGREEN GROUP LIMITED (ships from Amazon)",
   "others_from": null,
   "usd_us_store": true,
   "evidence": "title and ASIN field B0CLV3D3H6; price: buy box \"Prime Member Price $75.99\" then \"Regular Price $109.99 ... Ships from: Amazon Sold by: UGREEN GROUP LIMITED\"; list: \"List Price: $109.99\" (equal to the regular price); availability: \"In Stock\"; seller: \"Ships from Amazon / Sold by UGREEN GROUP LIMITED\"; others: \"New & Used (12) from $93.49\", all 11 non-featured offers Used ($93.49-$104.49), no other New offer.",
   "read_at": "2026-12-05T22:57Z"
  },
  {
   "slug": "anthbot-m5-lidar",
   "page_product": "ANTHBOT M5 LiDAR robot lawn mower; Package \"M5 LiDAR\" selected (variant 52670595465518, SKU 105010083)",
   "identity": "match",
   "identity_note": "Opens on package \"M5 LiDAR\"; \"M5 LiDAR + Garage\" is $958.00 (list $1,148.00).",
   "price": 759.0,
   "list_price": 949.0,
   "auto_discounts": [
    "Sale price $759.00 vs $949.00 (\"Save $190.00\")",
    "\"Free Shipping On Orders Over $99\"",
    "Email sign-up: \"Subscribe now for $50 off your first order\" (needs sign-up)",
    "\"Enter the draw to win up to 50% off.\" (a draw, needs sign-up)"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Tax excluded. Shipping calculated at checkout",
    "Free & Fast Shipping"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1 \"ANTHBOT M5 LiDAR\", picker \"Package: M5 LiDAR / M5 LiDAR + Garage\", text \"no wires, no RTK required\"; price: \"Sale price $759.00 / Regular price $949.00 / Save $190.00\"; cart: clean-cookie cart.js total 75900, no discount; availability: \"Add to cart\" live, .js available=true; US: \"US(English/$USD)\", Shopify country US.",
   "read_at": "2026-12-05T23:01Z"
  },
  {
   "slug": "tenergy-tn270-li-ion-18650-charger",
   "page_product": "Tenergy TN270 Li-ion 18650/18500/14500 Fast Battery Charger (P/N 01270, UPC 844949005944), no variants",
   "identity": "match",
   "identity_note": "No variant picker.",
   "price": 18.99,
   "list_price": null,
   "auto_discounts": [
    "Banner: \"FREE GROUND SHIPPING* On Orders Over $50 - Enter Coupon Code: THANKS\" (needs the code and a $50 order)"
   ],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "Order now to ship in 1 Business Day"
   ],
   "ships_by": "ships in 1 business day",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1 and \"P/N 01270\", spec \"Model: TN270\"; price: \"You Pay:$18.99\", meta product:price:amount 18.99 USD, \"instant savings: $0.00\"; availability: \"In Stock\", meta og:availability instock; ship: \"Order now to ship in 1 Business Day\"; US: USD, US phone and California tax note.",
   "read_at": "2026-12-05T23:02Z"
  },
  {
   "slug": "creality-k2-pro-combo",
   "page_product": "Creality K2 Pro / K2 Pro Combo 3D Printer; option \"K2 Pro Combo\" selected",
   "identity": "match",
   "identity_note": "Opens on \"K2 Pro Combo\" (option tile marked active). Other tiles: K2 Pro $549.00; K2 Pro Combo V2 (K2 Pro + 1*CFS 2) $868.00, Sold Out; three bundles.",
   "price": 749.0,
   "list_price": 1099.0,
   "auto_discounts": [
    "Sale price $749.00 vs $1,099.00 (\"Save $350.00\")",
    "\"Free Shipping\"",
    "\"Earn 149 points. ≈ US $15\" (loyalty points)",
    "Email sign-up: \"Subscribe now to get $500 welcome coupon pack!\" (coupons, needs sign-up)"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 5 - Dec 7"
   ],
   "ships_by": "Dec 5 - Dec 7",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: heading \"K2 Pro / K2 Pro Combo 3D Printer\", option tile \"K2 Pro Combo\" with class active, \"300 × 300 × 300 mm Build Volume\", copy \"chamber temperature (up to 60°C)\"; price: \"$749.00 $1,099.00 Save $350.00\", page data price 749 USD; availability: \"Add To Cart\"/\"Buy Now\" live, page data InStock; ship: \"Estimated Shipping Date: Dec 5 - Dec 7\"; US: \"US(English)\", priceCurrency USD. Cart not read.",
   "read_at": "2026-12-05T23:02Z"
  },
  {
   "slug": "ostand-q3-air-iphone-17-pro-max",
   "page_product": "TORRAS Ostand Q3 Air for iPhone 17 Pro Max; Color \"Forest Green\" selected (variant 43938998222890, SKU DLZ-Q3AIR-17PM-Green)",
   "identity": "match",
   "identity_note": "URL variant = Forest Green, shown selected. Shadow Black, Glacier Sprint, Deep Blue and Energy Orange selectable at the same price. The product name gives no colour.",
   "price": 65.99,
   "list_price": null,
   "auto_discounts": [
    "Accessory tiers: \"Add 3, Save 15%\" (Save 5% / 10% / 15% as 1 / 2 / 3 listed accessories are added)",
    "\"Free Shipping Over $29.99\"",
    "\"40% OFF Special Deals\" with \"Copy Code\": \"Exclusive savings on selected items.\" (a code, not automatic)",
    "\"Join TORRAS Club ... Get 10% Off\" (membership sign-up)"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free Shipping Over $29.99",
    "Shipping available to 100+ countries"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1, \"Device iPhone 17 Pro Max\", \"Color: Forest Green\"; price: \"Regular price $65.99\" and total \"$65.99\"; cart: clean-cookie cart.js total 6599, no discount; availability: \"Add to Cart\"/\"Buy Now\" live, .js available=true for all five colours; US: \"United States / EN\", Shopify country US, currency USD.",
   "read_at": "2026-12-05T23:03Z"
  },
  {
   "slug": "oscal-powermax-6000-4x-pm400-se-solar-kit",
   "page_product": "OSCAL Solar Generator Kit 6000W (PowerMax 6000 + PM400 SE 400W Solar Panel); US Standard / \"PowerMax 6000 + 4PCS PM400 SE Solar Panel 400W\" selected (variant 68036591812828)",
   "identity": "match",
   "identity_note": "URL variant = US Standard / 4PCS, shown selected. All eight variants (1-4 panels, US and EU Standard) are sold out.",
   "price": 2799.98,
   "list_price": 3999.98,
   "auto_discounts": [
    "Sale price $2,799.98 vs $3,999.98",
    "\"Free shipping on all products!\""
   ],
   "availability": "sold_out",
   "ship_words": [
    "Sold out",
    "Variant sold out or unavailable",
    "Pre-sale Notice",
    "Estimated shipping date for the power station: December 14th",
    "Bundle shipping: If you purchased a bundle, we will ship the solar panels first; the power station will be shipped later.",
    "Shipping calculated at checkout.",
    "Delivered in 3 to 10 days"
   ],
   "ships_by": "power station estimated December 14th (pre-sale notice; not orderable now)",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1 and picker \"Options: PowerMax 6000 + 4PCS PM400 SE Solar Panel 400W\"; price: \"Sale price $2,799.98 / Regular price $3,999.98\"; availability: badge \"Sold out\", button \"Sold Out\" disabled, \"Variant sold out or unavailable\", .js available=false on all variants; ship: \"Pre-sale Notice\" block under the price; US: \"United States (USD $)\", Shopify country US.",
   "read_at": "2026-12-05T23:03Z"
  },
  {
   "slug": "amazfit-bip-max",
   "page_product": "Amazfit Bip Max smartwatch, 2.07\" AMOLED; Color Silver selected (variant 49118180442364, SKU W2568US2N)",
   "identity": "match",
   "identity_note": "Opens on Silver (in stock). Carbon Gray in stock; Dark Blue marked SOLD OUT. The product name gives no colour.",
   "price": 99.99,
   "list_price": null,
   "auto_discounts": [
    "\"Free shipping Orders over $99\"",
    "\"HSA/FSA ELIGIBLE Save an average of 30%\" (pre-tax health account spending, not a store discount)"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Order within 9d 05h 55m for delivery by Christmas",
    "Order by Dec 14 For delivery by Dec 24.",
    "Ships to US & Canada only"
   ],
   "ships_by": "delivery by Dec 24 if ordered by Dec 14",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1 \"Bip Max\", tile \"2.07\" display\", \"COLOR: SILVER\"; price: \"Regular price $99.99\" and button \"Add to cart $99.99\"; cart: clean-cookie cart.js total 9999, no discount; availability: add-to-cart live for Silver, \"Dark Blue SOLD OUT\", .js available true/false/true for Silver/Dark Blue/Carbon Gray; US: us.amazfit.com, Shopify country US, currency USD.",
   "read_at": "2026-12-05T23:03Z"
  },
  {
   "slug": "allpowers-s2000-pro-1451wh",
   "page_product": "ALLPOWERS S2000 Pro Portable Power Station | 2400W 1451Wh, single variant (42882903310489, SKU S2000-PLUS-US)",
   "identity": "match",
   "identity_note": "Single variant; no picker (only optional add-on panels).",
   "price": 664.05,
   "list_price": 1399.0,
   "auto_discounts": [
    "Cart, automatic, no code, labelled first order: \"Welcome Offer – 5% Off Your First Order\" takes $33.20 off (clean cart total $630.85)",
    "Sale price $664.05 vs $1,399.00 (\"Save 53%\")",
    "Email sign-up pop-up: \"8% OFF\" (needs sign-up)"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Local delivery, 3-5 days delivery"
   ],
   "ships_by": "3-5 days delivery",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "product: h1 and \"WHAT'S INCLUDED: S2000 Pro, 1 × AC Charging Cable\"; price: \"Sale price $664.05 USD / Regular price $1,399.00 USD / Save 53%\"; cart: clean-cookie cart.js cart-level discount \"Welcome Offer – 5% Off Your First Order\" 3320 cents, total 63085; availability: \"Add to cart\" live, .js available=true; ship: \"Shipping / Local delivery, 3-5 days delivery\"; the PRE-ORDER lines sit under \"Recommended Add-ons\" (SP039, SP037, SF200 panels); US: \"ALLPOWERS US\", Shopify country US, currency USD.",
   "read_at": "2026-12-05T23:04Z"
  },
  {
   "slug": "8849-tank-pad-5g-rugged-tablet-with-projector-amazon",
   "page_product": "8849 Tank Pad 5G Android 15 Outdoor Rugged Tablet with Projector, 21000mAh, 512GB, 10.95\" (ASIN B0FBFKTFLM), no variant picker",
   "identity": "match",
   "identity_note": "No variants. Listing headlines \"32GB RAM+512GB ROM\" and explains it as 16GB physical memory expanded with virtual memory.",
   "price": 529.99,
   "list_price": null,
   "auto_discounts": [
    "Amazon Visa sign-up offer: \"Get $60 off instantly: Pay $469.99 upon approval for Amazon Visa.\""
   ],
   "availability": "in_stock",
   "ship_words": [
    "Only 12 left in stock - order soon.",
    "FREE delivery Thursday, December 10"
   ],
   "ships_by": "delivery Thursday, December 10 (to ZIP 98004)",
   "sold_by_amazon": false,
   "seller": "8849 Mobile Phone (ships from Amazon)",
   "others_from": null,
   "usd_us_store": true,
   "evidence": "title and ASIN field B0FBFKTFLM; bullets \"32GB RAM+512GB ROM ... original 16GB operating memory\", \"10.95\" Display\", \"21000mAh Battery\"; price: buy box \"$529.99\"; no List Price line; availability: \"Only 12 left in stock - order soon.\"; seller: \"Ships from Amazon / Sold by 8849 Mobile Phone\"; others: all-offers panel total 0.",
   "read_at": "2026-12-05T22:57Z"
  }
 ]
}
```
