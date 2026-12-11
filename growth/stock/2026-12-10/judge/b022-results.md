```json
{"items": [
 {
  "slug": "bluetti-elite-100-mini-350w-solar-kit",
  "page_product": "BLUETTI Elite 100 mini + 350W (solar generator kit: Elite 100 mini station + 350W solar panel), option 'Elite 100 mini + 350W' selected",
  "identity": "match",
  "identity_note": "URL opens with the 'Elite 100 mini + 350W' option selected (1,004.8Wh | 700W | 350W Solar); .js has this one variant 49212170731739",
  "price": 899.00,
  "list_price": 999.00,
  "cart_total": 899.00,
  "auto_discounts": [],
  "availability": "ships_later",
  "ship_words": [
   "Orders placed on or after Dec. 8 (PST): Ships starting Jan. 11 (in order of purchase).",
   "*350W Panel ships on 1.20",
   "2–5 Business Days Delivery (Except for pre-sale products)"
  ],
  "ships_text": "Jan 20",
  "ships_date": "2027-01-20",
  "waiting_item": "the 350W panel",
  "usd_us_store": true,
  "evidence": "page (rendered, visible): 'US$899.00' with crossed 'US$999.00' and '10% OFF' (the list gap, not a cart discount); banner 'Orders placed on or after Dec. 8 (PST): Ships starting Jan. 11 (in order of purchase).'; selected option card 'Elite 100 mini + 350W ... *350W Panel ships on 1.20'. .js: 'Elite 100 mini + 350W' price 89900, compare_at 99900, available true. cart: add.js 200, /cart.js one line 89900, total 89900, total_discount 0, currency USD; cleared, cart empty.",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status", "ships"]},
  "why": "The page shows two ship notices on this kit: the banner 'Ships starting Jan. 11' for orders from Dec. 8 and, on the selected kit card, '*350W Panel ships on 1.20', so it is orderable now and ships with its last part on Jan 20, as Haiku said. The script never read the store (its excerpt is a browser DNS error); the page loaded normally for me.",
  "read_at": "2026-12-11T06:36:04Z"
 },
 {
  "slug": "bluetti-elite-200-v2",
  "page_product": "BLUETTI Elite 200 V2 Portable Power Station (2,600W, 2,080Wh), option 'BLUETTI Elite 200 V2' (station only) selected",
  "identity": "match",
  "identity_note": "URL opens on the bare station option 'BLUETTI Elite 200 V2' US$949.00; .js has one variant 'Default Title' 46252054544603",
  "price": 949.00,
  "list_price": null,
  "cart_total": 949.00,
  "auto_discounts": [],
  "availability": "ships_later",
  "ship_words": [
   "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST).",
   "2–5 Business Days Delivery (Except for pre-sale products)"
  ],
  "ships_text": "early January",
  "ships_date": "2027-01-05",
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (rendered, visible, shown twice: top bar and under the price): 'The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST).'; buy box 'US$949.00', no crossed figure. .js: 'Default Title' price 94900, compare_at 94900, available true. cart: add.js 200, /cart.js one line 94900, total 94900, total_discount 0, currency USD; cleared, cart empty.",
  "winner": "script",
  "wrong": {"haiku": ["status", "ships"], "script": []},
  "why": "The rendered page carries the station's notice 'expected to ship in early January for orders placed on or after Nov. 17 (PST)' in the top bar and under the price, so it is orderable but ships later (early January), as the script quoted. Haiku read only .js by curl, where 'available true' says nothing about ship dates, and never read the rendered page.",
  "read_at": "2026-12-11T06:36:56Z"
 },
 {
  "slug": "bluetti-elite-200-v2-200w-solar-kit",
  "page_product": "BLUETTI Elite 200 V2 + 200W Solar (Elite 200 V2 station + one 200W solar panel), option 'Elite 200 V2 + 200W Solar' selected",
  "identity": "match",
  "identity_note": "URL opens with the 'Elite 200 V2 + 200W Solar' option selected (2,600W | 2,080Wh | 200W Solar); .js has this one variant 46645791162587",
  "price": 1199.00,
  "list_price": null,
  "cart_total": 1199.00,
  "auto_discounts": [],
  "availability": "ships_later",
  "ship_words": [
   "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST).",
   "*200W panel ships from 1.19",
   "2–5 Business Days Delivery (Except for pre-sale products)"
  ],
  "ships_text": "Jan 19",
  "ships_date": "2027-01-19",
  "waiting_item": "the 200 W panel",
  "usd_us_store": true,
  "evidence": "page (rendered, visible): banner 'The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST).'; selected option card 'Elite 200 V2 + 200W Solar US$1,199.00 ... *200W panel ships from 1.19'; buy box 'US$1,199.00', no crossed figure. .js: 'BLUETTI Elite 200 V2+200W Solar' price 119900, compare_at 119900, available true. cart: add.js 200, /cart.js one line 119900, total 119900, total_discount 0, currency USD; cleared, cart empty.",
  "winner": "neither",
  "wrong": {"haiku": ["ships"], "script": ["status", "ships"]},
  "why": "The page shows the station banner 'expected to ship in early January' and, on the selected kit card, '*200W panel ships from 1.19', so the kit is orderable but ships later and its last part is the 200 W panel on Jan 19. Haiku has the status right but stopped at the station banner and missed the panel footnote (early January instead of Jan 19); the script's 'no ship note on the page' is wrong, both notices are visible.",
  "read_at": "2026-12-11T06:38:07Z"
 },
 {
  "slug": "bluetti-elite-200-v2-2x200w-solar-kit",
  "page_product": "BLUETTI Elite 200 V2 + 2*200W Solar (Elite 200 V2 station + two 200W solar panels), option 'Elite 200 V2+2*200W Solar' selected",
  "identity": "match",
  "identity_note": "URL opens with the 'Elite 200 V2+2*200W Solar' option selected (2,600W | 2,080Wh | 400W Solar); .js has one variant 'Default Title' 46252055363803",
  "price": 1499.00,
  "list_price": null,
  "cart_total": 1499.00,
  "auto_discounts": [],
  "availability": "ships_later",
  "ship_words": [
   "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST).",
   "*200W panel ships from 1.19",
   "2–5 Business Days Delivery (Except for pre-sale products)"
  ],
  "ships_text": "Jan 19",
  "ships_date": "2027-01-19",
  "waiting_item": "the 200 W panels",
  "usd_us_store": true,
  "evidence": "page (rendered, visible): banner 'The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST).'; selected option card 'Elite 200 V2+2*200W Solar US$1,499.00 ... *200W panel ships from 1.19'; buy box 'US$1,499.00', no crossed figure. .js: 'BLUETTI Elite 200 V2+2*200W Solar' price 149900, compare_at 149900, available true. cart: add.js 200, /cart.js one line 149900, total 149900, total_discount 0, currency USD; cleared, cart empty.",
  "winner": "neither",
  "wrong": {"haiku": ["ships"], "script": ["status", "ships"]},
  "why": "The URL opens a normal product page with the kit selected at US$1,499.00, the station banner 'expected to ship in early January' and the kit card's '*200W panel ships from 1.19': orderable, ships later, last part the 200 W panels on Jan 19. Haiku has the status right but took the station banner as the kit's date and missed the panel footnote; the script got a 'There's nothing here' page that the store does not show at this URL today.",
  "read_at": "2026-12-11T06:39:19Z"
 },
 {
  "slug": "bluetti-elite-200-v2-2x350w-solar-kit",
  "page_product": "BLUETTI Elite 200 V2 + 2*350W Solar (Elite 200 V2 station + two 350W solar panels), option 'Elite 200 V2+2*350W Solar' selected",
  "identity": "match",
  "identity_note": "URL opens with the 'Elite 200 V2+2*350W Solar' option selected (2,600W | 2,080Wh | 700W Solar); .js has one variant 'Default Title' 46252055068891",
  "price": 2148.00,
  "list_price": null,
  "cart_total": 2148.00,
  "auto_discounts": [],
  "availability": "ships_later",
  "ship_words": [
   "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST).",
   "*350W Panel ships on 1.20",
   "2–5 Business Days Delivery (Except for pre-sale products)"
  ],
  "ships_text": "Jan 20",
  "ships_date": "2027-01-20",
  "waiting_item": "the 350 W panels",
  "usd_us_store": true,
  "evidence": "page (rendered, visible): banner 'The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST).'; selected option card 'Elite 200 V2+2*350W Solar US$2,148.00 ... *350W Panel ships on 1.20'; buy box 'US$2,148.00', no crossed figure. .js: 'BLUETTI Elite 200 V2+2*350W Solar' price 214800, compare_at 214800, available true. cart: add.js 200, /cart.js one line 214800, total 214800, total_discount 0, currency USD; cleared, cart empty.",
  "winner": "script",
  "wrong": {"haiku": ["ships"], "script": []},
  "why": "The selected kit card carries '*350W Panel ships on 1.20' under the station banner's 'early January', so the kit ships with its last part, the 350 W panels, on Jan 20, as the script said. Haiku quoted only the station banner and missed the panel footnote on the kit's own card.",
  "read_at": "2026-12-11T06:40:29Z"
 }
]}
```
