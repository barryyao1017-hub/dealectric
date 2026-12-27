```json
{
  "items": [
    {
      "slug": "shokz-openfit-2",
      "page_product": "Shokz OpenFit 2, Standard, Black",
      "identity": "match",
      "identity_note": "Opens on OpenFit 2 in Black. Beige is also listed. OpenFit 2+ is a separate model.",
      "price": 179.95,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "Members save 10% on their first order",
          "amount": "10%",
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "Fast & Free Delivery"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “United States/English”, “OpenFit 2”, “Standard”, “Black”, “Regular price” “$179.95”, “Notify me”, “Members save 10% on their first order JOIN NOW >”. Shopify US/USD. Product .js lists “Black” and “Beige” each at price 17995, compare_at_price null, available false. Cart skipped because both are sold out.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": [
          "status"
        ]
      },
      "why": "The loaded page says “Notify me” and .js shows both colors unavailable. Haiku stopped at the navigation and left status unknown, while the script took “Fast & Free Delivery” under “Why Buy from Shokz.com?” as evidence of stock.",
      "read_at": "2026-12-27T12:59:09Z"
    },
    {
      "slug": "sigineer-hp10024d-10000w-24v-120-240v-split-phase-inverter",
      "page_product": "Sigineer HP10024D 10000 Watt Inverter Charger 24V Dc to Ac 120V 240V Pure Sine Wave Power 150A Battery Charger",
      "identity": "match",
      "identity_note": "The single model is HP10024D, a 24V to 120/240V split-phase inverter charger.",
      "price": 3299.00,
      "list_price": null,
      "cart_total": 3399.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "In Stock in the USA – Free Shipping Nationwide.",
        "Available on backorder",
        "Back In Stock In California on Jan 15th 2027. Estimated time of Delivery: 5-10 work days by freight."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Model #: HP10024D”, “24 volt to 120/240vac split phase”, “$3,299.00”, “Add to cart”. Both the buy box and cart say “Available on backorder” and “Back In Stock In California on Jan 15th 2027.” Despite “Free Shipping Nationwide.” the quantity-one cart showed “SUBTOTAL” $3,299.00, “Flat Rate: $100.00” and “TOTAL” $3,399.00. After removal “Your cart is currently empty.”",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The buy box and cart give Jan 15, 2027 for California restocking and “5-10 work days by freight” for delivery. The script used the restock date as the dispatch date, which the store does not specify.",
      "read_at": "2026-12-27T13:00:14Z"
    },
    {
      "slug": "smartish-gripmunk-magsafe-iphone-17",
      "page_product": "Smartish Gripmunk with MagSafe® - Slim Case for iPhone 17, Black Tie Affair",
      "identity": "match",
      "identity_note": "Opens with iPhone 17 and Black Tie Affair selected.",
      "price": 19.99,
      "list_price": 24.99,
      "cart_total": 19.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "🚗 💨 Free shipping on Continental US orders over $35 🚗💨",
        "Free US Shipping $35+"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “GRIPMUNK W/ MAGSAFE”, “iPhone 17”, “(SOLID BLACK) BLACK TIE AFFAIR”, “$19.99”, “$24.99”, “ADD TO CART”, “Free US Shipping $35+”. Shopify US/USD. Product .js “iPhone 17 / Black Tie Affair”, price 1999, compare_at_price 2499, available true. Cart “iPhone 17 / Black Tie Affair” × 1, USD 1999 cents total, 0 discount. Removed, 0 items left.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script caught “Γ” during loading. The rendered iPhone 17 case showed “ADD TO CART” with no delay notice, .js showed available true and the cart accepted one at $19.99.",
      "read_at": "2026-12-27T13:01:15Z"
    },
    {
      "slug": "smartish-side-hustle-vault-magsafe-compatible-wallet",
      "page_product": "Smartish Side Hustle - Vault MagSafe Compatible Wallet, Black Tie Affair",
      "identity": "match",
      "identity_note": "The www URL lands on smartish.com/products/side-hustle-vault-magsafe-compatible-wallet with Side Hustle / Black Tie Affair selected.",
      "price": 39.99,
      "list_price": 44.99,
      "cart_total": 39.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "🚗 💨 Free shipping on Continental US orders over $35 🚗💨",
        "Free US Shipping $35+"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “SIDE HUSTLE VAULT MAGSAFE WALLET”, “(SOLID BLACK) BLACK TIE AFFAIR”, “$39.99”, “$44.99”, “ADD TO CART”, “Free US Shipping $35+”. Shopify US/USD. Product .js “Side Hustle / Black Tie Affair”, price 3999, compare_at_price 4499, available true. Cart “Side Hustle / Black Tie Affair” × 1, USD 3999 cents total, 0 discount. Removed, 0 items left.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku saw only the initial “Γ” while the page was loading. The rendered wallet showed “ADD TO CART” without a delay notice, .js showed available true and the cart accepted one at $39.99.",
      "read_at": "2026-12-27T13:01:59Z"
    },
    {
      "slug": "smartish-side-hustle-vault-magsafe-wallet",
      "page_product": "Smartish Side Hustle - Vault MagSafe Compatible Wallet, Black Tie Affair",
      "identity": "match",
      "identity_note": "The www URL lands on smartish.com/products/side-hustle-vault-magsafe-compatible-wallet with Side Hustle / Black Tie Affair selected.",
      "price": 39.99,
      "list_price": 44.99,
      "cart_total": 39.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "🚗 💨 Free shipping on Continental US orders over $35 🚗💨",
        "Free US Shipping $35+"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “SIDE HUSTLE VAULT MAGSAFE WALLET”, “(SOLID BLACK) BLACK TIE AFFAIR”, “$39.99”, “$44.99”, “ADD TO CART”, “Free US Shipping $35+”. Shopify US/USD. Product .js “Side Hustle / Black Tie Affair”, price 3999, compare_at_price 4499, available true. Cart “Side Hustle / Black Tie Affair” × 1, USD 3999 cents total, 0 discount. Removed, 0 items left.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script’s “Γ” was the first text to render. The selected wallet then showed “ADD TO CART” without a delay notice, .js confirmed availability and the cart accepted one at $39.99.",
      "read_at": "2026-12-27T13:02:39Z"
    }
  ]
}
```
