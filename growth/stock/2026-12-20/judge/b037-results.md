```json
{
  "items": [
    {
      "slug": "qidi-max4",
      "page_product": "QIDI Max4 3D Printer — Max4 / Standard / Polar Cooler*1",
      "identity": "match",
      "identity_note": "The URL opens on the standard Max4 with one Polar Cooler as a gift.",
      "price": 1049.00,
      "list_price": 1149.00,
      "cart_total": 1049.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "In stock, ready to ship",
        "Order will be shipped out from the US warehouse within 1-3 business days once it is processed.",
        "The Polar Cooler will be shipped separately within 1 month."
      ],
      "ships_text": "within 1 month",
      "ships_date": "2027-01-20",
      "waiting_item": "the Polar Cooler",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “QIDI Max4 3D Printer” shows “$1,149.00 USD” and “$1,049.00 USD”, “Gift” and “Polar Cooler*1”. Shopify .js “Max4 / Standard / Polar Cooler*1” has “available”:true. Page “The Polar Cooler will be shipped separately within 1 month.” Cart “Max4 / Standard / Polar Cooler*1” × 1, USD “total_price”:104900, “total_discount”:0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "ships"
        ]
      },
      "why": "The page allows 1–3 business days after processing for the printer and “within 1 month” for the included Polar Cooler, estimated as 30 days from Dec 21. The script quoted the cooler’s wait but left the shipping field empty.",
      "read_at": "2026-12-21T00:27:23Z"
    },
    {
      "slug": "qidi-q2-combo",
      "page_product": "QIDI Q2 3D Printer — Q2 Combo / Standard / In Stock",
      "identity": "match",
      "identity_note": "Opens on Q2 / Standard / In Stock. Selected Q2 Combo / Standard / In Stock without the Polar Cooler bundle.",
      "price": 599.00,
      "list_price": 649.00,
      "cart_total": 599.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Order(In Stock) will be shipped out from the US warehouse within 3 business days once it is processed.",
        "Please note that shipping may take longer than usual during the peak season."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "US page “QIDI Q2 3D Printer” shows “$649.00” and “$599.00” after selecting “Q2 Combo”. Shopify .js “Q2 Combo / Standard / In Stock” has “available”:true. Page “within 3 business days once it is processed.” Cart “Q2 Combo / Standard / In Stock” × 1, USD “total_price”:59900, “total_discount”:0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The selected standard Combo is “In Stock” and the cart accepted one at $599.00. The script read both status labels together, though Shopify .js marks the Combo’s separate “Pre-Sale” option unavailable.",
      "read_at": "2026-12-21T00:28:03Z"
    },
    {
      "slug": "qnap-ts-664-8g",
      "page_product": "TS-664-8G-US",
      "identity": "match",
      "identity_note": "Opens on one TS-664-8G-US NAS with None selected for both drives and installation.",
      "price": 799.00,
      "list_price": null,
      "cart_total": 799.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Savings",
        "headline": "15% off select models",
        "start": null,
        "end": null,
        "url": "https://store.qnap.com/best-deal.html",
        "announced": false,
        "evidence": "Holiday Savings: Apply code HOLIDAY26 and enjoy 15% off select models."
      },
      "evidence": "Page “Deliver to” “United States” in “USD”. Selected buy box “TS-664-8G-US” / “In stock” / “$799.00” / “ADD TO CART”. Cart “1 x TS-664-8G-US” at “$799.00”, cart data “grand_total” 799.0000 and “discount_amount” 0.0000.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The US page rendered “In stock” for the TS-664-8G-US and the cart accepted one at $799.00. Haiku stopped at a null document body, which I also saw while the page was loading.",
      "read_at": "2026-12-21T00:29:38Z"
    },
    {
      "slug": "qnap-tvs-h674-i5-32g",
      "page_product": "TVS-h674-i5-32G-US",
      "identity": "match",
      "identity_note": "Opens on the US model with the standard three-year warranty. The five-year warranty extension is unchecked.",
      "price": 2349.00,
      "list_price": null,
      "cart_total": 2349.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Holiday Savings",
        "headline": "15% off select models",
        "start": null,
        "end": null,
        "url": "https://store.qnap.com/best-deal.html",
        "announced": false,
        "evidence": "Holiday Savings: Apply code HOLIDAY26 and enjoy 15% off select models."
      },
      "evidence": "Page “Deliver to” “United States” in “USD”. Buy box “TVS-h674-i5-32G-US” / “Standard 3-Year Warranty” / “$2,349.00” / “Availability: In stock”. Cart “TVS-h674-i5-32G-US” × 1 at “$2,349.00”, cart data “grand_total” 2349.0000 and “discount_amount” 0.0000.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "The rendered US page says “Availability: In stock” beside the exact SKU, and the cart accepted one for $2,349.00. Haiku reported a null document body and missed the rendered stock line.",
      "read_at": "2026-12-21T00:30:54Z"
    },
    {
      "slug": "redodo-12v-200ah-plus-lifepo4",
      "page_product": "Redodo 12V 200Ah Plus LiFePO4 Deep Cycle Lithium Battery | 2560W Load Power | For Solar Home, RV, Marine — 1 Pack",
      "identity": "match",
      "identity_note": "Opens on 12V 200Ah Plus - 2560Wh&2560W, 1 Pack, without a charger.",
      "price": 449.99,
      "list_price": 769.99,
      "cart_total": 449.99,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [
        "Free Shipping, expected to be delivered onDec 23 - Dec 27",
        "Free & Fast Delivery in 2-5 Days",
        "2-5 working days fast and free delivery",
        "In order to let you start your quality life faster, our team is able to deliver your order from our US local warehouse to your front door within 2-5 business days."
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": {
        "name": "Christmas Sale",
        "headline": "Up to 54%",
        "start": null,
        "end": null,
        "url": "https://www.redodopower.com/pages/redodo-brand-sale-2026",
        "announced": false,
        "evidence": "🎄Christmas Deals Are Here — Power More, Save More! Shop Now\n🎄Christmas Sale\nUp to 54%"
      },
      "evidence": "US page “Redodo 12V 200Ah Plus” / “Quantity: 1 Pack” / “$449.99” / “$769.99” / “Only 15 item(s) left in stock!” / “Free Shipping, expected to be delivered onDec 23 - Dec 27”. Shopify .js “1 Pack” has “price”:44999, “compare_at_price”:76999, “available”:true. Cart “1 Pack” × 1, USD “total_price”:44999, “total_discount”:0. The 7% offer says “Subscribe to Get Limited-time 7% Off for Your First Order”.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "The selected “1 Pack” costs $449.99 on the page, in Shopify .js and in the cart. Shopify .js assigns the script’s $890.98 to “2 Pack ($445 Each)”.",
      "read_at": "2026-12-21T00:31:31Z"
    }
  ]
}
```
