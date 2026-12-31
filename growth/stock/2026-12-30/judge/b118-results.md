```json
{
 "items": [
  {
   "slug": "vantrue-nexus-5s-512gb-bundle",
   "page_product": "Bundle:N5S+512GB (Nexus 5S + Vantrue microSD Card 512GB)",
   "identity": "match",
   "identity_note": "Single-variant bundle page; it sells exactly this kit.",
   "price": 512.99,
   "list_price": 649.98,
   "cart_total": 512.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Christmas Holiday Notice: Shipping may be delayed due to holiday. We apologize for any inconvenience.",
    "Fast shipping & returns"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year End Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://www.vantrue.com/pages/vantrue-deals",
    "announced": false,
    "evidence": "Site menu link at the top of the page: \"Year End Sale Deals\" (no percentage or dates printed on this page)"
   },
   "evidence": "Page: \"Sale price $512.99 USD\", \"Regular price $649.98 USD\", visible enabled \"Add to cart\" button (the \"Sold Out - Notify me when it's available\" button is hidden). .js: variant 68001161118005 price 51299, compare_at_price 64998, available true. Cart: one \"Bundle:N5S+512GB\", total_price 51299 USD, total_discount 0; then removed. Shopify country US, currency USD.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The page shows an enabled \"Add to cart\", .js says available true, and the cart took one bundle at $512.99, so Haiku's \"now\" is right. The script stopped at the holiday notice: that line is really there, but it is a site-wide banner shown on every Vantrue page I read, with no ship date and no pre-order label, so it does not make this bundle ship later.",
   "read_at": "2026-12-31T07:27:10Z"
  },
  {
   "slug": "vantrue-ondash-n4",
   "page_product": "OnDash N4",
   "identity": "match",
   "identity_note": "Single-variant page; N4S and Nexus 4S are links to other products.",
   "price": 99.99,
   "list_price": 259.99,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Christmas Holiday Notice: Shipping may be delayed due to holiday. We apologize for any inconvenience.",
    "Ships Fast from Local Warehouses",
    "Fast shipping & returns"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year End Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://www.vantrue.com/pages/vantrue-deals",
    "announced": false,
    "evidence": "Site menu link at the top of the page: \"Year End Sale Deals\" (no percentage or dates printed on this page)"
   },
   "evidence": "Page: \"Sale price $99.99 USD\", \"Regular price $259.99 USD\", the visible button is \"Sold Out - Notify me when it's available\"; no Add to cart. .js: variant 44453310464309 price 9999, compare_at_price 25999, available false. Not carted (sold out). Shopify country US, currency USD.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page's buy button reads \"Sold Out - Notify me when it's available\" and .js has the only variant available false, so the script's \"sold\" is right. Haiku could not load the page (HTTP 429, the store's rate limit; my own direct request got 429 too), so its \"unknown\" is a failed read; the page renders in the browser.",
   "read_at": "2026-12-31T07:28:04Z"
  },
  {
   "slug": "vantrue-s1-pro-1ch",
   "page_product": "Sonnet 1 Pro, Recording Type: Front Only",
   "identity": "match",
   "identity_note": "The link opens with Front Only selected, which is this item; Front + Rear is the other choice.",
   "price": 79.99,
   "list_price": 119.99,
   "cart_total": 79.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Christmas Holiday Notice: Shipping may be delayed due to holiday. We apologize for any inconvenience.",
    "Fast shipping & returns"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year End Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://www.vantrue.com/pages/vantrue-deals",
    "announced": false,
    "evidence": "Site menu link at the top of the page: \"Year End Sale Deals\" (no percentage or dates printed on this page)"
   },
   "evidence": "Page: \"Sale price $79.99 USD\", \"Regular price $119.99 USD\", visible enabled \"Add to cart\" button (the \"Sold Out - Notify me when it's available\" button is hidden). .js: variant 50976638042421 \"Front Only\" price 7999, compare_at_price 11999, available true. Cart: one \"Sonnet 1 Pro - Front Only\", total_price 7999 USD, total_discount 0; then removed. Shopify country US, currency USD.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows an enabled \"Add to cart\", .js has the variant available true, and the cart took one unit at $79.99. The only delay wording is the site-wide holiday notice, with no date and no pre-order label, so it is in stock and the script's \"now\" is right. Haiku could not load the page (HTTP 429, the store's rate limit; my own direct request got 429 too), so its \"unknown\" is a failed read; the page renders in the browser.",
   "read_at": "2026-12-31T07:28:52Z"
  },
  {
   "slug": "vantrue-s1-pro-2ch",
   "page_product": "Sonnet 1 Pro, Recording Type: Front + Rear",
   "identity": "match",
   "identity_note": "The link opens with Front + Rear selected, which is this item; Front Only is the other choice.",
   "price": 135.99,
   "list_price": 199.99,
   "cart_total": 135.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Christmas Holiday Notice: Shipping may be delayed due to holiday. We apologize for any inconvenience.",
    "Fast shipping & returns"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year End Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://www.vantrue.com/pages/vantrue-deals",
    "announced": false,
    "evidence": "Site menu link at the top of the page: \"Year End Sale Deals\" (no percentage or dates printed on this page)"
   },
   "evidence": "Page: \"Sale price $135.99 USD\", \"Regular price $199.99 USD\", visible enabled \"Add to cart\" button (the \"Sold Out - Notify me when it's available\" button is hidden). .js: variant 50976638075189 \"Front + Rear\" price 13599, compare_at_price 19999, available true. Cart: one \"Sonnet 1 Pro - Front + Rear\", total_price 13599 USD, total_discount 0; then removed. Shopify country US, currency USD.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows an enabled \"Add to cart\", .js has the variant available true, and the cart took one unit at $135.99. The only delay wording is the site-wide holiday notice, with no date and no pre-order label, so it is in stock and the script's \"now\" is right. Haiku could not load the page (HTTP 429, the store's rate limit; my own direct request got 429 too), so its \"unknown\" is a failed read; the page renders in the browser.",
   "read_at": "2026-12-31T07:29:36Z"
  },
  {
   "slug": "vantrue-s1-pro-max-4k-2-5k",
   "page_product": "Sonnet 1 Pro Max, Recording Type: Front 4K + Rear 2.5K",
   "identity": "match",
   "identity_note": "The link opens with Front 4K + Rear 2.5K selected, which is this item; Front 4K + Rear 4K and Front Only 4K are the other choices.",
   "price": 199.99,
   "list_price": 299.99,
   "cart_total": 199.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Christmas Holiday Notice: Shipping may be delayed due to holiday. We apologize for any inconvenience.",
    "Fast shipping & returns"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Year End Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://www.vantrue.com/pages/vantrue-deals",
    "announced": false,
    "evidence": "Site menu link at the top of the page: \"Year End Sale Deals\" (no percentage or dates printed on this page)"
   },
   "evidence": "Page: \"Sale price $199.99 USD\", \"Regular price $299.99 USD\", visible enabled \"Add to cart\" button (the \"Sold Out - Notify me when it's available\" button is hidden). .js: variant 51188169244981 \"Front 4K + Rear 2.5K\" price 19999, compare_at_price 29999, available true. Cart: one \"Sonnet 1 Pro Max - Front 4K + Rear 2.5K\", total_price 19999 USD, total_discount 0; then removed. Shopify country US, currency USD.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows an enabled \"Add to cart\", .js has the variant available true, and the cart took one unit at $199.99. The only delay wording is the site-wide holiday notice, with no date and no pre-order label, so it is in stock and the script's \"now\" is right. Haiku could not load the page (HTTP 429, the store's rate limit; my own direct request got 429 too), so its \"unknown\" is a failed read; the page renders in the browser.",
   "read_at": "2026-12-31T07:30:22Z"
  }
 ]
}
```
