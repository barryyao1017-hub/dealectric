# j1 adjudication results (read 2026-12-05, ~23:15-23:30 UTC)

Method: Shopify product JSON by curl, then each page rendered in a background tab of the Agent Chrome; cart read from a
cookie-less curl session and/or the Agent Chrome (everything added was removed; the UGREEN code the page attached was
dropped again). Amazon served its bot interstitial on the first read, so Amazon was stopped per the brief.

- nuphy-air75-v3 / others_from: unsettled. Amazon returned "Click the button below to continue shopping" (form posts to /errors_page/validateCaptcha) on the first page read; stopped.
- anker-nano-charger-70w-a121a / identity: unsettled. Same Amazon bot check; page not read.
- anker-nano-charger-70w-a121a / others_from: unsettled. Same Amazon bot check; page not read.
- bougerv-arch2-200w / price: B (225.00). Page buy box says $249.99 (was $279.99), but the cart takes 10% off automatically ("GGP10", no code entered) in a brand-new cookie-less session too: line $249.99 -> $225.00.
- baseus-blade-h1-100w-20000mah / price: A (89.99). Page shows Sale price $89.99, Regular $99.99, SOLD OUT. "51.99" appears nowhere on the page.
- gamakay-tk75-tmr / list_price: B (159.99). Buy box shows Regular price $159.99 next to Sale price $99.99 (-38%), all variants.
- ugreen-nexode-pro-160w-retractable-cable-charger / price: neither to the cent; right value 99.99. Buy box prints $149.99 with "Save 33% Code: UL95127"; the sticky bar shows $149.99 struck and $99.98. Clicking the page's Add to Cart from a clean cart attaches UL95127 by itself (no code typed) and the cart reads Sale price $99.99, Regular $149.99, -$50.00. B (99.98) is the page's own figure for that same discount, one cent under the cart; A (149.99) is right only if a printed code the store attaches itself is treated as a printed code (a bare /cart/add.js without the page button gives $149.99).
- ugreen-nexode-pro-160w-retractable-cable-charger / list_price: A (149.99). $149.99 is struck through beside $99.98 in the sticky bar and is the cart's "Regular price". (It would be null only under the reading where the price itself is 149.99.)
- tenways-cgo600-pro-c / list_price: B (1899.00). Buy box shows $1,599 with $1,899 struck through (8-Speed - Chain).
- tenways-cgo600-pro-c / availability: A (in_stock). Add to cart is enabled and the page says "Ships in 3-5 business days from the United States"; no pre-order or later-ship wording.
- esun-tpu-lw / identity: A (match), a judgment call. The old-store URL redirects to https://www.esun3d.com/etpu-lw-product, the new store's own product page for TPU-LW (1.75 mm, 0.75 kg/spool) on the same template as its buyable products (colour picker, wish list, delivery and payment blocks), but with no price and the buy button replaced by "Inquiry"; all three colours carry the template's out-of-stock class. I read that as the item's product page in a not-for-sale state, not a catalog page; B's "not_a_product_page" is defensible on "no buy box".
- esun-tpu-lw / availability: A (unavailable). No price, no add to cart, only "Inquiry"; the page never says "sold out" in visible text. The shopper cannot order it, so it is not unclear.
- blackview-active-10-pro / identity: A (match). On the US view (/en-us/, USD) the picker offers Capacity 12GB+256GB (preselected) and 12GB+512GB; the exact item is selectable there.
- blackview-active-10-pro / price: B (479.99). US view shows Sale price $479.99 USD for 12GB+256GB.
- blackview-active-10-pro / list_price: A (689.99). US view shows Regular price $689.99 USD.
- blackview-active-10-pro / availability: B (sold_out). US view: "Out of stock", button "Sold Out"; both 12GB+256GB colours (and both 512GB) are unavailable in the US market.
  Cause of the split, worth knowing: the Agent Chrome holds a `localization=GB` cookie for store.blackview.hk, so the plain URL renders in GBP (£432 / £589) with 12GB+512GB Black preselected and in stock ("only 5 left"). That is the UK market, not what a US shopper sees. I left the cookie as found.
- lofree-flow-lite-2-100 / price: A (101.15). Page shows $119.00 and a banner "December Holiday Sale - 15% off keyboards"; the cart applies "15% Off Keyboards - December Holiday Sale" automatically (cookie-less session too): $119.00 -> $101.15.
- lofree-flow-lite-2-100 / list_price: A (119.00). The cart shows "Sale price $101.15 / Regular price $119.00". On the product page itself $119.00 is the only figure and is not struck through, which is where null comes from.
- rexing-r4-pro / price: B (204.00). Page shows $224.00 (was $319.99); the cart with one unit applies "Buy More, Save More - $20 Off" automatically (cookie-less session too): Total $204.00. Despite the name it needs no second unit, so it is not a quantity tier.

```json
{"items": [
 {"slug": "nuphy-air75-v3", "field": "others_from", "correct": "unsettled", "value": null, "why": "Amazon served its bot check ('Click the button below to continue shopping', form to /errors_page/validateCaptcha) on the first read; Amazon reading stopped per the brief."},
 {"slug": "anker-nano-charger-70w-a121a", "field": "identity", "correct": "unsettled", "value": null, "why": "Amazon bot check appeared before this page could be read; not read."},
 {"slug": "anker-nano-charger-70w-a121a", "field": "others_from", "correct": "unsettled", "value": null, "why": "Amazon bot check appeared before this page could be read; not read."},
 {"slug": "bougerv-arch2-200w", "field": "price", "correct": ["B"], "value": 225.00, "why": "Buy box $249.99 (compare $279.99); cart applies an automatic 10% ('GGP10') with no code entered, also in a fresh cookie-less session: line total $225.00."},
 {"slug": "baseus-blade-h1-100w-20000mah", "field": "price", "correct": ["A"], "value": 89.99, "why": "Page shows Sale price $89.99, Regular $99.99, SOLD OUT; 51.99 is nowhere on the page."},
 {"slug": "gamakay-tk75-tmr", "field": "list_price", "correct": ["B"], "value": 159.99, "why": "Buy box shows Regular price $159.99 beside Sale price $99.99 (-38%)."},
 {"slug": "ugreen-nexode-pro-160w-retractable-cable-charger", "field": "price", "correct": [], "value": 99.99, "why": "Buy box prints $149.99 with 'Save 33% Code: UL95127'; sticky bar shows $99.98. The page's Add to Cart button attaches UL95127 itself from a clean cart (no code typed): cart reads $99.99 (-$50.00). B is the same discount one cent off; A holds only if a store-attached printed code is not counted."},
 {"slug": "ugreen-nexode-pro-160w-retractable-cable-charger", "field": "list_price", "correct": ["A"], "value": 149.99, "why": "$149.99 is struck through beside $99.98 in the sticky bar and shown as Regular price in the cart."},
 {"slug": "tenways-cgo600-pro-c", "field": "list_price", "correct": ["B"], "value": 1899.00, "why": "Buy box shows $1,599 with $1,899 struck through for 8-Speed - Chain."},
 {"slug": "tenways-cgo600-pro-c", "field": "availability", "correct": ["A"], "value": "in_stock", "why": "Add to cart enabled; 'Ships in 3-5 business days from the United States'; no pre-order or delay wording."},
 {"slug": "esun-tpu-lw", "field": "identity", "correct": ["A"], "value": "match", "why": "URL redirects to esun3d.com/etpu-lw-product, the store's product page for TPU-LW 1.75 mm 0.75 kg on the same template as buyable items (colour picker, wish list, delivery/payment), with no price and 'Inquiry' in place of the buy button. Judgment call: a product page in a not-for-sale state rather than a catalog page."},
 {"slug": "esun-tpu-lw", "field": "availability", "correct": ["A"], "value": "unavailable", "why": "No price and no add to cart, only 'Inquiry'; all colours carry the out-of-stock class but the page never says sold out in visible text. Cannot be ordered."},
 {"slug": "blackview-active-10-pro", "field": "identity", "correct": ["A"], "value": "match", "why": "US view (/en-us/, USD): picker offers 12GB+256GB, preselected. The plain URL in the Agent Chrome renders the UK market (localization=GB cookie) with 12GB+512GB preselected."},
 {"slug": "blackview-active-10-pro", "field": "price", "correct": ["B"], "value": 479.99, "why": "US view shows Sale price $479.99 USD for 12GB+256GB."},
 {"slug": "blackview-active-10-pro", "field": "list_price", "correct": ["A"], "value": 689.99, "why": "US view shows Regular price $689.99 USD."},
 {"slug": "blackview-active-10-pro", "field": "availability", "correct": ["B"], "value": "sold_out", "why": "US view: 'Out of stock', button 'Sold Out'; every variant unavailable in the US market. In stock only appears on the UK (GBP) view for 12GB+512GB Black."},
 {"slug": "lofree-flow-lite-2-100", "field": "price", "correct": ["A"], "value": 101.15, "why": "Page shows $119.00; cart applies '15% Off Keyboards - December Holiday Sale' automatically (fresh cookie-less session too): $101.15."},
 {"slug": "lofree-flow-lite-2-100", "field": "list_price", "correct": ["A"], "value": 119.00, "why": "Cart shows 'Sale price $101.15 / Regular price $119.00'. On the product page $119.00 is not struck through, which is the basis for null."},
 {"slug": "rexing-r4-pro", "field": "price", "correct": ["B"], "value": 204.00, "why": "Page shows $224.00 (compare $319.99); cart with one unit applies 'Buy More, Save More - $20 Off' automatically (fresh cookie-less session too): total $204.00."}
]}
```
