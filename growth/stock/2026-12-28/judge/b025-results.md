```json
{
  "items": [
    {
      "slug": "bluetti-elite-30-v2-100w-solar-kit",
      "page_product": "Elite 30 V2+100W Solar, Deep Grey",
      "identity": "match",
      "identity_note": "Opens on Deep Grey with the 100W Solar kit selected.",
      "price": 489.99,
      "list_price": null,
      "cart_total": 489.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Deep Gray: Ships in mid-February.",
        "The Elite 30 V2 (Deep Gray) is expected to ship in mid-February for orders placed on or after Dec. 27 (PST).",
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately.",
        "*Solar Charging Cable ships in mid-January.",
        "*100W Solar Panel ships on January 29."
      ],
      "ships_text": "mid-February",
      "ships_date": "2027-02-15",
      "waiting_item": "the Elite 30 V2 power station (Deep Gray)",
      "usd_us_store": true,
      "store_sale": null,
      "winner": "neither",
      "wrong": {
        "haiku": [
          "ships"
        ],
        "script": [
          "ships"
        ]
      },
      "why": "The page says the Deep Gray station ships in mid-February for orders placed on or after December 27, later than both the cable and panel. The script used the panel’s January 29 date, and Haiku’s early January date now applies only to Light Gray.",
      "evidence": "US page “Elite 30 V2+100W Solar”, “Deep Grey”, “US$489.99”, “Buy Now”. Page “Deep Gray: Ships in mid-February.” Kit card “*Solar Charging Cable ships in mid-January.” and “*100W Solar Panel ships on January 29.” Shopify .js “price” and “compare_at_price” both 48999, “available” true. Cart “quantity” 1, USD “total_price” 48999, “total_discount” 0.",
      "read_at": "2026-12-29T06:53:02Z"
    },
    {
      "slug": "bluetti-elite-30-v2-60w-solar-kit",
      "page_product": "Elite 30 V2+60W Solar, Deep Grey",
      "identity": "match",
      "identity_note": "Opens on Deep Grey with the 60W Solar kit selected.",
      "price": 399.99,
      "list_price": null,
      "cart_total": 399.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Deep Gray: Ships in mid-February.",
        "The Elite 30 V2 (Deep Gray) is expected to ship in mid-February for orders placed on or after Dec. 27 (PST).",
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately."
      ],
      "ships_text": "mid-February",
      "ships_date": "2027-02-15",
      "waiting_item": "the Elite 30 V2 power station (Deep Gray)",
      "usd_us_store": true,
      "store_sale": null,
      "winner": "script",
      "wrong": {
        "haiku": [
          "ships"
        ],
        "script": []
      },
      "why": "The page says Deep Gray ships in mid-February for orders placed on or after December 27, matching the script. Haiku’s early January date now appears only for Light Gray.",
      "evidence": "US page “Elite 30 V2+60W Solar”, “Deep Grey”, “US$399.99”, “Buy Now”. Page “Deep Gray: Ships in mid-February.” Shopify .js “price” and “compare_at_price” both 39999, “available” true. Cart “quantity” 1, USD “total_price” 39999, “total_discount” 0.",
      "read_at": "2026-12-29T06:53:40Z"
    },
    {
      "slug": "bluetti-elite-400-2x350w-solar-kit",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied URL opens BLUETTI’s US 404 page. No product or variant is offered.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unavailable",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page title “404 Not Found - BLUETTI US” and message “The page you are looking for cannot be found.” Shopify country “US”, currency “USD”. Product .js also returned HTTP 404. No buy box to cart.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly identified the missing page and left stock unknown. The script interpreted the 404 as sold out, but neither the page nor .js shows a stock status.",
      "read_at": "2026-12-29T06:54:00Z"
    },
    {
      "slug": "bluetti-pioneer-na-100w-solar-kit",
      "page_product": "Pioneer Na+100W",
      "identity": "match",
      "identity_note": "Opens on the Pioneer Na+100W solar kit.",
      "price": 899.00,
      "list_price": null,
      "cart_total": 899.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately.",
        "*100W Solar Panel ships on January 29."
      ],
      "ships_text": "Jan 29",
      "ships_date": "2027-01-29",
      "waiting_item": "the 100 W solar panel",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Pioneer Na+100W”, “US$899.00”, “Buy Now”. Selected kit card “*100W Solar Panel ships on January 29.” Shopify .js “price” and “compare_at_price” both 89900, “available” true. Cart “quantity” 1, USD “total_price” 89900, “total_discount” 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The cart accepted one kit, and the selected card says the 100 W panel ships January 29, confirming the script’s delayed status and date. Haiku reported a cart block and quoted only the general delivery estimate.",
      "read_at": "2026-12-29T06:54:38Z"
    },
    {
      "slug": "bluetti-pioneer-na-200w-solar-kit",
      "page_product": "Pioneer Na+200W",
      "identity": "match",
      "identity_note": "Opens on the Pioneer Na+200W solar kit.",
      "price": 1099.00,
      "list_price": null,
      "cart_total": 1099.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately.",
        "*200W panel ships from 1.25"
      ],
      "ships_text": "Jan 25",
      "ships_date": "2027-01-25",
      "waiting_item": "the 200 W solar panel",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Pioneer Na+200W”, “US$1,099.00”, “Buy Now”. Selected kit card “*200W panel ships from 1.25” Shopify .js “price” and “compare_at_price” both 109900, “available” true. Cart “quantity” 1, USD “total_price” 109900, “total_discount” 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "Shopify and the cart confirm the kit can be ordered, and its selected card says the 200 W panel ships from January 25. Haiku relied on the general delivery estimate and missed the panel’s later date.",
      "read_at": "2026-12-29T06:55:04Z"
    }
  ]
}
```
