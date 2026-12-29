```json
{
  "items": [
    {
      "slug": "powerex-maha-energy-mh-c800s",
      "page_product": "Powerex MH-C800S Charger",
      "identity": "match",
      "identity_note": "The page opens on MH-C800S with no variant picker. The MH-C940 is linked as an updated model.",
      "price": 49.95,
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
      "evidence": "Page shows “Powerex MH-C800S Charger”, “$49.95”, “United States” and “Current Stock:” with no buy button. Product data for “MH-C800S” says “USD”, “\\\"instock\\\":false” and “http://schema.org/OutOfStock”. Cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script stopped at the empty “Current Stock:” label. The MH-C800S has no purchase button, and its own page data explicitly marks it out of stock.",
      "read_at": "2026-12-29T09:39:09Z"
    },
    {
      "slug": "powerex-maha-energy-mh-c801d",
      "page_product": "Powerex MH-C801D Charger",
      "identity": "match",
      "identity_note": "The page opens on MH-C801D with no variant picker. The MH-C980 is linked as an updated model.",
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
      "evidence": "Page shows “Powerex MH-C801D Charger”, “$74.95”, “United States” and “Current Stock:” with no buy button. Product data for “MH-C801D” says “USD”, “\\\"instock\\\":false” and “http://schema.org/OutOfStock”. Cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script stopped at the empty “Current Stock:” label. The MH-C801D has no purchase button, and its own page data explicitly marks it out of stock.",
      "read_at": "2026-12-29T09:39:27Z"
    },
    {
      "slug": "primeweld-tig225x",
      "page_product": "TIG225X AC/DC TIG Welder With Pulse - No TIG Torch Included",
      "identity": "match",
      "identity_note": "The torch picker opens on “No TIG Torch Included”, the base TIG225X.",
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
      "evidence": "US page shows “TIG225X AC/DC TIG Welder With Pulse”, “No TIG Torch Included”, “$849.00” and “ADD TO CART”. The .js variant has “price”:84900, “compare_at_price”:null and “available”:true. Cart showed one “No TIG Torch Included” welder, USD 84900 cents, zero discount. Removed, cart count 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The buy box says “In stock - will take a few days to ship”, and the cart accepted one unit. Haiku treated ordinary handling time as deferred shipping despite the explicit in-stock statement and absence of a preorder or later release date.",
      "read_at": "2026-12-29T09:40:26Z"
    },
    {
      "slug": "protoarc-ek02-wave-keys-ergonomic-keyboard",
      "page_product": "EK02 Wave Keys Ergonomic Keyboard - Black",
      "identity": "match",
      "identity_note": "Black opens selected and is the only variant. The page specifies “2.4G + Dual Bluetooth”.",
      "price": 54.99,
      "list_price": 69.99,
      "cart_total": 54.99,
      "auto_discounts": [
        {
          "label": "Save $15 with our auto-applied coupon.",
          "amount": 15.00,
          "applies_in_cart": false,
          "first_order": false
        },
        {
          "label": "Bulk Discount: 13% off for 10+ pcs • 14% off for 25+ pcs • 15% off for 50+ pcs • 16% off for 100+ pcs",
          "amount": null,
          "applies_in_cart": false,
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
      "evidence": "US page shows “EK02 Wave Keys Ergonomic Keyboard”, “Black”, “In stock”, “Regular price $69.99”, “Save $15 with our auto-applied coupon.” and “Apply Discount”. Bulk offer says “Automatically applied — no inquiry needed.” starting at 10 units. Black .js shows “price”:5499, “compare_at_price”:6999, “available”:true. Cart had one “EK02 Wave Keys Ergonomic Keyboard - Black” at USD $54.99 before and after discounts, “total_discount”:0. Removed, cart count 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": []
      },
      "why": "Haiku took the visible $69.99 regular price as the selling price because the page hides the sale figure and advertises an auto-applied coupon. The Black variant’s .js lists $69.99 as compare-at and $54.99 as price, and the cart charged $54.99 without a click, code or further discount.",
      "read_at": "2026-12-29T09:41:37Z"
    },
    {
      "slug": "protoarc-ekm04-ergonomic-keyboard-numpad-mouse",
      "page_product": "EKM04 Wireless Ergonomic Keyboard Mouse Combo - Black",
      "identity": "match",
      "identity_note": "Black opens selected and is the only variant. The page includes the “separate numeric keypad and mouse”.",
      "price": 65.99,
      "list_price": 79.99,
      "cart_total": 65.99,
      "auto_discounts": [
        {
          "label": "Save $14 with our auto-applied coupon.",
          "amount": 14.00,
          "applies_in_cart": false,
          "first_order": false
        },
        {
          "label": "Bulk Discount: 13% off for 10+ pcs • 14% off for 25+ pcs • 15% off for 50+ pcs • 16% off for 100+ pcs",
          "amount": null,
          "applies_in_cart": false,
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
      "evidence": "US page shows “EKM04 Wireless Ergonomic Keyboard Mouse Combo”, “Black”, “In stock”, “Regular price $79.99”, “Save $14 with our auto-applied coupon.” and “Apply Discount”. Bulk offer says “Automatically applied — no inquiry needed.” starting at 10 units. Black .js shows “price”:6599, “compare_at_price”:7999, “available”:true. Cart had one “EKM04 Wireless Ergonomic Keyboard Mouse Combo - Black” at USD $65.99 before and after discounts, “total_discount”:0. Removed, cart count 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": []
      },
      "why": "Haiku took the visible $79.99 regular price as the selling price because the page hides the sale figure and advertises an auto-applied coupon. The Black variant’s .js lists $79.99 as compare-at and $65.99 as price, and the cart charged $65.99 without a click, code or further discount.",
      "read_at": "2026-12-29T09:42:07Z"
    }
  ]
}
```
