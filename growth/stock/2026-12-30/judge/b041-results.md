```json
{
 "items": [
  {
   "slug": "crst-12-outlet-metal-surge-protector-2100j-mountable",
   "page_product": "CRST 12-Outlet Metal Surge Protector Power Strip, 2100J, 15FT Power Cord selected",
   "identity": "match",
   "identity_note": "Opens on the 15FT Power Cord variant (41625300729996) named by the URL; a 6FT Power Cord is the other choice.",
   "price": 49.99,
   "list_price": 59.99,
   "cart_total": 45.0,
   "auto_discounts": [
    {
     "label": "New Year Sale: 10% Off",
     "amount": 4.99,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "In stock — ships from California within 24h · typically arrives in 3–7 business days"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year Sale",
    "headline": "20% off Pro, 10% the rest",
    "start": null,
    "end": "2027-01-03",
    "url": null,
    "announced": false,
    "evidence": "Banner: \"NEW YEAR SALE 20% off Pro 10% the rest Ends in 4 d 02 h\"; buy box: \"NEW YEAR SALE 10% off, applied automatically in cart. Ends Jan 3.\""
   },
   "evidence": "Page: \"Sale price $45.00 $59.99 SAVE $14.99 −24%\", \"NEW YEAR SALE 10% off, applied automatically in cart. Ends Jan 3.\", \"In stock — ships from California within 24h\", \"Add to Cart · $45.00\". .js: 15FT Power Cord price 4999, compare_at_price 5999, available true. Cart, no code: original 4999, \"New Year Sale: 10% Off\" 499, total 4500 USD; cart then cleared.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "price"
    ]
   },
   "why": "The variant's price is $49.99 (.js 4999, and the cart line starts at 4999); the cart then takes \"New Year Sale: 10% Off\" $4.99, for $45.00. The $45.00 printed in the buy box already includes that cart-only discount (\"10% off, applied automatically in cart\"), and the script took it as the price before the discount.",
   "read_at": "2026-12-31T05:53:00Z"
  },
  {
   "slug": "ddpai-n2-front",
   "page_product": "DDPAI N2 Dual (2K front + 1080P rear), N2 Dual selected",
   "identity": "different_variant",
   "identity_note": "The page opens on N2 Dual ($89.00); the only other option is N2 Dual + Hardwire Kit ($99.00). There is no front-only N2 on the page or in .js.",
   "price": null,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "unavailable",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"N2 Dual\", \"Sale price $89.00\", options \"N2 Dual $89.00 2K Front and 1K Rear Dual-Cam Setup\" and \"N2 Dual + Hardwire Kit $99.00\". .js: only 50972026863903 N2 Dual 8900 available true and 50972026929439 N2 Dual + Hardwire Kit 9900 available true. price is null because $89.00 is the N2 Dual's, not the N2 Front's. Not carted: the N2 Front is not offered.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The page and .js offer only the N2 Dual and the N2 Dual + Hardwire Kit, so the N2 Front cannot be ordered here and Haiku was right not to call it available. The script read the N2 Dual's availability and $89.00 price as this item's.",
   "read_at": "2026-12-31T05:53:00Z"
  },
  {
   "slug": "ddpai-z100-pro-front-rear",
   "page_product": "DDPAI Z100 Pro, Z100 Pro Front & Rear",
   "identity": "match",
   "identity_note": "The URL names variant 53154622112031, Z100 Pro Front & Rear, and the buy box shows its $249.00; the other option is Front & Rear + Hardwire Kit ($269.00).",
   "price": 249.0,
   "list_price": null,
   "cart_total": 249.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"Z100 Pro\", \"Sale price $249.00\", option \"Z100 Pro Front & Rear $249.00\", \"Add to Cart\"; no ship, pre-order or sold-out line on the page. .js: 53154622112031 price 24900, compare_at_price null, available true. Cart, no code: 1 × \"Z100 Pro - Z100 Pro Front & Rear\", total 24900 USD, no discount; cart then cleared.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows Z100 Pro Front & Rear at $249.00 with Add to Cart and no ship-later note, .js says available, and the cart took one at $249.00, so it is in stock now. Haiku answered unknown because its page did not finish rendering the buy box, though its own .js and cart reads already showed the item available.",
   "read_at": "2026-12-31T05:55:00Z"
  },
  {
   "slug": "ddpai-z90-master",
   "page_product": "DDPAI Z90 Master, Z90 Master 2CH",
   "identity": "match",
   "identity_note": "The URL names variant 51360024330527, Z90 Master 2CH, and the buy box shows its $379.00; 2CH + Hardwire Kit, 2CH 4G, 3CH, 3CH + Hardwire Kit and 3CH 4G are the other options.",
   "price": 379.0,
   "list_price": 399.0,
   "cart_total": 303.2,
   "auto_discounts": [
    {
     "label": "VIP20",
     "amount": 75.8,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"Z90 Master\", \"Sale price $379.00 Regular price $399.00\", option \"Z90 Master 2CH $379.00 $399.00\", \"Add to Cart\"; no ship, pre-order or sold-out line on the page. .js: 51360024330527 price 37900, compare_at_price 39900, available true. Cart, no code typed: original 37900, \"VIP20\" 7580 taken automatically, total 30320 USD; cart then cleared.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows the Z90 Master 2CH at $379.00 with Add to Cart and no ship-later note, .js says available, and the cart took one, so it is in stock now. Haiku answered unknown because the store returned HTTP 429 to curl and it did not get a browser read; the page loads normally in the browser.",
   "read_at": "2026-12-31T05:56:00Z"
  },
  {
   "slug": "dewalt-dxaeps14-jump-starter-with-500-w-inverter",
   "page_product": "DEWALT 2000-Peak Amp Portable Jump Starter with Digital Compressor, USB and AC Power Bank, DXAEPS14, 2000 peak amps",
   "identity": "match",
   "identity_note": "Model # DXAEPS14, Internet # 327899803; the page describes a \"500W AC inverter\".",
   "price": 209.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Pickup Nearby Tomorrow In stock 7.3 mi away FREE",
    "Delivery Tomorrow 191 available FREE",
    "Unavailable at Thomas Rd",
    "Delivering to 85018"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"$209.00\", \"Delivery Tomorrow 191 available FREE\", \"Pickup Nearby Tomorrow In stock 7.3 mi away\", \"Add to Cart\" enabled; the page's structured data also gives price 209 USD. Cart: not read. Add to Cart was clicked in two separate tries and the cart page stayed empty (\"There's Nothing in Here Yet\") with no error or bot check shown, so cart_total is null and automatic cart discounts are unconfirmed. Nothing was left in the cart.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows $209.00, \"Delivery Tomorrow 191 available\" and an enabled Add to Cart, so it is in stock now (the script saw \"Today\" earlier in the day). Haiku answered unknown because the buy box loads late: it was missing on my first load too and appeared on a second. The stock call rests on the page, since the cart stayed empty after Add to Cart.",
   "read_at": "2026-12-31T05:57:00Z"
  }
 ]
}
```
