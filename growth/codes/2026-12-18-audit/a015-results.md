# a015 code cart audit, 2026-12-19

```json
{"items": [
{"id": "c004", "verdict": "accepted", "code_amount": 7.91, "subtotal": 43.99, "total": 36.08, "auto_total": 43.99,
 "lines": [{"title": "Cyclone 25W Magnetic Charging Pad with CryoBoost - Silver", "qty": 1, "price": 43.99}], "addons": [],
 "discounts": [{"title": "DEALECTRIC18", "amount": 7.91, "code": true}],
 "matches_terms": true,
 "message": "cart.js discount_codes: DEALECTRIC18 applicable true; cart page: 'Discount Applied DEALECTRIC18 -$7.91 Total $36.08'",
 "evidence": "USD cart, Silver variant 69132271681763 at $43.99 (page shows regular $49.99, sale $43.99); 18% of 43.99 = 7.91. The 'changed' signal is the sale price: 8.99 was 18% of the old $49.99. No automatic discount without the code (total $43.99).",
 "checked_at": "2026-12-19T02:24:31Z"},
{"id": "c111", "verdict": "accepted", "code_amount": 25.73, "subtotal": 142.99, "total": 117.26, "auto_total": 142.99,
 "lines": [{"title": "100W 6-in-1 Charging Station with MagSafe + CryoBoost - US Plug", "qty": 1, "price": 142.99}], "addons": [],
 "discounts": [{"title": "DEALECTRIC18", "amount": 25.73, "code": true}],
 "matches_terms": true,
 "message": "cart.js discount_codes: DEALECTRIC18 applicable true; cart page: 'Discount Applied DEALECTRIC18 -$25.73 Total $117.26'",
 "evidence": "USD cart, the only variant is US Plug 69132238913763 (the one the URL names) at $142.99 (regular $179.99); 18% of 142.99 = 25.73. Not a kit: one product line. No automatic discount without the code. Two earlier attempts hit a 429 'Verifying your connection' page from the store; it cleared after about 12 minutes without any interaction.",
 "checked_at": "2026-12-19T02:39:42Z"},
{"id": "c152", "verdict": "accepted", "code_amount": 26.84, "subtotal": 149.13, "total": 122.29, "auto_total": 149.13,
 "lines": [{"title": "25W CryoBoost 3-in-1 Magnetic Charger (Qi2) and Car Charger (Air Vent)  Bundle - US Plug–Black - Black / US Plug", "qty": 1, "price": 149.13}], "addons": [],
 "discounts": [{"title": "DEALECTRIC18", "amount": 26.84, "code": true}],
 "matches_terms": true,
 "message": "cart.js discount_codes: DEALECTRIC18 applicable true; cart page: 'Discount Applied DEALECTRIC18 -$26.84 Total $122.29'",
 "evidence": "USD cart; the bundle is a single Shopify product with one variant 'Black / US Plug' 48926609342691 at $149.13 (regular $204.98), so it is one cart line, not two; 18% of 149.13 = 26.84. No automatic discount without the code.",
 "checked_at": "2026-12-19T02:41:42Z"},
{"id": "c075", "verdict": "inconclusive", "code_amount": null, "subtotal": null, "total": null, "auto_total": null,
 "lines": [], "addons": [], "discounts": [],
 "matches_terms": null,
 "message": "product page not found: the URL redirects to https://fosiaudio.com/ (home page) and /products/<handle>.js answers 404",
 "evidence": "The listed M03 URL no longer lands on a product (home page title 'Fosi Audio | Hear The Unheard', product JSON 404), so nothing could be added to a cart. The store's own search for 'M03' and 'subwoofer' returns no M03 listing (V3 Mono, M01-BT, TP-02, SW10 appear instead). The code was not tested on this item.",
 "checked_at": "2026-12-19T02:42:22Z"},
{"id": "c123", "verdict": "accepted", "code_amount": 10.99, "subtotal": 109.99, "total": 99.00, "auto_total": 109.99,
 "lines": [{"title": "Fosi Audio BT30D Pro 2.1 Channel Bluetooth Amp - BT30D PRO+32V/5A", "qty": 1, "price": 109.99},
           {"title": "Worry-Free Purchase - USD2.49 / This purchase is backed by Seel's worry-free protection.", "qty": 1, "price": 2.49}],
 "addons": ["Worry-Free Purchase - USD2.49 (Seel), added by the store"],
 "discounts": [{"title": "AWDE10", "amount": 11.24, "code": true}],
 "matches_terms": true,
 "message": "cart.js discount_codes: AWDE10 applicable true; cart page: 'AWDE10 - $11.24 Subtotal $101.24 USD'",
 "evidence": "USD cart, variant 'BT30D PRO+32V/5A' 44058845413606 at $109.99 (the 32 V supply the record names; the other variant is 48V/5A at $139.99). The store added a $2.49 Seel line by itself, so the cart showed subtotal $112.48, code -$11.24, total $101.24; the code's share on the amp alone is $10.99 (10%), giving $99.00 for the item, which is what is reported above. Without the code: $109.99, no Seel line, no automatic discount.",
 "checked_at": "2026-12-19T02:43:26Z"},
{"id": "c136", "verdict": "accepted", "code_amount": 18.90, "subtotal": 315.00, "total": 296.10, "auto_total": 315.00,
 "lines": [{"title": "425W N-Type Bifacial Solar Panels Updated Packaging - 425Wx1", "qty": 1, "price": 315.00}], "addons": [],
 "discounts": [{"title": "BS7HMBHPDPYF", "amount": 18.90, "code": true}],
 "matches_terms": true,
 "message": "cart.js discount_codes: BS7HMBHPDPYF applicable true (line-level allocation); cart page: 'Regular price $315.00 Sale price $296.10 BS7HMBHPDPYF -$18.90'",
 "evidence": "USD cart; the URL says '2pcs' but the product has pack variants 425Wx1 $315 / x2 $589 / x3 $869 / x4 $1144, and the single-panel 425Wx1 (52891683324120) was added, matching the record's variant title; 6% of 315.00 = 18.90. Xcotton shipping protection ($8.95) is offered on the cart page but was not added to the cart. No automatic discount without the code.",
 "checked_at": "2026-12-19T02:44:27Z"},
{"id": "c142", "verdict": "accepted", "code_amount": 8.94, "subtotal": 149.00, "total": 140.06, "auto_total": 149.00,
 "lines": [{"title": "200W N-Type Bifacial Solar Panels - 200Wx1", "qty": 1, "price": 149.00}], "addons": [],
 "discounts": [{"title": "BS7HMBHPDPYF", "amount": 8.94, "code": true}],
 "matches_terms": true,
 "message": "cart.js discount_codes: BS7HMBHPDPYF applicable true (line-level allocation); cart page: 'Regular price $149.00 Sale price $140.06 BS7HMBHPDPYF -$8.94'",
 "evidence": "USD cart; the URL says '2pcs' but the product has pack variants 200Wx1 $149 / x2 $279 / x3 $418.50 / x4 $556, and the single panel 200Wx1 (52891581448408) was added, matching the record's 'single panel'; 6% of 149.00 = 8.94. Xcotton shipping protection ($4.45) offered on the cart page, not added. No automatic discount without the code.",
 "checked_at": "2026-12-19T02:45:29Z"}
]}
```

Notes
- Method: each pair in its own fresh tab in my browser context, product JSON read from the page, `/cart/clear.js`, `/cart/add.js`, then `/discount/<CODE>` opened in the tab and `/cart.js` read, then the cart page text read, then a fresh cart without the code, then `/cart/clear.js`. Every cart ended at 0 items. All stores opened in USD. No checkout, login, personal data, or bot check was touched.
- ESR (esrtech.com) rate-limited this context after the first pair: two attempts on c111 got a 429 "Verifying your connection" page. I waited and it cleared on its own.
- Fosi Audio adds a Seel "Worry-Free Purchase" line when a code is applied; its $0.25 share of the AWDE10 discount is excluded from c123's code_amount so the figure compares with the amp alone.
