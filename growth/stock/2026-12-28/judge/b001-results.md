```json
{
  "items": [
    {
      "slug": "aiper-ecosurfer-s2-solar-pool-skimmer",
      "page_product": "Aiper EcoSurfer S2 Cordless Robotic Pool Skimmer",
      "identity": "match",
      "identity_note": "The page opens on the standalone EcoSurfer S2. The cleaner bundles and Aiper Care are separate options.",
      "price": 339.99,
      "list_price": 399.99,
      "cart_total": 339.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Estimated Delivery Date: Dec 29 - Jan 1",
        "Free Delivery",
        "Worry-Free Delivery available with seel"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page showed “United States ( English / $ USD )”, “EcoSurfer S2”, “$339.99”, “$399.99” and “Save $60.00”. The initial purchase bar showed “Estimated Delivery Date: Dec 29 - Jan 1”. The loaded page showed “Add to cart” and “Free Delivery”. Cart showed “(1)”, “In Stock” and “Aiper EcoSurfer S2 Cordless Robotic Pool Skimmer”. Deselecting “Worry-Free Delivery for $8.5” changed “Total” from “$348.49” to “$339.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US cart accepted one EcoSurfer S2 and marked it “In Stock”, confirming the script’s status. Haiku saw an empty cart, which I also saw until the page finished loading and the main Add to cart button worked.",
      "read_at": "2026-12-29T04:32:38Z"
    },
    {
      "slug": "aiper-irrisense-2",
      "page_product": "Aiper IrriSense 2 Smart Sprinkler & Irrigation System",
      "identity": "match",
      "identity_note": "The page opens on one IrriSense 2 for up to 4,800 sq. ft. The two- and three-pack sets are separate offers.",
      "price": 399.99,
      "list_price": 499.99,
      "cart_total": 399.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free Delivery",
        "Worry-Free Delivery available with seel"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page showed “United States ( English / $ USD )”, “IrriSense 2”, “4-in-1 Smart Irrigation System”, “Lawns up to 4800 sq. ft.”, “$399.99”, “$499.99”, “Save $100.00”, “Add to cart” and “Free Delivery”. Cart showed “(1)”, “In Stock”, “Aiper IrriSense 2 Smart Sprinkler & Irrigation System” and “Total: $399.99”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The US cart accepted one IrriSense 2 and explicitly showed “In Stock”, confirming Haiku’s status. The script treated the absence of a dated shipping notice as unknown and missed the cart’s stock label.",
      "read_at": "2026-12-29T04:33:00Z"
    },
    {
      "slug": "allpowers-r1500-sf100-solar-kit",
      "page_product": "ALLPOWERS Solar Generator Kit 1800W (R1500 + SF100 100W Flexible Solar Panel) — R1500 + SF100 100W Solar Panel",
      "identity": "match",
      "identity_note": "The page opens on variant 44309884895385 with one SF100 panel. Its card lists “1 × 100W Solar Panel”.",
      "price": 548.00,
      "list_price": 1028.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "PRE-ORDER",
        "SF100 · Estimated dispatch: from Oct 30, 2026",
        "Local delivery, 3-5 days delivery",
        "Note 2:If you purchase a power station and solar panel combination product, the solar panels and power station will be shipped separately.",
        "Note: If you buy the solar panel and R1500 power station or B1000, they will be shipped separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page showed “ALLPOWERS US”, “R1500 + SF100 100W Solar Panel”, “$548.00 USD”, “$1,028.00 USD” and a disabled “Sold out” button. The card said “PRE-ORDER” and “SF100 · Estimated dispatch: from Oct 30, 2026”. Shipping said “Local delivery, 3-5 days delivery” and the notes said “shipped separately”. Product .js showed variant 44309884895385 with “available”: false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script matched the disabled “Sold out” button and the one-panel variant’s unavailable status in .js, despite the card’s expired October dispatch date. Haiku encountered a bot check and could not determine stock.",
      "read_at": "2026-12-29T04:33:19Z"
    },
    {
      "slug": "allpowers-s2000-2x-sf200-solar-kit",
      "page_product": "ALLPOWERS Solar Generator Kit 2000W (S2000 + SF200 200W Flexible Solar Panel) — S2000+2PCS SF200 200W Solar Panel",
      "identity": "match",
      "identity_note": "The purchase form opens on variant 43450317209753. The product .js identifies it as the two-panel kit.",
      "price": 813.00,
      "list_price": 1699.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Local delivery, 3-5 days delivery",
        "Note 2:If you purchase a power station and solar panel combination product, the solar panels and power station will be shipped separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page showed “ALLPOWERS US”, “$813.00 USD”, “$1,699.00 USD”, “Local delivery, 3-5 days delivery” and “the solar panels and power station will be shipped separately.” The disabled “Sold out” button belonged to variant 43450317209753. Product .js showed “S2000+2PCS SF200 200W Solar Panel” and “available”: false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script matched the two-panel kit’s disabled “Sold out” button and available=false in .js. Haiku’s reported Add to cart button and successful cart do not match the current US page, where the January pre-order notice belongs to the VOLIX P300 add-on.",
      "read_at": "2026-12-29T04:33:44Z"
    },
    {
      "slug": "allpowers-s2000-pro-2x-sf200-solar-kit",
      "page_product": "ALLPOWERS Solar Generator Kit 2400W (S2000 Pro + SF200 200W Flexible Solar Panel) — S2000 PRO+2PCS SF200 200W Solar Panel",
      "identity": "match",
      "identity_note": "The purchase form opens on variant 43450329694361. The product .js identifies it as the Pro kit with two SF200 panels.",
      "price": 863.00,
      "list_price": 1699.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Local delivery, 3-5 days delivery",
        "Note 2:If you purchase a power station and solar panel combination product, the solar panels and power station will be shipped separately."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page showed “ALLPOWERS US”, “$863.00 USD”, “$1,699.00 USD”, “Local delivery, 3-5 days delivery” and “the solar panels and power station will be shipped separately.” The disabled “Sold out” button belonged to variant 43450329694361. Product .js showed “S2000 PRO+2PCS SF200 200W Solar Panel” and “available”: false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script matched the disabled “Sold out” button and available=false in .js for the two-panel Pro kit. Haiku’s cart result does not reflect current availability, and the general 3–5 day delivery message remains visible even while the kit is sold out.",
      "read_at": "2026-12-29T04:34:00Z"
    }
  ]
}
```
