```json
{
 "items": [
  {
   "slug": "creality-ender-3-v3-se",
   "page_product": "Ender-3 V3 SE 3D Printer",
   "identity": "match",
   "identity_note": "Opens on the printer alone; the other option is a bundle with the Falcon A1C.",
   "price": 169.0,
   "list_price": 199.0,
   "cart_total": 169.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 30 - Jan 1",
    "ETA: By late December"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year-End Sale",
    "headline": "Unlock big savings now",
    "start": null,
    "end": null,
    "url": "https://store.creality.com/pages/sale",
    "announced": false,
    "evidence": "Top banner: \"Year-End Sale is heating up. Unlock big savings now >\""
   },
   "evidence": "Page: \"$169.00\", crossed out \"$199.00\", \"Save $30.00\"; Add To Cart enabled; \"Estimated Shipping Date: Dec 30 - Jan 1\"; description opens \"ETA: By late December\", which is now. \"Sold Out\" sits under the Extrusion Kit accessory. Cart: one unit taken at $169.00, no discount; the store adds its own \"Worry-Free Purchase\" protection line ($3.79), so the cart page total read $172.79; cart_total leaves that line out. Cart emptied after. No .js on this store (404).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page renders with Add To Cart live and \"Estimated Shipping Date: Dec 30 - Jan 1\", and the cart took one unit, so the script's \"now\" is right; Haiku's page did not load. The description also says \"ETA: By late December\": that time has come, so it is not read as a later ship date, but the page data shows stock of -3 for this printer (in the bundle's parts list), so it may be selling on backorder.",
   "read_at": "2026-12-31T06:01Z"
  },
  {
   "slug": "creality-falcon-a1c",
   "page_product": "Creality Falcon A1C Laser Engraver with AI Camera(live exclusive), 5W selected",
   "identity": "match",
   "identity_note": "Opens on 5W ($269.00); 10W is the other option ($339.00). The price and cart here are the 5W.",
   "price": 269.0,
   "list_price": null,
   "cart_total": 269.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 30 - Jan 1"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year-End Sale",
    "headline": "Unlock big savings now",
    "start": null,
    "end": null,
    "url": "https://store.creality.com/pages/sale",
    "announced": false,
    "evidence": "Top banner: \"Year-End Sale is heating up. Unlock big savings now >\""
   },
   "evidence": "Page: 5W \"$269.00\", 10W \"$339.00\", no crossed-out price; Add To Cart enabled; \"Estimated Shipping Date: Dec 30 - Jan 1\"; no pre-order label. Cart: one unit taken at $269.00, no discount; the store adds its own \"Worry-Free Purchase\" protection line ($5.69), so the cart page total read $274.69; cart_total leaves that line out. Cart emptied after. No .js on this store (404).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page renders with Add To Cart live and \"Estimated Shipping Date: Dec 30 - Jan 1\", and the cart took the 5W, so the script's \"now\" is right; Haiku got a blank page. The script's evidence quotes 5W $299.00 and 10W $399.00, which this page does not show: it shows $269.00 and $339.00.",
   "read_at": "2026-12-31T06:01Z"
  },
  {
   "slug": "creality-halot-mage-s",
   "page_product": "HALOT-MAGE S 14K Resin 3D Printer",
   "identity": "match",
   "identity_note": "Only one option.",
   "price": 391.0,
   "list_price": 489.0,
   "cart_total": 391.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 30 - Jan 1"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year-End Sale",
    "headline": "Unlock big savings now",
    "start": null,
    "end": null,
    "url": "https://store.creality.com/pages/sale",
    "announced": false,
    "evidence": "Top banner: \"Year-End Sale is heating up. Unlock big savings now >\""
   },
   "evidence": "Page: \"$391.00\", crossed out \"$489.00\", \"Save $98.00\"; Add To Cart enabled; \"Estimated Shipping Date: Dec 30 - Jan 1\"; no pre-order label. Cart: one unit taken at $391.00, no discount; the store adds its own \"Worry-Free Purchase\" protection line ($8.39), so the cart page total read $399.39; cart_total leaves that line out. Cart emptied after. No .js on this store (404).",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status",
     "ships"
    ]
   },
   "why": "Add To Cart is live, the cart took one unit, and nothing on the page says pre-order or ships later, so Haiku's \"now\" with no ship date is right. The page shows \"Estimated Shipping Date: Dec 30 - Jan 1\". The window is the store's generic one: its page code prints today through today+2 for every US product with no shipping time of its own, and this product has none. The script's \"Dec 31 - Jan 2\" is that same window a day on (it was already Dec 31 in UTC); it took the window's end for a pre-order ship date.",
   "read_at": "2026-12-31T06:01Z"
  },
  {
   "slug": "creality-halot-x1",
   "page_product": "HALOT-X1/X1 Combo Resin 3D Printer, HALOT-X1 selected",
   "identity": "match",
   "identity_note": "Opens on HALOT-X1 Combo ($469.00); HALOT-X1 alone is an option and was selected for this read.",
   "price": 439.0,
   "list_price": 599.0,
   "cart_total": 439.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 30 - Jan 1"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year-End Sale",
    "headline": "Unlock big savings now",
    "start": null,
    "end": null,
    "url": "https://store.creality.com/pages/sale",
    "announced": false,
    "evidence": "Top banner: \"Year-End Sale is heating up. Unlock big savings now >\""
   },
   "evidence": "Page: with HALOT-X1 selected \"$439.00\", crossed out \"$599.00\", \"Save $160.00\"; Add To Cart enabled; \"Estimated Shipping Date: Dec 30 - Jan 1\"; no pre-order label. \"Sold Out\" sits under the ACF Release Film accessory. Cart line \"Options: HALOT-X1\". Cart: one unit taken at $439.00, no discount; the store adds its own \"Worry-Free Purchase\" protection line ($9.29), so the cart page total read $448.29; cart_total leaves that line out. Cart emptied after. No .js on this store (404).",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status",
     "ships"
    ]
   },
   "why": "Add To Cart is live, the cart took one unit, and nothing on the page says pre-order or ships later, so Haiku's \"now\" with no ship date is right. The page shows \"Estimated Shipping Date: Dec 30 - Jan 1\". The window is the store's generic one: its page code prints today through today+2 for every US product with no shipping time of its own, and this product has none. The script's \"Dec 31 - Jan 2\" is that same window a day on (it was already Dec 31 in UTC); it took the window's end for a pre-order ship date. With HALOT-X1 selected the page shows a crossed-out $599.00, which Haiku could not see.",
   "read_at": "2026-12-31T06:01Z"
  },
  {
   "slug": "creality-halot-x1-max",
   "page_product": "HALOT-X1 Max Resin 3D Printer",
   "identity": "match",
   "identity_note": "Only one option.",
   "price": 1799.0,
   "list_price": null,
   "cart_total": 1799.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 30 - Jan 1"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year-End Sale",
    "headline": "Unlock big savings now",
    "start": null,
    "end": null,
    "url": "https://store.creality.com/pages/sale",
    "announced": false,
    "evidence": "Top banner: \"Year-End Sale is heating up. Unlock big savings now >\""
   },
   "evidence": "Page: \"$1,799.00\", no crossed-out price; Add To Cart enabled; \"Estimated Shipping Date: Dec 30 - Jan 1\"; no pre-order label. Cart: one unit taken at $1,799.00, no discount; the store adds its own \"Worry-Free Purchase\" protection line ($36.59), so the cart page total read $1,835.59; cart_total leaves that line out. Cart emptied after. No .js on this store (404).",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status",
     "ships"
    ]
   },
   "why": "Add To Cart is live, the cart took one unit, and nothing on the page says pre-order or ships later, so Haiku's \"now\" with no ship date is right. The page shows \"Estimated Shipping Date: Dec 30 - Jan 1\". The window is the store's generic one: its page code prints today through today+2 for every US product with no shipping time of its own, and this product has none. The script's \"Dec 31 - Jan 2\" is that same window a day on (it was already Dec 31 in UTC); it took the window's end for a pre-order ship date.",
   "read_at": "2026-12-31T06:01Z"
  }
 ]
}
```
