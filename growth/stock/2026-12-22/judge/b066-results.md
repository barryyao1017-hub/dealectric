```json
{
  "items": [
    {
      "slug": "qidi-makebuddy-smart5-combo",
      "page_product": "MakeBuddy Smart5 - Smart5 Combo / Standard",
      "identity": "match",
      "identity_note": "Opens on Smart5 Combo / Standard.",
      "price": 529.00,
      "list_price": 549.00,
      "cart_total": 529.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "In stock, ready to ship",
        "Order will be shipped out from the US warehouse within 3 business days once it is processed.",
        "The Smart5 3D Printer, QIDI Box, Accessories , and Filaments in the bundle will be shipped separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “MakeBuddy Smart5”, “$549.00 USD” regular, “$529.00 USD” sale, “In stock, ready to ship”. Product .js “Smart5 Combo / Standard”, available true. Cart “MakeBuddy Smart5 - Smart5 Combo / Standard” × 1, USD $529.00, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected Combo says “In stock, ready to ship” and the cart accepted one at $529.00, confirming the script. Haiku encountered a bot check and could not see the stock notice.",
      "read_at": "2026-12-23T06:42:16Z"
    },
    {
      "slug": "qidi-max4",
      "page_product": "QIDI Max4 3D Printer - Max4 / Standard / Polar Cooler*1",
      "identity": "match",
      "identity_note": "Opens on Max4 / Standard / Polar Cooler*1.",
      "price": 1049.00,
      "list_price": 1149.00,
      "cart_total": 1049.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "In stock, ready to ship",
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed.",
        "The Polar Cooler will be shipped separately within 1 month."
      ],
      "ships_text": "within 1 month",
      "ships_date": "2027-01-23",
      "waiting_item": "the Polar Cooler",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “QIDI Max4 3D Printer”, “$1,149.00 USD” regular, “$1,049.00 USD” sale, “In stock, ready to ship”. Product .js “Max4 / Standard / Polar Cooler*1”, available true. Cart “QIDI Max4 3D Printer - Max4 / Standard / Polar Cooler*1” × 1, USD $1,049.00, total_discount 0. Page “The Polar Cooler will be shipped separately within 1 month.”",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The page gives the included Polar Cooler a separate “within 1 month” window, which Haiku captured and the script quoted but left out of its shipping field. One calendar month from Dec 23 is Jan 23, 2027, a day later than Haiku’s estimate.",
      "read_at": "2026-12-23T06:42:39Z"
    },
    {
      "slug": "qidi-max4-combo",
      "page_product": "QIDI Max4 3D Printer - Max4 Combo / Standard / Polar Cooler*1",
      "identity": "match",
      "identity_note": "Opens on Max4 Combo / Standard / Polar Cooler*1.",
      "price": 1199.00,
      "list_price": 1299.00,
      "cart_total": 1199.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "In stock, ready to ship",
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed.",
        "The Max4 3D Printer and QIDI Box in Max4 Combo are shipped in two separate packages.",
        "The Polar Cooler will be shipped separately within 1 month."
      ],
      "ships_text": "within 1 month",
      "ships_date": "2027-01-23",
      "waiting_item": "the Polar Cooler",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “QIDI Max4 3D Printer”, “$1,299.00 USD” regular, “$1,199.00 USD” sale, “In stock, ready to ship”. Product .js “Max4 Combo / Standard / Polar Cooler*1”, available true. Cart “QIDI Max4 3D Printer - Max4 Combo / Standard / Polar Cooler*1” × 1, USD $1,199.00, total_discount 0. Page “The Polar Cooler will be shipped separately within 1 month.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The cart accepted the Combo with Polar Cooler, and the page says the cooler ships separately “within 1 month”, supporting the script’s delayed status and Jan 23 estimate. Haiku’s bot check hid both the selected gift and its dispatch window.",
      "read_at": "2026-12-23T06:42:55Z"
    },
    {
      "slug": "qidi-paht-cf",
      "page_product": "PAHT-CF (PPA-CF) Filament - 1 KG / Black HEX Code #000000 / US",
      "identity": "match",
      "identity_note": "Opens on 1 KG / Black HEX Code #000000 / US.",
      "price": 62.99,
      "list_price": 94.99,
      "cart_total": 62.99,
      "auto_discounts": [
        {
          "label": "ENGINEERING FILAMENT BULK SALE",
          "amount": null,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “PAHT-CF (PPA-CF) Filament”, “$94.99 USD” regular, “$62.99 USD” sale, “Add to cart”. Product .js “1 KG / Black HEX Code #000000 / US”, available true. Cart “PAHT-CF (PPA-CF) Filament - 1 KG / Black HEX Code #000000 / US” × 1, USD $62.99, total_discount 0. Page “UP TO 15% OFF” and “Combine eligible engineering filaments and unlock volume savings.” No end date or limited-time wording. A bot check interrupted cart cleanup after the total was read. Cart later confirmed “Your cart is currently empty.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US spool is available in .js, and the cart accepted one at $62.99 with no delayed shipping notice, confirming the script. Haiku hit a bot check, and the page’s conditional out-of-stock advice does not describe this selection.",
      "read_at": "2026-12-23T06:43:11Z"
    },
    {
      "slug": "qidi-plus4-combo",
      "page_product": "QIDI Plus4 3D Printer - Plus4 Combo+Filament*1",
      "identity": "match",
      "identity_note": "Opens on Plus4 Combo+Filament*1.",
      "price": 799.00,
      "list_price": 949.00,
      "cart_total": 799.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "In stock, ready to ship",
        "Order will be shipped out from local warehouse in 1-3 business days once being processed."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “QIDI Plus4 3D Printer”, “$949.00 USD” regular, “$799.00 USD” sale, “In stock, ready to ship”. Product .js “Plus4 Combo+Filament*1”, available true. Cart “QIDI Plus4 3D Printer - Plus4 Combo+Filament*1” × 1, USD $799.00, total_discount 0. Initial bot check “Your connection needs to be verified before you can proceed” cleared without interaction.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku encountered a bot check. The rendered Combo selection says “In stock, ready to ship”, and the cart accepted one at $799.00, confirming the script.",
      "read_at": "2026-12-23T06:44:48Z"
    }
  ]
}
```
