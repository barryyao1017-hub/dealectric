```json
{
  "items": [
    {
      "identity": "match",
      "cart_total": 101.15,
      "auto_discounts": [
        {
          "label": "15% Off Keyboards - December Holiday Sale",
          "amount": 17.85,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Ready for dispatch in 2~5 days",
        "Tracking number will be available in 7 days after shipment"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "December Holiday Sale",
        "headline": "15% off keyboards · 20% off accessories",
        "start": null,
        "end": null,
        "url": "https://www.lofree.co/collections",
        "announced": false,
        "evidence": "🎄December Holiday Sale · 15% off keyboards · 20% off accessories 🎅"
      },
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "slug": "lofree-flow84",
      "page_product": "Flow84 Low-profile Mechanical Keyboard — 84 Keys, White with Ghost Switches",
      "identity_note": "Opens on 84 Keys, White with Ghost Switches. Black with Phantom Switches is also available in the US.",
      "price": 119.00,
      "list_price": 159.00,
      "evidence": "US page “Flow84”, “84 Keys”, “White with Ghost Switches”, “$119.00”, “Regular price $159.00”, “Add to cart”. Shipping Information says “Ready for dispatch in 2~5 days”. Shopify .js “Flow84 Low-profile Mechanical Keyboard”, both colors “available”: true, “price”: 11900, “compare_at_price”: 15900. Cart “White with Ghost Switches”, quantity 1, “15% Off Keyboards - December Holiday Sale” 1785 cents, total 10115 USD cents.",
      "why": "The script treated the black “outside the US” stock warning as unresolved even though it ends with “US: In stock.” Both .js variants were available and the US cart accepted the white Flow84.",
      "read_at": "2026-12-20T23:56:44.824Z"
    },
    {
      "identity": "match",
      "cart_total": 89.99,
      "auto_discounts": [
        {
          "label": "Total Savings",
          "amount": 70.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping (3-5 business days) on all orders."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "GREAT GIFTS, BETTER DEALS",
        "headline": "Buy one, get one 30%.",
        "start": null,
        "end": null,
        "url": "https://www.logitechg.com/en-us/shop/gaming-deals",
        "announced": false,
        "evidence": "“GREAT GIFTS, BETTER DEALS | BOGO 30%” “Buy one, get one 30%.” “Limited time offer.”"
      },
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "slug": "logitech-g515-lightspeed-tkl",
      "page_product": "G515 LIGHTSPEED TKL — White, English US (QWERTY), Tactile",
      "identity_note": "Opens on White with no style selected. I selected Tactile, the available white style, SKU 920-012535. White Linear was marked “Not available”.",
      "price": 89.99,
      "list_price": 159.99,
      "evidence": "US page “G515 LIGHTSPEED TKL”, “Color White”, “Tactile”, “$89.99”, “$159.99”, “$70.00 off”, “Low stock. Order before it's gone!”, “ADD TO CART”, “Free shipping (3-5 business days) on all orders.” Cart “White”, “English US (QWERTY)”, “Tactile”, “Low Inventory”, “Summary (1)”, “Total Savings -$70.00”, “Total $89.99”. Savings match the page markdown.",
      "why": "Haiku stopped at the initial price range and “BUY NOW” before a style was selected. Selecting Tactile showed “Low stock” and the US cart accepted one at $89.99, confirming the script’s in-stock status.",
      "read_at": "2026-12-20T23:58:10.356Z"
    },
    {
      "identity": "match",
      "cart_total": 129.99,
      "auto_discounts": [
        {
          "label": "Total Savings",
          "amount": 100.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "In stock. Ready to ship",
        "Free shipping (3-5 business days) on all orders."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "GREAT GIFTS, BETTER DEALS",
        "headline": "Buy one, get one 30%.",
        "start": null,
        "end": null,
        "url": "https://www.logitechg.com/en-us/shop/gaming-deals",
        "announced": false,
        "evidence": "“GREAT GIFTS, BETTER DEALS | BOGO 30%” “Buy one, get one 30%.” “Limited time offer.”"
      },
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "slug": "logitech-g915-x-lightspeed-tkl",
      "page_product": "G915 X LIGHTSPEED TKL — White, English US (QWERTY), Tactile",
      "identity_note": "The supplied URL opened on White Tactile, SKU 920-012732. No color was requested. The page’s Black Tactile variant was $139.99 with zero available.",
      "price": 129.99,
      "list_price": 229.99,
      "evidence": "US page “G915 X LIGHTSPEED TKL”, “Color White”, “Tactile”, “$129.99”, “$229.99”, “$100.00 off”, “In stock. Ready to ship”, “ADD TO CART”, “Free shipping (3-5 business days) on all orders.” Black Tactile page data “outofstock”, “availableToSell:0”, “sale:139.99”. Cart “White”, “English US (QWERTY)”, “Tactile”, “In Stock”, “Summary (1)”, “Total Savings -$100.00”, “Total $129.99”. Savings match the page markdown.",
      "why": "Haiku reported an unverified black selection, while the US page opened on white Tactile with “In stock. Ready to ship” and the cart accepted one. The script was right on status, though both readers’ $139.99 price belongs to black.",
      "read_at": "2026-12-20T23:58:53.681Z"
    },
    {
      "identity": "match",
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [
        "North America: 2-7 business days",
        "Handling Time: Orders are processed within 1 business day if in stock.",
        "Free Shipping: Available on all orders."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "slug": "macsecor-s6-15-6-inch-triple-screen-extender",
      "page_product": "Macsecor 15.6″ Triple Screen Extender — S6, New",
      "identity_note": "The product page identifies model S6 and shows Condition: New.",
      "price": 339.00,
      "list_price": 499.00,
      "evidence": "Page “15.6″ Triple Screen Extender”, “SKU: S6”, “Condition: New”, “$ USD”, “Current price is: $339.00.”, “Original price was: $499.00.” Shipping Information “North America: 2-7 business days”, “if in stock.” S6 product container “outofstock” and its own USD offer “http://schema.org/OutOfStock”. No Add to Cart control.",
      "why": "The visible “OUT OF STOCK” labels were on related products, but the S6’s own offer says “OutOfStock” and its product container says “outofstock”. Haiku left status unknown after finding no cart button, while the script’s sold-out result is confirmed independently.",
      "read_at": "2026-12-20T23:59:41.040Z"
    },
    {
      "identity": "match",
      "cart_total": 1299.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Orders are processed within 1–3 business days; free shipping to the contiguous U.S.; product-specific fees apply to Alaska and Hawaii; for Puerto Rico and nearby regions, contact store@mangopower.com.",
        "Shipping Notice: Due to high seasonal demand, please allow an additional 1–2 weeks for shipping.",
        "“Please note: The complimentary 30A cable included in this bundle will ship in mid-December.”"
      ],
      "ships_text": "an additional 1–2 weeks",
      "ships_date": "2027-01-04",
      "waiting_item": "Mango Power E Expansion Battery",
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "UP TO 70%OFF",
        "start": null,
        "end": null,
        "url": "https://www.mangopower.com/pages/sale",
        "announced": false,
        "evidence": "“UP TO 70%OFF” “Christmas Sale”"
      },
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "slug": "mango-power-e-expansion-battery",
      "page_product": "Mango Power E Expansion Battery — 3.5 kWh, Default Title",
      "identity_note": "Redirects to the same product on www.mangopower.com. Shopify lists only Default Title.",
      "price": 1299.00,
      "list_price": 2999.00,
      "evidence": "US page “Expansion Battery for MANGO POWER E | 3.5 kWh”, “$1,299.00”, “Regular price $2,999.00”, “ADD TO CART”, “an additional 1–2 weeks for shipping”, “30A cable included in this bundle will ship in mid-December.” Shopify .js “Default Title”, “price”: 129900, “compare_at_price”: 299900, “available”: true. Cart “Mango Power E Expansion Battery”, quantity 1, total 129900 USD cents, discount 0.",
      "why": "Haiku captured the disputed wait while the script quoted “an additional 1–2 weeks for shipping” but omitted it from the shipping fields. Two weeks from December 21 gives January 4, 2027, one day after Haiku’s estimate, and the mid-December cable notice has already passed.",
      "read_at": "2026-12-21T00:00:06.627Z"
    }
  ]
}
```
