```json
{
  "items": [
    {
      "slug": "vyncs-basic-4g-plus",
      "page_product": "Vyncs Basic 4G+",
      "identity": "match",
      "identity_note": "Basic 4G+ has its own Buy Now button on the plan comparison page. The yearly price includes the device and one year of service.",
      "price": 99.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Ships Same Business Day."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page, Basic card: “Vyncs Basic 4G+”, “$99.99*”, “Plus One-time $45.99 activation fee”, “Buy Now”. Pricing header: “Ships Same Business Day.” The Basic link targets /Checkout/Checkout.aspx?p=basic&q=1. No separate cart was available.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The page explicitly says “Ships Same Business Day.” Haiku left stock unknown because Buy Now leads straight to checkout, but the shipping statement covers Basic and confirms the script’s status.",
      "read_at": "2026-12-27T13:55:59Z"
    },
    {
      "slug": "windsoleil-600-watt-off-grid-solar-plus-wind-hybrid-kit",
      "page_product": "WindSoleil 600-Watt Off-Grid Solar + Wind Hybrid Kit",
      "identity": "match",
      "identity_note": "Single kit with a 400-Watt turbine, two 100-Watt panels and a battery. No variant picker.",
      "price": 1950.00,
      "list_price": 2100.00,
      "cart_total": 1950.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page: “WindSoleil 600-Watt Off-Grid Solar + Wind Hybrid Kit”, “Sale Price: $1,950.00”, “Original Price: $2,100.00”, “Add To Cart”. US cart (USD): “1x”, “WindSoleil 600-Watt Off-Grid Solar + Wind Hybrid Kit”, “Subtotal $1,950.00”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The cart accepted one kit at $1,950.00 and the page gave no delayed shipping notice for any component. Haiku left status unknown without cart confirmation, while the script correctly reported it in stock.",
      "read_at": "2026-12-27T13:57:46Z"
    },
    {
      "slug": "wooting-80he",
      "page_product": "Wooting 80HE - ANSI / Zinc Alloy / White",
      "identity": "match",
      "identity_note": "The US configurator opens on Prebuilt with no layout selected. Selecting ANSI sets the style to Zinc Alloy / White.",
      "price": 249.99,
      "list_price": null,
      "cart_total": 249.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "We ship from the US! State sales tax applies.",
        "1 item in back-order · Latest expected at warehouse on 29 Dec 2026.",
        "The order ships once all parts are available.",
        "Expected at warehouse on 29 Dec 2026. Batch: NA-white-1.",
        "Back-order",
        "Estimated Delivery\n\n1 – 6 January 2027",
        "Expected at Warehouse\n\n29 December 2026"
      ],
      "ships_text": "Dec 29",
      "ships_date": "2026-12-29",
      "waiting_item": "Wooting 80HE - ANSI / Zinc Alloy / White (batch NA-white-1)",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US configurator: “Wooting 80HE - ANSI / Zinc Alloy / White”, “Current total $249.99”, “Expected at warehouse on 29 Dec 2026. Batch: NA-white-1.”, “Add to cart”. Cart: “1 items total”, “Back-order”, “Total $249.99”. Dec 29 is the warehouse estimate. The store gives no exact dispatch date.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": [
          "status"
        ]
      },
      "why": "Haiku attributed the Module’s “Sold out” badge to the prebuilt keyboard, but the cart accepted the ANSI model. The script missed the configurator and cart back-order notice for batch NA-white-1, expected at the warehouse December 29.",
      "read_at": "2026-12-27T13:59:21Z"
    },
    {
      "slug": "xebec-snap-stack-bundle-snap-dual-screen-plus-stack-up-mount",
      "page_product": "Snap Stack Bundle - 45280058671156",
      "identity": "match",
      "identity_note": "The product form defaults to variant 47056994041908 (45280058671156). The bundle includes the Snap Dual-Screen and Snap Stack-up Mount, plus a phone charger and mount, case and AirStand.",
      "price": 784.00,
      "list_price": 884.00,
      "cart_total": 884.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "FREE USA SHIPPING",
        "FREE US SHIPPING"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "HOLIDAY SALE",
        "headline": "Get $129 OFF Tri-Screen 3",
        "start": null,
        "end": null,
        "url": "https://www.thexebec.com/products/xebec-tri-screen-3",
        "announced": false,
        "evidence": "Cart banner: “HOLIDAY SALE - Get $129 OFF Tri-Screen 3”"
      },
      "evidence": "Rendered US page: “SNAP STACK BUNDLE”, “Snap Dual-Screen (Snap Bracket + Snap Screen 13\")”, “Snap Stack-up Mount”, “$884” crossed out, “$784”, “ADD TO CART”, “FREE USA SHIPPING”. Product .js: “45280058671156”, price 88400, compare_at_price 88400, available true. Cart: “Snap Stack Bundle”, “Subtotal $884.00”. /cart.js showed USD, item_count 1 and total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The initially blank page finished rendering and showed Add to Cart with no shipping delay. Haiku stopped at the blank page, while the available variant and successful one-unit cart confirmed the script’s in-stock status.",
      "read_at": "2026-12-27T14:00:38Z"
    },
    {
      "slug": "xencelabs-pen-tablet-medium",
      "page_product": "Xencelabs Pen Tablet Medium — Medium Standard (BPH1212W-A)",
      "identity": "match",
      "identity_note": "Medium Standard opens selected. The box includes the 3 Button Pen and Thin Pen. Quick Keys is a separate optional accessory.",
      "price": 249.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "U.S. Sales Temporarily Unavailable Due to Low Stock | Restock Date TBA | Canada Only",
        "Free Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page: “English/USD”, “Xencelabs Pen Tablet Medium”, “Version:Medium Standard”, “Total: US$249.99”, “Two Pens Included”. Optional “Xencelabs Quick Keys” is “US$79.99”. Banner: “U.S. Sales Temporarily Unavailable Due to Low Stock | Restock Date TBA | Canada Only”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US banner confirms a stock-related sales suspension despite the general Add to Cart button. Haiku left status unknown when the product body failed to load, but the full Medium Standard page retained the Canada-only restriction.",
      "read_at": "2026-12-27T14:01:05Z"
    }
  ]
}
```
