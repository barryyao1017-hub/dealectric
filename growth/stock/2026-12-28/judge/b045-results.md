```json
{
  "items": [
    {
      "slug": "kf-concept-nd64-nano-x-67mm",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "The store displayed a bot check before showing the product or US region.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": false,
      "store_sale": null,
      "evidence": "HTTP 403. Page bot check showed “Verifying your connection...” and “No activity detected. Please tap the button below.” No product or cart details were visible.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "The bot check also stopped Haiku. I could not verify the script’s “In Stock” claim or determine availability.",
      "read_at": "2026-12-29T08:47:51.521Z"
    },
    {
      "slug": "kingbull-hunter-2-0s",
      "page_product": "Kingbull Hunter 2.0S | Mountain Fat Tire Electric Bike — Black / Ebike Only",
      "identity": "match",
      "identity_note": "The page opens on Black / Ebike Only (51743106433306), the single bike.",
      "price": 949.00,
      "list_price": 1399.00,
      "cart_total": 949.00,
      "auto_discounts": [
        {
          "label": "SAVE $450",
          "amount": 450.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free Shipping",
        "Ships from U.S. warehouse within 2 business days (excluding pre-sale items)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "New Year Sale",
        "headline": "Save up to $1,150!",
        "start": null,
        "end": null,
        "url": "https://www.kingbullbike.com/pages/christmas-sales",
        "announced": false,
        "evidence": "“🎉 New Year Sale” and “🎉 Ride Into a Brighter 2027. Save up to $1,150! Shop Now →”"
      },
      "evidence": "US page “Kingbull Hunter 2.0S”, “$949.00”, “Regular price” $1,399.00, “SAVE” $450, “Add to cart”, “Ships from U.S. warehouse within 2 business days (excluding pre-sale items)”. Product .js “Black / Ebike Only” available true, price 94900, compare_at_price 139900. Cart “Black / Ebike Only” × 1, USD 94900 cents, total_discount 0. Savings already in the page price.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "price"
        ]
      },
      "why": "The US buy box and .js show the single Black / Ebike Only in stock at $949, and the cart accepted one at that price. The script’s $1,648 and unavailable flag match sold-out Double Hunter2.0S configurations.",
      "read_at": "2026-12-29T08:48:31.529Z"
    },
    {
      "slug": "kiwibit-beako-smart-bird-feeder-pro-lifetime-ai-included",
      "page_product": "Kiwibit Beako Smart Bird Feeder Pro 3K AI Camera with Solar Panel — Lifetime AI Included",
      "identity": "match",
      "identity_note": "The page opens on AI by Subscription. I selected Lifetime AI Included and confirmed its price and availability.",
      "price": 139.99,
      "list_price": 179.99,
      "cart_total": 139.99,
      "auto_discounts": [
        {
          "label": "Save $40.00",
          "amount": 40.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast & Free Standard Shipping",
        "Fast Shipping: 3-7 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": "Holiday Deals Continue",
        "start": null,
        "end": null,
        "url": "https://kiwibit.com/pages/holiday-sale",
        "announced": false,
        "evidence": "“🎄 Holiday Deals Continue” / “Shop Now” and “🎁 Holiday Sale”"
      },
      "evidence": "Page “United States”, “Kiwibit Beako Smart Bird Feeder Pro 3K AI Camera with Solar Panel”, “Lifetime AI Included”, “$139.99”, “$179.99”, “Save $40.00”, “Add to Cart”, “Fast Shipping: 3-7 Business Days”. Product .js “Lifetime AI Included” available true, price 13999, compare_at_price 17999. Cart “Lifetime AI Included” × 1, USD 13999 cents, total_discount 0. Savings already in the page price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku stopped at verification, but the US page showed “Add to Cart” and standard 3–7 business day shipping. Product .js marked Lifetime AI Included available and the cart accepted one at $139.99, confirming the script’s in-stock status.",
      "read_at": "2026-12-29T08:49:30.044Z"
    },
    {
      "slug": "kiwibit-bird-feeder-2-bw512-ai-by-subscription",
      "page_product": "Kiwibit Bird Feeder 2 4K AI Camera with Solar Panel — AI by Subscription",
      "identity": "match",
      "identity_note": "The page opens on AI by Subscription (52060031025435).",
      "price": 169.99,
      "list_price": 269.99,
      "cart_total": 169.99,
      "auto_discounts": [
        {
          "label": "Save $100.00",
          "amount": 100.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast Shipping: 3-7 Business Days",
        "Fast & Free Standard Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": "Holiday Deals Continue",
        "start": null,
        "end": null,
        "url": "https://kiwibit.com/pages/holiday-sale",
        "announced": false,
        "evidence": "“🎄 Holiday Deals Continue” / “Shop Now” and “🎁 Holiday Sale”"
      },
      "evidence": "Page “United States”, “Kiwibit Bird Feeder 2 4K AI Camera with Solar Panel”, “AI by Subscription”, “$169.99”, “$269.99”, “Save $100.00”, “Add to Cart”, “Fast Shipping: 3-7 Business Days”. Product .js “AI by Subscription” available true, price 16999, compare_at_price 26999. Cart “AI by Subscription” × 1, USD 16999 cents, total_discount 0. Savings already in the page price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku stopped at verification, but the US page showed “Add to Cart” and standard 3–7 business day shipping. Product .js marked AI by Subscription available and the cart accepted one at $169.99, confirming the script’s in-stock status.",
      "read_at": "2026-12-29T08:49:57.853Z"
    },
    {
      "slug": "kiwibit-bird-feeder-2-mini-ai-by-subscription",
      "page_product": "Kiwibit Bird Feeder 2 Mini 4K AI Camera with Solar Panel — AI by Subscription / Green",
      "identity": "match",
      "identity_note": "The page opens on AI by Subscription / Green (52370986926363).",
      "price": 119.99,
      "list_price": 149.99,
      "cart_total": 119.99,
      "auto_discounts": [
        {
          "label": "Save $30.00",
          "amount": 30.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast Shipping: 3-7 Business Days",
        "Fast & Free Standard Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": "Holiday Deals Continue",
        "start": null,
        "end": null,
        "url": "https://kiwibit.com/pages/holiday-sale",
        "announced": false,
        "evidence": "“🎄 Holiday Deals Continue” / “Shop Now” and “🎁 Holiday Sale”"
      },
      "evidence": "Page “United States”, “Kiwibit Bird Feeder 2 Mini 4K AI Camera with Solar Panel”, “AI by Subscription”, “Color: Green”, “$119.99”, “$149.99”, “Save $30.00”, “Add to Cart”, “Fast Shipping: 3-7 Business Days”. Product .js “AI by Subscription / Green” available true, price 11999, compare_at_price 14999. Cart “AI by Subscription / Green” × 1, USD 11999 cents, total_discount 0. Savings already in the page price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku stopped at verification, but the US page showed “Add to Cart” and standard 3–7 business day shipping. Product .js marked AI by Subscription / Green available and the cart accepted one at $119.99, confirming the script’s in-stock status.",
      "read_at": "2026-12-29T08:50:19.668Z"
    }
  ]
}
```
