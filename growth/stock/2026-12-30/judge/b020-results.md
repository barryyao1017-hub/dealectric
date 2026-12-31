```json
{
 "items": [
  {
   "slug": "bambu-lab-a1-mini-combo",
   "page_product": "Bambu Lab A1 mini 3D Printer, A1 mini Combo selected",
   "identity": "match",
   "identity_note": "The page opens on the plain A1 mini ($199.00); the A1 mini Combo is the second option and can be selected.",
   "price": 299.0,
   "list_price": 329.0,
   "cart_total": 299.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "ETD: Ship around January 25, 2027",
    "Backorder",
    "Cart: Backorder / Ship around January 25, 2027",
    "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
   ],
   "ships_text": "Jan 25",
   "ships_date": "2027-01-25",
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": {
    "name": "Holiday Sale",
    "headline": "Christmas Bundles & festive savings!",
    "start": null,
    "end": null,
    "url": "https://us.store.bambulab.com/en/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "Top banner: \"🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>\"; menu link: \"🎁 Holiday Sale\""
   },
   "evidence": "Page with A1 mini Combo selected: \"$299.00 USD / Typical Price: $329.00 USD\"; buy bar: \"ETD: Ship around January 25, 2027 ... Add to Cart / Backorder\". Page data for the Combo: price 329, discountPrice 299, isSoldOut false, cta Backorder, hitEtd 1800889200000 (Jan 25, 2027). Cart: \"Backorder / Ship around January 25, 2027 / A1 mini Combo / $299.00\", \"Total: $299.00\"; removed afterwards. Region \"United States\".",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": [
     "ships"
    ]
   },
   "why": "With the Combo selected, the buy bar and the cart both say Backorder, ship around January 25, 2027, at $299.00. The script was right that it is orderable and ships later, but its January 14 is the date of the plain A1 mini the page opens on. Haiku gave no status or date because the option did not respond; the page needs up to a minute to become clickable.",
   "read_at": "2026-12-31T05:32:00Z"
  },
  {
   "slug": "bambu-lab-ams-2-pro-x2d",
   "page_product": "Bambu Lab AMS 2 Pro - Automatic Material System, X2D / Connect 1 or 2 AMS 2 Pro unit(s)",
   "identity": "match",
   "identity_note": "The link opens on the X2D option, 1 or 2 units.",
   "price": 229.0,
   "list_price": 299.0,
   "cart_total": 229.0,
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
    "url": "https://us.store.bambulab.com/en/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "Top banner: \"🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>\"; menu link: \"🎁 Holiday Sale\""
   },
   "evidence": "Page: \"$229.00 USD / Typical Price: $299.00 USD\"; buttons \"Add to Cart\" and \"Buy Now\" enabled. Page data for the X2D option: isSoldOut false, no backorder entry. Cart: \"X2D / Connect 1 or 2 AMS 2 Pro unit(s) / $229.00\", \"Total: $229.00\"; removed afterwards. Region \"United States\".",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "Add to Cart and Buy Now are enabled, the page data marks every option as not sold out, and the cart took the X2D option at $229.00 with no backorder note. The script's \"Sold Out\" is not in the page's visible text; I found those words only among the unused interface labels in the page source, which may be what it picked up.",
   "read_at": "2026-12-31T05:36:00Z"
  },
  {
   "slug": "bambu-lab-h2d-ams-combo",
   "page_product": "Bambu Lab H2D, H2D AMS Combo / Standard (AMS 2 Pro included)",
   "identity": "match",
   "identity_note": "The link opens on H2D AMS Combo, Standard.",
   "price": 1649.0,
   "list_price": 1749.0,
   "cart_total": 1649.0,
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
    "url": "https://us.store.bambulab.com/en/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "Top banner: \"🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>\"; menu link: \"🎁 Holiday Sale\""
   },
   "evidence": "Page: \"H2D AMS Combo / $1,649.00 USD / Typical Price: $1,749.00 USD\", \"AMS 2 Pro included.\"; buttons \"Add to Cart\" and \"Buy Now\" enabled. Page data for this option: isSoldOut false, no backorder entry. Cart: \"H2D AMS Combo / Standard / $1,649.00\", \"Total: $1,649.00\"; removed afterwards. Region \"United States\".",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page opens with H2D AMS Combo, Standard selected at $1,649.00, Add to Cart and Buy Now are enabled, and the cart took it with no backorder note; only the two Laser Full Combo options are on backorder. Haiku could not tie the price and stock to this option because its clicks and cart add did not register.",
   "read_at": "2026-12-31T05:41:00Z"
  },
  {
   "slug": "bambu-lab-h2s",
   "page_product": "Bambu Lab H2S, H2S selected",
   "identity": "match",
   "identity_note": "The page opens on the H2S AMS Combo ($1,299.00); the plain H2S is the third option and can be selected.",
   "price": 1099.0,
   "list_price": 1199.0,
   "cart_total": 1099.0,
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
    "url": "https://us.store.bambulab.com/en/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "Top banner: \"🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>\"; menu link: \"🎁 Holiday Sale\""
   },
   "evidence": "Page: \"H2S / $1,099.00 USD / Typical Price: $1,199.00 USD\"; with H2S selected, \"Add to Cart\" and \"Buy Now\" enabled. Page data for H2S: price 1199, discountPrice 1099, isSoldOut false, no backorder entry. Cart: \"Bambu Lab H2S / H2S / $1,099.00\", \"Total: $1,099.00\"; removed afterwards. Region \"United States\".",
   "winner": "script",
   "wrong": {
    "haiku": [
     "price"
    ],
    "script": []
   },
   "why": "The plain H2S is $1,099.00 (typical price $1,199.00) on its option card, in the page data and in the cart. Haiku's $1,299.00 and $1,399.00 belong to the H2S AMS Combo, which the page opens on.",
   "read_at": "2026-12-31T05:44:00Z"
  },
  {
   "slug": "bambu-lab-h3c-combo",
   "page_product": "Bambu Lab H3C, Bambu Lab H3C Combo",
   "identity": "match",
   "identity_note": "The link opens on Bambu Lab H3C Combo. Its box list shows eight 0.4mm PrintTools plus one for 2.85mm filament, nine in all.",
   "price": 2499.0,
   "list_price": null,
   "cart_total": 2499.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Order will be shipped out from the US warehouse within 1-3 business days once it is processed.",
    "*Bambu Lab H3C Printer and AMS 3H will be shipped in separate packages and may arrive at different times."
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
    "url": "https://us.store.bambulab.com/en/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "Top banner: \"🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>\"; menu link: \"🎁 Holiday Sale\""
   },
   "evidence": "Page: \"Bambu Lab H3C Combo / $2,499.00 USD\", no crossed-out price; buttons \"Add to Cart\" and \"Buy Now\" enabled. Page data for this option: price 2499, isSoldOut false, no backorder entry. Cart: \"Bambu Lab H3C Combo / $2,499.00\", \"Total: $2,499.00\"; removed afterwards. Region \"United States\".",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The H3C Combo has Add to Cart and Buy Now enabled, and the cart took it at $2,499.00 with no backorder note. The \"Sold Out\" lines that left the script unsure belong to two add-ons, the Crafting & Printing Complete Kit and the PLA Palette CMYKW filament.",
   "read_at": "2026-12-31T05:47:00Z"
  }
 ]
}
```
