```json
{
 "items": [
  {
   "slug": "qidi-q2-bimetal-hot-end",
   "page_product": "Q2 Bimetal hot end, Q2/Q2C",
   "identity": "match",
   "identity_note": "One variant only, Q2/Q2C (51527727907136), selected on opening. The page text does not state the nozzle size in the buy box.",
   "price": 34.99,
   "list_price": null,
   "cart_total": 31.5,
   "auto_discounts": [
    {
     "label": "Hot End buy 1 get 10% OFF",
     "amount": 3.49,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Shipping rates vary by locations. See our Shipping policy for details."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.qidi3d.com/pages/new-year-sale",
    "announced": false,
    "evidence": "Header menu link \"🎆New Year Sale\" inside the closed \"Sale\" menu; no banner, percentage or dates on the product page. Sale page not opened."
   },
   "evidence": "Page: \"$34.99 USD\", \"Add to cart\" enabled, no ship-later notice. .js: variant 51527727907136 price 3499, compare_at 3499, available true. Cart: 1 unit 3499 -> 3150 USD, \"Hot End buy 1 get 10% OFF\" -349; removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "In stock now: the page shows an enabled Add to cart, .js says available true, and the cart took one unit at $31.50. Haiku was stopped by the store's rate limit (HTTP 429, which curl also gave me) and left the status unknown.",
   "read_at": "2026-12-31T06:51:58Z"
  },
  {
   "slug": "qidi-q2-combo-polar-cooler-bundle",
   "page_product": "QIDI Q2 3D Printer, Q2 Combo / Polar Cooler Bundle / In Stock",
   "identity": "match",
   "identity_note": "The URL opens on this variant (52712456913216: Q2 Combo / Polar Cooler Bundle / In Stock).",
   "price": 699.0,
   "list_price": 848.0,
   "cart_total": 699.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "Order(In Stock) will be shipped out from the US warehouse within 3 business days once it is processed.",
    "The Polar Cooler will be shipped separately within 1 month.",
    "Please note that shipping may take longer than usual during the peak season."
   ],
   "ships_text": "within 1 month",
   "ships_date": "2027-01-30",
   "waiting_item": "the Polar Cooler",
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.qidi3d.com/pages/new-year-sale",
    "announced": false,
    "evidence": "Header menu link \"🎆New Year Sale\" inside the closed \"Sale\" menu; no banner, percentage or dates on the product page. Sale page not opened."
   },
   "evidence": "Page: \"Regular price $848.00 USD\", \"Sale price $699.00 USD\", \"Add to cart\" enabled; the ship lines are in the buy box under \"Shipping Notice\". .js: price 69900, compare_at 84800, available true. Cart: 1 unit, total_price 69900 USD, no discount; removed. ships_date is today plus 1 month; the store prints no calendar date.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "ships"
    ]
   },
   "why": "The buy box's Shipping Notice says \"The Polar Cooler will be shipped separately within 1 month\", so the bundle's last part ships within 1 month (2027-01-30). The script quoted the same line but left the ship fields empty because it gives no calendar date; the store's own wait should have been recorded.",
   "read_at": "2026-12-31T06:53:38Z"
  },
  {
   "slug": "qidi-q2c",
   "page_product": "QIDI Q2C 3D Printer, Q2C / In Stock / Random filament*1",
   "identity": "match",
   "identity_note": "The page opens on the Q2C variant (51316071104832). The Q2C Combo is the other choice and is also unavailable.",
   "price": 349.0,
   "list_price": 399.0,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Q2C/Q2C Combo：Shipped within 3 business days."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.qidi3d.com/pages/new-year-sale",
    "announced": false,
    "evidence": "Header menu link \"🎆New Year Sale\" inside the closed \"Sale\" menu; no banner, percentage or dates on the product page. Sale page not opened."
   },
   "evidence": "Page: \"Regular price $399.00 USD\", \"Sale price $349.00 USD\", main button \"Sold Out\", disabled. .js: price 34900, compare_at 39900, available false. Not carted: sold out.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Sold out: the main button reads \"Sold Out\" and is disabled, and .js says available false. Haiku had the same .js answer, but the rate limit (HTTP 429) left its page blank, so it answered unknown.",
   "read_at": "2026-12-31T06:54:06Z"
  },
  {
   "slug": "qidi-q3d",
   "page_product": "QIDI Q3D 3D Printer, Q3D / Standard / Pre-Sale",
   "identity": "match",
   "identity_note": "The URL opens on this variant (68128258949440: Q3D / Standard / Pre-Sale). The full-payment variant (Q3D / Standard / Price) is unavailable.",
   "price": 529.0,
   "list_price": 599.0,
   "cart_total": 30.0,
   "auto_discounts": [],
   "availability": "preorder",
   "ship_words": [
    "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.",
    "Any applicable shipping fees will be confirmed during final payment."
   ],
   "ships_text": "approximately 3 months after order placement and full payment",
   "ships_date": "2027-03-30",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.qidi3d.com/pages/new-year-sale",
    "announced": false,
    "evidence": "Header menu link \"🎆New Year Sale\" inside the closed \"Sale\" menu; no banner, percentage or dates on the product page. Sale page not opened."
   },
   "evidence": "Page: the buy-box price reads \"$30.00 USD\", which is only the deposit (\"Your $30 deposit is fully refundable\"); the package table in the buy box gives Q3D: regular $599 (struck through), pay today $30, pay later $499, total $529. price here is that total. .js: variant 68128258949440 price 3000, compare_at null, available true. Cart: 1 unit, total_price 3000 USD, no discount; removed. Ship line: Pre-order Terms, section 4, rendered. ships_date is today plus 3 months; the store prints no calendar date.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "ships"
    ]
   },
   "why": "The page's pre-order terms say \"approximately 3 months after order placement and full payment\", which Haiku quoted, though it gave no date (today plus 3 months is 2027-03-30). \"Late March\" is nowhere on the page: the script worked it out from that wait and then dated it Mar 25, five days early. Both readers' $30 is the deposit; the printer's total is $529.",
   "read_at": "2026-12-31T06:55:01Z"
  },
  {
   "slug": "qidi-q3d-combo",
   "page_product": "QIDI Q3D 3D Printer, Q3D Combo / Standard / Pre-Sale",
   "identity": "match",
   "identity_note": "The URL opens on this variant (68128259080512: Q3D Combo / Standard / Pre-Sale). The full-payment variant (Q3D Combo / Standard / Price) is unavailable.",
   "price": 679.0,
   "list_price": 749.0,
   "cart_total": 30.0,
   "auto_discounts": [],
   "availability": "preorder",
   "ship_words": [
    "Estimated shipping is approximately 3 months after order placement and full payment. Delivery dates are not guaranteed.",
    "Any applicable shipping fees will be confirmed during final payment."
   ],
   "ships_text": "approximately 3 months after order placement and full payment",
   "ships_date": "2027-03-30",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.qidi3d.com/pages/new-year-sale",
    "announced": false,
    "evidence": "Header menu link \"🎆New Year Sale\" inside the closed \"Sale\" menu; no banner, percentage or dates on the product page. Sale page not opened."
   },
   "evidence": "Page: the buy-box price reads \"$30.00 USD\", which is only the deposit (\"Your $30 deposit is fully refundable\"); the package table in the buy box gives Q3D Combo: regular $749 (struck through), pay today $30, pay later $649, total $679. price here is that total. .js: variant 68128259080512 price 3000, compare_at null, available true. Cart: 1 unit, total_price 3000 USD, no discount; removed. Ship line: Pre-order Terms, section 4, rendered. ships_date is today plus 3 months; the store prints no calendar date.",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "ships"
    ],
    "script": [
     "ships"
    ]
   },
   "why": "The page's pre-order terms say \"approximately 3 months after order placement and full payment\", so 2027-03-30 by today's date. Haiku gave no ship time because the rendered page was blocked. The script quoted the right line but recorded \"late March\" / Mar 25, which the store does not print; it is close, but not the store's wait or today plus 3 months. Both readers' $30 is the deposit; the Combo's total is $679.",
   "read_at": "2026-12-31T06:56:00Z"
  }
 ]
}
```
