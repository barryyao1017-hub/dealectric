```json
{"items": [
 {
  "slug": "anker-solix-s2000",
  "page_product": "Anker SOLIX S2000 Portable Power Station; option \"S2000 Portable Power Station\" ×1 selected",
  "identity": "match",
  "identity_note": "URL stays on www.ankersolix.com and adds ?varId=61956118872394; the page opens on the single-unit option (\"Starter Choice: S2000 Portable Power Station\"). Headless store: <page path>.js is a 404, so variants were read from the rendered option list.",
  "price": 699.99,
  "list_price": 999.99,
  "cart_total": 699.99,
  "auto_discounts": [
   {"label": "WSTDQ4S2A1", "amount": 300.00, "applies_in_cart": true, "first_order": false}
  ],
  "availability": "ships_later",
  "ship_words": [
   "Shipping Update Due to high demand, - Orders placed before Nov. 18 will ship within 2 - 3 weeks. - Orders placed on or after Nov. 19 will ship within 4-7 weeks. - Orders placed on or after Nov. 26 will ship within 7-13 weeks.",
   "Fast, Free Shipping"
  ],
  "ships_text": "within 7–13 weeks",
  "ships_date": "2027-03-12",
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page (title \"... - Anker SOLIX US\"): \"$699.99 Saved $300.00\", \"$300.00 OFF\", \"$999.99\" shown beside the offer tabs (the element itself is not struck through), option card \"S2000 Portable Power Station $699.99 Saved $300.00\", \"Total Price $699.99 Saved $300.00\", visible \"Add to Cart\" and \"Buy Now\"; no pre-order, sold-out or notify wording on the page. page Shipping Update: \"Orders placed on or after Nov. 26 will ship within 7-13 weeks.\" (ships_date = 2026-12-11 + 13 weeks). cart drawer after the page's Add to Cart, no code typed: \"Anker SOLIX S2000 Portable Power Station $699.99 $999.99 Save $300.00 WSTDQ4S2A1 ( -$300.00)\", \"Subtotal $999.99 ... Discount Applied: -$300.00 ... Total: $699.99\"; the store attached WSTDQ4S2A1 itself on add. Page also announces \"Get an Extra 5% Off - Buy 4+ of the same option\" (not for one unit). Cart line removed (trash button, then \"Confirm\" in the \"Are you sure you want to delete this item?\" dialog); drawer then read \"Your Cart is Ready! Shop Now\".",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["ships"]},
  "why": "The page gives only a wait, \"Orders placed on or after Nov. 26 will ship within 7-13 weeks.\" (Shipping Update block), and no calendar date, so Haiku's \"within 7–13 weeks\" is the store's wording while the script's \"Mar 12\" is its own sum presented as a date. The two read the same line; the script's 2027-03-12 is the right end of the window for a read today (Dec 11 + 13 weeks), and Haiku's 2027-03-11 is one day short of that.",
  "read_at": "2026-12-11T06:23:50Z"
 },
 {
  "slug": "anker-solix-s5000-plus-expansion-battery-plus-2-400w-solar-panel",
  "page_product": "Anker SOLIX S5000 Portable Power Station (UL9540 and UL9540A Certified); setup \"S5000 + Expansion Battery + 2× 400W Solar Panel\" ×1 selected",
  "identity": "match",
  "identity_note": "us.ankersolix.com/products/s5000-expansion-battery-400w-solar-panel-2 redirects to https://www.ankersolix.com/products/s5000-portable-power-station?o_c=&s_main=BS5101A8&varId=67782784713094, which opens with the \"S5000 + Expansion Battery + 2× 400W Solar Panel\" setup selected (other choices: S5000 alone $3,599.99, S5000 + Expansion Battery $6,099.99). Headless store, no .js.",
  "price": 7699.99,
  "list_price": null,
  "cart_total": 7699.99,
  "auto_discounts": [],
  "availability": "ships_later",
  "ship_words": [
   "Shipping Update - Orders placed on or after December 10th will ship within 14 - 15 weeks. - If your order includes the 400W solar panel, it will ship separately.",
   "Fast, Free Shipping"
  ],
  "ships_text": "within 14 - 15 weeks",
  "ships_date": "2027-03-26",
  "waiting_item": "the store dates only the order (14 - 15 weeks); the 2× 400W solar panel ships separately with no date given",
  "usd_us_store": true,
  "evidence": "page (title \"... - Anker SOLIX US\"): \"$7,699.99\" at the top, setup card \"S5000 + Expansion Battery + 2× 400W Solar Panel $7,699.99\", \"Total Price $7,699.99\", no crossed-out or \"Saved\" figure, visible \"Add to Cart\" and \"Buy Now\"; no pre-order, sold-out or notify wording anywhere on the page. page Shipping Update: \"Orders placed on or after December 10th will ship within 14 - 15 weeks.\" and \"If your order includes the 400W solar panel, it will ship separately.\" (ships_date = 2026-12-11 + 15 weeks). cart drawer after the page's Add to Cart, no code: \"Anker SOLIX S5000 + Expansion Battery + 2× 400W Solar Panel $7,699.99\", \"Subtotal $7,699.99 Shipping FREE ... Total: $7,699.99\", no discount line. Cart line removed and confirmed; drawer then read \"Your Cart is Ready! Shop Now\".",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["ships"]},
  "why": "The page's Shipping Update says \"Orders placed on or after December 10th will ship within 14 - 15 weeks.\" and names no month, so Haiku's \"within 14 - 15 weeks\" / 2027-03-26 (Dec 11 + 15 weeks) matches it. The script quoted the same line but rewrote it as \"late March\", wording the store does not use, and the late = 25th rule then put its date a day early.",
  "read_at": "2026-12-11T06:26:30Z"
 },
 {
  "slug": "anran-g1-2k-4g-lte-solar",
  "page_product": "ANRAN G1 2K 3G/4G LTE Solar Battery Security Camera; Choice: US selected",
  "identity": "match",
  "identity_note": "The first open in a fresh context landed on the homepage (https://anran-cctv.com/, no buy box); the product URL itself answers 200 without a redirect, and the second open stayed on the product page. It opens on Choice \"US\" (others: EU(W), EU(B)).",
  "price": 69.99,
  "list_price": 129.99,
  "cart_total": 69.99,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "Free shipping",
   "4-7 Business Days",
   "Free Shipping Enjoy fast, free delivery on all orders, returns within 30 days."
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"Sale price $69.99 Regular price $129.99\", \"Choice: US\", \"ADD TO CART - $69.99\", \"BUY NOW - $69.99\"; footer \"United States | USD $\". page: \"5% OFF copy:ANRAN2026\" and banner \"Special Code: Christmas10\" are codes, not automatic. page: \"Buy Anran Camera Today / Free shipping 4-7 Business Days\"; no pre-order or sold-out wording. .js: 40443971567693 | US | 6999 | compare 12999 | available true. cart.js after add.js of the US variant, no code: one line \"ANRAN G1 2K 3G/4G LTE Solar Battery Security Camera - US\" 6999, total_price 6999, total_discount 0, no discount applications, no plan line. Cart cleared (item_count 0).",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The product page shows \"Sale price $69.99\" with \"ADD TO CART - $69.99\", .js has the US variant available, and the cart took one unit at $69.99, so it is in stock as Haiku said. The script read the homepage: in a fresh context the first open of this URL lands on https://anran-cctv.com/ (it did for me too), and only a second open shows the product.",
  "read_at": "2026-12-11T06:27:48Z"
 },
 {
  "slug": "anywherecam-eagle-4g-pro",
  "page_product": "Eagle 4G Pro, 4G Surveillance Camera with Pan, Tilt & Zoom (\"Buy Camera + Monthly Plan\"; single Default Title variant)",
  "identity": "match",
  "identity_note": "Opens on https://anywhere.cam/products/eagle-4g-pro; one variant only. The buy box sells the camera with a monthly data plan billed separately (\"Data Plan: $18.67 monthly, Activated when you receive the camera\").",
  "price": 299.00,
  "list_price": null,
  "cart_total": 299.00,
  "auto_discounts": [],
  "availability": "in_stock",
  "ship_words": [
   "In Stock. Ready to ship immediately."
  ],
  "ships_text": null,
  "ships_date": null,
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"Camera: $299.00 due up front\", \"Data Plan: Regular price $18.67 monthly / Activated when you receive the camera\", visible \"Add to Cart\", \"In Stock. Ready to ship immediately.\"; the two \"Pre-Order\" buttons sit under the optional Magnetic and Combo mount kits, not the camera. Shopify.currency USD, country US. .js: 51710480580929 | Default Title | 29900 | compare null | available true. cart.js after add.js, no code: one line \"Eagle 4G Pro\" 29900, total_price 29900, total_discount 0, no discount applications, no plan line. Cart cleared (item_count 0). Pop-up \"Signup for Exclusive Discounts: Receive free ground shipping on your first order\" needs an email sign-up, not counted.",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status"]},
  "why": "The store loads and shows \"In Stock. Ready to ship immediately.\" under a live Add to Cart, .js has the variant available, and the cart took one at $299.00, as Haiku reported. The script never reached the page (DNS_PROBE_FINISHED_NXDOMAIN on its side); anywhere.cam resolves and opens normally now.",
  "read_at": "2026-12-11T06:28:38Z"
 },
 {
  "slug": "anywherecam-eagle-4g-trapper-edition",
  "page_product": "Eagle 4G Trapper Edition; Model Type \"Standard Trapper Edition (for locations with good cell signal) $457\" selected",
  "identity": "match",
  "identity_note": "URL adds ?variant=50733065077057 and opens on the Standard Trapper Edition; the picker also offers Outpost ($557), Refurbished Standard ($409) and Refurbished Outpost ($509).",
  "price": 457.00,
  "list_price": null,
  "cart_total": 457.00,
  "auto_discounts": [],
  "availability": "preorder",
  "ship_words": [
   "Back Order. Ships in 2 weeks.",
   "The Trapper Edition is custom-modified in our headquarters in Colorado. Please allow approximately 2 weeks for our team to fabricate your cameras prior to shipping."
  ],
  "ships_text": "in 2 weeks",
  "ships_date": "2026-12-25",
  "waiting_item": null,
  "usd_us_store": true,
  "evidence": "page: \"Regular price $457.00\" with the Standard model selected, no crossed-out figure; the buy button reads \"Pre-Order\" and the line under it \"Back Order. Ships in 2 weeks.\" (visible; ships_date = 2026-12-11 + 2 weeks). .js: 50733065077057 | Standard Trapper Edition (for locations with good cell signal) $457 | 45700 | compare null | available true. cart.js after add.js of that variant, no code: one line \"Eagle 4G Trapper Edition - Standard Trapper Edition (for locations with good cell signal) $457\" 45700, total_price 45700, total_discount 0, no discount applications. Cart cleared (item_count 0).",
  "winner": "haiku",
  "wrong": {"haiku": [], "script": ["status", "ships"]},
  "why": "The page's buy button for the Standard model reads \"Pre-Order\" with \"Back Order. Ships in 2 weeks.\" beneath it, and the cart took one at $457.00, so Haiku's pre-order / \"in 2 weeks\" is what the store shows (two weeks from today is 2026-12-25, a day after Haiku's date). The script had no read at all: its browser returned DNS_PROBE_FINISHED_NXDOMAIN, while the site opens normally now.",
  "read_at": "2026-12-11T06:29:17Z"
 }
]}
```
