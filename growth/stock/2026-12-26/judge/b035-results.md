```json
{
  "items": [
    {
      "slug": "eviqo-evipower-gen-2-j1772-48a",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied URL redirected to https://eviqo.io/?variant=48026376339769. The EVIQO home page lists several chargers with separate Shop links. No variant was selected.",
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
      "evidence": "US page (Shopify US/USD) shows “Reliable Home EV Charging” and “Choose Your EVIPOWER” with “Shop” links. The original /products/eviqo_level2_ev_charger.js returned HTTP 404.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku’s unknown status fits the missing product page, although I landed on the home page. The script treated a missing listing as confirmation that the Gen 2 was sold out.",
      "read_at": "2026-12-27T11:06:38Z"
    },
    {
      "slug": "eviqo-evipower-gen-3-40a-nema-14-50-nacs",
      "page_product": "EVIQO Gen 3 NACS Level 2 EV Charger, 40A (9.6kW), 240V, NEMA 14-50 Plug-in, for Tesla EVs — 3-year (standard)",
      "identity": "match",
      "identity_note": "Opened on variant 68083065061689 with the standard 3-year warranty. The extended warranty is a separate option.",
      "price": 460.99,
      "list_price": 559.00,
      "cart_total": 460.99,
      "auto_discounts": [
        {
          "label": "Save 18%",
          "amount": 98.01,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "FREE SHIPPING IN 2–5 DAYS",
        "Ships in 1-2 business days",
        "Free Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “EVIPOWER-3 (Gen 3)”, “3-year (standard)”, “Save 18%”, “$460.99”, “$559.00”, “Ships in 1-2 business days” and “Add to Cart”. Shopify .js shows “price”:46099, “compare_at_price”:55900 and “available”:true. USD cart showed one standard charger, total_price 46099 and total_discount 0. Removal left 0 items.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s shipping quote appears beside the selected charger’s price, and the USD cart accepted one for $460.99. Haiku encountered a bot check before it could confirm stock.",
      "read_at": "2026-12-27T11:07:05Z"
    },
    {
      "slug": "fiio-dm15",
      "page_product": "FiiO DM15 Dual AKM AK4493S Portable Stereo CD Player — DM15 White",
      "identity": "match",
      "identity_note": "The page opens on DM15 White. Red, Silver and Black are also listed. Only Silver is described as on hand.",
      "price": 275.00,
      "list_price": 285.99,
      "cart_total": 275.00,
      "auto_discounts": [
        {
          "label": "Save",
          "amount": 10.99,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "📦 Note: Only silver in stock. Other colors are out of stock. Orders will ship in the order received."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sales",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://hifigo.com/collections/sales",
        "announced": false,
        "evidence": "The top navigation shows “Christmas Sales”."
      },
      "evidence": "US page shows “DM15 White”, “Sale price” $275.00, “Regular price” $285.99, “Save” $10.99, “Add to cart” and “Only silver in stock. Other colors are out of stock. Orders will ship in the order received.” Shopify .js shows White (50211100721391) with “price”:27500, “compare_at_price”:28599 and “available”:true. USD cart accepted one “DM15 White” at total_price 27500 with total_discount 0. Removal left 0 items.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script stopped at the out-of-stock notice for white, but the next sentence promises shipment in order of receipt and the cart accepted one white player. Haiku’s delayed status fits this backorder, for which the store gives no date or explicit preorder label.",
      "read_at": "2026-12-27T11:07:27Z"
    },
    {
      "slug": "fitbit-charge-6",
      "page_product": "Fitbit Charge 6 (Coral / Champagne Gold Aluminum)",
      "identity": "match",
      "identity_note": "The US product page opens on Coral/Champagne Gold Aluminum. Selected that color in the configurator and declined Pixel Care+.",
      "price": 99.95,
      "list_price": 159.95,
      "cart_total": 99.95,
      "auto_discounts": [
        {
          "label": "Save on Fitbit Charge 6",
          "amount": 60.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Enter your zip code here to find out when this item arrives"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday deal",
        "headline": "Save $60 on Fitbit Charge 6.",
        "start": null,
        "end": "2027-01-09",
        "url": null,
        "announced": false,
        "evidence": "Holiday deal: Save $60 on Fitbit Charge 6. Ends 01/09."
      },
      "evidence": "US page shows “Fitbit Charge 6”, “Color: Coral/Champagne Gold Aluminum”, “$99.95”, “$159.95” and “Save $60”. Configurator showed “Add to cart”. The United States cart showed “Cart (1 item)”, “Fitbit Charge 6 (Coral / Champagne Gold Aluminum)”, “Save on Fitbit Charge 6”, “-$60.00”, “Shipping” $0.00 and “Estimated total” $99.95. After removal it said “Your cart is empty”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The configurator loaded and enabled Add to cart after I reselected Coral. The cart accepted one for $99.95 with no delay notice, confirming the script’s in-stock status where Haiku saw a blank configuration page.",
      "read_at": "2026-12-27T11:09:54Z"
    },
    {
      "slug": "fopo-s780-14-inch-triple-laptop-screen-extender",
      "page_product": "FOPO S788 Triple Laptop Screen Extender 16″ 1920×1200 IPS — Default Title",
      "identity": "different_product",
      "identity_note": "The link opens the 16-inch S788, variant 62934751183218. The 14-inch S780 is absent from the buy box and variant list, so there was no matching item to cart.",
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
      "evidence": "Page shows “US | $”, “FOPO S788 Triple Laptop Screen Extender 16″ 1920×1200 IPS” and “3 × 16″”. Shopify .js lists only “Default Title” for the S788, with “price”:59999, “compare_at_price”:75999 and “available”:true.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script assigned the S788’s $599.99 offer and in-stock status to the S780. Haiku correctly left the S780’s status unknown because the page and .js offer only the 16-inch S788.",
      "read_at": "2026-12-27T11:10:22Z"
    }
  ]
}
```
