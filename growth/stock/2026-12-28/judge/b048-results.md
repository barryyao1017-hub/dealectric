```json
{
  "items": [
    {
      "slug": "lester-electrical-summit-series-ii-650w",
      "page_product": "Summit Series II 650W 36V-48V Motive Battery Charger",
      "identity": "match",
      "identity_note": "The page opens directly on the 650W charger, SKU Summit Series II 650W 36-48V, with no variant picker.",
      "price": 409.00,
      "list_price": null,
      "cart_total": 409.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page (USD) shows “Summit Series II 650W 36V-48V Motive Battery Charger”, “$409.00” and “ADD TO CART”. Cart shows “1 Product, 1 Item”, “SKU: Summit Series II 650W 36-48V”, “Amount:$409.00” and “$409.00 SUBTOTAL 1 ITEM”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The enabled button added one 650W charger to the cart at $409.00 with no shipping delay shown, confirming the script’s in-stock status. Haiku saw the button but left stock unverified.",
      "read_at": "2026-12-29T09:02:15Z"
    },
    {
      "slug": "level1techs-1-4-displayport-kvm-dual-monitor-two-computer",
      "page_product": "1.4 Display Port KVM Switch - Dual Monitor - Two Computer, 5 Gigabit (USB 3.2 Gen 1), US - North America power adapter",
      "identity": "match",
      "identity_note": "The page opens on “Select USB Interface” with no selection. The request specifies no USB speed, so I chose the available 5 Gigabit option and US adapter. The 10 Gigabit option was sold out.",
      "price": 520.00,
      "list_price": null,
      "cart_total": 520.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "L1 Techs Holiday Merchandise Sale",
        "headline": "Save 15% on all L1 Techs merchandise.",
        "start": null,
        "end": "2026-12-31",
        "url": null,
        "announced": false,
        "evidence": "L1 Techs Holiday Merchandise Sale\nSave 15% on all L1 Techs merchandise. Sale ends December 31, 2026. Excludes all hardware and cables."
      },
      "evidence": "Page shows “1.4 Display Port KVM Switch - Dual Monitor - Two Computer”, “5 Gigabit (USB 3.2 Gen 1)”, “$520.00”, “10 Gigabit (USB 3.2 Gen 2) (Sold Out)” and “Add To Cart”. Adapter picker shows “US - North America”. Confirmation shows “1x” and cart shows “USB Interface: 5 Gigabit (USB 3.2 Gen 1)” and “Subtotal” of “$520.00” (USD).",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s 5 Gigabit model was orderable with a US adapter for $520.00, with no delayed shipping notice. Haiku left the interface unverified and cited a stock alert, but only the 10 Gigabit option was marked sold out.",
      "read_at": "2026-12-29T09:03:21Z"
    },
    {
      "slug": "litime-12v-14-6v-40a-mountable-charger",
      "page_product": "LiTime 12V (14.6V) 40A Mountable Lithium Battery Charger with Handle — 1 Pack",
      "identity": "match",
      "identity_note": "The page opens on the only variant, 1 Pack (47240738734300).",
      "price": 179.99,
      "list_price": 249.99,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Local Warehouse Free Shipping",
        "Order today, ships in 1 business day.",
        "FedEx, UPS, or Amazon Logistics."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “LiTime 12V (14.6V) 40A Mountable Lithium Battery Charger with Handle”, “1 Pack”, “$179.99”, “$249.99”, “Out of Stock” and “Notify me”. Shopify .js shows “1 Pack”, price 17999, compare_at_price 24999 and available false (USD). The general shipping panel says “Order today, ships in 1 business day.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The only pack shows “Out of Stock” and “Notify me”, and Shopify .js confirms it is unavailable despite the general shipping panel. The script correctly reported sold out, while a bot check prevented Haiku from reading the page.",
      "read_at": "2026-12-29T09:03:52Z"
    },
    {
      "slug": "litime-36v-100ah-compact-bluetooth",
      "page_product": "LiTime 36V 100Ah Compact Bluetooth Lithium Battery for Trolling Motors & Electric Outboards — 1 Pack 36V 100Ah Compact",
      "identity": "match",
      "identity_note": "The supplied URL selects 1 Pack 36V 100Ah Compact (52396308299996), the single battery without a charger.",
      "price": 929.99,
      "list_price": 1069.99,
      "cart_total": 929.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Local Warehouse Free Shipping",
        "FREE delivery Thu, Dec 31 - Sun, Jan 3"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “36V 100Ah Compact OBM Smart”, “1 Pack 36V 100Ah Compact”, “$929.99”, “$1,069.99”, “FREE delivery Thu, Dec 31 - Sun, Jan 3” and “Add to Cart”. Shopify .js shows 52396308299996, price 92999, compare_at_price 106999 and available true. Cart.js shows “1 Pack 36V 100Ah Compact”, quantity 1, USD total_price 92999 and total_discount 0. The separate “Worry-Free Purchase” line is excluded.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The Compact one-pack was available in .js and the cart accepted one at $929.99, confirming the script’s in-stock status. Haiku encountered a bot check, and the live delivery window had shifted one day later than the script’s quote.",
      "read_at": "2026-12-29T09:04:29Z"
    },
    {
      "slug": "litime-36v-100ah-obm-bluetooth",
      "page_product": "LiTime 36V 100Ah Lithium Battery for Trolling Motors & Electric Outboard Motors with Bluetooth — 1 Pack 36V 100Ah OBM",
      "identity": "match",
      "identity_note": "The supplied URL selects 1 Pack 36V 100Ah OBM (45454706049244). The Compact battery is listed separately under Recommendation.",
      "price": 879.99,
      "list_price": 1069.99,
      "cart_total": 879.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Local Warehouse Free Shipping",
        "FREE delivery Thu, Dec 31 - Sun, Jan 3"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “36V 100Ah OBM Smart”, “1 Pack 36V 100Ah OBM”, “$879.99”, “$1,069.99”, “FREE delivery Thu, Dec 31 - Sun, Jan 3” and “Add to Cart”. Shopify .js shows 45454706049244, price 87999, compare_at_price 106999 and available true. Cart.js shows “1 Pack 36V 100Ah OBM”, quantity 1, USD total_price 87999 and total_discount 0. The zeroed “Cyber Week Deals End In:” timer disappeared after loading.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The OBM one-pack was available in .js and the cart accepted one at $879.99, confirming the script’s in-stock status. Haiku encountered a bot check, and the live delivery window had shifted one day later than the script’s quote.",
      "read_at": "2026-12-29T09:05:19Z"
    }
  ]
}
```
