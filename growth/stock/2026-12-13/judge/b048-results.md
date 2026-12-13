```json
{
  "items": [
    {
      "slug": "ecoflow-titan-5000-plus",
      "page_product": "EcoFlow TITAN 5000 Plus Whole Home Battery Storage 5-30kWh — TITAN 5000 Plus",
      "identity": "match",
      "identity_note": "Opens on the standalone TITAN 5000 Plus under Basic, variant 55912999944265.",
      "price": 3699.00,
      "list_price": 4999.00,
      "cart_total": 3699.00,
      "auto_discounts": [],
      "availability": "preorder",
      "ship_words": [
        "Pre-Order: Ships Late January",
        "Pre-order: Ships Late January",
        "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)"
      ],
      "ships_text": "late January",
      "ships_date": "2027-01-25",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page, Basic option: “TITAN 5000 Plus”, “USD $3,699”, “$4,999”, “Pre-Order: Ships Late January”. Selection Summary: “-$1,300”, “Add To Cart”. Product .js: “TITAN 5000 Plus”, 369900 / 499900, available true. Cart: “TITAN 5000 Plus” × 1, USD $3,699.00, discount $0.00.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The product heading and the standalone option both say “Pre-Order: Ships Late January”, which places shipment in late January 2027. The script missed that visible notice, and the cart accepts preorders.",
      "read_at": "2026-12-13T11:08:32Z"
    },
    {
      "slug": "ecoflow-trail-300-dc-plus-45-w-solar-panel",
      "page_product": "EcoFlow TRAIL Series DC Portable Power Station — TRAIL 300 DC (288Wh) + 45W Solar Panel",
      "identity": "match",
      "identity_note": "Opens on the sold-out 110W solar kit. Selected the 45W Solar Panel kit, variant 54590654808137.",
      "price": 219.00,
      "list_price": 229.00,
      "cart_total": 219.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page: “TRAIL 300 DC (288Wh) + 45W Solar Panel”, “$10 OFF”, “USD $219”, “$229”, “ADD TO CART”. Product .js: 45W kit 21900 / 22900, available true. Cart: “TRAIL 300 DC (288Wh) + 45W Solar Panel” × 1, USD $219.00, discount $0.00.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The script quoted the 45W price but left stock unknown. “SOLD OUT” belongs to the default 110W kit, while the selected 45W kit shows “ADD TO CART”, is available in .js and entered the cart without a shipping delay.",
      "read_at": "2026-12-13T11:09:36Z"
    },
    {
      "slug": "eg4-6000xp",
      "page_product": "EG4 6000XP Off-Grid Inverter",
      "identity": "match",
      "identity_note": "Opens on the standalone inverter, SKU 1511090, with no batteries or add-ons selected.",
      "price": 1499.99,
      "list_price": 1629.99,
      "cart_total": 1424.99,
      "auto_discounts": [
        {
          "label": null,
          "amount": 75.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Estimated Shipping: Rates are based on ZIP code and shown as an estimate. Final shipping costs are calculated at checkout once your full address and cart are confirmed."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page: “EG4 6000XP Off-Grid Inverter”, “1511090”, “$1,629.99”, “$1,499.99”, “ADD TO CART”, currency “USD”. Cart: “Your Cart (1 item)”, “$1,499.99 $1,424.99”, no discount name, “Subtotal: $1,424.99”, “Tax: $117.56”, “Grand total: $1,542.55”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku encountered a connection error. The live buy box showed “ADD TO CART” and the cart accepted one 6000XP with no delayed shipping or preorder notice.",
      "read_at": "2026-12-13T11:16:13Z"
    },
    {
      "slug": "eg4-flexboss21-plus-powerpro-wallmount-all-weather-14-3-kwh",
      "page_product": "EG4 FlexBOSS21 & EG4-WallMount Battery Bundle [BNDL-E0022] — 1 EG4 FlexBOSS21 + 1x EG4 280Ah All Weather WallMount",
      "identity": "match",
      "identity_note": "Opens with the single 280Ah All Weather WallMount selected, SKU BNDL-E0022-1-1. The specifications identify this battery as 14.3kWh.",
      "price": 6889.97,
      "list_price": 7866.99,
      "cart_total": 6545.47,
      "auto_discounts": [
        {
          "label": null,
          "amount": 344.50,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Estimated Shipping: Rates are based on ZIP code and shown as an estimate. Final shipping costs are calculated at checkout once your full address and cart are confirmed."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "Page: “1 EG4 FlexBOSS21 + 1x EG4 280Ah All Weather WallMount”, “Energy Storage: 14.3kWh”, “$7,866.99” crossed out, “$6,889.97”, “ADD TO CART”, currency “USD”. Cart: “Your Cart (1 item)”, “1 EG4 FlexBOSS21 + 1x EG4 280Ah All Weather WallMount”, “$6,889.97 $6,545.47”, no discount name, “Subtotal: $6,545.47”, “Tax: $540.00”, “Grand total: $7,085.47”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku could not verify the selection, but the checked option and cart both confirmed one FlexBOSS21 with one 280Ah battery and no delayed shipment. The “Out of stock” notice beside the options refers to the LCD Screen Kit.",
      "read_at": "2026-12-13T11:17:30Z"
    },
    {
      "slug": "eg4-lifepower4-48v-v2-100ah-sr-48-100-lp4-in-02-03",
      "page_product": "EG4 - Lifepower4 48V V2 100AH Server Rack Battery — Default Title",
      "identity": "match",
      "identity_note": "Single default variant 49803753422986 matches the model, voltage, version and capacity. The page does not distinguish the -02 and -03 suffixes.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [
        "Shipping calculated at checkout."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": false,
      "evidence": "Page: “EG4 - Lifepower4 48V V2 100AH Server Rack Battery”, “$1,506.99”, “In Stock”, “Shipping calculated at checkout.” Product .js: “Default Title”, 150699, compare_at_price null, available true. Shopify: country “CA”, currency “CAD” even after US selection. Both /en-us/ and /us/ returned “404 Not Found”. Cart: one battery, CAD $1,506.99, discount CAD $0.00.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The page and cart establish Canadian stock only, and requesting the US region still returned CA/CAD. The script inferred immediate US availability from the absence of a shipping notice, which does not establish US orderability.",
      "read_at": "2026-12-13T11:19:03Z"
    }
  ]
}
```
