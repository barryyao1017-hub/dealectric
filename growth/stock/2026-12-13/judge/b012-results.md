```json
{
  "items": [
    {
      "slug": "anker-solix-ps200-bifacial",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied US URL opens the Anker SOLIX 404 page. There is no product or variant picker.",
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
      "evidence": "Page “404 Not Found - Anker SOLIX US”, “Oops! The Page Is Missing”, “United States / English”. Product URL and .js both returned HTTP 404. No buy box or cartable item.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The US page reports a missing URL, leaving stock unknown. The script interpreted the 404 as a sold-out product.",
      "read_at": "2026-12-13T10:29:53Z"
    },
    {
      "slug": "anker-solix-ps400-bifacial",
      "page_product": null,
      "identity": "not_a_product_page",
      "identity_note": "The supplied US URL opens the Anker SOLIX 404 page. There is no product or variant picker.",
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
      "evidence": "Page “404 Not Found - Anker SOLIX US”, “Oops! The Page Is Missing”, “United States / English”. Product URL and .js both returned HTTP 404. No buy box or cartable item.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The US page reports a missing URL, leaving stock unknown. The script interpreted the 404 as a sold-out product.",
      "read_at": "2026-12-13T10:30:08Z"
    },
    {
      "slug": "anker-solix-s2000",
      "page_product": "Anker SOLIX S2000 Portable Power Station",
      "identity": "match",
      "identity_note": "Opens on the single S2000 Portable Power Station under Starter Choice.",
      "price": 699.99,
      "list_price": 999.99,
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
        "Shipping Update",
        "Due to high demand,",
        "- Orders placed before Nov. 18 will ship within 2 - 3 weeks.",
        "- Orders placed on or after Nov. 19 will ship within 4-7 weeks.",
        "- Orders placed on or after Nov. 26 will ship within 7-13 weeks."
      ],
      "ships_text": "within 7–13 weeks",
      "ships_date": "2027-03-14",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page “United States / English”, “S2000 Portable Power Station”, “$699.99”, struck “$999.99”, “Add to Cart”, “Orders placed on or after Nov. 26 will ship within 7-13 weeks.” .js returned 404. Cart “My Cart (1)”, “Anker SOLIX S2000 Portable Power Station”, “WSTDQ4S2A1”, “Discount Applied: -$300.00”, “Total: $699.99”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The page accepts orders and gives a 7–13 week shipping window for orders from Nov. 26 onward, with no preorder label. Haiku captured the delay and the March 14 upper bound, while the script encountered a proxy error.",
      "read_at": "2026-12-13T10:31:10Z"
    },
    {
      "slug": "anker-solix-s5000-plus-expansion-battery-plus-2-400w-solar-panel",
      "page_product": "Anker SOLIX S5000 + Expansion Battery + 2× 400W Solar Panel",
      "identity": "match",
      "identity_note": "The US link redirects to the S5000 Portable Power Station page with varId=67782784713094. The selected order summary shows the expansion battery and two 400W panels.",
      "price": 7699.99,
      "list_price": null,
      "cart_total": 7699.99,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Shipping Update",
        "- Orders placed on or after December 10th will ship within 14 - 15 weeks.",
        "- If your order includes the 400W solar panel, it will ship separately."
      ],
      "ships_text": "within 14–15 weeks",
      "ships_date": "2027-03-28",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “United States / English”, “S5000 + Expansion Battery + 2× 400W Solar Panel”, “×1”, “Total Price $7,699.99”, “Add to Cart”, “will ship within 14 - 15 weeks”, “it will ship separately.” US .js “Default Title”, price 769999, compare_at_price null, available true. After a /cart/add.js tunnel error, the storefront cart showed “My Cart (1)”, “Anker SOLIX S5000 + Expansion Battery + 2× 400W Solar Panel”, “Total: $7,699.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "Haiku saw the base station, but the selected bundle and cart confirm the kit is orderable with a 14–15 week delay, through March 28. The page gives no separate panel date or indication of which part ships last.",
      "read_at": "2026-12-13T10:33:53Z"
    },
    {
      "slug": "anker-zolo-power-bank-10k-30w-a1688",
      "page_product": "Anker Zolo Power Bank (10K, 30W) with a 5.4-inch (13.7 cm) built-in USB-C cable. — Black",
      "identity": "match",
      "identity_note": "The A1688 page opens on Black, quantity one, without a Plus membership.",
      "price": 29.99,
      "list_price": null,
      "cart_total": 29.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "(In Stock) Estimated delivery in 3 - 7 business days.",
        "In Stock—Estimated delivery in 3 - 7 business days."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “United States / English”, “Review Your Selections”, “Anker Zolo Power Bank (10K, 30W)”, “Black”, “×1”, “(In Stock) Estimated delivery in 3 - 7 business days.”, “$29.99”, “Add to Cart”. .js returned 404. Cart “My Cart (1)”, “Black”, “Subtotal $29.99”, “Total: $29.99”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US selection explicitly says “In Stock” with delivery in 3–7 business days, and the cart accepted one black unit. Haiku encountered a tunnel error and could not verify stock.",
      "read_at": "2026-12-13T10:35:00Z"
    }
  ]
}
```
