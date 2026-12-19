```json
{
  "items": [
    {
      "slug": "gpx-bc112b",
      "page_product": "GPX CD, AM/FM, Line In Boombox - Black (BC112B): Portable Media Player with Built-In Speaker",
      "identity": "blocked",
      "identity_note": "The initial page identified the black BC112B. Fulfillment never finished loading, and the page failed on reload as well.",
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
      "evidence": "Target page: “Ship to 20147”, “Dulles”, “GPX CD, AM/FM, Line In Boombox - Black (BC112B)”. The shipping button said “shipping - loading...” and “Add to cart” was disabled. Then “Something went wrong” and “We’re sorry, but something went wrong. Please try again.” Reload title: “Product not found”.",
      "winner": "unread",
      "wrong": {
        "haiku": [],
        "script": []
      },
      "why": "Target failed before the price or stock resolved, so I could not cart the item or confirm the script’s sold-out message. The disabled button during loading does not establish stock.",
      "read_at": "2026-12-19T12:53:34Z"
    },
    {
      "slug": "growatt-spf-5000us-spf-5000-es",
      "page_product": "Growatt 5kW Stackable Off-Grid Inverter | SPF 5000US | UL 1741",
      "identity": "match",
      "identity_note": "The page opens on SPF 5000US, SKU 1519094, without a variant picker.",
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
      "evidence": "Page: “Growatt 5kW Stackable Off-Grid Inverter | SPF 5000US | UL 1741”, “$899.00”, “$750.00”, “Add to Cart”. Cart: “United States”, “Your Cart (1 item)”, “$750.00 $712.50”, “Subtotal: $712.50” with no discount label, “Tax: $58.78”, “Grand total: $771.28”. After removal: “Your cart is empty”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The SPF 5000US buy box offered Add to Cart and the cart accepted one at $712.50 before tax. The script’s “Out Of Stock” appears under Related Products for the SPF 3000TL LVM-24P, SKU 1519008.",
      "read_at": "2026-12-19T12:54:24Z"
    },
    {
      "slug": "h2o-audio-stream-3-pro-plus-surge-bc-headphones",
      "page_product": "STREAM 3 PRO with PLAYLIST+ - Bone Conduction SURGE BC-N (Long/Normal Cord)",
      "identity": "match",
      "identity_note": "The page opened on In-Ear SURGE S+ (Short Cord). The request did not specify cord length. I selected and carted SURGE BC-N (Long/Normal Cord). SURGE BC-S (Short Cord) had the same price and availability.",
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
        "evidence": "“⚡ Save 20% Sitewide with Code HOLIDAY20SALE” links to “/pages/early-holiday-sale”. The product page says “Order today within 39 h 4 m to get 20% off - use code: HOLIDAY20SALE”."
      },
      "evidence": "Page: “United States (USD $)”, “Bone Conduction SURGE BC-N (Long/Normal Cord)”, “$ 129.00”, “Add to cart”, “Delivery from 12/21/2026 to 12/24/2026”. Product .js: “STREAM 3 PRO with PLAYLIST+”, BC-N 44600435507417 and BC-S 44600435474649 both price 12900, compare_at_price null, available true. Cart: “STREAM 3 PRO with PLAYLIST+ - Bone Conduction SURGE BC-N (Long/Normal Cord)”, quantity 1, total_price 12900 USD, total_discount 0, discount_codes []. Removal returned item_count 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "price"
        ]
      },
      "why": "Both SURGE BC options were available at $129.00 in the product .js, and the cart accepted one BC-N at $129.00. The script’s $99.99 and sold-out status match the “No Headphones” variant.",
      "read_at": "2026-12-19T12:55:11Z"
    },
    {
      "slug": "hauppauge-hd-pvr-pro-60",
      "page_product": "HD PVR Pro 60 – USB bus powered 60 fps HD video recorder, with 4K in/out, and standalone recording",
      "identity": "match",
      "identity_note": "The manufacturer page identifies Model 1684. Its Buy Now links lead to the same model at https://hauppauge.store/product/1684/ with no variant picker.",
      "price": 129.90,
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
      "evidence": "Manufacturer page: “HD PVR Pro 60”, “Model 1684”, “Buy Now”. US webstore: “United States”, “model 01684”, “$129.90”. HAUPPAUGE WEBSTORE FOR NORTH AMERICA buy box: “$129.90”, “Out of stock”, “SKU: 1684”. Cart skipped.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The linked webstore explicitly says “Out of stock” beside SKU 1684. The script relied on the absence of a shipping notice on the information page and missed the stock message in the buy box.",
      "read_at": "2026-12-19T12:56:01Z"
    },
    {
      "slug": "hcalory-tb2s-plus",
      "page_product": "TB2S+ Diesel Heater Toolbox 2s Plus, 6L Wireless Remote Upgraded - Wireless Temperature Sensing / US Plug",
      "identity": "match",
      "identity_note": "The United States page opened on Wireless Temperature Sensing / US Plug, variant 42132016693291. The picker also has a separate option labeled US.",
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
        "evidence": "“🎄 Christmas Sale: SAVE UP TO 35%→” and “Christmas Sale\nEXTRA 5% OFF”"
      },
      "evidence": "Page: “United States”, “USD”, “TB2S+ Diesel Heater Toolbox 2s Plus, 6L Wireless Remote Upgraded”, “TYPE: US PLUG”, “$331.99 $199.99SAVE $132.00”, “Add To Cart”. Shipping & Delivery: “In 24 hours during the business days for all orders.” Product .js: “Wireless Temperature Sensing / US Plug” 42132016693291, price 19999, compare_at_price 33199, available true. Cart: “Wireless Temperature Sensing / US Plug”, quantity 1, “2026 Christmas Sale 5%OFF”, total_discount 999, total_price 19000 USD, discount_codes []. Removal returned item_count 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The selected US Plug was available in the product .js and the cart accepted one. The separate “US” variant 43043859005483 was unavailable, which could explain the script’s result.",
      "read_at": "2026-12-19T12:56:42Z"
    }
  ]
}
```
