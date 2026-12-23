```json
{
  "items": [
    {
      "slug": "bluetti-elite-400-2x350w-solar-kit",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied URL opens BLUETTI’s US 404 page with no product or variant selector.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": "5%",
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
      "evidence": "Page “404 Not Found - BLUETTI US” and “The page you are looking for cannot be found.” Product .js returned HTTP 404. Footer “Sign up now for 5% off your first order!”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page and product .js both returned 404, confirming the script’s unavailable status for this URL. Haiku’s bot check prevented it from seeing the missing page.",
      "read_at": "2026-12-23T03:33:36Z"
    },
    {
      "slug": "bluetti-pioneer-na",
      "page_product": "BLUETTI Pioneer Na(Sodium) Portable Power Station | 1,500W 900Wh",
      "identity": "match",
      "identity_note": "Opens on the standalone Pioneer Na, variant 47699009143003.",
      "price": 699.00,
      "list_price": null,
      "cart_total": 699.00,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": "5%",
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “BLUETTI Pioneer Na(Sodium) Portable Power Station | 1,500W 900Wh”, “US$699.00”, “2–5 Business Days Delivery (Except for pre-sale products)”. Product .js “Pioneer Na”, “available”:true, “price”:69900, “compare_at_price”:69900. No crossed-out price. Cart “Pioneer Na”, “quantity”:1, “total_price”:69900 USD cents, “total_discount”:0. Footer “Sign up now for 5% off your first order!”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Shopify marked the standalone unit available, the cart accepted one at $699 and the page showed standard delivery with no delay for this option. Haiku’s .js bot check left availability unconfirmed.",
      "read_at": "2026-12-23T03:34:46Z"
    },
    {
      "slug": "bluetti-pioneer-na-100w-solar-kit",
      "page_product": "Pioneer Na+100W",
      "identity": "match",
      "identity_note": "Opens on Pioneer Na+100W, variant 47699993657563, with the 100W panel notice under the selected option.",
      "price": 899.00,
      "list_price": null,
      "cart_total": 899.00,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": "5%",
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately.",
        "*100W Solar Panel ships on January 29."
      ],
      "ships_text": "Jan 29",
      "ships_date": "2027-01-29",
      "waiting_item": "100W Solar Panel",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Pioneer Na+100W”, “US$899.00”, “Each unit will be delivered separately.” Selected card “*100W Solar Panel ships on January 29.” Product .js “available”:true, “price”:89900, “compare_at_price”:89900. No crossed-out price. Cart “Pioneer Na+100W”, “quantity”:1, “total_price”:89900 USD cents, “total_discount”:0. Footer “Sign up now for 5% off your first order!”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The selected kit card says the 100W panel ships January 29, 2027, and Shopify marked the kit available and accepted one at $899. Haiku missed the panel footnote and could not resolve the $0.00 system display after the bot check.",
      "read_at": "2026-12-23T03:35:20Z"
    },
    {
      "slug": "bluetti-pioneer-na-200w-solar-kit",
      "page_product": "Pioneer Na+200W",
      "identity": "match",
      "identity_note": "Opens on Pioneer Na+200W, variant 47699995295963, with the 200W panel notice under the selected option.",
      "price": 1099.00,
      "list_price": null,
      "cart_total": 1099.00,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": "5%",
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately.",
        "*200W panel ships from 1.25"
      ],
      "ships_text": "Jan 25",
      "ships_date": "2027-01-25",
      "waiting_item": "200W panel",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Pioneer Na+200W”, “US$1,099.00”, “Each unit will be delivered separately.” Selected card “*200W panel ships from 1.25” Product .js “available”:true, “price”:109900, “compare_at_price”:109900. No crossed-out price. Cart “Pioneer Na+200W”, “quantity”:1, “total_price”:109900 USD cents, “total_discount”:0. Footer “Sign up now for 5% off your first order!”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The selected kit card gives 1.25 (January 25, 2027) for the 200W panel, and Shopify marked the kit available and accepted one at $1,099. Haiku saw only the separate-delivery tip and could not verify availability from its HTML response.",
      "read_at": "2026-12-23T03:35:55Z"
    },
    {
      "slug": "bluetti-pioneer-na-2x200w-solar-kit",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied URL opens BLUETTI’s US 404 page with no product or variant selector.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": "5%",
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
      "evidence": "Page “404 Not Found - BLUETTI US” and “The page you are looking for cannot be found.” Product .js returned HTTP 404. Footer “Sign up now for 5% off your first order!”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page and product .js both returned 404, confirming the script’s unavailable status for this URL. Haiku’s bot check prevented it from seeing the missing page.",
      "read_at": "2026-12-23T03:36:20Z"
    }
  ]
}
```
