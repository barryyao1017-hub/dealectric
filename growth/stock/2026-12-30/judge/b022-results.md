```json
{
 "items": [
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "bambu-lab-x2d-2",
   "page_product": "Bambu Lab X2D, variant X2D (printer only) selected",
   "identity": "match",
   "identity_note": "The URL's id opens on the X2D variant; X2D AMS Combo is the other choice.",
   "price": 599.0,
   "list_price": 649.0,
   "cart_total": null,
   "availability": "sold_out",
   "ship_words": [
    "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
   ],
   "store_sale": {
    "name": "Holiday Sale",
    "headline": "Holiday Deals — Christmas Bundles & festive savings!",
    "start": null,
    "end": null,
    "url": "https://us.store.bambulab.com/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "top banner: \"🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>\"; menu: \"🎁 Holiday Sale\""
   },
   "evidence": "page: \"$599.00 USD\", \"Typical Price: $649.00 USD\" (struck through in the page's price data); buy bar once fully loaded: \"sold out\" (button disabled) beside \"Notify Me When Available\"; page data for sku 720069852747550724: isSoldOut true, outOfStockMsg \"sold out\", schema.org OutOfStock; not carted because sold out. The 1-3 business days line is the page's generic Order Info text.",
   "read_at": "2026-12-31T05:24:52Z",
   "winner": "neither",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": [
     "status"
    ]
   },
   "why": "The X2D is sold out: the loaded page's buy bar has a disabled \"sold out\" button and \"Notify Me When Available\", and the page data says isSoldOut true / OutOfStock for this sku. Before the page finishes loading, the bar shows a placeholder \"Add to Cart\" that does nothing when clicked, which fits Haiku's \"now\" and its empty cart; the script answered unknown over a \"Backorder\" button that belongs to the X2D AMS Combo."
  },
  {
   "auto_discounts": [],
   "ships_text": "Jan 20",
   "ships_date": "2027-01-20",
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "bambu-lab-x2d-ams-combo",
   "page_product": "Bambu Lab X2D, variant X2D AMS Combo selected",
   "identity": "match",
   "identity_note": "The URL's id opens on the X2D AMS Combo variant.",
   "price": 799.0,
   "list_price": 899.0,
   "cart_total": 799.0,
   "availability": "ships_later",
   "ship_words": [
    "ETD: Ship around January 20, 2027",
    "Backorder",
    "Ship around January 20, 2027",
    "Order will be shipped out from the US warehouse within 1-3 business days once it is processed."
   ],
   "store_sale": {
    "name": "Holiday Sale",
    "headline": "Holiday Deals — Christmas Bundles & festive savings!",
    "start": null,
    "end": null,
    "url": "https://us.store.bambulab.com/pages/christmas-new-year-sale",
    "announced": false,
    "evidence": "top banner: \"🎄Holiday Deals — Christmas Bundles & festive savings! Shop Now >>\"; menu: \"🎁 Holiday Sale\""
   },
   "evidence": "page: \"$799.00 USD\", \"Typical Price: $899.00 USD\"; buy bar: \"ETD: Ship around January 20, 2027\" with \"Add to Cart\" and \"Backorder\"; cart (No Filaments, No Accessories chosen): \"Backorder / Ship around January 20, 2027 / Bambu Lab X2D / X2D AMS Combo / $799.00\", \"Total: $799.00\"; removed, cart empty. Not a Shopify page.",
   "read_at": "2026-12-31T05:24:52Z",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The combo is orderable on backorder: the buy bar says \"ETD: Ship around January 20, 2027\" with a \"Backorder\" button, and the cart line repeats \"Backorder / Ship around January 20, 2027\" at $799.00. Haiku's cart stayed empty most likely because Add to Cart is refused until \"No Filaments\" (or a filament) is picked (\"Please select whether you need Must-Have Filaments or not?\"), and it quoted only the generic 1-3 business days line."
  },
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "bandolier-palmer-magnet-duet-clear-silver-gold-or-pewter",
   "page_product": "Palmer Magnet Duet Crossbody Phone Case - Clear/Silver, No Wallet; no phone size preselected",
   "identity": "match",
   "identity_note": "The page sells Clear/Silver and links Clear/Pewter as its own page; no Gold link seen. Opens on \"Select size\". In stock: iPhone 18 Pro Max, 18 Pro, 17 Pro Max, 17 Pro, 17, 16 Pro Max, 16 Pro. Sold out: iPhone 16, 15 Pro Max, 15 Pro.",
   "price": 83.3,
   "list_price": 98.0,
   "cart_total": 83.3,
   "availability": "in_stock",
   "ship_words": [
    "Orders can take up to 48 business hours to be processed and shipped."
   ],
   "store_sale": {
    "name": "End of Year Sale",
    "headline": "Up To 50% Off Sitewide",
    "start": null,
    "end": null,
    "url": "https://www.bandolierstyle.com/collections/end-of-year-sale-2026",
    "announced": false,
    "evidence": "top banner: \"Up To 50% Off Sitewide\" / \"Unlock FREE Gifts $125 Leopard Tote $150 Free Shipping $175 Belinda Wristlet\"; menu: \"End of Year Sale\""
   },
   "evidence": "page: \"$98.00\" / \"$83.30\", \"Final Sale\", \"No Wallet - $83.30\", \"ADD TO CART\" enabled once a size is picked; .js: 8330, compare_at 9800, 7 of 10 sizes available; cart: \"Palmer Magnet Duet in Clear/Silver\", iPhone 18 Pro Max, 8330, no discounts; removed, cart empty. Shipping + Returns tab: \"up to 48 business hours to be processed and shipped\".",
   "read_at": "2026-12-31T05:30:14Z",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "It is in stock: with each available size selected the button says \"ADD TO CART\", and the cart took one at $83.30 with no pre-order note. Haiku's \"Pre-Order / Estimated Shipping Date:\" is a hidden template block (class \"hidden\", display none, blank date) that stayed hidden for all 10 sizes."
  },
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "bandolier-rae-magnet-duet-wallet-black-gold",
   "page_product": "Rae Magnet Duet Wallet Crossbody Phone Case - Black/Gold; no phone size preselected",
   "identity": "match",
   "identity_note": "Opens on \"Select size\". In stock: iPhone 18 Pro Max, 18 Pro, 17 Pro Max, 17 Pro, 16 Pro Max, 16 Pro, 15 Pro Max. Sold out: iPhone 16 (and 14 Pro Max, 13 Pro Max, which are in .js but not in the size list).",
   "price": 159.6,
   "list_price": 168.0,
   "cart_total": 159.6,
   "availability": "in_stock",
   "ship_words": [
    "Orders can take up to 48 business hours to be processed and shipped."
   ],
   "store_sale": {
    "name": "End of Year Sale",
    "headline": "Up To 50% Off Sitewide",
    "start": null,
    "end": null,
    "url": "https://www.bandolierstyle.com/collections/end-of-year-sale-2026",
    "announced": false,
    "evidence": "top banner: \"Up To 50% Off Sitewide\" / \"Unlock FREE Gifts $125 Leopard Tote $150 Free Shipping $175 Belinda Wristlet\"; menu: \"End of Year Sale\""
   },
   "evidence": "page: \"$168.00\" / \"$159.60\", \"ADD TO CART\" enabled once a size is picked; .js: 15960, compare_at 16800, 7 of 10 sizes available; cart: \"Rae Magnet Duet in Black/Gold\", iPhone 18 Pro Max, 15960, no discounts, no gift line; removed, cart empty. Shipping + Returns tab: \"up to 48 business hours to be processed and shipped\".",
   "read_at": "2026-12-31T05:30:14Z",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "It is in stock: with each available size selected the button says \"ADD TO CART\", and the cart took one at $159.60 with no pre-order note. Haiku's \"Pre-Order / Estimated Shipping Date:\" is a hidden template block (class \"hidden\", display none, blank date) that stayed hidden for all 8 listed sizes."
  },
  {
   "auto_discounts": [],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "slug": "baseus-bowie-mc2-nc",
   "page_product": "Baseus Bowie MC2 NC Open-Ear True Wireless Earbuds, Black selected",
   "identity": "match",
   "identity_note": "The variant URL opens on Black; White is the other colour, also sold out.",
   "price": 129.99,
   "list_price": null,
   "cart_total": null,
   "availability": "sold_out",
   "ship_words": [],
   "store_sale": {
    "name": "Christmas Sale",
    "headline": "Up to 50% off",
    "start": null,
    "end": null,
    "url": "https://www.baseus.com/pages/christmas-sale-2026",
    "announced": false,
    "evidence": "top banner: \"Christmas Sale | Up to 50% off\""
   },
   "evidence": "page: \"Sale price $129.99 USD\", \"SOLD OUT\", main button \"NOTIFY ME WHEN AVAILABLE\" (disabled); .js: Black 67878820282445, 12999, compare_at 12999 (same as the price, so no list price), available false; not carted because sold out.",
   "read_at": "2026-12-31T05:28:12Z",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The page loaded for me and shows \"SOLD OUT\" with \"NOTIFY ME WHEN AVAILABLE\"; .js has Black available false. Haiku could not open the store (its connection failed with a tunnel error), so its \"unknown\" was a failed read, not something the store shows."
  }
 ]
}
```
