```json
{
  "items": [
    {
      "slug": "teac-w-1200-dual-cassette-deck",
      "page_product": "TEAC W-1200 Dual Cassette Deck - Black",
      "identity": "match",
      "identity_note": "Black opens selected and is the only variant in .js. This page does not show Silver.",
      "price": 599.99,
      "list_price": null,
      "cart_total": 599.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "TEAC USA ships to the continental United States (lower 48) only",
        "Shipping calculated at checkout.",
        "Expected Ship Date 1-4-2027",
        "Backorder Now"
      ],
      "ships_text": "Jan 4",
      "ships_date": "2027-01-04",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “TEAC W-1200 Dual Cassette Deck - Black”, “Regular price” “$599.99 USD”, “Backorder”, “Expected Ship Date 1-4-2027” and “Backorder Now”. Product .js “Black”, price 59999, compare_at_price null, available true. USD cart “TEAC W-1200 Dual Cassette Deck - Black - Black” × 1 at 59999, total_discount 0. The $641.08 cart included a separate $41.09 “Product Warranty Powered by SureBright” line. Both were removed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The fully loaded buy box changed from “Add to cart” to “Backorder Now” with “Expected Ship Date 1-4-2027”, confirming the script’s delayed status and Jan 4 date. Haiku took cart acceptance and .js availability as evidence of immediate shipment.",
      "read_at": "2026-12-19T14:14:20Z"
    },
    {
      "slug": "tenergy-solla-premium-aa-1300mah-12-pack",
      "page_product": "Tenergy Solla Premium Rechargeable NiMH AA Battery, 1300mAh Solar Batteries for Solar Garden Lights, 12 PCS, UL Certified",
      "identity": "match",
      "identity_note": "Single pack option. The title and cart both identify 12 PCS, P/N 19043, despite a conflicting specification reading “Number of Batteries: 8 x AA Rechargeable Batteries”. The separate 8-pack is P/N 19042.",
      "price": 18.99,
      "list_price": null,
      "cart_total": 18.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "In Stock (Free Shipping)",
        "Order now to ship in 1 Business Day"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “1300mAh Solar Batteries for Solar Garden Lights, 12 PCS”, “P/N 19043”, “You Pay:$18.99”, “In Stock (Free Shipping)” and “Order now to ship in 1 Business Day”. Page currency “USD”. Cart “United States”, “YOUR CART (1 ITEM)”, “P/N 19043” $18.99, “Subtotal: $18.99” with no discount, “Tax: $0.95”, “Grand Total: $19.94”. After removal “Your cart is empty”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script missed “In Stock (Free Shipping)” and “Order now to ship in 1 Business Day” directly below the purchase controls. The cart accepted one 12-pack, confirming Haiku’s in-stock reading.",
      "read_at": "2026-12-19T14:15:02Z"
    },
    {
      "slug": "tesmart-hdc202-p23-n",
      "page_product": "HDC202-P23-N Dual 4K60Hz Hybrid KVM Docking Station Kit, 1 PC and 1 Laptop, CA Plug",
      "identity": "match",
      "identity_note": "Opens on CA Plug in the United States storefront. Selected US Plug to verify price and stock.",
      "price": 419.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Coming soon — available December 25 · Expected to ship around December 25",
        "Free Shipping · US 3~5 / UK 8~10 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Deals",
        "headline": "Save Up to 20%!",
        "start": null,
        "end": null,
        "url": "https://www.tesmart.com/collections/sales",
        "announced": false,
        "evidence": "Unwrap Christmas Deals – Save Up to 20%!"
      },
      "evidence": "Page “United States (USD $)”, initially “CA Plug” with “In stock”. Selected “US Plug” shows “$419.99 USD”, “Out of stock” and “Sold Out - Notify me when it’s available”. Product .js “HDC202-P23-USBK-N” price 41999, compare_at_price 41999, available false. No crossed-out price. CA Plug available true. Page “Coming soon — available December 25 · Expected to ship around December 25”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "Selecting US Plug shows “Out of stock” and a notification button, consistent with .js available false. The script quoted a real December 25 availability notice but treated it as an orderable preorder with a ship date, so Haiku was right on both fields.",
      "read_at": "2026-12-19T14:15:42Z"
    },
    {
      "slug": "tesmart-hks201-p23",
      "page_product": "2 Port KVM Switch Kit HDMI 4K60Hz with USB 3.0 Docking Station, 2 PCs 1 Monitor, CA Plug",
      "identity": "match",
      "identity_note": "Opens on CA Plug in the United States storefront. Selected US Plug to verify price and stock.",
      "price": 129.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Christmas Sale · 10% OFF",
          "amount": 13.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping · US 3~5 / UK 8~10 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Save Up to 20%!",
        "start": null,
        "end": null,
        "url": "https://www.tesmart.com/collections/sales",
        "announced": false,
        "evidence": "Unwrap Christmas Deals – Save Up to 20%!"
      },
      "evidence": "Page “United States (USD $)”, initially “CA Plug” with “In stock”. Selected “US Plug” shows “$129.99 USD”, “Out of stock” and “Sold Out - Notify me when it’s available”. Product .js “HKS201-P23-USBK” price 12999, compare_at_price 12999, available false. No crossed-out price. CA Plug available true. Page “Christmas Sale · 10% OFF” “— Auto-applied in cart”. Amount calculated at 10% of the displayed price. The sold-out US variant could not be carted.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script’s “In stock” belongs to the preselected CA Plug. Selecting US Plug changes the buy box to “Out of stock”, and .js confirms available false.",
      "read_at": "2026-12-19T14:15:59Z"
    },
    {
      "slug": "tesmart-hks202-m24",
      "page_product": "HKS202-M24-V2 HDMI 2.1 Dual 4K144Hz KVM Switch Gaming Dock for 2 PCs & 2 Monitors, CA Plug",
      "identity": "match",
      "identity_note": "Opens on CA Plug in the United States storefront. Selected US Plug to verify price and stock. The supplied page identifies the US model as HKS202-M24-V2 and describes the default CA Plug as the older version.",
      "price": 359.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Christmas Sale · 10% OFF",
          "amount": 35.90,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping · US 3~5 / UK 8~10 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Save Up to 20%!",
        "start": null,
        "end": null,
        "url": "https://www.tesmart.com/collections/sales",
        "announced": false,
        "evidence": "Unwrap Christmas Deals – Save Up to 20%!"
      },
      "evidence": "Page “United States (USD $)”, initially “CA Plug” with “Hurry, only 1 item left in stock!”. Selected “US Plug” shows “$359.00 USD”, “Out of stock” and “Sold Out - Notify me when it’s available”. Product .js “HKS202-M24-V2-USBK” price 35900, compare_at_price 35900, available false. No crossed-out price. CA Plug available true. Page “Christmas Sale · 10% OFF” “— Auto-applied in cart”. Amount calculated at 10% of the displayed price. The sold-out US variant could not be carted.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script’s “Hurry, only 1 item left in stock!” applies to the older CA Plug selected on load. The US Plug shows “Sold Out - Notify me when it’s available” and .js reports available false.",
      "read_at": "2026-12-19T14:16:23Z"
    }
  ]
}
```
