```json
{"items": [
 {
  "slug": "level1techs-1-4-displayport-kvm-dual-monitor-two-computer",
  "page_product": "1.4 Display Port KVM Switch - Dual Monitor - Two Computer (USB Interface picker: 5 Gigabit (USB 3.2 Gen 1) / 10 Gigabit (USB 3.2 Gen 2); opens with none selected)",
  "identity": "match",
  "identity_note": "Page opens on 'Select USB Interface' with no option chosen and 'from $520.00'. The $520 item is the 5 Gigabit (USB 3.2 Gen 1) option, which is selectable; the 10 Gigabit option ($600) is marked '(Sold Out)'.",
  "price": 520.00,
  "list_price": null,
  "cart_total": 520.00,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: after selecting '5 Gigabit (USB 3.2 Gen 1)' the buy box shows '$520.00' and 'Add To Cart'; no crossed-out figure; '10 Gigabit (USB 3.2 Gen 2) (Sold Out)' is the other option only. Store stock call for the item: SQ2716697 (5 Gigabit) qtyInStock 51, SQ5628134 (10 Gigabit) qtyInStock 0. cart: Add To Cart opens a 'Power Adapter Choice' form (chose 'US - North America'), then the cart page shows '1.4 Display Port KVM Switch - Dual Monitor - Two Computer / USB Interface: 5 Gigabit (USB 3.2 Gen 1) / $520.00 / Subtotal $520.00'; removed, cart back to 'You have nothing in your shopping cart.' Banner 'Save 15% on all L1 Techs merchandise ... Excludes all hardware and cables' does not cover this item and nothing came off in the cart. No shipping or pre-order wording on the page. US store, USD (international orders suspended).",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "The 5 Gigabit option is orderable: the page shows Add To Cart at $520.00 and the cart took one unit at $520.00 (store stock call says 51 left); only the 10 Gigabit option is sold out. Haiku's cart stayed empty because Add To Cart first opens a 'Power Adapter Choice' form that must be answered, so it could not confirm stock and gave unknown.",
  "read_at": "2026-12-11T07:01:15Z"
 },
 {
  "slug": "litime-12v-100ah-tm-with-bluetooth",
  "page_product": "LiTime 12 Volt 100Ah TM Lithium Marine Trolling Motor Battery with Bluetooth, 1 PACK selected",
  "identity": "match",
  "identity_note": "URL opens on the 1 PACK variant (45378342387932); other choices are 2 PACK, 3 PACK and charger/kit bundles.",
  "price": 355.99,
  "list_price": null,
  "cart_total": 302.60,
  "auto_discounts": [
   {"label": "Christmas Power Sale – 15%OFF", "amount": 53.39, "applies_in_cart": true, "first_order": false}
  ],
  "availability": "in_stock",
  "ship_words": ["FREE delivery Sun, Dec 13 - Wed, Dec 16", "Free & Fast Shipping from Local Warehouses", "US: Fast & Free Shipping | 2nd Day Delivery Available"],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: '1 PACK $355.99 Save $53.39', buy box '$355.99 Save $53.39', 'Christmas Power Sale – 15%OFF', 'Add to cart to see your final price with savings applied automatically.', 'FREE delivery Sun, Dec 13 - Wed, Dec 16', 'Add to Cart'; no crossed-out figure on the 1 PACK (the .js compare_at 37999 is not rendered). .js: 45378342387932 '1 PACK' price 35599, available true. cart.js (no code): original 35599, line discount 5339 'Christmas Power Sale – 15%OFF', total 30260; cart cleared. Shopify country US, currency USD.",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The page shows the 1 PACK at $355.99 with Add to Cart and 'FREE delivery Sun, Dec 13 - Wed, Dec 16', .js says available, and the cart took one unit (total $302.60 after the automatic 15%). The script never saw the page: its read was a browser network error (DNS_PROBE_FINISHED_NO_INTERNET), not anything the store said.",
  "read_at": "2026-12-11T07:02:00Z"
 },
 {
  "slug": "litime-48v-100ah-bluetooth-golf-cart-battery-2c-plus-litime-58",
  "page_product": "LiTime 48V(51.2V) 100Ah Bluetooth Golf Cart & Lawn Mower Lithium Battery, '1 Pack 51.2V 100Ah COM' selected; the 58.4V 18A charger is a separate product offered under 'Frequently bought together' as '48V 18A Waterproof Charger'",
  "identity": "match",
  "identity_note": "Page opens on the battery alone ('1 Pack 51.2V 100Ah COM', 46901314420956). There is no battery + charger variant: the other variant is the 'Smart Display Kit' (battery + 18A charger + RS485 display, $1,296.47). The charger is its own page (/products/48v-18a-lifepo4-battery-charger, 47240771567836) and a tick-box add-on here, so the item is priced as battery + charger, two cart lines.",
  "price": 1267.98,
  "list_price": null,
  "cart_total": 1179.13,
  "auto_discounts": [
   {"label": "Christmas Power Sale – 8%OFF", "amount": 13.59, "applies_in_cart": true, "first_order": false},
   {"label": "Christmas Power Sale — 6% OFF with $799 Purchase", "amount": 75.26, "applies_in_cart": true, "first_order": false}
  ],
  "availability": "in_stock",
  "ship_words": ["Order today, ships in 1 business day.", "FREE delivery Sun, Dec 13 - Wed, Dec 16", "Hurry—Only 35 Left in Stock!", "Hurry—Only 177 Left in Stock!"],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (battery): buy box '$1,097.99' / '$1,599.99' / '31 % OFF', '1 Pack 51.2V 100Ah COM $1,097.99 $1,599.99 Hurry—Only 35 Left in Stock!', 'FREE delivery Sun, Dec 13 - Wed, Dec 16', 'Order today, ships in 1 business day.', 'Add to Cart'; read twice, same figures. .js (battery): 46901314420956 price 109799, compare 159999, available true. page (charger): '$169.99 Save $13.59', 'Christmas Power Sale – 8%OFF', 'Hurry—Only 177 Left in Stock!', 'Add to Cart'; .js 47240771567836 price 16999, available true; same '48V 18A Waterproof Charger $169.99 Save $13.59' in the battery page's Frequently bought together. price = 1097.99 + 169.99, the two buy-box prices. list_price null: '$1,599.99' is crossed out for the battery alone, the charger shows no crossed-out figure, so the page shows none for the pair. cart.js (battery + charger, no code): original 126798; charger line 'Christmas Power Sale – 8%OFF' 1359; cart-level 'Christmas Power Sale — 6% OFF with $799 Purchase' 7526 (6587 battery + 939 charger); total 117913; cart cleared. Shopify country US, currency USD.",
  "winner": "neither",
  "wrong": {"haiku": ["price"], "script": ["price"]},
  "why": "Today the battery buy box shows $1,097.99 (crossed-out $1,599.99, '31 % OFF') and the charger page $169.99, so the pair is $1,267.98 on the pages and $1,179.13 in the cart. Haiku added the two buy-box prices the right way but with a battery price of $1,219.99 ('23 % OFF') that the store does not show now; the script's $1,435.73 matches no figure on either page or in the cart, and its 'Only 3 left in stock' is not there either (the page says 35 left).",
  "read_at": "2026-12-11T07:03:20Z"
 },
 {
  "slug": "lofree-flow-2-68",
  "page_product": "Lofree Flow 2 68 Low-profile Mechanical Keyboard, 'Space Gray | Pulse Switches' selected",
  "identity": "match",
  "identity_note": "Page opens on Space Gray | Pulse Switches (47208105476315). Silver | Surfer Switches is also $139.00; Silver | Void Switches is $149.00. All three available.",
  "price": 139.00,
  "list_price": null,
  "cart_total": 118.15,
  "auto_discounts": [
   {"label": "15% Off Keyboards - December Holiday Sale", "amount": 20.85, "applies_in_cart": true, "first_order": false}
  ],
  "availability": "in_stock",
  "ship_words": ["Ready for dispatch in 2~5 days"],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: 'Flow 2 68 / Sale price $139.00', no crossed-out figure, 'Add to cart' enabled, banner 'December Holiday Sale · 15% off keyboards · 20% off accessories'; no sold-out or pre-order wording. .js: 47208105476315 'Space Gray | Pulse Switches' 13900, compare null, available true; Surfer 13900 available; Void 14900 available. cart.js (no code): original 13900, line discount 2085 '15% Off Keyboards - December Holiday Sale', total 11815; cart cleared. 'Ready for dispatch in 2~5 days' is the store-wide Shipping Information accordion (normal handling time). Shopify country US, currency USD.",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The page shows Add to cart at $139.00 with the Pulse variant selected, .js lists all three variants available, and the cart took one unit ($118.15 after the automatic 15%). The script saw the Add to cart button but had no variant list or cart read, so it left stock unknown.",
  "read_at": "2026-12-11T07:04:12Z"
 },
 {
  "slug": "lofree-flow-2-84",
  "page_product": "Lofree Flow 2 84 Low-profile Mechanical Keyboard, 'Space Gray | Pulse Switches' / ANSI selected",
  "identity": "match",
  "identity_note": "Page opens on Space Gray | Pulse Switches / ANSI (47210573005019). Silver | Surfer / ANSI is also $159.00; Silver | Void / ANSI is $169.00; the two DE (QWERTZ) variants ($165.00) are unavailable and not offered in the US picker.",
  "price": 159.00,
  "list_price": null,
  "cart_total": 135.15,
  "auto_discounts": [
   {"label": "15% Off Keyboards - December Holiday Sale", "amount": 23.85, "applies_in_cart": true, "first_order": false}
  ],
  "availability": "in_stock",
  "ship_words": ["Ready for dispatch in 2~5 days"],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: 'Flow 2 84 / Sale price $159.00', no crossed-out figure, Layout 'ANSI', 'Add to cart' enabled, banner 'December Holiday Sale · 15% off keyboards · 20% off accessories'; no sold-out or pre-order wording. .js: 47210573005019 'Space Gray | Pulse Switches / ANSI' 15900, compare null, available true; Surfer ANSI 15900 available; Void ANSI 16900 available; DE (QWERTZ) variants available false. cart.js (no code): original 15900, discount 2385 '15% Off Keyboards - December Holiday Sale', total 13515; cart cleared. 'Ready for dispatch in 2~5 days' is the store-wide Shipping Information accordion (normal handling time). Shopify country US, currency USD.",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The page shows Add to cart at $159.00, .js has the ANSI variants available, and the cart took one unit ($135.15 after the automatic 15%). The script never read the store: its page excerpt was a browser error (ERR_INTERNET_DISCONNECTED).",
  "read_at": "2026-12-11T07:04:50Z"
 }
]}
```
