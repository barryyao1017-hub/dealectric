```json
{"items": [
 {
  "slug": "epson-epiqvision-flex-co-w01",
  "page_product": "EpiqVision® Flex CO-W01 Portable Projector (Model V11HA86020), Epson US store",
  "identity": "match",
  "identity_note": "URL opens the CO-W01 product page itself (epson.com, 'Epson US'); no variant picker, Model V11HA86020.",
  "price": 399.99,
  "list_price": null,
  "cart_total": 399.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Est. Shipping* Free — Offer applies to Ground U.S. delivery except for Alaska and Hawaii. Excludes oversized products.",
   "Same Day Handling Before 1PM PT, M-F*",
   "*Overnight and 2-Day Shipping orders placed and approved before 1PM PT Mon-Fri generally ship on the same day from our warehouse. Overnight and 2-Day Shipping orders placed after 1PM PT will generally ship on the next business day. No orders are shipped on weekends or holidays."
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (title 'EpiqVision® Flex CO-W01 Portable Projector | Products | Epson US'): 'Our Price: $399.99', 'Model: V11HA86020', 'Add to Cart' button enabled next to 'Where to Buy'; no crossed-out price, no backorder / out-of-stock / ship-later line. cart (page's own Add to Cart, then /cart): '1 items in cart / EpiqVision® Flex CO-W01 Portable Projector / SKU: V11HA86020 / $399.99 / Est. Shipping* Free / Est. Sales Tax Calculated in Checkout / Order Total $399.99 / Same Day Handling Before 1PM PT, M-F*'. Removed with Delete: 'Product has been removed from your cart. / Your shopping cart is empty'. Note: in a background tab the page keeps body visibility hidden, so the text was read from the DOM text nodes (display:none parts left out).",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The Epson US page shows 'Our Price: $399.99' with a live Add to Cart, and the cart took one unit at $399.99 with 'Same Day Handling Before 1PM PT, M-F*' and free ground shipping, so it ships now. The script found no ship note on the product page and stopped at unknown; the absence of a note plus a working cart means in stock.",
  "read_at": "2026-12-11T06:49:30Z"
 },
 {
  "slug": "esr-100w-6-in-1-magsafe-cryoboost-station",
  "page_product": "100W 6-in-1 Charging Station with MagSafe + CryoBoost — Device: 6-in-1(100W Prime), Style: US Plug",
  "identity": "match",
  "identity_note": "As given the URL lands on esrtech.jp (Japan store, JPY, '404 Not Found') because the store's geo-IP script reads this Mac as Japan; reopened with ?country_id=US it stays on www.esrtech.com in US / USD. The ?variant=45735448150243 id in the URL no longer exists; the only variant is US Plug, id 69132238913763, which the page opens on.",
  "price": 142.99,
  "list_price": 179.99,
  "cart_total": 142.99,
  "auto_discounts": [
   {"label": "Get 10% OFF Your First Order (newsletter sign-up, page footer)", "amount": "10%", "applies_in_cart": false, "first_order": true}
  ],
  "availability": "in_stock",
  "ship_words": ["Free shipping on all orders over $50", "Free shipping on qualified orders"],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US view, Shopify.country US / USD): 'Sale price $142.99 / Regular price $179.99', 'Style: US Plug', 'Add to cart'; banner 'Free shipping on all orders over $50'; no 'Ships in' / pre-order / sold-out line in the rendered text. '20% Off Any 2 items Code: HLD20' needs a code, not automatic. .js: variant 69132238913763 'US Plug' price 14299, compare_at_price 17999, available true. cart (/cart/add.js then /cart.js, no code): one line '100W 6-in-1 Charging Station with MagSafe + CryoBoost - US Plug' 14299, total_price 14299, total_discount 0, currency USD; cart cleared, item_count 0.",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "The US store page shows Add to cart at $142.99 (was $179.99) with no ship-later note, .js says available, and the cart took one unit at $142.99, so it is in stock now as the script said. Haiku never reached the US store (.js 429 to curl and no tab read) and returned unknown.",
  "read_at": "2026-12-11T06:52:01Z"
 },
 {
  "slug": "esr-cryoboost-3-in-1-omnilock-car-bundle",
  "page_product": "25W CryoBoost 3-in-1 Magnetic Charger (Qi2) and Car Charger (Air Vent) Bundle - US Plug–Black — color: Black, style: US Plug",
  "identity": "match",
  "identity_note": "As given the URL is sent to the esrtech.jp home page (Japan store, JPY) by the store's geo-IP script; reopened with ?country_id=US it stays on www.esrtech.com in US / USD. Single variant 'Black / US Plug', id 48926609342691, selected.",
  "price": 149.13,
  "list_price": 204.98,
  "cart_total": 149.13,
  "auto_discounts": [
   {"label": "Get 10% OFF Your First Order (newsletter sign-up, page footer)", "amount": "10%", "applies_in_cart": false, "first_order": true}
  ],
  "availability": "in_stock",
  "ship_words": ["Free shipping on all orders over $50", "Free shipping on qualified orders"],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US view, Shopify.country US / USD): 'Sale price $149.13 / Regular price $204.98', 'color: Black / style: US Plug', 'Add to cart'; banner 'Free shipping on all orders over $50'; no 'Ships in' / pre-order / sold-out line in the rendered text. '20% Off Any 2 items Code: HLD20' needs a code, not automatic. .js: variant 48926609342691 'Black / US Plug' price 14913, compare_at_price 20498, available true. cart (/cart/add.js then /cart.js, no code): one bundle line 14913, total_price 14913, total_discount 0, currency USD; cart cleared, item_count 0.",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "In the US view the page shows Add to cart at $149.13 (was $204.98) with only the generic free-shipping lines, .js says available, and the cart took the bundle at $149.13, so status is now as the script said. Haiku read the right price but on an /en-jp/ view, did not switch to the US view (?country_id=US works) and so left status unknown without carting.",
  "read_at": "2026-12-11T06:53:12Z"
 },
 {
  "slug": "esr-cyclone-25w-magnetic-charging-pad-with-cryoboost",
  "page_product": "Cyclone 25W Magnetic Charging Pad with CryoBoost — Color: Silver, Device: 25W CryoBoost Mini Charger, Style: 1 Set",
  "identity": "match",
  "identity_note": "As given the URL is sent to esrtech.jp (Japan store, ¥6,199) by the store's geo-IP script; reopened with ?country_id=US it stays on www.esrtech.com in US / USD and opens on Silver (variant 69132271681763). Colour picker: Silver / Black / Burgundy.",
  "price": 43.99,
  "list_price": 49.99,
  "cart_total": 43.99,
  "auto_discounts": [
   {"label": "Get 10% OFF Your First Order (newsletter sign-up, page footer)", "amount": "10%", "applies_in_cart": false, "first_order": true}
  ],
  "availability": "in_stock",
  "ship_words": ["Free shipping on all orders over $50", "Free shipping on qualified orders"],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US view, Shopify.country US / USD): 'Color: Silver', 'Sale price $43.99 / Regular price $49.99', 'Add to cart'; 'Free shipping on qualified orders'; no 'Ships in' / pre-order / sold-out text anywhere in the page text or source for this item. '20% Off Any 2 items Code: HLD20' needs a code. .js: variant 69132271681763 'Silver' price 4399, compare_at_price 4999, available true. cart (/cart/add.js then /cart.js, no code): line 'Cyclone 25W Magnetic Charging Pad with CryoBoost - Silver' 4399, total_price 4399, total_discount 0, currency USD; cart cleared, item_count 0.",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "The US store shows the Silver pad at $43.99 (was $49.99) with Add to cart and no delay note, .js says available, and the cart took one at $43.99: status now, as the script said. Haiku followed the geo redirect to esrtech.jp (the ¥6,199 Japan listing), never got a US read and returned unknown.",
  "read_at": "2026-12-11T06:55:50Z"
 },
 {
  "slug": "esr-cyclone-25w-qi2-charging-pad-cryoboost",
  "page_product": "Cyclone 25W Magnetic Charging Pad with CryoBoost — Color: Black, Device: 25W CryoBoost Mini Charger, Style: 1 Set (read with Black selected)",
  "identity": "match",
  "identity_note": "The old Black handle (.js 404) redirects to the merged listing /products/silver-cyclone-wireless-25w-qi2-charging-pad-stand-cryoboost, where colours are variants. As given the URL is sent to esrtech.jp (Japan store, JPY); with ?country_id=US it stays on the US store. The ?variant=49563403288803 id no longer exists, so the page opens on Silver; Black is selectable in the colour picker (variant 69132271714531), and I read and carted Black.",
  "price": 43.99,
  "list_price": 49.99,
  "cart_total": 43.99,
  "auto_discounts": [
   {"label": "Get 10% OFF Your First Order (newsletter sign-up, page footer)", "amount": "10%", "applies_in_cart": false, "first_order": true}
  ],
  "availability": "in_stock",
  "ship_words": ["Free shipping on all orders over $50", "Free shipping on qualified orders"],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US view, ?variant=69132271714531, Shopify.country US / USD): 'Color: Black', 'Sale price $43.99 / Regular price $49.99', 'Add to cart'; 'Free shipping on qualified orders'; no 'Ships in 7-14 business days' line (or any 'business days' / pre-order / sold-out text) in the rendered text or the page source with Black selected. '20% Off Any 2 items Code: HLD20' needs a code. .js (merged listing): variant 69132271714531 'Black' price 4399, compare_at_price 4999, available true (Silver the same; Burgundy 4999 / 5699). cart (/cart/add.js then /cart.js, no code): line 'Cyclone 25W Magnetic Charging Pad with CryoBoost - Black' 4399, total_price 4399, total_discount 0, currency USD; cart cleared, item_count 0.",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "On the US store the Black pad shows Add to cart at $43.99 (was $49.99), the earlier ship-later line under the colour picker is gone from both the rendered page and the source, .js says available, and the cart took one at $43.99: status now, as the script said. Haiku could not read the store (.js 429 to curl, no tab read) and returned unknown.",
  "read_at": "2026-12-11T06:56:19Z"
 }
]}
```
