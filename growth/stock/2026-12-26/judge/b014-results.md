```json
{
  "items": [
    {
      "slug": "bambu-lab-x2d-2",
      "page_product": "Bambu Lab X2D – X2D",
      "identity": "match",
      "identity_note": "Opens on X2D AMS Combo at $799.00. Selected the standalone X2D (id 720069852747550724).",
      "price": 599.00,
      "list_price": 649.00,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Saving $50.00 USD",
          "amount": 50.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping in 48 contiguous states",
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": "Christmas Bundles & festive savings!",
        "start": null,
        "end": null,
        "url": "https://us.store.bambulab.com/pages/christmas-new-year-sale",
        "announced": false,
        "evidence": "🎁 Holiday Sale | 🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>"
      },
      "evidence": "US page: “United States”, “Bambu Lab X2D”, selected “X2D”, “$599.00 USD”, struck “Typical Price: $649.00 USD”, “Saving $50.00 USD”. Disabled “sold out” and “Notify Me When Available”. Order Info says “within 1-3 business days once it is processed” but gives no X2D restock date. Product .js returned 404. Cart skipped for sold-out option.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": [
          "status"
        ]
      },
      "why": "The standalone X2D showed “sold out” with no ETD, so neither status fits and Haiku’s Jan 9 backorder was absent. The script correctly returned no date, but its “ETD: Ship around January 21, 2027” appeared on the AMS Combo.",
      "read_at": "2026-12-27T09:21:10Z"
    },
    {
      "slug": "bandolier-rae-magnet-duet-wallet-black-gold",
      "page_product": "Rae Magnet Duet Wallet Crossbody Phone Case - Black/Gold (iPhone 18 Pro Max)",
      "identity": "match",
      "identity_note": "Opens on Black/Gold with “Select size”. No size specified in the request, so I used the first available option, iPhone 18 Pro Max.",
      "price": 159.60,
      "list_price": 168.00,
      "cart_total": 159.60,
      "auto_discounts": [
        {
          "label": "5% OFF",
          "amount": 8.40,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free Shipping on All Orders $150+"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "End of Year Sale",
        "headline": "Up to 50% Off Sitewide",
        "start": null,
        "end": null,
        "url": "https://www.bandolierstyle.com/collections/end-of-year-sale-2026",
        "announced": false,
        "evidence": "End of Year Sale: Up to 50% Off Sitewide"
      },
      "evidence": "Page: “Rae Magnet Duet”, “BLACK/GOLD”, “5% OFF”, “$168.00”, “$159.60”, “Free Shipping on All Orders $150+”. Shipping + Returns did not expand. Shopify US/USD .js: “18 / iPhone Pro Max”, price 15960, compare_at_price 16800, available true. Cart: “Rae Magnet Duet in Black/Gold” × 1, USD 159.60, total_discount 0. Removed and verified empty.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku’s in-stock status was confirmed by .js and the cart at the current $159.60 sale price. The script’s “iPhone 16 - Sold out” and “iPhone 15 Pro Max - Sold out” applied only to those sizes.",
      "read_at": "2026-12-27T09:22:44Z"
    },
    {
      "slug": "behringer-nx3000d",
      "page_product": "Behringer NX3000D 3,000W Power Amplifier With DSP",
      "identity": "match",
      "identity_note": "Item #1500000236164, new. No optional Pro Coverage added.",
      "price": 339.00,
      "list_price": null,
      "cart_total": 339.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Backordered",
        "Free Delivery",
        "Special order: Place an order for this item today and we’ll get it to you soon.",
        "Item is backordered"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Post-Holiday Deals",
        "headline": "Up to 30% Off Post-Holiday Deals",
        "start": null,
        "end": "2027-01-06",
        "url": "https://www.guitarcenter.com/Great-Deals.gc?icid=426911",
        "announced": false,
        "evidence": "Up to 30% Off Post-Holiday Deals—Thru Jan. 6"
      },
      "evidence": "US page: “Behringer NX3000D 3,000W Power Amplifier With DSP”, “$339.00”, “Add to Cart”, “Shipping”, “Backordered”, “Special order: Place an order for this item today and we’ll get it to you soon.” Cart: “Item is backordered”, “Cart(1 items)”, “Item# 1500000236164”, “Estimated Total: $339.00”. No dispatch date or discount shown. “Item has been removed.”",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The page invites a special order and the cart accepted one unit as “Backordered” with no date, matching Haiku’s delayed status. The script treated “Notify me when in stock” as a bar to ordering.",
      "read_at": "2026-12-27T09:24:36Z"
    },
    {
      "slug": "belkin-12-outlet-home-office-surge-protector-8-ft-sra009p12tt8",
      "page_product": "Connect 12-Outlet Home/Office Surge Protector with 8-foot cord",
      "identity": "match",
      "identity_note": "Opened directly on SRA009p12tt8, the requested 12-outlet model with an 8-foot cord.",
      "price": 29.99,
      "list_price": null,
      "cart_total": 29.99,
      "auto_discounts": [
        {
          "label": "Buy any 2 eligible items, get 15% off.",
          "amount": null,
          "applies_in_cart": true,
          "first_order": false
        },
        {
          "label": "Buy any 3 or more, get 25% off.",
          "amount": null,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast and free shipping",
        "Free 2-Day Shipping on $100+",
        "Free Standard Shipping on $75+"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page: “United States”, “12-Outlet Home/Office Surge Protector with 8-foot cord”, “SKU: SRA009p12tt8”, “$29.99”, “Add To Cart”. Cart: “Items (1) $29.99”, “Estimated total $29.99”. Page: “Free 2-Day Shipping on $100+”, “Free Standard Shipping on $75+”. “Bundle & save” applies automatically at 2 or 3+ eligible items only. No one-unit discount. Cart confirmed empty after removal.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page loaded with an enabled “Add To Cart” for SRA009p12tt8, and the cart accepted one at $29.99 with no delay notice. Haiku’s blank page prevented it from confirming stock.",
      "read_at": "2026-12-27T09:25:38Z"
    },
    {
      "slug": "belkin-boostcharge-compact-usb-c-charger-45w-plus-usb-c-cable",
      "page_product": "BoostCharge Compact USB-C Wall Charger 45W + USB-C Cable (White)",
      "identity": "match",
      "identity_note": "Opens on 30W Standalone, SKU WCA008dqWH. Selected “45W + USB-C to USB-C Cable”, single pack, SKU WCA013dq1MWH-B6.",
      "price": 39.99,
      "list_price": null,
      "cart_total": 39.99,
      "auto_discounts": [
        {
          "label": "Buy any 2 eligible items, get 15% off.",
          "amount": null,
          "applies_in_cart": true,
          "first_order": false
        },
        {
          "label": "Buy any 3 or more, get 25% off.",
          "amount": null,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast and free shipping",
        "Free 2-Day Shipping on $100+",
        "Free Standard Shipping on $75+"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page: “United States”, “Compact USB-C Wall Charger 45W + USB-C Cable”, “SKU: WCA013dq1MWH-B6”, “$39.99”, “Add To Cart”. Cart: “White”, “Model: 45W + USB-C to USB-C Cable”, “Items (1) $39.99”, “Estimated total $39.99”. Page: “Free 2-Day Shipping on $100+”, “Free Standard Shipping on $75+”. “Bundle & save” applies automatically at 2 or 3+ eligible items only. No one-unit discount. Cart confirmed empty after removal.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script quoted the 30W default and the 45W option without resolving availability. Selecting the single 45W cable bundle showed “Add To Cart”, and the cart accepted one at $39.99 with no delay notice.",
      "read_at": "2026-12-27T09:26:27Z"
    }
  ]
}
```
