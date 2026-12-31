```json
{
 "items": [
  {
   "slug": "avantree-sp850-btsp-850",
   "page_product": "SP850 | Best Portable Radio With Bluetooth Speaker (single variant)",
   "identity": "match",
   "identity_note": "Only one variant (Default Title).",
   "price": 39.99,
   "list_price": null,
   "cart_total": 39.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: 'SP850 | Best Portable Radio With Bluetooth Speaker', 'Regular price $39.99', 'Add to Cart', no ship note. .js: Default Title 3999, compare_at_price null, available true. Cart: one SP850, 3999 cents USD, no discounts; then removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows $39.99 with Add to Cart, .js says available true, and the cart took one at $39.99, so it is in stock now as the script said. Haiku never saw the page: it used curl, which the store answers with HTTP 429, while the page loads in the browser. 'Pre-orders' is only a footer menu link.",
   "read_at": "2026-12-31T05:20:00Z"
  },
  {
   "slug": "awol-vision-cinematic-alr-motorized-floor-rising-acoustic",
   "page_product": "100''-130'' Cinematic ALR Motorized Floor Rising Acoustic Screen, Floor Rising Screen / 100\"",
   "identity": "match",
   "identity_note": "Opens on Floor Rising Screen / 100\" ($1,699.00). The 120\" is $2,399.00 and the 130\" is $2,799.00; all are available.",
   "price": 1699.0,
   "list_price": 1999.0,
   "cart_total": 1699.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Please note that we will ship the latest gray floor-rising screen for this product.",
    "Free Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "New Year Sale",
    "headline": "FREE ALR Screen with Select Projectors",
    "start": null,
    "end": "2027-01-04",
    "url": "https://awolvision.com/pages/super-bonus",
    "announced": false,
    "evidence": "Top banner: 'New Year Sale | FREE ALR Screen with Select Projectors. Ends Jan 4. → Shop Now'"
   },
   "evidence": "Page: 'Sale price $1,699', 'Regular price $1,999', 'SAVE $300', 'Add to Cart' enabled. .js: Floor Rising Screen / 100\" 169900, compare_at_price 199900, available true. Cart: one Floor Rising Screen / 100\", 169900 cents USD, no discounts; then removed.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The page shows an enabled Add to Cart at $1,699, .js says the 100\" is available, and the cart took one at $1,699.00, so it is in stock now as Haiku said. The script had no page text to read. The 'Projector Estimated Delivery: 04/21 - 05/01' line belongs to the Aetherion Max add-on, and a 'Sold Out' button in the page source is hidden.",
   "read_at": "2026-12-31T05:21:00Z"
  },
  {
   "slug": "bambu-lab-a1",
   "page_product": "Bambu Lab A1 3D Printer, A1 (printer only)",
   "identity": "match",
   "identity_note": "The listed URL (?id=579550514255634444) opens on the A1; the plain /products/a1 page opens on the A1 Combo ($359.00).",
   "price": 259.0,
   "list_price": 299.0,
   "cart_total": 259.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": "Christmas Bundles & festive savings!",
    "start": null,
    "end": null,
    "url": "https://us.store.bambulab.com/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "Top banner: '🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>'; menu: '🎁 Holiday Sale'"
   },
   "evidence": "Page (listed URL): 'Bambu Lab A1 3D Printer', '$259.00 USD', 'Typical Price: $299.00 USD', 'Add to Cart' and 'Buy Now' enabled, no ETD or Backorder note. Page data (JSON-LD): A1 259, A1 Combo 359. Cart: 'Bambu Lab A1 3D Printer / A1 / $259.00', 'Total: $259.00'; then removed. No .js (404, not Shopify).",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "price"
    ]
   },
   "why": "The A1's own URL shows $259.00 and the cart charged $259.00, as Haiku said. The script's $359.00 is the A1 Combo, which the plain /products/a1 page opens on. Status was not in dispute (both said unknown), but the store settles it: the cart took one A1 with no backorder note, so it is in stock; I saw no 'Sold Out' label on the A1.",
   "read_at": "2026-12-31T05:38:00Z"
  },
  {
   "slug": "bambu-lab-a1-mini",
   "page_product": "Bambu Lab A1 mini 3D Printer, A1 mini (printer only)",
   "identity": "match",
   "identity_note": "The page opens on the A1 mini; the other option is the A1 mini Combo ($299.00).",
   "price": 199.0,
   "list_price": 219.0,
   "cart_total": 199.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "ETD: Ship around January 14, 2027",
    "Backorder",
    "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
   ],
   "ships_text": "Jan 14",
   "ships_date": "2027-01-14",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": "Christmas Bundles & festive savings!",
    "start": null,
    "end": null,
    "url": "https://us.store.bambulab.com/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "Top banner: '🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>'; menu: '🎁 Holiday Sale'"
   },
   "evidence": "Page (?id=579551171554607120): 'Bambu Lab A1 mini 3D Printer', '$199.00 USD', 'Typical Price: $219.00 USD'; buy bar 'ETD: Ship around January 14, 2027 $199.00 USD $219.00 USD Saving $20.00 USD Add to Cart Backorder', both buttons enabled. Cart: 'Backorder / Ship around January 14, 2027 / Bambu Lab A1 mini 3D Printer / A1 mini / $199.00', 'Total: $199.00'; then removed. No .js (not Shopify).",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status",
     "ships"
    ]
   },
   "why": "The A1 mini's buy bar says 'ETD: Ship around January 14, 2027' beside a Backorder button, and the cart line repeats 'Backorder, Ship around January 14, 2027', so Haiku's pre and Jan 14 are right. The script could not tell which option the date belonged to: opened by its own URL, the A1 mini shows January 14 and the Combo shows January 25. The '1-3 business days' line is the page's general order note.",
   "read_at": "2026-12-31T05:33:00Z"
  },
  {
   "slug": "bambu-lab-a1-mini-2",
   "page_product": "Bambu Lab A1 mini 3D Printer, A1 mini (printer only)",
   "identity": "match",
   "identity_note": "The page opens on the A1 mini; the other option is the A1 mini Combo ($299.00).",
   "price": 199.0,
   "list_price": 219.0,
   "cart_total": 199.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "ETD: Ship around January 14, 2027",
    "Backorder",
    "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
   ],
   "ships_text": "Jan 14",
   "ships_date": "2027-01-14",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": "Christmas Bundles & festive savings!",
    "start": null,
    "end": null,
    "url": "https://us.store.bambulab.com/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "Top banner: '🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>'; menu: '🎁 Holiday Sale'"
   },
   "evidence": "Page (?id=579551171554607120): 'Bambu Lab A1 mini 3D Printer', '$199.00 USD', 'Typical Price: $219.00 USD'; buy bar 'ETD: Ship around January 14, 2027 $199.00 USD $219.00 USD Saving $20.00 USD Add to Cart Backorder', both buttons enabled. Cart: 'Backorder / Ship around January 14, 2027 / Bambu Lab A1 mini 3D Printer / A1 mini / $199.00', 'Total: $199.00'; then removed. No .js (not Shopify).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The A1 mini's buy bar says 'ETD: Ship around January 14, 2027' beside a Backorder button, and the cart line repeats it, so the script's pre and Jan 14 are right. Haiku read only the page source with curl, saw the backorder data there but could not match it to the rendered button, and gave unknown with no ship date.",
   "read_at": "2026-12-31T05:33:00Z"
  }
 ]
}
```
