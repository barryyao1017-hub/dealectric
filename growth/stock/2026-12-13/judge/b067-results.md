```json
{
  "items": [
    {
      "slug": "jackery-homepower-1000-plus-v2",
      "page_product": "Jackery HomePower 1000 Plus v2 — White / HomePower 1000 Plus v2",
      "identity": "match",
      "identity_note": "The link opens on the white standalone unit, variant 44158064427095.",
      "price": 779.00,
      "list_price": null,
      "cart_total": 779.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free Shipping For All Orders"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “White / HomePower 1000 Plus v2”, “$779.00”, “Add to cart” and “Free Shipping For All Orders”. Shopify .js shows price 77900, compare_at_price 77900 and available true. Cart showed “Jackery HomePower 1000 Plus v2 - White / HomePower 1000 Plus v2”, quantity 1, USD 779.00, discount 0. Removed and verified empty.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected white unit was available in .js and the cart accepted one at $779.00 with no delayed shipping notice on the page. Haiku left status unknown because it could not verify the selection or cart.",
      "read_at": "2026-12-13T11:32:46Z"
    },
    {
      "slug": "jackery-homepower-3600-plus-2",
      "page_product": "Jackery HomePower 3600 Plus — HomePower 3600 Plus + SolarSaga 200W x 2",
      "identity": "match",
      "identity_note": "The default has two 200W panels. The requested standalone unit is the BASIC option.",
      "price": 1899.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping For All Orders"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US/USD page opens on “HomePower 3600 Plus + SolarSaga 200W x 2”. The “BASIC” card shows “$1,899.00”, “HomePower 3600 Plus” and “Sold Out”. Shopify .js variant 41939875102807 has price 189900, compare_at_price 189900 and available false. Page says “Free Shipping For All Orders”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The standalone option says “Sold Out” and .js confirms available false. The January preorders concern panel bundles, and the script reported a proxy connection failure.",
      "read_at": "2026-12-13T11:33:14Z"
    },
    {
      "slug": "jackery-solar-generator-homepower-1000-plus-v2-200-w-panel",
      "page_product": "Jackery Solar Generator HomePower 1000 Plus v2 — Black / HomePower 1000 Plus v2 Red Cross Edition",
      "identity": "match",
      "identity_note": "The Red Cross Edition opens by default. The black 200W kit card lists one HomePower 1000 Plus v2 and one SolarSaga 200W.",
      "price": 949.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping For All Orders"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US/USD page shows “Black / HomePower 1000 Plus v2 Red Cross Edition” at “$749.00”. The “HomePower 1000 Plus v2 +SolarSaga 200W” card shows “$949.00”, “Sold Out” and “1 ×SolarSaga 200W”. Shopify .js variant 44179538247767 has price 94900, compare_at_price 94900 and available false. Page says “Free Shipping For All Orders”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "price"
        ]
      },
      "why": "The single-panel 200W option is sold out at $949.00 on both the page and .js. The script’s $749.00 and in-stock status match the default Red Cross Edition, which does not include the panel.",
      "read_at": "2026-12-13T11:33:34Z"
    },
    {
      "slug": "jager-pro-m-i-n-e-live-stream-camera-camera-only",
      "page_product": "M.I.N.E.® Live Stream Camera System — Choose an option",
      "identity": "match",
      "identity_note": "The camera opens without a carrier selected. Both options cost $599.00. I selected AT&T for the cart check.",
      "price": 599.00,
      "list_price": null,
      "cart_total": 652.91,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Enter your address to view shipping options."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page (en-US, Fortson, Georgia) shows “M.I.N.E.® LIVE STREAM CAMERA SYSTEM”, “$599.00” and “Choose an option”. AT&T showed “Only 1 left in stock” and Verizon “Only 2 left in stock”. Cart showed “M.I.N.E.® LIVE STREAM CAMERA SYSTEM - AT&T”, quantity 1, “Subtotal $599.00”, “Tax $53.91”, “Total $652.91” and “Enter your address to view shipping options.” No discount. After removal, “Your cart is currently empty.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The page showed both carriers in stock and the cart accepted one AT&T camera with no delay notice. Haiku reported a proxy failure before it could verify the cart.",
      "read_at": "2026-12-13T11:35:58Z"
    },
    {
      "slug": "jjnsolar-200w-n-type-bifacial-solar-panel",
      "page_product": "JJNSOLAR 200W N-Type Bifacial Solar Panels — 200Wx1",
      "identity": "match",
      "identity_note": "The page opens on 200Wx1, the single panel, despite the 2pcs URL.",
      "price": 149.00,
      "list_price": null,
      "cart_total": 149.00,
      "auto_discounts": [
        {
          "label": "5–9 Panels — VOLUME DEAL",
          "amount": "7% OFF",
          "applies_in_cart": false,
          "first_order": false
        },
        {
          "label": "10+ Panels — BEST VALUE",
          "amount": "10% OFF",
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free Local Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US/USD page shows “200Wx1”, “$149.00”, “Add to cart” and “Free Local Shipping”. Shopify .js variant 52891581448408 shows price 14900, compare_at_price null, available true. Cart showed “200W N-Type Bifacial Solar Panels - 200Wx1”, quantity 1, USD 149.00, discount 0. Removed and verified empty. Page offers “5–9 Panels” at “7% OFF” and “10+ Panels” at “10% OFF” for single-panel variants only. “Discounts are automatically applied at checkout.” The $135.00 member price requires sign-in.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The single panel was available in .js and the cart accepted one at $149.00 with no delay notice. The script reported an interrupted connection and left stock unknown.",
      "read_at": "2026-12-13T11:36:29Z"
    }
  ]
}
```
