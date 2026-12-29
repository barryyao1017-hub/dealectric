```json
{
  "items": [
    {
      "slug": "ebl-d-10-000-mah-retail-4-pack",
      "page_product": "🔥 PRE-ORDER: EBL Rechargeable D Batteries 10000mAh, New Retail Package — Buy 4, Get 4 FREE | Limited Time Offer (Default Title)",
      "identity": "different_variant",
      "identity_note": "The only choice is EB-81412*2, two retail four-packs together. There is no standalone four-pack to price or cart.",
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
      "evidence": "Page (United States, USD) describes “4 Pack D cell rechargeable batteries” but offers “Buy 4, Get 4 FREE” at “$49.99 USD”. Product .js has only “Default Title”, SKU “EB-81412*2”, available true. Page notice for that bundle reads “Pre-order item. Orders are expected to ship next month, once the product has arrived.”",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly identified the pack mismatch. The script applied the eight-battery offer’s pre-order notice to a single retail four-pack that the page does not offer separately.",
      "read_at": "2026-12-29T07:42:43Z"
    },
    {
      "slug": "eco-worthy-10kw-complete-off-grid-solar-power-system-20-48-kwh",
      "page_product": "ECO-WORTHY Complete Off-Grid Solar Power System |20.48kWh/61.44kWh Battery | 10000W 120/240V | 5310W/15340W PV — 5310W PV&20.48kWh Battery",
      "identity": "match",
      "identity_note": "Opens on the requested 5310W PV&20.48kWh Battery kit, SKU L02M590-SRNK10KUSL4800-9.",
      "price": 7999.00,
      "list_price": 10999.00,
      "cart_total": 7999.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "[Shipping Notice] This item includes 590W solar panels, which are large and heavy. They will be packed and shipped on a pallet via truck. Please confirm that your delivery address is accessible for truck deliveries. Other products in your order will be shipped separately via courier.",
        "Free & Fast Delivery",
        "The large 590W panels ship on a pallet by freight truck, while other system components may arrive separately by courier. Confirm truck access and track each shipment individually."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://www.eco-worthy.com/pages/eco-worthy-monthly-special-deals",
        "announced": false,
        "evidence": "🎄Christmas Sale"
      },
      "evidence": "US page “5310W PV&20.48kWh Battery”, “Sale price $7,999”, “Regular price $10,999”, “Add to cart”. Product .js “48421739069689” available true. Cart “L02M590-SRNK10KUSL4800-9” × 1, USD total_price 799900, total_discount 0. Page “shipped on a pallet via truck”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku saw a blank page, but the buy box rendered and the US cart accepted one kit for $7,999, confirming the script’s in-stock status. The shipping notice describes separate deliveries, and the August rack delay appears in a reply to a customer review.",
      "read_at": "2026-12-29T07:43:29Z"
    },
    {
      "slug": "eco-worthy-cubix100-48v-100ah",
      "page_product": "ECO-WORTHY Cubix100 48V 100Ah Server Rack Battery | Bluetooth & WiFi | 10 Years Warranty | UL9540 | UL1973 | UL9540A | CEC Listed — 1 Pack",
      "identity": "match",
      "identity_note": "The supplied variant 45599081890041 opens on 1 Pack, SKU GW-L12L100ACUB100-1.",
      "price": 890.00,
      "list_price": 1299.00,
      "cart_total": 890.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free & Fast Delivery"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://www.eco-worthy.com/pages/eco-worthy-monthly-special-deals?page_source=header_menu",
        "announced": false,
        "evidence": "🎄Christmas Sale"
      },
      "evidence": "US page “ECO-WORTHY Cubix100 48V 100Ah Server Rack Battery”, “1 Pack”, “Sale price $890”, “Regular price $1,299”, “Add to cart”, “Free & Fast Delivery”. Product .js “1 Pack” available true. Cart “GW-L12L100ACUB100-1” × 1, USD total_price 89000, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku reported HTTP 429, but the US page rendered with no delay notice and Shopify marked the one-pack available. The cart accepted one at $890, confirming the script’s in-stock status.",
      "read_at": "2026-12-29T07:43:52Z"
    },
    {
      "slug": "ecoflow-400w-portable",
      "page_product": "EcoFlow 400W Lightweight Portable Solar Panel (MC4-type Connector) — 400W Portable Solar Panel",
      "identity": "match",
      "identity_note": "Redirects to /products/ecoflow-400w-lightweight-portable-solar-panel. The selected single-panel option matches the supplied 400W Portable name. No generation or connector was specified.",
      "price": 699.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)",
        "Ships late December"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://us.ecoflow.com/pages/holiday-sale",
        "announced": false,
        "evidence": "Holiday Sale"
      },
      "evidence": "US page “EcoFlow 400W Lightweight Portable Solar Panel (MC4-type Connector)”, selected “400W Portable Solar Panel”, “USD $699”, “Ships late December”, “SOLD OUT”. Product .js variant 67907765502025 has price 69900, compare_at_price 69900, available false. No separate crossed-out price.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku treated the Lightweight redirect as a model mismatch, although the selected single-panel option matches the requested name. The script’s “Notify Me” is hidden, but the visible “SOLD OUT” button and .js available false confirm its status despite the shipping label.",
      "read_at": "2026-12-29T07:44:26Z"
    },
    {
      "slug": "ecoflow-delta-3-max-solar-generator-plus-2-220-w",
      "page_product": "EcoFlow DELTA 3 Max Solar Generator — With 500W Solar Kit",
      "identity": "different_variant",
      "identity_note": "Opens on With 500W Solar Kit. The US picker omits With 2 × 220W Solar Panel and switches its direct variant link (55486792499273) back to the 500W kit (55486804099145). The requested kit remains in product .js.",
      "price": 1429.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://us.ecoflow.com/pages/holiday-sale",
        "announced": false,
        "evidence": "Holiday Sale"
      },
      "evidence": "US page “EcoFlow DELTA 3 Max Solar Generator”, “Selection Summary” shows “With 500W Solar Kit”. Product .js “With 2 × 220W Solar Panel”, SKU “D3M-220WSP-2”, price 142900, compare_at_price 149900, available false. The page shows no crossed-out price for the requested kit.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku correctly saw the picker omit the requested kit but left its status unknown. The exact 2 × 220W variant has available false in .js, confirming the script’s sold-out status, and the visible “Add To Cart” belongs to the 500W kit.",
      "read_at": "2026-12-29T07:45:05Z"
    }
  ]
}
```
