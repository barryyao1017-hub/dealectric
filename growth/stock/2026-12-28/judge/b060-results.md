```json
{
  "items": [
    {
      "slug": "samson-q9u",
      "page_product": "Samson Q9U USB/Analog Dynamic Broadcasting Mic, cardiod patte (Default Title)",
      "identity": "match",
      "identity_note": "Part Number Q9U. The only Shopify variant is Default Title.",
      "price": 149.99,
      "list_price": 249.99,
      "cart_total": 149.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Usually ships in 5-7 business days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Part Number: Q9U”, “Regular price $249.99”, “Sale price $149.99”, “Usually ships in 5-7 business days”, “Add to Quote”. Shopify US/USD .js “Default Title”, “available”:true, “price”:14999, “compare_at_price”:24999. USD cart Q9U × 1, total 14999 cents, total_discount 0. Removed and verified empty.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku inferred sold out from “Add to Quote” and the lack of a visible cart button. The US variant was available in .js and the cart accepted one at $149.99 with a normal 5-7 business day shipping estimate.",
      "read_at": "2026-12-29T10:04:59Z"
    },
    {
      "slug": "samsung-galaxy-tab-s12-ultra-256-gb-wi-fi",
      "page_product": "Galaxy Tab S12 Ultra (14.6\"), 256 GB, Gray, Wi-Fi",
      "identity": "match",
      "identity_note": "Opens on the requested Gray Wi-Fi tablet, SM-X940NZAAXAR.",
      "price": 1399.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Get it by Dec. 31"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "evidence": "Samsung “USA/ENGLISH” page “Galaxy Tab S12 Ultra (14.6\")”, “256 GB | 14.6\" | Gray | Wi-Fi”, “One-time Payment” $1,399.99, “Buy”, “Get it by Dec. 31”. The Buy control did not add the item. Samsung US cart showed “Your cart is empty” on both checks.",
      "why": "The script's in-stock status matches the enabled Buy button and “Get it by Dec. 31” for Gray, though the delivery estimate has changed since the script's read. Haiku saw the initial page ending at “Connectivity” before the purchase options loaded.",
      "read_at": "2026-12-29T10:09:34Z"
    },
    {
      "slug": "samsung-hw-b630f-b-series-3-1-ch",
      "page_product": "B-Series Soundbar HW-B630F 3.1 ch Subwoofer (2025), HW-B630F/ZA",
      "identity": "match",
      "identity_note": "Opens on B-Series B630F, the 3.1 Ch model.",
      "price": 199.99,
      "list_price": 329.99,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Instant Savings",
          "amount": 130.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "Delivery\nNot Available",
        "In-Store Pickup\nNot Available"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "price"
        ],
        "script": []
      },
      "evidence": "Samsung US page “HW-B630F / HW-B630F/ZA”, “$199.99”, “was $329.99”, “Instant Savings” −$130.00, “Total” $199.99. “Delivery options for: 10001” had disabled “Delivery Not Available” and “In-Store Pickup Not Available” controls. Both Buy controls had canaddtocart=\"false\".",
      "why": "Haiku caught the initial “Enter zip code” screen with the $329.99 list price. After Samsung loaded its default ZIP 10001, both fulfillment options stayed unavailable and the total dropped to $199.99 with $130 in instant savings, confirming both script fields.",
      "read_at": "2026-12-29T10:10:12Z"
    },
    {
      "slug": "schumacher-sc1353-wheeled-200-a-engine-start",
      "page_product": "Schumacher Electric Wheeled Automatic 6A Car Battery Charger/200A Engine Start, Maintainer, 40A Boost, 6V/12V Sport, Auto, Marine Batteries (200 A)",
      "identity": "match",
      "identity_note": "Model SC1353, Internet # 337814664, opens with 200 A selected.",
      "price": 163.79,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Ship to Store\nJan 5 - Jan 8\n20 ready to ship\n\nFREE",
        "Delivery\nTomorrow\n20 available\n\nFREE"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "evidence": "Home Depot page “Model # SC1353”, “Amperage (A)” 200 A, “$163.79”, “Delivering to 85018”, “Delivery Tomorrow 20 available”, “Add to Cart”. One unit, no protection plan. Cart dialog “There was a problem adding your item. Please try again.” Cart page “There’s Nothing in Here Yet”.",
      "why": "Haiku's “Access Denied” also appeared with curl, but the rendered US page showed “Delivery Tomorrow” and “20 available” for the 200 A charger. The cart reported a generic add error without a stock warning.",
      "read_at": "2026-12-29T10:12:40Z"
    },
    {
      "slug": "sigineer-hp10024d-10000w-24v-120-240v-split-phase-inverter",
      "page_product": "10000 Watt Inverter Charger 24V Dc to Ac 120V 240V Pure Sine Wave Power 150A Battery Charger (HP10024D)",
      "identity": "match",
      "identity_note": "HP10024D, 24 V to 120/240 V split phase. No variant picker.",
      "price": 3299.00,
      "list_price": null,
      "cart_total": 3399.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "In Stock in the USA – Free Shipping Nationwide.",
        "Available on backorder",
        "Back In Stock In California on Jan 15th 2027. Estimated time of Delivery: 5-10 work days by freight.",
        "Shipping options will be updated during checkout."
      ],
      "ships_text": "Jan 15",
      "ships_date": "2027-01-15",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "winner": "script",
      "wrong": {
        "haiku": [
          "ships"
        ],
        "script": []
      },
      "evidence": "Page “Model #: HP10024D”, “$3,299.00”, “In Stock in the USA – Free Shipping Nationwide.” Both buy box and cart line “Available on backorder”, “Back In Stock In California on Jan 15th 2027. Estimated time of Delivery: 5-10 work days by freight.” Cart quantity 1, “SUBTOTAL $3,299.00”, “Flat Rate: $100.00”, “TOTAL $3,399.00”. After removal “Your cart is currently empty.”",
      "why": "Both the buy box and the cart's “Delivery Time” give Jan 15, 2027 as the California restock date for this backorder, the best available shipping estimate. Haiku quoted the date but left it out of the shipping fields, and the 5-10 work days refer to freight delivery.",
      "read_at": "2026-12-29T10:13:35Z"
    }
  ]
}
```
