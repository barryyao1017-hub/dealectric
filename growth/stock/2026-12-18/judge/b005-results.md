```json
{
  "items": [
    {
      "slug": "anker-solix-ps400-bifacial",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The US product URL opens Anker’s missing-page screen. There is no product or variant selector.",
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
      "evidence": "Page HTTP 404, “404 Not Found - Anker SOLIX US”, “Oops! The Page Is Missing” and “Return to Home”. Footer “United States / English”. Product .js also returned 404. No price or cart button for this item.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The US page says “the page you are looking for can’t be found.” Haiku correctly left stock unknown, while the script treated the missing page as proof the panel sold out.",
      "read_at": "2026-12-19T11:37:00Z"
    },
    {
      "slug": "anker-solix-s2000",
      "page_product": "Anker SOLIX S2000 Portable Power Station",
      "identity": "match",
      "identity_note": "Opens on “Starter Choice” with “S2000 Portable Power Station” ×1 selected.",
      "price": 699.99,
      "list_price": null,
      "cart_total": 699.99,
      "auto_discounts": [
        {
          "label": "WSTDQ4S2A1",
          "amount": 300.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Orders placed on or after Nov. 26 will ship within 7-13 weeks."
      ],
      "ships_text": "within 7–13 weeks",
      "ships_date": "2027-03-20",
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
      "evidence": "US page “United States / English”, “S2000 Portable Power Station” ×1, “Total Price $699.99”, “Saved $300.00”, “Add to Cart”. $999.99 appeared in plain type above “Special Offer” with no strike or compare-at label. Product .js returned 404. “Shipping Update” reads “Orders placed on or after Nov. 26 will ship within 7-13 weeks.” Cart (1) “Anker SOLIX S2000 Portable Power Station”, “WSTDQ4S2A1”, “Discount Applied: -$300.00”, “Total: $699.99”. Removed, “Cart items: 0”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships_text"
        ]
      },
      "why": "The page’s Nov. 26 shipping update gives the 7–13 week wait Haiku reported, which the script quoted but left out of its shipping field. Counting 13 weeks from Dec. 19 gives Mar. 20, one day after Haiku’s calculated date.",
      "read_at": "2026-12-19T11:37:35Z"
    },
    {
      "slug": "anker-solix-s5000",
      "page_product": "Anker SOLIX S5000 Portable Power Station (UL9540 and UL9540A Certified)",
      "identity": "match",
      "identity_note": "Opens on “Essential Backup” with “S5000 Portable Power Station” ×1 selected.",
      "price": 2799.99,
      "list_price": null,
      "cart_total": 2799.99,
      "auto_discounts": [
        {
          "label": "WSTDCHRISTA1",
          "amount": 800.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Orders placed on or after December 10th will ship within 14 - 15 weeks."
      ],
      "ships_text": "within 14–15 weeks",
      "ships_date": "2027-04-03",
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
      "evidence": "US page “United States / English”, “S5000 Portable Power Station” ×1, “Total Price $2,799.99”, “Saved $800.00”, “Add to Cart”. $3,599.99 appeared in plain type above “Special Offer” with no strike or compare-at label. Product .js returned 404. “Shipping Update” reads “Orders placed on or after December 10th will ship within 14 - 15 weeks.” Cart (1) “Anker SOLIX S5000 Portable Power Station (UL9540 and UL9540A Certified)”, “WSTDCHRISTA1”, “Discount Applied: -$800.00”, “Total: $2,799.99”. Removed, “Cart items: 0”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships_text"
        ]
      },
      "why": "The page’s Dec. 10 shipping update gives the 14–15 week wait Haiku reported, which the script quoted but left out of its shipping field. Counting 15 weeks from Dec. 19 gives Apr. 3, one day after Haiku’s calculated date.",
      "read_at": "2026-12-19T11:38:28Z"
    },
    {
      "slug": "anker-solix-s5000-plus-expansion-battery-plus-2-400w-solar-panel",
      "page_product": "Anker SOLIX S5000 + Expansion Battery + 2× 400W Solar Panel",
      "identity": "match",
      "identity_note": "The us.ankersolix.com link opened the US S5000 page with “Power Independence” selected, variant 67782784713094. The summary showed one bundle with both panels.",
      "price": 5899.99,
      "list_price": null,
      "cart_total": 5899.99,
      "auto_discounts": [
        {
          "label": "WSTDCHRISTA3",
          "amount": 1800.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "ships_later",
      "ship_words": [
        "Orders placed on or after December 10th will ship within 14 - 15 weeks.",
        "If your order includes the 400W solar panel, it will ship separately."
      ],
      "ships_text": "within 14–15 weeks",
      "ships_date": "2027-04-03",
      "waiting_item": "S5000 and expansion battery (400W panels ship separately, date unspecified)",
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
      "evidence": "US page “United States / English”, “S5000 + Expansion Battery + 2× 400W Solar Panel” ×1, “Total Price $5,899.99”, “Saved $1,800.00”, “Add to Cart”. $7,699.99 appeared in plain type above “Special Offer” with no strike or compare-at label. Product .js returned 404. “Shipping Update” reads “Orders placed on or after December 10th will ship within 14 - 15 weeks. If your order includes the 400W solar panel, it will ship separately.” Cart (1) “Anker SOLIX S5000 + Expansion Battery + 2× 400W Solar Panel”, “WSTDCHRISTA3”, “Discount Applied: -$1,800.00”, “Total: $5,899.99”. Removed, “Cart items: 0”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships_text"
        ]
      },
      "why": "The selected kit’s shipping update says “within 14 - 15 weeks” and gives no date for the separate panel shipment. Haiku kept the full wait through Apr. 3, while the script’s “late March” cuts it short.",
      "read_at": "2026-12-19T11:39:11Z"
    },
    {
      "slug": "anywherecam-eagle-4g-trapper-edition",
      "page_product": "Eagle 4G Trapper Edition — Standard Trapper Edition (for locations with good cell signal) $457",
      "identity": "match",
      "identity_note": "The page opened on Standard Trapper Edition, variant 50733065077057. Outpost and refurbished models have separate options.",
      "price": 457.00,
      "list_price": null,
      "cart_total": 457.00,
      "auto_discounts": [],
      "availability": "preorder",
      "ship_words": [
        "Back Order. Ships in 2 weeks.",
        "NOTE: The Trapper Edition is custom-modified in our headquarters in Colorado. Please allow approximately 2 weeks for our team to fabricate your cameras prior to shipping."
      ],
      "ships_text": "in 2 weeks",
      "ships_date": "2027-01-02",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Eagle 4G Trapper Edition”, “Regular price $457.00”, “Pre-Order”, “Back Order. Ships in 2 weeks.” Shopify “US”, “USD”. Product .js “Standard Trapper Edition (for locations with good cell signal) $457”, id 50733065077057, price 45700, compare_at_price null, available true. Cart.js same variant, quantity 1, final_line_price 45700, total_price 45700 USD cents, total_discount 0. After removal item_count 0.",
      "winner": "both",
      "wrong": {
        "haiku": [
          "ships_date"
        ],
        "script": [
          "ships_text"
        ]
      },
      "why": "The notice below “Pre-Order” says “Back Order. Ships in 2 weeks.” Haiku preserved the wait but counted one day short, while the script correctly calculated Jan. 2 from Dec. 19 and substituted that date for the quoted wait.",
      "read_at": "2026-12-19T11:39:48Z"
    }
  ]
}
```
