```json
{
  "items": [
    {
      "slug": "anker-solix-c1000-gen-2-ankersolix",
      "page_product": "Anker SOLIX C1000 Gen 2 Portable Power Station - 1,024Wh | 2,000W — Go Without Solar",
      "identity": "match",
      "identity_note": "Opens on the standalone station, variant 52743678394698. The one-unit cart confirms “Go Without Solar”.",
      "price": 529.99,
      "list_price": null,
      "cart_total": 529.99,
      "auto_discounts": [
        {
          "label": "WSTDCHRISTA6",
          "amount": 170.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Due to high demand, all C1000 Gen 2 orders will ship within 3–7 weeks.",
        "Estimated dispatch time varies by product."
      ],
      "ships_text": "within 3–7 weeks",
      "ships_date": "2027-02-08",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Enjoy Festive Perks and Deals Up to 33% Off.",
        "start": "2026-12-15",
        "end": "2026-12-28",
        "url": "https://www.ankersolix.com/portable-power-station-deals-pps",
        "announced": false,
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28"
      },
      "evidence": "US page “United States / English”, “Anker SOLIX C1000 Gen 2 Portable Power Station”, “Go Without Solar”, “×1”, “$529.99”, “Saved $170”, “Add to Cart”. The $699.99 header figure was not crossed out. Shipping Update “will ship within 3–7 weeks”. Product .js and /cart.js returned 404, /cart/add.js returned 405. Store cart “My Cart (1)”, “Go Without Solar”, “WSTDCHRISTA6 ( -$170.00)”, “Total: $529.99”. Removed and verified empty.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The page’s Shipping Update explicitly says “within 3–7 weeks”, which Haiku captured and the script quoted but omitted from its shipping fields. Seven weeks from Dec 21 is Feb 8, one day later than Haiku’s calculated date.",
      "read_at": "2026-12-20T21:28:54Z"
    },
    {
      "slug": "anker-solix-c2000-gen-2",
      "page_product": "Anker SOLIX C2000 Gen 2 Portable Power Station - 2,048Wh | 2,400W",
      "identity": "match",
      "identity_note": "Opens on variant 53152183189834, the standalone 2,048Wh station.",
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
        "Estimated dispatch time varies by product."
      ],
      "ships_text": "within 8–15 weeks",
      "ships_date": "2027-04-05",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Enjoy Festive Perks and Deals Up to 33% Off.",
        "start": "2026-12-15",
        "end": "2026-12-28",
        "url": "https://www.ankersolix.com/portable-power-station-deals-pps",
        "announced": false,
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28"
      },
      "evidence": "US page “United States / English”, “Check Out Your Selections”, “Anker SOLIX C2000 Gen 2 Portable Power Station - 2,048Wh | 2,400W”, “×1”, “$999.99”, “Saved $200”, “Add to Cart”. Header $1,199.99 was not crossed out. Shipping Update “will ship within 8–15 weeks”. Product .js and /cart.js returned 404, /cart/add.js returned 405. Store cart “My Cart (1)”, “WSTDPX83A1 ( -$200.00)”, “Total: $999.99”. Removed and verified empty.",
      "winner": "both",
      "wrong": {
        "haiku": [
          "price"
        ],
        "script": [
          "ships"
        ]
      },
      "why": "The script matched the $999.99 sale price shown beside Add to Cart and confirmed in the cart, while Haiku used the $1,199.99 header price. Haiku captured the 8–15 week wait that the script quoted but omitted from its shipping fields, though 15 weeks from Dec 21 ends Apr 5, a day later than Haiku calculated.",
      "read_at": "2026-12-20T21:29:48Z"
    },
    {
      "slug": "anker-solix-c300x-dc-plus-60-w-solar-panel",
      "page_product": "Anker SOLIX C300 DC Solar Generator + 60W Solar Panel",
      "identity": "different_product",
      "identity_note": "Variant 49702164005194 opens with “C300 DC” and “60W Portable Solar Panel” selected. The model picker lists C300 DC and C300, with no C300X DC choice.",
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
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28"
      },
      "evidence": "US page “United States / English”, “Anker SOLIX C300 DC Solar Generator + 60W Solar Panel”, “Sold Out”, “Notify Me”. No bundle price appeared. The $59.99 and $29.99 prices were for the case and strap. Product .js returned 404. Skipped cart.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly left the C300X DC stock unknown. The script applied “Sold Out” to the requested model even though the page labels the selected 60W bundle “C300 DC” and offers no C300X DC.",
      "read_at": "2026-12-20T21:30:20Z"
    },
    {
      "slug": "anker-solix-everfrost-2-40l",
      "page_product": "Anker SOLIX EverFrost 2 40L Electric Cooler (42 qt)｜1× 288Wh LFP Battery Included — Go Without Solar",
      "identity": "match",
      "identity_note": "Opens on variant 51145810346314 with one removable battery and no solar panel or accessories.",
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
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28"
      },
      "evidence": "US page “United States / English”, “EverFrost 2 40L Electric Cooler (42 qt)｜1× 288Wh LFP Battery Included”, “Removable Battery”, “Go Without Solar”, “×1”, “$799.99”, “Add to Cart”. Product .js and /cart.js returned 404, /cart/add.js returned 405. Store cart “My Cart (1)”, “Go Without Solar”, “Subtotal $799.99”, “Total: $799.99”. Removed and verified empty.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock reading is confirmed by the one-unit $799.99 cart and the absence of a delay beyond “Estimated dispatch time varies by product.” Haiku left stock unknown after its cart check failed.",
      "read_at": "2026-12-20T21:31:20Z"
    },
    {
      "slug": "anker-solix-ps200-bifacial",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied US URL displays Anker’s 404 page with no product or buy box.",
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
        "evidence": "Christmas Sale : Enjoy Festive Perks and Deals Up to 33% Off. | Dec. 15 - 28"
      },
      "evidence": "Page title “404 Not Found - Anker SOLIX US”, body “Oops! The Page Is Missing”, “Return to Home”, footer “United States / English”. Product .js returned 404. No item to cart.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly left stock unknown because the US page says “Oops! The Page Is Missing”. The script treated that 404 message as a sold-out notice without a PS200 listing or stock label.",
      "read_at": "2026-12-20T21:31:42Z"
    }
  ]
}
```
