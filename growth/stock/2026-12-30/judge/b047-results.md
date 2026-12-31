```json
{
 "items": [
  {
   "slug": "ecoflow-river-260-gen4",
   "page_product": "EcoFlow RIVER 260 Gen4 Portable Power Station - RIVER 260 Gen4",
   "identity": "match",
   "identity_note": "Page opens on the RIVER 260 Gen4 station alone (variant 67639187865673).",
   "price": 249.0,
   "list_price": 399.0,
   "cart_total": 249.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)",
    "Fast & Free Delivery"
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
    "evidence": "Top navigation link: \"Holiday Sale\" (no dates or headline shown on this page)"
   },
   "evidence": "page: \"RIVER 260 Gen4 ... USD $249 $399\", \"Add To Cart\", \"Buy Now\", no pre-order or ship-later line; .js: variant 67639187865673 price 24900, compare_at 39900, available true; cart: 1 unit, total 24900 USD, no discounts (removed afterwards).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page shows Add To Cart and Buy Now at $249 with no ship-later note, .js says available and the cart took one unit at $249.00, so it is in stock now as the script said. Haiku's page load failed (HTTP 429 / connection closed), so it had no answer.",
   "read_at": "2026-12-31T06:03:30Z"
  },
  {
   "slug": "ecoflow-titan-5000-plus",
   "page_product": "EcoFlow TITAN 5000 Plus Whole Home Battery Storage 5-30kWh - TITAN 5000 Plus",
   "identity": "match",
   "identity_note": "Page opens on the TITAN 5000 Plus alone (variant 55912999944265, option \"Basic\").",
   "price": 3699.0,
   "list_price": 4999.0,
   "cart_total": 3699.0,
   "auto_discounts": [],
   "availability": "preorder",
   "ship_words": [
    "Pre-order: Ships mid-Feburary 2027",
    "Orders placed from Nov 17 - Nov 25: Shipping late-December 2026",
    "Orders placed from Nov 26 - Dec 21: Shipping late-January 2027",
    "Orders placed on and after Dec 21: Shipping mid-Feburary 2027",
    "Pre-Order: Ships mid-Feburary 2027",
    "Free shipping for all! *No shipment to outlying areas (including Puerto Rico, Hawaii, and Alaska.)"
   ],
   "ships_text": "mid-February",
   "ships_date": "2027-02-15",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": null,
    "start": null,
    "end": null,
    "url": "https://us.ecoflow.com/pages/holiday-sale",
    "announced": false,
    "evidence": "Top navigation link: \"Holiday Sale\" (no dates or headline shown on this page)"
   },
   "evidence": "page: \"TITAN 5000 Plus USD $3,699 $4,999 Pre-Order: Ships mid-Feburary 2027\" on its own option, \"Orders placed on and after Dec 21: Shipping mid-Feburary 2027\", \"Add To Cart\", \"Buy Now\"; .js: variant 55912999944265 price 369900, compare_at 499900, available true; cart: 1 unit, total 369900 USD, no discounts (removed afterwards).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The rendered page says \"Pre-order: Ships mid-Feburary 2027\" under the title and on the selected TITAN 5000 Plus option, and today falls in the \"on and after Dec 21\" window, so pre-order / mid-February is right; the cart takes it at $3,699.00. Haiku's page stayed blank, so it never saw the notice.",
   "read_at": "2026-12-31T06:05:30Z"
  },
  {
   "slug": "eg4-18kpv-12lv",
   "page_product": "EG4 18kPV Hybrid Inverter (SKU 1511104)",
   "identity": "match",
   "identity_note": "Single product; battery and Tigo items on the page are optional add-ons, none selected.",
   "price": 3999.99,
   "list_price": 4898.0,
   "cart_total": 3999.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: \"$4,898.00 $3,999.99 ADD TO CART SKU: 1511104\", \"Current Stock:\" blank, page's availability tag \"instock\"; \"Out of Stock\" appears once, on the related product \"BSB 70A AC Circuit Breaker\"; cart: \"EG4 18kPV Hybrid Inverter $3,999.99\", \"Subtotal: $3,999.99\", no discounts (removed afterwards). No shipping wording for the item on the page.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The buy box has a working ADD TO CART and the cart took one unit at $3,999.99, so it is in stock. The \"Out Of Stock\" the script stumbled on is the button of a related product, the BSB 70A AC Circuit Breaker. (Haiku's quoted \"LIMITED STOCK\" is also a related product's badge, on the refurbished 18kPV, but its status is right.)",
   "read_at": "2026-12-31T06:06:15Z"
  },
  {
   "slug": "eg4-flexboss21",
   "page_product": "FlexBOSS21 Hybrid Inverter | USA Built (SKU 1526018-NF)",
   "identity": "match",
   "identity_note": "Single product; GridBOSS and Tigo items on the page are optional add-ons, none selected.",
   "price": 3599.99,
   "list_price": 4199.0,
   "cart_total": 3599.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: \"$4,199.00 $3,599.99 ADD TO CART SKU: 1526018-NF\", \"Current Stock:\" blank, page's availability tag \"instock\"; \"Out of Stock\" appears once, on the related product \"EG4 FlexBOSS21 Hybrid Inverter & OutBack EnergyCell 5 ESS Bundle {BNDL-OB003}\"; cart: \"FlexBOSS21 Hybrid Inverter | USA Built $3,599.99\", \"Subtotal: $3,599.99\", no automatic discount (removed afterwards). No shipping wording for the item on the page.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The buy box has a working ADD TO CART and the cart took one unit at $3,599.99, so it is in stock. The \"Out Of Stock\" the script read belongs to a related product, the FlexBOSS21 & OutBack EnergyCell 5 bundle. The cart took no automatic discount today, so the record's $3,419.99 did not appear.",
   "read_at": "2026-12-31T06:06:50Z"
  },
  {
   "slug": "eksa-e900wt",
   "page_product": "EKSA® E900WT 3D Stereo Sound Wireless Gaming Headset",
   "identity": "match",
   "identity_note": "Single default variant.",
   "price": 39.99,
   "list_price": null,
   "cart_total": 39.99,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "✨ FREE SHIPPING on Orders Over $45"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": "up to 20% off selected headsets",
    "start": "2026-12-11",
    "end": "2027-01-03",
    "url": null,
    "announced": false,
    "evidence": "Top banner: \"Holiday Sale: Dec 11-Jan 3(PST). Enjoy up to 20% off selected headsets!\""
   },
   "evidence": "page: \"$39.99 USD\", \"ADD TO CART\", \"BUY IT NOW\", \"Availability : In Stock\"; .js: price 3999, compare_at null, available true; cart: 1 unit, total 3999 USD, no discounts (removed afterwards). The page also shows \"Coupon: Apply 15% coupon\", which the shopper must click, so it is not listed as automatic (not clicked).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page says \"Availability : In Stock\" with ADD TO CART at $39.99 USD, .js says available and the cart took one unit at $39.99, as the script said. Haiku's page load was rate limited (HTTP 429), so it had no answer.",
   "read_at": "2026-12-31T06:08:30Z"
  }
 ]
}
```
