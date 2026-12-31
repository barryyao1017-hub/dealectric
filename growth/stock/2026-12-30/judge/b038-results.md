```json
{
 "items": [
  {
   "slug": "creality-halot-x1-neo",
   "page_product": "HALOT-X1 Neo Resin 3D Printer (printer only selected)",
   "identity": "match",
   "identity_note": "Page opens on the printer alone; the UW-03 Wash & Cure bundle is a separate option.",
   "price": 239.0,
   "list_price": null,
   "cart_total": 239.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 30 - Jan 1"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"$239.00\", no crossed-out price, \"Add To Cart\" / \"Buy Now\" enabled, \"Estimated Shipping Date: Dec 30 - Jan 1\"; description has no pre-order or out-of-stock notice. Cart: \"HALOT-X1 Neo Resin 3D Printer $239.00\"; the cart showed $244.19 only because the store adds Seel \"Worry-Free Purchase\" $5.19 by itself (left out of cart_total). Add request: availableForSale true, quantityAvailable -33. Item removed, bag empty. .js: 404 (headless store), so variant facts come from the page's own add-to-cart request.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows \"Estimated Shipping Date: Dec 30 - Jan 1\" with working Add To Cart, no pre-order wording anywhere in the description, and the cart took one at $239.00, so it is orderable now. Haiku's page came up blank: the store renders slowly (10-25 s) but does load, with no bot check.",
   "read_at": "2026-12-31T06:02:25Z"
  },
  {
   "slug": "creality-k2-pro",
   "page_product": "K2 Pro / K2 Pro Combo 3D Printer, option \"K2 Pro\" selected",
   "identity": "match",
   "identity_note": "Page opens on K2 Pro Combo ($799.00); K2 Pro is a selectable option.",
   "price": 599.0,
   "list_price": 849.0,
   "cart_total": 599.0,
   "auto_discounts": [
    {
     "label": "Free 24-Piece Animal Advent Calendar with K2 Pro/K2 Pro Combo. (free gift line in the cart, taken to $0.00; nothing off the printer itself)",
     "amount": 28.99,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "ships_later",
   "ship_words": [
    "🚚 Out of Stock: K2 Pro (Est. Jan 27)",
    "💡 Pro Tip: Don't Wait, Create Now with K2 Pro Combo!",
    "Estimated Shipping Date: Dec 30 - Jan 1"
   ],
   "ships_text": "Jan 27",
   "ships_date": "2027-01-27",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page, K2 Pro selected: \"$599.00 $849.00 Save $250.00\", Add To Cart enabled. Page description under the price: \"🚚 Out of Stock: K2 Pro (Est. Jan 27)\". Buy box: \"Estimated Shipping Date: Dec 30 - Jan 1\", the same line for K2 Pro and the Combo. Cart: \"Options: K2 Pro $599.00\"; the cart showed $610.99 only because of Seel \"Worry-Free Purchase\" $11.99 (left out of cart_total). Add request: availableForSale true, quantityAvailable 0. Item removed, bag empty. .js: 404 (headless store), so variant facts come from the page's own add-to-cart request.",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": [
     "status"
    ]
   },
   "why": "The description under the price says \"Out of Stock: K2 Pro (Est. Jan 27)\", and the cart still takes it at $599.00 with 0 in stock, so it ships later (Jan 27), not now. The script missed that line, which sits in a shadow root that plain page text leaves out; the buy box's \"Dec 30 - Jan 1\" does not change between options. Haiku's page came up blank: the store renders slowly (10-25 s) but does load, with no bot check.",
   "read_at": "2026-12-31T06:02:46Z"
  },
  {
   "slug": "creality-k2-pro-combo",
   "page_product": "K2 Pro / K2 Pro Combo 3D Printer, option \"K2 Pro Combo\" selected",
   "identity": "match",
   "identity_note": "Page opens on K2 Pro Combo.",
   "price": 799.0,
   "list_price": 1099.0,
   "cart_total": 799.0,
   "auto_discounts": [
    {
     "label": "Free 24-Piece Animal Advent Calendar with K2 Pro/K2 Pro Combo. (free gift line in the cart, taken to $0.00; nothing off the printer itself)",
     "amount": 28.99,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 30 - Jan 1"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"$799.00 $1,099.00 Save $300.00\", Add To Cart enabled, \"Estimated Shipping Date: Dec 30 - Jan 1\". \"Sold Out\" is on the K2 Pro Combo V2 option and \"Out of Stock: K2 Pro (Est. Jan 27)\" names the K2 Pro alone. Cart: \"Options: K2 Pro Combo $799.00\"; the cart showed $815.99 only because of Seel \"Worry-Free Purchase\" $16.99 (left out of cart_total). Add request: availableForSale true, quantityAvailable 1269. Item removed, bag empty. .js: 404 (headless store), so variant facts come from the page's own add-to-cart request.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The Combo shows \"Estimated Shipping Date: Dec 30 - Jan 1\", has 1269 in stock and went into the cart at $799.00; the Sold Out label is the V2's and the Jan 27 notice is the bare K2 Pro's, which the store tells shoppers to skip in favor of the Combo. Haiku's page came up blank: the store renders slowly (10-25 s) but does load, with no bot check.",
   "read_at": "2026-12-31T06:03:04Z"
  },
  {
   "slug": "creality-mbox",
   "page_product": "Creality mBox AI 3D Printer for Kids",
   "identity": "match",
   "identity_note": "Single option.",
   "price": 329.0,
   "list_price": null,
   "cart_total": 329.0,
   "auto_discounts": [
    {
     "label": "Buy mBox, Get a FREE Hyper PLA RFID Filament (Red). (free gift line in the cart, taken to $0.00; nothing off the printer itself)",
     "amount": 21.0,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "preorder",
   "ship_words": [
    "📦 Pre-Order: Ships on Jan 13",
    "Estimated Shipping Date: Dec 21"
   ],
   "ships_text": "Jan 13",
   "ships_date": "2027-01-13",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"$329.00\", no crossed-out price, Add To Cart enabled. Page description under the price: \"📦 Pre-Order: Ships on Jan 13\". Buy box: \"Estimated Shipping Date: Dec 21\" (already past, stale). Cart: \"Creality mBox AI 3D Printer for Kids $329.00\"; the cart showed $335.89 only because of Seel \"Worry-Free Purchase\" $6.89 (left out of cart_total). Add request: availableForSale true, quantityAvailable -280. Item removed, bag empty. .js: 404 (headless store), so variant facts come from the page's own add-to-cart request.",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": [
     "status"
    ]
   },
   "why": "The description under the price says \"Pre-Order: Ships on Jan 13\", so it is a pre-order, not in stock now. The script missed that line, which sits in a shadow root that plain page text leaves out, and went by the stale \"Dec 21\" date and the plain Add To Cart button. Haiku's page came up blank: the store renders slowly (10-25 s) but does load, with no bot check.",
   "read_at": "2026-12-31T06:03:20Z"
  },
  {
   "slug": "creality-otter-lite-basic",
   "page_product": "(🔥 Hot Sale) Otter Lite/Basic 3D Scanner, option \"Otter Lite Basic(Wired)\" selected",
   "identity": "match",
   "identity_note": "Page opens on Otter Lite ($759.00) even with ?variant=52184977932653; Otter Lite Basic(Wired) is a selectable option.",
   "price": 459.0,
   "list_price": 599.0,
   "cart_total": 459.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Shipping Date: Dec 30 - Jan 1"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page, Otter Lite Basic(Wired) selected: \"$459.00 $599.00 Save $140.00\", Add To Cart enabled, \"Estimated Shipping Date: Dec 30 - Jan 1\"; description has no pre-order or out-of-stock notice. Cart: \"Options : Otter Lite Basic(Wired) $599.00 $459.00\"; the cart showed $468.29 only because of Seel \"Worry-Free Purchase\" $9.29 (left out of cart_total). Add request: variant 52184977932653, availableForSale true, quantityAvailable 9. Item removed, bag empty. .js: 404 (headless store), so variant facts come from the page's own add-to-cart request.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "With Otter Lite Basic(Wired) selected the page shows \"Estimated Shipping Date: Dec 30 - Jan 1\" and no later-ship notice, 9 are in stock, and the cart took one at $459.00. Haiku's page came up blank: the store renders slowly (10-25 s) but does load, with no bot check.",
   "read_at": "2026-12-31T06:03:43Z"
  }
 ]
}
```
