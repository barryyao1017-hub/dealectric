```json
{
  "items": [
    {
      "slug": "monsgeek-fun60-ultra-tmr-tri-mode",
      "page_product": "FUN60 Ultra TMR — Black (Korean Keycaps), Tri-mode",
      "identity": "match",
      "identity_note": "Opens on Black (Korean Keycaps), Tri-mode. Both standard English tri-mode colors were out of stock. The requested model specifies no color or keycap layout.",
      "price": 89.99,
      "list_price": null,
      "cart_total": 89.99,
      "auto_discounts": [],
      "availability": "preorder",
      "ship_words": [
        "Orders placed now may arrive after Christmas — US warehouse stock ships faster!",
        "On Backorder",
        "I understand that this is a Pre-Ordered Product so it will not ship instantly."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page selection “Black (Korean Keycaps)” and “Tri-mode” showed “On Backorder”, “$89.99” and “Pre-Ordered Product”. Variation 127516 had is_pre_order “yes” and equal display and regular prices. USD cart showed “FUN60 Ultra TMR”, “Black (Korean Keycaps) Tri-mode”, “U.S. Only”, quantity 1 and “Total $89.99” after deselecting optional $1.80 shipping protection. No discount. Cart confirmed “Your cart is currently empty.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected tri-mode buy box rendered “On Backorder” and required a preorder acknowledgment before the cart accepted one unit. Haiku encountered a null body and missed the visible notice.",
      "read_at": "2026-12-19T13:26:08Z"
    },
    {
      "slug": "nad-c-3050",
      "page_product": "NAD C 3050 Stereophonic Amplifier",
      "identity": "not_a_product_page",
      "identity_note": "Manufacturer catalog entry for the exact model. The only shopping action is a dealer locator. There is no direct buy box or variant selector.",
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
      "evidence": "US/USD page showed “C 3050”, “STEREOPHONIC AMPLIFIER”, “$1,899.00” and “FIND A DEALER”. Product .js showed “Default Title”, price 189900, compare_at_price null, available false. The displayed figure is a catalog price. No direct sale or cart action was offered.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The US page directs shoppers to “FIND A DEALER” and gives no stock status. The script interpreted Shopify’s available false as sold out even though this catalog page offers no direct purchase.",
      "read_at": "2026-12-19T13:26:48Z"
    },
    {
      "slug": "natures-generator-150w-wind-turbine",
      "page_product": "Nature's Generator 150W Wind Turbine",
      "identity": "match",
      "identity_note": "The single default variant includes the controller and 100 ft cable. The mounting pole is excluded.",
      "price": 549.99,
      "list_price": null,
      "cart_total": 549.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Deals",
        "headline": "Save Up to 25%",
        "start": null,
        "end": null,
        "url": "https://naturesgenerator.com/pages/power-through-the-holidays-sale",
        "announced": false,
        "evidence": "Explore Holiday Deals. Save Up to 25%"
      },
      "evidence": "US page showed “Nature's Generator 150W Wind Turbine”, “Comes with a controller box, 100 ft of wind-rated cable”, “Mounting pole is not included.”, “Regular price $549.99” and “Add to cart”. Product .js showed “Default Title”, 54999, compare_at_price null, available true. USD /cart.js showed quantity 1, total_price 54999, discounts []. “Enjoy 5% discount on your first purchase” appeared under “JOIN OUR NEWSLETTER”. Removal returned item_count 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "ships"
        ],
        "script": []
      },
      "why": "The script’s no-date result matches the live page, which shows “Add to cart” without a reservation or shipping estimate. Both readers quoted a mid-December notice that is absent today, and Haiku assigned a date that had already passed.",
      "read_at": "2026-12-19T13:27:36Z"
    },
    {
      "slug": "natures-generator-powerhouse-gen-2",
      "page_product": "Powerhouse Gen 2 Whole Home Generator — Powerhouse (7200W/4800Wh)",
      "identity": "match",
      "identity_note": "Opens on the 7200W/4800Wh unit with 120/240V output and up to 1,000 W wind input. The Power Pod bundle is a separate option.",
      "price": 2999.99,
      "list_price": 3999.99,
      "cart_total": 2999.99,
      "auto_discounts": [
        {
          "label": "FREE 4-Pack Power Light",
          "amount": 89.99,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "🚚Freight Delivery Notice: Curbside delivery only, subject to safe truck access. Buyer is responsible for moving the product from the carrier’s delivery point to its final location. Inside, garage, or driveway delivery is not included."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Deals",
        "headline": "Save Up to 25%",
        "start": null,
        "end": null,
        "url": "https://naturesgenerator.com/pages/power-through-the-holidays-sale",
        "announced": false,
        "evidence": "Explore Holiday Deals. Save Up to 25%"
      },
      "evidence": "US page showed “Powerhouse (7200W/4800Wh)”, “Regular price $3,999.99”, “Sale price $2,999.99”, “Add to cart” and “FREE 4-Pack Power Light included”. The unavailable label was visually hidden. Product .js showed 40979891912739, price 299999, compare_at_price 399999, available true. USD /cart.js showed one generator at 299999 and “FREE 4-Pack Power Light” deducting 8999 from the gift to zero, total_price 299999. After removal item_count was 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "ships"
        ],
        "script": []
      },
      "why": "The script’s no-date result matches the current buy box, which gives curbside delivery terms and no dispatch date for the generator or gift. The mid-December reservation notice both readers quoted is absent, and Haiku used an expired date.",
      "read_at": "2026-12-19T13:28:22Z"
    },
    {
      "slug": "noco-genius10",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "A human-verification page prevented a product read.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": null,
      "store_sale": null,
      "evidence": "HTTP 403 bot check “Challenge Page” and “Verify you are human by completing the action below.” No product page or cart read.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "NOCO returned a bot check before the buy box appeared, so I could not verify either reader’s stock assessment.",
      "read_at": "2026-12-19T13:28:38Z"
    }
  ]
}
```
