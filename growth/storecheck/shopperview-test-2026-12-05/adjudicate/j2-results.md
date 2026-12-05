# j2 adjudication, read 2026-12-05 ~15:10-15:30 PT

How the pages were read
- Amazon: signed-out curl reads of each /dp/ page and its "other sellers" list (aodAjaxMain), no cart. All six pages came back whole (delivery ZIP by IP: Sunnyvale 94086). When I then opened two of them in the agent's Chrome to double-check, Amazon served its "Click the button below to continue shopping" interstitial, so I stopped reading Amazon there and did not click through. Every Amazon ruling below rests on the curl reads alone.
- Shopify stores (VIVIDSTORM, Redodo, Autel): product page + product .js, then the item added to a throwaway cookie-jar cart with no code and no discount cookie, cart read, cart emptied. BLUETTI and Autel also rendered in a background tab of the agent's Chrome. Marshall: curl.

Per question
1. baseus list_price: B (89.99). "$53.95 -40%, List Price: $89.99" struck through.
2. baseus others_from: B (89.99). Widget says "New (4) from $53.95", but $53.95 is the featured offer itself; the other three new offers are all $89.99 (Baseus Brand Store x2, Camp & Co.).
3. fiio price: B (null). Page hides the new price ("See price in cart"); $141.00 is the Used - Like New offer. Not cart-read (Amazon rule). The used row labels $159.99 as "New Condition Price", so the hidden price is probably $159.99, unverified.
4. fiio list_price: B (null). The struck-through $159.99 is "New Condition Price" beside the used offer, not a list price for the new item.
5. fiio others_from: A (159.99). Lowest new offer from another seller is $159.99 (Zentra, FiiODirect, Zorro Sounds, All About Office); $141.00 is used.
6. ugreen price: A (109.99). $75.99 is labelled "Prime Member Price ... exclusively for Amazon Prime members"; "Regular Price $109.99".
7. ugreen list_price: both defensible, definition gap. "List Price: $109.99" is struck through on the page, but only beside the Prime-only $75.99; the Regular Price row ($109.99) has no crossed-out figure. Literal reading gives 109.99, non-member reading gives null. Either way there is no discount to show at the non-member price.
8. ugreen others_from: A (null). All 11 other offers are Used (from $93.49); the New filter returns only the featured offer.
9. ecoflow list_price: B (199.00). "$158.07 -21%, List Price: $199.00" struck through, not a Prime price.
10. synology others_from: A (169.99). $159.99 is Amazon.com's own featured offer; lowest new offer from another seller is $169.99 (Neutron USA, +$9.99 delivery; checked all 5 offer pages). Lowest with delivery included is $179.92 (Technology Galaxy, free delivery).
11. jackery availability: B (ships_later), moderate confidence. Add to cart / Buy Now are live, the availability line is blank (no "In Stock"), and delivery reads "FREE delivery January 7 - 8. Arrives after Christmas", sold and shipped by Jackery Inc. No pre-order wording.
12. bluetti identity: A (match). The URL keeps its own handle and title and the page lists "Apex 300 + B300K + Home Backup Kit (Single Apex 300) US$3,399.00" as an option in the Apex 300 picker (marked Out of Stock); product .js has that single variant.
13. bluetti list_price: B (null). Nothing struck through on the rendered page; compare_at in the data equals the price (3399).
14. vividstorm price: A (1383.72). Page shows $1,774.00 (72 in) with "22% OFF ... Add to Cart for Extra Savings"; a clean cart with no code applies "VSBFC22FF" 22% by itself: $1,383.72.
15. vividstorm list_price: B (2174.00). $2,174.00 shown as the compare-at beside $1,774.00.
16. redodo price: A (222.30). Page $233.99 (1 Pack); a clean cart applies "5% OFF Auto-Applied": $222.30.
17. redodo list_price: B (359.99). "$233.99 $359.99 Save 35%".
18. marshall price: B (79.99). "Discounted Price: $ 79.99", Black, pid 1006653.
19. marshall list_price: A (159.99). "Regular Price: $ 159.99" beside it.
20. marshall availability: A (in_stock). "Add to Bag", "Free Delivery Estimated: 2 Business Days", schema InStock.
21. autel list_price: B (4399.00). $4,399.00 is struck through (line-through) beside "$4,199.00 ... Discount applied automatically"; the cart confirms $4,199.00 with no code.

```json
{"items": [
 {"slug": "baseus-blade-hd-laptop-power-bank-amazon", "field": "list_price", "correct": ["B"], "value": 89.99, "why": "Buy box shows $53.95 -40% with 'List Price: $89.99' struck through."},
 {"slug": "baseus-blade-hd-laptop-power-bank-amazon", "field": "others_from", "correct": ["B"], "value": 89.99, "why": "'New (4) from $53.95' counts the featured offer itself ($53.95, Baseus Brand Store). The three other new offers in the list are all $89.99 (Baseus Brand Store twice, Camp & Co.)."},
 {"slug": "fiio-dm13-bt", "field": "price", "correct": ["B"], "value": null, "why": "New offer's price is hidden: 'See price in cart' / 'Add to cart to see product details'. $141.00 is the Used - Like New offer. Not cart-read (Amazon rule). The used row shows 'New Condition Price: $159.99', so the hidden price is probably 159.99, unverified."},
 {"slug": "fiio-dm13-bt", "field": "list_price", "correct": ["B"], "value": null, "why": "No crossed-out figure with the new item. The struck-through $159.99 is labelled 'New Condition Price' and sits beside the used offer."},
 {"slug": "fiio-dm13-bt", "field": "others_from", "correct": ["A"], "value": 159.99, "why": "Other-sellers list: Used - Like New $141.00, then new offers from $159.99 (Zentra, FiiODirect, Zorro Sounds, All About Office). Used does not count."},
 {"slug": "ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon", "field": "price", "correct": ["A"], "value": 109.99, "why": "Buy box has two rows: 'Prime Member Price $75.99 - This price is exclusively for Amazon Prime members' and 'Regular Price $109.99'. Prime prices do not count."},
 {"slug": "ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon", "field": "list_price", "correct": ["A", "B"], "value": 109.99, "why": "Definition gap, neither is a misread. 'List Price: $109.99' is struck through on the page, but only beside the Prime-only $75.99; the Regular Price row ($109.99) shows nothing crossed out. Literal reading 109.99, non-member reading null; it equals the price either way."},
 {"slug": "ugreen-40gbps-m-2-nvme-enclosure-with-cooling-fan-amazon", "field": "others_from", "correct": ["A"], "value": null, "why": "All 11 other offers are Used (Good $93.49 up to Like New $104.49); the New filter returns only the featured offer. $93.49 is a used price."},
 {"slug": "ecoflow-trail-300-dc", "field": "list_price", "correct": ["B"], "value": 199.0, "why": "Buy box shows $158.07 -21% with 'List Price: $199.00' struck through; single-row buy box, not a Prime price."},
 {"slug": "synology-ds124", "field": "others_from", "correct": ["A"], "value": 169.99, "why": "$159.99 is the featured offer from Amazon.com itself ('New & Used (43) from $159.99'). Lowest new offer from another seller across all 5 offer pages is $169.99 (Neutron USA, plus $9.99 delivery); lowest with delivery included is $179.92 (Technology Galaxy)."},
 {"slug": "jackery-explorer-5000-plus", "field": "availability", "correct": ["B"], "value": "ships_later", "why": "Orderable (Add to cart, Buy Now, $3,499.00), but the availability line is blank rather than 'In Stock' and delivery reads 'FREE delivery January 7 - 8. Arrives after Christmas' (sold and shipped by Jackery Inc, ZIP 94086). No pre-order wording. Moderate confidence: Amazon gives a late delivery date, not a ship-later sentence."},
 {"slug": "bluetti-apex-300-b300k-home-backup-kit-single", "field": "identity", "correct": ["A"], "value": "match", "why": "URL keeps its handle and title; the Apex 300 option picker lists 'Apex 300 + B300K + Home Backup Kit (Single Apex 300) US$3,399.00' (marked Out of Stock); product data has that single variant."},
 {"slug": "bluetti-apex-300-b300k-home-backup-kit-single", "field": "list_price", "correct": ["B"], "value": null, "why": "Rendered page has no struck-through figure; only US$3,399.00 is shown. compare_at in the product data equals the price."},
 {"slug": "vividstorm-s-pro-floor-rising-ust-alr", "field": "price", "correct": ["A"], "value": 1383.72, "why": "Page: $1,774.00 for 72 in with '22% OFF ... Add to Cart for Extra Savings'. A clean cart with no code applies 'VSBFC22FF' 22% automatically: $1,383.72."},
 {"slug": "vividstorm-s-pro-floor-rising-ust-alr", "field": "list_price", "correct": ["B"], "value": 2174.0, "why": "$2,174.00 is shown as the compare-at beside $1,774.00 for the 72 in variant."},
 {"slug": "redodo-12v-100ah-trolling-motor-low-temp", "field": "price", "correct": ["A"], "value": 222.3, "why": "Page: $233.99 for 1 Pack. A clean cart with no code or discount cookie applies '5% OFF Auto-Applied': $222.30."},
 {"slug": "redodo-12v-100ah-trolling-motor-low-temp", "field": "list_price", "correct": ["B"], "value": 359.99, "why": "Page shows '$233.99 $359.99 Save 35%' for 1 Pack."},
 {"slug": "marshall-minor-iv", "field": "price", "correct": ["B"], "value": 79.99, "why": "Page shows 'Discounted Price: $ 79.99' on the Black Minor IV (pid 1006653) and on the Add to Bag button."},
 {"slug": "marshall-minor-iv", "field": "list_price", "correct": ["A"], "value": 159.99, "why": "'Regular Price: $ 159.99' is shown beside the discounted price."},
 {"slug": "marshall-minor-iv", "field": "availability", "correct": ["A"], "value": "in_stock", "why": "'Add to Bag' is live, 'Free Delivery Estimated: 2 Business Days', schema availability InStock."},
 {"slug": "autel-evo-ii-dual-640t-v3-rugged-bundle", "field": "list_price", "correct": ["B"], "value": 4399.0, "why": "Rendered page shows $4,399.00 with line-through beside $4,199.00 ('Winter Sale Save $200 ... Discount applied automatically'); a clean cart confirms $4,199.00 with no code."}
]}
```
