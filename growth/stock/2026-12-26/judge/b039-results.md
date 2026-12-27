```json
{
  "items": [
    {
      "slug": "growatt-spf-5000us-spf-5000-es",
      "page_product": "Growatt 5kW Stackable Off-Grid Inverter | SPF 5000US | UL 1741",
      "identity": "match",
      "identity_note": "The page opens on SPF 5000US, SKU 1519094, with no variant picker.",
      "price": 750.00,
      "list_price": 899.00,
      "cart_total": 712.50,
      "auto_discounts": [
        {
          "label": null,
          "amount": 37.50,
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
      "evidence": "Page (USD) “SPF 5000US | UL 1741”, “$899.00”, “$750.00”, “(You save $149.00 )”, “Add to Cart”. US cart “Your Cart (1 item)”, “$750.00 $712.50”, “Subtotal: $712.50”. The $37.50 reduction was unnamed. “Tax: $58.78” brought the grand total to “$771.28”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The SPF 5000US was in stock and the cart accepted one at $712.50 before tax. The script’s “Out Of Stock” belonged to the related 3 kW SPF 3000TL LVM-24P, SKU 1519008.",
      "read_at": "2026-12-27T11:25:19Z"
    },
    {
      "slug": "hog-trap-trigger-with-solar-charger-no-camera",
      "page_product": "Hog Trap Trigger with Solar Charger",
      "identity": "match",
      "identity_note": "The only configuration includes the standard unit and a solar panel with battery. No camera is listed.",
      "price": 999.00,
      "list_price": null,
      "cart_total": 999.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Hog Trap Trigger with Solar Charger”, “Free Shipping”, “$999.00”, “Add To Cart”. USD cart “Included in purchase is Standard unit, and solar panel with battery (one).” Cart “1 × $999.00”, “Free shipping”, “Estimated total $999.00”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The rendered trigger page offered “Add To Cart” and the cart accepted one for $999.00 with free shipping. Haiku reported a rendering failure and left stock unknown.",
      "read_at": "2026-12-27T11:26:34Z"
    },
    {
      "slug": "hostinger-premium-wordpress-hosting",
      "page_product": "Hostinger Premium managed hosting for WordPress, 48 months",
      "identity": "match",
      "identity_note": "The plan table opens on 48 months. Premium has its own cart link. Price and list price are monthly rates, with the full term billed upfront.",
      "price": 2.99,
      "list_price": 11.99,
      "cart_total": 143.52,
      "auto_discounts": [
        {
          "label": "Save 75%",
          "amount": 432.00,
          "applies_in_cart": true,
          "first_order": false
        },
        {
          "label": "Free domain (choose after purchase)",
          "amount": 13.99,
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
      "evidence": "Page “Premium”, “48 months plan”, struck “$11.99”, “$2.99 /mo”, “Today you pay $143.52 for 48 months.” Premium offer “USD”, “InStock”. Cart “Premium plan”, “48-month period”, “Save 75%”, “$575.52” to “$143.52”, “Free domain (choose after purchase)” from “$13.99” to “$0”, “Total” $143.52. No remove control for the base plan was available, so the cart tab was closed without continuing.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Premium was orderable immediately through “Choose plan, 48 months Premium plan”, which opened “Your cart” with one Premium plan. Haiku mistook the plan table for a catalog and assumed choosing Premium would start checkout.",
      "read_at": "2026-12-27T11:27:29Z"
    },
    {
      "slug": "hughes-power-watchdog-gen-ii-30a-wi-fi-epo-pwd30epow",
      "page_product": "Hughes Autoformer Power Watchdog Gen II PWD30EPOW WiFi Bluetooth 30 Amp Portable RV Surge Protector with Auto Shutoff",
      "identity": "match",
      "identity_note": "The page opens on the 30 A PWD30EPOW with auto shutoff, item 08-7864.",
      "price": 279.99,
      "list_price": 379.99,
      "cart_total": 279.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Usually ships in 1 business day",
        "Ships free."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "USD page “Part PWD30EPOW”, “with Auto Shutoff”, “List Price: $379.99”, “$279.99”, “You save $100.00!”, “Quantity in Stock :33”, “Availability: In Stock”, “Usually ships in 1 business day”, “Ships free.” US cart “Cart 1”, “PWD30EPOW”, “FREE SHIPPING $0.00”, “Cart total $279.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The PWD30EPOW page showed 33 in stock with normal one-business-day dispatch, and the cart accepted one for $279.99. Haiku saw a blank body during loading and missed the rendered stock notice.",
      "read_at": "2026-12-27T11:28:59Z"
    },
    {
      "slug": "hughes-power-watchdog-gen-ii-30a-wi-fi-pwd30w-no-epo",
      "page_product": "Hughes Autoformer Power Watchdog Gen II PWD30W WiFi & Bluetooth Portable RV Surge Protector 30 Amp",
      "identity": "match",
      "identity_note": "The page opens on PWD30W, item 08-7863. The description mentions cutting power, but the separate PWD30EPOW appears only among other products.",
      "price": 189.95,
      "list_price": null,
      "cart_total": 135.95,
      "auto_discounts": [
        {
          "label": "**Click For Lower Price**",
          "amount": 54.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Usually ships in 1 business day",
        "Ships free."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "USD page “Part PWD30W”, “$189.95”, “**Click For Lower Price**”, “Quantity in Stock :30”, “Availability: In Stock”, “Usually ships in 1 business day”, “Ships free.” US cart “Cart 1”, “PWD30W”, “FREE SHIPPING $0.00”, “Cart total $135.95”. Standard Add To Cart reduced the price by $54.00 without a code.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The PWD30W page showed 30 in stock with normal one-business-day dispatch, and the cart accepted one at $135.95. Haiku reported a blank page and missed the visible stock count and shipping notice.",
      "read_at": "2026-12-27T11:30:07Z"
    }
  ]
}
```
