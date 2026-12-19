# Code cart audit a017, 2026-12-19

All eight pairs were re-tested in the agent's Chrome (own browser context, US / USD on every store), one tab at a time:
fresh cart, the exact variant added via /cart/add.js, the code applied by opening /discount/<CODE>, both /cart.js and the
store's cart page read, then the same item in a cart with no code, then the cart emptied. No checkout, no login.

```json
{"items": [
 {"id": "c011", "verdict": "accepted", "code_amount": 26.40, "subtotal": 109.99, "total": 83.59, "auto_total": 109.99,
  "lines": [{"title": "UGREEN 40Gbps Hard Drive Enclosure with Cooling Fan", "qty": 1, "price": 109.99}],
  "addons": [],
  "discounts": [{"title": "UL15976", "amount": 26.40, "code": true}],
  "matches_terms": "false: terms say $34.00 off; the cart takes a fixed $26.40 off the $109.99 enclosure ($7.60 short). The store's own discount line is a fixed_amount of 26.4 on this line item, so the code itself is set to $26.40, not $34.",
  "message": "Cart page, under 'Discount:': \"UL15976 (-$26.40)\"; /cart.js discount_codes: UL15976 applicable true",
  "evidence": "us.ugreen.com, US/USD, single default variant (SKU 15976) $109.99; /cart.js after /discount/UL15976: total 8359, line discount 2640 titled UL15976; no automatic discount without the code (total 10999). Same $26.40 the script saw.",
  "checked_at": "2026-12-19T03:00:33Z"},
 {"id": "c010", "verdict": "accepted", "code_amount": 12.00, "subtotal": 99.99, "total": 87.99, "auto_total": 99.99,
  "lines": [{"title": "UGREEN MagFlow Pro Qi2 25W 2-in-1 Wireless Charger with Cooling", "qty": 1, "price": 99.99}],
  "addons": [],
  "discounts": [{"title": "UL75248", "amount": 12.00, "code": true}],
  "matches_terms": "false: terms say 20% off ($20.00 on $99.99); the cart takes a fixed $12.00, which is 12.0% of the price. The store's discount line is a fixed_amount of 12.0, not a percentage.",
  "message": "Cart page, under 'Discount:': \"UL75248 (-$12.00)\"; /cart.js discount_codes: UL75248 applicable true",
  "evidence": "us.ugreen.com, US/USD, single default variant (SKU 75248) $99.99; /cart.js after /discount/UL75248: total 8799, line discount 1200 titled UL75248; no automatic discount without the code (total 9999). Same $12.00 the script saw.",
  "checked_at": "2026-12-19T03:01:21Z"},
 {"id": "c082", "verdict": "accepted", "code_amount": 70.00, "subtotal": 890.00, "total": 820.00, "auto_total": 890.00,
  "lines": [{"title": "WeCreat Lumos Portable Multi-Laser Engraver - Lumos 10W + 3W Essential", "qty": 1, "price": 890.00}],
  "addons": [],
  "discounts": [{"title": "Lumos80", "amount": 70.00, "code": true}],
  "matches_terms": true,
  "message": "Cart page: \"Lumos80 (-$70.00)\"; /cart.js discount_codes: Lumos80 applicable true",
  "evidence": "wecreat.com, US/USD. The listing has 4 variants (10W+3W Essential $890, 10W+3W Super Pack $1,290, 50W Metal Pack $2,799, 50W Super Pack $2,999); the Essential 10W + 3W pack (SKU LG2403718) was carted, matching the record's product. /cart.js: fixed_amount 70.0 on the line, total 82000. Without the code the cart is $890.00 with no automatic discount; the cart page's '$800.00 Off' is the compare-at strike-through ($1,690 list), not a discount line.",
  "checked_at": "2026-12-19T03:03:11Z"},
 {"id": "c150", "verdict": "accepted", "code_amount": 150.00, "subtotal": 1840.00, "total": 1690.00, "auto_total": 1840.00,
  "lines": [{"title": "WeCreat Lumos Flex 15W Fiber & 15W Diode Portable Dual Laser Engraver - Lumos Flex Essential", "qty": 1, "price": 1840.00},
            {"title": "Creator Gift Pack", "qty": 1, "price": 0.00}],
  "addons": [{"title": "Creator Gift Pack", "qty": 1, "price": 0.00}],
  "discounts": [{"title": "flex150", "amount": 150.00, "code": true}],
  "matches_terms": true,
  "message": "Cart page: \"flex150 (-$150.00)\"; /cart.js discount_codes: flex150 applicable true",
  "evidence": "wecreat.com, US/USD. 3 variants (Flex Essential $1,840, Rotary Pack $2,090, Super Pack $2,490); the Essential pack (SKU LG2407718) was carted. /cart.js: fixed_amount 150.0 on the line, total 169000. The store added a free 'Creator Gift Pack' ($0) line by itself when the cart page opened; it does not change the total. Without the code the cart is $1,840.00 with no automatic discount; the '$950.00 Off' on the cart page is the compare-at strike-through ($2,790 list).",
  "checked_at": "2026-12-19T03:03:58Z"},
 {"id": "c083", "verdict": "accepted", "code_amount": 18.90, "subtotal": 189.00, "total": 170.10, "auto_total": 189.00,
  "lines": [{"title": "ACOPower 100w 12v Portable Solar Panel kit, Foldable Mono Suitcase, proteusX Waterproof 20A Charge Controller", "qty": 1, "price": 189.00}],
  "addons": [],
  "discounts": [{"title": "JIAYIYAO", "amount": 18.90, "code": true}],
  "matches_terms": true,
  "message": "Cart page, under 'Discount:': \"JIAYIYAO (-$ 18.90 )\"; /cart.js discount_codes: JIAYIYAO applicable true",
  "evidence": "www.acopower.com, US/USD, single default variant (SKU HY-PTK-100WPX20A) $189.00, the kit itself (panel + ProteusX 20A controller is one SKU, not a bundle of lines). /cart.js: cart-level discount_code JIAYIYAO, percentage 10.0, allocated 1890; total 17010. No automatic discount without the code (total 18900).",
  "checked_at": "2026-12-19T03:04:45Z"},
 {"id": "c146", "verdict": "accepted", "code_amount": 27.99, "subtotal": 279.99, "total": 252.00, "auto_total": 279.99,
  "lines": [{"title": "ACOPower Plk 120W Portable Solar Panel Kit, Lightweight Briefcase with 20A Charge Controller", "qty": 1, "price": 279.99}],
  "addons": [],
  "discounts": [{"title": "JIAYIYAO", "amount": 27.99, "code": true}],
  "matches_terms": true,
  "message": "Cart page, under 'Discount:': \"JIAYIYAO (-$ 27.99 )\"; /cart.js discount_codes: JIAYIYAO applicable true",
  "evidence": "www.acopower.com, US/USD, single default variant (SKU HY-PLK-120WPX20A) $279.99. /cart.js: cart-level discount_code JIAYIYAO, percentage 10.0, allocated 2799; total 25200. No automatic discount without the code (total 27999). The cart page also advertises a GovX ID discount, which is not applied.",
  "checked_at": "2026-12-19T03:05:26Z"},
 {"id": "c131", "verdict": "accepted", "code_amount": 10.00, "subtotal": 559.00, "total": 549.00, "auto_total": 559.00,
  "lines": [{"title": "AGM G3 PRO | Thermal Imaging Rugged Smartphone | 12GB+512GB | 10000mAh Battery | 5W Speaker 116dB | 120Hz Display | MIL-STD-810H | Wireless Charging - 12GB+512GB / US T-Mobile Only Version", "qty": 1, "price": 559.00}],
  "addons": [],
  "discounts": [{"title": "DEALECTRIC10", "amount": 10.00, "code": true}],
  "matches_terms": true,
  "message": "Cart page: \"DEALECTRIC10 (-\" with \"$10.00\" shown as the amount, total $549.00; /cart.js discount_codes: DEALECTRIC10 applicable true",
  "evidence": "www.agmmobile.com, US/USD. 2 variants, both 12GB+512GB at $559.00 (compare-at $699): 'US T-Mobile Only Version' (SKU G3Pro-12-US, carted) and 'Rest of the World Version'. /cart.js: fixed_amount 10.0 on the line, total 54900. No automatic discount without the code (total 55900); the '5% OFF' on the page is a newsletter sign-up offer, not applied.",
  "checked_at": "2026-12-19T03:06:10Z"},
 {"id": "c135", "verdict": "accepted", "code_amount": 10.00, "subtotal": 529.00, "total": 519.00, "auto_total": 529.00,
  "lines": [{"title": "AGM X7 Pro | Thermal Imaging Rugged Smartphone | 512×384 Thermal Resolution | 6GB+256GB | 10000mAh Battery | IP68/IP69K | Wireless Charging | Android 16 | eSIM - US T-Mobile Only Version", "qty": 1, "price": 529.00}],
  "addons": [],
  "discounts": [{"title": "DEALECTRIC10", "amount": 10.00, "code": true}],
  "matches_terms": true,
  "message": "Cart page: \"DEALECTRIC10 (-\" with \"$10.00\" shown as the amount, total $519.00; /cart.js discount_codes: DEALECTRIC10 applicable true",
  "evidence": "www.agmmobile.com, US/USD. 2 variants, both 6GB+256GB at $529.00 (compare-at $599): 'US T-Mobile Only Version' (SKU X7Pro-US, carted) and 'Rest of the World Version'. /cart.js: fixed_amount 10.0 on the line, total 51900. No automatic discount without the code (total 52900).",
  "checked_at": "2026-12-19T03:07:11Z"}
]}
```

Notes
- c011 and c010 (UGREEN): the codes are accepted but set to smaller fixed amounts than their stated terms ($26.40 instead
  of $34.00; $12.00 instead of 20% = $20.00). The script's readings were right; the terms are what need correcting.
- c150 (WECREAT Lumos Flex): the store adds a $0 "Creator Gift Pack" line on the cart page by itself.
- Every cart was emptied afterwards (item_count 0 on each store) and every tab closed.
