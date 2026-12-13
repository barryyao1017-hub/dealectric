```json
{
  "items": [
    {
      "slug": "bambu-lab-a1-mini",
      "page_product": "Bambu Lab A1 mini 3D Printer (A1 mini)",
      "identity": "match",
      "identity_note": "Opens on A1 mini Combo. Selected A1 mini without add-ons.",
      "price": 199.00,
      "list_price": 219.00,
      "cart_total": 199.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "BACKORDER",
        "ETD: Ship around January 22, 2027",
        "Ship around January 22, 2027",
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
      ],
      "ships_text": "Jan 22",
      "ships_date": "2027-01-22",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page “United States”, “Bambu Lab A1 mini 3D Printer”, “A1 mini Combo” → “A1 mini”, “$199.00 USD”, crossed-out “Typical Price: $219.00 USD”, “Add to Cart”. Buy box “BACKORDER”, “ETD: Ship around January 22, 2027”. Cart “A1 mini”, “Backorder”, “Ship around January 22, 2027”, “Total: $199.00”, “Checkout 1 item”. Product .js returned HTTP 404 (HTML).",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": [
          "ships"
        ]
      },
      "why": "The standalone A1 mini buy box and cart both show a backorder shipping around January 22, 2027. Haiku missed the selected variant’s status and date, and the script took January 8 from the opening $299 Combo.",
      "read_at": "2026-12-13T10:52:05Z"
    },
    {
      "slug": "bambu-lab-a1-mini-2",
      "page_product": "Bambu Lab A1 mini 3D Printer (A1 mini)",
      "identity": "match",
      "identity_note": "Opens on A1 mini Combo. Selected A1 mini without add-ons.",
      "price": 199.00,
      "list_price": 219.00,
      "cart_total": 199.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "BACKORDER",
        "ETD: Ship around January 22, 2027",
        "Ship around January 22, 2027",
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
      ],
      "ships_text": "Jan 22",
      "ships_date": "2027-01-22",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page “United States”, “Bambu Lab A1 mini 3D Printer”, “A1 mini Combo” → “A1 mini”, “$199.00 USD”, crossed-out “Typical Price: $219.00 USD”, “Add to Cart”. Buy box “BACKORDER”, “ETD: Ship around January 22, 2027”. Cart “A1 mini”, “Backorder”, “Ship around January 22, 2027”, “Total: $199.00”, “Checkout 1 item”. Product .js returned HTTP 404 (HTML).",
      "winner": "script",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": []
      },
      "why": "Selecting A1 mini changes the buy box to $199.00, confirmed in the one-item cart. Haiku read the $299.00 A1 mini Combo that opens by default.",
      "read_at": "2026-12-13T10:52:32Z"
    },
    {
      "slug": "bambu-lab-h2d",
      "page_product": "Bambu Lab H2D (H2D / standard)",
      "identity": "match",
      "identity_note": "Opens on H2D AMS Combo. Selected H2D / standard without add-ons.",
      "price": 1449.00,
      "list_price": 1549.00,
      "cart_total": 1449.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page “United States”, “Bambu Lab H2D”, “H2D AMS Combo” → “H2D”, “$1,449.00 USD”, crossed-out “Typical Price: $1,549.00 USD”, “Add to Cart”. Order Info “Order will be shipped out from the US warehouse within 1-3 business days once it is processed.” Cart “H2D / standard”, “Total: $1,449.00”, “Checkout 1 item”. Product .js returned HTTP 404 (HTML).",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The standard H2D has normal US dispatch in 1-3 business days after processing and no backorder notice. Haiku saw an empty cart, but choosing “No Accessories” and “No Filaments” let me add one standard H2D for $1,449.00.",
      "read_at": "2026-12-13T10:55:45Z"
    },
    {
      "slug": "bambu-lab-h2s",
      "page_product": "Bambu Lab H2S (H2S)",
      "identity": "match",
      "identity_note": "Opens on H2S AMS Combo. Selected H2S without add-ons.",
      "price": 1099.00,
      "list_price": 1199.00,
      "cart_total": 1099.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "BACKORDER",
        "ETD: Ship around December 31, 2026",
        "Ship around December 31, 2026",
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
      ],
      "ships_text": "Dec 31",
      "ships_date": "2026-12-31",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page “United States”, “Bambu Lab H2S”, “H2S AMS Combo” → “H2S”, “$1,099.00 USD”, crossed-out “Typical Price: $1,199.00 USD”, “Add to Cart”. Buy box “BACKORDER”, “ETD: Ship around December 31, 2026”. Cart “H2S”, “Backorder”, “Ship around December 31, 2026”, “Total: $1,099.00”, “Checkout 1 item”. Product .js returned HTTP 404 (HTML).",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The standalone H2S buy box and cart both show a backorder shipping around December 31, 2026. The script’s connection failed before it could read the status or date.",
      "read_at": "2026-12-13T10:53:34Z"
    },
    {
      "slug": "bambu-lab-p1s",
      "page_product": "Bambu Lab P1S 3D Printer (P1S)",
      "identity": "match",
      "identity_note": "Opens on P1S AMS 2 Pro Combo. Selected P1S without add-ons.",
      "price": 349.00,
      "list_price": 399.00,
      "cart_total": 349.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page “United States”, “Bambu Lab P1S 3D Printer”, “P1S AMS 2 Pro Combo” → “P1S”, “$349.00 USD”, crossed-out “Typical Price: $399.00 USD”, “Add to Cart”. Order Info “Order will be shipped out from the US warehouse within 1-3 business days once it is processed.” Cart “P1S”, “Total: $349.00”, “Checkout 1 item”. Product .js returned HTTP 404 (HTML).",
      "winner": "script",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": []
      },
      "why": "The P1S buy box and one-item cart both show $349.00. Haiku took $509.00 from the default P1S AMS 2 Pro Combo.",
      "read_at": "2026-12-13T10:48:07Z"
    }
  ]
}
```
