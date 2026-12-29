```json
{
  "items": [
    {
      "slug": "ecoflow-delta-pro",
      "page_product": "EcoFlow Battery Solar Generator DELTA Pro 3600Wh, 3600W Output, DELTAPro-US (Generator Only, 1 battery, 0 panels)",
      "identity": "match",
      "identity_note": "Opens on the 3600 W generator alone, with one battery and no solar panels.",
      "price": 1805.22,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Home Depot US page (Thomas Rd, 85018) “Model # DELTAPro-US”, “Generator Only”, “$1,805.22 /case”, “Out of Stock”, “Receive an email when this item is back in stock.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "After a reload, the generator-only buy box showed “Out of Stock” and an email notification form. Haiku saw the product before the price and stock controls loaded.",
      "read_at": "2026-12-29T07:47:13Z"
    },
    {
      "slug": "ecoflow-river-2-pro",
      "page_product": "EcoFlow RIVER 2 Pro Portable Power Station — RIVER 2 Pro (768Wh, 800W)",
      "identity": "match",
      "identity_note": "Opens on the standalone RIVER 2 Pro, variant 54320636198985.",
      "price": 389.00,
      "list_price": 529.00,
      "cart_total": 389.00,
      "auto_discounts": [
        {
          "label": "$140 OFF",
          "amount": 140.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "preorder",
      "ship_words": [
        "Pre-order | ship in late December.",
        "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)"
      ],
      "ships_text": "late December",
      "ships_date": "2026-12-25",
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://us.ecoflow.com/pages/holiday-sale",
        "announced": false,
        "evidence": "US navigation “Holiday Sale”"
      },
      "evidence": "US page “RIVER 2 Pro”, “768Wh Capacity | 800W Output”, “USD $389.00”, “Regular price $529.00”, “$140 OFF”, “Pre-order | ship in late December.”, “ADD TO CART”. .js “RIVER 2 Pro” available true. Cart “EcoFlow RIVER 2 Pro Portable Power Station - RIVER 2 Pro”, quantity 1, USD “total_price”:38900, “total_discount”:0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The selected option says “Pre-order | ship in late December.”, with December 25 representing the late-month window. The script missed that notice and reported the standalone unit as unavailable, though only the bundles were unavailable in .js and the cart accepted one unit.",
      "read_at": "2026-12-29T07:49:08Z"
    },
    {
      "slug": "ecoflow-solar-to-xt60-xt60i-charging-cable",
      "page_product": "EcoFlow Solar to XT60/XT60i Charging Cable — XT60 (11.48ft/3.5m)",
      "identity": "match",
      "identity_note": "The URL selects the 3.5 m XT60 cable, variant 39880496382025.",
      "price": 24.99,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://us.ecoflow.com/pages/holiday-sale",
        "announced": false,
        "evidence": "US navigation “Holiday Sale”"
      },
      "evidence": "US page “XT60 (11.48ft/3.5m)”, “USD $24.99”, “SOLD OUT” then “UNAVAILABLE”. .js 39880496382025 “price”:2499, “compare_at_price”:null, “available”:false.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The selected 3.5 m cable showed “SOLD OUT” and then “UNAVAILABLE” after loading. The .js entry for this exact ID says available false, so Haiku’s reported Add to Cart state was absent on this read.",
      "read_at": "2026-12-29T07:49:49Z"
    },
    {
      "slug": "ecoflow-trail-300-dc-standalone",
      "page_product": "EcoFlow TRAIL Series DC Portable Power Station — TRAIL 300 DC (288Wh) + 110W Solar Panel",
      "identity": "different_variant",
      "identity_note": "The URL names standalone variant 54553980043337, but the picker selects the 110W bundle (54769793499209). It offers the 200 DC and two 300 DC solar bundles. The comparison section links to the standalone unit.",
      "price": 159.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://us.ecoflow.com/pages/holiday-sale",
        "announced": false,
        "evidence": "US navigation “Holiday Sale”"
      },
      "evidence": "US picker “TRAIL 300 DC (288Wh) + 110W Solar Panel”, “USD $369”, “SOLD OUT”. Comparison “TRAIL 300 DC” links to “/cart/54553980043337:1”. .js 54553980043337 “TRAIL 300 DC（288Wh）”, “price”:15900, “available”:false. “compare_at_price”:25000 appears only in .js, with no standalone list price displayed.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The standalone 288Wh variant is sold out according to its exact .js ID. Haiku left status unknown because the picker omitted it, although the standalone entry independently confirms the stock status.",
      "read_at": "2026-12-29T07:50:28Z"
    },
    {
      "slug": "enabot-ebo-air",
      "page_product": "Enabot EBO Air FamilyBot (1080P, automatic laser, infrared auto-recharge)",
      "identity": "match",
      "identity_note": "The EBO Air FamilyBot opens on its only variant, Default Title.",
      "price": 119.00,
      "list_price": 199.00,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "*Only available for delivery within U.S."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “EBO Air FamilyBot”, “1080P”, “Silicon Feather & Automatic Laser”, “auto-recharge”, “Infrared”, “$119.00”, crossed-out “$199.00”, “Out of stocks”, “*Only available for delivery within U.S.”. .js “Default Title”, “price”:11900, “compare_at_price”:19900, “available”:false, currency USD.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The EBO Air buy box says “Out of stocks” and the sole .js variant is unavailable. Haiku encountered a bot check, while the visible “Buy Now” links here belong to EBO Mini and EBO Air 2 recommendations.",
      "read_at": "2026-12-29T07:50:52Z"
    }
  ]
}
```
