```json
{
  "items": [
    {
      "slug": "ddpai-n2-front",
      "page_product": "DDPAI N2 Dual",
      "identity": "different_variant",
      "identity_note": "The US page opens on N2 Dual. The only other option adds a hardwire kit. Neither option is front-only.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unavailable",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "DDPAI Holiday Sale",
        "headline": "Up to 20% OFF",
        "start": null,
        "end": "2027-12-24",
        "url": "https://www.ddpai.com/pages/christmas-sale-2026",
        "announced": false,
        "evidence": "DDPAI Holiday Sale | Ends Dec. 24 | Up to 20% OFF"
      },
      "evidence": "US page “USA (EN)” shows “N2 Dual” at “$89.00” with “2K Front and 1K Rear Dual-Cam Setup for Essential Road Protection”. The .js lists only “N2 Dual” and “N2 Dual + Hardwire Kit”, both available. No N2 Front to cart.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The US picker and .js confirm Haiku’s variant mismatch. The script attributed the $89 dual-camera model’s stock to N2 Front, which cannot be ordered here.",
      "read_at": "2026-12-27T10:32:42Z"
    },
    {
      "slug": "ddpai-n5-pro",
      "page_product": "DDPAI N5 Pro – N5 Pro Dual (4K front + 2K rear)",
      "identity": "match",
      "identity_note": "Opens on N5 Pro Dual, the linked variant 51618548220191. The page confirms microSD support but does not verify built-in 64 GB eMMC. The 64GB offer is a separate card.",
      "price": 299.00,
      "list_price": null,
      "cart_total": 299.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Make Christmas gifting extra special with a FREE 64GB card with any N5 Pro purchase — shipped with your order, no need to add to cart."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "DDPAI Holiday Sale",
        "headline": "Up to 20% OFF",
        "start": null,
        "end": "2027-12-24",
        "url": "https://www.ddpai.com/pages/christmas-sale-2026",
        "announced": false,
        "evidence": "DDPAI Holiday Sale | Ends Dec. 24 | Up to 20% OFF"
      },
      "evidence": "Page “USA (EN)”, “N5 Pro Dual”, “4K + 2K Dual Channel”, “Up to 512G MicroSD Storage”, “Sale price $299.00”, “Add to Cart”. No crossed-out price for this setup. .js “N5 Pro Dual” price 29900, compare_at_price 27900 (lower and not displayed), available true. Cart “N5 Pro - N5 Pro Dual” ×1, USD total_price 29900, total_discount 0. Removed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page loaded without the bot check that stopped Haiku. The selected variant was available in .js and accepted in the cart, with no delay notice and the free card “shipped with your order”.",
      "read_at": "2026-12-27T10:33:20Z"
    },
    {
      "slug": "dewalt-dxaeps14-jump-starter-with-500-w-inverter",
      "page_product": "DEWALT 2000-Peak Amp Portable Jump Starter with Digital Compressor, USB and AC Power Bank (DXAEPS14)",
      "identity": "match",
      "identity_note": "The US page opens on the 2000 peak amp model with the 500W AC inverter.",
      "price": 209.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Delivering to 85018",
        "Delivery\nToday\n194 available\n\nFREE"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Home Depot US page “Model # DXAEPS14”, “500W AC inverter”, “Peak Amps : 2000”, “$209.00”, “Delivery Today 194 available” and “Add to Cart”. The $184 offer requires opening a card. Both attempts to add one unit returned “There was a problem adding your item. Please try again.” Both cart checks showed “There’s Nothing in Here Yet”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The buy box initially failed to render as Haiku reported, then showed “Delivery Today 194 available” for this model, confirming the script’s stock reading. The cart error did not report a stock shortage.",
      "read_at": "2026-12-27T10:35:33Z"
    },
    {
      "slug": "dji-matrice-4t",
      "page_product": "DJI Matrice 4T Thermal Drone",
      "identity": "match",
      "identity_note": "The page opens on the only variant, Default Title, with the aircraft, controller and one battery.",
      "price": 6965.00,
      "list_price": null,
      "cart_total": 6965.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "MOST OF OUR PRODUCTS ARE IN STOCK & READY TO SHIP WITHOUT DELAY",
        "IF ANY LEAD TIME IS REQUIRED, WE WILL GET IN TOUCH WITH YOU BEFORE PROCEEDING WITH YOUR ORDER"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “DJI MATRICE 4T THERMAL DRONE”, “$6,965.00”, “ADD TO CART”. Shopify US/USD .js “Default Title”, price 696500, compare_at_price null, available true. Cart “DJI Matrice 4T Thermal Drone” ×1, USD total_price 696500, total_discount 0. Removed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The .js and one-unit cart confirmed availability after rate limiting prevented Haiku’s verification. The page’s conditional lead-time warning applies storewide and gives no specific delay for the Matrice 4T.",
      "read_at": "2026-12-27T10:36:11Z"
    },
    {
      "slug": "dynesspower-pps1800-maker-s-store",
      "page_product": "Dynesspower PPS1800 Portable Power Station 1536Wh LiFePO4 Battery 1800W Solar Generator for Home Backup Camping and RV",
      "identity": "match",
      "identity_note": "The US page opens on the only variant, Default Title, for the PPS1800 (1536Wh, 1800W).",
      "price": 599.99,
      "list_price": 799.99,
      "cart_total": 499.99,
      "auto_discounts": [
        {
          "label": "Spend $500,  Save $100",
          "amount": 100.00,
          "applies_in_cart": true,
          "first_order": false
        },
        {
          "label": "$15 OFF orders of $100+",
          "amount": 15.00,
          "applies_in_cart": false,
          "first_order": false
        },
        {
          "label": "$50 OFF orders of $300+",
          "amount": 50.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Fast shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Dynesspower PPS1800”, “Sale price $599.99”, “Regular price $799.99”, “45 in stock”, “Fast shipping”. .js “Default Title”, price 59999, compare_at_price 79999, available true. Page “Spend More, Save More” advertises $15, $50 and $100 tiers, “Auto-applied at checkout.” Cart PPS1800 ×1 applied only “Spend $500,  Save $100”, USD total_price 49999. Removed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The page initially showed only the navigation Haiku saw, then displayed “45 in stock” for the PPS1800. The .js confirmed availability and the cart accepted one with no delayed shipping notice.",
      "read_at": "2026-12-27T10:36:46Z"
    }
  ]
}
```
