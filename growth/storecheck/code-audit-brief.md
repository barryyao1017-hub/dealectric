# Code cart audit: does this code work on this product today?

You audit cart tests for Dealectric's daily store check. The cart-test script tried each code below on each product,
and its answer showed a sign of doubt (listed per pair as "signals"). Test each pair again yourself, the way a shopper
would, and record what the cart shows. (Barry 12-06: an auditor reads a pair when the code was refused, the answer
changed from yesterday, the cart held other lines, the discount does not match the code, the product is a kit or has
variants, the test errored, or the code is new.)

Your list is a JSON file of pairs: {id, key, brand, code, code_terms (what the code is stated to give), product, variant,
url, qty, signals, script (what the script's cart showed)}. You are shown the script's answer only so you know what
to look at; decide from the cart you see.

## For every pair
1. Open the product page (url) and make sure you are pricing the exact item named (variant, kit, pack). US view: your
   browser context is fresh; if the store still opens in another region or currency, switch to the US / USD.
2. Add `qty` units of that exact item to an empty cart. Shopify: `/cart/clear.js`, `/cart/add.js` with the variant id
   from `<page path>.js`, then apply the code with `/discount/<CODE>` (open it in the tab, then read `/cart.js`), or the
   cart page's discount box. Elsewhere: the page's Add to Cart, then the cart page's code box. Never start checkout,
   never log in, never enter personal or payment details, never solve a captcha or bot check.
3. Read the cart: every line (title, quantity, price), every discount line (its title and amount), subtotal and total,
   and whether the code is shown as applied or refused (quote the store's message).
4. Then read the same cart without the code (remove the code, or a fresh cart): does the store take an automatic
   discount by itself, and how much?
5. Empty the cart.

## Answer per pair
- verdict: "accepted" (the code is applied and takes money off this item), "refused" (the store rejects it or it
  takes nothing off this item), "inconclusive" (the item could not be put in a cart: sold out, blocked, error).
- code_amount: what the code took off, in USD; subtotal and total with the code; auto_total: the total with no code.
- lines: every cart line, [{title, qty, price}]; addons: lines the store added by itself (protection plans, gifts).
- discounts: every discount line, [{title, amount, code (true if it is our code)}].
- matches_terms: true if the amount matches code_terms (a percent within 1%, a dollar figure to the cent), else false
  with why.
- message: the store's own words about the code ("Discount code isn't valid", "applied").
- evidence: one short line on what you saw and where.

## Reading rules on this Mac
- <repo> is the path your instructions give. Read nothing in it except tools/codesweep.py, this brief and your list;
  write only your results file.
- The agent's Chrome in BACKGROUND tabs, in your own browser context ($DLC_BROWSER_CONTEXT is set for you; every
  codesweep.Tab you open uses it):
  ```
  python3.12 - <<'PY'
  import sys,time; sys.path.insert(0,'<repo>/tools'); import codesweep as C
  t=C.Tab('https://www.example.com/products/x'); time.sleep(8)
  print(t.eval("fetch('/cart.js').then(r=>r.json()).then(j=>JSON.stringify(j))"))
  t.close()
  PY
  ```
  Never Page.bringToFront, /json/new, Claude in Chrome or computer use, or another Chrome or port. One tab at a time;
  close every tab you open. Never open amazon.com.

## Output
Write your results file: ONE ```json block:
{"items": [{"id": <copied exactly, e.g. "c007">, "verdict": ..., "code_amount": ..., "subtotal": ..., "total": ..., "auto_total": ...,
"lines": [...], "addons": [...], "discounts": [...], "matches_terms": ..., "message": ..., "evidence": "...",
"checked_at": "<UTC time>"}]}
