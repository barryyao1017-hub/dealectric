```json
{
  "items": [
    {
      "slug": "ddpai-z100-front-rear",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "A bot check replaced the product page. The selected variant could not be verified.",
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
      "evidence": "curl returned HTTP 429 “local_rate_limited”. The rendered page showed “Your connection needs to be verified before you can proceed” (bot check).",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "The bot check matched Haiku’s observation and prevented verification of the script’s in-stock status.",
      "read_at": "2026-12-23T04:08:42Z"
    },
    {
      "slug": "dewalt-dxaeps14-jump-starter-with-500-w-inverter",
      "page_product": "DEWALT 2000-Peak Amp Portable Jump Starter with Digital Compressor, USB and AC Power Bank (DXAEPS14)",
      "identity": "match",
      "identity_note": "Opens on 2000 peak amps, model DXAEPS14 with the 500W AC inverter.",
      "price": 209.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Delivering to 85018",
        "Delivery\nTomorrow\n198 available\n\nFREE"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Model # DXAEPS14”, “500W AC inverter”, “Peak Amps” 2000, “$209.00”, “Delivering to 85018”, “Delivery Tomorrow 198 available”, “Add to Cart”. The $25 offer requires “opening a new card”. After adding one, the cart showed “There’s Nothing in Here Yet”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The loaded buy box showed 198 available for free delivery tomorrow, confirming the script’s in-stock status despite a different count and day. Haiku did not see the loaded delivery options.",
      "read_at": "2026-12-23T04:10:16Z"
    },
    {
      "slug": "dometic-cfx5-45",
      "page_product": "Dometic CFX5 45 Electric Cooler, size 45",
      "identity": "match",
      "identity_note": "The page opened on size 45, SKU 97000050755.",
      "price": 1049.99,
      "list_price": null,
      "cart_total": 1049.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "HIGH ORDER VOLUME IS CAUSING FULFILLMENT DELAYS.",
        "Free shipping on orders $50+ (to the lower 48 states)",
        "Ready to Ship"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Front Runner Sale",
        "headline": "UP TO 80% OFF",
        "start": null,
        "end": null,
        "url": "https://www.dometic.com/en-us/lp/dometic-front-runner-series-last-chance-sale",
        "announced": false,
        "evidence": "FRONT RUNNER SALE: UP TO 80% OFF - SHOP NOW"
      },
      "evidence": "Page “US/EN”, “CFX5 45 ELECTRIC COOLER”, “Size: 45”, “$ 1049.99”, “In Stock”, “ADD TO CART”. Banner “HIGH ORDER VOLUME IS CAUSING FULFILLMENT DELAYS.” Cart “CFX5 45 Electric Cooler”, “SKU: 97000050755”, quantity “1”, “Order total $ 1049.99”, “Ready to Ship”.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": [
          "status"
        ]
      },
      "why": "The US size 45 buy box changed from Haiku’s “Loading...” to “In Stock” and “ADD TO CART”, and the cart accepted one of the same SKU. The script’s “Out of stock” and “NOTIFY ME” did not appear for this selection.",
      "read_at": "2026-12-23T04:11:31Z"
    },
    {
      "slug": "dynesspower-pps1800-maker-s-store",
      "page_product": "Dynesspower PPS1800 Portable Power Station 1536Wh LiFePO4 Battery 1800W Solar Generator for Home Backup Camping and RV",
      "identity": "match",
      "identity_note": "Only one variant, Default Title, for the PPS1800 on the US store.",
      "price": 599.99,
      "list_price": 799.99,
      "cart_total": 499.99,
      "auto_discounts": [
        {
          "label": "Spend $500,  Save $100",
          "amount": 100.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Dynesspower PPS1800”, “Sale price $599.99”, “Regular price $799.99”, “45 in stock”, “Fast shipping”, “$100 OFF orders of $500+” and “Auto-applied at checkout.” Product .js “Default Title”, price 59999, compare_at_price 79999, available true. Cart “Spend $500,  Save $100” took 10000 cents off. After removing “Worry-Free Purchase”, /cart.js showed “USD”, item_count 1, total_price 49999.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page eventually showed “45 in stock”, the variant was available in .js and the cart accepted one with no delayed shipping notice. Haiku only saw navigation and encountered a cart bot check.",
      "read_at": "2026-12-23T04:12:38Z"
    },
    {
      "slug": "earfun-tune-pro",
      "page_product": "EarFun Tune Pro - Black",
      "identity": "match",
      "identity_note": "Black was selected. The Global storefront offers USD and has no separate US option in its region menu.",
      "price": 69.99,
      "list_price": null,
      "cart_total": 55.98,
      "auto_discounts": [
        {
          "label": "BDTP (20% OFF)",
          "amount": 14.01,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "✈️ Fast & Tracked Worldwide Shipping • Check Shipping Police for More Details!",
        "Global Shipping",
        "Shipping\nCalculated at checkout"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "EarFun Christmas Sale",
        "headline": "Unwrap Magic of Sound, EarFun Christmas Sale Live!",
        "start": null,
        "end": null,
        "url": "https://www.myearfun.com/promo/earfun-christmas-sale-2026",
        "announced": false,
        "evidence": "🎄Unwrap Magic of Sound, EarFun Christmas Sale Live!🎅"
      },
      "evidence": "Page “Global”, “EarFun Tune Pro - Black”, “Price: $69.99”, “20% OFF”, “BDTP”, “Add to Cart”, “Global Shipping”. Cart “My Cart 1 items(s)”, “Color:Black”, “BDTP”, “Discount -$14.01”, “Total USD $69.99 $55.98”. The store applied BDTP automatically on adding one.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The loaded Add to Cart button put one black Tune Pro in the USD cart with no shipping delay notice, confirming the script’s in-stock status. Haiku could not read the cart line or total.",
      "read_at": "2026-12-23T04:14:13Z"
    }
  ]
}
```
