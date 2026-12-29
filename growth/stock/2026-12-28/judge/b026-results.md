```json
{
  "items": [
    {
      "slug": "bluetti-pioneer-na-2x200w-solar-kit",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied URL opens BLUETTI US’s missing-page screen with no product or variant selector.",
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
      "store_sale": null,
      "evidence": "Page title “404 Not Found - BLUETTI US”, body “The page you are looking for cannot be found.” Shopify reported US/USD and the product .js also returned HTTP 404.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Both the page and .js returned 404, so the kit cannot be ordered at this URL and its stock is unknown. The script treated the missing page as evidence of a sellout.",
      "read_at": "2026-12-29T06:56:51Z"
    },
    {
      "slug": "bluetti-pioneer-na-350w-solar-kit",
      "page_product": "Pioneer Na+350W",
      "identity": "match",
      "identity_note": "Opens on Pioneer Na+350W (47699995492571). The box includes one Pioneer Na station and one 350W solar panel.",
      "price": 1299.00,
      "list_price": null,
      "cart_total": 1299.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately.",
        "*350W Panel ships on 1.20"
      ],
      "ships_text": "Jan 20",
      "ships_date": "2027-01-20",
      "waiting_item": "350W panel",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Selected card “Pioneer Na+350W” at “US$1,299.00” shows “1,500W | 900Wh | Sodium-ion” and “*350W Panel ships on 1.20”. Shopify .js shows 47699995492571, price and compare_at_price both 129900, available true. Cart “Pioneer Na+350W - Pioneer Na+350W” × 1, USD 1,299.00, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The cart accepted the kit, and the selected card displayed “*350W Panel ships on 1.20” after loading, so the panel ships January 20, 2027. Haiku relied on the general delivery estimate and missed the panel’s later date.",
      "read_at": "2026-12-29T06:58:13Z"
    },
    {
      "slug": "bluetti-premium-100-v2-200w-solar-kit",
      "page_product": "BLUETTI Premium 100 V2 Portable Power Station — Premium 100 V2+200W Solar| 2,000W 1,024Wh,200W Solar Kit",
      "identity": "match",
      "identity_note": "Opens on the 200W Solar Kit, variant 49161674326235. The 350W kit is a separate option.",
      "price": 1248.00,
      "list_price": null,
      "cart_total": 1248.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "200W Solar Panel ships from January 19; 350W Solar Panel ships from January 20. All others ship as normal.",
        "Free\nLocal Shipping"
      ],
      "ships_text": "Jan 19",
      "ships_date": "2027-01-19",
      "waiting_item": "200W solar panel",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Premium 100 V2+200W Solar| 2,000W 1,024Wh,200W Solar Kit”, “US$1,248.00”, “Add to cart” and “200W Solar Panel ships from January 19”. Shopify .js shows 49161674326235, price and compare_at_price both 124800, available true. Cart “Premium 100 V2+200W Solar” × 1, USD 1,248.00, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The cart accepted the selected kit, and the product notice says its 200W panel ships from January 19, 2027. Haiku encountered a bot check and missed both the orderable status and the panel date.",
      "read_at": "2026-12-29T06:58:59Z"
    },
    {
      "slug": "bose-quietcomfort-ultra-headphones-2nd-gen",
      "page_product": "Bose QuietComfort Ultra Headphones (2nd Gen) — Olive Green",
      "identity": "match",
      "identity_note": "The color picker opens on Olive Green (QCUH2-HEADPHONEARN-OLVGRN-WW).",
      "price": 369.00,
      "list_price": 449.00,
      "cart_total": 369.00,
      "auto_discounts": [
        {
          "label": "Save $80 when you purchase by January 3, 2027.",
          "amount": 80.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Complimentary shipping & returns",
        "On all in-stock orders of $49 or more.",
        "Standard shipping\nFree"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "MORE TIME TO SAVE",
        "headline": "Don’t miss your chance to save up to 50%.",
        "start": null,
        "end": null,
        "url": "https://www.bose.com/c/holiday-sale",
        "announced": false,
        "evidence": "MORE TIME TO SAVE: Don’t miss your chance to save up to 50%. Shop"
      },
      "evidence": "Bose US page “Bose QuietComfort Ultra Headphones (2nd Gen)”, “Color Olive Green”, “Current Price is: $369.00”, “Original Price is: $449.00”, enabled “ADD TO CART” and “Complimentary shipping & returns”. Cart “Products (1)”, “Olive Green”, “Standard shipping Free”, “Total $369.00” and “You are saving a total $80.00”. The $80 saving is already in the displayed price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The rendered Olive Green page had an enabled “ADD TO CART” button, and the cart accepted one pair at $369.00 with free standard shipping and no dispatch delay. Haiku saw the price but lost the page before checking the button or cart.",
      "read_at": "2026-12-29T07:00:52Z"
    },
    {
      "slug": "bose-quietcomfort-ultra-headphones-2nd-gen-2",
      "page_product": "Bose QuietComfort Ultra Headphones (2nd Gen) — Black",
      "identity": "match",
      "identity_note": "The color picker opens on Black (QCUH2-HEADPHONEARN-BLK-WW).",
      "price": 369.00,
      "list_price": 449.00,
      "cart_total": 369.00,
      "auto_discounts": [
        {
          "label": "Save $80 when you purchase by January 3, 2027.",
          "amount": 80.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Complimentary shipping & returns",
        "On all in-stock orders of $49 or more.",
        "Standard shipping\nFree"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "MORE TIME TO SAVE",
        "headline": "Don’t miss your chance to save up to 50%.",
        "start": null,
        "end": null,
        "url": "https://www.bose.com/c/holiday-sale",
        "announced": false,
        "evidence": "MORE TIME TO SAVE: Don’t miss your chance to save up to 50%. Shop"
      },
      "evidence": "Bose US page “Bose QuietComfort Ultra Headphones (2nd Gen)”, “Color Black”, “Current Price is: $369.00”, “Original Price is: $449.00”, enabled “ADD TO CART” and “Complimentary shipping & returns”. Cart “Products (1)”, “Black”, “Standard shipping Free”, “Total $369.00” and “You are saving a total $80.00”. The $80 saving is already in the displayed price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The rendered Black page had an enabled “ADD TO CART” button, and the cart accepted one pair at $369.00 with free standard shipping and no dispatch delay. Haiku saw only the title before the page body loaded.",
      "read_at": "2026-12-29T07:02:30Z"
    }
  ]
}
```
