```json
{
  "items": [
    {
      "slug": "vevor-t60-12v-car-refrigerator-63-qt-dual-zone",
      "page_product": "VEVOR 12 Volt Refrigerator, 63 Qt Dual Zone Car Fridge Freezer w/App Control & Wheels",
      "identity": "match",
      "identity_note": "The US page opens on model T60, 60L / 63 Quart, SKU FTBZPE60L110V2ZNTV1.",
      "price": 292.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "$5.00 off first $99.00+ order",
          "amount": 5.00,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "sold_out",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "VEVOR US page: “USD”, “Model T60”, “Capacity 60L / 63 Quart”. Buy box: “$292.99” (data-currency=\"292.99\"), “Discontinue”. “$5.00 off first $99.00+ order” appears in the sign-in prompt. No cart test was possible for this discontinued item.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The T60 buy box says “Discontinue” in place of an order button. The script reported no shipping note and missed the explicit stock status.",
      "read_at": "2026-12-29T11:13:23Z"
    },
    {
      "slug": "viewsonic-va1655-15-6-inch-portable-monitor",
      "page_product": "ViewSonic 15.6\" Portable 1080p IPS Monitor with USB-C and mini-HDMI | VA1655",
      "identity": "match",
      "identity_note": "Opens on VA1655 - USB-C 15W Power Delivery. The main form and cart both identify VA1655.",
      "price": 109.99,
      "list_price": null,
      "cart_total": 109.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page: “VA1655”, “$109.99 USD”, “Availability: In Stock”, “Add to Cart”. Cart: “Region : United States”, “VA1655”, quantity 1, “Subtotal $109.99”, “Tax (Estimate) $16.50”, “Order Total $126.49”. The unit total excludes estimated tax.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The main VA1655 button was disabled while the page loaded, then enabled after about a minute. The cart accepted one VA1655 at $109.99, confirming “In Stock” and explaining Haiku’s premature sold-out call.",
      "read_at": "2026-12-29T11:15:08Z"
    },
    {
      "slug": "viewsonic-vg1457-dual-14-inch-portable-monitor",
      "page_product": "ViewSonic 14\" WUXGA Dual Screen Portable Monitor with USB-C and Protective Case | VG1457",
      "identity": "match",
      "identity_note": "Opens on VG1457 with two foldable 14-inch displays and a protective case.",
      "price": 349.99,
      "list_price": null,
      "cart_total": 349.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page: “VG1457”, “Two foldable 14\" WUXGA displays”, “$349.99 USD”, “Availability: In Stock”. US cart: “VG1457”, quantity 1, “Subtotal $349.99”, “Tax (Estimate) $52.50”, “Order Total $402.49”. The unit total excludes estimated tax.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The main VG1457 “Add to Cart” button looked dim but was enabled and accepted one unit at $349.99. Haiku reported it disabled, while the cart confirmed the page’s “In Stock” label.",
      "read_at": "2026-12-29T11:15:53Z"
    },
    {
      "slug": "viewtron-vt-dvr-8",
      "page_product": "Viewtron VT-DVR-8, 8 Channel DVR, Hybrid DVR, NVR, BNC CCTV Security Camera, IP Camera",
      "identity": "match",
      "identity_note": "Opens with “2TB Video Hard Drive (included)” and “2 Year Warranty (included)”. Cart tested without optional accessories.",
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
      "evidence": "Page: “Product Code: VT-DVR-8”, “2TB Video Hard Drive (included)”, “Price: $899.99”, “Sale Price: $799.99”, “We offer free shipping to orders inside the continental United States.” US shopping cart: “QTY VT-DVR-8” 1, “Total: $799.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The store’s Add to cart button led to a cart showing one VT-DVR-8 at $799.99 with no delayed shipping notice. Haiku left status unknown because it did not see that cart line.",
      "read_at": "2026-12-29T11:16:43Z"
    },
    {
      "slug": "viofo-a329ww-3ch-15-m-plus-15-m-cables",
      "page_product": "VIOFO A329WW 3-Channel 4K Front and Dual 2K Waterproof Camera System – 15M+15M",
      "identity": "match",
      "identity_note": "The page opens on 8M+8M at $535.99. The cable picker offers 15M+15M, confirmed on variant 41717487271999.",
      "price": 549.99,
      "list_price": null,
      "cart_total": 493.99,
      "auto_discounts": [
        {
          "label": "$56USD Off Auto-applied Discount",
          "amount": 56.00,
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
      "store_sale": null,
      "evidence": "US page: “A329WW 3CH”, “Dual Waterproof Cable Length: 15M+15M”, “$549.99”, “Normally ships within 2 business days”, “Free shipping with tracking number”. Product .js: “15M+15M”, price 54999, compare_at_price null, available true. Cart .js: “15M+15M” × 1, “$56USD Off Auto-applied Discount” ($56.00), total USD $493.99.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script read the default “8M+8M” selection and left status unknown. The 15M+15M variant shows available true in .js, ships normally within two business days and was accepted in the cart.",
      "read_at": "2026-12-29T11:17:43Z"
    }
  ]
}
```
