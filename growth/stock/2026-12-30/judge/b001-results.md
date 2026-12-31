```json
{
 "items": [
  {
   "slug": "3dmakerpro-fox-3d-scanner",
   "page_product": "Fox 3D Scanner (single variant, Default Title)",
   "identity": "match",
   "identity_note": "One variant only.",
   "price": 249.0,
   "list_price": null,
   "cart_total": 249.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "13. When will the shipping start, and what method will be used? Shipments are expected to begin in early June from our local warehouses, with delivery taking just 1-2 weeks."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: 'Sale price $249.00', no crossed-out price, 'Add to cart' and 'Buy it now' both enabled. .js: variant 44880909893701 price 24900, compare_at_price 24900, available true. Cart: one Fox 3D Scanner, total 24900 USD, no discount. FAQ 13 (collapsed; opened by clicking): 'Shipments are expected to begin in early June', a launch notice already past.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "Status is in stock: the page has a live Add to cart and Buy it now, .js says available, the cart took one, and there is no pre-order badge or current ship-later line. The script stopped at FAQ 13, whose answer is collapsed; opened, it only gives a stale 'early June' launch date. Not in dispute but changed: both readers had $209.00, while the page, .js and cart all showed $249.00 with no crossed-out price on repeated loads when I read it.",
   "read_at": "2026-12-31T04:58:54Z"
  },
  {
   "slug": "3dmakerpro-toucan-standard",
   "page_product": "Toucan 3D Scanner, Standard selected",
   "identity": "match",
   "identity_note": "Page opens on Standard with the given URL; Premium is the other choice.",
   "price": 1999.0,
   "list_price": null,
   "cart_total": 1999.0,
   "auto_discounts": [],
   "availability": "preorder",
   "ship_words": [
    "Pre-order"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: visible 'Pre-order' badge in the main product block above the price, 'Sale price $1,999.00', no crossed-out price, 'Add to cart' enabled. .js: Standard 43588799135813 price 199900, compare_at_price 199900, available true. Cart: one Toucan 3D Scanner - Standard, total 199900 USD, no discount. No ship date found on the page.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The rendered page shows a visible 'Pre-order' badge in this product's own block, with no ship date. Haiku said the product area had not rendered and relied on .js and the cart, which only show that it can be ordered. Not in dispute but changed: both readers had $1,199.00, while the page, .js and cart all showed $1,999.00 with no crossed-out price when I read it.",
   "read_at": "2026-12-31T04:58:37Z"
  },
  {
   "slug": "4patriots-patriot-power-generator-2200x-plus-200-w-panel",
   "page_product": "Patriot Power Solar Generator 2200X & Solar Panel, 'Generator + Panel' selected (includes a 200-watt panel)",
   "identity": "match",
   "identity_note": "Page opens on Generator + Panel; Generator Only is the other option.",
   "price": 3499.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Free Shipping on Orders Over $149"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: 'OUT OF STOCK' badge, '$3,499', and the main button is 'Notify Me' with no Add to cart. .js: variant 67475550863664 price 349900, compare_at_price null, available false. Not carted because it is sold out. A 'Pre-order' label is in the page source but hidden.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows an 'Out of Stock' badge and a 'Notify Me' button in place of Add to cart, and .js says available false. Haiku's page came up blank, so it had no status; the page loaded normally for me.",
   "read_at": "2026-12-31T04:59:12Z"
  },
  {
   "slug": "70mai-m800",
   "page_product": "70mai Dash Cam 4K M800 with Built-In eMMC, Dual Sony STARVIS 2, Front+Rear Cam selected",
   "identity": "match",
   "identity_note": "Page opens on Front+Rear Cam ($199.99, available). The list names no variant; the other one, Front Cam, is $129.99 (compare-at $189.99) and sold out in .js.",
   "price": 199.99,
   "list_price": null,
   "cart_total": 199.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Shipping calculated at checkout.",
    "Free shipping for orders over $99.",
    "Shipping to the United States: Shipping and delivery is an additional 3-7 days."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: '$199.99', 'Option: Front+Rear Cam', 'Add to cart' enabled. .js: Front+Rear Cam 41573432164398 price 19999, compare_at_price 19999, available true; Front Cam 41573432197166 price 12999, compare_at_price 18999, available false. Cart: one Front+Rear Cam, total 19999 USD, no discount. Shipping lines from the collapsed Shipping & Returns section. 'Buy One get One CPL free: Add the CPLM800 into cart' needs a second item, so it is not an automatic discount on one unit.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The Front+Rear Cam is in stock at $199.99: Add to cart is live, .js says available, and the cart took one. Haiku was blocked by HTTP 429 and had no status. The script's status is right, but its '1 in stock' quote is not this item's: that line sits under the 70mai T800 in the recommendations.",
   "read_at": "2026-12-31T04:58:16Z"
  },
  {
   "slug": "a2z-ev-stellar-nacs-to-j1772",
   "page_product": "NACS Charger to J1772 Vehicle | AC | 80A | The Stellar Adapter (single variant)",
   "identity": "match",
   "identity_note": "One variant only.",
   "price": 103.2,
   "list_price": 129.0,
   "cart_total": 103.2,
   "auto_discounts": [
    {
     "label": "Early Boxing Day — 20% Off Adapters & AC Cords",
     "amount": 25.8,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free shipping within Canada and USA excl. Alaska, Hawaii and US territories",
    "Ships from our US and Canadian warehouses",
    "Holiday closure: Customer service phone lines and email are closed on December 24–25 and December 31–January 1. Shipments will continue."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Boxing Day Deals",
    "headline": "20% off, no code needed",
    "start": "2026-12-20",
    "end": "2026-12-31",
    "url": null,
    "announced": false,
    "evidence": "BOXING DAY DEALS · DEC 20–31 / BOXING DAY DEALS: 20% OFF / No code needed / Boxing Day price applied automatically in your cart. Valid Dec 20–31 on new orders only."
   },
   "evidence": "Page buy box: 'Regular price $129.00 USD', 'Sale price $103.20 USD', 'Boxing Day: you save $25.80 USD', 'Add to Cart' enabled. .js: variant 42163686113480 price 12900, compare_at_price null, available true. Cart: line price 12900, discount 2580 'Early Boxing Day — 20% Off Adapters & AC Cords', total 10320 USD.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "price"
    ]
   },
   "why": "The buy box itself shows 'Sale price $103.20' beside 'Regular price $129.00', so the 20% off is not a cart-only discount, and the cart charges $103.20. The script gave $129.00, which is the regular price on the page and the .js price before the automatic discount. The $103.20 already includes the listed discount, so do not take it off again.",
   "read_at": "2026-12-31T04:57:28Z"
  }
 ]
}
```
