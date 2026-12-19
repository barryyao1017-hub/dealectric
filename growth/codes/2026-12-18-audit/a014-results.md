# Code cart audit a014 — 2026-12-19

Tested in the agent's Chrome (own browser context, US / USD on both stores). Shopify flow per pair: `/cart/clear.js`, `/cart/add.js` with the variant id from the product `.js`, open `/discount/<CODE>`, read `/cart.js` and the `/cart` page; then a fresh cart with no code; then `/cart/clear.js` (item_count 0 confirmed for every pair).

Notes:
- c028 and c029 name no size or colour, so the first available variant was added (72inch / Black / Non-perforated at $1,774.00; 72inch / Black / S ALR at $1,194.00). Other sizes are priced higher; the code is a fixed $30 so the amount does not depend on the size. VSBFC22FF is the store's own automatic 22% line discount (shown as a tag on the cart line, present with or without our code); it is not our code.
- c079 names no size; the first available variant, 100inch / Black at $1,533.00, was added. No automatic discount on this listing.
- Botslab (c119, c130, c141): with no code the store applies an automatic "Save $10 On $100+" by itself; with AA18 applied that automatic discount is dropped and only AA18 shows. The cart page offers a "Worry-Free Purchase®" add-on (c130 $4.19, c141 $5.19) but does not add it to the cart, so addons are empty.
- c141: the first no-code read hit Botslab's bot check (HTTP 429 "Verifying your connection..."). Not solved; after a ~10 min wait the read succeeded on a fresh tab (02:22Z). The with-code cart for c141 was read before the 429 (02:11Z).

```json
{"items": [
 {"id": "c028", "verdict": "accepted", "code_amount": 30.00, "subtotal": 1774.00, "total": 1353.72, "auto_total": 1383.72,
  "lines": [{"title": "VIVIDSTORM S PRO Motorized Tension Floor Rising UST ALR Projector Screen - 72inch / Black / Non-perforated", "qty": 1, "price": 1774.00}],
  "addons": [],
  "discounts": [{"title": "VSBFC22FF", "amount": 390.28, "code": false}, {"title": "VS3CJM", "amount": 30.00, "code": true}],
  "matches_terms": true,
  "message": "cart.js: discount_codes [{code: VS3CJM, applicable: true}]; cart page: 'Coupon code will be applied on the checkout page', 'Discount: $420.28', 'TOTAL: $1,353.72'",
  "evidence": "vividstormscreen.com /cart.js after /discount/VS3CJM: cart-level VS3CJM fixed_amount 30.00 on top of the automatic 22% line discount VSBFC22FF (390.28); without the code the same cart totals 1383.72. Variant picked: first available of 28 (72inch / Black / Non-perforated).",
  "checked_at": "2026-12-19T02:05:57Z"},
 {"id": "c029", "verdict": "accepted", "code_amount": 30.00, "subtotal": 1194.00, "total": 901.32, "auto_total": 931.32,
  "lines": [{"title": "VIVIDSTORM S ALR Motorized Tension Floor Rising Obsidian Long Throw ALR Projector screen - 72inch / Black / S ALR", "qty": 1, "price": 1194.00}],
  "addons": [],
  "discounts": [{"title": "VSBFC22FF", "amount": 262.68, "code": false}, {"title": "VS3CJM", "amount": 30.00, "code": true}],
  "matches_terms": true,
  "message": "cart.js: discount_codes [{code: VS3CJM, applicable: true}]; cart page: 'Coupon code will be applied on the checkout page', 'Discount: $292.68', 'TOTAL: $901.32'",
  "evidence": "vividstormscreen.com /cart.js after /discount/VS3CJM: cart-level VS3CJM fixed_amount 30.00 plus automatic 22% line discount VSBFC22FF (262.68); without the code total 931.32. Variant picked: first available of 48 (72inch / Black / S ALR).",
  "checked_at": "2026-12-19T02:07:12Z"},
 {"id": "c079", "verdict": "accepted", "code_amount": 30.00, "subtotal": 1533.00, "total": 1503.00, "auto_total": 1533.00,
  "lines": [{"title": "Duty-Free 29% OFF｜Ships from Arizona Warehouse | VIVIDSTORM S PRO Motorized UST ALR Floor Rising Screen - Newest Plus Version | US Exclusive - 100inch / Black", "qty": 1, "price": 1533.00}],
  "addons": [],
  "discounts": [{"title": "VS3CJM", "amount": 30.00, "code": true}],
  "matches_terms": true,
  "message": "cart.js: discount_codes [{code: VS3CJM, applicable: true}]; cart page: 'Coupon code will be applied on the checkout page', 'Discount: $30.00', 'TOTAL: $1,503.00'",
  "evidence": "vividstormscreen.com /cart.js after /discount/VS3CJM: cart-level VS3CJM fixed_amount 30.00, no automatic discount (no-code total 1533.00; compare-at $2,162.00 is the listing's strike price). Variant picked: 100inch / Black, first available of 2 (120inch / Black is the other).",
  "checked_at": "2026-12-19T02:08:18Z"},
 {"id": "c119", "verdict": "accepted", "code_amount": 43.19, "subtotal": 239.99, "total": 196.80, "auto_total": 229.99,
  "lines": [{"title": "G980H 3K 4-Camera 360° Dash Cam with GPS", "qty": 1, "price": 239.99}],
  "addons": [],
  "discounts": [{"title": "AA18", "amount": 43.19, "code": true}],
  "matches_terms": true,
  "message": "cart.js: discount_codes [{code: AA18, applicable: true}]; cart page: 'AA18 - $43.19', 'Subtotal $196.80 USD'",
  "evidence": "www.botslab.com /cart.js after /discount/AA18: cart-level AA18 percentage 18.0 = 43.19 on 239.99 (18% exact 43.20). Without the code the store applies 'Save $10 On $100+' automatically (total 229.99); with AA18 that automatic discount is not applied. Variant 50741246689572 (Default Title) as the URL names.",
  "checked_at": "2026-12-19T02:09:05Z"},
 {"id": "c130", "verdict": "accepted", "code_amount": 25.19, "subtotal": 139.99, "total": 114.80, "auto_total": 129.99,
  "lines": [{"title": "G980H 4K Front + 2K Rear Dual Dash Cam", "qty": 1, "price": 139.99}],
  "addons": [],
  "discounts": [{"title": "AA18", "amount": 25.19, "code": true}],
  "matches_terms": true,
  "message": "cart.js: discount_codes [{code: AA18, applicable: true}]; cart page: 'AA18 - $25.19', 'Subtotal $114.80 USD'",
  "evidence": "www.botslab.com /cart.js after /discount/AA18: cart-level AA18 percentage 18.0 = 25.19 on 139.99 (18% exact 25.20). Without the code 'Save $10 On $100+' applies automatically (total 129.99). Cart page offers 'Worry-Free Purchase® for $4.19' but it is not in the cart. Single variant (Default Title).",
  "checked_at": "2026-12-19T02:10:12Z"},
 {"id": "c141", "verdict": "accepted", "code_amount": 33.47, "subtotal": 185.99, "total": 152.52, "auto_total": 175.99,
  "lines": [{"title": "G980H Pro 4K+2K Dash Cam with 24/7 Parking & Type-C Hardwire Kit", "qty": 1, "price": 185.99}],
  "addons": [],
  "discounts": [{"title": "AA18", "amount": 33.47, "code": true}],
  "matches_terms": true,
  "message": "cart.js: discount_codes [{code: AA18, applicable: true}]; cart page: 'AA18 - $33.47', 'Subtotal $152.52 USD'",
  "evidence": "www.botslab.com /cart.js after /discount/AA18: cart-level AA18 percentage 18.0 = 33.47 on 185.99 (18% exact 33.48). The bundle is one cart line (one Shopify variant, Default Title), not separate parts. Without the code 'Save $10 On $100+' applies automatically (total 175.99; read at 02:22Z on a fresh tab after the store's 429 bot check cleared). Cart page offers 'Worry-Free Purchase® for $5.19' but it is not in the cart.",
  "checked_at": "2026-12-19T02:11:21Z"}
]}
```
