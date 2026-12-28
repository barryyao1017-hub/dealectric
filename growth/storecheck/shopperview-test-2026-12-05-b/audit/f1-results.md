# Store page read f1: what a US shopper sees (read 2026-12-05 23:40Z to 2026-12-06 00:04Z)

Method: Shopify stores read by the product .js, the rendered page in a background tab of the agent's Chrome, and a clean cookie-less cart (curl, own cookie jar: add one unit, read cart.js, clear). Where a curl cart was not possible (AV Access returns 520, Blackview challenges curl, Marshall is not Shopify) the cart was read in the Chrome and only my own line removed. Amazon: no cart; see the note below.

**Amazon was mostly blocked by a bot check.** Amazon served its "Click the button below to continue shopping" interstitial on 12 of 14 page loads. I never clicked it. Two loads got through (Jackery in full, Baseus listing only); the other five Amazon products are `blocked` with null fields. After the first checks I still made a few spaced plain re-loads (no clicking), then stopped when a slow one-load-per-listing pass was blocked on all six.

**litime-12v-100ah-xtra-mini.** Right item (1 Pack, Group 22NF, 19.13 lb). $338.39 against a crossed-out $469.99, in stock, free delivery Dec 8-11. Clean cart shows no discount. The shared Chrome cart had a leftover code TOPKF10 attached by someone else; not counted.

**qidi-max4-3d-printer-amazon.** Blocked: bot check on both loads. Nothing read.

**baseus-blade-hd-laptop-power-bank-amazon.** Listing read once: $53.95 (limited time deal, list $89.99), In Stock, ships from Amazon, sold by Baseus Brand Store. The all-offers list could not be read (bot check); the listing said "New (4) from $53.95". Title says "Blade", not "Blade HD"; the HD wording is unconfirmed.

**jackery-explorer-5000-plus.** Right ASIN and style. $3,499.00, no crossed-out price, sold and shipped by Jackery Inc, no other offers in the all-offers list. No "In Stock" line; delivery is quoted for January 7-11, so I marked it ships_later.

**gardepro-e5s-non-cellular-trail-camera.** Blocked: bot check on both loads. Nothing read.

**rexing-r4-pro.** Page says $224.00 (regular $319.99), but the cart takes an automatic "Buy More, Save More – $20 Off" with a single unit, so a shopper pays $204.00. No shipping wording on the page. In stock.

**esun-tpu-lw.** The URL redirects off the Shopify store to www.esun3d.com/etpu-lw-product: a catalog page for the right filament with no price, an "Inquiry" button in place of add to cart, and all three colours flagged out of stock. Cannot be ordered there.

**marshall-minor-iv.** Black, $79.99 against $159.99, in stock, free delivery estimated in 2 business days. Bag total with one unit and no code: $79.99.

**avaccess-8ksw21dp-dm.** $159.99, no crossed-out price, in stock, "3-Day Delivery from Local Warehouse (US/CA)". Cart shows $159.99 with no discount.

**ugreen-nexode-pro-160w-retractable-cable-charger.** Judgement call. The page shows $149.99 with "Code: UL95127", but the store's own Add to Cart button attaches that code by itself and the cart shows $99.99 with nothing typed, so I give $99.99. A bare cart without the store's button shows $149.99; a reader that excludes page-printed codes would say $149.99.

**gamakay-tk75-tmr.** $99.99 against $159.99 for every variant, including ANSI / Black / Phoenix V3; in stock. The page opens on ISO DE by default. Clean cart: no discount. No dispatch wording.

**natures-generator-l6000-power-pod.** L6000 + Power Pod, $3,899.99 against $4,499.98, in stock, cart shows no discount. No shipping or pre-order wording on the page.

**blackview-active-10-pro.** The Chrome opened the store in GB / GBP; switched to the US view. There the 12GB+256GB is $479.99 against $689.99 and sold out ("Out of stock"), as are all four variants; it cannot be added to the cart.

**bougerv-arch2-200w.** Page says $249.99 (regular $279.99), but the cart takes an automatic 10% "GGP10" on one unit, so a shopper pays $225.00. In stock; no shipping wording on the page. The store's button also adds an optional $7.69 Seel protection line, not counted.

**tenways-cgo600-pro-c.** CGO600 Pro, 8-Speed Chain, $1,599.00 against $1,899.00, in stock, "Ships in 3-5 business days from the United States". Cart shows no discount.

**autel-evo-ii-dual-640t-v3-rugged-bundle.** $4,199.00 after an automatic $200 Winter Sale discount the page announces ("Discount applied automatically") and the cart confirms; regular $4,399.00. U.S. stock, delivery Dec 9-11.

**hcalory-tb2s-plus.** $199.99 against $331.99, sold out in every plug type ("Out of stock", notify-me form); cannot be added to the cart.

**ecoflow-trail-300-dc.** Blocked: bot check. Nothing read.

**fiio-dm13-bt.** Blocked: bot check. Nothing read.

**oupes-mega-1-lite.** Blocked: bot check. Nothing read.

```json
{
 "items": [
  {
   "slug": "litime-12v-100ah-xtra-mini",
   "page_product": "LiTime 12V 100Ah Xtra-Mini Bluetooth Small LiFePO4 Deep Cycle Battery, variant '1 Pack' (SKU L12V100-100-XTRA-MINI-BT-4-A55)",
   "identity": "match",
   "identity_note": "URL opens on the 1 Pack variant (46458555891932); other options are 2 Pack and two charger bundles",
   "price": 338.39,
   "list_price": 469.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "FREE delivery Tue, Dec 8 - Fri, Dec 11"
   ],
   "ships_by": "Tue, Dec 8 - Fri, Dec 11 (delivery)",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page: 'Group 22NF (9.02×5.43×8.19 in) & ultra-light 19.13 lbs'; buy box '$338.39 $469.99 28 % OFF', 'Cyber Week Deals End In'; clean cookie-less cart: line 338.39, subtotal 338.39, no discount lines; variant available=true, 'Add to Cart' shown; 'FREE delivery Tue, Dec 8 - Fri, Dec 11'. The shared Chrome cart carried a leftover discount CODE 'TOPKF10' (type discount_code, -10%, attached before I added anything, not printed on the page or in any loaded script), so it is not counted.",
   "read_at": "2026-12-05T23:41:00Z"
  },
  {
   "slug": "qidi-max4-3d-printer-amazon",
   "page_product": null,
   "identity": "blocked",
   "identity_note": "https://www.amazon.com/dp/B0GF7YZ36Q returned Amazon's bot-check interstitial on both loads (23:41Z, 00:02Z); never clicked through",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": null,
   "evidence": "bot check: Amazon served its 'Click the button below to continue shopping' interstitial instead of the listing; not clicked; fields left null",
   "read_at": "2026-12-06T00:02:53Z"
  },
  {
   "slug": "baseus-blade-hd-laptop-power-bank-amazon",
   "page_product": "Baseus Laptop Portable Charger 100W 20000mAh, Blade Travel Power Bank Fast Charging 2 USB-C & 2 USB-A Port (ASIN B0DK8V9LSV, no variant picker)",
   "identity": "match",
   "identity_note": "ASIN on the page is B0DK8V9LSV (no redirect) and it is the 100 W / 20,000 mAh Blade; the title says 'Blade', not 'Blade HD', and the bullets could not be read before the bot check, so the 'HD' wording is unconfirmed",
   "price": 53.95,
   "list_price": 89.99,
   "auto_discounts": [
    "Limited time deal: -40% off List Price $89.99, shown to every shopper in the buy box (no code)"
   ],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "FREE delivery Friday, December 11. Order within 8 hrs 4 mins"
   ],
   "ships_by": "Friday, December 11 (delivery)",
   "sold_by_amazon": false,
   "seller": "Baseus Brand Store",
   "others_from": null,
   "usd_us_store": true,
   "evidence": "one listing load succeeded at 23:55Z (four other loads hit the bot check): price '$53.95 with 40 percent savings', 'List Price: $89.99', badge 'Limited time deal'; availability 'In Stock'; 'Ships from Amazon / Sold by Baseus Brand Store'; no Prime-only price message. Not counted: 'Save 5% on 2 select item(s)', 'Free bonus item with $82.99 purchase'. others_from null = bot check: the all-offers list returned 503 / the interstitial on every try; the listing itself said 'Other sellers on Amazon New (4) from $53.95 & FREE Shipping', so other new offers exist but were not read. Browser was signed in to an Amazon account with a [home ZIP] delivery address.",
   "read_at": "2026-12-05T23:55:54Z"
  },
  {
   "slug": "jackery-explorer-5000-plus",
   "page_product": "Jackery Explorer 5000 Plus Power Station, 5040Wh, 7200W AC Output; Style selected: 'Explorer 5000 Plus(5040Wh)' (ASIN B0DFGLG35L)",
   "identity": "match",
   "identity_note": "ASIN on the page is B0DFGLG35L (no redirect); style picker opens on the bare 'Explorer 5000 Plus(5040Wh)', other styles are bundles with EB / solar panels",
   "price": 3499.0,
   "list_price": null,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "FREE delivery January 7 - 11. Details",
    "Arrives after Christmas."
   ],
   "ships_by": "January 7 - 11 (delivery)",
   "sold_by_amazon": false,
   "seller": "Jackery Inc",
   "others_from": null,
   "usd_us_store": true,
   "evidence": "buy box '$3,499.00', no crossed-out price shown; 'Add to cart' and 'Buy Now' present; the availability line was empty (no 'In Stock' text) and the only timing is 'FREE delivery January 7 - 11 ... Arrives after Christmas', about a month out, so ships_later rather than in_stock (not called a pre-order); 'Shipper / Seller Jackery Inc' (seller-fulfilled, not Amazon); all-offers list loaded (HTTP 200): one pinned New offer $3,499.00, ships from and sold by Jackery Inc, other-offer count 0, so others_from null. Read at 23:54Z in the one window Amazon served the page; a re-read hit the bot check. Browser was signed in to an Amazon account with a [home ZIP] delivery address.",
   "read_at": "2026-12-05T23:54:55Z"
  },
  {
   "slug": "gardepro-e5s-non-cellular-trail-camera",
   "page_product": null,
   "identity": "blocked",
   "identity_note": "https://www.amazon.com/dp/B09ZLLH64Q returned Amazon's bot-check interstitial on both loads (23:57Z, 23:58Z); never clicked through",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": null,
   "evidence": "bot check: Amazon served its 'Click the button below to continue shopping' interstitial instead of the listing; not clicked; fields left null",
   "read_at": "2026-12-05T23:58:28Z"
  },
  {
   "slug": "rexing-r4-pro",
   "page_product": "Rexing R4 Pro 2K Front + 1080p*3 4CH Dash Cam, WiFi, GPS, Loop Recording, Parking Mode, G-Sensor (single variant, SKU R4-Pro)",
   "identity": "match",
   "identity_note": "single 'Default Title' variant",
   "price": 204.0,
   "list_price": 319.99,
   "auto_discounts": [
    "'Buy More, Save More – $20 Off': automatic $20.00 cart discount, applied with one unit in the cart ($224.00 line); the store states no threshold or end date on the product or Cyber Monday page"
   ],
   "availability": "in_stock",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page: 'Sale price $224.00 Regular price $319.99 SAVE $95.99', 'ADD TO CART' enabled, schema availability InStock; no shipping or dispatch wording on the product page; clean cookie-less cart: line 224.00, cart-level automatic discount 'Buy More, Save More – $20 Off' -20.00, total 204.00; same result clicking the store's own ADD TO CART in the Chrome (no code attached to the cart).",
   "read_at": "2026-12-05T23:50:25Z"
  },
  {
   "slug": "esun-tpu-lw",
   "page_product": "eSUN TPU-LW catalog page on www.esun3d.com (1.75mm, 0.75KG/Spool; colour BLACK selected), 'Inquiry' button only",
   "identity": "not_a_product_page",
   "identity_note": "https://esun3dstore.com/products/tpu-lw redirects to https://www.esun3d.com/etpu-lw-product: the right filament, but no price and no buy box, the cart button is replaced by 'Inquiry' and all three colour swatches (Black, White, Grey) are flagged out of stock; market picker on US",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unavailable",
   "ship_words": [
    "Delivery and Shipping: To United States Via FedEX/USPS",
    "Estimated Delivery Time: Standard Shipping"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "landed on www.esun3d.com/etpu-lw-product; product block text is 'TPU-LW / Add to Wish List / Color BLACK / Inquiry'; meta product:price:amount=0 (USD); swatches carry the class 'esun-out-of-stock-option'; no Add to Cart, so nothing could be added to a cart. The old Shopify path /products/tpu-lw.js returns 404.",
   "read_at": "2026-12-05T23:57:28Z"
  },
  {
   "slug": "marshall-minor-iv",
   "page_product": "Marshall MINOR IV true wireless earbuds, colour Black (pid 1006653)",
   "identity": "match",
   "identity_note": "page opens on Black, the colour the pid names",
   "price": 79.99,
   "list_price": 159.99,
   "auto_discounts": [
    "Sale markdown to $79.99 from $159.99, shown on the page under 'SPECIAL OFFERS' and in the bag as 'DISCOUNT - $80.00'; no code",
    "Free shipping from $49.99 (bag: SHIPPING FREE)"
   ],
   "availability": "in_stock",
   "ship_words": [
    "FREE DELIVERY",
    "Estimated: 2 Business Days"
   ],
   "ships_by": "2 business days",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page: 'Colour Black $ 79.99 $ 159.99 ADD TO BAG / FREE DELIVERY / Estimated: 2 Business Days'; schema offer price 79.99 USD InStock; bag with one unit and no code: 'DISCOUNTED PRICE: $ 79.99, REGULAR PRICE: $ 159.99, SUBTOTAL $ 159.99, DISCOUNT - $ 80.00, SHIPPING FREE, TOTAL $ 79.99'; removed afterwards (bag empty). Not counted: '10% off your first purchase' for members.",
   "read_at": "2026-12-05T23:45:40Z"
  },
  {
   "slug": "avaccess-8ksw21dp-dm",
   "page_product": "AV Access 8K DisplayPort KVM Switch for Two Computers, Supports Dual Monitors & 144hz/165hz/240hz (SKU 8KSW21DP-DM), no variants",
   "identity": "match",
   "identity_note": "single product, SKU on the page is 8KSW21DP-DM; 'required to use the included 6x DP 1.4a cables'",
   "price": 159.99,
   "list_price": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "*Free Shipping",
    "*3-Day Delivery from Local Warehouse (US/CA)"
   ],
   "ships_by": "3-day delivery",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page: 'SKU: 8KSW21DP-DM', '$159.99 US$', no crossed-out price; schema offer 159.99 USD InStock, 'ADD TO CART' enabled; cart with one unit and no code: line $159.99, Subtotal $159.99, Total $159.99, no discount rows; removed afterwards (cart empty). curl gets a 520 from this store, so the cart was read in the Chrome (it was empty beforehand).",
   "read_at": "2026-12-05T23:47:35Z"
  },
  {
   "slug": "ugreen-nexode-pro-160w-retractable-cable-charger",
   "page_product": "UGREEN Nexode Pro 160W Charger with Retractable USB-C Cable (single variant, SKU 95127)",
   "identity": "match",
   "identity_note": "single 'Default Title' variant",
   "price": 99.99,
   "list_price": 149.99,
   "auto_discounts": [
    "$50.00 off through code UL95127, which the store's own Add to Cart button attaches to the cart by itself (cart shows 'Discount: UL95127 (-$50.00)'); the code is also printed on the page ('Save 33% Code: UL95127')"
   ],
   "availability": "in_stock",
   "ship_words": [
    "Expected to be delivered within 5 days",
    "Worry-Free Shipping | Free Over $79 - Until 16 Dec"
   ],
   "ships_by": "within 5 days (delivery)",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "JUDGEMENT CALL on price: page buy box shows '$149.99 Save 33% Code: UL95127' and the sticky bar '$149.99 (crossed out) $99.98 Save 33%'. A shopper who presses the store's Add to Cart and types nothing gets the code attached automatically: cart line 'Sale price $99.99 Regular price $149.99 Discount -$50.00', estimated total $99.99, so I give 99.99 as paid without entering a code. A bare cart built without the store's button (cookie-less POST /cart/add.js) shows 149.99 with no discount, and the discount is type discount_code, so a reader that excludes page-printed codes would give 149.99. The sticky bar's $99.98 is one cent below the cart's $99.99. Not counted: 'Christmas Sale ... Use code 26XMAS at checkout'. Variant available=true. Cart emptied and the code removed afterwards.",
   "read_at": "2026-12-05T23:49:05Z"
  },
  {
   "slug": "gamakay-tk75-tmr",
   "page_product": "GamaKay TK75 TMR 75% Mechanical Keyboard – 8K Polling Rate, Magnetic Switch; variant ANSI / Black / Magnetic Phoenix Switch V3 (SKU TK75TMR-001-20)",
   "identity": "match",
   "identity_note": "without a variant in the URL the page opens on ISO DE / Black / Magnetic Phoenix Switch V3; ANSI / Black (or White) / Phoenix V3 is selectable and available; all eight variants carry the same price",
   "price": 99.99,
   "list_price": 159.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page (United States, USD): 'Regular price $159.99 Sale price $99.99 –38%', 'ADD TO CART' enabled, '8000mAh battery', 'Hot-swappable design for magnetic and mechanical switches'; only shipping line is the boilerplate 'Shipping calculated at checkout.'; clean cookie-less cart with ANSI / Black / Phoenix V3: line 99.99, total 99.99, no discount. The shared Chrome cart carried a leftover inapplicable code 'GK001' (not on the page), not counted. Not counted: 'Save 8% buying these products together' bundle.",
   "read_at": "2026-12-05T23:51:10Z"
  },
  {
   "slug": "natures-generator-l6000-power-pod",
   "page_product": "Nature's Generator L6000 Expandable Power Station, option 'L6000 + Power Pod' (SKU NGLGNSXPD)",
   "identity": "match",
   "identity_note": "URL opens on the 'L6000 + Power Pod' variant (40861927014435); other options are the L6000 alone and 2x L6000 + Combiner",
   "price": 3899.99,
   "list_price": 4499.98,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page: 'SKU:NGLGNSXPD', 'Regular price $4,499.98 Sale price $3,899.99 Sale', option tile 'L6000 + Power Pod $3,899.99 $4,499.98', 'Add to cart' and 'Buy it now' shown, variant available=true; no shipping, dispatch or pre-order wording on the product page; clean cookie-less cart: line 3,899.99, total 3,899.99, no discount.",
   "read_at": "2026-12-05T23:51:30Z"
  },
  {
   "slug": "blackview-active-10-pro",
   "page_product": "Blackview Active 10 Pro 12+256GB/512GB 10.95\" 5G Rugged Tablet PC; variant 12GB+256GB / Black / EU Plug",
   "identity": "match",
   "identity_note": "US view (/en-us/) opens on 12GB+256GB / Black; every variant is labelled 'EU Plug'; the Chrome first opened the store in GB / GBP, so I switched it to United States / USD with ?country=US",
   "price": 479.99,
   "list_price": 689.99,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Out of stock"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "US view: 'Sale price $479.99 USD Regular price $689.99 USD', 'Christmas Sale Save 30%', 'Out of stock', button 'Sold Out'; all four variants available=false in the US market (12+256 Black and Orange, 12+512 Black and Orange); POST /en-us/cart/add.js for the 12+256 Black returns 422 (sold out), so no cart line could be read. In the GB view the same page showed £432.00 and '12GB+512GB Black: only 5 items left', which is not the US offer.",
   "read_at": "2026-12-05T23:52:39Z"
  },
  {
   "slug": "bougerv-arch2-200w",
   "page_product": "BougeRV Arch 2.0 200W N-Type Fiberglass Flexible Solar Panel, option '1PC' (SKU ISE230N)",
   "identity": "match",
   "identity_note": "URL opens on the 1PC variant (51532413927640); other options are 2, 3, 4, 8 and 10 packs",
   "price": 225.0,
   "list_price": 279.99,
   "auto_discounts": [
    "'GGP10': automatic 10% line discount (-$24.99) applied in the cart to one unit with no code; the product page does not mention it or give an end date"
   ],
   "availability": "in_stock",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page: '🔥Cyber Monday Encore Sale Save $30.00 $249.99 ... Regular price $279.99', 'ADD TO CART' enabled, 'Compact & Lightweight', spec 'Weight 8.8 lbs'; no shipping or dispatch wording on the product page; clean cookie-less cart: price 249.99, automatic discount 'GGP10' -24.99, line and total 225.00; same line result (225.00) clicking the store's own ADD TO CART, which also added an optional $7.69 Seel 'Worry-Free Purchase' line (not part of the item price; both removed afterwards). Not counted: 'Unlock Your Member Price: $237.49' (sign-in), 'Extra 6% OFF your first purchase'.",
   "read_at": "2026-12-05T23:53:10Z"
  },
  {
   "slug": "tenways-cgo600-pro-c",
   "page_product": "TENWAYS CGO600 Pro; Model '8-Speed - Chain', Color Sky Blue, Size M",
   "identity": "match",
   "identity_note": "page opens on 8-Speed - Chain / Sky Blue / M; the only other variant is Pebble Grey / M at the same price; no belt-drive option is offered on this page",
   "price": 1599.0,
   "list_price": 1899.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Ships in 3-5 business days from the United States",
    "Free shipping & 14-day trial & 2-year warranty"
   ],
   "ships_by": "3-5 business days",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page: 'Regular price $1,899 Sale price $1,599', 'Model 8-Speed - Chain', 'Add to cart' enabled, both variants available=true; 'Ships in 3-5 business days from the United States' read as normal handling, not a later ship date; clean cookie-less cart: line 1,599.00, total 1,599.00, no discount. Not counted: $50 off a first e-bike order for subscribers, $150 for medical/military/first responders/teachers, free subscription gifts.",
   "read_at": "2026-12-05T23:53:37Z"
  },
  {
   "slug": "autel-evo-ii-dual-640t-v3-rugged-bundle",
   "page_product": "Autel Robotics EVO II Dual 640T V3 Thermal Drone - Rugged Bundle (single variant, SKU B-M005-DG100+B-E001-DG041)",
   "identity": "match",
   "identity_note": "single 'Default Title' variant; Rugged Bundle is the selected tile among 640T V3 bundles",
   "price": 4199.0,
   "list_price": 4399.0,
   "auto_discounts": [
    "'Q4_MEGASALE_640T_200USD': automatic $200.00 line discount, shown on the page as 'Winter Sale Save $200 SPECIAL PRICE $4,199.00 Discount applied automatically' and in the cart with no code"
   ],
   "availability": "in_stock",
   "ship_words": [
    "U.S. Stock | Free Delivery in 2-5 Days",
    "Fast Delivery: Wed, Dec 09 – Fri, Dec 11",
    "Free Shipping from USA"
   ],
   "ships_by": "Wed, Dec 09 – Fri, Dec 11 (delivery)",
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page: 'Regular price $4,399.00 ... SPECIAL PRICE $4,199.00 Discount applied automatically', 'ADD TO CART' enabled, variant available=true (compare-at is empty; 4,399.00 is the regular price the page shows against the special price); clean cookie-less cart: price 4,399.00, automatic discount 'Q4_MEGASALE_640T_200USD' -200.00, line and total 4,199.00.",
   "read_at": "2026-12-05T23:54:00Z"
  },
  {
   "slug": "hcalory-tb2s-plus",
   "page_product": "Hcalory TB2S+ Diesel Heater Toolbox 2s Plus, 6L Wireless Remote Upgraded; variant Wireless Temperature Sensing / US",
   "identity": "match",
   "identity_note": "page opens on 'Wireless Temperature Sensing / US' (43043859005483); the other types are US Plug, EU Plug and UK Plug, all at the same price and all unavailable",
   "price": 199.99,
   "list_price": 331.99,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Sold out",
    "Out of stock",
    "Notify me when this product is available:"
   ],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": true,
   "evidence": "page (United States, USD): '-40% Sold out', '$331.99 $199.99 SAVE $132.00', 'Out of stock / Notify me when this product is available'; all four variants available=false; POST /cart/add.js returns 422 'is already sold out', so no cart line could be read and the banner 'Cyber Monday Sale EXTRA 6% OFF' could not be tested (not counted).",
   "read_at": "2026-12-05T23:54:37Z"
  },
  {
   "slug": "ecoflow-trail-300-dc",
   "page_product": null,
   "identity": "blocked",
   "identity_note": "https://www.amazon.com/dp/B0FDQGHXP8 returned Amazon's bot-check interstitial on its one load (23:59Z); never clicked through",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": null,
   "evidence": "bot check: Amazon served its 'Click the button below to continue shopping' interstitial instead of the listing; not clicked; fields left null",
   "read_at": "2026-12-05T23:59:34Z"
  },
  {
   "slug": "fiio-dm13-bt",
   "page_product": null,
   "identity": "blocked",
   "identity_note": "https://www.amazon.com/dp/B0DKXDKBG5 returned Amazon's bot-check interstitial on its one load (00:00Z); never clicked through",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": null,
   "evidence": "bot check: Amazon served its 'Click the button below to continue shopping' interstitial instead of the listing; not clicked; fields left null",
   "read_at": "2026-12-06T00:00:40Z"
  },
  {
   "slug": "oupes-mega-1-lite",
   "page_product": null,
   "identity": "blocked",
   "identity_note": "https://www.amazon.com/dp/B0GTQ7BHVL returned Amazon's bot-check interstitial on its one load (00:01Z); never clicked through",
   "price": null,
   "list_price": null,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [],
   "ships_by": null,
   "sold_by_amazon": null,
   "seller": null,
   "others_from": null,
   "usd_us_store": null,
   "evidence": "bot check: Amazon served its 'Click the button below to continue shopping' interstitial instead of the listing; not clicked; fields left null",
   "read_at": "2026-12-06T00:01:47Z"
  }
 ]
}
```
