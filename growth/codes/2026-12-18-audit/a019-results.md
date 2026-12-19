# Code cart audit a019 (2026-12-19)

```json
{"items": [
{"id": "c072", "verdict": "accepted", "code_amount": 59.99, "subtotal": 599.99, "total": 540.00, "auto_total": 599.99,
 "lines": [{"title": "FOPO S788 Triple Laptop Screen Extender 16″ 1920×1200 IPS", "qty": 1, "price": 599.99}],
 "addons": [],
 "discounts": [{"title": "FOPO", "amount": 59.99, "code": true}],
 "matches_terms": true,
 "message": "cart.js: discount_codes [{code: FOPO, applicable: true}]; the cart page shows the discount tag \"FOPO\" on the line (-$59.99)",
 "evidence": "The URL's ?variant=62934751248754 is not on the product (hence the script's error); the listing has a single variant, 62934751183218 'Default Title', the S788 16\" at $599.99 (page: $599.99, was $759.99), which is the item named. Added it x1 on www.fopomonitor.com (US/USD), opened /discount/FOPO, /cart.js read subtotal 599.99, total 540.00, line discount FOPO 59.99 (10%). Fresh cart without the code: total 599.99, no automatic discount. Cart emptied.",
 "checked_at": "2026-12-19T03:16:38Z"},
{"id": "c126", "verdict": "accepted", "code_amount": 14.99, "subtotal": 149.99, "total": 135.00, "auto_total": 142.50,
 "lines": [{"title": "TC2S Diesel Heater Toolbox Compact 2S, 5L Higher Fuel Efficient - Black / US Plug+Smart Control", "qty": 1, "price": 149.99}],
 "addons": [],
 "discounts": [{"title": "HCALORY-SAS2", "amount": 14.99, "code": true}],
 "matches_terms": true,
 "message": "Cart page: \"HCALORY-SAS2(-$14.99)\" and \"Coupon: Coupon code will work on checkout page\"; cart.js: discount_codes [{code: HCALORY-SAS2, applicable: true}], cart-level application 10.0% percentage, 14.99",
 "evidence": "www.hcalory.com redirects to hcalory.com (US/USD). The product has Color x Type variants; the page's default selection is Black / US Plug+Smart Control, variant 42120326610987, $149.99 (page: $229.99 struck, $149.99, SAVE $80.00); Gray/US is $159.99, EU/UK plugs sold out. Added Black/US x1, opened /discount/HCALORY-SAS2: subtotal 149.99, total 135.00, only the code's 10% (14.99) applied. Fresh cart without the code: the store applies an automatic line discount \"2026 Christmas Sale 5%OFF\" of 7.49, total 142.50; with the code that automatic 5% is dropped and the 10% code replaces it, as the terms say. Cart emptied.",
 "checked_at": "2026-12-19T03:17:43Z"},
{"id": "c086", "verdict": "accepted", "code_amount": 1.91, "subtotal": 23.98, "total": 22.07, "auto_total": 23.98,
 "lines": [{"title": "IMALENT GR36 3-in-1 EDC Flashlight — 2800lm, USB-C, Clip + Magnetic Base", "qty": 1, "price": 23.98}],
 "addons": [],
 "discounts": [{"title": "DZYJ10YHM", "amount": 1.91, "code": true}],
 "matches_terms": true,
 "message": "Cart page: \"DZYJ10YHM(-$1.91)\"; cart.js: discount_codes [{code: DZYJ10YHM, applicable: true}], cart-level application 8.0% percentage, 1.91",
 "evidence": "www.imalentstore.com (US/USD); the product has a single variant 42125897039954 'Default Title' at $23.98 (page: $59.95 struck, $23.98, 60% OFF), the GR36 named. Added x1, opened /discount/DZYJ10YHM: subtotal 23.98, total 22.07, code 8% = 1.91, matching the 8% in code_terms (not the 10% IMALENT lists; 10% would be 2.40). Fresh cart without the code: total 23.98, no automatic discount. Cart emptied.",
 "checked_at": "2026-12-19T03:18:29Z"}
]}
```
