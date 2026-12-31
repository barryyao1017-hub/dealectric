```json
{
 "items": [
  {
   "slug": "bluetti-200w-portable-solar-panel",
   "page_product": "BLUETTI 200W Portable Solar Panel, option “200W Solar Panel | 200W” (one panel)",
   "identity": "match",
   "identity_note": "Page opens on the one-panel option; 2-panel ($798.00) and 3-panel ($1,197.00) options are also offered.",
   "price": 399.0,
   "list_price": null,
   "cart_total": 399.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "The 200W Solar Panel is expected to ship on Jan. 25 for orders placed on or after Dec. 14 (PST)."
   ],
   "ships_text": "Jan 25",
   "ships_date": "2027-01-25",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: “US$399.00”, no crossed-out figure visible; visible red line “The 200W Solar Panel is expected to ship on Jan. 25 for orders placed on or after Dec. 14 (PST).”; Add to cart and Buy Now visible and enabled. .js: “200W Solar Panel | 200W” 39900, compare_at 39900, available true. Cart: one unit, total 39900 USD, no discount; removed. Hidden in source, not shown: “expected to ship in late July” and a Spring Sale countdown.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The rendered page shows, above the option picker, that orders placed on or after Dec. 14 are expected to ship Jan. 25, and the cart takes the panel, so it is orderable and ships later, as the script said. Haiku's page did not finish rendering (the tab froze on me twice as well, but read normally when polled early), so it gave no status or date.",
   "read_at": "2026-12-31T05:47:58Z"
  },
  {
   "slug": "bluetti-3-energypro-6k-at1-smart-distribution-panel",
   "page_product": "BLUETTI EnergyPro 6K page; its “Order Now” panel offers “3*EnergyPro 6K + AT1” among 1 to 5 unit systems",
   "identity": "match",
   "identity_note": "The product URL answers 301 to /pages/energypro-6k-home-energy-storage-system. “Order Now” there opens a picker that starts on “EnergyPro 6K + AT1” ($5,860.00); “3*EnergyPro 6K + AT1” can be selected.",
   "price": 15430.0,
   "list_price": null,
   "cart_total": 15430.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page (Order Now panel, 3-unit option selected): “3*EnergyPro 6K + AT1 US$15,430.00”, Buy Now visible and enabled, no shipping or pre-order notice; the struck-through figure beside it is the same US$15,430.00, so no list price. .js: 1543000, compare_at 1543000, available true. Cart: one unit, total 1543000 USD, no discount; removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The 3-unit option is selectable at $15,430.00 with an enabled Buy Now and no ship notice, .js says available and the cart takes it, so the script's “now” is right. Haiku's tab stayed blank and it read nothing; the product URL also redirects to a brand page where the buy path is behind “Order Now”.",
   "read_at": "2026-12-31T05:50:55Z"
  },
  {
   "slug": "bluetti-5kwh-rv-kit-6x100w",
   "page_product": "Page title “5kWh RV Kit + 6 × 100W”, but the buy box shows “5kWh RV Kit” (US$3,999.00, no panels)",
   "identity": "different_variant",
   "identity_note": "The rendered picker offers only 5kWh RV Kit, 10kWh RV Kit, RV5 Power Hub and 5kWh Power Kit; the 6 × 100W kit cannot be picked there, even with ?variant=47637308670171. It exists in this URL's .js as its only variant, and the cart accepts it.",
   "price": 4999.0,
   "list_price": null,
   "cart_total": 4999.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "2–5 Business Days Delivery (Except for pre-sale products)"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: title “5kWh RV Kit + 6 × 100W - BLUETTI US”; buy box “5kWh RV Kit US$3,999.00”; “2–5 Business Days Delivery (Except for pre-sale products)”; no pre-sale label. .js: “RV5+B4810+Epanel+Epad+6 × 100W” 499900, compare_at 499900, available true. Cart: that variant, one unit, total 499900 USD, no discount; removed. The $4,999.00 price is from .js and the cart, not the rendered page.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "For the exact kit, .js says available and the cart takes one at $4,999.00; the page shows 2–5 business day delivery and no pre-sale label, so the script's “now” is right. Haiku got a blank page. Caution: a shopper who opens this page sees only the $3,999.00 kit without panels and has no way to pick the 6 × 100W kit there.",
   "read_at": "2026-12-31T05:49:54Z"
  },
  {
   "slug": "bluetti-ac200l",
   "page_product": "BLUETTI AC200L Portable Power Station, variant “AC200L”",
   "identity": "match",
   "identity_note": "URL, title and .js are the AC200L (its only variant), but the store's page currently renders header and footer only: the main section is empty, with no buy box, price or button.",
   "price": 899.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: title “BLUETTI AC200L Portable Power Station | 2,400W, 2,048Wh - BLUETTI US”; main section has zero height and no text, no buy buttons; the page's structured data says “availability”: “https://schema.org/OutOfStock”. .js: AC200L 89900, compare_at 89900, available false. Store search card: “$899.00 $899.00”. Not carted (sold out).",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The .js marks the only variant available false and the page's own structured data says OutOfStock, so the script's “sold” is right. Haiku described the page correctly (footer but no buy box) and quoted available false, but answered unknown because no visible button confirmed it; the empty page is how the store serves it, not a loading failure.",
   "read_at": "2026-12-31T05:51:14Z"
  },
  {
   "slug": "bluetti-apex-200",
   "page_product": "BLUETTI Apex 200 Versatile Power Station, option “Apex 200” (station alone)",
   "identity": "match",
   "identity_note": "Page opens on the station alone; kits with batteries, panels or Charger 2 are other choices in the picker.",
   "price": 1399.0,
   "list_price": null,
   "cart_total": 1399.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "Orders placed on or after Dec. 14 (PST): Ships starting early March (in order of purchase).",
    "Each unit will be delivered separately."
   ],
   "ships_text": "early March",
   "ships_date": "2027-03-05",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "Page: “Apex 200 US$1,399.00”, no crossed-out figure; “Orders placed on or after Dec. 14 (PST): Ships starting early March (in order of purchase).” shown under the name and again in the buy box; Buy Now enabled. .js: 139900, compare_at 139900, available true. Cart: one unit, total 139900 USD, no discount; removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The buy box says orders placed on or after Dec. 14 ship starting early March, and the cart takes the station at $1,399.00, so it is orderable and ships later, as the script said. Haiku got a blank page and gave no status or date.",
   "read_at": "2026-12-31T05:39:13Z"
  }
 ]
}
```
