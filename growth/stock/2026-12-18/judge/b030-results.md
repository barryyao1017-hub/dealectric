```json
{
  "items": [
    {
      "slug": "samson-q9u",
      "page_product": "Samson Q9U USB/Analog Dynamic Broadcasting Mic, cardiod patte",
      "identity": "match",
      "identity_note": "Q9U, the sole Default Title variant.",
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
      "evidence": "Page “Part Number: Q9U”, “Regular price $249.99”, “Sale price $149.99”, “Usually ships in 5-7 business days”, “Add to Quote”. Shopify US/USD, .js “Default Title” 52444806217912, price 14999, compare_at_price 24999, available true. Cart Q9U × 1, USD total_price 14999, total_discount 0. Removed, item_count 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The Q9U shows “Usually ships in 5-7 business days” and .js reports available true. Haiku stopped at “Add to Quote”, but Shopify accepted one unit at $149.99 and the page gives a routine shipping window.",
      "read_at": "2026-12-19T13:51:10Z"
    },
    {
      "slug": "samsung-hw-b630f-b-series-3-1-ch",
      "page_product": "B-Series Soundbar HW-B630F 3.1 ch Subwoofer (2025), Black",
      "identity": "match",
      "identity_note": "B-Series B630F selected, HW-B630F/ZA. Cart confirms Black.",
      "price": 199.99,
      "list_price": 329.99,
      "cart_total": 199.99,
      "auto_discounts": [
        {
          "label": "Instant Savings",
          "amount": 130.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Get it by Jan. 11"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Samsung US page “HW-B630F / HW-B630F/ZA”, “$199.99 was $329.99 Save $130.00”, “One-time Payment $199.99”, “Instant Savings - $130.00”. Cart “You have 1 item in your cart”, “Black”, “In stock”, “Get it by Jan. 11” for the preset 10001, “Total Savings - $130.00”, “Estimated Total $199.99”. After removal “Your cart is empty”.",
      "winner": "both",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": [
          "status"
        ]
      },
      "why": "The script took “Delivery Not Available” and “In-Store Pickup Not Available” for a sellout, but the cart showed “In stock” and “Get it by Jan. 11”. Haiku used the $329.99 regular price even though the loaded buy box showed $199.99 after $130 instant savings, matching the cart.",
      "read_at": "2026-12-19T13:52:24Z"
    },
    {
      "slug": "schumacher-sc1281l-100-a-engine-start",
      "page_product": "Schumacher Electric Battery Chargers SC1281L",
      "identity": "match",
      "identity_note": "Part CBC-SC1281L, item 8960674. The page specifies 2/6/30/100A.",
      "price": 119.99,
      "list_price": null,
      "cart_total": 119.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Estimated Ship Date: Jan 12, 2027",
        "Estimated Ship Date: Jan 12, 2027 (if ordered today)",
        "Though this item is not currently in stock, you can still place an order, and we will ship it to you as soon as it is available. We will notify you when it ships."
      ],
      "ships_text": "Jan 12",
      "ships_date": "2027-01-12",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Deals",
        "headline": "It's the Season for Savings - Shop Holiday Deals Now!",
        "start": null,
        "end": null,
        "url": "https://www.summitracing.com/blackfridaycybermonday",
        "announced": false,
        "evidence": "It's the Season for Savings - Shop Holiday Deals Now!"
      },
      "evidence": "Page “Deliver To: USA”, “SC1281L 2/6/30/100A 6/12V CHGR DOE LA-LI”, “$119.99”, “Not in Stock”, “Estimated Ship Date: Jan 12, 2027”, “Special Order”, “Add To Cart”. Cart “Part Number: CBC-SC1281L”, “Estimated Ship Date: Jan 12, 2027 (if ordered today)”, “Cart Subtotal: $119.99”. After removal “Your shopping cart is empty.”",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The script missed “Estimated Ship Date: Jan 12, 2027” in the buy box and cart for CBC-SC1281L. The cart explicitly allows ordering while out of stock, confirming Haiku’s delayed status and date, with “Special Order” as the store’s wording.",
      "read_at": "2026-12-19T13:53:17Z"
    },
    {
      "slug": "shokz-openfit-2",
      "page_product": "Shokz OpenFit 2, Standard, Black",
      "identity": "match",
      "identity_note": "Opens on OpenFit 2 in Black. OpenFit 2+ is a separate model.",
      "price": 179.95,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Fast & Free Delivery"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Winter holiday deals",
        "headline": "Up to 35% off",
        "start": null,
        "end": null,
        "url": "https://shokz.com/pages/christmas-sales",
        "announced": false,
        "evidence": "Winter holiday dealsUp to 35% off\nShop now"
      },
      "evidence": "Page “OpenFit 2”, “Standard”, “Regular price $179.95”, “Color - Black”, “Notify me”, “Fast & Free Delivery”. Shopify US/USD, .js “Black” and “Beige” both price 17995, compare_at_price null, available false. Cart skipped. “Members save 10% on their first order JOIN NOW >” requires membership.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script found the Black variant’s price but missed the visible “Notify me” button. The OpenFit 2 .js confirms available false for both Black and Beige.",
      "read_at": "2026-12-19T13:53:41Z"
    },
    {
      "slug": "smartish-gripmunk-magsafe-iphone-17",
      "page_product": "Gripmunk with MagSafe® - Slim Case for iPhone 17 - iPhone 17 / Black Tie Affair",
      "identity": "match",
      "identity_note": "Opens on iPhone 17 / Black Tie Affair (solid black), selected variant 47503366193374.",
      "price": 19.99,
      "list_price": 24.99,
      "cart_total": 19.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping on Continental US orders over $35",
        "Free US Shipping $35+"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “GRIPMUNK W/ MAGSAFE”, “iPhone 17”, “(SOLID BLACK) BLACK TIE AFFAIR”, “$19.99”, “$24.99”, “ADD TO CART”, “Free US Shipping $35+”. Shopify US/USD, .js “iPhone 17 / Black Tie Affair” 47503366193374, price 1999, compare_at_price 2499, available true. Cart × 1 USD total_price 1999, total_discount 0, discount_codes []. Removed, item_count 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script found no shipping date, but the selected case showed “ADD TO CART” and .js reported available true. The cart accepted one Black Tie Affair case for $19.99 with no delay notice.",
      "read_at": "2026-12-19T13:54:24Z"
    }
  ]
}
```
