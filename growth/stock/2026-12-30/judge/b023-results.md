```json
{
 "items": [
  {
   "slug": "battle-born-bb10012h-12v-100ah-heated-1-battery-kit",
   "page_product": "100Ah 12V Heated LiFePO4 Deep Cycle Battery Kit, Heated / Standard (SKU BB10012H-1KIT)",
   "identity": "match",
   "identity_note": "Opens on Heated / Standard, the only variant in .js.",
   "price": 999.0,
   "list_price": 1149.0,
   "cart_total": 999.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "FREE Ground Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: 'Sale price $999.00 Regular price $1,149.00', 'Add to Cart', no stock or ship-later line; .js: variant 'Heated / Standard' available true, price 99900, compare_at_price 114900; cart: cart.js total_price 99900, total_discount 0, cart page 'Estimated total $999.00 USD'. Unit removed after.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page loads in the browser with an enabled Add to Cart, .js says available true and the cart took one unit at $999.00, with no ship-later note, so it is in stock now. Haiku was blocked: its browser did not load the page and curl got HTTP 429 (curl got the same 429 for me).",
   "read_at": "2026-12-31T05:21:53Z"
  },
  {
   "slug": "behringer-nx3000d",
   "page_product": "Behringer NX3000D 3,000W Power Amplifier With DSP (Item # 1500000236164)",
   "identity": "match",
   "identity_note": "Single-variant page.",
   "price": 339.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "Shipping: Backordered",
    "Free Delivery",
    "Special order: Place an order for this item today and we’ll get it to you soon.",
    "Notify me when in stock"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Post-Holiday Deals",
    "headline": "Up to 30% Off Post-Holiday Deals",
    "start": null,
    "end": "2027-01-06",
    "url": "https://www.guitarcenter.com/Great-Deals.gc?icid=426911",
    "announced": false,
    "evidence": "top banner: 'Up to 30% Off Post-Holiday Deals—Thru Jan. 6'"
   },
   "evidence": "page, buy box once fully loaded: '$339.00', 'Add to Cart' (enabled), 'Pickup / Not eligible for store pickup', 'Shipping / Backordered', 'Special order: Place an order for this item today and we’ll get it to you soon.', 'Notify me when in stock'. page source only, not shown to the shopper: schema availability BackOrder, avlStatus 'out_of_stock', avlText 'Available 01-21-2027'; ships_date left null because no date is visible. cart: not confirmed; Add to Cart clicked three times (once before the page had finished loading, twice after), /cart still said 'Your Cart is Empty', so cart_total is null.",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": [
     "status"
    ]
   },
   "why": "The loaded buy box says 'Shipping: Backordered' and 'Special order: ... we’ll get it to you soon' beside an enabled Add to Cart, so it is orderable but ships later, with no visible date. The script read the page before those lines loaded (it saw only 'Add to Cart' and 'Free Delivery') and called it in stock; Haiku quoted the special-order line but missed 'Backordered' and left the status unknown.",
   "read_at": "2026-12-31T05:25:52Z"
  },
  {
   "slug": "belkin-connect-thunderbolt-5-cable-1-m-inz005",
   "page_product": "Belkin Connect Thunderbolt 5 Cable, 1 m, Black (SKU INZ005fq1MBK)",
   "identity": "match",
   "identity_note": "Page sells the 1 m cable in black.",
   "price": 53.99,
   "list_price": null,
   "cart_total": 53.99,
   "auto_discounts": [
    {
     "label": "Bundle & save: Buy any 2 eligible items, get 15% off. Buy any 3 or more, get 25% off (needs 2 or more items; nothing off a single unit)",
     "amount": "15% off 2 / 25% off 3+",
     "applies_in_cart": false,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Free 2-Day Shipping on $100+"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: '$53.99', 'Only a few left!', 'Add To Cart' and 'Buy Now' enabled, 'Discount applies automatically in cart.' (2 or more items); cart: 'Thunderbolt 5 Cable $53.99', 'Items (1) $53.99', 'Estimated total $53.99'. Not Shopify, no .js. Unit removed after.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows 'Only a few left!' with working Add To Cart and Buy Now buttons, and the cart took one unit at $53.99, with no ship-later note, so it is in stock now. Haiku's browser opened a blank page, so it read nothing.",
   "read_at": "2026-12-31T05:27:14Z"
  },
  {
   "slug": "belkin-pivotplug-12-outlet-surge-protector-8-ft-bp112230-08",
   "page_product": "Belkin PivotPlug 12-Outlet Surge Protector, 8 ft. Cord (SKU BP112230-08)",
   "identity": "match",
   "identity_note": "Page sells the 8 ft cord version.",
   "price": 49.99,
   "list_price": null,
   "cart_total": 49.99,
   "auto_discounts": [
    {
     "label": "Bundle & save: Buy any 2 eligible items, get 15% off. Buy any 3 or more, get 25% off (needs 2 or more items; nothing off a single unit)",
     "amount": "15% off 2 / 25% off 3+",
     "applies_in_cart": false,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Fast and free shipping",
    "Holiday Shipping & Returns",
    "Free 2-Day Shipping on $100+",
    "Free Standard Shipping on $75+"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: '$49.99', 'Add To Cart' and 'Buy Now' enabled, 'Discount applies automatically in cart.' (2 or more items); 'Email me when in stock' is in the source but hidden; cart: 'PivotPlug 12-Outlet Surge Protector, 8 ft. Cord $49.99', 'Items (1) $49.99', 'Estimated total $49.99'. Not Shopify, no .js. Unit removed after.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Add To Cart is enabled and the cart took one unit at $49.99 ('Product added to cart'), with no ship-later note, so it is in stock now. Haiku's own Add To Cart clicks left its cart empty, so it left the status unknown; the same button worked for me.",
   "read_at": "2026-12-31T05:28:34Z"
  },
  {
   "slug": "belkin-ultracharge-3-in-1-foldable-magnetic-charger-wiz037",
   "page_product": "Belkin UltraCharge 3-in-1 Foldable Magnetic Charger with Qi2 25W, White, Round (SKU WIZ037ttWH)",
   "identity": "match",
   "identity_note": "Opens on Model Round, White; the page also offers a Square model.",
   "price": 119.99,
   "list_price": null,
   "cart_total": 119.99,
   "auto_discounts": [
    {
     "label": "Bundle & save: Buy any 2 eligible items, get 15% off. Buy any 3 or more, get 25% off (needs 2 or more items; nothing off a single unit)",
     "amount": "15% off 2 / 25% off 3+",
     "applies_in_cart": false,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "Fast and free shipping",
    "Holiday Shipping & Returns",
    "Free 2-Day Shipping on $100+",
    "Free Standard Shipping on $75+"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: '$119.99', 'Add To Cart' and 'Buy Now' enabled, 'Discount applies automatically in cart.' (2 or more items); 'Email me when in stock' is in the source but hidden; cart: '3-in-1 Foldable Magnetic Charger with Qi2 25W $119.99', 'Model: Round', 'White', 'Estimated total $119.99'. Not Shopify, no .js. Unit removed after.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Add To Cart is enabled and the cart took one unit at $119.99, with no ship-later note, so it is in stock now. Haiku read only the static HTML, where a hidden 'Email me when in stock' popup made it doubt the stock, and it did not try the cart.",
   "read_at": "2026-12-31T05:29:43Z"
  }
 ]
}
```
