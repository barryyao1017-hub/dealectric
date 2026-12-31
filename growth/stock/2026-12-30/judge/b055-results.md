```json
{
 "items": [
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "gardepro-x50s-cellular-trail-camera",
   "page_product": "GardePro X50S Cellular Trail Camera - United States / SOLO SCOUT (1-Pack) / 3.5W Solar Panel SP350",
   "identity": "match",
   "identity_note": "The plain URL opens on the US 2-Pack + SP350 ($159.99); the US 1-Pack + SP350 (variant 51996413428001) is selectable and was read on its own variant URL.",
   "price": 79.99,
   "list_price": 178.99,
   "cart_total": 79.99,
   "availability": "in_stock",
   "ship_words": [
    "Shipping calculated at checkout.",
    "Free global shipping on orders over $50."
   ],
   "store_sale": {
    "name": "New Year Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://gardepro.com/pages/trail-cameras-on-sale",
    "announced": false,
    "evidence": "Menu link \"New Year Sale🔥\"; the top banner is for another camera: \"X66 3.0 Ultra New Year Deal: Only $99.99!\""
   },
   "evidence": "Page (1-pack variant URL): \"Sale price $79.99 USD\", \"Regular price $178.99 USD\", Add to cart enabled. .js: \"United States / SOLO SCOUT (1-Pack) / 3.5W Solar Panel SP350\" 7999, compare_at 17899, available true. Cart: one unit of that variant, total 7999 USD cents, no discount; removed.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status",
     "price"
    ]
   },
   "why": "The US 1-pack with the SP350 panel is available at $79.99 on the page, in .js and in the cart. The script's $98.99 and unavailable match the Canada 1-pack + SP350 variant (.js 9899, available false), so it appears to have read the Canada version.",
   "read_at": "2026-12-31T06:28:41Z"
  },
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "geyoto-n1000-jumper-cable",
   "page_product": "N1000 Portable Power Station with Jumper Cable - N1000 with Jumper Cable (1024Wh)",
   "identity": "match",
   "identity_note": "The URL opens on the named variant, N1000 with Jumper Cable (1024Wh).",
   "price": 459.99,
   "list_price": 899.0,
   "cart_total": 459.99,
   "availability": "in_stock",
   "ship_words": [
    "Due to high demand, orders placed after Dec.1 will ship as follows: N1000 with Jumper Cable (1024Wh) Ships within 1 week of ordering.",
    "Fast Shipping",
    "Free Shipping",
    "Fast delivery from U.S. warehouses"
   ],
   "store_sale": {
    "name": "New Year Power Sale",
    "headline": null,
    "start": "2026-12-29",
    "end": "2027-01-10",
    "url": "https://www.geyoto.com/pages/new-year-power-sale",
    "announced": false,
    "evidence": "Buy box: \"DEC 29 – JAN 10 New Year Power Sale\"; top banner: \"New Year Sale is Live丨Shop Now!\""
   },
   "evidence": "Page: $459.99, crossed out $899.00; buy box: \"Ships within 1 week of ordering.\" .js: variant 53477493309807 at 45999, compare_at 89900, available true. Cart: one unit, total 45999 USD cents, no discount; removed. In a minimized window the page leaves Add to Cart greyed out and the ship notice hidden, because it waits on requestAnimationFrame, which does not run there; with those callbacks run on a timer, both buttons were enabled and the notice showed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The item is orderable now: .js says available and the cart took one at $459.99. Haiku stopped at a proxy error (ERR_TUNNEL_CONNECTION_FAILED) although its own .js and cart reads had worked. Both missed the buy-box notice \"Ships within 1 week of ordering\"; I read that as normal dispatch time, not ships_later.",
   "read_at": "2026-12-31T06:34:36Z"
  },
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "gl-inet-brume-2-gl-mt2500",
   "page_product": "Brume 2 (GL-MT2500/MT2500A) VPN Gateway - GL-MT2500 / US warehouse - US plug",
   "identity": "match",
   "identity_note": "The US page opens on the other model, GL-MT2500A (aluminium, $89.99, in stock); GL-MT2500 is a choice in the Model picker and shows sold out when selected.",
   "price": 77.99,
   "list_price": null,
   "cart_total": null,
   "availability": "sold_out",
   "ship_words": [
    "Free shipping to selected regions",
    "Free Local Shipping",
    "Fast delivery"
   ],
   "store_sale": {
    "name": "Last Weekly Deals",
    "headline": "Up to 15% Off",
    "start": null,
    "end": null,
    "url": null,
    "announced": false,
    "evidence": "Top banner: \"Last Weekly Deals: Up to 15% Off — Today Only\" (no date printed)"
   },
   "evidence": "Page with Model GL-MT2500 selected: \"$77.99\", \"US warehouse - US plug\", \"SOLD OUT\", \"Notify me when available\" (button disabled). .js: \"GL-MT2500 / US warehouse - US plug\" 7799, available false; \"GL-MT2500A / US warehouse - US plug\" 8999, available true. Not carted: sold out. The \"Apply 30% coupon\" box shows on the GL-MT2500A only and needs a click.",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": [
     "status"
    ]
   },
   "why": "The GL-MT2500 is sold out for US shoppers: selecting it shows SOLD OUT and .js has it unavailable. The script had the right price but called it available, quoting only generic shipping lines; the page's working Add to Cart belongs to the GL-MT2500A it opens on. Haiku's page did not render, so it gave no status.",
   "read_at": "2026-12-31T06:31:28Z"
  },
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "gl-inet-brume-3-gl-mt5000",
   "page_product": "Brume 3 (GL-MT5000) High-Speed VPN Gateway - US warehouse - US plug",
   "identity": "match",
   "identity_note": "The US page opens on its only variant, US warehouse - US plug.",
   "price": 129.99,
   "list_price": null,
   "cart_total": 129.99,
   "availability": "in_stock",
   "ship_words": [
    "Free shipping to selected regions",
    "Free Local Shipping",
    "Fast delivery"
   ],
   "store_sale": {
    "name": "Last Weekly Deals",
    "headline": "Up to 15% Off",
    "start": null,
    "end": null,
    "url": null,
    "announced": false,
    "evidence": "Top banner: \"Last Weekly Deals: Up to 15% Off — Today Only\" (no date printed)"
   },
   "evidence": "US page (/en-us/): \"Current price $129.99\", \"US warehouse - US plug\", ADD TO CART enabled. .js: 12999, no compare_at, available true. Cart: one US-plug unit, total 12999 USD cents, no discount; removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The US page has an enabled Add to Cart at $129.99, .js says available and the cart took one, with no ship-later note. Haiku's page did not render far enough to show the buy box, so it gave no status.",
   "read_at": "2026-12-31T06:26:00Z"
  },
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "gl-inet-collie-gl-x300b-rs485",
   "page_product": "Collie (GL-X300B) Industrial 4G Gateway | RS485 | EG25-G Global Version - US warehouse - RS485 / EG25-G Global Version / US+EU+UK+AU plug",
   "identity": "match",
   "identity_note": "The US page opens on its only variant, the RS485 version from the US warehouse.",
   "price": 125.99,
   "list_price": null,
   "cart_total": 125.99,
   "availability": "in_stock",
   "ship_words": [
    "Free shipping to selected regions",
    "Free Local Shipping",
    "Fast delivery"
   ],
   "store_sale": {
    "name": "Last Weekly Deals",
    "headline": "Up to 15% Off",
    "start": null,
    "end": null,
    "url": null,
    "announced": false,
    "evidence": "Top banner: \"Last Weekly Deals: Up to 15% Off — Today Only\" (no date printed)"
   },
   "evidence": "US page: \"Current price $125.99\", \"US warehouse - RS485 / EG25-G Global Version / US+EU+UK+AU plug\", ADD TO CART enabled. .js: 12599, no compare_at, available true. Cart: one unit, total 12599 USD cents, no discount; removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The US page has an enabled Add to Cart at $125.99, .js says available and the cart took one, with no ship-later note. Haiku's page came up blank, so it gave no status.",
   "read_at": "2026-12-31T06:26:58Z"
  }
 ]
}
```
