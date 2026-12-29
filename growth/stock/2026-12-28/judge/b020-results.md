```json
{
  "items": [
    {
      "slug": "bluetti-apex-300-b500k-solarx-4k",
      "page_product": "BLUETTI Apex 300 Versatile Power Station | 3,840W, 2,764.8Wh (Apex 300)",
      "identity": "match",
      "identity_note": "The US page opens on the standalone Apex 300. The picker omits the requested bundle, but this URL’s Shopify .js identifies variant 48058769178843 as “Apex 300 + B500K + SolarX 4K”.",
      "price": 3999.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Limited stock available for preorder. Ships in early February.",
        "Apex 300 is available for preorder in limited quantities, with shipping expected in early February.",
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Apex 300” at “US$1,699.00” labels the station alone for preorder. After HTTP 429, .js with the variant query returned “Apex 300 + B500K + SolarX 4K” (id 48058769178843), \"price\":399900, \"compare_at_price\":399900, \"available\":false. No separate crossed-out price. Cart /cart/add.js returned 422, “The product 'Apex 300+B500K+SolarX 4K - Apex 300 + B500K + SolarX 4K' is already sold out.” /cart.js showed USD and zero items.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Shopify marks the exact bundle unavailable, and the cart explicitly says it is sold out. Haiku stopped at the Basic options, which omit this bundle.",
      "read_at": "2026-12-29T06:30:15Z"
    },
    {
      "slug": "bluetti-apex-300-charger-1-hub-d1",
      "page_product": "BLUETTI Apex 300 Versatile Power Station | 3,840W, 2,764.8Wh (Apex 300)",
      "identity": "match",
      "identity_note": "The US page opens on the standalone Apex 300. The picker omits the requested bundle, but this URL’s Shopify .js identifies variant 47354230407387 as “Apex 300+Charger 1+Hub D1”.",
      "price": 2148.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Limited stock available for preorder. Ships in early February.",
        "Apex 300 is available for preorder in limited quantities, with shipping expected in early February.",
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Apex 300” at “US$1,699.00” labels the station alone for preorder. .js returned “Apex 300+Charger 1+Hub D1” (id 47354230407387), \"price\":214800, \"compare_at_price\":214800, \"available\":false. No separate crossed-out price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku saw the default Apex 300 and could not verify the missing Charger 1 + Hub D1 option. The exact bundle’s .js says “available”:false, confirming the script’s sold-out status despite the station’s preorder banner.",
      "read_at": "2026-12-29T06:30:40Z"
    },
    {
      "slug": "bluetti-apex-300-solarx-4k",
      "page_product": "BLUETTI Apex 300 Versatile Power Station | 3,840W, 2,764.8Wh (Apex 300)",
      "identity": "match",
      "identity_note": "The US page opens on the standalone Apex 300. The picker omits the requested bundle, but this URL’s Shopify .js identifies variant 47513125191899 as “Apex 300+SolarX 4K”.",
      "price": 2299.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Limited stock available for preorder. Ships in early February.",
        "Apex 300 is available for preorder in limited quantities, with shipping expected in early February.",
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Apex 300” at “US$1,699.00” labels the station alone for preorder. .js returned “Apex 300+SolarX 4K” (id 47513125191899), \"price\":229900, \"compare_at_price\":229900, \"available\":false. No separate crossed-out price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The SolarX 4K bundle’s .js identifies the requested variant and marks it sold out. Haiku based its unknown status on the Basic picker, which shows other configurations.",
      "read_at": "2026-12-29T06:31:01Z"
    },
    {
      "slug": "bluetti-b300k-charger-2",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The US link for variant 48103718781147 opens BLUETTI’s 404 page with no product or buy box.",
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
      "evidence": "Page title “404 Not Found - BLUETTI US” and message “The page you are looking for cannot be found.” charger-2-b300k2.js also returned HTTP 404.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Both the US page and its .js return 404, so the B300K + Charger 2 bundle cannot be ordered here. The script treated a missing listing as proof of sold-out inventory, while Haiku correctly left stock unknown.",
      "read_at": "2026-12-29T06:31:20Z"
    },
    {
      "slug": "bluetti-b300k-charger-2-dc-hub",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The US link for variant 48103719141595 opens BLUETTI’s 404 page with no product or buy box.",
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
      "evidence": "Page title “404 Not Found - BLUETTI US” and message “The page you are looking for cannot be found.” charger-2-b300k2-dc-hub.js also returned HTTP 404.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Both the US page and its .js return 404, so the B300K + Charger 2 + DC Hub bundle cannot be ordered here. The script treated a missing listing as proof of sold-out inventory, while Haiku correctly left stock unknown.",
      "read_at": "2026-12-29T06:31:40Z"
    }
  ]
}
```
