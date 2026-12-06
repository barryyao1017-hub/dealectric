# Shopper-view read test: score (shopperview-test-2026-12-05-b)

| Source | Fields right | Wrong | Unsettled | Accuracy |
|---|---|---|---|---|
| worker | 90 | 14 | 0 | 86.5% |
| worker_v2 | 100 | 4 | 0 | 96.2% |
| sonnet_agent | 103 | 1 | 0 | 99.0% |
| fable_agent | 99 | 5 | 0 | 95.2% |

## By field (right / wrong)

| Field | worker | worker_v2 | sonnet_agent | fable_agent |
|---|---|---|---|---|
| identity | 23 / 3 | 25 / 1 | 26 / 0 | 26 / 0 |
| price | 18 / 8 | 25 / 1 | 26 / 0 | 23 / 3 |
| list_price | 25 / 1 | 25 / 1 | 26 / 0 | 24 / 2 |
| availability | 24 / 2 | 25 / 1 | 25 / 1 | 26 / 0 |
| sold_by_amazon | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| others_from | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

## Wrong answers

- fable_agent · hcalory-tb2s-plus · price: said 199.99, right 188.0. buy box $199.99 (was $331.99), item now Sold out so no cart test; header shows 'EXTRA 6% OFF' and 3 in-stock heaters each got automatic '2026 Cyber Monday 6% OF
- fable_agent · lofree-flow-lite-2-100 · list_price: said 119.0, right None. No crossed-out figure on the product page and compare_at_price is empty for every variant; 119.00 is the price before the cart-only automatic discount.
- fable_agent · redodo-12v-100ah-trolling-motor-low-temp · price: said 233.99, right 222.3. 1 Pack $233.99; clean no-code cart applies '5% OFF Auto-Applied', total $222.30
- fable_agent · ugreen-nexode-pro-160w-retractable-cable-charger · list_price: said 149.99, right None. Buy-box $149.99 is not struck and compare_at equals the price; the only visible struck $149.99 is the sticky bar's comparison to the code price $99.98, i.e. the
- fable_agent · ugreen-nexode-pro-160w-retractable-cable-charger · price: said 99.99, right 149.99. Buy box $149.99; 'Save 33%' is code UL95127 (copy button) and 26XMAS is a code; clean cart total 149.99 with no automatic discount.
- sonnet_agent · esun-tpu-lw · availability: said 'unclear', right 'unavailable'. The page offers no way to order (Inquiry only, no price, no cart).
- worker · baseus-blade-h1-100w-20000mah · price: said 51.99, right 89.99. Sale price $89.99 USD, regular $99.99, SOLD OUT; product JSON/LD 89.99; no 51.99 anywhere on the page; cart add refused because sold out.
- worker · blackview-active-10-pro · identity: said 'different_variant', right 'match'. US view (/en-us/, USD) lists 12GB+256GB as a selectable capacity (out of stock); the default no-US-switch view is the GB market
- worker · blackview-active-10-pro · list_price: said None, right 689.99. US view shows regular price $689.99 USD crossed out
- worker · blackview-active-10-pro · price: said None, right 479.99. US view shows sale price $479.99 USD for 12GB+256GB (Out of stock); a price is shown, so not null
- worker · bluetti-apex-300-b300k-home-backup-kit-single · identity: said 'different_variant', right 'match'. Kit URL renders the Apex 300 page; 'Apex 300 + B300K + Home Backup Kit（Single Apex 300）' US$3,399.00 is selectable in its option list (Out of Stock, like every 
- worker · bougerv-arch2-200w · price: said 249.99, right 225.0. 1PC variant $249.99 on the page; clean no-code curl cart applies automatic 'GGP10' 10% (discount_codes empty), total $225.00
- worker · esun-tpu-lw · availability: said 'unclear', right 'unavailable'. The page offers no way to order (Inquiry only, no price, no cart).
- worker · esun-tpu-lw · identity: said 'match', right 'not_a_product_page'. esun3dstore.com/products/tpu-lw 301-redirects to www.esun3d.com/etpu-lw-product, a brand info page (1.75 mm, 0.75 kg spool) with an 'Inquiry' button, no price, 
- worker · hcalory-tb2s-plus · price: said 199.99, right 188.0. buy box $199.99 (was $331.99), item now Sold out so no cart test; header shows 'EXTRA 6% OFF' and 3 in-stock heaters each got automatic '2026 Cyber Monday 6% OF
- worker · lofree-flow-lite-2-100 · price: said 119.0, right 101.15. Page 'Sale price $119.00'; banner '15% off keyboards'; a cookie-less curl cart and a fresh Chrome cart for White / US (ANSI) both apply automatic '15% Off Keybo
- worker · redodo-12v-100ah-trolling-motor-low-temp · price: said 233.99, right 222.3. 1 Pack $233.99; clean no-code cart applies '5% OFF Auto-Applied', total $222.30
- worker · rexing-r4-pro · price: said 224.0, right 204.0. Page sale $224.00 (regular $319.99); cookie-less curl cart and fresh Chrome cart with quantity 1 apply automatic 'Buy More, Save More – $20 Off' -> 204.00 witho
- worker · tenways-cgo600-pro-c · availability: said 'unclear', right 'in_stock'. both 8-Speed Chain variants available; rendered buy box shows active Add to cart and 'Ships in 3-5 business days from the United States'
- worker · vividstorm-s-pro-floor-rising-ust-alr · price: said 1774.0, right 1383.72. 72in variant $1,774; clean no-code cart applies automatic 'VSBFC22FF' 22% (discount_codes empty), total $1,383.72
- worker_v2 · esun-tpu-lw · availability: said 'unclear', right 'unavailable'. The page offers no way to order (Inquiry only, no price, no cart).
- worker_v2 · esun-tpu-lw · identity: said 'match', right 'not_a_product_page'. esun3dstore.com/products/tpu-lw 301-redirects to www.esun3d.com/etpu-lw-product, a brand info page (1.75 mm, 0.75 kg spool) with an 'Inquiry' button, no price, 
- worker_v2 · hcalory-tb2s-plus · price: said 199.99, right 188.0. buy box $199.99 (was $331.99), item now Sold out so no cart test; header shows 'EXTRA 6% OFF' and 3 in-stock heaters each got automatic '2026 Cyber Monday 6% OF
- worker_v2 · lofree-flow-lite-2-100 · list_price: said 119.0, right None. No crossed-out figure on the product page and compare_at_price is empty for every variant; 119.00 is the price before the cart-only automatic discount.
