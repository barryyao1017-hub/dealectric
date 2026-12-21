```json
{
  "items": [
    {
      "slug": "blisslights-sky-lite-evolve",
      "page_product": "Sky Lite Evolve – Green stars",
      "identity": "match",
      "identity_note": "The supplied link opens on Green stars. The only visible purchase link is “Buy on Amazon”.",
      "price": 34.99,
      "list_price": 49.99,
      "cart_total": 34.99,
      "auto_discounts": [
        {
          "label": "SAVE 30%",
          "amount": 15.00,
          "applies_in_cart": false,
          "first_order": false
        }
      ],
      "availability": "unavailable",
      "ship_words": [
        "USA Orders over $50 ship free*"
      ],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Sky Lite Evolve”, “Currently selected: Green stars”, “$49.99 $34.99”, “SAVE 30%”, “Buy on Amazon” and “USA Orders over $50 ship free*”. Shopify .js “Green stars”, available true, price 3499, compare_at_price 4999. Cart “Sky Lite Evolve - Green stars” × 1, USD $34.99, total_discount 0.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": [
          "status"
        ]
      },
      "why": "The US page offers only “Buy on Amazon”, so the script’s “now” misses the lack of a direct store purchase option. Haiku saw that limitation but called it sold out despite Shopify marking Green stars available and accepting one for $34.99.",
      "read_at": "2026-12-20T22:04:40Z"
    },
    {
      "slug": "bluetti-2-b300k-for-apex-300-200",
      "page_product": "2×B300K for Apex 200 & Apex 300 – 5,529.6Wh Expansion Battery",
      "identity": "match",
      "identity_note": "The page opens on the two-battery option for Apex 200 & Apex 300.",
      "price": 2398.00,
      "list_price": null,
      "cart_total": 2398.00,
      "auto_discounts": [],
      "availability": "ships_later",
      "ship_words": [
        "The B300K for Apex 200/Apex 300 is expected to ship on Jan. 20 for orders placed on or after Nov. 19 (PST).",
        "The B300K is expected to ship on Jan. 20 for orders placed on or after Nov. 19 (PST).",
        "*B300K ships from 1.20",
        "2–5 Business Days Delivery (Except for pre-sale products)"
      ],
      "ships_text": "Jan 20",
      "ships_date": "2027-01-20",
      "waiting_item": "B300K",
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “2×B300K for Apex 200 & Apex 300”, “5,529.6Wh Expansion Battery”, “US$2,398.00” and “*B300K ships from 1.20”. Shopify .js “2*B300K for Apex 300/200”, available true, price and compare_at_price 239800, no visible strike-through. Cart “2*B300K for Apex 300/200” × 1, USD $2,398.00, total_discount 0.",
      "winner": "neither",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": [
          "status"
        ]
      },
      "why": "The product section that was blank for Haiku rendered with a Jan. 20 shipping date for orders placed on or after Nov. 19. The script missed this notice and the matching option note, so it treated an orderable battery as shipping now.",
      "read_at": "2026-12-20T22:05:12Z"
    },
    {
      "slug": "bluetti-3-energypro-6k-at1-smart-distribution-panel",
      "page_product": "BLUETTI EnergyPro 6K – 3*EnergyPro 6K + AT1",
      "identity": "match",
      "identity_note": "The URL redirects to /pages/energypro-6k-home-energy-storage-system. “Order Now” opens a picker defaulting to “EnergyPro 6K + AT1”, where I selected “3*EnergyPro 6K + AT1”.",
      "price": 15430.00,
      "list_price": 15430.00,
      "cart_total": 15430.00,
      "auto_discounts": [],
      "availability": "in_stock",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “Choose Your Best Solution”, “3*EnergyPro 6K + AT1”, “Capacity: 23.04 kWh”, “Cash Price” and “US$15,430.00” with the same figure crossed out, plus “Buy Now”. Shopify .js “3*EnergyPro 6K + AT1”, available true, price and compare_at_price 1543000. Cart “3*EnergyPro 6K + AT1 - 3*EnergyPro 6K + AT1” × 1, USD $15,430.00, total_discount 0.",
      "winner": "script",
      "wrong": {
        "haiku": [
          "status"
        ],
        "script": []
      },
      "why": "Haiku missed the kit selector behind “Order Now” on the redirected page. The selected three-unit kit had no shipping delay and the cart accepted one, confirming the script’s stock status, though its $12,779 price differs from the live $15,430.",
      "read_at": "2026-12-20T22:06:03Z"
    },
    {
      "slug": "bluetti-5kwh-rv-kit-2x100w",
      "page_product": "BLUETTI 5kWh RV Kit – base kit with wiring packages",
      "identity": "different_variant",
      "identity_note": "The tab title says “5kWh RV Kit + 2 × 100W”, but the visible picker opens on “5kWh RV Kit” at US$3,999.00 and has no 2 × 100W option. The price and cart total recorded here are for the requested Shopify variant.",
      "price": 4399.00,
      "list_price": null,
      "cart_total": 4399.00,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “5kWh RV Kit”, “US$3,999.00”, “AC/DC Smart Panel | Smart Control Pad | Wiring Packages”. “IN THE BOX” lists “RV5 Power Hub”, “B4810 LiFePO₄ Battery”, “Epanel” and “Epad” with no solar panels. Shopify .js “RV5+B4810+Epanel+Epad+2 × 100W”, available true, price and compare_at_price 439900. Cart “5kWh RV Kit + 2 × 100W - RV5+B4810+Epanel+Epad+2 × 100W” × 1, USD $4,399.00, total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The visible picker and box contents only show the base 5kWh RV Kit, leaving the 2-panel bundle’s storefront availability unconfirmed. The script inferred immediate shipping from the absence of a delay, but only Shopify’s product data and direct cart request confirmed the exact bundle at $4,399.00.",
      "read_at": "2026-12-20T22:06:43Z"
    },
    {
      "slug": "bluetti-5kwh-rv-kit-4x100w",
      "page_product": "BLUETTI 5kWh RV Kit – base kit with wiring packages",
      "identity": "different_variant",
      "identity_note": "The tab title says “5kWh RV Kit + 4 × 100W”, but the visible picker opens on “5kWh RV Kit” at US$3,999.00 and has no 4 × 100W option. The price and cart total recorded here are for the requested Shopify variant.",
      "price": 4699.00,
      "list_price": null,
      "cart_total": 4699.00,
      "auto_discounts": [],
      "availability": "unclear",
      "ship_words": [],
      "ships_text": null,
      "ships_date": null,
      "waiting_item": null,
      "usd_us_store": true,
      "store_sale": null,
      "evidence": "Page “5kWh RV Kit”, “US$3,999.00”, “AC/DC Smart Panel | Smart Control Pad | Wiring Packages”. “IN THE BOX” lists “RV5 Power Hub”, “B4810 LiFePO₄ Battery”, “Epanel” and “Epad” with no solar panels. Shopify .js “RV5+B4810+Epanel+Epad+4 × 100W”, available true, price and compare_at_price 469900. Cart “5kWh RV Kit + 4 × 100W - RV5+B4810+Epanel+Epad+4 × 100W” × 1, USD $4,699.00, total_discount 0.",
      "winner": "haiku",
      "wrong": {
        "haiku": [],
        "script": [
          "status"
        ]
      },
      "why": "The visible picker and box contents only show the base 5kWh RV Kit, leaving the 4-panel bundle’s storefront availability unconfirmed. The script inferred immediate shipping from the absence of a delay, but only Shopify’s product data and direct cart request confirmed the exact bundle at $4,699.00.",
      "read_at": "2026-12-20T22:07:15Z"
    }
  ]
}
```
