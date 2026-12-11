```json
{"items": [
 {
  "slug": "oscal-powermax-6000-pm400-se-solar-kit",
  "page_product": "OSCAL Solar Generator Kit 6000W (PowerMax 6000 + PM400 SE 400W Solar Panel), option \"PowerMax 6000 + PM400 SE Solar Panel 400W\" selected (variant 68036591714524, US Standard)",
  "identity": "match",
  "identity_note": "The page opens on the named variant, US Standard / PowerMax 6000 + PM400 SE Solar Panel 400W (one panel). A fresh tab landed on /en-jp/ in JPY (¥324,700); reopened with ?country=US, which gave United States (USD $).",
  "price": 1969.98,
  "list_price": 2699.98,
  "cart_total": null,
  "auto_discounts": [],
  "availability": "sold_out",
  "ship_words": [
   "Pre-sale Notice: Estimated shipping date for the power station: December 14th",
   "Bundle shipping: If you purchased a bundle, we will ship the solar panels first; the power station will be shipped later.",
   "Delivered in 3 to 10 days"
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US view, United States (USD $)): 'Sold out' badge, 'Sale price $1,969.98', 'Regular price $2,699.98', every option 'Variant sold out or unavailable', button 'Sold Out' (disabled); .js: 68036591714524 'US Standard / PowerMax 6000 + PM400 SE Solar Panel 400W' price 196998 compare_at 269998 available false (all 8 variants false); not carted (sold out). First load: /en-jp/, 'Japan (JPY ¥)', 'Sale price ¥324,700', 'Regular price ¥445,000'.",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["price"]},
  "why": "The US view of the page and the .js both give $1,969.98 (compare-at $2,699.98) for this sold-out variant, as Haiku read. The script's 324800.0 is the yen figure from the /en-jp/ view the store opens first from this machine (¥324,700 today), not a US dollar price.",
  "read_at": "2026-12-11T07:03:00Z"
 },
 {
  "slug": "ostand-q3-air-iphone-17-pro-max",
  "page_product": "TORRAS Ostand Q3 Air for iPhone 17 Pro Max, Device iPhone 17 Pro Max / Style Basic / Color Forest Green selected (variant 43938998222890)",
  "identity": "match",
  "identity_note": "The page opens on Forest Green, the variant the URL names; Shadow Black, Glacier Sprint, Deep Blue and Energy Orange are the other colours, all $65.99 and available. From this machine torraslife.com sends the visitor to torras.co.jp (Japan store); read on the US store by blocking the store's browsing_context_suggestions.json lookup, after which the tab stayed on torraslife.com in United States / USD.",
  "price": 65.99,
  "list_price": null,
  "cart_total": 39.60,
  "auto_discounts": [
   {"label": "40%off", "amount": 26.39, "applies_in_cart": true, "first_order": false}
  ],
  "availability": "in_stock",
  "ship_words": [
   "Free Shipping Over $29.99",
   "Shipping available to 100+ countries"
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (torraslife.com, 'United States / EN', Shopify country US / USD): 'Ostand Q3 Air for iPhone 17 Pro Max', 'Regular price $65.99', 'Color: Forest Green', a '40% OFF' badge, 'Add to Cart' enabled, no pre-order or ship-later line; .js: 43938998222890 'Forest Green' price 6599 compare_at null available true; cart (/cart/add.js then /cart.js, no code): original 6599, total 3960, line discount 2639 titled '40%off', discount_codes empty; cart cleared (0 items).",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "The US store sells this case today: Add to Cart is live, .js says available true and the cart took one unit, so it ships now as the script said. Haiku was sent to the Japan store (torras.co.jp) by the store's region redirect and never reached the US product page, so its 'unknown' is a blocked read, not what the store shows.",
  "read_at": "2026-12-11T07:05:00Z"
 },
 {
  "slug": "ostand-q3-air-pro-iphone-17-pro-max",
  "page_product": "TORRAS Ostand Q3 Air Pro for iPhone 18/17 series (\"Fits iPhone 18 Pro/Pro Max & 17 Pro/Pro Max\"); the page opens on Device iPhone 18 Pro Max / color Polar Slate",
  "identity": "match",
  "identity_note": "The URL redirects to /products/ostand-q3-air-pro-iphone-cases, a merged listing with a Device picker; it opens on iPhone 18 Pro Max / Polar Slate. iPhone 17 Pro Max is one of the Device choices (Polar Slate, Alpine Marble and Obsidian Core available; Gravel Dust unavailable). The old variant id 44337569431594 no longer exists (cart answers 422 'Cannot find variant'; the old handle's .js is 404); read and carted iPhone 17 Pro Max / Obsidian Core, variant 68401945411886. Same Japan redirect as the other TORRAS item, read on the US store the same way.",
  "price": 79.99,
  "list_price": null,
  "cart_total": 79.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Free Shipping Over $29.99",
   "Shipping available to 100+ countries"
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (torraslife.com, 'United States / EN', Shopify country US / USD), with Device iPhone 17 Pro Max / color Obsidian Core selected: 'Ostand Q3 Air Pro for iPhone 18/17 series', 'Regular price $79.99', 'Add to Cart' enabled, no pre-order or ship-later line; .js (ostand-q3-air-pro-iphone-cases): 68401945411886 'iPhone 17 Pro Max / Obsidian Core' price 7999 compare_at null available true (17 Pro Max Polar Slate and Alpine Marble also true, Gravel Dust false); cart (no code): original 7999, total 7999, no discount lines; cart cleared (0 items).",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "The US store sells the Q3 Air Pro for iPhone 17 Pro Max today at $79.99: Add to Cart is live, .js says available true and the cart took one unit at full price, so the script's 'now' is right. Haiku landed on the Japan store through the region redirect and could not read the US page; note the listing has moved to a new handle and the record's variant id is gone.",
  "read_at": "2026-12-11T07:07:00Z"
 },
 {
  "slug": "oukitel-wp100-titan",
  "page_product": "OUKITEL WP100Titan 5G Rugged Phone 6.8-inch 120Hz 33000mAh Camping Light Big Mobile Projection Function, Black / 16GB+512GB / US selected (variant 50379086594342)",
  "identity": "match",
  "identity_note": "The page opens on Black / 16GB+512GB / US, the named 16 GB + 512 GB item with the US charger. A fresh tab opened in the store's Japan market (Shopify country JP) though still priced in USD, at a different price ($679.99); reopened with ?country=US for the United States market.",
  "price": 599.99,
  "list_price": 980.00,
  "cart_total": 599.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Shipping Notice WP100 Titan (16GB + 512GB): US Charger for US Market Only",
   "Fast Shipping"
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US market, ?country=US, Shopify country US / USD): 'Regular price $980.00 USD', 'Sale price $599.99 USD', '39 % OFF', 'Add to cart' shown, selector line 'Black / 16GB+512GB / US' with no 'Sold out' tag (the EU, UK and all 12GB lines are '- Sold out'); .js in the US market: 50379086594342 'Black / 16GB+512GB / US' price 59999 compare_at 98000 available true; cart (no code): original 59999, total 59999, no discount lines; cart cleared (0 items). First load (Shopify country JP, USD): 'Sale price $679.99 USD', '31 % OFF', .js 67999.",
  "winner": "script",
  "wrong": {"haiku": ["price"], "script": []},
  "why": "In the United States market the page, the .js and the no-code cart all give $599.99 (compare-at $980.00), as the script read. Haiku's $679.99 is real but belongs to the Japan market: a fresh tab from this machine opens the store with country JP, still in USD, so nothing on the page looks foreign and the higher price reads like the US one.",
  "read_at": "2026-12-11T07:08:00Z"
 },
 {
  "slug": "pecron-f5000lfp",
  "page_product": "PECRON F5000LFP Portable Power Station 7200W 5120Wh 120V/240V Pre-Order | Ships Early Jan, option \"F5000LFP | Ships Early Jan\" selected (variant 46039615865020, station only)",
  "identity": "match",
  "identity_note": "The page opens on the station-only option 'F5000LFP | Ships Early Jan'; the other 15 options are kits with PV500 / PV300 panels or FP5000-48V batteries.",
  "price": 2399.00,
  "list_price": 2999.00,
  "cart_total": null,
  "auto_discounts": [],
  "availability": "sold_out",
  "ship_words": [
   "PECRON F5000LFP Portable Power Station 7200W 5120Wh 120V/240V Pre-Order | Ships Early Jan",
   "Ships Early Jan",
   "Free Dolly / 30A AC cable during the PRE-ORDER.",
   "Shipping Notice: Orders placed from Nov. onward are expected to ship in early Jan. 2027. We're prioritizing existing orders and expect to resume F5000LFP sales in late Dec.",
   "Fast & Free Shipping"
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (Shopify country US / USD): 'Sold out' badge on the product, '$2,999.00' crossed out beside '$2,399.00', 'Save 20%', option 'F5000LFP | Ships Early Jan $2,399.00 $2,999.00', buy button reads 'OUT OF STOCK' and is disabled, with 'NOTIFY ME WHEN AVAILABLE' under it; 'Shipping Notice: Orders placed from Nov. onward are expected to ship in early Jan. 2027. We're prioritizing existing orders and expect to resume F5000LFP sales in late Dec.'; .js: 46039615865020 'F5000LFP | Ships Early Jan' price 239900 compare_at 299900 available false (all 16 variants false); not carted (sold out).",
  "winner": "both",
  "wrong": {"haiku": ["status", "ships"], "script": ["price"]},
  "why": "Status and ships: the title still says 'Pre-Order | Ships Early Jan', but nothing can be ordered today (disabled 'OUT OF STOCK' button, 'Sold out' badge, .js available false, and the notice says sales resume in late Dec), so it is sold out with no ship date for a new order, as the script had it; Haiku took the leftover pre-order wording as a live pre-order, and its early-January date applies only to orders already placed. Price: the station-only option is $2,399.00 (crossed-out $2,999.00) on the page and in .js, as Haiku read; the script's $2,898.00 is the 'F5000LFP+ PV500' kit option.",
  "read_at": "2026-12-11T07:08:50Z"
 }
]}
```
