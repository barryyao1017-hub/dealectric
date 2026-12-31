```json
{
 "items": [
  {
   "slug": "bluetti-b500k-trolley-2",
   "page_product": "B500K (with P090A) + CA90 Cable, 5,120Wh (Apex Series tab selected)",
   "identity": "different_variant",
   "identity_note": "The URL's variant 47914967826651 still exists in .js as 'B500K + Foldable Trolley 2', but the rendered page opens on 'B500K (with P090A) + CA90 Cable' (variant 47893756903643), and none of the three tabs (Apex Series, AC300/200L, AC500) offers a trolley kit. The page says of the Foldable Trolley 2: 'Note: Sold separately.' The trolley kit can only be carted by its variant id.",
   "price": 2099.0,
   "list_price": null,
   "cart_total": 2099.0,
   "auto_discounts": [],
   "availability": "unclear",
   "ship_words": [
    "🚚2–5 Business Days Delivery",
    "*CA90 Cable: Expected to ship in late January. (on the B500K (with P090A) + CA90 Cable card, not a trolley kit card)"
   ],
   "ships_text": null,
   "ships_date": null,
   "waiting_item": null,
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: title 'B500K + Foldable Trolley 2 - BLUETTI US' but heading and only Apex card 'B500K (with P090A) + CA90 Cable' US$2,099.00, no crossed-out price, '*CA90 Cable: Expected to ship in late January.'; .js: 'B500K + Foldable Trolley 2' 209900, compare_at 209900, available true; .js main image, also the cart line image, shows the battery, the trolley and a cable labelled CA90 (alt text '...with foldable trolley and CA90 accessory'), while the second image shows no cable; cart: 'B500K + Foldable Trolley 2' x1, 2099.00, no discount, removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status"
    ],
    "script": []
   },
   "why": "The store takes the trolley kit in the cart at $2,099.00 (.js available true), but the page's buy box sells only the B500K + CA90 cable set and gives no ship note for the trolley kit, so 'unknown' is right. Haiku took .js and the cart as 'now' and missed the late-January CA90 notice, which appears once the option cards load on scrolling; the trolley kit's own main image includes a CA90, so it may wait for that cable too, but the store does not say so in words.",
   "read_at": "2026-12-31T05:42:52Z"
  },
  {
   "slug": "bluetti-elite-100-v2-100w-solar-kit",
   "page_product": "Elite 100 V2+100W Solar",
   "identity": "match",
   "identity_note": "The page opens on this kit (variant 47048300232923, the only variant in .js).",
   "price": 749.0,
   "list_price": null,
   "cart_total": 749.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "The Elite 100 V2 is expected to begin shipping on Jan. 20 for orders placed on or after Dec. 22 (PST).",
    "*Solar Charging Cable ships in mid-January.",
    "*100W Solar Panel ships on January 29.",
    "2–5 Business Days Delivery (Except for pre-sale products)"
   ],
   "ships_text": "Jan 29",
   "ships_date": "2027-01-29",
   "waiting_item": "the 100 W solar panel",
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: card 'Elite 100 V2+100W Solar' US$749.00, no crossed-out price, with '*Solar Charging Cable ships in mid-January.' and '*100W Solar Panel ships on January 29.' under it; banner 'The Elite 100 V2 is expected to begin shipping on Jan. 20 for orders placed on or after Dec. 22 (PST).'; main Buy Now enabled; the two 'Out of Stock' buttons are in the Compare Models table (Elite 100 V2 and AC180 at US$0.00), not the buy box; .js: 74900, compare_at 74900, available true; cart: x1 749.00, no discount, removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The listed URL loads and sells the kit; its own card says the 100W panel ships on January 29, the last part to ship, and the cart takes it at $749.00. Haiku opened a different address (/products/elite-100-v2-100w-solar instead of /products/elite-100-v2-100w) and reported that address's 404.",
   "read_at": "2026-12-31T05:43:21Z"
  },
  {
   "slug": "bluetti-elite-200-mini-200w-solar-kit",
   "page_product": "Elite 200 mini + 200W",
   "identity": "match",
   "identity_note": "The page opens on this kit (variant 51406427881691, the only variant in .js).",
   "price": 1199.0,
   "list_price": null,
   "cart_total": 1199.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "Orders placed on or after Dec. 13 (PST): Ships starting Jan. 18 (in order of purchase).",
    "*200W panel ships from 1.25",
    "Each unit will be delivered separately."
   ],
   "ships_text": "Jan 25",
   "ships_date": "2027-01-25",
   "waiting_item": "the 200 W solar panel",
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: card 'Elite 200 mini + 200W' US$1,199.00, no crossed-out price, with '*200W panel ships from 1.25' under it; banner 'Orders placed on or after Dec. 13 (PST): Ships starting Jan. 18 (in order of purchase).'; Buy Now enabled; .js: 119900, compare_at 119900, available true; cart: x1 1199.00, no discount, removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "ships"
    ],
    "script": []
   },
   "why": "The kit's own card says '*200W panel ships from 1.25' (January 25), later than the station's Jan. 18, and a kit ships with its last part. Haiku quoted only the station banner; the card's note appears once the option cards load on scrolling.",
   "read_at": "2026-12-31T05:43:49Z"
  },
  {
   "slug": "bluetti-elite-200-mini-2x200w-solar-kit",
   "page_product": "Elite 200 mini + 2 × 200W",
   "identity": "match",
   "identity_note": "The page opens on this kit (variant 51406431125723, the only variant in .js).",
   "price": 1549.0,
   "list_price": null,
   "cart_total": 1549.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "Orders placed on or after Dec. 13 (PST): Ships starting Jan. 18 (in order of purchase).",
    "*200W panel ships from 1.25",
    "Each unit will be delivered separately."
   ],
   "ships_text": "Jan 25",
   "ships_date": "2027-01-25",
   "waiting_item": "the two 200 W solar panels",
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: card 'Elite 200 mini + 2 × 200W' US$1,549.00, no crossed-out price, with '*200W panel ships from 1.25' under it; banner 'Orders placed on or after Dec. 13 (PST): Ships starting Jan. 18 (in order of purchase).'; Buy Now enabled; .js: 154900, compare_at 154900, available true; cart: x1 1549.00, no discount, removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "ships"
    ],
    "script": []
   },
   "why": "The kit's own card says '*200W panel ships from 1.25' (January 25), later than the station's Jan. 18, and a kit ships with its last part. Haiku quoted only the station banner; the card's note appears once the option cards load on scrolling.",
   "read_at": "2026-12-31T05:44:16Z"
  },
  {
   "slug": "bluetti-pioneer-na-100w-solar-kit",
   "page_product": "Pioneer Na+100W",
   "identity": "match",
   "identity_note": "The page opens on this kit (variant 47699993657563, the only variant in .js).",
   "price": 899.0,
   "list_price": null,
   "cart_total": 899.0,
   "auto_discounts": [],
   "availability": "ships_later",
   "ship_words": [
    "*100W Solar Panel ships on January 29.",
    "2–5 Business Days Delivery (Except for pre-sale products)",
    "Each unit will be delivered separately."
   ],
   "ships_text": "Jan 29",
   "ships_date": "2027-01-29",
   "waiting_item": "the 100 W solar panel",
   "usd_us_store": true,
   "store_sale": null,
   "evidence": "page: card 'Pioneer Na+100W' US$899.00 with '*100W Solar Panel ships on January 29.' under it; no crossed-out price on this card (the crossed-out US$899.00 belongs to the station alone at US$699.00); Buy Now enabled; .js: 89900, compare_at 89900, available true; cart: x1 899.00, no discount, removed.",
   "winner": "script",
   "wrong": {
    "haiku": [
     "status",
     "ships"
    ],
    "script": []
   },
   "why": "The kit's own card says '*100W Solar Panel ships on January 29.', so the kit ships later even though the station has no wait notice. Haiku relied on the general '2–5 Business Days Delivery (Except for pre-sale products)' line and missed the card's note, which appears once the option cards load on scrolling.",
   "read_at": "2026-12-31T05:44:44Z"
  }
 ]
}
```
