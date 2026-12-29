```json
{
  "items": [
    {
      "slug": "asus-rog-azoth-96-he",
      "page_product": "ROG Azoth 96 HE Gaming Keyboard, Black (90MP040H-BKAA20)",
      "identity": "match",
      "identity_note": "The US ROG page links directly to the ASUS Store listing for the black keyboard.",
      "price": 259.99,
      "list_price": 359.99,
      "cart_total": 259.99,
      "auto_discounts": [
        {
          "label": "SAVE $100.00",
          "amount": 100.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping\nFor orders over $29.99",
        "Most orders ship out within 24 hours"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "ROG USA page “ROG Azoth 96 HE Gaming Keyboard”, “ASUS Store Price”, “$259.99”, “$359.99”, “BUY NOW”. ASUS Store “Part Number: 90MP040H-BKAA20”, “Add to Cart”, “$359.99 SAVE $100.00”, “Most orders ship out within 24 hours”. US cart “ROG Azoth 96 HE”, “Black”, “1”, “Total $259.99”. Savings already included in the page price.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": [
          "status"
        ]
      },
      "why": "The US page loaded “BUY NOW” after “Where to buy” appeared, and the ASUS cart accepted one at $259.99. Haiku missed the late-loading buy box and the script picked up “NOTIFY ME” under recommended products such as the ROG Strix Morph 96.",
      "read_at": "2026-12-29T05:03:40Z"
    },
    {
      "slug": "asus-rt-be55",
      "page_product": "ASUS RT-BE55 WiFi 7 router (90IG0A80-MA1C0V)",
      "identity": "match",
      "identity_note": "The US eShop opens directly on RT-BE55 with no variant choice.",
      "price": 129.99,
      "list_price": null,
      "cart_total": 129.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping\nFor orders over $29.99",
        "Most orders ship out within 24 hours"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "ASUS eShop USA page “Product Name: RT-BE55”, “Part Number: 90IG0A80-MA1C0V”, “Add to Cart”, “$129.99”, “Most orders ship out within 24 hours”. Cart “RT-BE55”, “1”, “Subtotal $129.99”, “Total $129.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US buy box enabled “Add to Cart” and displayed “Most orders ship out within 24 hours” once pricing loaded. Haiku read the initial disabled state, but the cart accepted one router at $129.99.",
      "read_at": "2026-12-29T05:04:34Z"
    },
    {
      "slug": "attack-shark-x98",
      "page_product": "ATTACK SHARK X98 Full-size Wireless Mechanical Keyboard - Black",
      "identity": "match",
      "identity_note": "The URL selects Black (50059330650410). White and Gradient Black are also offered.",
      "price": 61.19,
      "list_price": 67.99,
      "cart_total": 61.19,
      "auto_discounts": [
        {
          "label": "SAVE 10%",
          "amount": 6.80,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free standard shipping to most countries",
        "Enjoy free shipping to most countries*! For countries with local stock, delivery usually takes 3-5 days. Holiday seasons may affect shipping times. See estimated delivery times for details."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Direct HTTP returned 429. Chrome showed “United States (USD $)”, “ATTACK SHARK X98 Full-size Wireless Mechanical Keyboard”, “Black”, “In Stock”, “SALE PRICE $61.19”, “MSRP $67.99”, “SAVE 10%”, “delivery usually takes 3-5 days”. Product .js “Black”, id 50059330650410, price 6119, compare_at_price 6799, available true. Cart.js “ATTACK SHARK X98 Full-size Wireless Mechanical Keyboard - Black”, quantity 1, total_price 6119 USD cents, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": []
      },
      "why": "The Black buy box, product .js and one-unit cart all show $61.19. Haiku’s $67.99 matches the current MSRP and compare_at_price.",
      "read_at": "2026-12-29T05:05:17Z"
    },
    {
      "slug": "aula-f75",
      "page_product": "AULA F75, ANSI Layout, Sea Salt Blue, Reaper Switch",
      "identity": "match",
      "identity_note": "No configuration was selected on opening. Selecting ANSI Layout, Sea Salt Blue and Reaper Switch produced variation 10353.",
      "price": 69.98,
      "list_price": null,
      "cart_total": 69.98,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Standard Shipping ( 7-14days): $3.00",
        "DHL/UPS/Fedex（DDU）: $25.00",
        "Shipping to United States (US)."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “AULA F75”, “Keyboard layout: ANSI Layout”, “COLOR: Sea Salt Blue”, “Switch: Reaper Switch”, “$69.98”, “In stock”. Cart “AULA F75” with the same selections, quantity 1, “Subtotal $69.98”, “Shipping to United States (US).”, “Standard Shipping ( 7-14days): $3.00”, “Worry-free purchase $1.40”, “TOTAL $74.38 USD”. The unit subtotal excludes shipping and protection.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script quoted the unselected option labels. Selecting ANSI Layout, Sea Salt Blue and Reaper Switch revealed “In stock” and the US cart accepted one at $69.98.",
      "read_at": "2026-12-29T05:06:59Z"
    },
    {
      "slug": "aula-hero75-air",
      "page_product": "AULA Hero75 Air, HERO75AIR Translucent Mist Black",
      "identity": "match",
      "identity_note": "No color was selected on opening. Selecting HERO75AIR Translucent Mist Black produced variation 33363.",
      "price": 99.90,
      "list_price": null,
      "cart_total": 99.90,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Standard Shipping ( 7-14days): $20.00",
        "DHL/UPS/Fedex（DDU）: $38.00",
        "Shipping to United States (US)."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “AULA Hero75 Air”, “COLOR: HERO75AIR Translucent Mist Black”, “$99.90”, “In stock”. Cart “AULA Hero75 Air”, “HERO75AIR Translucent Mist Black”, quantity 1, “Subtotal $99.90”, “Shipping to United States (US).”, “Standard Shipping ( 7-14days): $20.00”, “Worry-free purchase $2.00”, “TOTAL $121.90 USD”. The unit subtotal excludes shipping and protection.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script reported only the “COLOR” label before selection. Choosing Translucent Mist Black showed “In stock” and the US cart accepted one at $99.90.",
      "read_at": "2026-12-29T05:08:41Z"
    }
  ]
}
```
