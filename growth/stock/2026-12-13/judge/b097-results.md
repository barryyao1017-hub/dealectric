```json
{
  "items": [
    {
      "slug": "satco-starfish-s11295r1-6-inch-smart-gimbal-rgb-plus-tunable",
      "page_product": "Satco S11295R1 Starfish 15 Watt LED Gimbal Downlight, 6 Inch, 2700K-5000K RGB Tunable White, White Finish",
      "identity": "match",
      "identity_note": "The page opens on S11295R1 in white, sold individually. No variant picker.",
      "price": 74.95,
      "list_price": null,
      "cart_total": 74.95,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “Part #: S11295R1”, “STARFISH Smart Enabled Product”, “6-inch; White Trim”, “RGB, Color-Changing, and Tunable White”, “$74.95 each”, “Add to Cart”. Page data “priceCurrency”: “USD”. Cart “YOUR CART (1 ITEM)”, “SATCO | S11295R1”, “Grand total: $74.95”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The rendered page offered Add to Cart with no delayed shipping notice, and the cart accepted one S11295R1 at $74.95. Haiku stopped before verifying the rendered page and cart.",
      "read_at": "2026-12-13T11:59:39Z"
    },
    {
      "slug": "satechi-dotdisk-80gbps-ssd-enclosure",
      "page_product": "Satechi DotDisk™ 80Gbps SSD Enclosure — Silver",
      "identity": "match",
      "identity_note": "Silver opens selected. Both Silver and Space Black are sold out.",
      "price": 199.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free US Shipping Over $40"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “DotDisk™ 80Gbps SSD Enclosure”, “Color - Silver”, “$199.99 - SOLD OUT”, “Free US Shipping Over $40”. Shopify “US” / “USD”. Product .js “Silver” and “Space Black” each show “price”:19999, “compare_at_price”:null, “available”:false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "After a slow load, the buy box showed “$199.99 - SOLD OUT” and the product .js confirmed both colors unavailable. Haiku could not see the rendered page.",
      "read_at": "2026-12-13T12:00:36Z"
    },
    {
      "slug": "schumacher-sc1281l-100-a-engine-start",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "Summit Racing returned an Incapsula bot check before the product or cart could be read.",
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
      "evidence": "Page response “Request unsuccessful. Incapsula incident ID: 232000940049075602-77891847563253646” (bot check).",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "The bot check prevented an independent stock reading. I could not verify the script’s “Not in Stock” or determine whether Summit would accept a delayed order.",
      "read_at": "2026-12-13T12:00:50Z"
    },
    {
      "slug": "schumacher-sc1353-wheeled-200-a-engine-start",
      "page_product": null,
      "identity": "blocked",
      "identity_note": "The connection failed before Home Depot’s product page or cart loaded.",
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
      "evidence": "Browser “ERR_TUNNEL_CONNECTION_FAILED”. Curl twice returned “CONNECT tunnel failed, response 502”.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "The connection failed before any stock information appeared. I could not verify the script’s “17 ready to ship” for the SC1353.",
      "read_at": "2026-12-13T12:02:14Z"
    },
    {
      "slug": "sharge-hypertower-170-power-bank-170w-25k",
      "page_product": "SHARGE HyperTower 170 Power Bank(4-in-1, 170W, 25K) — Black",
      "identity": "match",
      "identity_note": "The page opens on Black. White is also selectable.",
      "price": 79.90,
      "list_price": null,
      "cart_total": 79.90,
      "auto_discounts": [
        {
          "label": "$30 OFF",
          "amount": 30.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "In stock, ready to ship",
        "Fast Free Worldwide Shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page “United States (USD $)”, “SHARGE HyperTower 170 Power Bank(4-in-1, 170W, 25K)”, “Color: Black”, “In stock, ready to ship”, “Fast Free Worldwide Shipping”. The page initially showed “$30 OFF” but displayed “Sale price $79.90” and “Regular price $79.90”, with no higher visible list price. Product .js for “Black” and “White” showed “available”:true, “price”:7990, “compare_at_price”:10990. After removing “Worry-Free Purchase - USD2.09”, /cart.js showed one Black unit, “total_price”:7990 and “total_discount”:0 in USD.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page said “In stock, ready to ship”, both variants were available in .js, and the cart accepted one Black unit at $79.90. Haiku’s connection failure prevented verification, but the page loaded in the background browser.",
      "read_at": "2026-12-13T12:04:01Z"
    }
  ]
}
```
