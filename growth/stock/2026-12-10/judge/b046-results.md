```json
{"items": [
 {
  "slug": "nature-s-generator-mygrid-10k-gen-2",
  "page_product": "MyGrid 10K Gen 2 Whole Home Generator (SKU NGMGTN), option \"MyGrid 10K Gen 2\" selected",
  "identity": "match",
  "identity_note": "Page opens on the \"MyGrid 10K Gen 2\" option (variant 40697264930851); the other option is \"MyGrid 10K Gen 2 + Solar Battery\" at $9,279.99.",
  "price": 6299.99,
  "list_price": 6999.99,
  "cart_total": 6299.99,
  "auto_discounts": [],
  "availability": "ships_later",
  "ship_words": [
   "Shipping Notice: Due to high demand, orders are expected to ship around mid February 2027. Order now to reserve yours!",
   "Freight Delivery Notice: Curbside delivery only, subject to safe truck access."
  ],
  "ships_text": "mid-February",
  "ships_date": "2027-02-15",
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"Regular price $6,999.99 Sale price $6,299.99\", visible \"Add to cart\" (enabled), \"Shipping Notice: Due to high demand, orders are expected to ship around mid February 2027. Order now to reserve yours!\" (no \"pre-order\" wording; the \"Sold out\" badge is display:none and \"Variant sold out or unavailable\" is visually-hidden template text); .js: \"MyGrid 10K Gen 2\" price 629999, compare_at_price 699999, available true; Shopify.currency USD, country US; cart.js after one unit, no code: total_price 629999, total_discount 0, no discount lines, no added lines; cart cleared (item_count 0).",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status", "ships"]},
  "why": "The page loads and shows an enabled Add to cart with \"Shipping Notice: ... orders are expected to ship around mid February 2027. Order now to reserve yours!\", and the cart takes one unit at $6,299.99, so it is orderable now and ships mid-February as Haiku said. The script never read the store (DNS_PROBE_FINISHED_NO_INTERNET on its side).",
  "read_at": "2026-12-11T07:03:21Z"
 },
 {
  "slug": "noco-genius10",
  "page_product": "NOCO GENIUS10 6V/12V 10A Smart Battery Charger",
  "identity": "match",
  "identity_note": "Single-item page, no variant picker.",
  "price": 99.95,
  "list_price": null,
  "cart_total": 99.95,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Order by 12/12 for on-time holiday delivery.",
   "Place your order by December 12th to receive it before December 25th."
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"GENIUS10 $99.95 ADD TO CART\" (button enabled, in the GENIUS10 buy box), banner \"Order by 12/12 for on-time holiday delivery.\", footer \"US / EN\"; the only \"OUT OF STOCK\" on the page is the disabled button under \"GENIUSPRO25 25A Pro Battery Charger $599.95\" in \"You may also like:\"; not Shopify (no .js); cart after one click: \"Item Added GENIUS10 10A Battery Charger VIEW CART (1)\", cart page \"GENIUS10 $99.95 1 $99.95 / Items $99.95 / Shipping - / Tax - / Total: $99.95\", \"Place your order by December 12th to receive it before December 25th.\"; removed, \"Your cart is empty.\"",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The GENIUS10 buy box shows $99.95 with an enabled ADD TO CART, and the cart took one unit at $99.95, so it is in stock. The script's \"OUT OF STOCK button\" is the GENIUSPRO25 card in the \"You may also like\" row at the bottom of the same page, not this item's.",
  "read_at": "2026-12-11T07:04:45Z"
 },
 {
  "slug": "nothing-ear-3a",
  "page_product": "Nothing Ear (3a), Pink selected",
  "identity": "match",
  "identity_note": "URL lands on ?Colour=Pink; Pink, White, Black and Yellow are all selectable and each shows $69 (crossed-out $99) with ADD TO BAG.",
  "price": 69.00,
  "list_price": 99.00,
  "cart_total": 69.00,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "PICK UP AS SOON AS TODAY",
   "FREE SHIPPING ON ORDERS OVER $50"
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: buy button \"$69 $99 ADD TO BAG\" (enabled; $99 is inside a strikethrough <s>), \"PICK UP AS SOON AS TODAY\", footer \"STORE: UNITED STATES\" (a \"It looks like you're in Japan\" prompt was left on STAY ON UNITED STATES); headless store, /products/ear-3a.js returns 404; cart page after one click: \"CART (1) EAR (3A) PINK $69 $99\", total \"$99 $69\" with $99 crossed out, no discount label; removed, \"Your cart is empty\".",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The page shows an enabled ADD TO BAG with \"PICK UP AS SOON AS TODAY\" and the cart took one Pink unit, so it ships now as Haiku said; the script never loaded the page (DNS_PROBE_FINISHED_NO_INTERNET). Not a disagreeing field, but the price I read is $69 with $99 crossed out (page and cart, all four colours), not the $99 Haiku and the record carry.",
  "read_at": "2026-12-11T07:08:12Z"
 },
 {
  "slug": "nuphy-air100-v3",
  "page_product": "NuPhy Air100 V3 Wireless Mechanical Keyboard, Nova White / Blush nano / ANSI - US English selected",
  "identity": "match",
  "identity_note": "Page opens on Nova White / Blush nano / ANSI - US English; 18 variants, all available; ANSI variants $149.95, JIS/ISO layouts $159.95.",
  "price": 149.95,
  "list_price": null,
  "cart_total": 127.46,
  "auto_discounts": [
   {"label": "Holiday Sale 2026 - Auto Discount 15% OFF", "amount": 22.49, "applies_in_cart": true, "first_order": false},
   {"label": "Free Gift (Holiday Gift, Digital Canvas White, added to the cart by the store at $0.00)", "amount": 15.00, "applies_in_cart": true, "first_order": false}
  ],
  "availability": "in_stock",
  "ship_words": ["Shipping calculated at checkout."],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"$149.95 USD\", \"SAVE $22 / Holiday Sale / Discount automatically applied.\", no crossed-out price on the keyboard, enabled \"ADD TO CART\", \"Shipping calculated at checkout.\"; nuphy.com is a headless front (its own /products/...js is 404), pay.nuphy.com/products/nuphy-air-100-v3.js: \"Nova White / Blush nano / ANSI - US English\" price 14995, compare_at_price null, available true, no unavailable variants; cart drawer after one click: \"Nova White / Blush nano / ANSI - US English / Holiday Sale 2026 - Auto Discount 15% OFF (-$22.49) / $127.46\", plus a store-added \"Holiday Gift Digital Canvas White / Free Gift (-$15.00) / $0.00\", \"Total USD $127.46\"; removed, \"My Cart · 0 items / Your cart is empty\".",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The rendered page shows $149.95 with an enabled ADD TO CART, every variant is available in the pay.nuphy.com .js, and the cart took one unit, so it is in stock as Haiku said. The script got an empty excerpt because nuphy.com is a client-rendered headless storefront, so it had no text to read.",
  "read_at": "2026-12-11T07:10:31Z"
 },
 {
  "slug": "nuphy-air65-v3",
  "page_product": "NuPhy Air65 V3 Wireless Mechanical Keyboard, Nova White / Blush nano / ANSI - US English selected",
  "identity": "match",
  "identity_note": "Page opens on Nova White / Blush nano / ANSI - US English; 18 variants (Nova White and Nebula Dark), all available; ANSI variants $129.95, JIS/ISO layouts $139.95.",
  "price": 129.95,
  "list_price": null,
  "cart_total": 103.96,
  "auto_discounts": [
   {"label": "Holiday Sale 2026 - Auto Discount 20% OFF", "amount": 25.99, "applies_in_cart": true, "first_order": false},
   {"label": "Free Gift (Free NuFolio for Air65 V3, Random Color, added to the cart by the store at $0.00)", "amount": 29.95, "applies_in_cart": true, "first_order": false}
  ],
  "availability": "in_stock",
  "ship_words": ["Shipping calculated at checkout."],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"$129.95 USD\", \"SAVE $25 / Holiday Sale / Discount automatically applied.\", no crossed-out price on the keyboard, enabled \"ADD TO CART\", \"Shipping calculated at checkout.\"; pay.nuphy.com/products/nuphy-air65-v3.js: \"Nova White / Blush nano / ANSI - US English\" price 12995, compare_at_price null, available true, no unavailable variants; cart drawer after one click: \"NuPhy Air65 V3 / Nova White / Blush nano / ANSI - US English / Holiday Sale 2026 - Auto Discount 20% OFF (-$25.99) / $103.96 $129.95\", plus a store-added \"Free NuFolio for Air65 V3 / Air65 V3 NuFolio (Random Color) / Free Gift (-$29.95) / $0.00\", \"Total USD $103.96\"; removed, \"My Cart · 0 items / Your cart is empty\".",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The rendered page shows $129.95 with an enabled ADD TO CART, every variant is available in the pay.nuphy.com .js, and the cart took one unit, so it is in stock as Haiku said. The script had no page content because nuphy.com is a client-rendered headless storefront. (Haiku's note that the cart names no discount is out of date: the line reads \"Holiday Sale 2026 - Auto Discount 20% OFF (-$25.99)\", which explains the $25.99.)",
  "read_at": "2026-12-11T07:14:11Z"
 }
]}
```
