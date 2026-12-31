```json
{
 "items": [
  {
   "slug": "ecoflow-400w-portable",
   "page_product": "EcoFlow 400W Lightweight Portable Solar Panel (MC4-type Connector), option \"400W Portable Solar Panel\"",
   "identity": "different_product",
   "identity_note": "The listed URL redirects to /products/ecoflow-400w-lightweight-portable-solar-panel, opening on the single-panel option \"400W Portable Solar Panel\" (variant 67907765502025). The original handle's .js is a 404, so the original listing is gone. The store does not say whether the Lightweight panel is the same model. Price, stock and ship words here are the landed page's.",
   "price": 699.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Ships late December"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.ecoflow.com/pages/holiday-sale",
    "announced": false,
    "evidence": "Top navigation link \"Holiday Sale\"; no dates or terms on this page (sale page not opened)."
   },
   "evidence": "page: \"USD $699.00\", \"Ships late December\", visible \"Notify Me\" buttons, Add to cart button hidden; no crossed-out price on the single panel. .js of the landed product: variant 67907765502025 price 69900, compare_at_price 69900, available false; all four variants false. .js of the original handle: 404. Cart skipped: sold out.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The original listing is gone (.js 404) and the page it redirects to is sold out: only \"Notify Me\" shows and .js says available false, so nothing can be ordered at this URL and the script's \"sold\" matches the store. Haiku read the same facts and was right that the URL lands on another listing, but answered \"unknown\" for that reason. The record's URL and product identity need a check, since the $699.00 belongs to the Lightweight listing.",
   "read_at": "2026-12-31T06:06:00Z"
  },
  {
   "slug": "ecoflow-delta-3-1024wh",
   "page_product": "EcoFlow DELTA 3 Portable Power Station, option \"DELTA 3\" (1024Wh, 1800W)",
   "identity": "match",
   "identity_note": "The page opens on variant 42015827492937 \"DELTA 3\", the named item.",
   "price": 629.0,
   "list_price": 699.0,
   "cart_total": 629.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "Orders placed before Dec. 28 ship immediately.",
    "Orders placed on or after Dec. 28 are expected to ship in mid-January.",
    "Pre-sale ends mid-to-late December"
   ],
   "ships_text": "mid-January",
   "ships_date": "2027-01-15",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.ecoflow.com/pages/holiday-sale",
    "announced": false,
    "evidence": "Top navigation link \"Holiday Sale\"; no dates or terms on this page (sale page not opened)."
   },
   "evidence": "page: \"USD $629\" with \"$699\" beside it, Add To Cart and Buy Now visible, \"Orders placed on or after Dec. 28 are expected to ship in mid-January.\" under the title. .js: 62900, compare_at_price 69900, available true. cart: one \"DELTA 3\" line, 62900, total 62900, no discount; removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The rendered page says, right under the title, \"Orders placed on or after Dec. 28 are expected to ship in mid-January.\", and the cart line's description repeats it; an order today (Dec 30) falls in that window, so it is orderable but ships later. Haiku quoted only the \"Pre-sale ends mid-to-late December\" line on the option card and missed the dispatch notice.",
   "read_at": "2026-12-31T06:01:00Z"
  },
  {
   "slug": "ecoflow-delta-3-500w-alternator-charger-bundle",
   "page_product": "EcoFlow DELTA 3 Portable Power Station, option \"DELTA 3 + 500W Alternator Charger\"",
   "identity": "match",
   "identity_note": "The URL opens with the named bundle selected (variant 54775452401737).",
   "price": 689.0,
   "list_price": 749.0,
   "cart_total": 689.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "Orders placed before Dec. 28 ship immediately.",
    "Orders placed on or after Dec. 28 are expected to ship in mid-January.",
    "Order by Dec. 28: ships immediately. After Dec. 28: ships mid-January"
   ],
   "ships_text": "mid-January",
   "ships_date": "2027-01-15",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.ecoflow.com/pages/holiday-sale",
    "announced": false,
    "evidence": "Top navigation link \"Holiday Sale\"; no dates or terms on this page (sale page not opened)."
   },
   "evidence": "page: selected option \"DELTA 3 + 500W Alternator Charger\", \"USD $689\" with \"$749\" beside it, its own card says \"Order by Dec. 28: ships immediately. After Dec. 28: ships mid-January\"; Add To Cart visible. .js: 68900, compare_at_price 74900, available true. cart: one matching line, 68900, total 68900, no discount; removed. The notices do not name which part waits.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The mid-January notice shows under the page title, and the bundle's own selected card also says \"Order by Dec. 28: ships immediately. After Dec. 28: ships mid-January\", so it applies to this bundle and to an order placed today (Dec 30). Haiku's page body was incomplete, so it saw the notice only in the cart description and answered \"unknown\". The script had the right answer but did not quote the bundle card's own notice.",
   "read_at": "2026-12-31T06:02:00Z"
  },
  {
   "slug": "ecoflow-delta-3-max",
   "page_product": "EcoFlow DELTA 3 Max Portable Power Station (2048Wh), the station alone",
   "identity": "match",
   "identity_note": "The URL opens with the named item selected (variant 55917251526729).",
   "price": 949.0,
   "list_price": 1199.0,
   "cart_total": 949.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "DELTA 3 Max – In Stock & Ready to Ship",
    "1-Day Delivery"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.ecoflow.com/pages/holiday-sale",
    "announced": false,
    "evidence": "Top navigation link \"Holiday Sale\"; no dates or terms on this page (sale page not opened)."
   },
   "evidence": "page: \"DELTA 3 Max – In Stock & Ready to Ship\", \"USD $949\" with \"$1,199\" beside it, Add To Cart and Buy Now visible. .js: 94900, compare_at_price 119900, available true. cart: one matching line, 94900, total 94900, no discount; removed. \"Flash Sale Ends 12/31: $1,229\" is on another option's card (DELTA 3 Max + 2 x 100W Rigid Solar Panel).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page says \"In Stock & Ready to Ship\", Add To Cart works, .js says available true and the cart took one unit at $949.00, so the script's \"now\" is right. Haiku's page did not load, so it answered \"unknown\". One slip in the script's evidence, outside the disputed field: the $1,229 flash sale sits on the 2 x 100W Rigid Solar Panel kit's card, not the 2 x DELTA 3 Max bundle.",
   "read_at": "2026-12-31T06:03:00Z"
  },
  {
   "slug": "ecoflow-delta-3-max-solar-generator-plus-2-220-w",
   "page_product": "EcoFlow DELTA 3 Max Solar Generator, option \"With 500W Solar Kit\"",
   "identity": "different_variant",
   "identity_note": "The named variant 55486792499273 \"With 2 × 220W Solar Panel\" is still in .js but unavailable, and the page moves the shopper to variant 55486804099145 (500W Solar Kit). The visible options are 500W, 250W, 2 x 100W Rigid and 100W Flexible; the 2 × 220W kit is not among them. Price and availability here are the named variant's.",
   "price": 1429.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.ecoflow.com/pages/holiday-sale",
    "announced": false,
    "evidence": "Top navigation link \"Holiday Sale\"; no dates or terms on this page (sale page not opened)."
   },
   "evidence": ".js: \"With 2 × 220W Solar Panel\" 142900, compare_at_price 149900, available false. page: the kit is not among the visible options, so no price or list price is displayed for it; the page's hidden variant list has \"With 2 × 220W Solar Panel - Sold out\". The visible $1,689.00 / $1,998.00 and Add To Cart belong to the 500W kit. Cart skipped: sold out.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The store's .js marks the 2 × 220W kit available false, the page's hidden variant list labels it \"Sold out\", and the page drops it from the visible options, so the script's \"sold\" is right. Haiku saw the same available false in .js but answered \"unknown\" because the product area did not render for it.",
   "read_at": "2026-12-31T06:05:00Z"
  }
 ]
}
```
