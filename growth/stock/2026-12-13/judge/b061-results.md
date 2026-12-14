```json
{
  "items": [
    {
      "slug": "google-pixelsnap-charger",
      "page_product": "Google Pixelsnap Charger, Fog, with 1m integrated USB-C® cable",
      "identity": "match",
      "identity_note": "The US page opens on the charger alone and lists Fog as its only color.",
      "price": 39.99,
      "list_price": null,
      "cart_total": 39.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping†",
        "Free delivery: Dec 19 - Dec 22 to 94043",
        "Pick up at Google Store Mountain View on Dec 13"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page “Pixelsnap Charger”, “Fog”, “$39.99”, “Free shipping†”, “Add to cart”. Cart “Cart (1 item)”, “Pixelsnap charger”, “Subtotal $39.99”, “Shipping $0.00”, “Estimated tax $3.90”, “Estimated total $43.89”, “United States”. After removal “Your cart is empty”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page replaced “Loading...” with an active “Add to cart” button. The cart accepted one charger and offered Dec 19–22 delivery, confirming the script’s in-stock reading after Haiku saw the loading state.",
      "read_at": "2026-12-13T11:26:59Z"
    },
    {
      "slug": "gpx-bc112b",
      "page_product": "GPX CD, AM/FM, Line In Boombox - Black (BC112B): Portable Media Player with Built-In Speaker",
      "identity": "match",
      "identity_note": "Target opens on the black BC112B. The red BC232R is a separate recommendation.",
      "price": 26.49,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Shipping\nNot available"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Target page “Ship to 20147”, “Dulles”, “GPX CD, AM/FM, Line In Boombox - Black (BC112B)”, “$26.49”, “When purchased online”, “Shipping” → “Not available”, “Out of stock”, “Notify me when available”. BC112B button “AddToCart.Disabled”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Target’s rendered BC112B buy box says “Out of stock” and shipping is unavailable. Haiku saw the “Add to cart” label before the availability details loaded, but that button is disabled for this model.",
      "read_at": "2026-12-13T11:27:59Z"
    },
    {
      "slug": "growatt-helios-3600",
      "page_product": "Growatt HELIOS 3600 Portable Power Station — HELIOS 3600",
      "identity": "match",
      "identity_note": "The page opens on the standalone HELIOS 3600. The used unit is a separate offer.",
      "price": 1599.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Spend $3,000, Save $100",
          "amount": 100.00,
          "applies_in_cart": false,
          "first_order": false
        },
        {
          "label": "Spend $5,000, Save $300",
          "amount": 300.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "US Local Warehouse, Free Shipping for All products!",
        "FREE SHIPPING"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “HELIOS 3600”, “3686Wh capacity & 3600W power output”, “USD $1,599.00”, “SOLD OUT”, “US Local Warehouse, Free Shipping for All products!”. Product .js 46290652299451 “HELIOS 3600”, price 159900, compare_at_price 159900, available false. No separate crossed-out price. Page banner “Spend $3,000, Save $100 | Spend $5,000, Save $300”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The standalone HELIOS 3600 buy box says “SOLD OUT” and its .js variant has available false. The script reported a worker connection failure before it could determine stock.",
      "read_at": "2026-12-13T11:28:34Z"
    },
    {
      "slug": "growatt-helios-3600-x2-hub",
      "page_product": "Growatt HELIOS 3600 Portable Power Station — HELIOS 3600*2 +Double Voltage Hub",
      "identity": "match",
      "identity_note": "The link opens with “HELIOS 3600*2 +Double Voltage Hub” selected, variant 46387070894267.",
      "price": 2899.00,
      "list_price": 3337.00,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "-$438",
          "amount": 438.00,
          "applies_in_cart": false,
          "first_order": false
        },
        {
          "label": "Spend $3,000, Save $100",
          "amount": 100.00,
          "applies_in_cart": false,
          "first_order": false
        },
        {
          "label": "Spend $5,000, Save $300",
          "amount": 300.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "US Local Warehouse, Free Shipping for All products!",
        "FREE SHIPPING"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Selected option “HELIOS 3600*2 +Double Voltage Hub”, “USD $2,899.00”, “$3,337.00”, “-$438”, “SOLD OUT”. Product .js 46387070894267 price 289900, compare_at_price 333700, available false. Page “US Local Warehouse, Free Shipping for All products!”. Page banner “Spend $3,000, Save $100 | Spend $5,000, Save $300”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The two-station bundle’s buy box has a disabled “SOLD OUT” button, and .js confirms available false for the linked variant. The script reported a proxy connection failure.",
      "read_at": "2026-12-13T11:29:56Z"
    },
    {
      "slug": "growatt-infinity-2000-pro",
      "page_product": "Growatt INFINITY 2000 PRO Portable Power Station — INFINITY 2000 PRO",
      "identity": "match",
      "identity_note": "The default selection is the standalone INFINITY 2000 PRO without panels or an extra battery.",
      "price": 799.00,
      "list_price": null,
      "cart_total": 799.00,
      "auto_discounts": [
        {
          "label": "Spend $3,000, Save $100",
          "amount": 100.00,
          "applies_in_cart": false,
          "first_order": false
        },
        {
          "label": "Spend $5,000, Save $300",
          "amount": 300.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "US Local Warehouse, Free Shipping for All products!",
        "FREE SHIPPING"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “INFINITY 2000 PRO”, “2048Wh capacity &2400W output”, “USD $799.00”, “ADD TO CART”, “US Local Warehouse, Free Shipping for All products!”. Product .js 46404481188027 price 79900, compare_at_price 79900, available true. No separate crossed-out price. Page banner “Spend $3,000, Save $100 | Spend $5,000, Save $300”. Cart “Growatt INFINITY 2000 PRO Portable Power Station - INFINITY 2000 PRO”, quantity 1, USD total_price 79900, total_discount 0. After removal item_count 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The selected INFINITY 2000 PRO shows “ADD TO CART” and .js has available true. The cart accepted one at $799.00 with no discount, while the script reported a worker connection failure.",
      "read_at": "2026-12-13T11:30:41Z"
    }
  ]
}
```
