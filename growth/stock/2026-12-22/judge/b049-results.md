```json
{
  "items": [
    {
      "slug": "gogreen-power-gg-16315-15-6-outlet-surge-protector",
      "page_product": "GoGreen Power Surge Protected Power Strip, 6 Outlets, 15A, 1200 Joules, 15' Cord",
      "identity": "match",
      "identity_note": "Single white GG-16315-15 with a 15 ft cord, package quantity 1.",
      "price": 39.95,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Ships within 1 Business Day"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “MPN #: GG-16315-15”, “Color White”, “PRICE $39.95”, “Add To Cart”, “Ships within 1 Business Day”. With quantity 1 selected, “Add To Cart” and “My Cart” did not respond. Reload returned HTTP 403 after a curl bot check (“Please enable JS and disable any ad blocker”).",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The rendered buy box for GG-16315-15 showed “Add To Cart” and “Ships within 1 Business Day”, supporting the script’s in-stock status. Haiku saw the initial blank page, which also appeared briefly here.",
      "read_at": "2026-12-23T05:18:30Z"
    },
    {
      "slug": "google-pixelsnap-charger",
      "page_product": "Google Pixelsnap Charger (Fog)",
      "identity": "match",
      "identity_note": "The US page lists Fog as the only color and includes a 1m integrated USB-C cable.",
      "price": 39.99,
      "list_price": null,
      "cart_total": 39.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping†"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Pixelsnap Charger”, “Colors Fog”, “$39.99”, “Free shipping†”, “Add to cart”. US cart “Cart (1 item)”, “Pixelsnap charger”, “Subtotal $39.99”, “Shipping $0.00”, “Estimated total $39.99”, “United States”. After removal “Your cart is empty”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US buy box changed from Haiku’s “Loading...” to “Add to cart” with no delayed shipping notice. The cart accepted one charger at $39.99, confirming the script’s in-stock status.",
      "read_at": "2026-12-23T05:19:13Z"
    },
    {
      "slug": "gpx-bc112b",
      "page_product": "GPX CD, AM/FM, Line In Boombox - Black (BC112B): Portable Media Player with Built-In Speaker",
      "identity": "blocked",
      "identity_note": "The initial title matched the black BC112B, but a store error replaced the product page.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Target US page “Ship to 20147”, “GPX CD, AM/FM, Line In Boombox - Black (BC112B)” and disabled “Add to cart”, then “We’re sorry, but something went wrong. Please try again.” Product data returned HTTP 435 on reload. No price or usable cart button.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "I saw the disabled button Haiku described, then Target returned an error. I could not verify the script’s shipping estimate or determine stock.",
      "read_at": "2026-12-23T05:20:13Z"
    },
    {
      "slug": "growatt-helios-3600-x2-hub",
      "page_product": "Growatt HELIOS 3600 Portable Power Station – HELIOS 3600*2 +Double Voltage Hub",
      "identity": "match",
      "identity_note": "Opened with the two-station and Double Voltage Hub option selected, variant 46387070894267.",
      "price": 2899.00,
      "list_price": 3337.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "US Local Warehouse, Free Shipping for All products!"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “HELIOS 3600*2 +Double Voltage Hub”, “USD $2,899.00”, crossed-out “$3,337.00”, “-$438”, “SOLD OUT”. Banner “US Local Warehouse, Free Shipping for All products!” Shopify .js variant 46387070894267 “price” 289900, “compare_at_price” 333700, “available” false. Cart skipped.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected hub kit’s disabled “SOLD OUT” button and Shopify’s available=false confirm the script’s status. Haiku stopped at verification before seeing this variant.",
      "read_at": "2026-12-23T05:21:00Z"
    },
    {
      "slug": "growatt-infinity-2000-pro-1-200-w-solar-panel",
      "page_product": "Growatt INFINITY 2000 PRO Portable Power Station – INFINITY 2000 PRO + 1*200W Solar Panel",
      "identity": "match",
      "identity_note": "Opened on variant 46404481253563 with one 200 W panel. The extra battery is a separate offer.",
      "price": 1048.00,
      "list_price": null,
      "cart_total": 1048.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "US Local Warehouse, Free Shipping for All products!"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “INFINITY 2000 PRO + 1*200W Solar Panel”, “USD $1,048.00”, “ADD TO CART”, “US Local Warehouse, Free Shipping for All products!” No crossed-out price. Shopify .js variant 46404481253563 “price” 104800, “compare_at_price” 104800, “available” true. Cart “quantity” 1, “currency” USD, “total_price” 104800, “total_discount” 0. After removal “item_count” 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock status matches the selected one-panel kit, which Shopify marked available and accepted at $1,048 with no delay notice for either part. Haiku encountered a verification page and HTTP 429.",
      "read_at": "2026-12-23T05:21:43Z"
    }
  ]
}
```
