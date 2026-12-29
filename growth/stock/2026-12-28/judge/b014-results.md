```json
{
  "items": [
    {
      "slug": "bixpower-lf1220-12-8v-20ah-with-14-6v-6a-charger",
      "page_product": "LF1220 12.8V 20Ah LiFePO4 Rechargeable Battery with AC Charger and Carrying Bag",
      "identity": "match",
      "identity_note": "BAT-LF1220 includes the 14.6V 6A AC charger. No variant selection was needed.",
      "price": 169.95,
      "list_price": 299.00,
      "cart_total": 169.95,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Product Code: BAT-LF1220”, “The included 14.6V 6A AC charger”, “Regular Price: US$299.00”, “Sale Price: US$169.95”, “Stock Status:In Stock”. Cart “12V 20Ah (256 Watt-hour) Portable Rechargeable Battery with UPS Funtion - LF1220”, quantity 1, “TOTAL” US$169.95.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The page finished loading and showed “Stock Status:In Stock”, and the cart accepted one LF1220 for US$169.95. Haiku reported a load failure and missed the stock line.",
      "read_at": "2026-12-29T05:53:37Z"
    },
    {
      "slug": "blisslights-sky-lite-evolve",
      "page_product": "Sky Lite Evolve — Green stars",
      "identity": "match",
      "identity_note": "The page opens on Green stars, variant 41880792334530. The only visible purchase link leads to Amazon, but the store’s Shopify cart accepts the exact variant.",
      "price": 34.99,
      "list_price": 49.99,
      "cart_total": 34.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "USA Orders over $50 ship free*"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Sky Lite Evolve”, “Currently selected: Green stars”, “$49.99 $34.99”, “SAVE 30%”, “Buy on Amazon”, “USA Orders over $50 ship free*”. Product .js “Green stars”, price 3499, compare_at_price 4999, available true. Cart “Sky Lite Evolve - Green stars”, quantity 1, USD 3499 cents, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku treated the Amazon-only button as evidence of a sellout. The store’s .js marked Green stars available and its own cart accepted one at $34.99 with no delayed shipping notice.",
      "read_at": "2026-12-29T05:54:20Z"
    },
    {
      "slug": "bluetti-2-apex-300-2-b300k-hub-a1",
      "page_product": "Apex 300 — Basic, single station",
      "identity": "different_variant",
      "identity_note": "The US page title and product .js identify the requested two-station Hub A1 kit. The rendered picker opens on Apex 300, and neither Basic nor Advanced offers that kit. The Advanced option with two B300K batteries has only one Apex 300.",
      "price": 6099.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Each unit will be delivered separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page title “2*Apex 300+2*B300K+Hub A1 - BLUETTI US”. Basic “Apex 300”, “Out of Stock”. Advanced “Apex 300 + 2×B300K”. Product .js variant 47353904693467 “2*Apex 300+2*B300K+Hub A1”, price 609900, compare_at_price 609900, available false. No separate crossed-out kit price shown. Page “2–5 Business Days Delivery (Except for pre-sale products)”, “Each unit will be delivered separately.” Footer “Sign up now for 5% off your first order!”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The exact Hub A1 bundle has available false in .js, so it is sold out and was not carted. Haiku left status unknown because the picker showed other configurations, whose early-February preorder notices do not establish availability for this kit.",
      "read_at": "2026-12-29T05:55:15Z"
    },
    {
      "slug": "bluetti-3-energypro-6k-at1-smart-distribution-panel",
      "page_product": "EnergyPro 6K Smart Home Energy Solution — EnergyPro 6K + AT1 by default, 3*EnergyPro 6K + AT1 selected for review",
      "identity": "match",
      "identity_note": "The URL redirects to /pages/energypro-6k-home-energy-storage-system. Order Now opens a selector that defaults to one EnergyPro 6K + AT1 and offers the three-unit system.",
      "price": 15430.00,
      "list_price": 15430.00,
      "cart_total": 15430.00,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Order Now” → “Choose Your Best Solution” → “3*EnergyPro 6K + AT1”. The selected card shows “US$15,430.00” both current and struck through. “Your System” shows “Cash Price” US$15,430.00 and “Buy Now”. Product .js 47701580382427, price and compare_at_price 1543000, available true. Cart “3*EnergyPro 6K + AT1 - 3*EnergyPro 6K + AT1”, quantity 1, USD 1543000 cents, total_discount 0. Footer “Sign up now for 5% off your first order!”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku stopped at the overview after the redirect, but “Order Now” opened the selector with the exact three-unit kit. Its .js showed available true, the cart accepted one for $15,430, and the page gave no shipping delay.",
      "read_at": "2026-12-29T05:56:16Z"
    },
    {
      "slug": "bluetti-5kwh-rv-kit-2x100w",
      "page_product": "5kWh RV Kit — base kit shown at US$3,999.00",
      "identity": "match",
      "identity_note": "The visible picker opens on the base kit and omits the two-panel option. The linked US page title, .js variant 47637297955035 and accepted cart line identify the exact 5kWh RV Kit + 2 × 100W.",
      "price": 4399.00,
      "list_price": null,
      "cart_total": 4399.00,
      "auto_discounts": [
        {
          "label": "Sign up now for 5% off your first order!",
          "amount": null,
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "2–5 Business Days Delivery (Except for pre-sale products)",
        "Free shipping on all orders"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page title “5kWh RV Kit + 2 × 100W - BLUETTI US”, picker “5kWh RV Kit” US$3,999.00. Product .js “RV5+B4810+Epanel+Epad+2 × 100W”, price and compare_at_price 439900, available true. No crossed-out solar kit price shown. Cart “5kWh RV Kit + 2 × 100W - RV5+B4810+Epanel+Epad+2 × 100W”, quantity 1, USD 439900 cents, total_discount 0. Delivery panel “2–5 Business Days Delivery (Except for pre-sale products)”, “Free shipping on all orders”, “Only the United States”. Footer “Sign up now for 5% off your first order!”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku left status unknown because the visible picker showed the base kit. The two-panel variant was available in .js and accepted in the cart for $4,399, with no separate delay for the panels or kit.",
      "read_at": "2026-12-29T05:57:05Z"
    }
  ]
}
```
