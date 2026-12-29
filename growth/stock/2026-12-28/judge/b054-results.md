```json
{
  "items": [
    {
      "slug": "noco-genius10",
      "page_product": "NOCO GENIUS10 6V/12V 10A Smart Battery Charger",
      "identity": "match",
      "identity_note": "The page opens on GENIUS10 with no variant picker.",
      "price": 99.95,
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
      "evidence": "US page “US / EN”, “GENIUS10”, “6V/12V 10A Smart Battery Charger”, “$99.95”, disabled “OUT OF STOCK”, “NOTIFY WHEN BACK IN STOCK”. Direct request showed a bot check. The background browser rendered the product.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The GENIUS10 buy box explicitly says “OUT OF STOCK” and offers a restock notification. The script found no shipping note and missed the disabled stock button.",
      "read_at": "2026-12-29T09:33:58Z"
    },
    {
      "slug": "oupes-exodus-350",
      "page_product": "OUPES Exodus 350 Portable Power Station | 350W 288Wh — Exodus 350",
      "identity": "match",
      "identity_note": "The page selects the standalone Exodus 350. The two solar panel kits are separate options.",
      "price": 299.00,
      "list_price": null,
      "cart_total": 199.00,
      "auto_discounts": [
        {
          "label": "EDS350199",
          "amount": 100.00,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Free\nShipping",
        "Fast shipping from West & East Coast warehouses."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Up to 56% OFF",
        "start": null,
        "end": null,
        "url": "https://oupes.com/pages/christmas-sale",
        "announced": false,
        "evidence": "Christmas Sale\n\nUp to 56% OFF\n\nGet the Best Price Now"
      },
      "evidence": "Page “Exodus 350”, “$299.00”, “$199 with code auto-applied”, “ADD TO CART”, “US Local Warehouse”, “Fast shipping from West & East Coast warehouses.” Shopify US/USD, .js “Exodus 350” price and compare_at_price both 29900, available true. Cart quantity 1, “EDS350199” 10000 off, total 19900 USD cents. Cleared to 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page offers fast shipping and the cart accepted one standalone Exodus 350 for $199 after the automatic discount. Haiku’s bot check prevented it from seeing the available variant.",
      "read_at": "2026-12-29T09:34:53Z"
    },
    {
      "slug": "philips-taz4300",
      "page_product": "PHILIPS Portable Bluetooth CD Boombox with FM Radio, USB & AUX, Top-Loading CD/CD-R/CD-RW/MP3 Player, Black",
      "identity": "match",
      "identity_note": "The rendered description identifies the black boombox as the Philips TAZ4300. The title omits the model number.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [
        "item ships from third party seller: B&L Photo Inc."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Target US page “Ship to 20147”, “Dulles”, “Bring your music anywhere with the Philips TAZ4300 Portable Bluetooth CD Player Boombox”, “item ships from third party seller: B&L Photo Inc.” Initial “Add to cart” was disabled during loading, then “Something went wrong”. After reload the description rendered, but the price, delivery estimate and cart button were missing.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "Target confirmed the model in Details, but the purchase controls failed to load after retries. I could not verify the script’s arrival estimate or cart the item, so the initial disabled button does not establish stock status.",
      "read_at": "2026-12-29T09:36:25Z"
    },
    {
      "slug": "pococo-galaxy-projector",
      "page_product": "POCOCO Galaxy Projector | Star Projector — Blue & Pink",
      "identity": "match",
      "identity_note": "The supplied URL selects Blue & Pink, variant 44855819632791.",
      "price": 99.99,
      "list_price": 109.99,
      "cart_total": 99.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Local Warehouse : (US/DE/FR/CA/ES/IT)",
        "Delivery in 3-7 days",
        "If out of stock, ships from factory",
        "Delivery in 7-15 days",
        "Shipping：Estimate delivery time: within 7-14 business days from the shipment date. All purchases are free shipping!",
        "Estimated delivery dates are not guaranteed. Items in your order may ship at different times, depending on availability. POCOCO is not liable for shipping delays caused by severe weather or unforeseen events."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Year-End Sale",
        "headline": null,
        "start": null,
        "end": null,
        "url": "https://pococo.com/pages/2026-year-end-sale",
        "announced": false,
        "evidence": "🎁 Year-End Sale 🎁"
      },
      "evidence": "US page “Blue & Pink”, initially “Sale price” $99.99 and “Regular price” $109.99, then “$76.00”, “Christmas Special at Checkout”, “Coupon: XMAS26”, “Discount at checkout”. “Add to cart”, “Delivery in 3-7 days”. Shopify .js “Blue & Pink” 9999, compare_at_price 10999, available true. Cart quantity 1, total 9999 USD cents, discount 0. Cleared to 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "The script picked up the $76 checkout coupon offer. The selected Blue & Pink variant costs $99.99 before codes in both the product .js and the one-unit cart.",
      "read_at": "2026-12-29T09:37:07Z"
    },
    {
      "slug": "polarpro-pmvnd-edition-ii-2-5-or-6-9-stop-version",
      "page_product": "PMVND - Edition II | 2-5 Stop | 49mm",
      "identity": "match",
      "identity_note": "The page opens on the standard 2-5 Stop / 49mm filter. The standard 6-9 Stop / 49mm is also available at the same price.",
      "price": 149.99,
      "list_price": null,
      "cart_total": 149.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “PMVND - Edition II | 2-5 Stop | 49mm”, “SKU:49-2/5-EDII”, “$149.99”, enabled “Add to cart”. Shopify US/USD, .js “2-5 Stop / 49mm” 14999, compare_at_price null, available true. Cart “PMVND - Edition II - 2-5 Stop / 49mm”, quantity 1, total 14999 USD cents, discount 0. Cleared to 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The loaded page hid “This production run is over.” and kept Add to cart enabled for the selected filter. Haiku’s cart request was blocked, but the variant was available in .js and my cart accepted one at $149.99 with no delayed shipping notice.",
      "read_at": "2026-12-29T09:37:42Z"
    }
  ]
}
```
