# Code cart audit results: a013 (2026-12-19)

All six pairs re-tested by hand in a fresh US/USD browser context (background tab, own context), one unit of the exact
variant, code applied via `/discount/<CODE>`, cart read from `/cart.js` and the cart page, then the same cart with the
code removed, then the cart emptied. Every code was accepted and took the stated percentage off the item alone; no
store took an automatic discount and no add-on line was placed in any cart.

```json
{"items": [
 {"id": "c145", "verdict": "accepted", "code_amount": 12.49, "subtotal": 249.99, "total": 237.50, "auto_total": 249.99,
  "lines": [{"title": "Grandfalls Retractable Pressure Washer G20 - Ordinary Hose", "qty": 1, "price": 249.99}],
  "addons": [],
  "discounts": [{"title": "DEALECTRIC5", "amount": 12.49, "code": true}],
  "matches_terms": true,
  "message": "Cart page: 'DEALECTRIC5 -$12.49', Total $237.50 USD; /cart.js discount_codes [{code: DEALECTRIC5, applicable: true}]",
  "evidence": "giraffetools.com opened in US/USD (Shopify.country US, currency USD). Product has two variants: 'Ordinary Hose' $249.99 (page default, matches the record's $249.99) and 'Ultra-Soft Hose' $242.99 (compare-at $269.99). Added variant 41355674419259 (Ordinary Hose) x1; /cart.js with code: 1 line, original_total 249.99, total 237.50, cart-level discount DEALECTRIC5 5% = 12.49. Without the code: total 249.99, no discount lines. Cart emptied (0 items).",
  "checked_at": "2026-12-19T01:57:45Z"},

 {"id": "c042", "verdict": "accepted", "code_amount": 31.49, "subtotal": 629.99, "total": 598.50, "auto_total": 629.99,
  "lines": [{"title": "Grandfalls Retractable Pressure Washer Pro - Grandfalls Pro", "qty": 1, "price": 629.99}],
  "addons": [],
  "discounts": [{"title": "GTAW40IC", "amount": 31.49, "code": true}],
  "matches_terms": true,
  "message": "Cart page: 'GTAW40IC -$31.49', Total $598.50 USD; /cart.js discount_codes [{code: GTAW40IC, applicable: true}]",
  "evidence": "giraffetools.com in US/USD. Product has two variants: 'Grandfalls Pro' $629.99 (compare-at $699.99; the washer alone) and 'Master Cleaning System' $1,209.97 (a bundle). Added variant 43193546768443 (Grandfalls Pro) x1; /cart.js with code: 1 line, original_total 629.99, total 598.50, cart-level discount GTAW40IC 5% = 31.49. The 'Worry-Free Purchase' line the script saw did NOT appear this time: item_count stayed 1 after the cart page loaded. Without the code: total 629.99, no discount lines. Cart emptied (0 items).",
  "checked_at": "2026-12-19T01:59:17Z"},

 {"id": "c102", "verdict": "accepted", "code_amount": 12.49, "subtotal": 249.99, "total": 237.50, "auto_total": 249.99,
  "lines": [{"title": "Grandfalls Retractable Pressure Washer G20 - Ordinary Hose", "qty": 1, "price": 249.99}],
  "addons": [],
  "discounts": [{"title": "GTAW40IC", "amount": 12.49, "code": true}],
  "matches_terms": true,
  "message": "Cart page: 'GTAW40IC -$12.49', Total $237.50 USD; /cart.js discount_codes [{code: GTAW40IC, applicable: true}]",
  "evidence": "giraffetools.com in US/USD. Same G20 'Ordinary Hose' variant 41355674419259 as c145 (page default, $249.99; the other variant 'Ultra-Soft Hose' is $242.99). /cart.js with code: 1 line, original_total 249.99, total 237.50, cart-level discount GTAW40IC 5% = 12.49. The cart page showed an opt-in 'Worry-Free Delivery for $5.19 USD' widget, but it was not a cart line (item_count 1). Without the code: total 249.99, no discount lines. Cart emptied (0 items).",
  "checked_at": "2026-12-19T01:59:57Z"},

 {"id": "c077", "verdict": "accepted", "code_amount": 15.92, "subtotal": 199.00, "total": 183.08, "auto_total": 199.00,
  "lines": [{"title": "SIRUI 50mm F1.8 1.33x APS-C Anamorphic Lens - 50mm / E", "qty": 1, "price": 199.00}],
  "addons": [],
  "discounts": [{"title": "AFFSRBFBO", "amount": 15.92, "code": true}],
  "matches_terms": true,
  "message": "/cart.js discount_codes [{code: AFFSRBFBO, applicable: true}], cart currency USD; the cart page's text had not rendered the code block when read, so the store's wording was taken from /cart.js",
  "evidence": "store.sirui.com, cart currency USD. Product has 7 variants: single 50mm lens in E $199 / L $189 / RF $199 / X $189 / MFT $199 (all compare-at $699), plus two 4-lens kits at $1,108. Added variant 44732831629538 (50mm / E, $199, the record's variant) x1; /cart.js with code: 1 line, original_total 199.00, total 183.08, cart-level discount AFFSRBFBO 8% = 15.92 (exactly 8%). Without the code: total 199.00, no discount lines. Cart emptied (0 items).",
  "checked_at": "2026-12-19T02:00:50Z"},

 {"id": "c100", "verdict": "accepted", "code_amount": 23.92, "subtotal": 299.00, "total": 275.08, "auto_total": 299.00,
  "lines": [{"title": "SIRUI Venus 50mm T2.9 1.6x Full-Frame Anamorphic Lens - 50mm / E Mount", "qty": 1, "price": 299.00}],
  "addons": [],
  "discounts": [{"title": "AFFSRBFBO", "amount": 23.92, "code": true}],
  "matches_terms": true,
  "message": "Cart page: 'AFFSRBFBO Discount - $23.92', Subtotal $275.08, Total $275.08; /cart.js discount_codes [{code: AFFSRBFBO, applicable: true}]",
  "evidence": "store.sirui.com, USD. Product has 16 variants: single 50mm in E/RF/L $299 (Z mount sold out; compare-at $1,499) plus twelve 2-lens sets at $861. Added variant 42080787497186 (50mm / E Mount, $299) x1; /cart.js with code: 1 line, original_total 299.00, total 275.08, cart-level discount AFFSRBFBO 8% = 23.92 (exactly 8%). Without the code: total 299.00, no discount lines. Cart emptied (0 items).",
  "checked_at": "2026-12-19T02:01:38Z"},

 {"id": "c110", "verdict": "accepted", "code_amount": 61.12, "subtotal": 764.10, "total": 702.98, "auto_total": 764.10,
  "lines": [{"title": "SIRUI Astra 50/75/100mm T1.8 1.33x Full-Frame Autofocus Anamorphic Cine Lens - 50mm / Neutral / E", "qty": 1, "price": 764.10}],
  "addons": [],
  "discounts": [{"title": "AFFSRBFBO", "amount": 61.12, "code": true}],
  "matches_terms": true,
  "message": "Cart page: 'AFFSRBFBO Discount - $61.13', Subtotal $702.97, Total $702.97; /cart.js discount_codes [{code: AFFSRBFBO, applicable: true}] with total_discount 61.12 and total_price 702.98 (the theme rounds 8% of 764.10 = 61.128 up, Shopify's cart data floors it; one-cent display difference)",
  "evidence": "store.sirui.com, USD. Listing covers 50/75/100mm singles (18 variants, all $764.10, compare-at $849) and six 3-lens sets at $2,166.65. The record is the Astra 50mm alone: added variant 47213573964002 (50mm / Neutral / E, $764.10, the listing's default) x1. /cart.js with code: 1 line, original_total 764.10, total 702.98, cart-level discount AFFSRBFBO 8% = 61.12 (8.0% within rounding). Without the code: total 764.10, no discount lines. Cart emptied (0 items).",
  "checked_at": "2026-12-19T02:02:27Z"}
]}
```

Notes
- Variant choice: every listing in this batch carries kit or bundle variants alongside the single item; the single
  item (page default) was added each time, and it matched the script's line and the record's price in all six cases.
- The "other lines" signal on c042 (Seel Worry-Free Purchase, $12.89) did not reproduce: no add-on line was placed in
  the cart on any Giraffe Tools visit today. The G20 cart page only offered an opt-in "Worry-Free Delivery" ($5.19).
- No checkout was started, nothing was entered, every cart was emptied, and every tab was closed.
