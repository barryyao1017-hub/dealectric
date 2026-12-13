```json
{
  "items": [
    {
      "slug": "tesmart-hks801-l23",
      "page_product": "TESmart HKS801-L23 8 Port HDMI KVM Switch 4K30Hz Support RS232/LAN — CA Plug",
      "identity": "match",
      "identity_note": "Opens on CA Plug. Selecting US Plug shows the US sale price and sold-out notice.",
      "price": 143.99,
      "list_price": 239.99,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "In stock! Ships within 1-2 business days."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page “United States (USD $)” opens on “CA Plug”. US Plug page “Sale price $143.99 USD”, “Regular price $239.99 USD”, “Out of stock”. Product .js “US Plug” price 14399, compare_at_price 23999, available false. Cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "price"
        ]
      },
      "why": "The US Plug is sold out at $143.99 on the page and in .js. The script used the default CA Plug’s $239.99 price and a generic “In stock! Ships within 1-2 business days.” line that persists even below the sold-out US option.",
      "read_at": "2026-12-13T12:12:20Z"
    },
    {
      "slug": "tesmart-hks801-m24",
      "page_product": "TESmart HKS801-M24 HDMI 2.1 8K60Hz 8x1 KVM Switch for 8 PCs & 1 Monitor — UK Plug",
      "identity": "match",
      "identity_note": "Opens on For 8 PCs 1 Monitor (8K@60Hz) / UK Plug. US Plug is selectable and sold out.",
      "price": 599.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping · US 3~5 / UK 8~10 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “United States (USD $)”, “HKS801-M24”, “Plug Type: UK Plug”. Selecting “US Plug” shows “$599.00 USD” and “Out of stock”. Product .js “For 8 PCs 1 Monitor (8K@60Hz) / US Plug” price and compare_at_price 59900, available false. No markdown shown. Cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script’s “In stock” applies to the default UK Plug. Selecting US Plug changes the buy box to “Out of stock”, consistent with available false in .js.",
      "read_at": "2026-12-13T12:11:51Z"
    },
    {
      "slug": "tesmart-hks801-p23",
      "page_product": "TESmart HKS801-P23 Upgraded 8 Port HDMI KVM Switch with USB 3.0 (5Gbps), 4K60Hz, and RS232/LAN Control — Upgraded USB3.0 （CA Plug）",
      "identity": "match",
      "identity_note": "Opens on Upgraded USB3.0 （CA Plug）. The matching US Plug option is sold out.",
      "price": 399.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free Shipping · US 3~5 / UK 8~10 Business Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “United States (USD $)”, “HKS801-P23”, “Upgraded USB3.0 （CA Plug）”. Selecting “Upgraded USB3.0 （US Plug）” shows “$399.00 USD” and “Out of stock”. Product .js US price and compare_at_price 39900, available false. No markdown shown. Cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script read “In stock” for the default CA Plug. The US Plug selection shows “Sold Out - Notify me when it’s available” and .js confirms available false.",
      "read_at": "2026-12-13T12:12:06Z"
    },
    {
      "slug": "tesmart-tks202-x4",
      "page_product": "TESmart TKS202-X4 2×2 KVM for Apple Studio Displays | Up to 5K120 / Dual 6K60, Thunderbolt™ 4 Compatible — US Plug",
      "identity": "match",
      "identity_note": "Opens on US Plug for the 2×2 Apple Studio Display KVM.",
      "price": 799.00,
      "list_price": null,
      "cart_total": 799.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Coming soon — available December 15 · Expected to ship around December 15",
        "Free Shipping · US 3~5 / UK 8~10 Business Days"
      ],
      "ships_text": "Dec 15",
      "ships_date": "2026-12-15",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “United States (USD $)”, “TKS202-X4”, “US Plug”, “$799.00 USD”, “Expected to ship around December 15”, “In stock”, “Add to cart”. Product .js US Plug price 79900, compare_at_price null, available true. Cart “US Plug” quantity 1, total 79900 USD cents, discount 0.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": [
          "status"
        ]
      },
      "why": "The US buy box says “Coming soon — available December 15 · Expected to ship around December 15” and the cart accepted one unit, so it ships later. Haiku missed the date above “In stock” and the script stopped at a connection error.",
      "read_at": "2026-12-13T12:15:12Z"
    },
    {
      "slug": "tessan-65w-gan-universal-travel-adapter-wta09",
      "page_product": "TESSAN 65W GaN Universal Travel Adapter WTA09 — 65W",
      "identity": "match",
      "identity_note": "The www URL redirects to tessan.com with variant 51244789793080 selected. The 65W option has two AC outlets and five USB ports, including three USB-C.",
      "price": 50.99,
      "list_price": 56.99,
      "cart_total": 48.45,
      "auto_discounts": [
        {
          "label": "5% OFF over $39.00 NEW",
          "amount": 2.54,
          "applies_in_cart": true,
          "first_order": null
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Shipping calculated at checkout"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “TESSAN 65W GaN Universal Travel Adapter WTA09”, “Wattage: 65W”, “Sale price $50.99”, “Regular price $56.99”, “Add To Cart”. Shopify “US” / “USD”. Product .js “65W” available true. Cart quantity 1, “5% OFF over $39.00 NEW” automatic, 254 cents off, total 4845 USD cents. “NEW” did not specify first-order eligibility. The shipping tab stayed on the description. No 8% offer appeared in this read.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The 65W page offered “Add To Cart”, .js showed available true and the US cart accepted one at $48.45 after the automatic discount. The script reported unknown after a connection failure.",
      "read_at": "2026-12-13T12:20:37Z"
    }
  ]
}
```
