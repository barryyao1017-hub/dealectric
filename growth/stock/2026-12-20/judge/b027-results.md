```json
{
  "items": [
    {
      "slug": "google-pixelsnap-charger",
      "page_product": "Pixelsnap Charger (Fog)",
      "identity": "match",
      "identity_note": "The US page lists Fog as the only color.",
      "price": 39.99,
      "list_price": null,
      "cart_total": 39.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free shipping†",
        "Enter your zip code here to find out when this item arrives"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “Pixelsnap Charger”, “Colors” / “Fog”, “$39.99”, “Free shipping†”, “Add to cart”. Cart “Cart (1 item)”, “Pixelsnap charger”, “Estimated total” $39.99, “Enter your zip code here to find out when this item arrives”. After removal “Your cart is empty”.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "After “Loading...” cleared, the US buy box offered Add to cart and the cart accepted one charger at $39.99 with no delayed shipment notice. Haiku saw the loading state.",
      "read_at": "2026-12-20T23:30:13Z"
    },
    {
      "slug": "gpx-bc112b",
      "page_product": "GPX CD, AM/FM, Line In Boombox - Black (BC112B): Portable Media Player with Built-In Speaker",
      "identity": "blocked",
      "identity_note": "The black BC112B title appeared before Target replaced the product page with an error. The retry also failed.",
      "price": null,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Target page “Ship to 20147”, “GPX CD, AM/FM, Line In Boombox - Black (BC112B)”, disabled “Add to cart” and “shipping - loading...”, then “We’re sorry, but something went wrong. Please try again.” Product data requests returned HTTP 435. No price or operable cart control.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "The US page failed while loading fulfillment, as Haiku described. I could not verify the script’s reported out-of-stock message or determine current stock.",
      "read_at": "2026-12-20T23:31:12Z"
    },
    {
      "slug": "growatt-spf-5000us-spf-5000-es",
      "page_product": "Growatt 5kW Stackable Off-Grid Inverter | SPF 5000US | UL 1741",
      "identity": "match",
      "identity_note": "The page opens on SPF 5000US, SKU 1519094, with no variant choice.",
      "price": 750.00,
      "list_price": 899.00,
      "cart_total": 712.50,
      "auto_discounts": [
        {
          "label": null,
          "amount": 37.50,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Growatt 5kW Stackable Off-Grid Inverter | SPF 5000US | UL 1741”, “$899.00”, “$750.00”, “Add to Cart”. Cart “United States”, “Your Cart (1 item)”, line “$750.00 $712.50” with no discount label, “Subtotal: $712.50”, “Tax: $58.78”, “Grand total: $771.28”. After removal “Your cart is empty”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The page offered Add to Cart for the 5 kW SPF 5000US and the cart accepted one with no shipping delay. The script’s “Out Of Stock” belongs to the related 3 kW SPF 3000TL LVM-24P, SKU 1519008.",
      "read_at": "2026-12-20T23:31:53Z"
    },
    {
      "slug": "h2o-audio-stream-3-pro-plus-surge-bc-headphones",
      "page_product": "STREAM 3 PRO with PLAYLIST+ — Bone Conduction SURGE BC-S (Short Cord)",
      "identity": "match",
      "identity_note": "Opens on In-Ear SURGE S+ (Short Cord). The requested SURGE BC bundle has two cord lengths. I selected BC-S (Short Cord) for the cart. BC-N (Long/Normal Cord) was also available at $129.00.",
      "price": 129.00,
      "list_price": null,
      "cart_total": 129.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "📦 Free Shipping Available (orders $149+)",
        "🚚 Delivery from 12/21/2026 to 12/24/2026"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Early Holiday Sale",
        "headline": "Save 20% Sitewide with Code HOLIDAY20SALE",
        "start": null,
        "end": null,
        "url": "https://h2oaudio.com/pages/early-holiday-sale",
        "announced": false,
        "evidence": "Banner “⚡ Save 20% Sitewide with Code HOLIDAY20SALE” links to “/pages/early-holiday-sale”. The event name comes from that link. Page “Order today within 4 h 26 m to get 20% off - use code: HOLIDAY20SALE”."
      },
      "evidence": "Page “United States (USD $)”, “Headphones: In-Ear SURGE S+ (Short Cord)”, then “Bone Conduction SURGE BC-S (Short Cord)”, “Add to cart” $129.00, “Delivery from 12/21/2026 to 12/24/2026”. Product .js “STREAM 3 PRO with PLAYLIST+”, both SURGE BC options “price”:12900, “compare_at_price”:null, “available”:true. Cart “Bone Conduction SURGE BC-S (Short Cord)” quantity 1, USD 12900 cents, discount 0, then 0 items. The 20% banner requires a code.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "price"
        ]
      },
      "why": "The script’s $99.99 and unavailable status match the “No Headphones” variant in .js. Both SURGE BC options are available for $129.00, and the cart accepted one BC-S bundle at that price.",
      "read_at": "2026-12-20T23:33:28Z"
    },
    {
      "slug": "hcalory-tb2s-plus",
      "page_product": "TB2S+ Diesel Heater Toolbox 2s Plus, 6L Wireless Remote Upgraded — Wireless Temperature Sensing / US Plug",
      "identity": "match",
      "identity_note": "Opens on Wireless Temperature Sensing / US Plug, variant 42132016693291. The description specifies a wireless remote with a built-in thermostat.",
      "price": 199.99,
      "list_price": 331.99,
      "cart_total": 190.00,
      "auto_discounts": [
        {
          "label": "2026 Christmas Sale 5%OFF",
          "amount": 9.99,
          "applies_in_cart": true,
          "first_order": false
        }
      ],
      "availability": "in_stock",
      "ship_words": [
        "In 24 hours during the business days for all orders. Note: Business days are defined as Monday through Friday, except holidays.",
        "Enjoy free standard shipping on all orders to the United States, United Kingdom, Australia, and Europe.",
        "3-7 Business Days for All Orders from the United States, United Kingdom, Australia, and Europe.",
        "A few orders will take 15-30 business days due to restocking.",
        "You will need to fill in the shipping address at checkout to know if the product is in stock to ship to that area."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "SAVE UP TO 35%",
        "start": null,
        "end": null,
        "url": "https://hcalory.com/pages/christmas-sale",
        "announced": false,
        "evidence": "🎄 Christmas Sale: SAVE UP TO 35%→"
      },
      "evidence": "Page “United States ( USD )”, “TB2S+ Diesel Heater Toolbox 2s Plus, 6L Wireless Remote Upgraded”, “TYPE: US PLUG”, “$331.99 $199.99”, “Add To Cart”. Shipping & Delivery “3-7 Business Days for All Orders from the United States, United Kingdom, Australia, and Europe.” Product .js “Wireless Temperature Sensing / US Plug”, “price”:19999, “compare_at_price”:33199, “available”:true. Cart one “Wireless Temperature Sensing / US Plug”, “2026 Christmas Sale 5%OFF” 999 cents off, USD 19000 cents total, then 0 items.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The selected “US Plug” variant is available in .js, shows Add To Cart and was accepted for $190.00 after discount. The separate “US” option is unavailable in .js, which explains the script’s result.",
      "read_at": "2026-12-20T23:34:09Z"
    }
  ]
}
```
