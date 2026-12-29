```json
{
  "items": [
    {
      "slug": "tascam-202mkvii",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "Sweetwater denied access before showing the product.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": null,
      "store_sale": null,
      "evidence": "Page bot check, “Access to this page has been denied” and “Press & Hold to confirm you are a human (and not a bot).”",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "The bot check prevented a stock or cart read, so I could not verify the script’s “In Stock!” claim.",
      "read_at": "2026-12-29T10:40:36Z"
    },
    {
      "slug": "teac-ad-850-se-cassette-deck-cd-player",
      "page_product": "TEAC AD-850-SE Cassette Deck CD Player - Black",
      "identity": "match",
      "identity_note": "Opens on Black, the only variant in the product’s .js response.",
      "price": 599.99,
      "list_price": null,
      "cart_total": 599.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Expected Ship Date 1-4-2027"
      ],
      "ships_text": "Jan 4",
      "ships_date": "2027-01-04",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “TEAC AD-850-SE Cassette Deck CD Player - Black”, “$599.99 USD”, “TEAC USA ships to the continental United States (lower 48) only”, “Expected Ship Date 1-4-2027”, “Backorder Now”. Product .js “Black”, price 59999, compare_at_price null, available true. Cart “TEAC AD-850-SE Cassette Deck CD Player - Black - Black” × 1, final_line_price 59999, discounts [], excluding the separate “Product Warranty Powered by SureBright” line of 4109.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The Black buy box shows “Backorder Now” and “Expected Ship Date 1-4-2027”, confirming the script’s delayed status and January 4 date. Haiku encountered a bot check before seeing the backorder notice.",
      "read_at": "2026-12-29T10:41:22Z"
    },
    {
      "slug": "teac-w-1200-dual-cassette-deck",
      "page_product": "TEAC W-1200 Dual Cassette Deck - Black",
      "identity": "match",
      "identity_note": "Opens on Black, the only variant in the product’s .js response.",
      "price": 599.99,
      "list_price": null,
      "cart_total": 599.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Expected Ship Date 1-4-2027"
      ],
      "ships_text": "Jan 4",
      "ships_date": "2027-01-04",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “TEAC W-1200 Dual Cassette Deck - Black”, “$599.99 USD”, “TEAC USA ships to the continental United States (lower 48) only”, “Expected Ship Date 1-4-2027”, “Backorder Now”. Product .js “Black”, price 59999, compare_at_price null, available true. Cart “TEAC W-1200 Dual Cassette Deck - Black - Black” × 1, final_line_price 59999, discounts [], total_price 59999 USD after removing the separate warranty.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The Black buy box shows “Backorder Now” and “Expected Ship Date 1-4-2027”, confirming the script’s delayed status and January 4 date. Haiku’s “Add to cart” and .js availability showed orderability, but missed the rendered backorder date.",
      "read_at": "2026-12-29T10:42:10Z"
    },
    {
      "slug": "tesmart-hdc202-p23-n",
      "page_product": "HDC202-P23-N Dual 4K60Hz Hybrid KVM Docking Station Kit, 60W, 1 PC & 1 Laptop, US Plug",
      "identity": "match",
      "identity_note": "Opens on CA Plug in United States (USD $). Selected US Plug to verify stock and price.",
      "price": 419.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping · US 3~5 / UK 8~10 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Upgrade Your Setup for 2027",
        "headline": "Save Up to 15%!",
        "start": null,
        "end": null,
        "url": "https://www.tesmart.com/collections/sales",
        "announced": false,
        "evidence": "Upgrade Your Setup for 2027 – Save Up to 15%!"
      },
      "evidence": "Page “HDC202-P23-N”, “United States (USD $)”, “$419.99 USD”, “Free Shipping · US 3~5 / UK 8~10 Business Days”. Selected “US Plug” shows “Out of stock” and “Sold Out - Notify me when it’s available”. Product .js US Plug price 41999, compare_at_price 41999 (no crossed-out price), available false, CA Plug available true.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script’s “In stock” belongs to the default CA Plug. Selecting US Plug changes the buy box to “Out of stock”, and .js confirms available false for that variant.",
      "read_at": "2026-12-29T10:42:59Z"
    },
    {
      "slug": "tesmart-hks201-p23",
      "page_product": "HKS201-P23 2 Port KVM Switch Kit HDMI 4K60Hz with USB 3.0 Docking Station, 2 PCs 1 Monitor, US Plug",
      "identity": "match",
      "identity_note": "Opens on CA Plug in United States (USD $). Selected US Plug to verify stock and price.",
      "price": 129.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "New Year Sale · 10% OFF",
          "amount": null,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping · US 3~5 / UK 8~10 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "New Year Sale",
        "headline": "Save Up to 15%!",
        "start": null,
        "end": null,
        "url": "https://www.tesmart.com/collections/sales",
        "announced": false,
        "evidence": "Upgrade Your Setup for 2027 – Save Up to 15%!"
      },
      "evidence": "Page “2 Port KVM Switch Kit HDMI 4K60Hz with USB 3.0 Docking Station, 2 PCs 1 Monitor”, “United States (USD $)”, “$129.99 USD”, “Free Shipping · US 3~5 / UK 8~10 Business Days”. Selected “US Plug” shows “Out of stock” and “Sold Out - Notify me when it’s available”. Product .js US Plug price 12999, compare_at_price 12999 (no crossed-out price), available false, CA Plug available true. The US option still advertises “New Year Sale · 10% OFF” and “— Auto-applied in cart”. Cart application is advertised only, with no dollar amount verified because the US plug is sold out.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script’s “In stock” belongs to the default CA Plug. Selecting US Plug changes the buy box to “Out of stock”, and .js confirms available false for that variant.",
      "read_at": "2026-12-29T10:43:33Z"
    }
  ]
}
```
