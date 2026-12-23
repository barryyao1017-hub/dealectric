```json
{
  "items": [
    {
      "slug": "bluetti-elite-200-v2-2x350w-solar-kit",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied URL opens BLUETTI’s US 404 page with no product or variant selector.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "unavailable",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page (HTTP 404) “404 Not Found - BLUETTI US” and “The page you are looking for cannot be found.” Shopify currency “USD”. Product .js also returned HTTP 404. No buy box to cart. Page “Sign up now for 5% off your first order!” No dollar amount shown.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page and product .js both returned 404, confirming the script’s sold status in the sense that the kit cannot be ordered here. Haiku saw a blank page and HTTP 429 and left the status unknown.",
      "read_at": "2026-12-23T03:29:11Z"
    },
    {
      "slug": "bluetti-elite-200-v2-charger-1-200w-solar-kit",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied URL opens BLUETTI’s US 404 page with no product or variant selector.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "unavailable",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page (HTTP 404) “404 Not Found - BLUETTI US” and “The page you are looking for cannot be found.” Shopify currency “USD”. Product .js also returned HTTP 404. No buy box to cart. Page “Sign up now for 5% off your first order!” No dollar amount shown.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page and product .js both returned 404, confirming the script’s sold status in the sense that the kit cannot be ordered here. Haiku saw a bot check and left the status unknown.",
      "read_at": "2026-12-23T03:29:30Z"
    },
    {
      "slug": "bluetti-elite-30-v2-100w-solar-kit",
      "page_product": "Elite 30 V2+100W Solar (Deep Grey)",
      "identity": "match",
      "identity_note": "Opens with Elite 30 V2+100W Solar in Deep Grey selected (variant 47282470027483).",
      "price": 489.99,
      "list_price": null,
      "cart_total": 489.99,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Deep Gray: Ships in early January.",
        "The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST).",
        "Each unit will be delivered separately.",
        "*Solar Charging Cable ships in mid-January.",
        "*100W Solar Panel ships on January 29."
      ],
      "ships_text": "Jan 29",
      "ships_date": "2027-01-29",
      "waiting_item": "100W Solar Panel",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Elite 30 V2+100W Solar” / “Deep Grey”, “US$489.99”, “Buy Now”. Page “Deep Gray: Ships in early January.” Kit card “*Solar Charging Cable ships in mid-January.” and “*100W Solar Panel ships on January 29.” Product .js “Elite 30 V2+100W Solar”, price 48999, compare_at_price 48999, available true. No crossed-out price. Cart “Elite 30 V2+100W Solar - Elite 30 V2+100W Solar” × 1, USD total_price 48999, total_discount 0. Page “Sign up now for 5% off your first order!” No dollar amount shown.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "ships"
        ],
        "script": []
      },
      "why": "Haiku used the station’s early January estimate. The selected kit card lists the cable for mid-January and the panel for January 29, so the script correctly identified the last shipment.",
      "read_at": "2026-12-23T03:31:08Z"
    },
    {
      "slug": "bluetti-elite-300-350w-solar-kit",
      "page_product": "Elite 300 + 350W",
      "identity": "match",
      "identity_note": "Opens with Elite 300 + 350W selected (variant 48309261664475).",
      "price": 1749.00,
      "list_price": null,
      "cart_total": 1749.00,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Orders placed on or after Nov. 30 (PST): Ships starting early February (in order of purchase).",
        "*350W Panel ships on 1.20"
      ],
      "ships_text": "early February",
      "ships_date": "2027-02-05",
      "waiting_item": "Elite 300",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Elite 300 + 350W”, “US$1,749.00”, “Buy Now”. Page “Ships starting early February (in order of purchase).” Kit card “*350W Panel ships on 1.20” Product .js “Elite 300+350W”, price 174900, compare_at_price 174900, available true. No crossed-out price. Cart “Elite 300+350W - Elite 300+350W” × 1, USD total_price 174900, total_discount 0. Page “Sign up now for 5% off your first order!” No dollar amount shown.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The .js variant was available and the cart accepted one kit, confirming the script’s delayed shipping status despite Haiku’s failed .js read. The selected 350W panel ships January 20 and the page gives early February for the station, so the script’s later date governs the kit.",
      "read_at": "2026-12-23T03:31:43Z"
    },
    {
      "slug": "bluetti-elite-300-500w-solar-kit",
      "page_product": "Elite 300 + 500W",
      "identity": "match",
      "identity_note": "Opens with Elite 300 + 500W selected (variant 49004091605211).",
      "price": 2049.00,
      "list_price": null,
      "cart_total": 2049.00,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Orders placed on or after Nov. 30 (PST): Ships starting early February (in order of purchase).",
        "*500W panel ships 1.20"
      ],
      "ships_text": "early February",
      "ships_date": "2027-02-05",
      "waiting_item": "Elite 300",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Elite 300 + 500W”, “US$2,049.00”, “Buy Now”. Page “Ships starting early February (in order of purchase).” Kit card “*500W panel ships 1.20” Product .js “Elite 300+500W”, price 204900, compare_at_price 204900, available true. No crossed-out price. Cart “Elite 300 + 500W - Elite 300+500W” × 1, USD total_price 204900, total_discount 0. Page “Sign up now for 5% off your first order!” No dollar amount shown.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The .js variant was available and the cart accepted one kit, confirming the script’s delayed shipping status despite Haiku’s failed .js read. The selected 500W panel ships January 20 and the page gives early February for the station, so the script’s later date governs the kit.",
      "read_at": "2026-12-23T03:32:15Z"
    }
  ]
}
```
