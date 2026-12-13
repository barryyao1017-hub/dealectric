```json
{
  "items": [
    {
      "slug": "macsecor-s6-15-6-inch-triple-screen-extender",
      "page_product": "Macsecor 15.6″ Triple Screen Extender (S6)",
      "identity": "match",
      "identity_note": "The page opens on SKU S6 with no variant picker.",
      "price": 339.00,
      "list_price": 499.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "North America: 2-7 business days",
        "Handling Time: Orders are processed within 1 business day if in stock.",
        "Free Shipping: Available on all orders."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page shows “15.6″ Triple Screen Extender”, “SKU: S6”, “$ USD”, “Original price was: $499.00.”, “Current price is: $339.00.” and “You save: $160.00 (32% Off)”. Shipping Information says “North America: 2-7 business days”. The S6 offer says “http://schema.org/OutOfStock” and there is no purchase form.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The visible “OUT OF STOCK” badges belong to other monitors, but the S6 itself has the WooCommerce class “outofstock” and no Add to Cart form. Haiku reported a connection failure and missed the product’s own stock data.",
      "read_at": "2026-12-13T11:39:48.363Z"
    },
    {
      "slug": "mango-power-e-3533wh",
      "page_product": "Mango Power E (3kW/3.5kWh@120V)",
      "identity": "match",
      "identity_note": "The model picker opens on the standalone Mango Power E, variant 48997674189114.",
      "price": 1499.00,
      "list_price": 4250.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Shipping Notice: Due to high seasonal demand, please allow an additional 1–2 weeks for shipping.",
        "“Please note: The complimentary 30A cable included in this bundle will ship in mid-December.”"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US/USD page shows “Mango Power E”, “3kW/3.5kWh@120V”, “3533Wh”, “$1,499.00”, “$4,250.00”, “SAVE $2,751.00” and “SOLD OUT”. The .js entry for “Mango Power E” has “available”:false. The page mentions “an additional 1–2 weeks for shipping” and a cable that “will ship in mid-December”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The selected base station shows “SOLD OUT” and its .js variant has available false, so the shipping notices do not indicate an open order. The script encountered a proxy error.",
      "read_at": "2026-12-13T11:40:54.805Z"
    },
    {
      "slug": "mango-power-e-expansion-battery",
      "page_product": "Mango Power E Expansion Battery (3.5 kWh)",
      "identity": "match",
      "identity_note": "The expansion battery opens on its only variant, “Default Title” (43724693537082).",
      "price": 1299.00,
      "list_price": 2999.00,
      "cart_total": 1299.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Orders are processed within 1–3 business days; free shipping to the contiguous U.S.; product-specific fees apply to Alaska and Hawaii; for Puerto Rico and nearby regions, contact store@mangopower.com.",
        "Shipping Notice: Due to high seasonal demand, please allow an additional 1–2 weeks for shipping.",
        "“Please note: The complimentary 30A cable included in this bundle will ship in mid-December.”"
      ],
      "ships_text": "additional 1–2 weeks",
      "ships_date": "2026-12-27",
      "waiting_item": "the Mango Power E Expansion Battery",
      "usd_us_store": true,
      "evidence": "US/USD page shows “Mango Power E Expansion Battery”, “$1,299.00”, “$2,999.00”, “SAVE $1,700.00” and “ADD TO CART”. Its .js variant has “available”:true. Cart showed one “Mango Power E Expansion Battery” at $1,299.00, total $1,299.00, “total_discount”:0. Page says “an additional 1–2 weeks for shipping” and the complimentary cable “will ship in mid-December”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The cart accepted one battery and the page announces an additional 1–2 weeks for shipping, with no pre-order label. The two-week estimate reaches Dec 27, later than the cable’s mid-December notice, and the script’s proxy error obscured both availability and timing.",
      "read_at": "2026-12-13T11:41:37.876Z"
    },
    {
      "slug": "mango-power-e-solar-generator-kit-pro",
      "page_product": "Mango Power E Solar Generator Kit Pro (3kW/3.5kwh@120V | 2* 400W Solar Panel)",
      "identity": "match",
      "identity_note": "The supplied URL opens on Solar Generator Kit Pro, variant 52072702411066, with two 400 W panels.",
      "price": 2499.00,
      "list_price": 6648.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Shipping Notice: Due to high seasonal demand, please allow an additional 1–2 weeks for shipping.",
        "“Please note: The complimentary 30A cable included in this bundle will ship in mid-December.”"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US/USD page shows “Solar Generator Kit Pro”, “3kW/3.5kwh@120V | 2* 400W Solar Panel”, “$2,499.00”, “$6,648.00”, “SAVE $4,149.00” and “SOLD OUT”. The .js entry for 52072702411066 has “available”:false. The page mentions “an additional 1–2 weeks for shipping” and a cable that “will ship in mid-December”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The selected two-panel Pro kit shows “SOLD OUT” and its .js variant confirms available false. The script’s proxy tunnel failed before it could read the kit’s status.",
      "read_at": "2026-12-13T11:42:30.179Z"
    },
    {
      "slug": "mango-power-msocket-pro",
      "page_product": "Mango Power mSocket Pro (240V Split Phase)",
      "identity": "match",
      "identity_note": "The page opens on the sole “Default Title” variant (43724684427578) for two Mango Power E units.",
      "price": 249.00,
      "list_price": 299.00,
      "cart_total": 249.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Orders are processed within 1–3 business days; free shipping to the contiguous U.S.; product-specific fees apply to Alaska and Hawaii; for Puerto Rico and nearby regions, contact store@mangopower.com.",
        "“Shipping Notice: This bundle is estimated to ship in mid-December 2026.”"
      ],
      "ships_text": "mid-December",
      "ships_date": "2026-12-15",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US/USD page shows “Mango Power mSocket Pro”, “240V split phase output with 2 Mango Power E”, “$249.00”, “$299.00”, “SAVE $50.00” and “ADD TO CART”. Its .js variant has “available”:true. Cart showed one “Mango Power mSocket Pro” at $249.00, total $249.00, “total_discount”:0. Page says “estimated to ship in mid-December 2026.”",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The cart accepted one mSocket Pro and its buy box estimates shipment in mid-December 2026 (Dec 15), with no pre-order label. The script’s proxy error prevented it from reading both the order status and the shipping notice.",
      "read_at": "2026-12-13T11:43:07.448Z"
    }
  ]
}
```
