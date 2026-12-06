# j2 adjudication results (2026-12-05)

- bougerv-arch2-200w price: A (225.00). The 1PC variant is $249.99 on the page. A clean curl cart applies the automatic "GGP10" 10% discount with no code (discount_codes is empty), so the total is $225.00.
- vividstorm-s-pro-floor-rising-ust-alr price: B (1383.72). The 72in Black Non-perforated variant is $1,774. A clean cart applies the automatic "VSBFC22FF" 22% discount with no code (discount_codes is empty), so the total is $1,383.72.
- redodo-12v-100ah-trolling-motor-low-temp price: B (222.30). The 1 Pack is $233.99. A clean cart applies "5% OFF Auto-Applied" with no code, so the total is $222.30.
- tenways-cgo600-pro-c availability: A (in_stock). Both 8-Speed Chain variants are available. The rendered buy box shows an active "Add to cart" and "Ships in 3-5 business days from the United States".
- blackview-active-10-pro identity: A (match). In the US view (/en-us/, USD) the 12GB+256GB option can be picked in the variant selector. It is out of stock, but the page sells that item. curl without a US switch opens the GB/GBP market.
- blackview-active-10-pro price: B (479.99). The US view shows a sale price of $479.99 USD for 12GB+256GB, marked Out of stock. A price is shown, so null is wrong.
- blackview-active-10-pro list_price: B (689.99). The US view shows a regular price of $689.99 USD crossed out.
- hcalory-tb2s-plus price: A (188.00), with medium confidence. The buy box shows $199.99, crossed from $331.99, and the item is Sold out now, so it cannot go in a cart. The header shows "EXTRA 6% OFF". Three in-stock heaters each got the automatic "2026 Cyber Monday 6% OFF" in a clean cart, with no code, and their totals came out in whole dollars: 179.99 to 169.20, 149.99 to 141.00, 299.99 to 282.00. The same rule gives 199.99 to 188.00.

```json
{"items": [
 {"slug": "bougerv-arch2-200w", "field": "price", "correct": ["A"], "value": 225.0, "why": "1PC variant $249.99 on the page; clean no-code curl cart applies automatic 'GGP10' 10% (discount_codes empty), total $225.00"},
 {"slug": "vividstorm-s-pro-floor-rising-ust-alr", "field": "price", "correct": ["B"], "value": 1383.72, "why": "72in variant $1,774; clean no-code cart applies automatic 'VSBFC22FF' 22% (discount_codes empty), total $1,383.72"},
 {"slug": "redodo-12v-100ah-trolling-motor-low-temp", "field": "price", "correct": ["B"], "value": 222.3, "why": "1 Pack $233.99; clean no-code cart applies '5% OFF Auto-Applied', total $222.30"},
 {"slug": "tenways-cgo600-pro-c", "field": "availability", "correct": ["A"], "value": "in_stock", "why": "both 8-Speed Chain variants available; rendered buy box shows active Add to cart and 'Ships in 3-5 business days from the United States'"},
 {"slug": "blackview-active-10-pro", "field": "identity", "correct": ["A"], "value": "match", "why": "US view (/en-us/, USD) lists 12GB+256GB as a selectable capacity (out of stock); the default no-US-switch view is the GB market"},
 {"slug": "blackview-active-10-pro", "field": "price", "correct": ["B"], "value": 479.99, "why": "US view shows sale price $479.99 USD for 12GB+256GB (Out of stock); a price is shown, so not null"},
 {"slug": "blackview-active-10-pro", "field": "list_price", "correct": ["B"], "value": 689.99, "why": "US view shows regular price $689.99 USD crossed out"},
 {"slug": "hcalory-tb2s-plus", "field": "price", "correct": ["A"], "value": 188.0, "why": "buy box $199.99 (was $331.99), item now Sold out so no cart test; header shows 'EXTRA 6% OFF' and 3 in-stock heaters each got automatic '2026 Cyber Monday 6% OFF' in a clean no-code cart with whole-dollar totals (179.99->169.20, 149.99->141.00, 299.99->282.00); same rule gives $188.00. Inferred, not carted for this item"}
]}
```
