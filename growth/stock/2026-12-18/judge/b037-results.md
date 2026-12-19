```json
{
  "items": [
    {
      "slug": "ugreen-lightning-to-3-5mm-adapter-mfi",
      "page_product": "Adapter Cables",
      "identity": "not_a_product_page",
      "identity_note": "Redirects to https://us.ugreen.com/collections/audio-video-cables. Neither listing is the Lightning to 3.5mm adapter.",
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
        "headline": "Up to 45% Off + Up to Extra 10%Off",
        "start": null,
        "end": null,
        "url": "https://us.ugreen.com/pages/ugreen-christmas-sales",
        "announced": false,
        "evidence": "🎄Christmas Sale / Up to 45% Off + Up to Extra 10%Off | Code: 26XMAS"
      },
      "evidence": "US/USD page “Adapter Cables for HDMI, USB, Audio & More | UGREEN US” lists “UGREEN USB C to Lightning Audio Adapter” and “USB-C to 10G Ethernet Adapter”. Original product .js returned HTTP 404. No matching item to cart.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The US page redirects to a collection with no buy box for this adapter, and the product .js returns 404. The script treated a missing listing as a sold-out variant, but the store shows no such variant.",
      "read_at": "2026-12-19T14:23:40Z"
    },
    {
      "slug": "ulanzi-zero-y-travel-tripod",
      "page_product": "Ulanzi Zero Y Lightweight Travel Tripod with Arca-Swiss Ball Head 3028",
      "identity": "match",
      "identity_note": "Opens on Zero Y Lightweight Travel Tripod 3028, variant 45827126657245. Kits 1–4 are separate options.",
      "price": 279.95,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free Shipping $79+ (VIP $49+)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Festive Surprises Await - 20% Off Select Gear + Exciting Bonus Gifts",
        "start": null,
        "end": null,
        "url": "https://www.ulanzi.com/pages/christmas-sale",
        "announced": false,
        "evidence": "🎄Christmas Sale | Festive Surprises Await - 20% Off Select Gear + Exciting Bonus Gifts"
      },
      "evidence": "US/USD page “Model: Zero Y Lightweight Travel Tripod 3028”, “Regular price” $279.95, “Add to cart”, “Free Shipping $79+ (VIP $49+)”. Product .js 45827126657245 “available”: true, “price”: 27995, “compare_at_price”: null. Both /cart/add.js attempts returned “TimeoutError: signal timed out”. /cart.js showed “item_count”: 0. Cart total and discounts unverified.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected 3028 shows Add to cart, Shopify marks it available and the page gives no delayed shipping notice. Haiku left stock unknown after the cart timeout, which also prevented me from confirming the total.",
      "read_at": "2026-12-19T14:25:55Z"
    },
    {
      "slug": "uperfect-be156mf-folding-dual-monitor-formerly-delta",
      "page_product": "BE156MF | Folding Business Monitor Dual Portable Display Bult-in Stand",
      "identity": "match",
      "identity_note": "The only variant is Default Title (39991658577992). The page confirms “This monitor was originally called Delta”.",
      "price": 379.99,
      "list_price": 629.99,
      "cart_total": 342,
      "auto_discounts": [
        {
          "label": "Merry Christmas: Buy 1 Get 10% Off",
          "amount": 37.99,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free Delivery Worldwide",
        "Shipping 2-7 days from oversea warehouse or 15-25 days by international express."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Merry Christmas",
        "headline": "Buy 1 Get 10% Off",
        "start": null,
        "end": null,
        "url": "https://uperfect.com/collections/portable-monitor-deal",
        "announced": false,
        "evidence": "Page menu “🎅Merry Christmas”, cart “Merry Christmas: Buy 1 Get 10% Off”."
      },
      "evidence": "US/USD page “BE156MF | Folding Business Monitor Dual Portable Display Bult-in Stand”, “$379.99$629.99”, “Add To Cart”, “Shipping 2-7 days from oversea warehouse or 15-25 days by international express.” Product .js 39991658577992 “Default Title”, “available”: true, “price”: 37999, “compare_at_price”: 62999. Cart “BE156MF” × 1, “Merry Christmas: Buy 1 Get 10% Off” −$37.99, total $342.00 USD.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "“Pre-Order” is a navigation link to /collections/pre-order-portable-monitors that the script mistook for a BE156MF notice. The buy box shows “Add To Cart” with normal delivery times, .js marks the model available and the cart accepted one.",
      "read_at": "2026-12-19T14:27:03Z"
    },
    {
      "slug": "uperfect-gr16dq",
      "page_product": "GR16DQ | 120Hz Gaming Monitor 1600P 16 Inch Display VESA",
      "identity": "match",
      "identity_note": "The only variant is Default Title (40609548042312). The buy box selects the standalone GR16DQ. The bundle is separate.",
      "price": 189.99,
      "list_price": 269.99,
      "cart_total": 171,
      "auto_discounts": [
        {
          "label": "Merry Christmas: Buy 1 Get 10% Off",
          "amount": 18.99,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free Delivery Worldwide",
        "Shipping 2-7 days from oversea warehouse or 15-25 days by international express."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Merry Christmas",
        "headline": "Buy 1 Get 10% Off",
        "start": null,
        "end": null,
        "url": "https://uperfect.com/collections/portable-monitor-deal",
        "announced": false,
        "evidence": "Page menu “🎅Merry Christmas”, cart “Merry Christmas: Buy 1 Get 10% Off”."
      },
      "evidence": "US/USD page “GR16DQ | 120Hz Gaming Monitor 1600P 16 Inch Display VESA”, “$189.99$269.99”, “Add To Cart”, “Shipping 2-7 days from oversea warehouse or 15-25 days by international express.” Product .js 40609548042312 “Default Title”, “available”: true, “price”: 18999, “compare_at_price”: 26999. Cart “GR16DQ” × 1, “Merry Christmas: Buy 1 Get 10% Off” −$18.99, total $171.00 USD.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "“Pre-Order” is a navigation link to /collections/pre-order-portable-monitors that the script mistook for a GR16DQ notice. The buy box shows “Add To Cart” with normal delivery times, .js marks the model available and the cart accepted one.",
      "read_at": "2026-12-19T14:27:30Z"
    },
    {
      "slug": "vantrue-e360",
      "page_product": "Vantrue E360 | E360 ACE — E360",
      "identity": "match",
      "identity_note": "The URL selects E360, variant 50593064812853. E360 ACE is a separate option.",
      "price": 134.99,
      "list_price": 299.99,
      "cart_total": 134.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Fast shipping & returns"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Deals",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://www.vantrue.com/pages/2026-christmas-deals",
        "announced": false,
        "evidence": "US page navigation “Christmas Deals”."
      },
      "evidence": "US page “Model: E360”, “210° + 210°”, “5.2K (5184*1944P)”, “Sale price” $134.99 USD, “Regular price” $299.99 USD, “Add to cart”, “Fast shipping & returns”. Product .js 50593064812853 “E360”, “price”: 13499, “compare_at_price”: 29999, “available”: true. Cart “E360 | E360 ACE - E360” × 1, “total_price”: 13499 USD cents, “total_discount”: 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script’s unavailable flag conflicts with the selected E360’s “Add to cart” button and available true for variant 50593064812853 in .js. The cart accepted one E360 at $134.99 with no shipping delay shown on the page.",
      "read_at": "2026-12-19T14:27:54Z"
    }
  ]
}
```
