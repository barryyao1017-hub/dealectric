```json
{
  "items": [
    {
      "slug": "qidi-q2-combo-polar-cooler-bundle",
      "page_product": "QIDI Q2 3D Printer - Q2 Combo / Polar Cooler Bundle / In Stock",
      "identity": "match",
      "identity_note": "The page opened on Q2 Combo, Polar Cooler Bundle, In Stock (52712456913216).",
      "price": 699.00,
      "list_price": 848.00,
      "cart_total": 699.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Order(In Stock) will be shipped out from the US warehouse within 3 business days once it is processed.",
        "The Polar Cooler will be shipped separately within 1 month.",
        "Please note that shipping may take longer than usual during the peak season."
      ],
      "ships_text": "within 1 month",
      "ships_date": "2027-01-29",
      "waiting_item": "the Polar Cooler",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “QIDI Q2 3D Printer”, “$848.00 USD”, “$699.00 USD” and “Add to cart”. Shopify .js lists “Q2 Combo / Polar Cooler Bundle / In Stock” with available true. The shipping notice says “The Polar Cooler will be shipped separately within 1 month.” Cart showed one matching bundle at USD $699.00 with no discount. Removal left zero items.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "Haiku captured the cooler’s separate “within 1 month” shipping window, which the script quoted but left out of its shipping field. One calendar month from Dec 29 ends Jan 29, 2027, a day later than Haiku’s estimate.",
      "read_at": "2026-12-29T09:49:19Z"
    },
    {
      "slug": "redodo-12v-200ah-plus-lifepo4",
      "page_product": "Redodo 12V 200Ah Plus LiFePO4 Deep Cycle Lithium Battery | 2560W Load Power | For Solar Home, RV, Marine - 1 Pack",
      "identity": "match",
      "identity_note": "Opened on 12V 200Ah Plus, 1 Pack, with the upgraded 200A BMS.",
      "price": 449.99,
      "list_price": 769.99,
      "cart_total": 427.50,
      "auto_discounts": [
        {
          "label": "Save 5% Off, End on Jan 4",
          "amount": 22.49,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free Shipping, expected to be delivered onDec 31 - Jan 04",
        "Free & Fast Delivery in 2-5 Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "New Year Sale",
        "headline": "Up to 50%",
        "start": null,
        "end": null,
        "url": "https://www.redodopower.com/pages/redodo-brand-sale-2026",
        "announced": false,
        "evidence": "✨New Year Deals Are Here — Power More, Save More! Shop Now\n🎉New Year Sale\nUp to 50%"
      },
      "evidence": "US page shows “12V 200Ah Plus - 2560Wh&2560W” and “Upgraded 200A BMS”, “$449.99”, “$769.99”, “Only 13 item(s) left in stock!” and “Free Shipping, expected to be delivered onDec 31 - Jan 04”. Shopify .js lists 41540749525082 “1 Pack” with available true. Cart showed one 200Ah Plus 1 Pack at USD $449.99, “Save 5% Off, End on Jan 4” −$22.49, total $427.50. Removal left zero items.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "The buy box and Shopify .js both show $449.99 for the selected 1 Pack, as Haiku reported. The script’s $890.98 matches the separate “2 Pack ($445 Each)” variant.",
      "read_at": "2026-12-29T09:49:55Z"
    },
    {
      "slug": "redodo-12v-410ah-group-8d",
      "page_product": "🎉【New Year Sale】Redodo 12V 410Ah Group 8D Lithium LiFePO4 Battery | King of Power | Marine, RV, Home Backup - 1 Pack",
      "identity": "match",
      "identity_note": "Opened on 12V 410Ah Group 8D, 1 Pack. The URL still says 400Ah.",
      "price": 929.99,
      "list_price": 1999.99,
      "cart_total": 883.50,
      "auto_discounts": [
        {
          "label": "Save 5% Off, End on Jan 4",
          "amount": 46.49,
          "applies_in_cart": true,
          "first_order": false
        },
        {
          "label": "🔥 Extra 6% Off Auto-applied in Cart — No Code Needed!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping, expected to be delivered onDec 31 - Jan 04",
        "Free & Fast Delivery in 2-5 Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "New Year Sale",
        "headline": "Up to 50%",
        "start": null,
        "end": null,
        "url": "https://www.redodopower.com/pages/redodo-brand-sale-2026",
        "announced": false,
        "evidence": "✨New Year Deals Are Here — Power More, Save More! Shop Now\n🎉New Year Sale\nUp to 50%"
      },
      "evidence": "US page shows “12V 410Ah - 5248Wh&3200W”, “$929.99”, “$1,999.99”, “Only 13 item(s) left in stock!” and “Free shipping, expected to be delivered onDec 31 - Jan 04”. Shopify .js lists 40198907723866 “1 Pack” with available true. The page promises “Extra 6% Off Auto-applied in Cart — No Code Needed!” Cart showed one 410Ah Group 8D 1 Pack at USD $929.99, “Save 5% Off, End on Jan 4” −$46.49, total $883.50. Removal left zero items.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The 410Ah 1 Pack page showed 13 left, Shopify .js marked it available and the cart accepted one, confirming the script’s in-stock status. Haiku encountered a bot check before it could read stock.",
      "read_at": "2026-12-29T09:50:26Z"
    },
    {
      "slug": "redodo-14-6v-10a-lifepo4-charger",
      "page_product": "Redodo 14.6V 10A LiFePO4 Battery Charger",
      "identity": "match",
      "identity_note": "Opened on 14.6V 10A Charger for 12V LiFePO4 batteries. Shopify lists a single default variant.",
      "price": 59.99,
      "list_price": 99.99,
      "cart_total": 57.00,
      "auto_discounts": [
        {
          "label": "Save 5% Off, End on Jan 4",
          "amount": 2.99,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Order today, expected to be delivered onDec 31 - Jan 04",
        "Free shipping, tax (vary by region) will be calculated at checkout",
        "The U.S local warehouses enable around 2-5 working days delivery time in America."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "New Year Sale",
        "headline": "Up to 50%",
        "start": null,
        "end": null,
        "url": "https://www.redodopower.com/pages/redodo-brand-sale-2026",
        "announced": false,
        "evidence": "✨New Year Deals Are Here — Power More, Save More! Shop Now\n🎉New Year Sale\nUp to 50%"
      },
      "evidence": "US page shows “14.6V 10A LiFePO4 Battery Charger”, “$59.99”, “$99.99”, “Only 13 item(s) left in stock!” and “Order today, expected to be delivered onDec 31 - Jan 04”. Shopify .js lists 40650755670106 “Default Title” with available true. Cart showed one 14.6V 10A charger at USD $59.99, “Save 5% Off, End on Jan 4” −$2.99, total $57.00. Removal left zero items.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The 10A charger page showed 13 left, Shopify .js marked it available and the cart accepted one, confirming the script’s in-stock status. A bot check prevented Haiku from reading the page.",
      "read_at": "2026-12-29T09:50:54Z"
    },
    {
      "slug": "redodo-14-6v-40a-lifepo4-charger",
      "page_product": "Redodo 14.6V 40A Ultra Fast Handle LiFePO4 Battery Charger",
      "identity": "match",
      "identity_note": "Opened on the 14.6V 40A charger with upgraded handle. Shopify lists a single default variant.",
      "price": 179.99,
      "list_price": 259.99,
      "cart_total": 171.00,
      "auto_discounts": [
        {
          "label": "Save 5% Off, End on Jan 4",
          "amount": 8.99,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free& Fast Delivery in 2-5 Days"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "New Year Sale",
        "headline": "Up to 50%",
        "start": null,
        "end": null,
        "url": "https://www.redodopower.com/pages/redodo-brand-sale-2026",
        "announced": false,
        "evidence": "✨New Year Deals Are Here — Power More, Save More! Shop Now\n🎉New Year Sale\nUp to 50%"
      },
      "evidence": "US page shows “14.6V 40A Ultra Fast Handle LiFePO4 Battery Charger”, “$179.99”, “$259.99”, “Only 8 item(s) left in stock!” and “Free& Fast Delivery in 2-5 Days”. Shopify .js lists 41730410479706 “Default Title” with available true. Cart showed one 14.6V 40A handle charger at USD $179.99, “Save 5% Off, End on Jan 4” −$8.99, total $171.00. Removal left zero items.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The 40A handle charger page showed eight left and the cart accepted one, confirming the script’s in-stock status despite its earlier count of nine. Haiku reported a bot check and could not determine stock.",
      "read_at": "2026-12-29T09:51:20Z"
    }
  ]
}
```
