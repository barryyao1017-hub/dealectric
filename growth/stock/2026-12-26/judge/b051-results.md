```json
{
  "items": [
    {
      "slug": "prusa-core-one-l-plus",
      "page_product": "Prusa CORE One L+ (Power Cable US, Handbook EN)",
      "identity": "match",
      "identity_note": "Opens on the CORE One L+ with US cable, English handbook and no optional upgrades.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "High Demand - Leadtime 6–7 weeks",
        "Note that other items in the order may affect the total leadtime."
      ],
      "ships_text": "6–7 weeks",
      "ships_date": "2027-02-14",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale 2026",
        "headline": "Check Out Gift Ideas and Holiday Sale 2026!",
        "start": null,
        "end": null,
        "url": "https://www.prusa3d.com/category/holiday-sale-2026/",
        "announced": false,
        "evidence": "Page banner “Check Out Gift Ideas and Holiday Sale 2026!” with “Holiday Sale” link."
      },
      "evidence": "Page “Prusa CORE One L+”, “Ship to United States · USD”, “Power Cable (US), Handbook (EN)”, “Add to cart”. Cart showed quantity 1, five “gift” lines and “High Demand - Leadtime 6–7 weeks”. Neither the buy-box price nor the cart total rendered. After removal “Your shopping cart is empty”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The page and cart give a 6–7 week lead time as Haiku reported, while the script converted that wait to the unprinted estimate “mid-February”. Seven weeks from Dec 27 ends Feb 14, one day after Haiku’s calculated date.",
      "read_at": "2026-12-27T12:25:49Z"
    },
    {
      "slug": "prusa-core-one-plus-gen-2-assembled",
      "page_product": "Prusa CORE One+ (Gen 2) — Assembled",
      "identity": "match",
      "identity_note": "The current selection is Assembled with a US cable and English handbook. Kit is a separate option.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "High Demand - Estimated leadtime 3–4 weeks.",
        "Note that other items in the order may affect the total leadtime."
      ],
      "ships_text": "3–4 weeks",
      "ships_date": "2027-01-24",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale 2026",
        "headline": "Check Out Gift Ideas and Holiday Sale 2026!",
        "start": null,
        "end": null,
        "url": "https://www.prusa3d.com/category/holiday-sale-2026/",
        "announced": false,
        "evidence": "Page banner “Check Out Gift Ideas and Holiday Sale 2026!” with “Holiday Sale” link."
      },
      "evidence": "Page “Prusa CORE One+ (Gen 2)”, “Assembled”, “Ship to United States · USD”, “Add to cart”. Cart showed quantity 1, “Power Cable (US)”, three “gift” lines and “High Demand - Estimated leadtime 3–4 weeks.” The buy-box price and cart total did not render. After removal “Your shopping cart is empty”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "Haiku captured the 3–4 week estimate shown on the assembled printer page and in the cart, which the script quoted but left out of its shipping field. Four weeks from Dec 27 ends Jan 24, one day after Haiku’s calculated date.",
      "read_at": "2026-12-27T12:26:22Z"
    },
    {
      "slug": "pytes-v5-51-2v-100ah-5-12-kwh",
      "page_product": "Pytes V5 LiFePO4 Battery | 5.12kWh | 100Ah | Lithium Iron Phosphate",
      "identity": "match",
      "identity_note": "SKU 1650001 is the 51.2V battery. The optional outdoor cabinet was unchecked.",
      "price": 1450.00,
      "list_price": null,
      "cart_total": 1377.50,
      "auto_discounts": [
        {
          "label": null,
          "amount": 72.50,
          "applies_in_cart": true,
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
      "evidence": "Page “Call Our USA-Based Experts”, “Pytes V5 LiFePO4 Battery | 5.12kWh | 100Ah”, “Nominal Voltage: 51.2V”, “$1,450.00”, “ADD TO CART”. Cart “Your Cart (1 item)”, “$1,450.00 $1,377.50”, “Subtotal: $1,377.50”, “Tax: $113.64”, “Grand total: $1,491.14”. The $72.50 reduction had no label. After removal “Your cart is empty”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The battery’s own Add to Cart worked for one unit, confirming Haiku’s in-stock reading. The “Out Of Stock” labels that confused the script were under Related Products for the Husky 2 inverter version and Pytes V5 WiFi Stick.",
      "read_at": "2026-12-27T12:27:10Z"
    },
    {
      "slug": "qcy-melobuds-pro-ht08-black",
      "page_product": "QCY MeloBuds Pro HT08 — Black",
      "identity": "match",
      "identity_note": "The URL selects Black, variant 44052137050169.",
      "price": 39.99,
      "list_price": 47.99,
      "cart_total": 39.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Fast, Free Delivery",
        "Fast & Free Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “QCY MeloBuds Pro”, “34H Playtime, HT08”, “Color: Black”, “Sale price $39.99 USD”, “Regular price $47.99”, “Fast & Free Shipping”, “Add to cart”. Shopify “US” / “USD”. Product .js “Black”, price 3999, compare_at_price 4799, available true. Cart “QCY MeloBuds Pro - Black” × 1, USD 3999 cents, discount 0, then count 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The page initially had no body, as Haiku observed, then rendered the Black variant with Add to cart. Its .js availability was true and the cart took one with no delayed shipping notice, confirming the script’s in-stock status.",
      "read_at": "2026-12-27T12:27:50Z"
    },
    {
      "slug": "qidi-max4",
      "page_product": "QIDI Max4 3D Printer — Max4 / Standard / Polar Cooler*1",
      "identity": "match",
      "identity_note": "Opens on Max4 Standard with one Polar Cooler gift, variant 51271374078272. The Max4 Combo is a separate option.",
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
      "ships_date": "2027-01-27",
      "waiting_item": "the Polar Cooler",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “QIDI Max4 3D Printer”, “Regular price $1,149.00 USD”, “Sale price $1,049.00 USD”, “Gift Polar Cooler*1”, “In stock, ready to ship”, “The Polar Cooler will be shipped separately within 1 month.” Product .js “Max4 / Standard / Polar Cooler*1”, price 104900, compare_at_price 114900, available true. Cart same variant × 1, USD 104900 cents, discount 0, then count 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "Haiku captured the included cooler’s “within 1 month” wait from the Shipping Notice, while the script quoted it but omitted the wait from its shipping field. The printer ships sooner, so the cooler sets the date at Jan 27, one month from Dec 27 and one day after Haiku’s estimate.",
      "read_at": "2026-12-27T12:28:17Z"
    }
  ]
}
```
