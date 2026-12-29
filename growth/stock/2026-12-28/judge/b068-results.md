```json
{
  "items": [
    {
      "slug": "tivoli-audio-model-one-bt",
      "page_product": "Tivoli Audio Model One BT – Cherry / Silver",
      "identity": "match",
      "identity_note": "The checked color swatch and selected form option both open on Cherry / Silver (33852807643267). No color was specified.",
      "price": 179.99,
      "list_price": null,
      "cart_total": 179.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "FREE SHIPPING ABOVE $299.99"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Model One BT”, “$179.99”, checked “Cherry / Silver”, enabled “ADD TO CART”. US/USD .js “Cherry / Silver” price 17999, compare_at_price null, available true. Cart “Model One BT - Cherry / Silver” × 1, USD $179.99, total_discount 0. Removed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku treated the first swatch, Walnut / Beige, and the out-of-stock message as the selected state. Cherry / Silver was checked, available in .js and accepted in the cart with no shipping delay shown.",
      "read_at": "2026-12-29T10:50:04Z"
    },
    {
      "slug": "tp-link-tapo-c425-kit-v2",
      "page_product": "MagCam 2K Solar QHD Outdoor Security Camera, Tapo C425 Kit V2",
      "identity": "match",
      "identity_note": "The page opens on the single MagCam 2K Solar kit (Default Title), with separate multipack choices.",
      "price": 99.99,
      "list_price": 129.99,
      "cart_total": 99.99,
      "auto_discounts": [
        {
          "label": "$30 off",
          "amount": 30.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Backordered: Expected shipping date of 1/5",
        "Free shipping on orders $49+",
        "Most Orders Ship in 5 Days",
        "Fast Shipping - Most orders delivered in 5 days (Once shipped)"
      ],
      "ships_text": "Jan 5",
      "ships_date": "2027-01-05",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "END OF YEAR SALE",
        "headline": "Up to 55% Off",
        "start": null,
        "end": null,
        "url": "https://us.store.tapo.com/pages/best-deals",
        "announced": false,
        "evidence": "END OF YEAR SALE: Up to 55% Off\nGet your home ready for the new year →"
      },
      "evidence": "Page “MagCam 2K Solar QHD Outdoor Security Camera, Tapo C425 Kit V2”, “$99.99”, “$129.99”, “Save 23%”, “$30 off”, “Backordered: Expected shipping date of 1/5”, “ADD TO CART”. US/USD .js “Default Title” 9999, compare_at_price 12999, available true. Cart “Tapo C425 Kit V2” × 1, USD $99.99, total_discount 0. Removed.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "ships"
        ],
        "script": [
          "ships"
        ]
      },
      "why": "The single kit’s buy box now says “Backordered: Expected shipping date of 1/5”, meaning January 5, 2027. Both readers saw 12/28, so Haiku’s December date and the script’s conclusion that no future date was given are both outdated.",
      "read_at": "2026-12-29T10:50:39Z"
    },
    {
      "slug": "tripp-lite-by-eaton-power-it-ps725b",
      "page_product": "Tripp Lite Power It! 7-Outlet Power Strip PS725B",
      "identity": "match",
      "identity_note": "The Home Depot US page identifies model PS725B, Internet # 326040871. No protection plan was selected.",
      "price": 47.13,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Ship to Store\nJan 4 - Jan 6\n19 ready to ship\n\nFREE",
        "Delivery\nDec 31 - Jan 5\n19 available\n\nFREE"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Winter Storage Savings",
        "headline": "To Make Room For It All",
        "start": null,
        "end": null,
        "url": "https://www.homedepot.com/b/Winter-Savings/N-5yc1vZ1z1w288",
        "announced": false,
        "evidence": "Winter Storage Savings To Make Room For It All"
      },
      "evidence": "US page “Model # PS725B”, “Power It! 7-Outlet Power Strip”, “$47.13”, “19 ready to ship”, “19 available”, “Add to Cart”. One-unit add failed twice. The dialog said “There was a problem adding your item. Please try again.” Cart “There’s Nothing in Here Yet”. Cart banner “Winter Storage Savings To Make Room For It All”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The price and stock controls initially failed to load as Haiku reported. After a reload the page showed “19 ready to ship” and an enabled Add to Cart, confirming the script’s in-stock status even though its count was 22.",
      "read_at": "2026-12-29T10:53:21Z"
    },
    {
      "slug": "ubiquiti-unifi-unas-pro-4",
      "page_product": "Ubiquiti UniFi UNAS Pro 4 (UNAS-Pro-4)",
      "identity": "match",
      "identity_note": "US Store opens on the standalone UNAS Pro 4 without UI Care, drives or cache add-ons.",
      "price": 499.00,
      "list_price": null,
      "cart_total": 549.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “US Store”, “UNAS Pro 4”, “UNAS-Pro-4”, “$499.00”, “$549.00 Surcharge incl.”, “Add to Cart”. Cart “1 item”, “UNAS Pro 4” $499.00, “Memory Surcharge” $50.00, “Subtotal” $549.00. Removed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": []
      },
      "why": "The US buy box and cart line both price the unit at $499.00. Haiku used the $549.00 subtotal, which includes the separately itemized $50.00 Memory Surcharge.",
      "read_at": "2026-12-29T10:54:21Z"
    },
    {
      "slug": "ugreen-magflow-pro-10000mah-qi2-25w-magnetic-power-bank",
      "page_product": "UGREEN MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank with Liquid Cooling – Space Gray",
      "identity": "match",
      "identity_note": "The US page opens on Space Gray. Starlight Blue and Burgundy are also offered.",
      "price": 149.99,
      "list_price": 149.99,
      "cart_total": 149.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Fast & Free Shipping",
        "Expected to be delivered within 5 days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Up to 45% Off",
        "start": null,
        "end": null,
        "url": "https://us.ugreen.com/pages/ugreen-christmas-sales",
        "announced": false,
        "evidence": "Christmas Sale: Up to 45% Off"
      },
      "evidence": "UGREEN US page “MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank with Liquid Cooling”, “Color: Space Gray”, “$149.99”, “$119.99 with code”, “Add to Cart”, “Expected to be delivered within 5 days”. The product bar strikes through $149.99. US/USD .js “Space Gray” price and compare_at_price 14999, available true. Cart “Space Gray” × 1, USD $149.99, total_discount 0. Removed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku encountered a bot check, but the US page loaded here with “Add to Cart” and “Expected to be delivered within 5 days”. The available Space Gray variant went into the cart, confirming the script’s in-stock status.",
      "read_at": "2026-12-29T10:55:16Z"
    }
  ]
}
```
