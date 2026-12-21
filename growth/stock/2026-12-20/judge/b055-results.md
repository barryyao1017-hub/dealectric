```json
{
  "items": [
    {
      "slug": "vevor-c50-50l-car-refrigerator",
      "page_product": "VEVOR C50 12 Volt Refrigerator with APP Control (53 Quart / 50 L)",
      "identity": "match",
      "identity_note": "The title and specifications identify the C50. The picker shows a disabled 40 L alternative.",
      "price": 209.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unavailable",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "VEVOR US page (USD) lists “Model C50” and “Capacity 50L/53 Quart”. The 53 Quart buy box shows “$209.99” and “Discontinue”. The page’s offer data says “https://schema.org/Discontinued”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The C50’s own “Discontinue” status and hidden cart controls support the script’s sold classification, although its “Out of Stock” quote belongs to 40 L. Haiku left availability unknown after the failed cart attempt.",
      "read_at": "2026-12-21T01:54:59Z"
    },
    {
      "slug": "vevor-ic36-38qt-ice-maker-car-refrigerator",
      "page_product": "VEVOR IC36 Portable Car Refrigerator with Ice Making Function, 38 QT Single Zone (36 L)",
      "identity": "match",
      "identity_note": "Opens on 38QT（36L）. The product title says single zone despite the URL.",
      "price": 305.90,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page (USD) shows “Item Model Number IC36” and “38 QT Single Zone Portable Freezer”. The buy box shows “$305.90”, “specification: 38QT（36L）” and “Out of Stock”. “Get $5.00 off for new users” is a coupon to claim.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script matches both the selected 38QT（36L） option and the buy box, which each say “Out of Stock”. Haiku saw the specifications but missed the rendered buy box.",
      "read_at": "2026-12-21T01:55:27Z"
    },
    {
      "slug": "vevor-mcd40d1-42qt-40l",
      "page_product": "VEVOR MCD40D1 12 Volt Car Refrigerator, 42.3 QT / 40 L",
      "identity": "match",
      "identity_note": "Opens on 42QT（40L）, the picker’s rounded label for the 42.3 qt model.",
      "price": 213.90,
      "list_price": null,
      "cart_total": 213.90,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "FREE Shipping Excludes remote areas.",
        "Get it as soon as Wed. Dec. 23",
        "FREE Delivery",
        "Thur. Dec. 24"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page (USD) shows “MCD40D1”, “42.3 qt / 40 L”, “42QT（40L）”, “$213.90”, “In Stock” and “Get it as soon as Wed. Dec. 23”. Cart shows “Qty 1”, “FREE Delivery” on “Thur. Dec. 24” and “Total: $213.90”. The new-user “Extra $5.00 off” did not reduce the total.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s “In Stock” matches the selected 40 L buy box and the cart accepted one for delivery. Haiku missed the buy box, which appears after the specifications and Q&A in the page text.",
      "read_at": "2026-12-21T01:58:08Z"
    },
    {
      "slug": "viewtron-vt-dvr-8",
      "page_product": "Viewtron VT-DVR-8 8 Channel Hybrid DVR / NVR, included 2 TB hard drive and 2-year warranty",
      "identity": "match",
      "identity_note": "Redirects to www.cctvcamerapros.com for the same VT-DVR-8. The default configuration includes the 2 TB drive and 2-year warranty with no optional accessories.",
      "price": 799.99,
      "list_price": 899.99,
      "cart_total": 799.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "FREE SHIPPING on all orders over $99",
        "We offer free shipping to orders inside the continental United States."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page shows “Product Code: VT-DVR-8”, “2TB Video Hard Drive (included)”, “2 Year Warranty (included)”, “Price: $899.99”, “Sale Price: $799.99” and “You save $100.00!”. The FAQ says “We offer free shipping to orders inside the continental United States.” Cart shows “QTY VT-DVR-8” set to 1 and “Total: $799.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock result is confirmed by Add To Cart accepting one VT-DVR-8 at $799.99 with no delayed shipping notice. Its shipping banner alone was inconclusive, and the page body that Haiku missed loaded on retry.",
      "read_at": "2026-12-21T01:59:36Z"
    },
    {
      "slug": "viofo-a329ww-3ch-15-m-plus-15-m-cables",
      "page_product": "VIOFO A329WW 3-Channel 4K Front and Dual 2K Waterproof Camera System, 15M+15M",
      "identity": "match",
      "identity_note": "Opens on 8M+8M at $535.99. Selected 15M+15M (variant 41717487271999) for the page and cart checks.",
      "price": 549.99,
      "list_price": null,
      "cart_total": 473.99,
      "auto_discounts": [
        {
          "label": "Christmas Sale: Automatic US$76 Off",
          "amount": 76.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Normally ships within 2 business days",
        "Free shipping with tracking number"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Save Up to $100 on 4K Dash Cams Through Dec 25",
        "start": null,
        "end": "2026-12-25",
        "url": "https://www.viofo.com/pages/christmas-sale-2026",
        "announced": false,
        "evidence": "Christmas Sale: Save Up to $100 on 4K Dash Cams Through Dec 25 — Shop Deals →"
      },
      "evidence": "US page shows “Dual Waterproof Cable Length: 15M+15M”, “Sale price $549.99”, “Normally ships within 2 business days” and “Free shipping with tracking number”. Product .js lists “15M+15M”, price 54999, compare_at_price null and available true. USD cart shows one “A329WW 3CH” with “15M+15M”, “Christmas Sale: Automatic US$76 Off” and total_price 47399.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku’s in-stock status matches the 15M+15M variant’s available flag and the accepted cart line. The script stopped at the default 8M+8M cable selection.",
      "read_at": "2026-12-21T02:00:38Z"
    }
  ]
}
```
