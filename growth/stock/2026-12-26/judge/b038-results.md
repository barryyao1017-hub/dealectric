```json
{
  "items": [
    {
      "slug": "google-pixelsnap-charger",
      "page_product": "Pixelsnap Charger (Fog)",
      "identity": "match",
      "identity_note": "The US page opened on the standalone charger. Fog was the only color listed.",
      "price": 39.99,
      "list_price": null,
      "cart_total": 39.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping†",
        "Enter your zip code here to find out when this item arrives"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page showed “Pixelsnap Charger”, “Colors” / “Fog”, “$39.99”, “Free shipping†” and “Add to cart”. Google Store cart showed “Cart (1 item)”, “Pixelsnap charger”, “Shipping $0.00”, “Estimated total $39.99” and “United States”. After removal it said “Your cart is empty”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku saw the initial “Loading...” state. Once the page finished loading, the charger had an enabled “Add to cart” button and the US cart accepted one at $39.99 with no delayed shipping notice.",
      "read_at": "2026-12-27T11:20:41Z"
    },
    {
      "slug": "gpx-bc112b",
      "page_product": "GPX CD, AM/FM, Line In Boombox - Black (BC112B): Portable Media Player with Built-In Speaker",
      "identity": "match",
      "identity_note": "The page opened on the black BC112B with Shipping selected.",
      "price": 26.49,
      "list_price": null,
      "cart_total": 26.49,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Arrives by Tue, Jan 5",
        "Ships free with  or $35 orders - exclusions apply",
        "Arriving by Tue, Jan 5"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Target US page showed “GPX CD, AM/FM, Line In Boombox - Black (BC112B)”, “$26.49”, “Shipping” and “Arrives by Tue, Jan 5”. Cart showed “Arriving by Tue, Jan 5” and “Subtotal (1 item) $26.49” with no discount. “Shipping $5.99” and “Estimated taxes $1.59” brought the “Est. total” to $34.07. After removal it said “Your cart is empty”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The price was initially blank and “Add to cart” disabled as Haiku observed, then Target enabled shipping and accepted one BC112B. The arrival estimate here was Jan 5, two days earlier than the script saw, and both indicate normal shipping.",
      "read_at": "2026-12-27T11:22:00Z"
    },
    {
      "slug": "growatt-200w-solar-panel",
      "page_product": "Growatt 200W Solar Panel – 1 pc",
      "identity": "match",
      "identity_note": "The page opened on “1 pc” and described a foldable panel with an MC4 connector and IP67 waterproofing.",
      "price": 199.00,
      "list_price": 449.00,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "-$250",
          "amount": 250.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "US Local Warehouse, Free Shipping for All products!",
        "FREE SHIPPING"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page showed “Growatt 200W Solar Panel”, “MC4 Connector”, “Lightweight and foldable”, “Durable & IP67 Waterproof” and “1 pc” at “USD $199.00” alongside “$449.00” and “-$250”. The button read “SOLD OUT”. Product .js for “1 pc” (44629503180987) showed “price”:19900, “compare_at_price”:44900 and “available”:false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku reported a bot check. The rendered US page showed a disabled “SOLD OUT” button for the single panel, and Shopify marked that variant unavailable, confirming the script’s status.",
      "read_at": "2026-12-27T11:22:33Z"
    },
    {
      "slug": "growatt-helios-3600",
      "page_product": "Growatt HELIOS 3600 Portable Power Station – HELIOS 3600",
      "identity": "match",
      "identity_note": "The page opened on the standalone new HELIOS 3600. The extra battery, bundles and used station were separate offers.",
      "price": 1599.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "US Local Warehouse, Free Shipping for All products!",
        "FREE SHIPPING"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page showed “Growatt HELIOS 3600”, “3686Wh capacity & 3600W power output”, the selected “HELIOS 3600” at “USD $1,599.00” and “SOLD OUT”. Product .js for 46290652299451 showed “price”:159900, “compare_at_price”:159900 and “available”:false. No separate crossed-out price appeared.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku encountered a bot check. The US store’s standalone HELIOS 3600 buy button was disabled and read “SOLD OUT”, matching the script and Shopify’s availability flag.",
      "read_at": "2026-12-27T11:22:56Z"
    },
    {
      "slug": "growatt-infinity-2000-pro-3x200w-solar-kit",
      "page_product": "Growatt INFINITY 2000 PRO Portable Power Station – INFINITY 2000 PRO + 3*200W Solar Panel",
      "identity": "match",
      "identity_note": "The supplied URL opened with the three-panel kit selected. The standalone station and other panel counts have separate variants.",
      "price": 1349.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "US Local Warehouse, Free Shipping for All products!",
        "FREE SHIPPING"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page showed “Growatt INFINITY 2000 PRO” and the checked option “INFINITY 2000 PRO + 3*200W Solar Panel” at “USD $1,349.00”. The buy button read “SOLD OUT”. Product .js for 46405190582459 showed “price”:134900, “compare_at_price”:134900 and “available”:false. No separate crossed-out price or component shipping date appeared.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected three-panel kit showed “SOLD OUT” with a disabled button, and its .js entry said “available”:false. Haiku’s reported cart success conflicts with the current status of that exact kit, although the standalone unit and some other bundles remain available.",
      "read_at": "2026-12-27T11:23:28Z"
    }
  ]
}
```
