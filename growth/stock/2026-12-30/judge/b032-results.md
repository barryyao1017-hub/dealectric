```json
{
 "items": [
  {
   "slug": "bluetti-pioneer-na-200w-solar-kit",
   "page_product": "Pioneer Na+200W (BLUETTI Pioneer Na power station, 1,500 W / 900 Wh, plus a 200 W solar panel)",
   "identity": "match",
   "identity_note": "The URL opens on the Pioneer Na+200W kit, a single-variant product; its card is one of the choices under Select Options.",
   "price": 1099.0,
   "list_price": null,
   "cart_total": 1099.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "*200W panel ships from 1.25",
    "2–5 Business Days Delivery (Except for pre-sale products)",
    "Each unit will be delivered separately."
   ],
   "ships_text": "Jan 25",
   "ships_date": "2027-01-25",
   "waiting_item": "the 200 W solar panel",
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: kit card 'Pioneer Na+200W US$1,099.00', no crossed-out price; with the card selected it shows '1,500W | 900Wh | Sodium-ion' and '*200W panel ships from 1.25' (visible, red). .js: price 109900, compare_at 109900 (equal, so no list price), available true. cart: 1 unit, total 109900 USD, total_discount 0, then cleared. 'Sign up now for 5% off your first order!' is in the footer and needs a sign-up, so it is not listed as automatic.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The kit's own card on the rendered page says '*200W panel ships from 1.25', so the kit's last part ships Jan 25, 2027; the store takes the order now. Haiku missed the note, which appears only once the kit's card is selected/expanded (it was absent from one of my page loads too), and went by the general '2–5 Business Days Delivery (Except for pre-sale products)' line.",
   "read_at": "2026-12-31T05:40:37Z"
  },
  {
   "slug": "bluetti-pioneer-na-350w-solar-kit",
   "page_product": "Pioneer Na+350W (BLUETTI Pioneer Na power station, 1,500 W / 900 Wh, plus a 350 W solar panel)",
   "identity": "match",
   "identity_note": "The URL opens on the Pioneer Na+350W kit, a single-variant product; its card is one of the choices under Select Options.",
   "price": 1299.0,
   "list_price": null,
   "cart_total": 1299.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "*350W Panel ships on 1.20",
    "2–5 Business Days Delivery (Except for pre-sale products)",
    "Each unit will be delivered separately."
   ],
   "ships_text": "Jan 20",
   "ships_date": "2027-01-20",
   "waiting_item": "the 350 W solar panel",
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: kit card 'Pioneer Na+350W US$1,299.00', no crossed-out price; with the card selected it shows '1,500W | 900Wh | Sodium-ion' and '*350W Panel ships on 1.20' (visible, red). .js: price 129900, compare_at 129900 (equal, so no list price), available true. cart: 1 unit, total 129900 USD, total_discount 0, then cleared. 'Sign up now for 5% off your first order!' is in the footer and needs a sign-up, so it is not listed as automatic.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The kit's own card on the rendered page says '*350W Panel ships on 1.20', so the kit's last part ships Jan 20, 2027; the store takes the order now. Haiku missed the note, which appears only once the kit's card is selected/expanded (it was absent from one of my page loads too), and went by the general '2–5 Business Days Delivery (Except for pre-sale products)' line.",
   "read_at": "2026-12-31T05:41:06Z"
  },
  {
   "slug": "bluetti-solar-charging-cable-mc4-to-dc7909",
   "page_product": "Solar Charging Cable (MC4 to DC7909)",
   "identity": "match",
   "identity_note": "Single variant (Default Title).",
   "price": 19.9,
   "list_price": null,
   "cart_total": 19.9,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free Local Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: 'US$19.90', main buy-box 'Add to cart' and 'Buy Now' visible and not disabled, no crossed-out price. .js: price 1990, compare_at 1990, available true. cart: 1 unit, total 1990 USD, total_discount 0, then cleared. Leftover banner ignored: 'We are so sorry that B300 will be postponed to 2022 ... The Rest Orders: Will ship by February 19th'.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The main buy box has live Add to cart and Buy Now buttons, .js says available and the cart took one unit at $19.90, so it is in stock. The script gave 'unknown' because of the B300 order-number banner, which is a 2021 leftover about another product.",
   "read_at": "2026-12-31T05:51:47Z"
  },
  {
   "slug": "bluetti-solar-charging-cable-mc4-xt60-20a",
   "page_product": "Solar Charging Cable (20A MC4 to XT60)",
   "identity": "match",
   "identity_note": "Single variant (Default Title).",
   "price": 29.0,
   "list_price": null,
   "cart_total": null,
   "auto_discounts": [],
   "availability": "sold_out",
   "ship_words": [
    "Free Local Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: 'US$29.00', main buy-box status 'Out of Stock' and a disabled 'Out of Stock' button, no crossed-out price; the Add to cart / Buy Now pair in the bottom bar is not the main button. .js: price 2900, compare_at 2900, available false. cart: skipped, sold out. The page source also carries 'The solar charging cable is currently out of stock and will arrive in mid-to-late September' (not visible in the rendered buy box, and past). Leftover banner ignored: 'We are so sorry that B300 will be postponed to 2022 ... The Rest Orders: Will ship by February 19th'.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The rendered page shows 'Out of Stock' on the disabled main button and .js says available false, so it is sold out. Haiku's browser stayed at about:blank, so it read nothing and answered 'unknown'.",
   "read_at": "2026-12-31T05:52:08Z"
  },
  {
   "slug": "bluetti-solar-extension-cable-mc4-30a",
   "page_product": "BLUETTI Solar Extension Cable, 16.4 ft (5M) MC4 selected",
   "identity": "match",
   "identity_note": "Opens on 16.4 ft (5M) MC4, $59.00, available. The other length, 32.8 ft (10M) MC4, $79.00, is sold out (.js available false).",
   "price": 59.0,
   "list_price": null,
   "cart_total": 59.0,
   "auto_discounts": [],
   "availability": "in_stock",
   "ship_words": [
    "Free Local Shipping"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: 'US$59.00' with 16.4 ft (5M) selected, main buy-box 'Add to cart' and 'Buy Now' visible and not disabled, no crossed-out price; 'Max Current: 30 A'. .js: 5M price 5900, compare_at 5900, available true; 10M price 7900, compare_at 7900, available false. cart: 1 x 5M, total 5900 USD, total_discount 0, then cleared. The page source also carries 'The solar charging cable is currently out of stock and will arrive in mid-to-late September' (not visible in the rendered buy box, and past). Leftover banner ignored: 'We are so sorry that B300 will be postponed to 2022 ... The Rest Orders: Will ship by February 19th'.",
   "winner": "haiku",
   "wrong": {
    "haiku": [],
    "script": [
     "status"
    ]
   },
   "why": "The page opens on the 5 m cable with live Add to cart and Buy Now buttons, .js says it is available and the cart took one at $59.00, so it is in stock (only the 10 m length is sold out). The script gave 'unknown' because of the leftover B300 order-number banner and because no length was named.",
   "read_at": "2026-12-31T05:52:31Z"
  }
 ]
}
```
