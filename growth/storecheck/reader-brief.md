# Store page read: what a US shopper sees today

You read store pages for Dealectric's daily store check (`tools/storecheck/agentread.py` gives you this brief, a list
of products and a results path). For each product, open its store page and record what a US shopper ordering that
exact product today would find. You are not told what our records say; read only the live store. (Barry 12-06: the
store check reads store products with Haiku agents on this brief; it scored 99% of fields right in the 12-05/06 test,
`growth/storecheck/shopperview-test-2026-12-05-b/report.md`.)

Your list is a JSON file of {slug, product, variant, url}. "product" names the exact item (model, size, bundle, pack
count); "variant" is the store's variant name when we know it. Open "url"; if it lands on something else, record what
it lands on.

## Required steps for every product
1. Read the product page: the rendered text, and on Shopify stores also `<page path>.js` (the variants: title, price,
   compare_at_price, available).
2. US view: your browser context is fresh, so the store should open in the US. If it opens in another region or
   currency anyway, switch to United States / USD (the site's region picker, a /en-us/ or /us/ path, or a "US
   customers" banner) and read that view. usd_us_store false if you could not.
3. Add exactly one unit of this item to the cart with NO code and read the cart line and total (Shopify:
   `/cart/add.js` then `/cart.js`; elsewhere the page's own Add to Cart, then the cart page). Stores often take an
   automatic discount only in the cart. Then remove it. Never start checkout. Skip this step when the item is sold out.
4. Never type a coupon code. Never log in, never enter personal details, never solve a captcha or bot check: if one
   appears, give what you have, "blocked" where you could not read, and say "bot check" in evidence.

## Fields, per product
- page_product: what the page actually sells, with the variant shown as selected.
- identity: "match" if the page sells that exact item (with a variant picker, the item is available to select there;
  say in identity_note which variant the page opens on); "different_variant" (only another variant/colour/size/bundle);
  "different_product"; "not_a_product_page" (home, collection, 404, a catalog page with no buy box, a redirect to a
  brand info page); "blocked". A page that also offers other products in an "Options" or "bundle" switcher still sells
  this item if this item is one of the choices.
- price: the buy-box or sale price for this exact item (the named variant, from the variants list if it is not the
  one selected), in USD, before any code and before cart-only discounts. A sold-out item that still shows a price:
  that price. No price shown: null. A "from $X" banner or comparison table is not the buy-box price.
- list_price: the crossed-out / compare-at figure shown with the item on the product page, else null (a figure crossed
  out only in the cart is not a list price).
- cart_total: what the cart charged for the one unit with no code, after any automatic discount; null if not carted.
- auto_discounts: every discount the store took or announces without a code, each {label (as the cart or page names
  it), amount, applies_in_cart (true/false), first_order (true when it is a first-order / new-customer offer)}. A
  code the store attaches by itself only when the shopper clicks something is not automatic.
- availability: in_stock / ships_later (orderable now, store says it ships later without calling it a pre-order) /
  preorder (store calls it pre-order or reservation) / sold_out / unavailable (cannot be ordered here at all) / unclear.
  For a variant page, the named variant's availability.
  "Out of Stock" on the main button, or Add to cart / Buy Now there but greyed out, is sold_out. On BLUETTI's pages the
  other Buy Now and Add to cart buttons belong to other products further down, and "Free Local Shipping" is printed on
  sold-out products too (12-26: the AC180 was read as in stock this way).
- ship_words: the store's own shipping/dispatch/release wording for this item, quoted exactly (for kits, every part's
  notice including footnotes; for a free gift or included part that ships later, its notice too).
- ships_text and ships_date (only when ships_later or preorder): ships_text as "Jan 19" (three-letter month, no year)
  or "late January" / "mid-February" / "early December", or the store's own wait ("within 7–13 weeks"); ships_date
  your best ISO date (early = 5th, mid = 15th, late = the month's last day; a date with no year is the next one after today; for a
  wait, today plus the longest figure), null if none given. For a kit, the date its LAST part ships, and
  waiting_item names that part ("the 200 W panel").
- usd_us_store: false if you could only read another currency or region.
- store_sale (Barry 12-16, seasonal sales): a sale event the store runs or announces that a US shopper sees on this page
  or the store's top banner, else null: {"name" (as the store words it, "Holiday Sale"), "headline" ("up to 40% off
  power stations"), "start" and "end" (ISO dates when the store prints them, else null; "ends Dec 26" with no year is
  the next Dec 26), "url" (the sale page the banner links, if any), "announced" (true when it has not started),
  "evidence" (the banner text, quoted)}. Only a named, time-limited sale; a standing "10% off your first order" or a
  plain "Free shipping" bar is not one. Do not hunt for it: what is on the pages you already open.
- evidence: one short quote per field you filled, saying where (page, .js, cart).

Traps: Shopify opens a default variant (price the one the product names); "pre-order" vs "orders ship within N weeks" A page that did not load (HTTP 429, a blank page, a browser error) is identity "blocked", never "different_product" (12-16: UGREEN DXP4800 Pro). A "Configure and order" or "Customize" button is the buy path, not a missing buy box: follow it to the review step, which shows the price, stock and an Add to cart, and read those (12-20: Wooting Two HE was called "not_a_product_page").
(quote the store); a kit can carry two ship notices; a hidden "pre-order" block in the page source is not what the
shopper sees (read the rendered text); another product's "sold out" on the same page (add-ons, recommendations) is not
this item's; a protection plan or gift line the store adds to the cart is not the item; a "Region" or warehouse picker
(GL.iNet: "US warehouse" vs "CN warehouse") means cart the variant a US shopper is offered, not the .js default, and a
cart line "cannot be delivered to your region" means you carted the wrong warehouse, not that the item is sold out;
an "Out of stock" element in the page source can be hidden (Hcalory: display none beside a visible Add To Cart): when
.js says available and Add to Cart shows, add one to the cart before calling it sold out, and when the cart takes it,
it is in stock; a dispatch timeline ("Ordered Dec 6th / Order Ready Dec 7th–8th / Delivered Dec 16th–18th", FOPO) is
the store's normal handling time, not a pre-order or a ship-later notice; a "Pre-Order" or "Est. ship" label inside a
showcase or recommendation grid belongs to the product it sits under, not this item (Autel); a month and day with no
year that is already past when you read it ("ships late Nov", "estimated to ship around June 26" read in December) is a
stale notice, never next year's date: give ships_date null, quote it, and weigh it against the page's other lines
("Only 18 left", "delivered Dec 08 - Dec 12" means it ships now) (Redodo, Oukitel, BLUETTI). But a month that comes
AFTER the current month in the calendar's next turn is a coming date: BLUETTI writes month.day ("expected to ship in
1.20", "*200W panel ships from 1.19", "ships 12.25"), so "1.20" read in December is Jan 20 of next year, never a passed
date (SORA 500, 12-07). A kit's part notice sits in the bundle picker under the kit's own card ("*200W panel ships from
1.19" under "Elite 200 V2 + 200W Solar"), not in the station's banner: open the kit's variant and read its card; the kit
ships with its latest part (Elite 200 V2 kits, 12-07). A "PRE-ORDER" badge or "Estimated dispatch" line on the selected
kit's own option is this item's, even when the banner names only the station (ALLPOWERS R2500 V2 + 2×SP037, 12-07). A
shipping notice that names a year already gone or another product ("We are so sorry that B300 will be postponed to 2022
... The Rest Orders: Will ship by February 19th", a 2021 banner still on BLUETTI's Apex 300 Home Integration Kit and
MC4 cable pages) is a leftover, not this item's ship date: ignore it and go by the buy box and cart (12-12). A plug picker (US / CA / EU / UK Plug) is a region choice: read
and cart the US Plug variant only; when the US Plug is sold out (.js available false), the item is sold out for a US
shopper even if the CA Plug is in stock at another price (TESmart HKS801-L23 and DKS202-M24, 12-12).

## Reading rules on this Mac
- The repo checkout is the path your instructions give as <repo>. Read nothing in it except
  tools/codesweep.py (the tab helper), this brief and your own list; write only your results file.
- curl when the store answers it (a fresh cookie jar per product); otherwise the agent's Chrome in BACKGROUND tabs.
  Your process carries $DLC_BROWSER_CONTEXT, so every tab you open is in your own isolated context (your own cookies
  and cart):
  ```
  python3.12 - <<'PY'
  import sys,time; sys.path.insert(0,'<repo>/tools'); import codesweep as C
  t=C.Tab('https://www.example.com/products/x'); time.sleep(8)
  print(t.eval("location.href")); print(t.eval("document.title"))
  print(t.eval("document.body.innerText.slice(0,6000)"))
  t.close()
  PY
  ```
  (t.eval runs JavaScript in the page and awaits promises, e.g. fetch('/cart/add.js', ...) and fetch('/cart.js').)
  Never Page.bringToFront, /json/new, Claude in Chrome or computer use, or another Chrome or port. One tab at a time;
  close every tab you open. Never open amazon.com.
- Work through the list in order; don't stop early. If a store blocks you, record it and go on.

## Output
Write your results file: ONE ```json block (nothing else is needed):
{"items": [{"slug": ..., "page_product": ..., "identity": ..., "identity_note": ..., "price": ..., "list_price": ...,
"cart_total": ..., "auto_discounts": [...], "availability": ..., "ship_words": [...], "ships_text": ..., "ships_date": ...,
"waiting_item": ..., "usd_us_store": ..., "store_sale": ..., "evidence": "...", "read_at": "<UTC time>"}]}
Copy each slug exactly as your list gives it. Use null where the page does not show something. Prices to the cent.
