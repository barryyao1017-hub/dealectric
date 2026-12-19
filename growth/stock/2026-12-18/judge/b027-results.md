```json
{
  "items": [
    {
      "slug": "pococo-galaxy-projector",
      "page_product": "POCOCO Galaxy Projector | Star Projector — Blue & Pink",
      "identity": "match",
      "identity_note": "The supplied URL selects Blue & Pink, variant 44855819632791.",
      "price": 99.99,
      "list_price": 109.99,
      "cart_total": 99.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Local Warehouse : (US/DE/FR/CA/ES/IT)",
        "Delivery in 3-7 days",
        "If out of stock, ships from factory",
        "Delivery in 7-15 days",
        "Shipping：Estimate delivery time: within 7-14 business days from the shipment date. All purchases are free shipping!",
        "Items in your order may ship at different times, depending on availability."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Christmas Special at Checkout",
        "start": null,
        "end": null,
        "url": "https://pococo.com/pages/christmas-mega-sale",
        "announced": false,
        "evidence": "🎄 Christmas Sale 🎄"
      },
      "evidence": "US page initially showed “Sale price $99.99”, “Regular price $109.99”, “Blue & Pink” and “Add to cart”. The loaded offer showed “$76.00”, “Christmas Special at Checkout” and “Coupon: XMAS26”. Page shipping block said “Delivery in 3-7 days”. Product .js returned Blue & Pink, 9999, 10999, available true. Cart.js showed one projector, USD 9999, total_discount 0, no gift lines or discount applications. Removed it and verified zero items.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "Haiku's $99.99 matches the selected variant in .js and the one-unit no-code cart. The script took the $76 checkout coupon offer as the price before codes.",
      "read_at": "2026-12-19T13:37:19Z"
    },
    {
      "slug": "powerex-maha-energy-mh-c800s",
      "page_product": "Powerex MH-C800S Charger",
      "identity": "match",
      "identity_note": "The page names the MH-C800S directly. The updated MH-C940 is a separate link.",
      "price": 49.95,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "FREE SHIPPING ON ALL USA ORDERS OVER $50"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Powerex MH-C800S Charger”, “$49.95”, currency “USD”, banner “FREE SHIPPING ON ALL USA ORDERS OVER $50”. The product form shows “Current Stock:” without an order button. The price block carries “http://schema.org/OutOfStock” and page og:availability is “oos”. Cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The MH-C800S is sold out per its own price block and has no Add to Cart control. The script left status unknown based on the empty “Current Stock:” line alone.",
      "read_at": "2026-12-19T13:37:44Z"
    },
    {
      "slug": "powerex-maha-energy-mh-c801d",
      "page_product": "Powerex MH-C801D Charger",
      "identity": "match",
      "identity_note": "The page names the MH-C801D directly. The updated MH-C980 is a separate link.",
      "price": 74.95,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "FREE SHIPPING ON ALL USA ORDERS OVER $50"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Powerex MH-C801D Charger”, “$74.95”, currency “USD”, banner “FREE SHIPPING ON ALL USA ORDERS OVER $50”. The product form shows “Current Stock:” without an order button. The price block carries “http://schema.org/OutOfStock” and page og:availability is “oos”. Cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The MH-C801D is sold out per its own price block and has no Add to Cart control. The script left status unknown based on the empty “Current Stock:” line alone.",
      "read_at": "2026-12-19T13:37:58Z"
    },
    {
      "slug": "prusa-core-one-l-plus",
      "page_product": "Prusa CORE One L+ — Power Cable (US), Handbook (EN)",
      "identity": "match",
      "identity_note": "Opened on CORE One L+ with no extra sheet, filtration or INDX Toolchanger.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "New orders have a leadtime 7–8 weeks",
        "Please note that other items in the order may affect the total leadtime.",
        "Prusa USS Drybox - reserved"
      ],
      "ships_text": "7–8 weeks",
      "ships_date": "2027-02-13",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale 2026",
        "headline": "Check Out Gift Ideas and Holiday Sale 2026!",
        "start": null,
        "end": null,
        "url": "https://www.prusa3d.com/category/holiday-sale-2026/",
        "announced": false,
        "evidence": "Check Out Gift Ideas and Holiday Sale 2026!"
      },
      "evidence": "Page “Prusa CORE One L+”, “Ship to United States · USD”, “Power Cable (US), Handbook (EN)”, “Add to cart”. Page and cart “New orders have a leadtime 7–8 weeks”. Product price text “$1,850.93” had visibility hidden even after reload. Cart quantity 1, five “gift” lines including “Prusa USS Drybox - reserved” with no separate date. No visible printer price or total. Removal confirmed by “Your shopping cart is empty”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The US buy box and cart both give a 7–8 week lead time, which puts the eight-week endpoint on February 13, 2027. The script quoted the wait but left the shipping fields empty.",
      "read_at": "2026-12-19T13:39:45Z"
    },
    {
      "slug": "prusa-core-one-plus-gen-2-assembled",
      "page_product": "Prusa CORE One+ (Gen 2) — Assembled, Power Cable (US), Handbook (EN)",
      "identity": "match",
      "identity_note": "The Assembled option was marked aria-current=\"page\". Kit links to a separate product.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "High Demand - Estimated leadtime 3–4 weeks.",
        "Note that other items in the order may affect the total leadtime."
      ],
      "ships_text": "3–4 weeks",
      "ships_date": "2027-01-16",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale 2026",
        "headline": "Check Out Gift Ideas and Holiday Sale 2026!",
        "start": null,
        "end": null,
        "url": "https://www.prusa3d.com/category/holiday-sale-2026/",
        "announced": false,
        "evidence": "Check Out Gift Ideas and Holiday Sale 2026!"
      },
      "evidence": "Page “Prusa CORE One+ (Gen 2)”, “Assembled”, “Ship to United States · USD”, “Add to cart”. Page and cart “High Demand - Estimated leadtime 3–4 weeks.” The selected variant and buy box had “$1,202.78” hidden by CSS. The visible “from $1,299” was in a comparison table. Cart quantity 1, three “gift” lines, no visible printer price or total. Removal confirmed by “Your shopping cart is empty”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The assembled printer's buy box and cart give a 3–4 week lead time, ending January 16, 2027 at four weeks. The script rounded that wait to mid-January and used January 15, a day early.",
      "read_at": "2026-12-19T13:40:39Z"
    }
  ]
}
```
