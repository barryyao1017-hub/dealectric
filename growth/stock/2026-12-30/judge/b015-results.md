```json
{
 "items": [
  {
   "slug": "asus-rt-ax57-go",
   "page_product": "ASUS RT-AX57 Go (part 90IG08N0-MA1C0V)",
   "identity": "match",
   "identity_note": "No variant picker; the page sells this one item.",
   "price": 104.99,
   "list_price": null,
   "cart_total": 104.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Most orders ship out within 24 hours"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page buy box: \"Add to Cart $104.99\" (button enabled), \"Delivery Most orders ship out within 24 hours\". Cart: \"RT-AX57 Go 1 $104.99 ... Total $104.99\", no discount; removed, cart at 0. Footer: \"United States / English\".",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock: the buy box shows an enabled Add to Cart at $104.99 with \"Most orders ship out within 24 hours\", and the cart took one unit. The price loads late (my first 12-second read also lacked it), which probably explains why Haiku found no price or usable button.",
   "read_at": "2026-12-31T05:22:15Z"
  },
  {
   "slug": "asus-rt-be55",
   "page_product": "ASUS RT-BE55 (part 90IG0A80-MA1C0V)",
   "identity": "match",
   "identity_note": "No variant picker; the page sells this one item.",
   "price": 129.99,
   "list_price": null,
   "cart_total": 129.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Most orders ship out within 24 hours"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page buy box: \"Add to Cart $129.99\" (button enabled), \"Delivery Most orders ship out within 24 hours\". Cart: \"RT-BE55 1 $129.99 ... Total $129.99\", no discount; removed, cart at 0. Footer: \"United States / English\".",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock: the buy box shows an enabled Add to Cart at $129.99 with \"Most orders ship out within 24 hours\", and the cart took one unit. Haiku reported a blank or incomplete page; it rendered for me, with the price arriving late.",
   "read_at": "2026-12-31T05:22:53Z"
  },
  {
   "slug": "attack-shark-x98",
   "page_product": "ATTACK SHARK X98 Full-size Wireless Mechanical Keyboard, Black",
   "identity": "match",
   "identity_note": "Opens on Black (variant 50059330650410, the one in the url); White and Gradient Black are also available at the same price.",
   "price": 61.19,
   "list_price": 67.99,
   "cart_total": 61.19,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "In Stock",
    "For countries with local stock, delivery usually takes 3-5 days. Holiday seasons may affect shipping times."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"In Stock SALE PRICE $61.19 MSRP $67.99 SAVE 10%\", \"ADD TO CART\" enabled, \"United States (USD $)\". .js: Black price 6119, compare_at 6799, available true. Cart: 1 x Black, total 6119 USD, no discount; cleared, item_count 0.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock: the page shows a visible \"In Stock\" beside an enabled ADD TO CART, .js says Black is available, and the cart took one unit at $61.19. Haiku got HTTP 429 from curl and did not read the store; the page loaded normally in the browser.",
   "read_at": "2026-12-31T05:21:13Z"
  },
  {
   "slug": "aula-win68-he-series-standard-and-max",
   "page_product": "AULA WIN68 HE Series, HE / Black (OEM) / Greywood Magnetic Switch",
   "identity": "match",
   "identity_note": "Opens on HE / Black (OEM) / Greywood Magnetic Switch (variant 41503576883296, the one in the url). The page also lists three HE Max variants ($53.99 to $62.99), all available false in .js, so only the standard HE can be ordered today.",
   "price": 44.99,
   "list_price": 49.99,
   "cart_total": 44.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Estimated Delivery:Jan 19 - Jan 23",
    "For in-stock products, your order is expected to be shipped within 3 working days."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: \"Sale price $44.99 Regular price $49.99\", \"Add to cart\" enabled, \"Estimated Delivery:Jan 19 - Jan 23\"; page FAQ: \"For in-stock products, your order is expected to be shipped within 3 working days.\" .js: HE variant price 4499, compare_at 4999, available true; HE Max variants available false. Cart: 1 unit, total 4499 USD, no discount; cleared, item_count 0.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock for the url's variant (standard HE): Add to cart is enabled, .js says available, and the cart took one unit at $44.99. No pre-order or ship-later notice; Jan 19 - Jan 23 is a delivery estimate. Haiku got a blank page and HTTP 429, so it did not read the store.",
   "read_at": "2026-12-31T05:21:13Z"
  },
  {
   "slug": "aura-displays-dual-boost-14-inch-full-hd",
   "page_product": "Dual Boost 14\" (Full HD), Midnight Black",
   "identity": "match",
   "identity_note": "Midnight Black is the only variant and is selected.",
   "price": 289.0,
   "list_price": 389.0,
   "cart_total": 279.0,
   "auto_discounts": [
    {
     "label": "AURA-10",
     "amount": 10.0,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Order now — delivered in 5 to 8 days",
    "Arrives Mon, Jan 4 – Thu, Jan 7"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year's Eve",
    "headline": "Save up to $200 before the year is out.",
    "start": null,
    "end": "2026-12-31",
    "url": "https://us.aura-displays.com/collections/aura-limited-sale",
    "announced": false,
    "evidence": "Page: \"New Year's Eve Save up to $200 before the year is out. Shop The Sale\"; top bar \"Sale ends in\", its timer set to \"2026/12/31 11:59 PM\"."
   },
   "evidence": "Page: \"Sale price $289.00 Regular price $389.00 -$100\", \"Add To Cart\" enabled, \"Order now — delivered in 5 to 8 days\", \"Country/region United States (USD $)\". .js: Midnight Black price 28900, compare_at 38900, available true. Cart: monitor 28900, automatic discount AURA-10 1000, total_price 27900 USD with no code typed; the store also added two free gifts at $0 (Tempered Glass Screen Protector, Hub USB 8-in-1 87W PD). Cleared, item_count 0.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock: the page shows an enabled Add To Cart with \"Order now — delivered in 5 to 8 days\", .js says available, and the cart took one unit. Haiku's .js and cart readings were right, but it saw only a \"□\" (the first character of the page text) and gave unknown. The script's status is right, though I found no visible \"In Stock\" wording, only a hidden \"Available in stock\".",
   "read_at": "2026-12-31T05:21:13Z"
  }
 ]
}
```
