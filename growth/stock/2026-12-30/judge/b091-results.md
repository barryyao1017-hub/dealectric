```json
{
 "items": [
  {
   "slug": "samsung-galaxy-tab-a11-plus-128-gb-wi-fi",
   "page_product": "Galaxy Tab A11+, 128 GB | 11\" | Gray | Wi-Fi (SM-X230NZAIXAR)",
   "identity": "match",
   "identity_note": "The listed URL is the overview page (\"From $199.99 before trade-in\", \"Buy now\"); its Buy now link goes to /galaxy-tab-a11-plus/buy/, which opens on 128 GB, Gray, Wi-Fi.",
   "price": 199.99,
   "list_price": 299.99,
   "cart_total": 199.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Get it by Jan. 9"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "buy page: \"128 GB | 11\" | Gray | Wi-Fi\", \"Total $199.99 $299.99 Save $100.00\", enabled \"Buy\" button, \"Get it by Jan. 9\"; cart: \"Galaxy Tab A11+ (11\") Gray SM-X230NZAIXAR In stock $199.99\", \"Subtotal $299.99\", \"Total Savings - $100.00\" (the page's own sale price, not an extra cart discount), \"Estimated Total $199.99\", \"Get it by Jan. 9\" (zip 10001 pre-filled by the store). No coverage chosen; removed, \"Your cart is empty\".",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "Status: the buy page behind the overview page's Buy now link sells the 128 GB Wi-Fi with an active Buy button, and the cart lists it \"In stock\" at $199.99. The script read only the overview page, which names no configuration, and did not follow Buy now.",
   "read_at": "2026-12-31T07:03:00Z"
  },
  {
   "slug": "samsung-galaxy-tab-s12-ultra-256-gb-wi-fi",
   "page_product": "Galaxy Tab S12 Ultra (14.6\"), 256 GB | 14.6\" | Gray | Wi-Fi",
   "identity": "match",
   "identity_note": "The page opens on 256 GB, Gray, Wi-Fi.",
   "price": 1399.99,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Get it by Jan. 4"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: \"256 GB | 14.6\" | Gray | Wi-Fi\", \"$1,399.99 or 58.34/mo for 24 mos at 0% APR\", enabled \"Buy\" button, \"Get it by Jan. 4\"; no sold-out or pre-order wording. Cart NOT verified: in several tries the Buy click did nothing in my tab (the Samsung Care+ section never loaded, no error shown) and the cart stayed empty, so cart_total is null.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "Status: the rendered page shows an active Buy button beside $1,399.99 and \"Get it by Jan. 4\" for this exact configuration, so it is orderable now; I judged this from the page, as I could not get it into the cart myself. The script's excerpt missed the Buy button and the delivery line, which only show once the page has fully rendered.",
   "read_at": "2026-12-31T07:20:00Z"
  },
  {
   "slug": "satechi-chargeview-240w-desktop-charger-st-c6cv240c-us",
   "page_product": "ChargeView 240W Desktop Charger, Plug: US (ST-C6CV240C-US)",
   "identity": "match",
   "identity_note": "The page opens on the US plug.",
   "price": 149.99,
   "list_price": null,
   "cart_total": 149.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: \"REGULAR PRICE $149.99\", \"Plug - US\", enabled \"$149.99 - ADD TO CART\", no ship note; .js: US, ST-C6CV240C-US, 14999, compare_at_price null, available true; cart: \"ChargeView 240W Desktop Charger - US\" x1, USD 149.99, no discount; removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Status: the page has an active \"$149.99 - ADD TO CART\", .js says the US plug is available, and the cart took one at $149.99. Haiku was stopped by the store's rate limit (HTTP 429) and never saw the page.",
   "read_at": "2026-12-31T07:16:30Z"
  },
  {
   "slug": "satechi-dotdisk-80gbps-ssd-enclosure",
   "page_product": "DotDisk 80Gbps SSD Enclosure, Color: Silver (ST-EDD80S)",
   "identity": "match",
   "identity_note": "The page opens on Silver; Space Black (ST-EDD80C) is the other colour. Both are sold out.",
   "price": 159.99,
   "list_price": 199.99,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: \"SALE PRICE $159.99 REGULAR PRICE $199.99\", greyed-out \"$159.99 - SOLD OUT\", \"Silver - Sold Out\", \"Space Black - Sold Out\"; .js: both colours 15999, compare_at_price 19999, available false. Not carted (sold out). Top banner \"Save 20% off Setup Essentials. SHOP NOW\" has no dates, so store_sale is null.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Status: the main button is disabled and reads \"$159.99 - SOLD OUT\", and .js has both colours unavailable. Haiku was stopped by the store's rate limit (HTTP 429) and never saw the page.",
   "read_at": "2026-12-31T07:17:00Z"
  },
  {
   "slug": "satechi-onthego-45w-charger-with-60w-max",
   "page_product": "OntheGo 45W Charger with 60W Max, Plug type: US, Color: Citrus selected",
   "identity": "match",
   "identity_note": "The page opens on US / Citrus; US / Silver (ST-COTG45S-US) is available to select and is the variant priced and carted.",
   "price": 29.99,
   "list_price": null,
   "cart_total": 29.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: \"REGULAR PRICE $29.99\", enabled \"$29.99 - ADD TO CART\", no ship note; .js: US / Silver, ST-COTG45S-US, 2999, compare_at_price null, available true; cart: \"OntheGo 45W Charger with 60W Max - US / Silver\" x1, USD 29.99, no discount; removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "Status: US / Silver is available in .js, the page has an active \"$29.99 - ADD TO CART\", and the cart took one at $29.99. Haiku had the same .js and cart facts but answered unknown because the buy box did not render for it.",
   "read_at": "2026-12-31T07:17:30Z"
  }
 ]
}
```
