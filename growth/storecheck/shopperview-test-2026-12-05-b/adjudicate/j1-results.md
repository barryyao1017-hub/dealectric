# j1 adjudication results (read 2026-12-05, Agent Chrome background tabs + curl clean carts)

- bluetti-apex-300-b300k-home-backup-kit-single / identity: B (match). URL opens the combined Apex 300 page; "Apex 300 + B300K + Home Backup Kit（Single Apex 300）" US$3,399.00 is one of the options in its picker (all options Out of Stock).
- baseus-blade-h1-100w-20000mah / price: A (89.99). Sale price $89.99 USD, regular $99.99, SOLD OUT; 51.99 appears nowhere in the page; cart add refused (sold out).
- ugreen-nexode-pro-160w-retractable-cable-charger / price: B (149.99). Buy box $149.99; "Save 33%" needs code UL95127; clean cart 149.99 with no discount.
- ugreen-nexode-pro-160w-retractable-cable-charger / list_price: B (null). Buy-box price $149.99 not struck; compare_at = price; the only struck $149.99 is in the sticky bar against the code price $99.98.
- esun-tpu-lw / identity: A (not_a_product_page). URL 301s to www.esun3d.com/etpu-lw-product, a brand catalog page with "Inquiry", no price, no add to cart.
- esun-tpu-lw / availability: A (unavailable). No way to order on the page (Inquiry only, no price).
- lofree-flow-lite-2-100 / price: A (101.15). Page $119.00; clean cart (curl jar and Chrome) applies automatic "15% Off Keyboards - December Holiday Sale" to 101.15 without a code.
- lofree-flow-lite-2-100 / list_price: B (null). No crossed-out or compare-at figure on the page (compare_at_price 0); 119 is the pre-discount cart price, not a shown compare-at.
- rexing-r4-pro / price: B (204.00). Page sale $224.00 (reg $319.99); clean cart with qty 1 applies automatic "Buy More, Save More – $20 Off" -> 204.00, no code.

```json
{"items": [
{"slug": "bluetti-apex-300-b300k-home-backup-kit-single", "field": "identity", "correct": ["B"], "value": "match", "why": "Kit URL renders the Apex 300 page; 'Apex 300 + B300K + Home Backup Kit（Single Apex 300）' US$3,399.00 is selectable in its option list (Out of Stock, like every option); product JSON is this exact kit."},
{"slug": "baseus-blade-h1-100w-20000mah", "field": "price", "correct": ["A"], "value": 89.99, "why": "Sale price $89.99 USD, regular $99.99, SOLD OUT; product JSON/LD 89.99; no 51.99 anywhere on the page; cart add refused because sold out."},
{"slug": "ugreen-nexode-pro-160w-retractable-cable-charger", "field": "price", "correct": ["B"], "value": 149.99, "why": "Buy box $149.99; 'Save 33%' is code UL95127 (copy button) and 26XMAS is a code; clean cart total 149.99 with no automatic discount."},
{"slug": "ugreen-nexode-pro-160w-retractable-cable-charger", "field": "list_price", "correct": ["B"], "value": null, "why": "Buy-box $149.99 is not struck and compare_at equals the price; the only visible struck $149.99 is the sticky bar's comparison to the code price $99.98, i.e. the selling price itself."},
{"slug": "esun-tpu-lw", "field": "identity", "correct": ["A"], "value": "not_a_product_page", "why": "esun3dstore.com/products/tpu-lw 301-redirects to www.esun3d.com/etpu-lw-product, a brand info page (1.75 mm, 0.75 kg spool) with an 'Inquiry' button, no price, no add to cart."},
{"slug": "esun-tpu-lw", "field": "availability", "correct": ["A"], "value": "unavailable", "why": "The page offers no way to order (Inquiry only, no price, no cart)."},
{"slug": "lofree-flow-lite-2-100", "field": "price", "correct": ["A"], "value": 101.15, "why": "Page 'Sale price $119.00'; banner '15% off keyboards'; a cookie-less curl cart and a fresh Chrome cart for White / US (ANSI) both apply automatic '15% Off Keyboards - December Holiday Sale' -> 101.15, no code."},
{"slug": "lofree-flow-lite-2-100", "field": "list_price", "correct": ["B"], "value": null, "why": "No crossed-out figure on the product page and compare_at_price is empty for every variant; 119.00 is the price before the cart-only automatic discount."},
{"slug": "rexing-r4-pro", "field": "price", "correct": ["B"], "value": 204.0, "why": "Page sale $224.00 (regular $319.99); cookie-less curl cart and fresh Chrome cart with quantity 1 apply automatic 'Buy More, Save More – $20 Off' -> 204.00 without a code."}
]}
```
