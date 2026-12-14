```json
{
  "items": [
    {
      "slug": "tivoli-audio-model-one-bt",
      "page_product": "Tivoli Audio Model One BT — Walnut / Beige",
      "identity": "match",
      "identity_note": "The page opens on Walnut / Beige. No color was specified.",
      "price": 179.99,
      "list_price": null,
      "cart_total": 179.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "FREE SHIPPING ABOVE $299.99"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page (USD) shows “Model One BT”, “Walnut / Beige”, “$179.99”, “This product is out of stock.” and “ADD TO CART”. Product .js lists “Walnut / Beige” with price 17999, compare_at_price null and available true. Cart.js showed one “Model One BT - Walnut / Beige”, total_price 17999 USD cents and total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock status is confirmed by the selected variant’s availability in .js and a successful one-unit cart addition despite the page’s conflicting stock message. Haiku timed out before checking the selection and cart.",
      "read_at": "2026-12-13T12:15:17Z"
    },
    {
      "slug": "torqeedo-travel-s-essential-package",
      "page_product": "Torqeedo Travel S — Essential Package (Short, Travel Battery)",
      "identity": "match",
      "identity_note": "The US page opens on the short shaft and standard Travel Battery, items 1160-00 and 1166-10.",
      "price": 3398.00,
      "list_price": null,
      "cart_total": 3398.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Immediate shipping",
        "Immediate shipping",
        "Thank you for your order! We're taking a short holiday break soon – all orders placed from now on will be shipped starting in January."
      ],
      "ships_text": "January",
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "“United States” page shows “Travel S”, “Essential Package”, “$3,398.00”, “Add to cart” and “Immediate shipping” for both motor and battery. The holiday dialog says “all orders placed from now on will be shipped starting in January.” Cart showed “Product Bundle”, “Travel S” $1,799.00 and “Travel Battery” $1,599.00, “Value of goods” $3,398.00 “plus shipping charges”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "Haiku correctly identified the January delay for both components despite their individual “Immediate shipping” labels. The script’s country restriction did not apply to the US storefront, which accepted the package in USD and gave no exact January dispatch day.",
      "read_at": "2026-12-13T12:16:27Z"
    },
    {
      "slug": "tp-link-tapo-c260",
      "page_product": "4K Ultra HD Pan/Tilt Dual-Band WiFi Indoor Security Camera, Tapo C260 RoomCam 360",
      "identity": "match",
      "identity_note": "The selected 4K Pan/Tilt Indoor model is one C260. The 2-pack and 4-pack are separate options.",
      "price": 54.99,
      "list_price": 74.99,
      "cart_total": 54.99,
      "auto_discounts": [
        {
          "label": "$20 off",
          "amount": 20.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Order Today, Get it by Christmas",
        "Free Fast Shipping on $49+",
        "Most Orders Ship in 5 Days",
        "Fast Shipping - Most Orders Delivered in 5 Days (Once shipped)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “Tapo C260 RoomCam 360”, “4K Pan/Tilt Indoor”, “$54.99”, “$74.99”, “Save 27%”, “$20 off”, “ADD TO CART” and “Most Orders Ship in 5 Days”. Product .js shows “Default Title”, price 5499, compare_at_price 7499 and available true. Cart.js showed one C260, USD total_price 5499 and total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock status matches the rendered Add to Cart button, .js availability and accepted cart line. Haiku missed the product when the page failed to render, and the five-day notice describes normal shipping.",
      "read_at": "2026-12-13T12:17:53Z"
    },
    {
      "slug": "tp-link-tapo-c660-kit",
      "page_product": "Tapo C660 Kit 4K Ultra HD Outdoor Pan/Tilt Security Camera with Solar Panel",
      "identity": "match",
      "identity_note": "The page opens on the single 4K Pan/Tilt Solar kit with the panel included. Multi-camera bundles are separate options.",
      "price": 169.99,
      "list_price": null,
      "cart_total": 169.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Order Today, Get it by Christmas",
        "Free Fast Shipping on $49+",
        "Most Orders Ship in 5 Days",
        "Fast Shipping - Most Orders Delivered in 5 Days (Once shipped)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “Tapo C660 Kit 4K Ultra HD Outdoor Pan/Tilt Security Camera with Solar Panel”, “$169.99”, “ADD TO CART” and “Most Orders Ship in 5 Days”. Product .js shows “Default Title”, available true and price and compare_at_price both 16999. No crossed-out price appears for this kit. Cart.js showed one kit, USD total_price 16999 and total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script’s in-stock status matches the rendered page, .js and successful cart addition. Haiku saw an incomplete page, but the loaded page shows standard five-day shipping and no separate delay for the solar panel.",
      "read_at": "2026-12-13T12:20:54Z"
    },
    {
      "slug": "tp-link-tapo-p125m-smart-plug-mini-1-pack",
      "page_product": "Matter-Certified Smart Plug Mini 15A, Tapo P125M",
      "identity": "match",
      "identity_note": "The page opens on the single plug, SKU Tapo P125M, with only the default variant and no pack selector.",
      "price": 11.99,
      "list_price": 19.99,
      "cart_total": null,
      "auto_discounts": [
        {
          "label": "$8 off",
          "amount": 8.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "sold_out",
      "ship_words": [
        "Free Fast Shipping on $49+",
        "Most Orders Ship in 5 Days",
        "Fast Shipping - Most orders delivered in 5 days (Once shipped)"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "US page shows “Matter-Certified Smart Plug Mini 15A, Tapo P125M”, “$11.99”, “$19.99”, “Save 40%”, “$8 off” and “SOLD OUT”. Product .js lists “Tapo P125M”, price 1199, compare_at_price 1999 and available false. “Most Orders Ship in 5 Days” is general store wording. Cart skipped because the plug is sold out.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The script correctly identified the unavailable variant from .js, confirmed by “SOLD OUT” in the plug’s buy box. Haiku encountered a gateway error, and the visible Add to cart buttons belong to other products.",
      "read_at": "2026-12-13T12:21:51Z"
    }
  ]
}
```
