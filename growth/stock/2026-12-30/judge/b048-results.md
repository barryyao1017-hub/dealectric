```json
{
 "items": [
  {
   "slug": "enabot-ebo-air",
   "page_product": "EBO Air FamilyBot",
   "identity": "match",
   "identity_note": "Single variant (Default Title).",
   "price": 119.0,
   "list_price": 199.0,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "*Only available for delivery within U.S.",
    "Global Shipping",
    "Fast Shipping Worldwide"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page buy box: \"$119.00\", \"$199.00\" crossed out, main button \"Out of stocks\"; .js: price 11900, compare_at_price 19900, available false. Not carted (sold out).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The buy box shows \"Out of stocks\" where the buy button goes and .js says available false, so it is sold out as the script said. Haiku met the store's bot check and could not read the page; it loaded normally in my browser tab.",
   "read_at": "2026-12-31T06:03:19Z"
  },
  {
   "slug": "enabot-ebo-air-2s",
   "page_product": "EBO Air 2S FamilyBot, US Plug",
   "identity": "match",
   "identity_note": "One variant only, US Plug.",
   "price": 299.0,
   "list_price": null,
   "cart_total": 299.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Global Shipping",
    "Fast Shipping",
    "Fast Shipping Worldwide"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page buy box: \"$299.00\", US Plug, live \"Buy Now\"; .js: US Plug 29900, compare_at_price 29900 (same as the price, so no list price), available true; cart: one unit accepted, total $299.00, no discount, then removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The visible Buy Now and Add to Cart buttons are live, .js says available true and the cart took one unit at $299.00; the \"Out of stock\" buttons in the page source are hidden. Haiku was stopped by a bot check and HTTP 429, so it had no answer.",
   "read_at": "2026-12-31T06:06:26Z"
  },
  {
   "slug": "enabot-ebo-se-2",
   "page_product": "EBO SE 2 FamilyBot, Starlight Eyes / US Plug",
   "identity": "match",
   "identity_note": "Eye style is a choice (Starlight Eyes or Sunshine Eyes, both US Plug, both $159.99 and available); the list names none, so Starlight Eyes, the first variant, was carted.",
   "price": 159.99,
   "list_price": 179.99,
   "cart_total": 159.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Global Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page buy box: \"11% OFF\", \"$159.99\", \"$179.99\" crossed out, live \"Buy Now\"; .js: both variants 15999, compare_at_price 17999, available true; cart: one Starlight Eyes / US Plug accepted, total $159.99, no discount, then removed.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The buy box shows a live Buy Now at $159.99, .js says both variants are available and the cart took one unit, so Haiku's \"now\" is right. The script was put off by an \"Out of stock\" label in the comparison table, which is not the buy box, and left the status unknown.",
   "read_at": "2026-12-31T06:07:15Z"
  },
  {
   "slug": "enabot-rola-petpal",
   "page_product": "ROLA PetPal Robot Pet Companion, With Treat Dispenser / US Plug",
   "identity": "match",
   "identity_note": "The page also sells With Treat Dispenser+Interactive Toys ($229.00, .js available false) and ROLA PetPal+Water Fountain ($229.00, available); read and carted With Treat Dispenser / US Plug.",
   "price": 179.0,
   "list_price": 199.0,
   "cart_total": 179.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "*Unavailable in the UK",
    "Global Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page buy box: \"10% OFF\", \"$179.00\", \"$199.00\" crossed out, live \"Buy Now\"; .js: With Treat Dispenser / US Plug 17900, compare_at_price 19900, available true; cart: one unit accepted, total $179.00, no discount, then removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Buy Now is live at $179.00, .js says With Treat Dispenser / US Plug is available and the cart took one unit; the \"Out of stock\" text further down sits in an invisible bar. Haiku met a bot check and could not read the page.",
   "read_at": "2026-12-31T06:08:07Z"
  },
  {
   "slug": "ensight-usb-cd-player-for-2020-2021-toyota-corolla-vehicle",
   "page_product": "USB CD Player for 2020-2021 Toyota Corolla",
   "identity": "match",
   "identity_note": "Single variant (Default Title). Professional installation (+$299.00) is an optional add-on, not included.",
   "price": 150.0,
   "list_price": null,
   "cart_total": 150.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Worldwide shipping",
    "Reliable shipping worldwide. We only use premium carriers."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page buy box: \"Price: $150\", \"Add to cart\"; .js: price 15000, compare_at_price null, available true; cart: one unit accepted, total $150.00, no discount, then removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows $150 with Add to cart, .js says available true and the cart took one unit; the only stock wording is a general FAQ about out-of-stock orders, not a notice on this item. Haiku's browser did not load the page and its curl got HTTP 429.",
   "read_at": "2026-12-31T06:05:56Z"
  }
 ]
}
```
