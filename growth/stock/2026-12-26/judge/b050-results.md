```json
{
  "items": [
    {
      "slug": "pococo-galaxy-projector",
      "page_product": "POCOCO Galaxy Projector | Star Projector — Blue & Pink",
      "identity": "match",
      "identity_note": "The URL opens on Blue & Pink, variant 44855819632791.",
      "price": 99.99,
      "list_price": 109.99,
      "cart_total": 99.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Shipping：Estimate delivery time: within 7-14 business days from the shipment date. All purchases are free shipping!",
        "Items in your order may ship at different times, depending on availability."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Year-End Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://pococo.com/pages/2026-year-end-sale",
        "announced": false,
        "evidence": "🎁 Year-End Sale 🎁"
      },
      "evidence": "US page in USD shows “POCOCO Galaxy Projector | Star Projector”, “Blue & Pink”, “Sale price $99.99”, “Regular price $109.99” and “Add to cart”. Shipping & Return says “within 7-14 business days from the shipment date”. The page lists “Free gifts with Galaxy Projector” but the cart only contained the projector. Shopify .js shows “Blue & Pink” 9999, compare_at_price 10999, available true. Cart “Blue &amp; Pink” × 1, USD 9999, total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "The script picked up the $76.00 “Christmas Special at Checkout” shown with “Coupon: XMAS26” after the page loaded. Haiku’s $99.99 matches the initial sale price, the selected .js variant and the one-unit cart without a code.",
      "read_at": "2026-12-27T12:21:07Z"
    },
    {
      "slug": "powerex-maha-energy-mh-c801d",
      "page_product": "Powerex MH-C801D Charger",
      "identity": "match",
      "identity_note": "Single MH-C801D model. The “NEW UPDATED CHARGER AVAILABLE” link points to the separate MH-C980.",
      "price": 74.95,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "FREE SHIPPING ON ALL USA ORDERS OVER $50"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page shows “Powerex MH-C801D Charger”, “$74.95”, blank “Current Stock:” and no Add to Cart for the charger. The same product’s metadata reads “http://schema.org/OutOfStock”, “og:availability” = “oos” and “priceCurrency” = “USD”. Banner says “FREE SHIPPING ON ALL USA ORDERS OVER $50”. Sold out, so cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script stopped at the blank “Current Stock:” label. The MH-C801D’s own product metadata says “OutOfStock” and its buy box has no order button, confirming Haiku’s sold-out status.",
      "read_at": "2026-12-27T12:21:45Z"
    },
    {
      "slug": "primeweld-tig225x",
      "page_product": "PrimeWeld TIG225X AC/DC TIG Welder With Pulse — No TIG Torch Included",
      "identity": "match",
      "identity_note": "The torch picker opens on “No TIG Torch Included”, variant 44119047471192.",
      "price": 849.00,
      "list_price": null,
      "cart_total": 849.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "In stock - will take a few days to ship",
        "This item ships FREE",
        "Free standard shipping within the contiguous U.S."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “TIG225X AC/DC TIG Welder With Pulse”, “No TIG Torch Included”, “$849.00”, “In stock - will take a few days to ship”, “ADD TO CART” and “Free standard shipping within the contiguous U.S.” Shopify .js shows “No TIG Torch Included” 84900, compare_at_price null, available true. Cart “No TIG Torch Included” × 1, USD 84900, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The buy box explicitly says “In stock - will take a few days to ship”, .js shows available true and the cart accepted one. Haiku treated a few days of handling as a delayed release, but the store gives no preorder or deferred shipping notice.",
      "read_at": "2026-12-27T12:22:17Z"
    },
    {
      "slug": "protoarc-ek02-wave-keys-ergonomic-keyboard",
      "page_product": "ProtoArc EK02 Wave Keys Ergonomic Keyboard — Black",
      "identity": "match",
      "identity_note": "Black is selected and is the only variant (44613752389721). The description confirms “2.4G + Dual Bluetooth”.",
      "price": 69.99,
      "list_price": null,
      "cart_total": 54.99,
      "auto_discounts": [
        {
          "label": "Save $15 with our auto-applied coupon.",
          "amount": 15.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping on eligible orders of US$19.99 or more",
        "Free shipping is available on qualifying orders. The threshold depends on the delivery destination. U.S. orders arrive within 3–5 business days. Please refer to our Shipping Policy."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “EK02 Wave Keys Ergonomic Keyboard”, “Black”, “Regular price $69.99”, “Save $15 with our auto-applied coupon.”, “In stock” and “Add to cart”. No separate struck-through price. Shipping says “U.S. orders arrive within 3–5 business days.” Shopify .js shows “Black” price 5499, compare_at_price 6999, available true. Cart “EK02 Wave Keys Ergonomic Keyboard - Black” × 1, USD 5499, total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "Haiku’s $69.99 is the only visible buy-box price before the advertised $15 coupon. The script used $54.99, the hidden sale price in the page and the .js price that the cart charged without clicking “Apply Discount” or allocating a separate discount.",
      "read_at": "2026-12-27T12:23:16Z"
    },
    {
      "slug": "protoarc-ekm04-ergonomic-keyboard-numpad-mouse",
      "page_product": "ProtoArc EKM04 Wireless Ergonomic Keyboard Mouse Combo — Black",
      "identity": "match",
      "identity_note": "Black is selected and is the only variant (48426375807065). The description confirms “separate numeric keypad and mouse”.",
      "price": 79.99,
      "list_price": null,
      "cart_total": 65.99,
      "auto_discounts": [
        {
          "label": "Save $14 with our auto-applied coupon.",
          "amount": 14.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping on eligible orders of US$19.99 or more",
        "Free shipping is available on qualifying orders. The threshold depends on the delivery destination. U.S. orders arrive within 3–5 business days. Please refer to our Shipping Policy."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “EKM04 Wireless Ergonomic Keyboard Mouse Combo”, “Black”, “Regular price $79.99”, “Save $14 with our auto-applied coupon.”, “In stock” and “Add to cart”. No separate struck-through price. Shipping says “U.S. orders arrive within 3–5 business days.” Shopify .js shows “Black” price 6599, compare_at_price 7999, available true. Cart “EKM04 Wireless Ergonomic Keyboard Mouse Combo - Black” × 1, USD 6599, total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "Haiku’s $79.99 is the only visible buy-box price before the advertised $14 coupon. The script used $65.99, the hidden sale price in the page and the .js price that the cart charged without clicking “Apply Discount” or allocating a separate discount.",
      "read_at": "2026-12-27T12:23:55Z"
    }
  ]
}
```
