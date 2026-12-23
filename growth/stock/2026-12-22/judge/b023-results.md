```json
{
  "items": [
    {
      "slug": "bluetti-apex-300-charger-1-hub-d1",
      "page_product": "BLUETTI Apex 300 Versatile Power Station | 3,840W, 2,764.8Wh (Basic, Apex 300)",
      "identity": "different_variant",
      "identity_note": "The page opens on Apex 300 under Basic. The visible options omit Apex 300+Charger 1+Hub D1, but the URL’s Shopify .js lists that exact bundle as its only variant.",
      "price": 2148,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "BLUETTI US page “Apex 300”, “US$1,699.00” for the base unit, “Apex 300 is currently sold out.” Bundle .js “Apex 300+Charger 1+Hub D1”, “id”:47354230407387, “price”:214800, “compare_at_price”:214800, “available”:false. Page “2–5 Business Days Delivery (Except for pre-sale products)” and “Each unit will be delivered separately.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The bundle’s .js says “available”:false, consistent with the page’s sold-out notice. Haiku saw only the base model and other options after a 429 blocked its variant lookup.",
      "read_at": "2026-12-23T03:11:14Z"
    },
    {
      "slug": "bluetti-apex-300-solarx-4k",
      "page_product": "BLUETTI Apex 300 Versatile Power Station | 3,840W, 2,764.8Wh (Basic, Apex 300)",
      "identity": "different_variant",
      "identity_note": "The page opens on Apex 300 under Basic. The visible options omit Apex 300+SolarX 4K, but the URL’s Shopify .js lists that exact bundle as its only variant.",
      "price": 2299,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "BLUETTI US page “Apex 300”, “US$1,699.00” for the base unit, “Apex 300 is currently sold out.” Bundle .js “Apex 300+SolarX 4K”, “id”:47513125191899, “price”:229900, “compare_at_price”:229900, “available”:false. Page “2–5 Business Days Delivery (Except for pre-sale products)” and “Each unit will be delivered separately.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Shopify marks the exact SolarX 4K bundle unavailable, and the page says “TEMPORARILY OUT OF STOCK”. Haiku left status unknown after the cart check failed despite finding the same unavailable variant.",
      "read_at": "2026-12-23T03:11:48Z"
    },
    {
      "slug": "bluetti-b1210-12v-100ah",
      "page_product": "BLUETTI B1210 Trolling Motor Battery | 12.8 V, 100 Ah",
      "identity": "match",
      "identity_note": "The page opens on the self-heating B1210. Shopify lists variant 47618465923291 as “Default Title”.",
      "price": 249,
      "list_price": null,
      "cart_total": 249,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “BLUETTI B1210 Trolling Motor Battery | 12.8 V, 100 Ah”, “Works in the Cold: Self-heating”, “US$249.00”, “2–5 Business Days Delivery (Except for pre-sale products)”. Product .js “price”:24900, “compare_at_price”:24900, “available”:true. Cart “BLUETTI B1210 LiFePO₄ Battery | 12.8 V, 100 Ah”, “quantity”:1, “final_line_price”:24900, “currency”:“USD”, “total_price”:24900, “total_discount”:0. Removal returned “item_count”:0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock status matches Shopify’s available variant and the one-unit $249 cart with standard delivery. Haiku left status unknown because “Your System” showed “Cash Price US$0.00” and it could not verify the cart.",
      "read_at": "2026-12-23T03:12:25Z"
    },
    {
      "slug": "bluetti-b300k-charger-2",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The B300K + Charger 2 URL opens BLUETTI’s US 404 page with no product or buy box.",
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
      "evidence": "Page title “404 Not Found - BLUETTI US”, body “The page you are looking for cannot be found.” and “Back to homepage”. Shopify “US”, “USD”. Product .js returned HTTP 404 with an empty body.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The B300K + Charger 2 page and .js both returned 404, so the script’s “sold” matches unavailability at this URL only. Haiku’s bot check left status unknown, while the 404 establishes that this link offers no purchase option.",
      "read_at": "2026-12-23T03:12:48Z"
    },
    {
      "slug": "bluetti-b300k-charger-2-dc-hub",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The B300K + Charger 2 + DC Hub URL opens BLUETTI’s US 404 page with no product or buy box.",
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
      "evidence": "Page title “404 Not Found - BLUETTI US”, body “The page you are looking for cannot be found.” and “Back to homepage”. Shopify “US”, “USD”. Product .js returned HTTP 404 with an empty body.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The B300K + Charger 2 + DC Hub page and .js both returned 404, so the script’s “sold” matches unavailability at this URL only. Haiku’s bot check left status unknown, while the 404 establishes that this link offers no purchase option.",
      "read_at": "2026-12-23T03:13:10Z"
    }
  ]
}
```
