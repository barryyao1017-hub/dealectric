# a009 code cart audit, 2026-12-19

Store: iaohi.com (Shopify, cart currency USD; the product URL lands on iaohi.com itself, no redirect). Product
/products/aohi-starship-2-in-1-40000mah-pd3-1-140w-power-bank-power-station-with-140w-gan-fast-charger has two variants,
"40K Power Bank +140W US" (id 44651352981694) and "40K Power Bank +140W EU", both $259.99 (regular $359.00), both available.
The US plug variant was tested for every pair, qty 1, fresh cart each time. Codes were applied by opening /discount/<CODE>
in the tab and reading /cart.js, then confirmed on the store's /cart page. No automatic discount: the same cart with the code
removed reads $259.99. The cart page shows a "Shipping Protection" opt-in toggle ($8.95, or $8.35 with a 20% code) that is
not a cart line (cart.js holds one item only). The store's banner advertises its own code XMAS15 (15% sitewide), which is
not in this list. Every cart was emptied at the end. The first 15DAD run read an empty cart after the add call (store-side
cart token race); the pair was rerun with the item confirmed in the cart before the code, and that rerun is reported.

```json
{"items": [
 {"id": "c127", "verdict": "accepted", "code_amount": 38.99, "subtotal": 259.99, "total": 221.0, "auto_total": 259.99,
  "lines": [{"title": "AOHI Starship 2-in-1 40000mAh PD3.1 140W Power Bank with 140W Magcube Pro GaN+ 3-Port Fast Charger - 40K Power Bank +140W US", "qty": 1, "price": 259.99}],
  "addons": [],
  "discounts": [{"title": "15AOHI", "amount": 38.99, "code": true}],
  "matches_terms": true,
  "message": "cart.js discount_codes: {code: 15AOHI, applicable: true}; cart page: \"15AOHI Discount: -$38.99 Total: $221.00\"",
  "evidence": "/discount/15AOHI then /cart.js: 15.0% discount_code application, total_allocated_amount 3899, total 22100; US plug variant 44651352981694 x1; no code: total 25999",
  "checked_at": "2026-12-19T00:40:47Z"},
 {"id": "c096", "verdict": "accepted", "code_amount": 38.99, "subtotal": 259.99, "total": 221.0, "auto_total": 259.99,
  "lines": [{"title": "AOHI Starship 2-in-1 40000mAh PD3.1 140W Power Bank with 140W Magcube Pro GaN+ 3-Port Fast Charger - 40K Power Bank +140W US", "qty": 1, "price": 259.99}],
  "addons": [],
  "discounts": [{"title": "15DAD", "amount": 38.99, "code": true}],
  "matches_terms": true,
  "message": "cart.js discount_codes: {code: 15DAD, applicable: true}; cart page: \"15DAD Discount: -$38.99 Total: $221.00\"",
  "evidence": "Rerun (first run's add left an empty cart, so it was discarded): /discount/15DAD then /cart.js: 15.0% discount_code application, total_allocated_amount 3899, total 22100; same via /cart/update.js; no code: total 25999",
  "checked_at": "2026-12-19T00:47:54Z"},
 {"id": "c139", "verdict": "accepted", "code_amount": 38.99, "subtotal": 259.99, "total": 221.0, "auto_total": 259.99,
  "lines": [{"title": "AOHI Starship 2-in-1 40000mAh PD3.1 140W Power Bank with 140W Magcube Pro GaN+ 3-Port Fast Charger - 40K Power Bank +140W US", "qty": 1, "price": 259.99}],
  "addons": [],
  "discounts": [{"title": "15WORLDCUP", "amount": 38.99, "code": true}],
  "matches_terms": true,
  "message": "cart.js discount_codes: {code: 15WORLDCUP, applicable: true}; cart page: \"15WORLDCUP Discount: -$38.99 Total: $221.00\"",
  "evidence": "/discount/15WORLDCUP then /cart.js: 15.0% discount_code application, total_allocated_amount 3899, total 22100; US plug variant x1; no code: total 25999",
  "checked_at": "2026-12-19T00:42:51Z"},
 {"id": "c084", "verdict": "accepted", "code_amount": 38.99, "subtotal": 259.99, "total": 221.0, "auto_total": 259.99,
  "lines": [{"title": "AOHI Starship 2-in-1 40000mAh PD3.1 140W Power Bank with 140W Magcube Pro GaN+ 3-Port Fast Charger - 40K Power Bank +140W US", "qty": 1, "price": 259.99}],
  "addons": [],
  "discounts": [{"title": "15XMAS", "amount": 38.99, "code": true}],
  "matches_terms": true,
  "message": "cart.js discount_codes: {code: 15XMAS, applicable: true}; cart page: \"15XMAS Discount: -$38.99 Total: $221.00\"",
  "evidence": "/discount/15XMAS then /cart.js: 15.0% discount_code application, total_allocated_amount 3899, total 22100; US plug variant x1; no code: total 25999 (store banner separately advertises XMAS15)",
  "checked_at": "2026-12-19T00:43:54Z"},
 {"id": "c118", "verdict": "accepted", "code_amount": 51.99, "subtotal": 259.99, "total": 208.0, "auto_total": 259.99,
  "lines": [{"title": "AOHI Starship 2-in-1 40000mAh PD3.1 140W Power Bank with 140W Magcube Pro GaN+ 3-Port Fast Charger - 40K Power Bank +140W US", "qty": 1, "price": 259.99}],
  "addons": [],
  "discounts": [{"title": "20AUTUMN", "amount": 51.99, "code": true}],
  "matches_terms": true,
  "message": "cart.js discount_codes: {code: 20AUTUMN, applicable: true}; cart page total shown as \"$259.99 $208.00\" (the discount line itself had not rendered when the page text was read)",
  "evidence": "/discount/20AUTUMN then /cart.js: 20.0% discount_code application, total_allocated_amount 5199, total 20800; US plug variant x1; no code: total 25999",
  "checked_at": "2026-12-19T00:44:56Z"},
 {"id": "c120", "verdict": "accepted", "code_amount": 51.99, "subtotal": 259.99, "total": 208.0, "auto_total": 259.99,
  "lines": [{"title": "AOHI Starship 2-in-1 40000mAh PD3.1 140W Power Bank with 140W Magcube Pro GaN+ 3-Port Fast Charger - 40K Power Bank +140W US", "qty": 1, "price": 259.99}],
  "addons": [],
  "discounts": [{"title": "20SPRING", "amount": 51.99, "code": true}],
  "matches_terms": true,
  "message": "cart.js discount_codes: {code: 20SPRING, applicable: true}; cart page: \"20SPRING Discount: -$51.99 Total: $208.00\"",
  "evidence": "/discount/20SPRING then /cart.js: 20.0% discount_code application, total_allocated_amount 5199, total 20800; US plug variant x1; no code: total 25999",
  "checked_at": "2026-12-19T00:45:58Z"}
]}
```
