```json
{
  "items": [
    {
      "slug": "logitech-g915-x-lightspeed-tkl",
      "page_product": "Logitech G915 X LIGHTSPEED TKL — Black, English US (QWERTY), Tactile",
      "identity": "match",
      "identity_note": "Opened on Black with no style selected. I chose Tactile, the first available style, because the request specifies no switch type. The selected SKU was 920-012715.",
      "price": 139.99,
      "list_price": 229.99,
      "cart_total": 139.99,
      "auto_discounts": [
        {
          "label": "Total Savings",
          "amount": 90.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping (3-5 business days) on all orders."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "GREAT GIFTS, BETTER DEALS",
        "headline": "BOGO 30%",
        "start": null,
        "end": null,
        "url": "https://www.logitechg.com/en-us/shop/gaming-deals",
        "announced": false,
        "evidence": "GREAT GIFTS, BETTER DEALS | BOGO 30%"
      },
      "evidence": "US page showed “G915 X LIGHTSPEED TKL”, “Color Black”, “$139.99”, “$229.99”, “$90.00 off” and “Free shipping (3-5 business days) on all orders.” Cart showed “Black”, “English US (QWERTY)”, “Tactile”, “Low Inventory”, “Summary (1)”, “Total Savings -$90.00” and “Total $139.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku stopped at “BUY NOW” while the button still said “Please select options above”. Selecting Tactile revealed “Low stock. Order before it's gone!” and “ADD TO CART”, and the cart accepted one, confirming the script’s in-stock status.",
      "read_at": "2026-12-19T13:15:46Z"
    },
    {
      "slug": "logitech-mx-mechanical-mini-tactile-quiet",
      "page_product": "Logitech MX Mechanical Mini — Graphite, English US (QWERTY), Tactile Quiet",
      "identity": "match",
      "identity_note": "Opened on Graphite with no style selected. Selecting Tactile Quiet chose SKU 920-010550.",
      "price": 159.99,
      "list_price": null,
      "cart_total": 159.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "In stock. Ready to ship",
        "Free shipping (3-5 business days) on all orders."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Save on Gifts",
        "headline": "Buy 1, Get 1 at 30% Off",
        "start": null,
        "end": null,
        "url": "https://www.logitech.com/campaigns/gift-guide",
        "announced": false,
        "evidence": "Save on Gifts: Buy 1, Get 1 at 30% Off"
      },
      "evidence": "US page showed “MX Mechanical Mini”, “$159.99”, “In stock. Ready to ship” and “Free shipping (3-5 business days) on all orders.” Cart showed “Graphite”, “English US (QWERTY)”, “Tactile Quiet”, “In Stock”, “Summary (1)”, “Total Savings $0.00” and “Total $159.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku left stock unknown without confirming the switch selection. Selecting Tactile Quiet showed “In stock. Ready to ship”, and the cart accepted one of that variant at $159.99, confirming the script’s status.",
      "read_at": "2026-12-19T13:16:46Z"
    },
    {
      "slug": "mango-power-e-expansion-battery",
      "page_product": "Mango Power E Expansion Battery — Default Title",
      "identity": "match",
      "identity_note": "The URL redirected to www.mangopower.com for the same product. The page identifies the 3.5 kWh expansion battery for Mango Power E and offers one variant. It does not print the precise Wh figure in the buy box.",
      "price": 1299.00,
      "list_price": 2999.00,
      "cart_total": 1299.00,
      "auto_discounts": [
        {
          "label": "SAVE $1,700.00",
          "amount": 1700.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Orders are processed within 1–3 business days; free shipping to the contiguous U.S.; product-specific fees apply to Alaska and Hawaii; for Puerto Rico and nearby regions, contact store@mangopower.com.",
        "Shipping Notice: Due to high seasonal demand, please allow an additional 1–2 weeks for shipping.",
        "“Please note: The complimentary 30A cable included in this bundle will ship in mid-December.”"
      ],
      "ships_text": "an additional 1–2 weeks",
      "ships_date": "2027-01-02",
      "waiting_item": "Mango Power E Expansion Battery",
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "UP TO 70%OFF",
        "start": null,
        "end": null,
        "url": "https://www.mangopower.com/pages/sale",
        "announced": false,
        "evidence": "Christmas Sale / UP TO 70%OFF"
      },
      "evidence": "Initial curl returned 429. The rendered US page loaded with “Mango Power E Expansion Battery”, “Sale price $1,299.00”, “Regular price $2,999.00”, “SAVE $1,700.00”, “ADD TO CART” and “an additional 1–2 weeks for shipping”. Product .js showed “Default Title”, id 43724693537082, price 129900, compare_at_price 299900, available true. Cart .js showed USD, quantity 1, final_line_price 129900, total_price 129900 and total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "Haiku captured the page’s “additional 1–2 weeks” wait, which the script quoted but left out of its shipping field. Fourteen days from Dec 19 gives Jan 2, 2027, a day later than Haiku’s estimate, and the separate mid-December cable notice has already passed.",
      "read_at": "2026-12-19T13:17:19Z"
    },
    {
      "slug": "marshall-emberton-iii",
      "page_product": "Marshall Emberton III portable speaker — Black and Brass",
      "identity": "match",
      "identity_note": "Opened on Black and Brass (PID 1006884). The cart confirmed the same model and colour.",
      "price": 119.99,
      "list_price": 179.99,
      "cart_total": 119.99,
      "auto_discounts": [
        {
          "label": "HOLIDAY SALE",
          "amount": 60.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "FREE DELIVERY",
        "Estimated: 2 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "HOLIDAY SALE",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://www.marshall.com/us/en/sale/holiday",
        "announced": false,
        "evidence": "HOLIDAY SALE"
      },
      "evidence": "US page showed “EMBERTON III”, “Black and Brass”, “$ 119.99” with “$ 179.99” struck through, “ADD TO BAG” and “FREE DELIVERY”, “Estimated: 2 Business Days”. Cart showed “EMBERTON III”, “BLACK AND BRASS”, quantity 1, “HOLIDAY SALE”, “DISCOUNT - $ 60.00” and “TOTAL $ 119.99”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script missed “Estimated: 2 Business Days” under “FREE DELIVERY” beside the Emberton III buy button. The cart accepted one in Black and Brass at $119.99, confirming Haiku’s in-stock status.",
      "read_at": "2026-12-19T13:18:08Z"
    },
    {
      "slug": "marshall-major-v",
      "page_product": "Marshall Major V on-ear headphones — Black",
      "identity": "match",
      "identity_note": "Opened on Black (PID 1006832). The cart confirmed the same model and colour.",
      "price": 79.99,
      "list_price": 159.99,
      "cart_total": 79.99,
      "auto_discounts": [
        {
          "label": "HOLIDAY SALE",
          "amount": 80.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "FREE DELIVERY",
        "Estimated: 2 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "HOLIDAY SALE",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://www.marshall.com/us/en/sale/holiday",
        "announced": false,
        "evidence": "HOLIDAY SALE"
      },
      "evidence": "US page showed “MAJOR V”, “Black”, “$ 79.99” with “$ 159.99” struck through, “ADD TO BAG” and “FREE DELIVERY”, “Estimated: 2 Business Days”. Cart showed “MAJOR V”, “BLACK”, quantity 1, “HOLIDAY SALE”, “DISCOUNT - $ 80.00” and “TOTAL $ 79.99”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script missed “Estimated: 2 Business Days” under “FREE DELIVERY” beside the Major V buy button. The cart accepted one in Black at $79.99, confirming Haiku’s in-stock status.",
      "read_at": "2026-12-19T13:18:38Z"
    }
  ]
}
```
