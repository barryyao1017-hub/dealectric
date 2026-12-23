```json
{
  "items": [
    {
      "slug": "3dmakerpro-turtle-series-s-module",
      "page_product": "Turtle Series S Module — Standard",
      "identity": "match",
      "identity_note": "Opened on S Module, Standard, variant 45567288508485.",
      "price": 489.00,
      "list_price": 699.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Up to 50% off selected models",
        "start": null,
        "end": "2026-12-30",
        "url": "https://store.3dmakerpro.com/collections/christmas-sale",
        "announced": false,
        "evidence": "Christmas Sale · Up to 50% off selected models · Shop now → | Ends Dec 30 · 10:00 UTC"
      },
      "evidence": "Page (US/USD) shows “Turtle Series S Module”, “Standard”, “Sale price $489.00”, “Regular price $699.00” and a disabled “Sold out” button. Shopify .js shows “Standard”, price 48900, compare_at_price 69900, available false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US buy box says “Sold out” and .js marks Standard unavailable. Haiku’s available true conflicts with the current US variant.",
      "read_at": "2026-12-23T01:18:04Z"
    },
    {
      "slug": "70mai-a810-front-plus-rear-cam-set",
      "page_product": "70mai Dash Cam 4K A810 with Sony STARVIS 2 IMX678, 4G LTE & Dual HDR Supported — Front+Rear Cam",
      "identity": "match",
      "identity_note": "Opened on 4G Gift Box (US Only). Selected Front+Rear Cam, variant 40387925639214.",
      "price": 129.99,
      "list_price": 149.99,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Shipping calculated at checkout."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page shows “United States (USD $)” and “70mai Dash Cam 4K A810”. Selecting “Front+Rear Cam” shows “$149.99”, “$129.99”, “Save 13%”, “Sold out” and “Shipping calculated at checkout.” Shopify .js shows price 12999, compare_at_price 14999, available false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected Front+Rear Cam shows “Sold out” and .js confirms available false. Haiku hit a bot check, and the initial “Add to cart” belongs to the 4G Gift Box.",
      "read_at": "2026-12-23T01:18:33Z"
    },
    {
      "slug": "a2z-ev-stellar-nacs-to-j1772",
      "page_product": "NACS Charger to J1772 Vehicle | AC | 80A | Certified to UL 2252 - CAN/CSA C22.2 | The Stellar Adapter",
      "identity": "match",
      "identity_note": "Opened on the only variant, Default Title, 42163686113480.",
      "price": 103.20,
      "list_price": 129.00,
      "cart_total": 103.20,
      "auto_discounts": [
        {
          "label": "Early Boxing Day — 20% Off Adapters & AC Cords",
          "amount": 25.80,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping within Canada and USA excl. Alaska, Hawaii and US territories",
        "Ships from our US and Canadian warehouses"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "EARLY BOXING DAY DEALS",
        "headline": "20% OFF",
        "start": "2026-12-20",
        "end": "2026-12-31",
        "url": null,
        "announced": false,
        "evidence": "EARLY BOXING DAY DEALS · DEC 20–31\nEARLY BOXING DAY DEALS: 20% OFF\nNo code needed\nEarly Boxing Day price applied automatically in your cart. Valid Dec 20–31 on new orders only."
      },
      "evidence": "US page shows “The Stellar Adapter”, crossed-out “Regular price $129.00 USD”, “Sale price $103.20 USD”, “Add to Cart” and “Ships from our US and Canadian warehouses”. Shopify .js shows “Default Title”, price 12900, compare_at_price null, available true. Cart shows “Early Boxing Day — 20% Off Adapters & AC Cords”, quantity 1, total_discount 2580, total_price 10320 USD cents.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": []
      },
      "why": "The buy box advertises $103.20 before any code, and the one-unit cart confirms $103.20 after the automatic $25.80 discount. Haiku used the $129.00 Shopify base price even though the page crosses it out and labels $103.20 the sale price.",
      "read_at": "2026-12-23T01:19:16Z"
    },
    {
      "slug": "acopower-100w-portable-solar-panel-kit-foldable-suitcase",
      "page_product": "ACOPower 100w 12v Portable Solar Panel Kit, Foldable Mono Suitcase, ProteusX Waterproof 20A Charge Controller",
      "identity": "match",
      "identity_note": "Opened on the only variant, Default Title, SKU HY-PTK-100WPX20A.",
      "price": 189.00,
      "list_price": null,
      "cart_total": 189.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “Foldable Mono Suitcase, ProteusX Waterproof 20A Charge Controller”, “SKU: HY-PTK-100WPX20A”, “$ 189.00” and “Add To Cart”. Shopify .js shows “Default Title”, price 18900, compare_at_price null, available true. Cart shows quantity 1, total_price 18900 USD cents, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The fully rendered buy box offers “Add To Cart”, .js confirms availability and the cart accepted one kit at $189.00 with no shipping delay shown. Haiku saw only the navigation and encountered a cart bot check.",
      "read_at": "2026-12-23T01:19:53Z"
    },
    {
      "slug": "aims-power-picoglf4024240sul-4000w-24v-120-240v-split-phase-ul",
      "page_product": "PICOGLF4024240SUL - 4000 Watt Pure Sine Inverter Charger 24Vdc / 120Vac Output Listed To",
      "identity": "match",
      "identity_note": "Opened on the sole Default Title variant. The SKU and description confirm the AIMS Power 24V split-phase 120/240Vac UL/CSA model despite the shortened heading.",
      "price": 1520.00,
      "list_price": null,
      "cart_total": 1520.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "SPECIAL ORDER - NORMALLY SHIPS IN 3-4 WEEKS",
        "Free Shipping on all orders over $89"
      ],
      "ships_text": "3-4 weeks",
      "ships_date": "2027-01-20",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page shows “SKU: PICOGLF4024240SUL”, “Split phase 120/240Vac output”, “Listed to UL 458, 1741, 1012 and CSA 22.2 NO. 107.1 & 107.2”, “SPECIAL ORDER - NORMALLY SHIPS IN 3-4 WEEKS”, “$1,520.00” and “Add to Cart”. Shopify .js shows “Default Title”, price 152000, compare_at_price 0, available true. Cart shows quantity 1, total_price 152000 USD cents, total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "Haiku captured the SKU’s “3-4 WEEKS” wait, which the script quoted but omitted from its shipping field. Four weeks from December 23 gives January 20, 2027, one day later than Haiku’s calculated date.",
      "read_at": "2026-12-23T01:20:27Z"
    }
  ]
}
```
