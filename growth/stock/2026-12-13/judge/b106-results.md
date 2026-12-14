```json
{
  "items": [
    {
      "slug": "switchbot-smart-video-doorbell-4-3-inch-monitor-included",
      "page_product": "SwitchBot Smart Video Doorbell · Video Doorbell",
      "identity": "match",
      "identity_note": "Opens on Video Doorbell. Its specs list the doorbell and a monitor with a 4.3-inch screen. The Add-on Monitor bundle is a separate choice.",
      "price": 148.98,
      "list_price": null,
      "cart_total": 92.37,
      "auto_discounts": [
        {
          "label": "XMASX38",
          "amount": 56.61,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Estimated delivery: 12/16 – 12/22",
        "Ships from our US warehouse. Serving customers across the United States."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page: “SwitchBot Smart Video Doorbell · Video Doorbell”, “Monitor: 325g”, “Screen Size 4.3 inches”, “Product subtotal (1) $148.98”, “38% OFF — Automatically Applied”, “Add to Cart”, “Estimated delivery: 12/16 – 12/22”. .js: “Video Doorbell”, “price”:14898, “compare_at_price”:null, “available”:true. Cart: “USD”, quantity 1, “XMASX38” 5661 off, final line and total 9237.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "The standard Video Doorbell has a $148.98 subtotal on the page and in .js before the automatic discount brings the cart to $92.37. The script took $147.39 from the discounted “Video Doorbell + Add-on Monitor” bundle, which starts at $219.98.",
      "read_at": "2026-12-13T12:10:08Z"
    },
    {
      "slug": "synology-ds223",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "B&H returned a bot check before the DS223 page loaded.",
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
      "evidence": "Page: HTTP 403 “Just a moment...” Cloudflare bot check. Product, US view and cart unreadable.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "B&H returned a bot check, so I could not verify the script’s “In Stock” claim or determine current stock.",
      "read_at": "2026-12-13T12:10:42Z"
    },
    {
      "slug": "tapo-p400m-matter-outdoor-smart-plug-amazon",
      "page_product": "Matter-Certified IP65 Smart Outdoor Plug, Tapo P400M",
      "identity": "match",
      "identity_note": "Opens on the P400M. The only variant is “Default Title”.",
      "price": 25.99,
      "list_price": 32.99,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "$7 off",
          "amount": 7.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page: “United States (USD $)”, “Matter-Certified IP65 Smart Outdoor Plug, Tapo P400M”, “$25.99”, “$32.99”, “Save 21%”, “$7 off”, “SOLD OUT”. .js: “Default Title”, “price”:2599, “compare_at_price”:3299, “available”:false. Cart skipped.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The P400M buy box says “SOLD OUT” and .js marks the sole variant unavailable, confirming the script. Haiku encountered a rate limit and could not read the status.",
      "read_at": "2026-12-13T12:11:12Z"
    },
    {
      "slug": "tascam-202mkvii",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "Sweetwater returned a bot check before the Tascam page loaded.",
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
      "evidence": "Page: HTTP 403 “Access to this page has been denied” with “px-captcha” bot check. Product, US view and cart unreadable.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "Sweetwater denied access, so I could not verify the script’s “In Stock!” claim or determine current stock.",
      "read_at": "2026-12-13T12:11:20Z"
    },
    {
      "slug": "teac-ad-850-se-cassette-deck-cd-player",
      "page_product": "TEAC AD-850-SE Cassette Deck CD Player - Black",
      "identity": "match",
      "identity_note": "Opens on Black, the only variant in .js. The description confirms USB recording. Silver was not offered on this page.",
      "price": 599.99,
      "list_price": null,
      "cart_total": 599.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "TEAC USA ships to the continental United States (lower 48) only",
        "Shipping calculated at checkout.",
        "Expected Ship Date 3-16-2027",
        "Backorder Now"
      ],
      "ships_text": "Mar 16",
      "ships_date": "2027-03-16",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "TEAC USA page: “TEAC AD-850-SE Cassette Deck CD Player - Black”, “$599.99 USD”, “Expected Ship Date 3-16-2027”, “Backorder Now”. .js: “Black”, “price”:59999, “compare_at_price”:null, “available”:true. Cart: “Type”:“Backorder”, “PROMISE_DATE”:“3-16-2027”, quantity 1, USD 59999, discount 0. The $641.08 cart included a separate $41.09 “Product Warranty Powered by SureBright” line, excluded from the item total.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The loaded buy box says “Backorder Now” and “Expected Ship Date 3-16-2027”, confirmed by the cart, so the script correctly identified delayed fulfillment and March 16. TEAC calls it a backorder, recorded as ships_later, and Haiku’s connection error prevented both reads.",
      "read_at": "2026-12-13T12:14:48Z"
    }
  ]
}
```
