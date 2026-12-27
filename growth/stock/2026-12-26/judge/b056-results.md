```json
{
  "items": [
    {
      "slug": "samson-q9u",
      "page_product": "Samson Q9U USB/Analog Dynamic Broadcasting Mic, cardiod patte",
      "identity": "match",
      "identity_note": "Part Number Q9U, single Default Title variant.",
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
      "evidence": "US page: “Part Number: Q9U”, “Regular price $249.99”, “Sale price $149.99”, “Usually ships in 5-7 business days”, “Add to Quote”. Product .js: “Default Title”, “available”:true. Cart: “USD”, quantity 1, final_line_price 14999, total_price 14999, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku treated the visible “Add to Quote” button as evidence of a sold-out item. Shopify showed available and accepted one Q9U at $149.99, and the page gives a usual shipping time of 5-7 business days.",
      "read_at": "2026-12-27T12:52:35Z"
    },
    {
      "slug": "samsung-galaxy-tab-s12-ultra-256-gb-wi-fi",
      "page_product": "Galaxy Tab S12 Ultra (14.6\") — 256 GB | 14.6\" | Gray | Wi-Fi",
      "identity": "match",
      "identity_note": "The US page opened on the gray 256 GB Wi-Fi model SM-X940NZAAXAR.",
      "price": 1399.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Get it by Dec. 30"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Samsung USA page: “Galaxy Tab S12 Ultra (14.6\")”, “256 GB | 14.6\" | Gray | Wi-Fi”, “$1,399.99”, “Buy”, “Get it by Dec. 30”. After Buy, Samsung US cart: “Your cart is empty”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The rendered US page offered Buy and showed “Get it by Dec. 30” for the selected tablet, supporting the script’s in-stock reading. Haiku saw a blank page, and my cart stayed empty so I could not verify a total.",
      "read_at": "2026-12-27T12:54:55Z"
    },
    {
      "slug": "samsung-hw-b630f-b-series-3-1-ch",
      "page_product": "B-Series Soundbar HW-B630F 3.1 ch Subwoofer (2025)",
      "identity": "match",
      "identity_note": "Opened on B-Series B630F, HW-B630F/ZA. US delivery options defaulted to 10001.",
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
      "availability": "unavailable",
      "ship_words": [
        "Delivery options for:\n10001\nDelivery\nNot Available\nIn-Store Pickup\nNot Available"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Samsung USA page: “HW-B630F / HW-B630F/ZA”, “$199.99”, “was $329.99”, “Instant Savings - $130.00”, “Total $199.99”. For 10001: “Delivery Not Available”, “In-Store Pickup Not Available”. Buy control: canaddtocart=\"false\".",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page loaded and confirmed the script’s reading that neither delivery nor pickup was available for the B630F at the default ZIP, 10001. Haiku saw a blank page, and the separate “Out of stock” label applies to the B400F.",
      "read_at": "2026-12-27T12:55:28Z"
    },
    {
      "slug": "satco-starfish-s11293r1-4-inch-smart-gimbal-rgb-plus-tunable",
      "page_product": "Satco S11293R1 Starfish - 9 Watt LED Gimbal Downlight - 4 Inch - 2700K-5000K RGB Tunable White - Remote Driver - White Finish",
      "identity": "match",
      "identity_note": "The page opened directly on S11293R1, sold individually.",
      "price": 49.95,
      "list_price": null,
      "cart_total": 49.95,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page: “Part #: S11293R1”, “4 Inch”, “STARFISH Smart Enabled Product”, “RGB, Color-Changing, and Tunable White”, “$49.95 each”, “Sold in multiples of 1”, “Add to Cart”. Cart: “YOUR CART (1 ITEM)”, “SATCO | S11293R1”, “Grand total: $49.95”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The enabled Add to Cart accepted one S11293R1 for $49.95 with no delayed shipping notice. Haiku left stock unknown because it had not verified the cart.",
      "read_at": "2026-12-27T12:56:11Z"
    },
    {
      "slug": "schumacher-sc1353-wheeled-200-a-engine-start",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "Home Depot displayed an error page on the original load and after refresh.",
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
      "evidence": "Home Depot rendered page: “Oops!! Something went wrong. Please refresh page”. HTTP 403: “Access Denied”.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "I saw the same error as Haiku after refreshing. No product details loaded, so I could not verify the script’s stock claim or check the cart.",
      "read_at": "2026-12-27T12:57:27Z"
    }
  ]
}
```
