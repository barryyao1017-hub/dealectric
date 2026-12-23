```json
{
  "items": [
    {
      "slug": "fitbit-charge-6",
      "page_product": "Fitbit Charge 6 (Coral / Champagne Gold Aluminum)",
      "identity": "match",
      "identity_note": "The product page shows Coral/Champagne Gold Aluminum. I selected that color without Pixel Care+ in the configurator.",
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
      "evidence": "US page “Fitbit Charge 6”, “$99.95”, “$159.95”, “Save $60”. Configurator “Add to cart”. United States cart “Cart (1 item)”, “Fitbit Charge 6 (Coral / Champagne Gold Aluminum)”, “Save on Fitbit Charge 6”, “-$60.00”, “Estimated total” $99.95.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku saw no document body, but Google’s US configurator offered “Add to cart” and the cart accepted one Charge 6 for $99.95 with no preorder or delay notice.",
      "read_at": "2026-12-23T04:58:41Z"
    },
    {
      "slug": "fossibot-f1800-1024wh",
      "page_product": "FOSSiBOT F1800 Portable Power Station | 1,800W 1,024Wh — F1800(Unit Only) / Go Without Solar",
      "identity": "match",
      "identity_note": "Opens on variant 52274071929154, the standalone F1800 without solar panels.",
      "price": 409.00,
      "list_price": 899.00,
      "cart_total": 409.00,
      "auto_discounts": [],
      "availability": "preorder",
      "ship_words": [
        "Pre-order · Restock expected on December 25, 2026 · Orders ship in the order received",
        "Fast dispatch from local warehouses",
        "Fast, Free Shipping"
      ],
      "ships_text": "Dec 25",
      "ships_date": "2026-12-25",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Event",
        "headline": "UP TO 50% OFF",
        "start": null,
        "end": null,
        "url": "https://us.fossibot.com/collections/all",
        "announced": false,
        "evidence": "Christmas Event | UP TO 50% OFF"
      },
      "evidence": "US page “F1800(Unit Only)”, “Go Without Solar”, “$899.00 $409.00”, “PRE-ORDER”, “Restock expected on December 25, 2026”. Product .js “F1800(Unit Only) / Go Without Solar”, available true, price 40900, compare_at_price 89900. Cart quantity 1, USD 40900, discounts []. Page “Final price: $399.00” requires “Copy Code”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The selected unit’s buy box says “PRE-ORDER” and gives December 25, 2026 as the expected restock date, with orders shipping in sequence. Haiku treated .js availability and cart acceptance as evidence of immediate shipment.",
      "read_at": "2026-12-23T04:59:33Z"
    },
    {
      "slug": "fossibot-f1800-200w-solar-kit",
      "page_product": "FOSSiBOT F1800 Solar Generator Kit — F1800 (Unit Only) / 1×SP200 Portable Solar Panel (200W)",
      "identity": "match",
      "identity_note": "The URL initially selects the standard SP200 kit (52320776945986), marked sold out. The page then switches to the SP200 Pro Bifacial kit (69393127375170). Prices and stock refer to the original SP200 kit.",
      "price": 659.00,
      "list_price": 1398.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Fast dispatch from local warehouses",
        "Fast, Free Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Event",
        "headline": "UP TO 50% OFF",
        "start": null,
        "end": null,
        "url": "https://us.fossibot.com/collections/all",
        "announced": false,
        "evidence": "Christmas Event | UP TO 50% OFF"
      },
      "evidence": "US page “1×SP200 Portable Solar Panel (200W)”, “$659.00”, “$1,398.00”, “Sold out”, “COMING SOON”, “NOTIFY ME WHEN AVAILABLE”. Product .js 52320776945986 “F1800 (Unit Only) / 1×SP200 Portable Solar Panel (200W)”, price 65900, compare_at_price 139800, available false. Cart skipped. The page’s “Final price: $649.00” requires “Copy Code”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "Haiku’s empty date matches the only disputed field, although both readers called this a preorder. The linked SP200 kit is sold out with no December 25 notice, and “PRE-ORDER” appears after the page switches to the SP200 Pro.",
      "read_at": "2026-12-23T05:00:05Z"
    },
    {
      "slug": "fossibot-f3600-pro-sp400-pro-solar-kit",
      "page_product": "FOSSiBOT F3600 Pro + 400W Portable Solar Panel | Solar Generator Kit — F3600 Pro Portable Power Station / 1×SP400 Pro Bifacial Portable Solar Panel (400W)",
      "identity": "match",
      "identity_note": "Opens on 68307640254786, the F3600 Pro with one SP400 Pro and no expansion battery. The restock notice covers the kit without identifying a delayed component.",
      "price": 1628.00,
      "list_price": 3498.00,
      "cart_total": 1628.00,
      "auto_discounts": [],
      "availability": "preorder",
      "ship_words": [
        "Tax included. Free Shipping, Fast(3-5 Business Days), delivery from USA.",
        "Note: If you purchase a power station and solar panel combination product, the solar panels and power station will be shipped separately.",
        "Pre-order · Restock expected on December 28, 2026 · Orders ship in the order received",
        "Fast dispatch from local warehouses",
        "Fast, Free Shipping"
      ],
      "ships_text": "Dec 28",
      "ships_date": "2026-12-28",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Event",
        "headline": "UP TO 50% OFF",
        "start": null,
        "end": null,
        "url": "https://us.fossibot.com/collections/all",
        "announced": false,
        "evidence": "Christmas Event | UP TO 50% OFF"
      },
      "evidence": "US page “F3600 Pro Portable Power Station”, “1×SP400 Pro Bifacial Portable Solar Panel (400W)”, “$3,498.00 $1,628.00”, “PRE-ORDER”, “Restock expected on December 28, 2026”. Product .js 68307640254786 available true, price 162800, compare_at_price 349800. Cart quantity 1, USD 162800, discounts []. Page “Final price: $1,618.00” requires “Copy Code”.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "ships"
        ],
        "script": [
          "ships"
        ]
      },
      "why": "The selected kit’s preorder notice now gives December 28, 2026 as expected restock, with orders shipping in sequence. Haiku left the date empty and the script’s December 23 date no longer matches the page.",
      "read_at": "2026-12-23T05:00:32Z"
    },
    {
      "slug": "gardepro-a3s-sp350-kit",
      "page_product": "GardePro A3S Non-Cellular Trail Camera — 1-Pack / Solar Panel SP350",
      "identity": "match",
      "identity_note": "Opens on 1-Pack with Solar Panel SP350 selected, variant 50991139291425.",
      "price": 119.99,
      "list_price": 173.99,
      "cart_total": 119.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Shipping calculated at checkout.",
        "Free global shipping on orders over $50."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Day Deal",
        "headline": "Save Up To $699",
        "start": null,
        "end": null,
        "url": "https://gardepro.com/pages/trail-cameras-on-sale",
        "announced": false,
        "evidence": "🔥Christmas Day Deal, Save Up To $699"
      },
      "evidence": "Page “United States (USD $, EN)”, “GardePro A3S Non-Cellular Trail Camera”, “Sale price” $119.99 USD, “Regular price” $173.99 USD, “Add to cart”. Product .js “1-Pack / Solar Panel SP350”, available true, price 11999, compare_at_price 17399. Cart “1-Pack / Solar Panel SP350”, quantity 1, USD 11999, discounts [].",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku encountered a bot check, but the US page rendered with “Add to cart” and no delay notice. The .js variant was available and the cart accepted one SP350 bundle at $119.99.",
      "read_at": "2026-12-23T05:01:00Z"
    }
  ]
}
```
