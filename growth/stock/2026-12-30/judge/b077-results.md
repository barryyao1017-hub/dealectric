```json
{
 "items": [
  {
   "slug": "nuphy-air75-he",
   "page_product": "NuPhy Air75 HE Magnetic Switch Gaming Keyboard, Low-Profile Magnetic Jade, no wrist rest, no extra keycaps",
   "identity": "match",
   "identity_note": "Opens on Switch: Low-Profile Magnetic Jade, wrist rest None, keycaps None; that is what was carted.",
   "price": 129.95,
   "list_price": null,
   "cart_total": 110.46,
   "auto_discounts": [
    {
     "label": "Holiday Sale 2026 - Auto Discount 15% OFF",
     "amount": 19.49,
     "applies_in_cart": true,
     "first_order": false
    },
    {
     "label": "Free Gift (Free NuFolio for Air75 HE, $29.00 gift line added at $0.00)",
     "amount": 29.0,
     "applies_in_cart": true,
     "first_order": false
    }
   ],
   "availability": "in_stock",
   "ship_words": [
    "In stock and ships in 1-2 business days",
    "Shipping calculated at checkout."
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": "up to 40% off and free gifts",
    "start": null,
    "end": "2027-01-03",
    "url": "https://nuphy.com/pages/holiday-sale-2026",
    "announced": false,
    "evidence": "Banner: 'The Holiday Sale is live with up to 40% off and free gifts. Shop Now'. Buy box: 'Ends in 4 Days 01:08:52' read at 2026-12-31T06:50:06Z; no date is printed, the end is worked out from that countdown (2027-01-03 23:59 Pacific)."
   },
   "evidence": "Page: '$129.95 USD', 'SAVE $19 Holiday Sale Discount automatically applied.', 'In stock and ships in 1-2 business days', 'ADD TO CART' enabled; no crossed-out price in the buy box. Cart: 'NuPhy Air75 HE, Low-Profile Magnetic Jade / None / None, Holiday Sale 2026 - Auto Discount 15% OFF (-$19.49)', 'Total USD $110.46', plus the free NuFolio at $0.00. .js: 404 (the store no longer runs a standard Shopify front end), so variants were read from the page only. Cart emptied.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The rendered page shows 'In stock and ships in 1-2 business days' beside an enabled ADD TO CART, and the cart took one, so Haiku's 'now' is right. The script had an empty excerpt: in a background tab the page's text stays hidden (innerText is empty) until the tab is treated as visible.",
   "read_at": "2026-12-31T06:50:06Z"
  },
  {
   "slug": "olight-arkpro",
   "page_product": "ArkPro Series - Flat Unibody EDC Flashlight; Series: ArkPro, Color: Matte Black CW (selected for this read)",
   "identity": "match",
   "identity_note": "The page opens on Series: ArkPro Ultra, Onyx Black CW at $129.99, a different model. The ArkPro is the first Series option and was selected; the third, ArkPro Lite, shows $69.99 and 'Notify me'.",
   "price": 99.99,
   "list_price": null,
   "cart_total": 99.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page with Series: ArkPro selected: '$99.99', 'Color: Matte Black CW', 'Add To Cart' and 'Buy Now' enabled, no crossed-out price and no ship note. Page as opened (ArkPro Ultra): '$129.99'. Cart: 'ArkPro | Matte Black CW $99.99', 'Subtotal: $99.99', 'Shipping: Free'. '10% Off & Free Shipping for New User' needs a 'Get It' click, so it is not listed as automatic. Cart emptied.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": [
     "price"
    ]
   },
   "why": "On the disagreeing field, status, the script is right: the ArkPro has working Add To Cart and Buy Now buttons and the cart took one; Haiku's page load failed. But the script's $129.99 (also our record's price) belongs to the ArkPro Ultra the page opens on; with Series: ArkPro selected, the page and the cart both show $99.99.",
   "read_at": "2026-12-31T06:50:30Z"
  },
  {
   "slug": "om-system-tough-tg-7",
   "page_product": "OM SYSTEM Tough TG-7 Black (model V110030BU000), No Protection Plan",
   "identity": "match",
   "identity_note": "Opens on TG-7 Black, the named item; the red one is a separate page.",
   "price": 579.99,
   "list_price": 649.99,
   "cart_total": 579.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "In stock",
    "Free Shipping on order $100+",
    "Delivered within 2-5 business days"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Savings",
    "headline": "Get holiday deals!",
    "start": null,
    "end": null,
    "url": "https://explore.omsystem.com/promotions",
    "announced": false,
    "evidence": "Top banner: 'Unwrap Your Next Adventure. Get holiday deals!'; buy box: 'Holiday Savings + Limited Time Only: 20% Off Protection Plans!'"
   },
   "evidence": "Page: 'TG-7 Black $649.99 $579.99 $70.00 savings!', 'Add to cart' enabled, 'In stock'. Cart: 'TG-7 Black $649.99 $579.99', 'Total Savings - $70.00' (the page's sale price, not a further cart discount), 'Order total: $579.99', 'Delivered within 2-5 business days'. Not Shopify, no .js. Cart emptied.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The buy box shows 'In stock' and an enabled 'Add to cart' for TG-7 Black, and the cart took one at $579.99, so the script's 'now' is right. Haiku's page load failed; the 'Out of stock' and 'Low in stock' lines on the page sit in the accessories carousel.",
   "read_at": "2026-12-31T06:46:42Z"
  },
  {
   "slug": "omnicharge-omni-20-plus",
   "page_product": "Omnicharge Omni 20+ (SKU OP2HA004)",
   "identity": "match",
   "identity_note": "Single variant (Default Title).",
   "price": 249.0,
   "list_price": null,
   "cart_total": 249.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free US Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: '$249.00', 'ADD TO CART' enabled, 'Free US Shipping'. .js: Default Title 24900, compare_at_price null, available true. Cart: 'Omni 20+' x1, total $249.00, no discount. The bundle and free-accessory offers are separate cards with their own ADD TO CART buttons. Cart emptied.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page has an enabled ADD TO CART at $249.00, .js says available true, and the cart took one, so the script's 'now' is right. Haiku's page load failed or was rate-limited.",
   "read_at": "2026-12-31T06:47:45Z"
  },
  {
   "slug": "oscal-powermax-3600-se-3600wh",
   "page_product": "OSCAL PowerMax 3600 SE Portable Power Station 3600Wh 3600W AC Output, US Standard / PowerMax 3600 SE",
   "identity": "match",
   "identity_note": "The URL opens on the named variant, 67899068743900 (US Standard / PowerMax 3600 SE).",
   "price": 1299.0,
   "list_price": 1998.98,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Estimated delivery: Jan 05 - Jan 09",
    "Free Shipping",
    "Delivered in 3 to 10 days"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: 'United States (USD $)', 'Sale price $1,299.00', 'Regular price $1,998.98', main button 'Sold Out' (disabled), 'Variant sold out or unavailable' under every option. .js: variant 67899068743900 129900, compare_at 199898, available false; all six variants false. Cart: skipped, sold out.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The main button reads 'Sold Out' and is disabled, and .js has the US Standard variant (and every other) available false, so Haiku's 'sold' is right. The script was given no page text; the 'Estimated delivery' line is still printed on the sold-out page and does not mean it ships.",
   "read_at": "2026-12-31T06:48:59Z"
  }
 ]
}
```
