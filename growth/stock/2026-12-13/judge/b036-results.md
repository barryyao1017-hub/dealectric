```json
{
  "items": [
    {
      "slug": "bluetti-pv100-fx-flexible-solar-panel-6-pack",
      "page_product": "BLUETTI PV100 FX Flexible Solar Panel | 100W, 600W (Set of 6)",
      "identity": "match",
      "identity_note": "The URL selects variant 47607050436827, the six-panel set, despite the browser title mentioning 200W.",
      "price": 987.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free\nLocal Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “PV100 FX Flexible Solar Panel | 600W (Set of 6)” at “US$987.00” and “Free\nLocal Shipping”. The main “Add to cart” button is disabled. Shopify .js for 47607050436827 shows \"price\":98700, \"compare_at_price\":98700 and \"available\":false. No crossed-out price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Shopify marks the selected six-pack unavailable and the main purchase button is disabled. Haiku encountered a page-load error and missed the variant status.",
      "read_at": "2026-12-13T10:56:34Z"
    },
    {
      "slug": "bluetti-solar-charging-cable-mc4-xt60-20a",
      "page_product": "BLUETTI Solar Charging Cable ( 20A MC4 to XT60 )",
      "identity": "match",
      "identity_note": "The only variant is “Default Title”, ID 47351650091227.",
      "price": 29.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free\nLocal Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “Solar Charging Cable ( 20A MC4 to XT60 )”, “US$29.00”, “Out of Stock” and “Free\nLocal Shipping”. Shopify .js shows \"price\":2900, \"compare_at_price\":2900 and \"available\":false. No crossed-out price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The buy box and Shopify agree the cable is sold out. Haiku could not load the page, and the old “B300 will be postponed to 2022” notice concerns a different product.",
      "read_at": "2026-12-13T10:56:58Z"
    },
    {
      "slug": "bose-quietcomfort-ultra-headphones-2nd-gen-2",
      "page_product": "Bose QuietComfort Ultra Headphones (2nd Gen), Black",
      "identity": "match",
      "identity_note": "Opens on Black (QCUH2-HEADPHONEARN-BLK-WW).",
      "price": 349.00,
      "list_price": 449.00,
      "cart_total": 349.00,
      "auto_discounts": [
        {
          "label": "Save $100 when you purchase by December 26, 2026.",
          "amount": 100.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Complimentary shipping & returns",
        "Standard shipping\nFree"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page shows “Bose QuietComfort Ultra Headphones (2nd Gen)”, “Color Black”, “Current Price is: $349.00”, “Original Price is: $449.00”, “Save $100 when you purchase by December 26, 2026.” “Complimentary shipping & returns” and “ADD TO CART”. Page offers “Get Delivery Date”. “Bose United States” cart shows “Products (1)”, “Black”, “Standard shipping” / “Free”, “Total” $349.00 and “You are saving a total $100.00”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US cart accepted one Black pair at $349.00, with no delayed shipping notice on the page or in the cart. Haiku saw the offer but could not render the page or verify the cart.",
      "read_at": "2026-12-13T11:03:47Z"
    },
    {
      "slug": "bose-soundlink-flex-2nd-gen",
      "page_product": "Bose SoundLink Flex Portable Speaker (2nd Gen), Rosewood Mauve",
      "identity": "match",
      "identity_note": "Opens on Rosewood Mauve (SLFLXII-SPEAKERWIRELESS-RSWMV-WW).",
      "price": 99.00,
      "list_price": 159.00,
      "cart_total": 99.00,
      "auto_discounts": [
        {
          "label": "Save $60 when you purchase by December 27, 2026.",
          "amount": 60.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Expected to ship on Thursday, December 17",
        "Complimentary shipping & returns",
        "Standard shipping\nFree"
      ],
      "ships_text": "Dec 17",
      "ships_date": "2026-12-17",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page shows “Bose SoundLink Flex Portable Speaker (2nd Gen)”, “Color Rosewood Mauve”, “Current Price is: $99.00”, “Original Price is: $159.00”, “Save $60 when you purchase by December 27, 2026.” “Complimentary shipping & returns” and “ADD TO CART”. Page and cart say “Expected to ship on Thursday, December 17”. “Bose United States” cart shows “Products (1)”, “Rosewood Mauve”, “Standard shipping” / “Free”, “Total” $99.00 and “You are saving a total $60.00”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The Rosewood Mauve buy box and cart both say “Expected to ship on Thursday, December 17” without calling it a pre-order. Haiku missed the date that appears after the page loads and treated “ADD TO CART” as immediate availability.",
      "read_at": "2026-12-13T11:08:54Z"
    },
    {
      "slug": "bose-soundlink-flex-2nd-gen-2",
      "page_product": "Bose SoundLink Flex Portable Speaker (2nd Gen), Black",
      "identity": "match",
      "identity_note": "Opens on Black (SLFLXII-SPEAKERWIRELESS-BLK-WW).",
      "price": 99.00,
      "list_price": 159.00,
      "cart_total": 99.00,
      "auto_discounts": [
        {
          "label": "Save $60 when you purchase by December 27, 2026.",
          "amount": 60.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Complimentary shipping & returns",
        "Standard shipping\nFree"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page shows “Bose SoundLink Flex Portable Speaker (2nd Gen)”, “Color Black”, “Current Price is: $99.00”, “Original Price is: $159.00”, “Save $60 when you purchase by December 27, 2026.” “Complimentary shipping & returns” and “ADD TO CART”. Page offers “Get Delivery Date”. “Bose United States” cart shows “Products (1)”, “Black”, “Standard shipping” / “Free”, “Total” $99.00 and “You are saving a total $60.00”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US cart accepted one Black speaker at $99.00 and neither its page nor its cart line showed a delay. Haiku encountered an incomplete page and missed the available Black variant.",
      "read_at": "2026-12-13T11:13:57Z"
    }
  ]
}
```
