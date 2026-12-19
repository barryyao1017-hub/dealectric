```json
{
  "items": [
    {
      "slug": "dewalt-dxaeps14-jump-starter-with-500-w-inverter",
      "page_product": "DEWALT 2000-Peak Amp Portable Jump Starter with Digital Compressor, USB and AC Power Bank (DXAEPS14)",
      "identity": "match",
      "identity_note": "The selected 2000 peak amp model includes the 500 W AC inverter.",
      "price": 209.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Pickup\nToday\n1 in stock",
        "Delivery\nToday\n214 available"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Home Depot US page, Thomas Rd Store: “Model # DXAEPS14”, “500W AC inverter”, “$209.00”, “Pickup Today 1 in stock”, “Delivery Today 214 available”, “Add to Cart”. The $25 offer requires “opening a new card”. Adding one returned “There was a problem adding your item. Please try again.” Cart: “There’s Nothing in Here Yet”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "After a refresh, the buy box showed same-day pickup and delivery, confirming the script’s in-stock status. Haiku saw the product details before the purchase controls loaded.",
      "read_at": "2026-12-19T12:29:29Z"
    },
    {
      "slug": "ebl-d-10-000-mah-retail-4-pack",
      "page_product": "EBL Rechargeable D Batteries 10000mAh, New Retail Package — Buy 4, Get 4 FREE (Default Title, EB-81412*2)",
      "identity": "match",
      "identity_note": "The description specifies a 4-pack. The only retail offer includes four free batteries with four purchased, with no separate single-pack selector.",
      "price": 49.99,
      "list_price": null,
      "cart_total": 49.99,
      "auto_discounts": [
        {
          "label": "Buy 4, Get 4 FREE",
          "amount": null,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "preorder",
      "ship_words": [
        "Pre-order item. Orders are expected to ship next month, once the product has arrived."
      ],
      "ships_text": "next month",
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page: “United States (USD $)”, “PRE-ORDER”, “4 Pack D cell rechargeable batteries with 10000mAh real capacity”, “Buy 4, Get 4 FREE”, “Sale price $49.99 USD”, “In stock”, “Orders are expected to ship next month, once the product has arrived.” .js: “Default Title”, “EB-81412*2”, price 4999, compare_at_price null, available true. Cart: one “EB-81412*2”, USD 49.99, total_discount 0. The separate “Worry-Free Purchase” line was removed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The title and product description explicitly call this a pre-order despite the generic “In stock” label. Haiku let the promotional pack count obscure the status, and the store gives no specific day next month.",
      "read_at": "2026-12-19T12:30:12Z"
    },
    {
      "slug": "eco-battery-51v-105ah-thru-hole-gen3-battery-bundle-universal",
      "page_product": "Eco Battery 51V 105AH Thru-Hole Battery Bundle / Universal — Standard (B-3182)",
      "identity": "match",
      "identity_note": "The Gen3 model picker opens on Standard. Heated is a separate option.",
      "price": 2674.00,
      "list_price": null,
      "cart_total": 2674.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page: “51V 105AH THRU-HOLE BATTERY BUNDLE / UNIVERSAL”, “51V 105AH THRU-HOLE LIFEPO4 GEN3 BATTERY (MODEL)”, “Standard”, “MSRP: $2,674.00”, “FIND A DEALER”. US/USD .js: “B-3182”, price 267400, compare_at_price null, available true. Cart: “YOUR CART [1]”, “(Model): Standard”, “ESTIMATED TOTAL: $2,674.00”, total_discount 0.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": [
          "status"
        ]
      },
      "why": "Both readers stopped at “FIND A DEALER”, leading Haiku to report sold out and the script to leave stock unknown. Shopify marked Standard available and accepted one unit, which the rendered cart showed at $2,674.00 with an enabled checkout button.",
      "read_at": "2026-12-19T12:30:57Z"
    },
    {
      "slug": "ecoflow-400w-portable",
      "page_product": "EcoFlow 400W Lightweight Portable Solar Panel (MC4-type Connector) — 400W Portable Solar Panel",
      "identity": "match",
      "identity_note": "The supplied path redirects to the Lightweight page. It selects the single “400W Portable Solar Panel” (67907765502025), matching the supplied product name. No specific generation or connector was requested.",
      "price": 699.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Ships late December"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://us.ecoflow.com/pages/holiday-sale",
        "announced": false,
        "evidence": "US page header link “Holiday Sale”."
      },
      "evidence": "US page: “United States (English / $ USD)”, “400W Portable Solar Panel”, “Ships late December”, “Regular price $699.00”, “SOLD OUT” then “Notify Me”. Destination .js: “400W Portable Solar Panel”, price 69900, compare_at_price 69900, available false. No crossed-out price appeared for the single panel.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected single-panel option says “Notify Me” and .js confirms it is sold out, so the late-December label gives no orderable ship date. Haiku treated the redirect as a model mismatch even though the selected option matches the requested 400W Portable.",
      "read_at": "2026-12-19T12:31:31Z"
    },
    {
      "slug": "ecoflow-delta-2-max-solar-generator",
      "page_product": "EcoFlow DELTA 2 Max Solar Generator — With 2 x 100W Rigid Solar Panel",
      "identity": "different_variant",
      "identity_note": "The URL specifies 67868161966153 (With 160W Solar Panel). The page switches to 67914848469065 (With 2 x 100W Rigid Solar Panel) and the visible picker offers only the rigid and flexible 100W kits. The requested 160W kit remains in .js.",
      "price": 1319.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "No Restocks Starting Dec 8."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://us.ecoflow.com/pages/holiday-sale",
        "announced": false,
        "evidence": "US page header link “Holiday Sale”."
      },
      "evidence": "US page: “EcoFlow DELTA 2 Max Solar Generator”, “No Restocks Starting Dec 8.”, “Selection Summary”, “With 2 x 100W Rigid Solar Panel”, “USD $1,369.00”, “Sold Out”. .js: 67868161966153 “With 160W Solar Panel”, price 131900, compare_at_price null, available false. The selected rigid kit is 136900 and every variant is unavailable.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": []
      },
      "why": "The script’s $1,319.00 matches the URL’s 160W variant in .js. Haiku read the $1,369.00 selection summary after the page switched to the two-panel rigid kit.",
      "read_at": "2026-12-19T12:32:07Z"
    }
  ]
}
```
