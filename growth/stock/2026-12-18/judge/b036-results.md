```json
{
  "items": [
    {
      "slug": "tesmart-hks801-l23",
      "page_product": "TESmart HKS801-L23 8 Port HDMI KVM Switch 4K30Hz Support RS232/LAN — CA Plug",
      "identity": "match",
      "identity_note": "Opens on CA Plug. The same model’s US Plug is listed as sold out.",
      "price": 143.99,
      "list_price": 239.99,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "US 3~5 / UK 8~10 Business Days"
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
      "evidence": "US page “United States (USD $)” shows “Plug Type: CA Plug”, “$239.99 USD” and “US Plug - Sold Out”. Product .js “HKS801-L23-USBK” has “price”:14399, “compare_at_price”:23999, “available”:false. General shipping bar “US 3~5 / UK 8~10 Business Days”. No US unit to cart.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "price"
        ]
      },
      "why": "The US Plug is sold out at $143.99 in .js, matching Haiku on both fields. The script took the selected CA Plug’s $239.99 and the generic “In stock! Ships within 1-2 business days.” message as US availability.",
      "read_at": "2026-12-19T14:18:06Z"
    },
    {
      "slug": "tesmart-hks801-m24",
      "page_product": "TESmart HKS801-M24 HDMI 2.1 8K60Hz 8x1 KVM Switch for 8 PCs & 1 Monitor — UK Plug",
      "identity": "match",
      "identity_note": "Opens on For 8 PCs 1 Monitor (8K@60Hz) / UK Plug. The US Plug is listed as sold out.",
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
      "store_sale": {
        "name": "Christmas Deals",
        "headline": "Save Up to 20%!",
        "start": null,
        "end": null,
        "url": "https://www.tesmart.com/collections/sales",
        "announced": false,
        "evidence": "Unwrap Christmas Deals – Save Up to 20%!"
      },
      "evidence": "Page “United States (USD $)”, “HKS801-M24”, “Plug Type: UK Plug”, “US Plug - Sold Out”, “$599.00 USD” and “Free Shipping · US 3~5 / UK 8~10 Business Days”. Product .js “For 8 PCs 1 Monitor (8K@60Hz) / US Plug” has “price”:59900, “compare_at_price”:59900, “available”:false. No crossed-out price or US unit to cart.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The US Plug shows “Sold Out” and .js confirms available false for 46962690621652. The script’s “In stock” belongs to the selected UK Plug.",
      "read_at": "2026-12-19T14:18:20Z"
    },
    {
      "slug": "tesmart-hks801-p23",
      "page_product": "TESmart HKS801-P23 Upgraded 8 Port HDMI KVM Switch with USB 3.0 (5Gbps), 4K60Hz, and RS232/LAN Control — Upgraded USB3.0 （US Plug）",
      "identity": "match",
      "identity_note": "Opens on Upgraded USB3.0 （US Plug）, the requested US variant.",
      "price": 399.00,
      "list_price": null,
      "cart_total": 339.15,
      "auto_discounts": [
        {
          "label": "Christmas Sale · 15% OFF",
          "amount": 59.85,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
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
        "evidence": "Unwrap Christmas Deals – Save Up to 20%! | Christmas Sale · 15% OFF — Auto-applied in cart"
      },
      "evidence": "Page “HKS801-P23”, “Upgraded USB3.0 （US Plug）”, “$399.00 USD”, “Hurry, only 1 item left in stock!”, “Free Shipping · US 3~5 / UK 8~10 Business Days”. Product .js “HKS801-P23-USBK” has “price”:39900, “compare_at_price”:39900, “available”:true. USD cart “Christmas Sale · 15% OFF”, “amount”:5985, one US Plug at “final_line_price”:33915 and “total_price”:33915. Removed and verified empty.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script matches the current US stock. Haiku’s sold-out flag for 46063988342996 was absent on this read, with one left on the page, available true in .js and one accepted in the cart.",
      "read_at": "2026-12-19T14:18:56Z"
    },
    {
      "slug": "torqeedo-travel-s-essential-package",
      "page_product": "Torqeedo Travel S Essential Package — short shaft motor and Travel Battery",
      "identity": "match",
      "identity_note": "Opens on Travel S Essential Package. The bundle in the US cart contained Travel S (1160-00) and Travel Battery (1166-10).",
      "price": 3398.00,
      "list_price": null,
      "cart_total": 3398.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Immediate shipping",
        "Immediate shipping",
        "Thank you for your order! We're taking a short holiday break soon – all orders placed from now on will be shipped starting in January."
      ],
      "ships_text": "starting in January",
      "ships_date": "2027-01-05",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Travel S”, “Essential Package”, “$3,398.00”, “plus shipping charges”. Motor and Battery each say “Immediate shipping”. Visible “Looking forward to the New Year!” dialog says “all orders placed from now on will be shipped starting in January.” US cart “Product Bundle”, “Travel S” $1,799.00 and “Travel Battery” $1,599.00, “Value of goods $3,398.00” plus shipping. Removed bundle and confirmed empty.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The United States cart accepted the package for $3,398.00, so the script’s country restriction did not apply. The holiday dialog delays all orders until January despite both component labels, matching Haiku’s timing (Jan 5 is an early-January estimate, with no exact day printed).",
      "read_at": "2026-12-19T14:19:48Z"
    },
    {
      "slug": "tripp-lite-by-eaton-power-it-ps725b",
      "page_product": "Tripp Lite Power It! 7-Outlet Power Strip, Model # PS725B",
      "identity": "match",
      "identity_note": "Home Depot US item 326040871 matches the requested model. No variant picker was shown.",
      "price": 47.13,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Ship to Store\nDec 24 - Dec 29\n33 ready to ship",
        "Delivery\nDec 23 - Dec 28\n33 available"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Shop Tripp Lite”, “Power It! 7-Outlet Power Strip”, “Model # PS725B”, “Internet # 326040871”, “$47.13”, “Delivering to 85018”, “33 ready to ship”, “33 available”, “Add to Cart”. One unit with “No thanks” for protection returned “There was a problem adding your item. Please try again.” Cart “There’s Nothing in Here Yet”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The first load lacked the buy box Haiku could not find, but a reload showed $47.13, “33 ready to ship” and “33 available”, confirming the script’s stock reading. The cart failed to add one unit on two attempts, so no cart total could be verified.",
      "read_at": "2026-12-19T14:21:43Z"
    }
  ]
}
```
