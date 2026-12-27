```json
{
  "items": [
    {
      "slug": "noco-genius10",
      "page_product": "NOCO GENIUS10 6V/12V 10A Smart Battery Charger",
      "identity": "match",
      "identity_note": "GENIUS10 is the only model in the buy box.",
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
      "evidence": "US page “US / EN” shows “GENIUS10”, “6V/12V 10A Smart Battery Charger”, “$99.95”, “OUT OF STOCK” and “NOTIFY WHEN BACK IN STOCK”. The initial curl request returned a bot check. The rendered page loaded normally.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The GENIUS10 buy box says “OUT OF STOCK” and offers a restock notification. The script missed that explicit status when it found no shipping notice.",
      "read_at": "2026-12-27T12:14:53Z"
    },
    {
      "slug": "petcube-bites-2-lite",
      "page_product": "Petcube Bites 2 Lite Pet Camera with Treat Dispenser, standalone",
      "identity": "match",
      "identity_note": "Opened on “FREE Lite + Petcube Care”. Selected the standalone Petcube Bites 2 Lite before adding.",
      "price": 99.99,
      "list_price": 149.99,
      "cart_total": 99.99,
      "auto_discounts": [
        {
          "label": "Discount",
          "amount": 50.00,
          "applies_in_cart": true,
          "first_order": false
        },
        {
          "label": "First Order Bonus — Get 10 % OFF your next Petcube purchase",
          "amount": "10%",
          "applies_in_cart": false,
          "first_order": true
        },
        {
          "label": "Buy ONE MORE and get 10% OFF on both",
          "amount": "10%",
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Flexible Shipping",
        "Select from Standard, Expedited, and Priority shipping options, while the exact prices will vary depending on your location and the chosen option.",
        "You got FREE shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Petcube Bites 2 Lite” beside “FREE Lite + Petcube Care”, “$99.99” with “$149.99” struck through, “ADD TO CART” (USD), “Flexible Shipping” and “First Order Bonus” for “10 % OFF your next Petcube purchase”. Cart “Petcube Bites 2 Lite”, “1 item”, “Discount” “-$50.00”, “Total” “$99.99”, “You got FREE shipping” and “Buy ONE MORE and get 10% OFF on both”. After removal “Your Cart is empty.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku reported an empty cart, but the store accepted one standalone Bites 2 Lite at $99.99 with no delayed shipping notice, confirming the script’s in-stock status. Both readers quoted $69.99, while the page and cart agreed on $99.99.",
      "read_at": "2026-12-27T12:15:57Z"
    },
    {
      "slug": "petcube-cam-360",
      "page_product": "Petcube Cam 360, single pan-tilt camera",
      "identity": "match",
      "identity_note": "Opened on the single Petcube Cam 360. The 2 Pack and 3 Pack were separate options.",
      "price": 46.99,
      "list_price": 52.99,
      "cart_total": 46.99,
      "auto_discounts": [
        {
          "label": "Discount",
          "amount": 6.00,
          "applies_in_cart": true,
          "first_order": false
        },
        {
          "label": "First Order Bonus — Get 10 % OFF your next Petcube purchase",
          "amount": "10%",
          "applies_in_cart": false,
          "first_order": true
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "Flexible Shipping",
        "Calculated on Checkout",
        "$3.01 before FREE shipping"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Petcube Cam 360” with “Pan-tilt 360° rotation”, “$46.99” with “$52.99” struck through, “ADD TO CART” (USD), “Flexible Shipping” and “First Order Bonus” for “10 % OFF your next Petcube purchase”. Cart “Petcube Cam 360”, “1 item”, “Discount” “-$6.00”, “Total” “$46.99”, “Shipping” “Calculated on Checkout”. After removal “Your Cart is empty.”",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku reported an empty cart, but the store accepted one Cam 360 at $46.99 with no delayed shipping notice, confirming the script’s in-stock status. Both readers quoted $34.99, while the page and cart agreed on $46.99.",
      "read_at": "2026-12-27T12:16:43Z"
    },
    {
      "slug": "philips-taz4300",
      "page_product": "PHILIPS Portable Bluetooth CD Boombox with FM Radio, USB & AUX, Top-Loading CD/CD-R/CD-RW/MP3 Player, Black",
      "identity": "match",
      "identity_note": "The rendered Details section identifies the black boombox as the Philips TAZ4300. No variant picker appeared.",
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
      "evidence": "Target US page “Dulles”, “Bring your music anywhere with the Philips TAZ4300 Portable Bluetooth CD Player Boombox”, “item ships from third party seller: B&L Photo Inc.” The initial “Add to cart” was disabled, then “Something went wrong” appeared. Reloads showed details without a price or a usable cart button.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "Target’s buy box failed to load fully, so I could not verify the script’s arrival estimate or test stock in the cart. The page initially looked as Haiku described, though the model appeared in Details after reloading.",
      "read_at": "2026-12-27T12:18:30Z"
    },
    {
      "slug": "phrozen-sonic-mega-8k-s",
      "page_product": "Phrozen Sonic Mega 8K S 15\" LCD 3D Printer-Christmas Flash Sale",
      "identity": "match",
      "identity_note": "The only Shopify variant is “Default Title” for the 15-inch Sonic Mega 8K S.",
      "price": 585.00,
      "list_price": 1170.00,
      "cart_total": 585.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Shipping calculated at checkout.",
        "Please expect a standard lead time of approximately 1 week.",
        "Currently, the Phrozen US Store only ships to the mainland United States.",
        "Shipping Notice: In-stock items are prioritized and arranged to ship first. Out-of-stock items will ship once available."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Save Up to 40% + Get a FREE Mystery Gift Box with Any Printer",
        "start": null,
        "end": null,
        "url": "https://us.phrozen3d.com/pages/promotion",
        "announced": false,
        "evidence": "🔥Christmas Sale: Save Up to 40% + Get a FREE Mystery Gift Box with Any Printer"
      },
      "evidence": "After curl returned 429, the rendered US page showed “United States (USD $)”, “Phrozen Sonic Mega 8K S 15\" LCD 3D Printer-Christmas Flash Sale”, “$585.00 $1,170.00”, “Add to cart”. Shipping & Tariff says “Please expect a standard lead time of approximately 1 week.” Product .js “Default Title”, “price”:58500, “compare_at_price”:117000, “available”:true. Cart .js “item_count”:1, “currency”:“USD”, “total_price”:58500, “total_discount”:0. Removal returned “item_count”:0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku’s bot check left the total unconfirmed, but the rendered buy box, available Shopify variant and one-unit $585.00 cart confirm the script’s in-stock status. The one-week lead time is standard handling.",
      "read_at": "2026-12-27T12:19:18Z"
    }
  ]
}
```
