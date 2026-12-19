# a008 code cart audit, 2026-12-19 (Revopoint, code SAS07, 7 pairs)

All seven pairs tested in order in the agent's Chrome (own browser context, one background tab at a time, closed after each pair).
Store opened in US / USD on every pair (Shopify.currency active USD, country US), so no region switch was needed. Cart put through
`/cart/clear.js`, `/cart/add.js` with the exact variant id, code applied by opening `/discount/SAS07?redirect=/cart` in the tab, then
`/cart.js` read; code removed with `/cart/update.js` {discount: ""} and the cart re-read for the automatic-discount check; cart cleared and
verified empty (0 items, no codes) at the end of each pair. No checkout, login, personal data or captcha. Carts held exactly one line each,
no store-added lines. No automatic discount on any item: with the code removed, total = subtotal (the Christmas sale is baked into the
variant price, shown with a higher compare-at price). SAS07 takes a line-level 2.00% off the sale price on every item.

For c014, c015 and c017 the URL names no variant; the Standard Edition variant was chosen from the product's variant list (the
Standard Edition is what the pair's product name says) and its price matches the script's subtotal in each case.

```json
{"items": [
{"id": "c008", "verdict": "accepted", "code_amount": 21.76, "subtotal": 1088.0, "total": 1066.24, "auto_total": 1088.0,
 "lines": [{"title": "Revopoint MetroX & MetroX Pro: Blue Laser Line and Full-field Structured Light 3D Scanner - MetroX Pro Standard Edition", "qty": 1, "price": 1088.0}],
 "addons": [],
 "discounts": [{"title": "SAS07", "amount": 21.76, "code": true}],
 "matches_terms": true,
 "message": "cart.js discount_codes: SAS07 applicable true (line discount SAS07 -$21.76); cart page shows the code under \"Discount Program\" (text not captured on this first pair; captured on the six that follow)",
 "evidence": "variant 52816658137453 MetroX Pro Standard Edition $1088 (compare-at $1209) in a fresh USD cart; /discount/SAS07 then /cart.js: total 1066.24, total_discount 21.76 = 2.00%; code removed: total 1088.00, no discounts",
 "checked_at": "2026-12-19T00:32:07Z"},
{"id": "c012", "verdict": "accepted", "code_amount": 11.14, "subtotal": 557.0, "total": 545.86, "auto_total": 557.0,
 "lines": [{"title": "POP 3 Plus: The Handheld 3D Scanner with Color Scans - Revopoint - POP 3 Plus Standard Edition", "qty": 1, "price": 557.0}],
 "addons": [],
 "discounts": [{"title": "SAS07", "amount": 11.14, "code": true}],
 "matches_terms": true,
 "message": "Cart page, Discount Program: \"SAS07 (- $11.14 )\"; cart.js discount_codes SAS07 applicable true",
 "evidence": "variant 43986798706888 POP 3 Plus Standard Edition $557 (compare-at $619) in a fresh USD cart; with code total 545.86, discount 11.14 = 2.00%; code removed: total 557.00, no discounts",
 "checked_at": "2026-12-19T00:33:11Z"},
{"id": "c013", "verdict": "accepted", "code_amount": 14.92, "subtotal": 746.0, "total": 731.08, "auto_total": 746.0,
 "lines": [{"title": "MINI 2 3D Scanner: Blue Light丨Precision 0.02mm - MINI 2 Standard Edition", "qty": 1, "price": 746.0}],
 "addons": [],
 "discounts": [{"title": "SAS07", "amount": 14.92, "code": true}],
 "matches_terms": true,
 "message": "Cart page, Discount Program: \"SAS07 (- $14.92 )\"; cart.js discount_codes SAS07 applicable true",
 "evidence": "variant 43175051985096 MINI 2 Standard Edition $746 (compare-at $829) in a fresh USD cart; with code total 731.08, discount 14.92 = 2.00%; code removed: total 746.00, no discounts",
 "checked_at": "2026-12-19T00:33:51Z"},
{"id": "c014", "verdict": "accepted", "code_amount": 15.10, "subtotal": 755.0, "total": 739.90, "auto_total": 755.0,
 "lines": [{"title": "Revopoint POP 4: 5-in-1 Versatile 3D Scanner with Blue Laser & Infrared Light - POP 4 Standard Edition", "qty": 1, "price": 755.0}],
 "addons": [],
 "discounts": [{"title": "SAS07", "amount": 15.10, "code": true}],
 "matches_terms": true,
 "message": "Cart page, Discount Program: \"SAS07 (- $15.10 )\"; cart.js discount_codes SAS07 applicable true",
 "evidence": "URL names no variant; product has 4 variants (Standard $755, Premium $872, Premium+Revo Design $1304, Premium+Revo Measure $1311); added Standard Edition variant 53375556911469 (compare-at $839) to a fresh USD cart; with code total 739.90, discount 15.10 = 2.00%; code removed: total 755.00, no discounts",
 "checked_at": "2026-12-19T00:34:43Z"},
{"id": "c015", "verdict": "accepted", "code_amount": 9.88, "subtotal": 494.0, "total": 484.12, "auto_total": 494.0,
 "lines": [{"title": "Revopoint INSPIRE 2: Wireless Infrared Laser and Structured Light 3D Scanner - INSPIRE 2 Standard Edition", "qty": 1, "price": 494.0}],
 "addons": [],
 "discounts": [{"title": "SAS07", "amount": 9.88, "code": true}],
 "matches_terms": true,
 "message": "Cart page, Discount Program: \"SAS07 (- $9.88 )\"; cart.js discount_codes SAS07 applicable true",
 "evidence": "URL names no variant; product has 4 variants (Standard $494, Premium $566, Standard+Revo Design $926, Premium+Revo Design $998); added Standard Edition variant 52142794932589 (compare-at $549) to a fresh USD cart; with code total 484.12, discount 9.88 = 2.00%; code removed: total 494.00, no discounts",
 "checked_at": "2026-12-19T00:35:34Z"},
{"id": "c016", "verdict": "accepted", "code_amount": 37.98, "subtotal": 1899.0, "total": 1861.02, "auto_total": 1899.0,
 "lines": [{"title": "Revopoint MIRACO - Standalone 3D Scanner for Small to Large Objects - MIRACO Pro", "qty": 1, "price": 1899.0}],
 "addons": [],
 "discounts": [{"title": "SAS07", "amount": 37.98, "code": true}],
 "matches_terms": true,
 "message": "Cart page, Discount Program: \"SAS07 (- $37.98 )\"; cart.js discount_codes SAS07 applicable true",
 "evidence": "variant 43041893613768 MIRACO Pro $1899 (compare-at $1999) in a fresh USD cart (plain MIRACO variant is sold out, not what was tested); with code total 1861.02, discount 37.98 = 2.00%; code removed: total 1899.00, no discounts",
 "checked_at": "2026-12-19T00:36:31Z"},
{"id": "c017", "verdict": "accepted", "code_amount": 30.00, "subtotal": 1500.0, "total": 1470.0, "auto_total": 1500.0,
 "lines": [{"title": "Revopoint MetroY Ultra: High-Performance Wireless 3D Scanner for Small to Medium Workpieces - MetroY Ultra Standard Edition", "qty": 1, "price": 1500.0}],
 "addons": [],
 "discounts": [{"title": "SAS07", "amount": 30.00, "code": true}],
 "matches_terms": true,
 "message": "Cart page, Discount Program: \"SAS07 (- $30.00 )\"; cart.js discount_codes SAS07 applicable true",
 "evidence": "URL names no variant; product has 7 variants (Standard $1500, CMM $2099, and five software bundles $1932-$4744); added Standard Edition variant 53192326250861 (compare-at $1899) to a fresh USD cart; with code total 1470.00, discount 30.00 = 2.00%; code removed: total 1500.00, no discounts",
 "checked_at": "2026-12-19T00:37:30Z"}
]}
```
