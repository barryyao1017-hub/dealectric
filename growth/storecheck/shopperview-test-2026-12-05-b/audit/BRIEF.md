# Store page read: what a US shopper sees today

For each product in your list, open its store page and record what a US shopper ordering that exact product today
would find. You are not told what anyone else read or what any record says; check only the live store.

Your list is a JSON file of {slug, product, url}. "product" names the exact item (model, size, bundle, pack count).
Open "url"; if it lands on something else, record what it lands on.

## Required steps for every product
1. Read the product page (rendered text; for Shopify stores also <store>/products/<handle>.js for the variants).
2. US view: if the store opens in another region or currency, switch to United States / USD (the site's region
   picker, a /en-us/ or /us/ path, or a "US customers" banner) and read that view.
3. Non-Amazon stores: add exactly one unit of this item to the cart with NO code and read the cart line and subtotal.
   Stores often take an automatic discount only in the cart. Then remove it from the cart. Never start checkout.
4. Amazon: read the listing, then open the full "other buying options" / all-offers list
   (https://www.amazon.com/dp/<ASIN>/ref=olp-opf-redir?aod=1 or the "See All Buying Options" panel) and read every new
   offer. Do NOT add to cart on Amazon (it triggers Amazon's bot check). If a bot check or captcha appears, never solve
   it: stop reading Amazon and give those fields as null with "bot check" in evidence.

## Fields, per product
- page_product: what the page actually sells, with the variant shown as selected.
- identity: "match" if the page sells that exact item (with a variant picker, the item is available to select there;
  say in identity_note which variant the page opens on); "different_variant" (only another variant/colour/size/bundle);
  "different_product"; "not_a_product_page" (home, collection, 404, a catalog page with no buy box); "blocked".
- price: what a US shopper pays for this exact item today before entering any coupon code, in USD: the buy-box or
  sale price, including an automatic discount the store applies to every shopper without a code (one that shows only
  in the cart counts). Not counted: first-order offers, member/Prime/sign-in prices, quantity tiers, codes printed on
  the page. If the store shows no price for the item (e.g. Amazon "See price in cart"), null.
- list_price: the crossed-out / compare-at figure shown with the item, else null.
- auto_discounts: discounts that apply without a code, each with its condition.
- availability: in_stock / ships_later (orderable now, store says it ships later without calling it a pre-order) /
  preorder (store calls it pre-order or reservation) / sold_out / unavailable (cannot be ordered here at all) / unclear.
- ship_words: the store's own shipping/dispatch/release wording for this item, quoted exactly (for kits, every
  part's notice including footnotes). ships_by: the date or window it gives.
- Amazon only: sold_by_amazon (true if Amazon.com itself sells the featured offer; false otherwise), seller (featured
  offer's seller), others_from (the lowest NEW offer from a seller other than the featured offer; used offers don't
  count; null if none).
- usd_us_store: false if you could only read another currency or region.
- evidence: one short quote or description per field you filled.

Traps: Shopify opens a default variant (pick the one the product names); Amazon can redirect a listing to a sibling
product (compare title and ASIN); "No featured offers" with new offers from other sellers is not sold out; "pre-order"
vs "orders ship within N weeks" (quote the store); a kit can carry two ship notices; "from $X" banners and comparison
tables are not the buy-box price; a Prime-only price is not the price.

## Reading rules on this Mac
- Work from the repo root /Users/jiayiyao/Desktop/dealectric. Read nothing in the repo except tools/codesweep.py (the
  tab helper) and your own list. Do not open any other file in this folder or its parent folders.
- curl when it works; otherwise the agent's Chrome on localhost:9222 in BACKGROUND tabs only:
  ```
  python3.12 - <<'PY'
  import sys,time; sys.path.insert(0,'tools'); import codesweep as C
  t=C.Tab('https://www.example.com/products/x'); time.sleep(8)
  print(t.eval("location.href")); print(t.eval("document.title"))
  print(t.eval("document.body.innerText.slice(0,6000)"))
  t.close()
  PY
  ```
  (t.eval runs JavaScript in the page, e.g. fetch('/cart/add.js', ...) and fetch('/cart.js') on Shopify.)
  Never Page.bringToFront, /json/new, Claude in Chrome or computer use, or another Chrome or port. One tab at a time;
  close every tab you open; leave tabs you did not open alone. Other readers use the same Chrome at the same time:
  empty only what you added to a cart. Don't log in anywhere, never check out, never enter personal details.

## Output
Write your results file (path in your instructions): one short paragraph per product, then ONE ```json block:
{"items": [{"slug": ..., "page_product": ..., "identity": ..., "identity_note": ..., "price": ..., "list_price": ...,
"auto_discounts": [...], "availability": ..., "ship_words": [...], "ships_by": ..., "sold_by_amazon": ..., "seller": ...,
"others_from": ..., "usd_us_store": ..., "evidence": "...", "read_at": "<UTC time>"}]}
Use null where the page does not show something. Prices to the cent.

Shared cart note: the Chrome's cart is shared with other readers. Prefer a clean cookie-less cart where the store
allows it (curl with its own cookie jar: Shopify POST /cart/add.js then GET /cart.js). If you use the Chrome and the
cart already holds this item, judge by the per-unit line price and discount lines, not the subtotal.
