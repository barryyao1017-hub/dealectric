```json
{
 "items": [
  {
   "slug": "level1techs-1-4-displayport-kvm-dual-monitor-two-computer",
   "page_product": "1.4 Display Port KVM Switch - Dual Monitor - Two Computer; 5 Gigabit (USB 3.2 Gen 1) selected by me",
   "identity": "match",
   "identity_note": "The page opens with no USB interface selected (\"from $520.00\"). It offers 5 Gigabit (USB 3.2 Gen 1), $520.00, in stock, and 10 Gigabit (USB 3.2 Gen 2), $600.00, sold out. Our product name does not say which; price and availability here are for the 5 Gigabit version, the only one that can be ordered.",
   "price": 520.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "L1 Techs Holiday Merchandise Sale",
    "headline": "Save 15% on all L1 Techs merchandise",
    "start": null,
    "end": "2026-12-31",
    "url": null,
    "announced": false,
    "evidence": "Banner: \"L1 Techs Holiday Merchandise Sale. Save 15% on all L1 Techs merchandise. Sale ends December 31, 2026. Excludes all hardware and cables.\" (so it does not cover this KVM)"
   },
   "ship_words": [],
   "evidence": "page, 5 Gigabit selected: \"$520.00\", \"Add To Cart\" enabled; page, other option: \"10 Gigabit (USB 3.2 Gen 2) (Sold Out)\"; store product data (?format=json): 5 Gigabit price 520.00 USD, qtyInStock 41, onSale false; 10 Gigabit price 600.00, qtyInStock 0. Cart not read: two Add To Cart clicks (one scripted, one mouse) left the cart empty (\"You have nothing in your shopping cart.\"); the page loads an invisible reCAPTCHA (probable bot check), so I did not push further. No shipping or ship-later wording seen for this item.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "Status: the page sells the 5 Gigabit version now at $520.00 (Add To Cart enabled; store data shows 41 in stock), so it is orderable today as Haiku said. The script saw the same facts but answered unknown because the product name does not say which USB interface is meant; only the $600.00 10 Gigabit version is sold out, and our recorded $520.00 is the 5 Gigabit price. The cart could not confirm it.",
   "read_at": "2026-12-31T06:32:00Z"
  },
  {
   "slug": "litime-12v-14-6v-20a-lifepo4-charger",
   "page_product": "LiTime 12V (14.6V) 20A LiFePO4 Charger – For 12V LiFePO4 Batteries, 1 Pack",
   "identity": "match",
   "identity_note": "Only one variant, 1 Pack.",
   "price": 102.99,
   "list_price": 149.99,
   "cart_total": 102.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "ship_words": [
    "FREE delivery Sat, Jan 2 - Tue, Jan 5",
    "Order today, ships in 1 business day.",
    "US: Fast & Free Shipping | 2nd Day Delivery Available"
   ],
   "evidence": "page: \"$102.99 $149.99 31 % OFF\", \"Hurry—Only 284 Left in Stock!\", \"Add to Cart\", \"Buy Now\". .js: 1-pack variant available true, price 102.99, compare_at 149.99. Cart (USD, no code): item line 102.99, total discount 0; the store added its own Seel \"Worry-Free Purchase\" line of $3.29 (cart with it $106.28), which is not the item and is left out of cart_total. Cart emptied afterwards.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Status: the page shows Add to Cart, \"Only 284 Left in Stock!\" and delivery Jan 2 - Jan 5; .js says available and the cart took one at $102.99, so the script's \"now\" is right. Haiku was rate-limited (HTTP 429) and the page stayed blank for it; that was a block on the reader, not the store's stock. I got the same 429 with curl, but the browser page loaded.",
   "read_at": "2026-12-31T06:34:29Z"
  },
  {
   "slug": "litime-12v-50ah-tm-bluetooth",
   "page_product": "LiTime 12V 50Ah Lithium Battery for Trolling Motor with Bluetooth, 1 Pack 12V 50Ah TM Bluetooth",
   "identity": "match",
   "identity_note": "The url opens on the named battery, 1 Pack; 2 Pack, charger bundles and a kit are other choices.",
   "price": 239.99,
   "list_price": 289.99,
   "cart_total": 239.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "ship_words": [
    "FREE delivery Sat, Jan 2 - Tue, Jan 5",
    "Order today, ships in 1 business day.",
    "US: Fast & Free Shipping | 2nd Day Delivery Available"
   ],
   "evidence": "page: \"$239.99 $289.99 17 % OFF\", \"Hurry—Only 170 Left in Stock!\", \"Add to Cart\" enabled. .js: 1-pack variant available true, price 239.99, compare_at 289.99. Cart (USD, no code): item line 239.99, total discount 0; the store added its own Seel \"Worry-Free Purchase\" line of $7.69 (cart with it $247.68), which is not the item and is left out of cart_total. Cart emptied afterwards.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Status: the page shows an enabled Add to Cart, \"Only 170 Left in Stock!\" and \"Order today, ships in 1 business day.\"; .js says available and the cart took one at $239.99, so the script is right and its quoted line is there. Haiku got a blank page and read nothing; the page loaded normally for me.",
   "read_at": "2026-12-31T06:35:32Z"
  },
  {
   "slug": "litime-24v-50ah-tm-bluetooth",
   "page_product": "LiTime 24V 50Ah Group 24 TM LiFePO4 Trolling Motor Battery with Bluetooth, 1 Pack",
   "identity": "match",
   "identity_note": "The url opens on 24V 50Ah TM Smart, 1 Pack; a 24V 100Ah model, 2 Pack, a charger bundle and a kit are other choices.",
   "price": 349.99,
   "list_price": 399.99,
   "cart_total": 349.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "ship_words": [
    "FREE delivery Sat, Jan 2 - Tue, Jan 5",
    "Order today, ships in 1 business day.",
    "US: Fast & Free Shipping | 2nd Day Delivery Available"
   ],
   "evidence": "page: \"$349.99 $399.99 12 % OFF\", \"Hurry—Only 214 Left in Stock!\", \"Add to Cart\" enabled. .js: 1-pack variant available true, price 349.99, compare_at 399.99. Cart (USD, no code): item line 349.99, total discount 0, total 349.99. Cart emptied afterwards.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Status: the page shows an enabled Add to Cart, \"Only 214 Left in Stock!\", \"Order today, ships in 1 business day.\" and delivery Jan 2 - Jan 5; .js says available and the cart took one at $349.99, so the script is right and its quoted lines are there. Haiku got a blank page and read nothing; the page loaded normally for me.",
   "read_at": "2026-12-31T06:36:44Z"
  },
  {
   "slug": "litime-24v-60ah-group-24-trolling-motor-bluetooth",
   "page_product": "New LiTime 24V 60Ah Group 24 LiFePO4 Trolling Motor Battery with Bluetooth, 1 Pack",
   "identity": "match",
   "identity_note": "The url opens on 1 Pack; 2 Pack and two charger bundles are other choices.",
   "price": 389.99,
   "list_price": 529.99,
   "cart_total": 389.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "ship_words": [
    "FREE delivery Sat, Jan 2 - Tue, Jan 5",
    "US: Fast & Free Shipping | 2nd Day Delivery Available",
    "Local Warehouse Free Shipping"
   ],
   "evidence": "page: \"$389.99 $529.99 26 % OFF\", \"Add to Cart\", \"Buy Now\". .js: 1-pack variant available true, price 389.99, compare_at 529.99. Cart (USD, no code): item line 389.99, total discount 0; the store added its own Seel \"Worry-Free Purchase\" line of $11.99 (cart with it $401.98), which is not the item and is left out of cart_total. Cart emptied afterwards.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Status: the page shows Add to Cart and \"FREE delivery Sat, Jan 2 - Tue, Jan 5\" with no ship-later note; .js says available and the cart took one at $389.99, so the script is right and its quoted lines are there. Haiku got a blank page and read nothing; the page loaded normally for me.",
   "read_at": "2026-12-31T06:37:46Z"
  }
 ]
}
```
