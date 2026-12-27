```json
{
  "items": [
    {
      "slug": "mobile-pixels-duex-plus-ds",
      "page_product": "Duex DS Series — Duex Plus DS - 13.3-inch",
      "identity": "match",
      "identity_note": "The URL selects the 13.3-inch Plus DS, variant 42717917904962.",
      "price": 183.99,
      "list_price": 259.99,
      "cart_total": 183.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free US Shipping · Canada free over $200 CAD"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "New Year, New Workspace",
        "headline": "Save Up to 60%!",
        "start": null,
        "end": null,
        "url": "https://www.mobilepixels.us/pages/sale",
        "announced": false,
        "evidence": "✨ New Year, New Workspace – Save Up to 60%!"
      },
      "evidence": "US page shows “Duex Plus DS - 13.3-inch”, “$183.99 USD”, “Regular price” $259.99 USD and “Add to cart”. Product .js shows “available”: true. Cart shows “Duex DS Series - Duex Plus DS - 13.3-inch”, quantity 1, total_price 18399 USD, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku encountered a bot check. The selected variant was available in .js and the cart accepted one, with no delay or preorder notice on the page.",
      "read_at": "2026-12-27T12:06:39Z"
    },
    {
      "slug": "mobile-pixels-trio-3-pro",
      "page_product": "Trio 3 Pro (1400p)",
      "identity": "match",
      "identity_note": "The only variant is Trio 3 Pro (1400p), with two 14.1-inch displays.",
      "price": 407.99,
      "list_price": 599.99,
      "cart_total": 407.99,
      "auto_discounts": [],
      "availability": "preorder",
      "ship_words": [
        "Expected to ship at the end of December",
        "Pre-Order",
        "Free US Shipping · Canada free over $200 CAD"
      ],
      "ships_text": "end of December",
      "ships_date": "2026-12-31",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "New Year, New Workspace",
        "headline": "Save Up to 60%!",
        "start": null,
        "end": null,
        "url": "https://www.mobilepixels.us/pages/sale",
        "announced": false,
        "evidence": "✨ New Year, New Workspace – Save Up to 60%!"
      },
      "evidence": "US page shows “Trio 3 Pro”, “Two 14.1-inch 1400p QHD displays”, “$407.99 USD”, “Regular price” $599.99 USD, “Expected to ship at the end of December” and “Pre-Order”. Product .js shows “Trio 3 Pro (1400p)” available. Cart shows “TRIO 3 PRO - Trio 3 Pro (1400p)”, quantity 1, total_price 40799 USD, total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The buy box says “Expected to ship at the end of December”, which supports Haiku’s wording and a month-end estimate of Dec 31. The script converted that to “late December” and assigned Dec 25, already past on Dec 27.",
      "read_at": "2026-12-27T12:07:05Z"
    },
    {
      "slug": "monsgeek-fun60-ultra",
      "page_product": "FUN60 Ultra — USB-C Wired (ANSI), Shine-through PBT-SP (Black), Not Supported (HE Sensor)",
      "identity": "match",
      "identity_note": "The page opens on the black wired ANSI configuration with an HE sensor and no MagMech support.",
      "price": 69.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page shows “USD”, “FUN60 Ultra” and the selected “USB-C Wired (ANSI)”, “Shine-through PBT-SP (Black)”, “Not Supported (HE Sensor)”. The buy box reads “Out of Stock”, “$69.99”, “Unavailable”. All 11 product variations have “is_in_stock” set to false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected $69.99 configuration shows “Out of Stock” and “Unavailable”, matching the script. Haiku timed out before the configuration rendered and saw only the price range.",
      "read_at": "2026-12-27T12:07:55Z"
    },
    {
      "slug": "monsgeek-m1-v5-tmr",
      "page_product": "M1 V5 TMR Fully Assembled — *New Black Gradient (US-ANSI), Akko AstroAim Magnetic Switch",
      "identity": "match",
      "identity_note": "The page opens on the New Black Gradient US-ANSI layout with Akko AstroAim switches.",
      "price": 149.99,
      "list_price": null,
      "cart_total": 149.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "The version shipping from September 24 has several changes, including 0.005 mm precision, a larger 10,000 mAh battery, and an updated USB-C charging port, among others."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Apply at checkout for an EXTRA $10 OFF",
        "start": null,
        "end": null,
        "url": null,
        "announced": false,
        "evidence": "“ON CHRISTMAS SALE ITEMS” “ENDS IN 04 DAYS : 19 HRS : 51 MIN” “Apply at checkout for an EXTRA $10 OFF”"
      },
      "evidence": "USD page shows “M1 V5 TMR Fully Assembled”, “In Stock” and “$149.99”. Cart shows “*New Black Gradient (US-ANSI) Akko AstroAim Magnetic Switch”, quantity 1, “Subtotal $149.99”. Removing optional “Xcotton Shipping-Protection $3.00” changed the total from $152.99 to “Total $149.99”. The Christmas offer requires a code. September 24 identifies the hardware revision.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected New Black Gradient keyboard showed “In Stock” and the cart accepted one. Haiku’s page failed to load, and the out-of-stock note on the page concerns the transparent models.",
      "read_at": "2026-12-27T12:08:59Z"
    },
    {
      "slug": "mova-lidax-ultra-1000",
      "page_product": "MOVA LIDAX Ultra 1000 Lawn Mower | 0.25 acre",
      "identity": "match",
      "identity_note": "The URL opens the 0.25-acre Ultra 1000, the sole Shopify variant (47255944626412, Default Title).",
      "price": 1299.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Shipping calculated at checkout.",
        "Free Shipping Via FedEx",
        "Ship in 2-7 Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "MOVA US page shows “MOVA LIDAX Ultra 1000 Lawn Mower | 0.25 acre”, “Wire-free setup and auto mapping with 3D LiDAR and AI vision”, “Regular price” $1,299.00, “Sold out” and “Notify Me”. US/USD .js variant 47255944626412 shows “price”: 129900, “compare_at_price”: null, “available”: false. “Ship in 2-7 Days” is a general shipping benefit.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The rendered buy box says “Sold out” and “Notify Me”, confirming the script’s reading of the unavailable variant. Haiku saw only the navigation and banner before the buy box loaded.",
      "read_at": "2026-12-27T12:09:59Z"
    }
  ]
}
```
