# Shopper-view read test 2026-12-05: score

| Source | Fields right | Wrong | Unsettled | Accuracy |
|---|---|---|---|---|
| worker | 166 | 18 | 4 | 90.2% |
| baseline | 156 | 28 | 4 | 84.8% |
| auditor | 180 | 4 | 4 | 97.8% |

## By field (right / wrong)

| Field | worker | baseline | auditor |
|---|---|---|---|
| identity | 37 / 2 | 39 / 0 | 38 / 1 |
| price | 32 / 7 | 30 / 9 | 38 / 1 |
| list_price | 37 / 3 | 29 / 11 | 38 / 2 |
| availability | 38 / 2 | 36 / 4 | 40 / 0 |
| sold_by_amazon | 14 / 0 | 14 / 0 | 14 / 0 |
| others_from | 8 / 4 | 8 / 4 | 12 / 0 |

## Wrong answers

- auditor · esun-tpu-lw · identity: said 'not_a_product_page', right 'match'. URL redirects to esun3d.com/etpu-lw-product, the store's product page for TPU-LW 1.75 mm 0.75 kg on the same template as buyable items (colour picker, wish list
- auditor · fiio-dm13-bt · list_price: said 159.99, right None. No crossed-out figure with the new item. The struck-through $159.99 is labelled 'New Condition Price' and sits beside the used offer.
- auditor · fiio-dm13-bt · price: said 141.0, right None. New offer's price is hidden: 'See price in cart' / 'Add to cart to see product details'. $141.00 is the Used - Like New offer. Not cart-read (Amazon rule). The 
- auditor · ugreen-nexode-pro-160w-retractable-cable-charger · list_price: said None, right 149.99. $149.99 is struck through beside $99.98 in the sticky bar and shown as Regular price in the cart.
- baseline · autel-evo-ii-dual-640t-v3-rugged-bundle · list_price: said None, right 4399.0. Rendered page shows $4,399.00 with line-through beside $4,199.00 ('Winter Sale Save $200 ... Discount applied automatically'); a clean cart confirms $4,199.00 w
- baseline · baseus-blade-hd-laptop-power-bank-amazon · list_price: said None, right 89.99. Buy box shows $53.95 -40% with 'List Price: $89.99' struck through.
- baseline · baseus-blade-hd-laptop-power-bank-amazon · others_from: said 53.95, right 89.99. 'New (4) from $53.95' counts the featured offer itself ($53.95, Baseus Brand Store). The three other new offers in the list are all $89.99 (Baseus Brand Store t
- baseline · blackview-active-10-pro · availability: said 'in_stock', right 'sold_out'. US view: 'Out of stock', button 'Sold Out'; every variant unavailable in the US market. In stock only appears on the UK (GBP) view for 12GB+512GB Black.
- baseline · blackview-active-10-pro · list_price: said None, right 689.99. US view shows Regular price $689.99 USD.
- baseline · blackview-active-10-pro · price: said None, right 479.99. US view shows Sale price $479.99 USD for 12GB+256GB.
- baseline · bluetti-apex-300-b300k-home-backup-kit-single · list_price: said 3399.0, right None. Rendered page has no struck-through figure; only US$3,399.00 is shown. compare_at in the product data equals the price.
- baseline · bougerv-arch2-200w · price: said 249.99, right 225.0. Buy box $249.99 (compare $279.99); cart applies an automatic 10% ('GGP10') with no code entered, also in a fresh cookie-less session: line total $225.00.
- baseline · ecoflow-trail-300-dc · list_price: said None, right 199.0. Buy box shows $158.07 -21% with 'List Price: $199.00' struck through; single-row buy box, not a Prime price.
- baseline · esun-tpu-lw · availability: said 'unclear', right 'unavailable'. No price and no add to cart, only 'Inquiry'; all colours carry the out-of-stock class but the page never says sold out in visible text. Cannot be ordered.
- baseline · fiio-dm13-bt · others_from: said 141.0, right 159.99. Other-sellers list: Used - Like New $141.00, then new offers from $159.99 (Zentra, FiiODirect, Zorro Sounds, All About Office). Used does not count.
- baseline · fiio-dm13-bt · price: said 141.0, right None. New offer's price is hidden: 'See price in cart' / 'Add to cart to see product details'. $141.00 is the Used - Like New offer. Not cart-read (Amazon rule). The 
- baseline · gamakay-tk75-tmr · list_price: said None, right 159.99. Buy box shows Regular price $159.99 beside Sale price $99.99 (-38%).
- baseline · jackery-explorer-5000-plus · availability: said 'in_stock', right 'ships_later'. Orderable (Add to cart, Buy Now, $3,499.00), but the availability line is blank rather than 'In Stock' and delivery reads 'FREE delivery January 7 - 8. Arrives 
- baseline · lofree-flow-lite-2-100 · list_price: said None, right 119.0. Cart shows 'Sale price $101.15 / Regular price $119.00'. On the product page $119.00 is not struck through, which is the basis for null.
- baseline · lofree-flow-lite-2-100 · price: said 119.0, right 101.15. Page shows $119.00; cart applies '15% Off Keyboards - December Holiday Sale' automatically (fresh cookie-less session too): $101.15.
- baseline · marshall-minor-iv · availability: said 'unclear', right 'in_stock'. 'Add to Bag' is live, 'Free Delivery Estimated: 2 Business Days', schema availability InStock.
- baseline · marshall-minor-iv · list_price: said None, right 159.99. 'Regular Price: $ 159.99' is shown beside the discounted price.
- baseline · marshall-minor-iv · price: said None, right 79.99. Page shows 'Discounted Price: $ 79.99' on the Black Minor IV (pid 1006653) and on the Add to Bag button.
- baseline · redodo-12v-100ah-trolling-motor-low-temp · list_price: said None, right 359.99. Page shows '$233.99 $359.99 Save 35%' for 1 Pack.
- baseline · redodo-12v-100ah-trolling-motor-low-temp · price: said 233.99, right 222.3. Page: $233.99 for 1 Pack. A clean cart with no code or discount cookie applies '5% OFF Auto-Applied': $222.30.
- baseline · rexing-r4-pro · price: said 224.0, right 204.0. Page shows $224.00 (compare $319.99); cart with one unit applies 'Buy More, Save More - $20 Off' automatically (fresh cookie-less session too): total $204.00.
- baseline · synology-ds124 · others_from: said 159.99, right 169.99. $159.99 is the featured offer from Amazon.com itself ('New & Used (43) from $159.99'). Lowest new offer from another seller across all 5 offer pages is $169.99 
- baseline · tenways-cgo600-pro-c · list_price: said None, right 1899.0. Buy box shows $1,599 with $1,899 struck through for 8-Speed - Chain.
- baseline · ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon · others_from: said 93.49, right None. All 11 other offers are Used (Good $93.49 up to Like New $104.49); the New filter returns only the featured offer. $93.49 is a used price.
- baseline · ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon · price: said 75.99, right 109.99. Buy box has two rows: 'Prime Member Price $75.99 - This price is exclusively for Amazon Prime members' and 'Regular Price $109.99'. Prime prices do not count.
- baseline · vividstorm-s-pro-floor-rising-ust-alr · list_price: said None, right 2174.0. $2,174.00 is shown as the compare-at beside $1,774.00 for the 72 in variant.
- baseline · vividstorm-s-pro-floor-rising-ust-alr · price: said 1774.0, right 1383.72. Page: $1,774.00 for 72 in with '22% OFF ... Add to Cart for Extra Savings'. A clean cart with no code applies 'VSBFC22FF' 22% automatically: $1,383.72.
- worker · baseus-blade-h1-100w-20000mah · price: said 51.99, right 89.99. Page shows Sale price $89.99, Regular $99.99, SOLD OUT; 51.99 is nowhere on the page.
- worker · baseus-blade-hd-laptop-power-bank-amazon · others_from: said 53.95, right 89.99. 'New (4) from $53.95' counts the featured offer itself ($53.95, Baseus Brand Store). The three other new offers in the list are all $89.99 (Baseus Brand Store t
- worker · blackview-active-10-pro · identity: said 'different_variant', right 'match'. US view (/en-us/, USD): picker offers 12GB+256GB, preselected. The plain URL in the Agent Chrome renders the UK market (localization=GB cookie) with 12GB+512GB 
- worker · blackview-active-10-pro · list_price: said None, right 689.99. US view shows Regular price $689.99 USD.
- worker · blackview-active-10-pro · price: said None, right 479.99. US view shows Sale price $479.99 USD for 12GB+256GB.
- worker · bluetti-apex-300-b300k-home-backup-kit-single · identity: said 'different_variant', right 'match'. URL keeps its handle and title; the Apex 300 option picker lists 'Apex 300 + B300K + Home Backup Kit (Single Apex 300) US$3,399.00' (marked Out of Stock); produ
- worker · bougerv-arch2-200w · price: said 249.99, right 225.0. Buy box $249.99 (compare $279.99); cart applies an automatic 10% ('GGP10') with no code entered, also in a fresh cookie-less session: line total $225.00.
- worker · esun-tpu-lw · availability: said 'unclear', right 'unavailable'. No price and no add to cart, only 'Inquiry'; all colours carry the out-of-stock class but the page never says sold out in visible text. Cannot be ordered.
- worker · fiio-dm13-bt · others_from: said 141.0, right 159.99. Other-sellers list: Used - Like New $141.00, then new offers from $159.99 (Zentra, FiiODirect, Zorro Sounds, All About Office). Used does not count.
- worker · lofree-flow-lite-2-100 · list_price: said None, right 119.0. Cart shows 'Sale price $101.15 / Regular price $119.00'. On the product page $119.00 is not struck through, which is the basis for null.
- worker · lofree-flow-lite-2-100 · price: said 119.0, right 101.15. Page shows $119.00; cart applies '15% Off Keyboards - December Holiday Sale' automatically (fresh cookie-less session too): $101.15.
- worker · redodo-12v-100ah-trolling-motor-low-temp · price: said 233.99, right 222.3. Page: $233.99 for 1 Pack. A clean cart with no code or discount cookie applies '5% OFF Auto-Applied': $222.30.
- worker · rexing-r4-pro · price: said 224.0, right 204.0. Page shows $224.00 (compare $319.99); cart with one unit applies 'Buy More, Save More - $20 Off' automatically (fresh cookie-less session too): total $204.00.
- worker · synology-ds124 · others_from: said 159.99, right 169.99. $159.99 is the featured offer from Amazon.com itself ('New & Used (43) from $159.99'). Lowest new offer from another seller across all 5 offer pages is $169.99 
- worker · tenways-cgo600-pro-c · availability: said 'unclear', right 'in_stock'. Add to cart enabled; 'Ships in 3-5 business days from the United States'; no pre-order or delay wording.
- worker · ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon · others_from: said 93.49, right None. All 11 other offers are Used (Good $93.49 up to Like New $104.49); the New filter returns only the featured offer. $93.49 is a used price.
- worker · ugreen-nexode-pro-160w-retractable-cable-charger · list_price: said None, right 149.99. $149.99 is struck through beside $99.98 in the sticky bar and shown as Regular price in the cart.
- worker · vividstorm-s-pro-floor-rising-ust-alr · price: said 1774.0, right 1383.72. Page: $1,774.00 for 72 in with '22% OFF ... Add to Cart for Extra Savings'. A clean cart with no code applies 'VSBFC22FF' 22% automatically: $1,383.72.
