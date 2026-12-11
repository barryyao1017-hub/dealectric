```json
{"items": [
 {
  "slug": "ikea-ladda-2450-mah-aa-hr06-4-pack",
  "page_product": "LADDA Rechargeable battery, HR06 AA 1.2V, 2450mAh, 4 pack (article 505.046.92)",
  "identity": "match",
  "identity_note": "No variant picker; the page sells the 2450 mAh AA 4-pack only. The STENKOL charger ($8.99) under \"Complete with\" is a separate add-on with its own Add to bag.",
  "price": 11.99,
  "list_price": null,
  "cart_total": 11.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Check delivery and in-stock availability",
   "Spend $23.01 more to enable delivery and other pick-up options.",
   "Shipping and tax calculated at next step"
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"LADDA Rechargeable battery, HR06 AA 1.2V, 2450mAh\", \"$11.99/4 pack\", main \"Add to bag\" enabled, no crossed-out price; add-to-bag panel: \"Added to shopping bag ... LADDA Rechargeable battery, HR06 AA 1.2V, 4 pack/pack, 2450mAh $11.99 Quantity: 1\", \"Spend $23.01 more to enable delivery and other pick-up options.\"; bag: \"505.046.92 LADDA ... $11.99\", \"Products $11.99\", \"Total excluding tax $11.99\", no discount line; removed after (\"Your shopping bag is empty\"). No ZIP entered, so the per-store stock check was not opened.",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The page shows $11.99/4 pack with a working Add to bag, and the bag took one unit at $11.99, so it is orderable now as Haiku said. The script never read the page (ERR_NETWORK_CHANGED) and so returned unknown.",
  "read_at": "2026-12-11T06:50:52Z"
 },
 {
  "slug": "ikea-stenkol-charger-plus-4-ladda-aa-1-900-mah",
  "page_product": "STENKOL / LADDA Battery charger and 4 batteries (article 894.196.31): 1 x STENKOL battery charger + 1 x LADDA rechargeable battery 1900mAh (4-pack, 005.098.14)",
  "identity": "match",
  "identity_note": "No variant picker. \"What's included\" lists LADDA 1900mAh (005.098.14) and STENKOL (505.065.25). The \"LADDA Rechargeable battery, 750mAh $9.99/4 pack\" under \"Complete with\" is a separate add-on, not part of the set.",
  "price": 18.98,
  "list_price": null,
  "cart_total": 18.98,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Check delivery and in-stock availability",
   "Spend $16.02 more to enable delivery and other pick-up options.",
   "Shipping and tax calculated at next step"
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"STENKOL / LADDA Battery charger and 4 batteries\", \"$18.98\", main \"Add to bag\" enabled, no crossed-out price; What's included tab: \"1 x Rechargeable battery LADDA 1900mAh 005.098.14\", \"1 x Battery charger STENKOL 505.065.25\"; add-to-bag panel: \"Added to shopping bag ... STENKOL / LADDA Battery charger and 4 batteries $18.98 Quantity: 1\", \"Spend $16.02 more to enable delivery and other pick-up options.\"; bag: \"894.196.31 STENKOL / LADDA ... $18.98\", \"Products $18.98\", \"Total excluding tax $18.98\", no discount line; removed after (\"Your shopping bag is empty\"). No ZIP entered, so the per-store stock check was not opened.",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The page sells the set at $18.98 with a working Add to bag and the bag took one at $18.98; its What's included tab names LADDA 1900mAh, so this is the 1,900 mAh set and it is orderable now. The script read the \"Complete with\" add-on (LADDA 750mAh, $9.99) as the set's batteries and gave up on the variant and stock.",
  "read_at": "2026-12-11T06:56:41Z"
 },
 {
  "slug": "iniu-carry-10000mah-45w-p55l-e2",
  "page_product": "INIU Carry Power Bank 10000mAh 45W (P55L-E2), Cable Type: Built-in USB-C Cable / Color: Black / Region: US",
  "identity": "match",
  "identity_note": "My context first opened /en-jp/ in JPY (every option \"sold out or unavailable\"); after choosing United States in the store's region form the page opens on Built-in USB-C Cable / Black / US (sku D01-P55L-E2-BK-US), which is the P55L-E2. The \"Attached Cable\" options are the P55-E2 (other skus, $22.49-$24.99).",
  "price": 26.99,
  "list_price": 36.99,
  "cart_total": 26.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Limited time: Free shipping with no minimum spend!",
   "Shipping calculated at checkout."
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US view, Shopify.country US, USD): \"Regular price $36.99 Sale price $26.99 SAVE 27%\", \"Add to cart\" enabled, Cable Type: Built-in USB-C Cable, Color: Black selected; .js: 45444386324658 \"Built-in USB-C Cable / Black / US\" price 2699 compare_at 3699 available true; cart: one line \"INIU Carry Power Bank 10000mAh 45W - Built-in USB-C Cable / Black / US\" 2699, total_price 2699, total_discount 0, cart page \"Subtotal: $26.99 USD\", \"Shipping: Free\" (the \"$36.99\" beside it is the crossed-out compare-at, not a cart discount); cart cleared after (item_count 0). No pre-order or ship-later wording on the page.",
  "winner": "neither",
  "wrong": {"haiku": ["status"], "script": ["status"]},
  "why": "In the US view (region form set to United States) the page shows $26.99, crossed-out $36.99, and Add to cart; .js has the US Built-in USB-C Cable / Black variant available and the cart took one at $26.99, so it is in stock now. Both readers stayed in the Japan view, where the US-region variants are unavailable: the script took that view's \"Sold out\" button and ¥3,499 as the item's facts, and Haiku saw the wrong region but stopped at unknown instead of switching.",
  "read_at": "2026-12-11T06:54:38Z"
 },
 {
  "slug": "iniu-cougar-p63-25000mah-100w",
  "page_product": "INIU Cougar P63 Laptop Power Bank Smallest 25000mAh 100W (P63-E1), Color: Black / Region: US",
  "identity": "match",
  "identity_note": "US view opens on US / Black (sku D01-P63-E1-BK-WGX-US). Metalic Silver and Metalic Black are also available at the same price; Metalic Coffee is sold out.",
  "price": 66.99,
  "list_price": 75.99,
  "cart_total": 66.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Limited time: Free shipping with no minimum spend!",
   "Shipping calculated at checkout."
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US view, Shopify.country US, USD): \"Regular price $75.99 Sale price $66.99 SAVE 12%\", \"Add to cart\" enabled, Color: Black selected; the page also prints \"SAVE $53.60 Today Code: INIUP63 Copy Code\", which needs a code and was not used; .js: 45687809081522 \"US / Black\" price 6699 compare_at 7599 available true; cart: one line \"... - US / Black\" 6699, total_price 6699, total_discount 0, cart page \"Subtotal: $66.99 USD\", \"Shipping: Free\"; cart cleared after (item_count 0). No pre-order or ship-later wording on the page; the only \"sold out\" label is on the Metalic Coffee colour.",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "In the US view the page shows $66.99 with Add to cart, .js has US / Black available, and the cart took one at $66.99 with no ship note, so it ships now as the script said. Haiku read the Japan view (¥ prices) and stopped at unknown without switching the store to United States.",
  "read_at": "2026-12-11T06:55:17Z"
 },
 {
  "slug": "iniu-multi-power-bank-10000mah-45w-p24-e1",
  "page_product": "INIU Multi Power Bank 10000mAh 45W (P24-E1), 3-in-1 power bank / wall charger / built-in USB-C cable",
  "identity": "match",
  "identity_note": "Single variant (Default Title, sku D01-P24-E1-1P-BK); no picker.",
  "price": 39.99,
  "list_price": null,
  "cart_total": 39.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Limited time: Free shipping with no minimum spend!",
   "Shipping calculated at checkout."
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (US view, Shopify.country US, USD): \"Regular price $39.99\" with no crossed-out figure, \"Add to cart\" enabled; .js: 45447186251954 \"Default Title\" price 3999 compare_at null available true; cart: one line \"INIU Multi Power Bank 10000mAh 45W\" 3999, total_price 3999, total_discount 0, cart page \"Subtotal: $39.99 USD\", \"Total Savings: $0.00 USD\", \"Shipping: Free\"; cart cleared after (item_count 0). No pre-order or ship-later wording on the page.",
  "winner": "script",
  "wrong": {"haiku": ["status"], "script": []},
  "why": "In the US view the page shows $39.99 with Add to cart, .js says available, and the cart took one at $39.99 with no ship note, so it ships now as the script said. Haiku was held in the Japan view, where the button reads sold out, and returned unknown; that sold-out label is the Japan market's, not the US store's.",
  "read_at": "2026-12-11T06:55:54Z"
 }
]}
```
