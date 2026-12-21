```json
{
  "items": [
    {
      "slug": "samsung-hw-b630f-b-series-3-1-ch",
      "page_product": "Samsung B-Series Soundbar HW-B630F 3.1 ch Subwoofer (2025), Black, HW-B630F/ZA",
      "identity": "match",
      "identity_note": "Opens on B-Series B630F. The cart confirms Black and HW-B630F/ZA.",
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
        "Delivery\nNot Available",
        "In-Store Pickup\nNot Available",
        "Delivers to: 10001",
        "Get it by Jan. 11",
        "In Store pick up at:\nNot Available"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Samsung US page “B-Series Soundbar HW-B630F”, “3.1 ch Subwoofer (2025)”, “$199.99”, “was $329.99”, “Instant Savings” −$130.00. Cart “You have 1 item in your cart”, “Black”, “HW-B630F/ZA”, “In stock”, “Get it by Jan. 11”, “Total Savings” −$130.00, “Estimated Total” $199.99.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status",
          "price"
        ],
        "script": [
          "status"
        ]
      },
      "why": "Haiku saw $329.99 before the US page loaded its $130 instant savings, bringing the price to the script’s $199.99. Both missed the cart’s “In stock” and “Get it by Jan. 11” for 10001, which resolve the page’s unavailable delivery and pickup messages.",
      "read_at": "2026-12-21T00:45:55Z"
    },
    {
      "slug": "schumacher-sc1353-wheeled-200-a-engine-start",
      "page_product": "Schumacher Electric Wheeled Automatic 6A Car Battery Charger/200A Engine Start, Maintainer, 40A Boost, 6V/12V Sport, Auto, Marine Batteries, SC1353",
      "identity": "match",
      "identity_note": "Opens on 200 A, model SC1353, Internet # 337814664.",
      "price": 163.79,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Delivering to 85018",
        "Ship to Store\nDec 28 - Dec 31\n19 ready to ship",
        "Delivery\nTomorrow\n19 available"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Home Depot US page “Model # SC1353”, “Amperage (A)” “200 A”, “$163.79”, “Delivering to 85018”, “Delivery” “Tomorrow” “19 available” “FREE”. Add to Cart twice returned “There was a problem adding your item. Please try again.” Cart “There’s Nothing in Here Yet”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The 200 A purchase section was missing at first, as Haiku reported. After a reload it showed “Delivery” “Tomorrow” and “19 available” for SC1353, confirming the script’s in-stock reading despite the cart error.",
      "read_at": "2026-12-21T00:48:37Z"
    },
    {
      "slug": "shokz-openfit-2",
      "page_product": "Shokz OpenFit 2, Standard, Black",
      "identity": "match",
      "identity_note": "Opens on OpenFit 2 in Black. The $139.95 option is the separate OpenFit 2+.",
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
      "evidence": "Page “United States/English”, “OpenFit 2”, “Standard”, “Black”, “Regular price” “$179.95”, “Notify me”, “Fast & Free Delivery”. Shopify US/USD .js “Black” and “Beige” each price 17995, compare_at_price null, available false. “Members save 10% on their first order JOIN NOW >” requires membership.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The selected OpenFit 2 shows “Notify me” and both colors have available false in .js. The script inferred immediate availability from the absence of a shipping delay.",
      "read_at": "2026-12-21T00:49:07Z"
    },
    {
      "slug": "sigineer-hp10024d-10000w-24v-120-240v-split-phase-inverter",
      "page_product": "Sigineer HP10024D 10000 Watt Inverter Charger 24V DC to 120/240V AC split phase, 150A battery charger",
      "identity": "match",
      "identity_note": "The page opens on SKU HP10024D with no variant picker.",
      "price": 3299.00,
      "list_price": null,
      "cart_total": 3399.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "In Stock in the USA – Free Shipping Nationwide.",
        "Available on backorder",
        "Back In Stock In California on Jan 15th 2027. Estimated time of Delivery: 5-10 work days by freight."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Model #: HP10024D”, “24 volt to 120/240vac split phase”, “$3,299.00”. Despite “In Stock in the USA – Free Shipping Nationwide.”, the buy box and cart both say “Available on backorder” and “Back In Stock In California on Jan 15th 2027.” Cart “SUBTOTAL” $3,299.00, “Flat Rate: $100.00”, “TOTAL” $3,399.00.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The page and cart give Jan 15, 2027 for California restocking and “5-10 work days by freight” for delivery. The script treated restocking as dispatch, but neither source says when the backorder ships.",
      "read_at": "2026-12-21T00:49:44Z"
    },
    {
      "slug": "smartish-gripmunk-magsafe-iphone-17",
      "page_product": "Gripmunk with MagSafe® - Slim Case for iPhone 17, Black Tie Affair",
      "identity": "match",
      "identity_note": "Opens on iPhone 17 / Black Tie Affair (solid black), variant 47503366193374.",
      "price": 19.99,
      "list_price": 24.99,
      "cart_total": 19.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "🚗 💨 Free shipping on Continental US orders over $35 🚗💨",
        "Free US Shipping $35+"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “GRIPMUNK W/ MAGSAFE”, “iPhone 17”, “(SOLID BLACK) BLACK TIE AFFAIR”, “$19.99”, “$24.99”, “ADD TO CART”. Shopify .js “iPhone 17 / Black Tie Affair” price 1999, compare_at_price 2499, available true. Cart “Gripmunk with MagSafe® - Slim Case for iPhone 17 - iPhone 17 / Black Tie Affair”, quantity 1, total_price 1999 USD cents, total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The page initially displayed only “Γ”, matching the script’s evidence. Once it loaded, the selected Black Tie Affair case showed “ADD TO CART”, .js confirmed availability, and the cart accepted one at $19.99.",
      "read_at": "2026-12-21T00:50:40Z"
    }
  ]
}
```
