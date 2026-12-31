```json
{
 "items": [
  {
   "slug": "redtiger-f77",
   "page_product": "F77 STARVIS 2 4K+4K Dual IMX678 Wi‑Fi Dash Cam, 128GB (F77 + Hardwire Kit + 128GB built-in storage)",
   "identity": "match",
   "identity_note": "Opens on the 128GB variant 46209969815787 named in the url; the other choice, 256GB, is marked \"Canada only\".",
   "price": 199.99,
   "list_price": 299.99,
   "cart_total": 190.0,
   "auto_discounts": [
    {
     "label": "New Year Limited-Time Deal",
     "amount": 9.99,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "price/list: page \"Sale price $199.99 USD Regular price $299.99 USD\" (crossed out), .js 128GB price 19999, compare_at 29999, available true; stock: visible, enabled \"Add to cart\", cart took one unit; ship: only \"Free Shipping\", no ship-later or pre-order line; cart: 19999 less 999 \"New Year Limited-Time Deal\" (5%) = 19000. Curl got HTTP 429, so this was read in the browser.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows an enabled Add to cart with no ship-later note, .js lists the 128GB variant as available, and the cart took one unit, so it ships now. Haiku never saw the page: its curl requests got HTTP 429 (I got the same with curl), but the page loads normally in the browser.",
   "read_at": "2026-12-31T06:56:31Z"
  },
  {
   "slug": "renogy-1000w-12v-pure-sine-wave-inverter",
   "page_product": "1000W 12V Pure Sine Wave Inverter (SKU RNG-INVT-1000-12V-P2-US)",
   "identity": "match",
   "identity_note": "Single variant.",
   "price": 175.99,
   "list_price": null,
   "cart_total": 160.16,
   "auto_discounts": [
    {
     "label": "COLDNESS CAMPAIGN SALE: SAVE EXTRA 9% OFF",
     "amount": 15.83,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Estimated delivery: 3-7 business days (remote areas may take longer)."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "price: page \"$175.99\", .js price 17599, compare_at 17599 (equal, nothing crossed out), available true; stock: \"Add to Cart\" and \"Buy Now\" visible and enabled, cart took one unit; ship: page \"Estimated delivery: 3-7 business days\"; cart: 17599 less 1583 \"COLDNESS CAMPAIGN SALE: SAVE EXTRA 9% OFF\" = 16016.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows enabled Add to Cart and Buy Now buttons with \"Estimated delivery: 3-7 business days\", .js says available, and the cart took one unit, so it ships now. Haiku's page load came up blank or incomplete, so it never read the buy box; the page rendered in full for me.",
   "read_at": "2026-12-31T06:57:13Z"
  },
  {
   "slug": "renogy-core-mini-12v-100ah-duoheat",
   "page_product": "Mini Size 12V 100Ah DuoHeat Tech Lithium Iron Phosphate Battery, 1.2 kWh (1x1.2kWh) (SKU RBT12100LFP-H-US)",
   "identity": "match",
   "identity_note": "Opens on the single battery, 1.2 kWh (1x1.2kWh); 2- and 4-battery packs are other options.",
   "price": 356.99,
   "list_price": null,
   "cart_total": 329.99,
   "auto_discounts": [
    {
     "label": "Coldness Campaign Sale: Save Extra $27 OFF",
     "amount": 27.0,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Estimated delivery: 3-7 business days (remote areas may take longer).",
    "Free Shipping with 7-day Delivery"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Winter Power Sale",
    "headline": "Enjoy up to 8% OFF",
    "start": null,
    "end": "2027-01-07",
    "url": null,
    "announced": false,
    "evidence": "page, under the price: \"🔋Winter Power Sale: Enjoy up to 8% OFF — Add to cart to see your final price!\", \"Ends In: 07 D 01 H\". No end date is printed; the end is worked out from the countdown (runs out 2027-01-07 08:00 UTC, midnight Pacific)."
   },
   "evidence": "price: page \"$356.99\", .js 1.2 kWh price 35699, compare_at 35699 (equal, nothing crossed out), available true; stock: \"Add to Cart\" visible and enabled, cart took one unit; ship: page \"Estimated delivery: 3-7 business days\"; discount: page \"1 Pack: $329.99\" and \"Discount auto-applies at checkout\"; cart: 35699 less 2700 \"Coldness Campaign Sale: Save Extra $27 OFF\" = 32999.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "price"
    ]
   },
   "why": "The buy box and .js both show $356.99; $329.99 is what the cart charges after the automatic $27 discount. The script took its price from the promo block's \"1 Pack: $329.99\" line, which is a cart-only price, not the buy-box price.",
   "read_at": "2026-12-31T06:59:20Z"
  },
  {
   "slug": "renogy-e-flex-200w-n-type-portable-solar-panel",
   "page_product": "E.Flex 100/200W N-Type Portable Solar Panel, 200W (SKU RPP200EF-SE-G2-US)",
   "identity": "match",
   "identity_note": "Opens on the 200W variant 43178649354355; the 100W choice is sold out (.js available false).",
   "price": 219.99,
   "list_price": null,
   "cart_total": 219.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated delivery: 3-7 business days (remote areas may take longer).",
    "Free Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "price: page \"$219.99\", .js 200W price 21999, compare_at 21999 (equal, nothing crossed out), available true; stock: \"Add to Cart\" and \"Buy Now\" visible and enabled, cart took one unit; ship: page \"Estimated delivery: 3-7 business days\", no January date or pre-order line shown; the \"is backordered and will ship...\" block is hidden (display none); cart: 21999, no discount.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "With 200W selected the page shows enabled Add to Cart and Buy Now buttons with \"Estimated delivery: 3-7 business days\", and the cart took one unit, so it ships now; the Jan 14 ship date in our record is no longer on the page. Haiku's page stopped at \"Skip to content\" and its cart add hit a bot check, so it read no status; I met no bot check.",
   "read_at": "2026-12-31T07:01:05Z"
  },
  {
   "slug": "renogy-pro-12v-100ah-smart-self-heating-rbt12100lfp-bt-us",
   "page_product": "12V 100Ah Smart Lithium Iron Phosphate Battery w/Bluetooth & Self-heating Function | Pro Series, 1 Pack (SKU RBT12100LFP-BT-US)",
   "identity": "match",
   "identity_note": "Opens on 1 Pack; 2 Pack, 4 Pack and two bundles are other options.",
   "price": 629.99,
   "list_price": null,
   "cart_total": 569.99,
   "auto_discounts": [
    {
     "label": "Coldness Campaign Sale: Save Extra $60 OFF",
     "amount": 60.0,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Estimated delivery: 3-7 business days (remote areas may take longer).",
    "Free Shipping with 7-day Delivery"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Winter Power Sale",
    "headline": "Enjoy up to 10% OFF",
    "start": null,
    "end": "2027-01-07",
    "url": null,
    "announced": false,
    "evidence": "page, under the price: \"🔋Winter Power Sale: Enjoy up to 10% OFF — Add to cart to see your final price!\", \"Ends In: 07 D 01 H\". No end date is printed; the end is worked out from the countdown (runs out 2027-01-07 08:00 UTC, midnight Pacific)."
   },
   "evidence": "price: page \"$629.99\", .js 1 Pack price 62999, compare_at 62999 (equal, nothing crossed out), available true; stock: \"Add to Cart\" and \"Buy Now\" visible and enabled, cart took one unit; ship: page \"Estimated delivery: 3-7 business days\"; discount: page \"1 Pack: $569.99\" and \"Discount auto-applies at checkout\"; cart: 62999 less 6000 \"Coldness Campaign Sale: Save Extra $60 OFF\" = 56999.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": [
     "price"
    ]
   },
   "why": "Status, the only field in disagree: the page shows an enabled Add to Cart with \"Estimated delivery: 3-7 business days\" and the cart took one unit, so the script's \"now\" is right; Haiku's page load came up blank or incomplete. The script's price is wrong, though Haiku gave none to compare: the buy box and .js show $629.99, and $569.99 is the cart-only price from the promo block's \"1 Pack: $569.99\" line.",
   "read_at": "2026-12-31T07:00:17Z"
  }
 ]
}
```
