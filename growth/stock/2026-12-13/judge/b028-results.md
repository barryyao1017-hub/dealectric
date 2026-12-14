```json
{
  "items": [
    {
      "slug": "bluetti-ac180-2x200w-solar-kit",
      "page_product": "BLUETTI AC180 Solar Portable Power Station | 1,800W 1,152Wh — AC180+2*200W Solar | 1800W,1152Wh,400W Solar Kit",
      "identity": "match",
      "identity_note": "Opens on the AC180 with two 200 W panels, variant 45791800885467.",
      "price": 1232.00,
      "list_price": null,
      "cart_total": 1232.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "AC180 ships from 12.24.",
        "200W and 350W Solar Panel ships from 1.20.",
        "All others ship as normal."
      ],
      "ships_text": "Jan 20",
      "ships_date": "2027-01-20",
      "waiting_item": "the two 200 W solar panels",
      "usd_us_store": true,
      "evidence": "BLUETTI US page: “AC180+2*200W Solar | 1800W,1152Wh,400W Solar Kit”, “US$1,232.00”, “Add to cart”, “AC180 ships from 12.24.” and “200W and 350W Solar Panel ships from 1.20.” .js: available true, price and compare_at_price both 123200. Cart: quantity 1, USD total_price 123200, total_discount 0. Removal: item_count 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The US buy box takes orders and shows the AC180 shipping December 24 and the panels January 20, 2027, so the script’s delayed status and last ship date match. Haiku could not verify the visible notices.",
      "read_at": "2026-12-13T10:42:12Z"
    },
    {
      "slug": "bluetti-ac70",
      "page_product": "BLUETTI AC70 Portable Power Station | 1,000W 768Wh — AC70 | 768Wh Portable Power",
      "identity": "match",
      "identity_note": "Opens on the single AC70, variant 46848026804443. The two-pack is a separate option.",
      "price": 359.00,
      "list_price": null,
      "cart_total": null,
      "auto_discounts": [],
      "availability": "sold_out",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "BLUETTI US page: selected “AC70 | 768Wh Portable Power”, “US$359.00”, separate “AC70 × 2” at “$718.00”. The page displays “Add to cart”, but .js shows available false for the single AC70 and all other variants, so cart skipped. Single-unit price and compare_at_price both 35900.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "price"
        ]
      },
      "why": "The US buy box and .js confirm Haiku’s $359 for one AC70. The script’s $718 is the price of the “AC70 × 2” option.",
      "read_at": "2026-12-13T10:42:53Z"
    },
    {
      "slug": "bluetti-apex-200",
      "page_product": "BLUETTI Apex 200 Versatile Power Station — Apex 200",
      "identity": "match",
      "identity_note": "Opens on the standalone Apex 200, variant 50933675655387. The page specifies 3,200 W continuous on its own and up to 3,600 W under supported conditions.",
      "price": 1399.00,
      "list_price": null,
      "cart_total": 1399.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase).",
        "Each unit will be delivered separately."
      ],
      "ships_text": "mid-February",
      "ships_date": "2027-02-15",
      "waiting_item": null,
      "usd_us_store": true,
      "evidence": "BLUETTI US page: “Apex 200”, “US$1,399.00”, “3,200W of continuous AC output on its own”, “Ships starting mid-February (in order of purchase).” .js: “Apex 200”, available true, price and compare_at_price both 139900. Cart: quantity 1, USD total_price 139900, total_discount 0. Removal: item_count 0. “Sign up now for 5% off your first order!” requires signup.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The rendered page says orders from November 24 onward ship starting mid-February, and the cart accepted one station. The script captured that delay and date, while Haiku’s connection failed.",
      "read_at": "2026-12-13T10:46:05Z"
    },
    {
      "slug": "bluetti-apex-200-2-b300k",
      "page_product": "BLUETTI Apex 200 + 2 × B300K",
      "identity": "match",
      "identity_note": "Opens on Apex 200 + 2 × B300K, variant 50988790874331. The selected option shows 8,089.6Wh.",
      "price": 3699.00,
      "list_price": null,
      "cart_total": 3699.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase).",
        "Each unit will be delivered separately.",
        "*B300K ships from 1.20"
      ],
      "ships_text": "mid-February",
      "ships_date": "2027-02-15",
      "waiting_item": "the Apex 200 station",
      "usd_us_store": true,
      "evidence": "US page: “Apex 200 + 2 × B300K”, “US$3,699.00”, “Ships starting mid-February (in order of purchase).” Selected option: “8,089.6Wh | Up to 3,600W | LiFePO₄”, “*B300K ships from 1.20”. .js: available true, price and compare_at_price both 369900. Cart: quantity 1, USD total_price 369900, total_discount 0. Removal: item_count 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status",
          "ships"
        ],
        "script": []
      },
      "why": "The orderable bundle’s selected option gives January 20 for the B300K batteries, while the station notice puts the last shipment in mid-February 2027. The script captured that delay and date, while Haiku could not see the rendered notices.",
      "read_at": "2026-12-13T10:47:35Z"
    },
    {
      "slug": "bluetti-apex-200-200w-solar-kit",
      "page_product": "BLUETTI Apex 200 + 200W",
      "identity": "match",
      "identity_note": "Opens on the Apex 200 with one 200 W solar panel, variant 51037246816475.",
      "price": 1699.00,
      "list_price": null,
      "cart_total": 1699.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "Orders placed on or after Nov. 24 (PST): Ships starting mid-February (in order of purchase).",
        "Each unit will be delivered separately.",
        "*200W panel ships from 1.19"
      ],
      "ships_text": "mid-February",
      "ships_date": "2027-02-15",
      "waiting_item": "the Apex 200 station",
      "usd_us_store": true,
      "evidence": "US page: “Apex 200 + 200W”, “US$1,699.00”, “Ships starting mid-February (in order of purchase).” Selected option: “2,560Wh | 3,200W to 3,600W | 200W Solar Kit”, “*200W panel ships from 1.19”. .js: available true, price and compare_at_price both 169900. Cart: quantity 1, USD total_price 169900, total_discount 0. Removal: item_count 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status",
          "ships"
        ]
      },
      "why": "The cart accepted the kit, and the selected option gives January 19 for the panel while the station ships starting mid-February 2027. Haiku identified the delay and last shipment correctly, while the script encountered a proxy error.",
      "read_at": "2026-12-13T10:48:20Z"
    }
  ]
}
```
