```json
{
 "items": [
  {
   "slug": "powerex-precharged-d-10-000-mah-2-pack-mhrdp2",
   "page_product": "Powerex Precharged D 10,000mAh (2-pack)",
   "identity": "match",
   "identity_note": "single product, no variant picker; cart SKU MHRDP2",
   "price": 46.95,
   "list_price": null,
   "cart_total": 46.95,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: 'Powerex Precharged D 10,000mAh (2-pack)' '$46.95', main Add to Cart button visible and enabled, 'Current Stock:' blank, no dispatch wording; cart: 1 item, SKU MHRDP2, Subtotal $46.95, discountAmount 0, estimated tax $3.76, Grand total $50.71 (cart_total is the subtotal before tax and shipping). Cart emptied.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "In stock: the main Add to Cart button is enabled and the cart took one unit at $46.95. The 'Out of stock' labels the script saw are all under Related Products (MH-C808M charger, Pro AA 4-pack, LED lantern, padded bag), and the blank 'Current Stock:' line is not a sold-out notice.",
   "read_at": "2026-12-31T06:50:00Z"
  },
  {
   "slug": "prusa-core-one-l-plus",
   "page_product": "Prusa CORE One L+",
   "identity": "match",
   "identity_note": "opens on the base printer: no INDX Toolchanger, no extra sheet, no advanced filtration, Power Cable (US)",
   "price": 1999.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "High Demand - Leadtime 6–7 weeks",
    "Note that other items in the order may affect the total leadtime."
   ],
   "ships_text": "6–7 weeks",
   "ships_date": "2027-02-17",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale 2026",
    "headline": "Check Out Gift Ideas and Holiday Sale 2026!",
    "start": null,
    "end": null,
    "url": "https://www.prusa3d.com/category/holiday-sale-2026/",
    "announced": false,
    "evidence": "top banner: 'Check Out Gift Ideas and Holiday Sale 2026!'"
   },
   "evidence": "price: $1,999.00 is the US price in the page's own data (JSON-LD Offer price and gePricing.roundedPrice, both USD); it was not seen rendered. The buy box holds $1,850.93, but that element is styled visibility:hidden (data-ge-price, the base amount Global-e replaces for US shoppers) and it stayed hidden in this browser, so $1,850.93 is not a price a shopper sees. cart_total null: the cart's price elements were hidden the same way. page and cart line: 'High Demand - Leadtime 6–7 weeks', Add to cart enabled, cart took one unit. The store's Holiday Sale listing card instead says 'New orders are estimated to ship after 18.1.2027'; the product page and cart were followed. Gifts added to the cart at no charge ('Gifts up to $375'). Cart emptied.",
   "winner": "haiku",
   "wrong": {
    "haiku": [
     "price"
    ],
    "script": [
     "ships"
    ]
   },
   "why": "Ships: the product page and the cart line both say 'High Demand - Leadtime 6–7 weeks', which Haiku quoted; the longest figure from today is 2027-02-17. The script quoted the same line but turned it into 'mid-February' / 2027-02-15, wording the store does not use. Not a disputed field, but Haiku's $1,850.93 is the hidden base amount; the page's US price data says $1,999.00 (our record also has $1,850.93).",
   "read_at": "2026-12-31T06:59:00Z"
  },
  {
   "slug": "prusa-core-one-plus-gen-2-assembled",
   "page_product": "Prusa CORE One+ (Gen 2), Assembled",
   "identity": "match",
   "identity_note": "opens on Assembled, with Kit as the other choice; no add-ons, Power Cable (US)",
   "price": 1299.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "High Demand - Estimated leadtime 3–4 weeks.",
    "Note that other items in the order may affect the total leadtime."
   ],
   "ships_text": "3–4 weeks",
   "ships_date": "2027-01-27",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale 2026",
    "headline": "Check Out Gift Ideas and Holiday Sale 2026!",
    "start": null,
    "end": null,
    "url": "https://www.prusa3d.com/category/holiday-sale-2026/",
    "announced": false,
    "evidence": "top banner: 'Check Out Gift Ideas and Holiday Sale 2026!'"
   },
   "evidence": "price: $1,299.00 is the US price in the page's own data (JSON-LD Offer price and gePricing.roundedPrice, both USD); it was not seen rendered. The buy box holds $1,202.78, but that element is styled visibility:hidden (data-ge-price, the base amount Global-e replaces for US shoppers) and it stayed hidden in this browser, so $1,202.78 is not a price a shopper sees. cart_total null: the cart's price elements were hidden the same way. page and cart line: 'High Demand - Estimated leadtime 3–4 weeks.', Add to cart enabled, cart took one unit of 'Prusa CORE One+ (Gen 2)'. Gifts added to the cart at no charge ('Gifts up to $310'). Cart emptied.",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": [
     "ships"
    ]
   },
   "why": "Status: orderable now and ships later, so the script is right; Haiku's page did not load, and it loaded normally for me. Ships: page and cart say 'High Demand - Estimated leadtime 3–4 weeks.', so the longest figure is 2027-01-27; Haiku had nothing, and the script quoted the right line but gave 'late January' / 2027-01-25 (close, two days off). Our record's $1,202.78 is the hidden base amount; the page's US price data says $1,299.00.",
   "read_at": "2026-12-31T06:56:00Z"
  },
  {
   "slug": "prusa-smooth-pei-print-sheet",
   "page_product": "Smooth PEI Print Sheet (CORE One/+, MK4, MK3/S/+, MK2.5/S)",
   "identity": "match",
   "identity_note": "single product, no variant picker",
   "price": 37.99,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "In stock",
    "Preparation time: 4-7 business days."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale 2026",
    "headline": "Check Out Gift Ideas and Holiday Sale 2026!",
    "start": null,
    "end": null,
    "url": "https://www.prusa3d.com/category/holiday-sale-2026/",
    "announced": false,
    "evidence": "top banner: 'Check Out Gift Ideas and Holiday Sale 2026!'"
   },
   "evidence": "price: $37.99 is the US price in the page's own data (JSON-LD Offer price and gePricing.roundedPrice, both USD); it was not seen rendered. The buy box holds $34.99, but that element is styled visibility:hidden (data-ge-price, the base amount Global-e replaces for US shoppers) and it stayed hidden in this browser, so $34.99 is not a price a shopper sees. cart_total null: the cart's price elements were hidden the same way. page: 'In stock', 'Preparation time: 4-7 business days.', Add to cart enabled; cart line: 'Smooth PEI Print Sheet', 'In stock'. Cart emptied.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock: the buy box says 'In stock' with an enabled Add to cart, and the cart line also says 'In stock'. 'Preparation time: 4-7 business days.' is normal handling. Haiku's page loaded only partly, so it missed the buy box.",
   "read_at": "2026-12-31T06:57:00Z"
  },
  {
   "slug": "qidi-makebuddy-smart5-combo",
   "page_product": "MakeBuddy Smart5, Smart5 Combo / Standard",
   "identity": "match",
   "identity_note": "the URL opens on the named variant 68791940677952, Smart5 Combo / Standard",
   "price": 529.0,
   "list_price": 549.0,
   "cart_total": 529.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "In stock, ready to ship",
    "Order will be shipped out from the US warehouse within 3 business days once it is processed.",
    "The Smart5 3D Printer, QIDI Box, Accessories , and Filaments in the bundle will be shipped separately."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year Sale",
    "headline": "Exclusive New Year Offers",
    "start": null,
    "end": null,
    "url": "https://us.qidi3d.com/pages/new-year-sale",
    "announced": false,
    "evidence": "site menu link: 'New Year Sale'; sale page: 'Exclusive New Year Offers'"
   },
   "evidence": "page: 'Regular price $549.00 USD', 'Sale price $529.00 USD', 'In stock, ready to ship', Add to cart enabled; .js: variant 68791940677952 price 52900, compare_at_price 54900, available true; cart.js: total 52900 USD, total_discount 0. Cart cleared.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock: the page says 'In stock, ready to ship', .js has the variant available, and the cart took one at $529.00. Haiku was rate-limited (HTTP 429) and got a blank page; the store answered normally for me.",
   "read_at": "2026-12-31T06:56:00Z"
  }
 ]
}
```
