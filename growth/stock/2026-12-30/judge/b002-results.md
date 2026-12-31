```json
{
 "items": [
  {
   "slug": "acopower-100w-portable-solar-panel-kit-foldable-suitcase",
   "page_product": "ACOPower 100w 12v Portable Solar Panel Kit, Foldable Mono Suitcase, ProteusX Waterproof 20A Charge Controller (SKU HY-PTK-100WPX20A)",
   "identity": "match",
   "identity_note": "Single variant (Default Title); no picker.",
   "price": 189.0,
   "list_price": null,
   "cart_total": 189.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"$ 189.00\", active \"Add To Cart\", no crossed-out price and no stock, pre-order or ship notice. .js: price 18900, compare_at_price null, available true. Cart: /cart/add.js 200, total_price 18900 USD, total_discount 0; then emptied (0 items).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The store sells it now: .js has the only variant available, Add To Cart is active and the cart took one unit at $189.00, with no pre-order or ship-later note on the page. Haiku was stopped by HTTP 429 on curl and never read the store; the page loads in the browser.",
   "read_at": "2026-12-31T04:55:36Z"
  },
  {
   "slug": "aims-power-picoglf4024240sul-4000w-24v-120-240v-split-phase-ul",
   "page_product": "PICOGLF4024240SUL - 4000 Watt Pure Sine Inverter Charger 24Vdc / 120Vac Output Listed To (SKU PICOGLF4024240SUL)",
   "identity": "match",
   "identity_note": "Single variant (Default Title). The title says 120Vac, but the SKU matches and the description says \"Split phase 120/240Vac output\" and \"Listed to UL 458, 1741, 1012 and CSA 22.2\".",
   "price": 1520.0,
   "list_price": null,
   "cart_total": 1520.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "SPECIAL ORDER - NORMALLY SHIPS IN 3-4 WEEKS",
    "Most orders ship same day!",
    "Most items are ready ship immediately. Delivery in 2 to 3 business days!"
   ],
   "ships_text": "3-4 weeks",
   "ships_date": "2027-01-27",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"SPECIAL ORDER - NORMALLY SHIPS IN 3-4 WEEKS\" in the buy box under the title (visible); \"Regular price $1,520.00\", none crossed out; active \"Add to Cart\". The \"Most orders ship same day!\" and \"Most items...\" lines are store-wide. .js: price 152000, compare_at_price 0, available true. Cart: total_price 152000 USD, total_discount 0; then emptied (0 items). ships_date is today (2026-12-30) plus the longest figure, 4 weeks.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "ships"
    ]
   },
   "why": "The buy box shows \"SPECIAL ORDER - NORMALLY SHIPS IN 3-4 WEEKS\", so the ship wait is 3-4 weeks (2027-01-27 at the longest), as Haiku has it. The script quoted the same line but left the ship fields empty because it gives no calendar date; the brief says to record the store's own wait.",
   "read_at": "2026-12-31T04:57:53Z"
  },
  {
   "slug": "aims-power-picoglf60w48v240vs-6000-w-inverter-charger",
   "page_product": "AIMS Power 6000 Watt Pure Sine Inverter Charger 48Vdc / 240Vac Input & 120/240Vac Split Phase Output (SKU PICOGLF60W48V240VS)",
   "identity": "match",
   "identity_note": "Simple product, no variant picker. WooCommerce store, so there is no .js.",
   "price": 2248.86,
   "list_price": null,
   "cart_total": 2248.86,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"$2,248.86\", \"SKU: PICOGLF60W48V240VS\", active \"ADD TO CART\", no stock or ship notice in the buy box. Page source for this product: class \"instock\", product:availability \"in stock\", schema.org InStock. Cart (/irus-cart/): one unit, \"Subtotal $2,248.86\", \"Total $2,248.86\" before tax and shipping, no discount; then removed (0 items).",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": [
     "status"
    ]
   },
   "why": "It is in stock: Add to Cart is active, the product's own data says instock, and the cart took one unit at $2,248.86. The script's \"OUT OF STOCK\" line is in the RELATED PRODUCTS strip and belongs to the Aims 600 Watt PICOGLF6W12V120V; Haiku's page timed out or came up blank, so it had no answer.",
   "read_at": "2026-12-31T05:04:19Z"
  },
  {
   "slug": "aiper-ecosurfer-s2-solar-pool-skimmer",
   "page_product": "Aiper EcoSurfer S2 Cordless Robotic Pool Skimmer",
   "identity": "match",
   "identity_note": "Single product; the bundles on the page are separate offers. Not a Shopify storefront: <page path>.js returns an HTML page.",
   "price": 339.99,
   "list_price": 399.99,
   "cart_total": 339.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Delivery Date: Dec 31 - Jan 3"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page (United States, English / $ USD): \"$339.99 / $399.99 Save $60.00\", \"Add to cart\", \"Estimated Delivery Date: Dec 31 - Jan 3\". Cart drawer: \"In Stock\", one unit at $339.99. The drawer's total reads $348.49 because the store adds its own $8.50 \"Worry-Free Delivery\" (Seel) protection, which is not the item and is left out of cart_total. No automatic discount. Then removed (cart list empty).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "It can be ordered now: the cart drawer took one unit and labels it \"In Stock\" at $339.99, and the page gives delivery Dec 31 - Jan 3 with no pre-order note. The Add to cart button does nothing until the page's scripts finish loading (over 15 seconds in my tabs); my own early clicks also left the count at 0, which is probably what happened to Haiku.",
   "read_at": "2026-12-31T05:01:46Z"
  },
  {
   "slug": "allpowers-r2500-v2-sf200-solar-kit",
   "page_product": "ALLPOWERS R2500 V2 + 200W Solar Panel | 2500W Solar Generator Kit - R2500 v2 + 1 x SF200 Foldable Panel",
   "identity": "match",
   "identity_note": "The URL's variant 48908282364057 is \"R2500 v2 + 1 x SF200 Foldable Panel\", and the page opens on it at $898.05.",
   "price": 898.05,
   "list_price": 1799.0,
   "cart_total": 853.15,
   "auto_discounts": [
    {
     "label": "Welcome Offer – 5% Off Your First Order",
     "amount": 44.9,
     "applies_in_cart": true,
     "first_order": true
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Local delivery, 3-5 days delivery",
    "Note: If you buy the solar panel and R2500 power station ,they will be shipped separately."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"Sale price $898.05 USD, Regular price $1,799.00 USD, Save 50%\", active \"Add to cart\", no pre-order label on the kit's own option. .js: variant 48908282364057 price 89805, compare_at_price 179900, available true. Page data for this variant: preorderEnabled false, inventoryQuantity 30, dispatchStart 2026-12-22 (past). Cart: original 89805, \"Welcome Offer – 5% Off Your First Order\" 4490 off, total_price 85315 USD; then emptied (0 items).",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The kit is orderable now: its option carries no pre-order label, the store's data for this variant has preorderEnabled false with 30 in stock, and the cart took it. The script's \"PRE-ORDER · Estimated dispatch from Nov 9, 2026\" is real and visible, but it sits under the separately sold SF200 panel in Recommended Add-ons, and its date has passed.",
   "read_at": "2026-12-31T04:56:53Z"
  }
 ]
}
```
