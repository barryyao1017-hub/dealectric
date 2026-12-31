```json
{
 "items": [
  {
   "slug": "weize-400w-12v-complete-off-grid-solar-starter-kit",
   "page_product": "WEIZE 400W 12V Complete Off-Grid Solar Starter Kit with 100Ah LiFePO4 Battery, 40A MPPT Controller & 2000W Pure Sine Wave Inverter (Starter Kit)",
   "identity": "match",
   "identity_note": "Opens on \"Starter Kit\", the only variant in .js. The Option switcher also links the Extended Runtime Kit and Essential Home Backup Kit.",
   "price": 999.99,
   "list_price": 1499.99,
   "cart_total": 950.0,
   "auto_discounts": [
    {
     "label": "Winter Ready Sale",
     "amount": 49.99,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "USA Stocked • Fast Shipping",
    "Our goal is to ship out orders that have been placed and paid for the same day. However, due to situations like missed shipment cut-off times, holidays, weekends, and other events out of our control, your shipment may be fulfilled 1-2 business days after an order is placed.",
    "Due to the shortage of the classic 12V 100Ah battery, we are now offering a free upgrade to the 12V 100Ah Bluetooth battery."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Winter Sales",
    "headline": "UP TO 50%OFF",
    "start": null,
    "end": null,
    "url": null,
    "announced": false,
    "evidence": "\"Winter Sales UP TO 50%OFF 🔥 USA Stocked • Fast Shipping ⚡ Don't Miss Out.\" (top banner)"
   },
   "evidence": "price/list: \"$999.99 $1,499.99 Save $500 (33% OFF)\" (page), .js price 99999, compare_at 149999, available true; discount: \"Extra $50 OFF at Checkout Automatically applied YOU PAY $949.99\" (page), cart.js total_price 95000, original 99999, \"Winter Ready Sale\" 4999 off, no code; stock: enabled \"Add to cart\" and the cart took one unit; shipping: \"ship out orders ... the same day ... 1-2 business days\" (page, Shipping Policy). Cart cleared, item_count 0.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "In stock now: .js lists the kit as available, the cart took one unit, and the page gives no later date. The note the script saw cut off reads in full \"we are now offering a free upgrade to the 12V 100Ah Bluetooth battery\": it is a battery substitution, not a delay, so \"unknown\" was wrong.",
   "read_at": "2026-12-31T07:37:36Z"
  },
  {
   "slug": "windsoleil-600-watt-off-grid-solar-plus-wind-hybrid-kit",
   "page_product": "WindSoleil 600-Watt Off-Grid Solar + Wind Hybrid Kit (400 W wind turbine, 2 x 100 W panels, 600 W hybrid controller, 200 Ah gel battery, 700 W inverter)",
   "identity": "match",
   "identity_note": "One version only, no variant picker.",
   "price": 1950.0,
   "list_price": 2100.0,
   "cart_total": 1950.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "price/list: \"Sale Price: $1,950.00 Original Price: $2,100.00\" (page); stock: enabled \"Add To Cart\" (page), product data qtyInStock 25, soldOut false (page source); cart: \"WindSoleil 600-Watt Off-Grid Solar + Wind Hybrid Kit $1,950.00\", \"Subtotal $1,950.00\" (cart page), no discount. No ship date, pre-order or back-order wording on the product page or in the cart. Cart emptied: \"You have nothing in your shopping cart.\"",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock now: Add To Cart works, the cart took one unit at $1,950.00, and the page data says 25 in stock, not sold out. The page loads slowly, and Haiku gave up when it timed out; it rendered in the browser after a longer wait.",
   "read_at": "2026-12-31T07:38:37Z"
  },
  {
   "slug": "wooting-80he",
   "page_product": "Wooting 80HE, Prebuilt, ANSI / Zinc Alloy / White",
   "identity": "match",
   "identity_note": "The product page leads to a configurator (\"Configure and order\"). Prebuilt offers only ANSI, which selects Zinc Alloy / White; the Module path is sold out.",
   "price": 249.99,
   "list_price": null,
   "cart_total": 249.99,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "1 item in back-order · Latest expected at warehouse on 5 Jan 2027.",
    "The order ships once all parts are available.",
    "Expected at warehouse on 5 Jan 2027. Batch: NA-white-1.",
    "Our warehouse is on holiday! Orders placed after 29 December 2026 will ship on 4 January 2027, excluding weekends.",
    "Back-order. Estimated Delivery 8 – 13 January 2027. Expected at Warehouse 05 January 2027"
   ],
   "ships_text": "Jan 5",
   "ships_date": "2027-01-05",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "price: \"Price range $249.99\" (page), \"Current total $249.99\" (configurator); ships: \"1 item in back-order · Latest expected at warehouse on 5 Jan 2027.\" and \"Wooting 80HE - ANSI / Zinc Alloy / White Expected at warehouse on 5 Jan 2027. Batch: NA-white-1.\" (configurator); cart: \"Back-order\", \"Subtotal $249.99\", \"Shipping Cost Free\", \"Total $249.99\", \"Estimated Delivery 8 – 13 January 2027\", \"Expected at Warehouse 05 January 2027\"; region: \"Phoenix, AZ, United States\". Cart emptied: \"It's empty in here!\"",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "ships_text",
     "ships_date"
    ]
   },
   "why": "The configurator and the cart both put this exact keyboard on back-order, expected at the warehouse on 5 January 2027 (batch NA-white-1), so it cannot ship on the 4th. The script used the store-wide holiday notice (\"will ship on 4 January 2027\"), which is really there but is not about this item's stock.",
   "read_at": "2026-12-31T07:49:00Z"
  },
  {
   "slug": "wuben-x2-pro-plus",
   "page_product": "Wuben X2 Pro+ 1500 Lumens Magnetic EDC Flashlight, Black (Red and White light)",
   "identity": "match",
   "identity_note": "The URL opens on the named Black (Red and White light) variant. The White variant is sold out in .js; that does not affect this one.",
   "price": 44.99,
   "list_price": 69.9,
   "cart_total": 44.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Orders ship within 3 business days.",
    "Pre-order shipping dates follow the product page notice."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "price/list: \"Sale price $44,99 Regular price $69,90 SAVE 35%\" (page), .js variant 48631578001648 price 4499, compare_at 6990, available true; stock: \"Add to cart\" (page) and the cart took one unit; cart.js total_price 4499, no discount, USD; shipping: \"Orders ship within 3 business days.\" (page, Fast Shipping). No pre-order notice for this item on the page. Cart cleared, item_count 0.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock now: .js lists the Black variant as available, the cart took one unit at $44.99, and the page says \"Orders ship within 3 business days.\" The pre-order line is general policy text and nothing marks this item as a pre-order. Haiku got a blank page and read nothing.",
   "read_at": "2026-12-31T07:40:13Z"
  },
  {
   "slug": "xebec-snap-stack-bundle-snap-dual-screen-plus-stack-up-mount",
   "page_product": "Xebec Snap Stack Bundle: Snap Dual-Screen (Snap Bracket + Snap Screen 13\"), Snap Stack-Up Mount, Snap Wireless Phone Charger & Mount, Snap Case 13\", The AirStand",
   "identity": "match",
   "identity_note": "No visible variant picker. The six .js variants are named after the variant IDs of the six parts; the Add to Cart button puts those six parts in the cart as separate lines.",
   "price": 784.0,
   "list_price": 884.0,
   "cart_total": 750.0,
   "auto_discounts": [
    {
     "label": "Holiday Sale - Snap Dual-Screen",
     "amount": 99.0,
     "applies_in_cart": true,
     "first_order": false
    },
    {
     "label": "Holiday Sale The AirStand",
     "amount": 10.0,
     "applies_in_cart": true,
     "first_order": false
    },
    {
     "label": "Holiday Sale Snap Case 13",
     "amount": 10.0,
     "applies_in_cart": true,
     "first_order": false
    },
    {
     "label": "Holiday Sale Stack-Up",
     "amount": 10.0,
     "applies_in_cart": true,
     "first_order": false
    },
    {
     "label": "Holiday Sale SnapCharge",
     "amount": 5.0,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "FREE USA SHIPPING",
    "FREE US SHIPPING"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Deals at Xebec",
    "headline": "Save on Xebec monitors and accessories this holiday season.",
    "start": null,
    "end": null,
    "url": null,
    "announced": false,
    "evidence": "\"Holiday Deals at Xebec. Save on Xebec monitors and accessories this holiday season. ... Don't miss out, this sale ends soon.\" (pop-up on the product page)"
   },
   "evidence": "price/list: \"$884 $784 ADD TO CART\" (page; $884 is the base price, $784 the current price); .js price 88400, compare_at 88400, available true, so .js does not carry the $784; cart through the page's own button, protection plan declined: six parts, original 88400, total_price 75000, 13400 off by the \"Holiday Sale\" line discounts, no code; \"Subtotal $750.00\" (cart page). Adding the .js bundle variant directly charges $884.00 with no discount, but the page's button does not do that. No later-ship, pre-order or sold-out wording for this item. Cart cleared, item_count 0.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock now: the page shows a working ADD TO CART, .js says available, and the cart took all six parts with no ship-later notice. Haiku saw a blank page: this one stays blank for many seconds before it renders. The $884.00 the script saw in a cart matches the .js bundle variant added directly; the page price is $784 and the page's own button leads to a $750.00 cart.",
   "read_at": "2026-12-31T08:05:39Z"
  }
 ]
}
```
