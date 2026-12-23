```json
{
  "items": [
    {
      "slug": "anker-solix-c2000-gen-2",
      "page_product": "Anker SOLIX C2000 Gen 2 Portable Power Station - 2,048Wh | 2,400W",
      "identity": "match",
      "identity_note": "The US page opens on the standalone station, variant 53152183189834 (Default Title), quantity one.",
      "price": 999.99,
      "list_price": null,
      "cart_total": 999.99,
      "auto_discounts": [
        {
          "label": "WSTDPX83A1",
          "amount": 200.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Due to high demand, all C2000 Gen 2 orders placed on or after December 1st will ship within 8–15 weeks.",
        "Estimated dispatch time varies by product.",
        "Fast, Free Shipping"
      ],
      "ships_text": "within 8–15 weeks",
      "ships_date": "2027-04-07",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Enjoy Festive Perks and Deals Up to 33% Off.",
        "start": "2026-12-15",
        "end": "2026-12-28",
        "url": "https://www.ankersolix.com/portable-power-station-deals-pps",
        "announced": false,
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28    Shop Now>>"
      },
      "evidence": "US page “Anker SOLIX C2000 Gen 2 Portable Power Station” shows “×1”, “$999.99”, “Saved $200” and “Add to Cart”. The $1,199.99 base price has no strikethrough or compare-at value. Shipping Update says “will ship within 8–15 weeks.” Product .js and /cart.js returned 404. Store cart “My Cart (1)” showed “WSTDPX83A1” automatically, “Discount Applied: -$200.00” and “Total: $999.99”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "Haiku captured “within 8–15 weeks” from the station’s Shipping Update, which the script quoted but left out of its shipping fields. The 15-week endpoint from December 23 is April 7, one day later than Haiku’s calculated date.",
      "read_at": "2026-12-23T01:44:11Z"
    },
    {
      "slug": "anker-solix-c300x-dc-plus-60-w-solar-panel",
      "page_product": "Anker SOLIX C300 DC Solar Generator + 60W Solar Panel",
      "identity": "different_product",
      "identity_note": "Variant 49702164005194 opens on C300 DC with the 60W panel selected. The picker offers C300 DC and C300, with no C300X DC option.",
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
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Enjoy Festive Perks and Deals Up to 33% Off.",
        "start": "2026-12-15",
        "end": "2026-12-28",
        "url": "https://www.ankersolix.com/portable-power-station-deals-pps",
        "announced": false,
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28    Shop Now>>"
      },
      "evidence": "US page “Anker SOLIX C300 DC Solar Generator + 60W Solar Panel” shows “Sold Out” and “Notify Me”. Product .js returned 404. The page’s “60W Solar Panel” variant has “availableForSale”: false for the C300 DC. No C300X DC price or stock is shown.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly left the C300X DC stock unknown. The script attributed the selected C300 DC bundle’s “Sold Out” label to the requested C300X DC.",
      "read_at": "2026-12-23T01:45:00Z"
    },
    {
      "slug": "anker-solix-everfrost-2-40l",
      "page_product": "Anker SOLIX EverFrost 2 40L Electric Cooler (42 qt)｜1× 288Wh LFP Battery Included — Go Without Solar",
      "identity": "match",
      "identity_note": "Opens on the 40L cooler with one removable battery, “Go Without Solar” (51145810346314), with no accessories selected.",
      "price": 799.99,
      "list_price": null,
      "cart_total": 799.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Estimated dispatch time varies by product.",
        "Fast, Free Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Enjoy Festive Perks and Deals Up to 33% Off.",
        "start": "2026-12-15",
        "end": "2026-12-28",
        "url": "https://www.ankersolix.com/portable-power-station-deals-pps",
        "announced": false,
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28    Shop Now>>"
      },
      "evidence": "US page “EverFrost 2 40L Electric Cooler (42 qt)｜1× 288Wh LFP Battery Included”, “Removable Battery”, “Go Without Solar”, “×1”, “$799.99”, “Add to Cart” and “Fast, Free Shipping”. Product .js and /cart.js returned 404. Store cart “My Cart (1)” showed the same cooler, “Subtotal $799.99” and “Total: $799.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock reading matches the enabled Add to Cart button and the accepted $799.99 cart line, with no delay notice for the cooler. Haiku left stock unknown after the price and cart failed to load for it.",
      "read_at": "2026-12-23T01:45:25Z"
    },
    {
      "slug": "anker-solix-ps200-bifacial",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The PS200 Bifacial URL opens Anker SOLIX US’s missing-page screen with no product or buy box.",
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
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Enjoy Festive Perks and Deals Up to 33% Off.",
        "start": "2026-12-15",
        "end": "2026-12-28",
        "url": "https://www.ankersolix.com/portable-power-station-deals-pps",
        "announced": false,
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28    Shop Now>>"
      },
      "evidence": "Page title “404 Not Found - Anker SOLIX US”, heading “Oops! The Page Is Missing”, link “Return to Home” and footer “United States / English”. Both the PS200 URL and its .js endpoint returned HTTP 404.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly left stock unknown because the PS200 URL returned a missing-page message. The script treated that message as a sold-out notice without a product listing.",
      "read_at": "2026-12-23T01:45:56Z"
    },
    {
      "slug": "anker-solix-ps400-bifacial",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The PS400 Bifacial URL opens Anker SOLIX US’s missing-page screen with no product or buy box.",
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
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Enjoy Festive Perks and Deals Up to 33% Off.",
        "start": "2026-12-15",
        "end": "2026-12-28",
        "url": "https://www.ankersolix.com/portable-power-station-deals-pps",
        "announced": false,
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28    Shop Now>>"
      },
      "evidence": "Page title “404 Not Found - Anker SOLIX US”, heading “Oops! The Page Is Missing”, link “Return to Home” and footer “United States / English”. Both the PS400 URL and its .js endpoint returned HTTP 404.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly left stock unknown because the PS400 URL returned a missing-page message. The script treated that message as a sold-out notice without a product listing.",
      "read_at": "2026-12-23T01:46:23Z"
    }
  ]
}
```
