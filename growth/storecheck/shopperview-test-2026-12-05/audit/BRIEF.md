# Store page audit: what a US shopper sees today

You are an independent auditor. For each product in your list, open its store page and record what a US shopper
ordering that exact product today would find. You are not told what anyone else read or what any record says; check
only the live store.

Your list is a JSON file of {slug, product, url}. "product" names the exact item (model, size, bundle, pack count).
Open "url"; if it lands on something else, record what it lands on.

## Fields, per product
- page_product: what the page actually sells, with the variant shown as selected.
- identity: "match" (the page sells that exact item, and on a page with a variant picker the item can be selected
  there; say in identity_note which variant the page opens on), "different_variant" (same product, other
  variant/colour/size/bundle only), "different_product", "not_a_product_page" (home, collection, 404, search),
  "blocked" (captcha / bot wall you could not get past).
- price: what a US shopper pays for this exact item before any coupon code, in USD: the buy-box or sale price, after
  any automatic discount the store applies to everyone. A crossed-out figure is list_price. If the store shows the
  price only in the cart, add the item to the cart (never check out) and record the cart price.
- list_price: the crossed-out / compare-at figure, if shown.
- auto_discounts: discounts that apply without a code (store-wide or product sale banners, "extra X% at checkout",
  first-order offers, quantity tiers, gifts), each with its condition.
- availability: in_stock / ships_later (orderable now, store says it ships later without calling it a pre-order) /
  preorder (store calls it pre-order or reservation) / sold_out / unavailable / unclear.
- ship_words: the store's own shipping/dispatch/release wording for this item, quoted exactly (for kits, every
  part's notice including footnotes). ships_by: the date or window it gives.
- Amazon only: sold_by_amazon (true if Amazon.com sells it; false for another seller or no featured offer), seller,
  others_from (lowest "new from" in other buying options).
- usd_us_store: false if the page is in another currency or region.
- evidence: one short quote or description per field you filled, so a third person can find it on the page.

Traps: Shopify opens a default variant (read <store>/products/<handle>.js and the ?variant= in the URL); Amazon can
redirect a listing to a sibling product (compare title and ASIN); "No featured offers" with new offers from other
sellers is not sold out; "pre-order" vs "orders ship within N weeks" (quote the store); a kit can carry two ship
notices; "from $X" banners and comparison tables are not the buy-box price; follow a "US customers" banner to the US
store.

## Reading rules on this Mac
- Work from the repo root /Users/jiayiyao/Desktop/dealectric. Read nothing in the repo except tools/codesweep.py (the
  tab helper) and your own list. Do not open any other file in this folder.
- curl first. When blocked (403/429/challenge, Amazon in general, pages that need JavaScript) use the agent's Chrome on
  localhost:9222 in BACKGROUND tabs only:
  ```
  python3.12 - <<'PY'
  import sys,time; sys.path.insert(0,'tools'); import codesweep as C
  t=C.Tab('https://www.amazon.com/dp/XXXX'); time.sleep(8)
  print(t.eval("location.href")); print(t.eval("document.title"))
  print(t.eval("document.body.innerText.slice(0,6000)"))
  t.close()
  PY
  ```
  Never call Page.bringToFront, never /json/new, never Claude in Chrome or computer-use tools, never another Chrome or
  port. One tab at a time; close every tab you open; leave tabs you did not open alone. Don't log in anywhere, never
  start checkout, never enter personal or payment details.

## Output
Write your file (path given in your instructions) with one short paragraph per product, then end the file with ONE
```json block: {"items": [{"slug": ..., "page_product": ..., "identity": ..., "identity_note": ..., "price": ...,
"list_price": ..., "auto_discounts": [...], "availability": ..., "ship_words": [...], "ships_by": ..., "sold_by_amazon":
..., "seller": ..., "others_from": ..., "usd_us_store": ..., "evidence": "...", "read_at": "<UTC time>"}]}
Use null where the page does not show something. Prices to the cent.
