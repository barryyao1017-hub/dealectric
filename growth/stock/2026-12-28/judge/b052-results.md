```json
{
  "items": [
    {
      "slug": "marshall-monitor-iii-anc",
      "page_product": "Monitor III A.N.C. — Cream",
      "identity": "match",
      "identity_note": "The US page opens on Cream, product 1009077.",
      "price": 379.99,
      "list_price": null,
      "cart_total": 379.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "FREE DELIVERY",
        "Estimated: 2 Business Days",
        "Get it by Thu Dec 31"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “MONITOR III A.N.C.”, “Colour” → “Cream”, “$ 379.99”, “ADD TO BAG”, “FREE DELIVERY”, “Estimated: 2 Business Days”. Cart “MONITOR III A.N.C.”, “CREAM”, quantity 1, “DISCOUNT” −$0.00, “TOTAL” $379.99, “Get it by Thu Dec 31”. The page offers “10% off your first purchase” with signup.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The enabled Add to Bag button, one unit in the cart and delivery by Dec 31 confirm current stock. The script treated the lack of a separate dispatch note as unknown.",
      "read_at": "2026-12-29T09:21:45Z"
    },
    {
      "slug": "microsoft-xbox-wireless-headset-2024",
      "page_product": "Microsoft Xbox Wireless Headset Xbox Series X/S, Xbox One, and Windows Devices — New",
      "identity": "match",
      "identity_note": "The page opens on New and describes the 2024 headset’s 20-hour battery life.",
      "price": 119.99,
      "list_price": null,
      "cart_total": 119.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Delivery: Ship to Home",
        "Ship to Home - $7.99 · FREE for Pros on $54+. Exclusions apply",
        "2-3 business days",
        "Due to Lithium Battery Restrictions, some shipping options are unavailable.",
        "Ships to U.S. Addresses Only"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Microsoft Xbox Wireless Headset”, “up to 20 hours of battery life”, “New”, “$119.99”, “Add to Cart”, “Ships to U.S. Addresses Only”. Cart “Ship To Home: 1 Item”, “Condition: New”, “2-3 business days”, “Subtotal (1 item)” $119.99. “Estimated Total” $137.10 includes $7.99 shipping and $9.12 estimated tax.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The purchase controls appeared after the initial render, which explains Haiku’s unknown status. The active Add to Cart button and accepted shipment for one headset in “2-3 business days” confirm the script’s in-stock reading.",
      "read_at": "2026-12-29T09:22:43Z"
    },
    {
      "slug": "minn-kota-trolling-motor-battery-power-center-1820175-no-longer",
      "page_product": "Minn Kota Trolling Motor Power Center — MIN1820175",
      "identity": "match",
      "identity_note": "The displayed item number matches 1820175. There is no variant picker.",
      "price": 94.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Backordered"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Minn Kota Trolling Motor Power Center”, “Item #: MIN1820175”, “Quantity:”, “Out of stock”, “Price:”, “$94.99”, “Backordered”. No active Add to Cart control.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The page initially had no body, as Haiku reported. Once rendered, the quantity section showed “Out of stock” for MIN1820175 with no way to order, confirming the script’s sold-out status.",
      "read_at": "2026-12-29T09:23:24Z"
    },
    {
      "slug": "monsgeek-fun60-ultra",
      "page_product": "FUN60 Ultra — Tri-mode (ANSI), Shine-through PBT-OEM (Black), Supported (TMR Sensor)",
      "identity": "match",
      "identity_note": "The page opens on this configuration. The request specifies no other option.",
      "price": 89.99,
      "list_price": null,
      "cart_total": 89.99,
      "auto_discounts": [],
      "availability": "preorder",
      "ship_words": [
        "Pre-order products will begin shipping gradually in late January.",
        "On Backorder",
        "I understand that this is a Pre-Ordered Product so it will not ship instantly."
      ],
      "ships_text": "late January",
      "ships_date": "2027-01-25",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “USD”, “FUN60 Ultra”, “On Backorder”, “$89.99”, “Pre-order products will begin shipping gradually in late January.” Cart “Tri-mode (ANSI) Shine-through PBT-OEM (Black) Supported (TMR Sensor)”, quantity 1, “Subtotal” $89.99, “Total” $89.99 for the keyboard alone.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "Haiku caught the page before the body loaded. The selected $89.99 option required a preorder acknowledgement, the cart accepted one keyboard and the page says shipping begins gradually in late January, confirming both script fields.",
      "read_at": "2026-12-29T09:24:30Z"
    },
    {
      "slug": "monsgeek-fun60-ultra-tmr-tri-mode",
      "page_product": "FUN60 Ultra TMR — Black (OEM Profile Keycaps), Tri-mode",
      "identity": "match",
      "identity_note": "The page opens on Black, USB-C Wired at $79.99. Standard Black and White tri-mode showed “Out of Stock”. Both Black (OEM Profile Keycaps) and Black (Korean Keycaps) offered tri-mode preorders, so I carted the OEM option.",
      "price": 89.99,
      "list_price": null,
      "cart_total": 89.99,
      "auto_discounts": [],
      "availability": "preorder",
      "ship_words": [
        "On Backorder",
        "I understand that this is a Pre-Ordered Product so it will not ship instantly.",
        "Pre-orders are expected to ship around January 25."
      ],
      "ships_text": "Jan 25",
      "ships_date": "2027-01-25",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “USD”, “FUN60 Ultra TMR”, “Tri-mode”, “On Backorder”, “$89.99”, “Pre-orders are expected to ship around January 25.” Cart “Black (OEM Profile Keycaps) Tri-mode”, quantity 1, “Total” $89.99 after removing optional “Xcotton Shipping-Protection” of $1.80.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "Haiku could not confirm the selection, but the OEM tri-mode buy box required a preorder acknowledgement and the cart accepted one unit. The page confirms the script’s preorder status and Jan 25 estimate, though its $79.99 price belongs to USB-C Wired.",
      "read_at": "2026-12-29T09:26:00Z"
    }
  ]
}
```
