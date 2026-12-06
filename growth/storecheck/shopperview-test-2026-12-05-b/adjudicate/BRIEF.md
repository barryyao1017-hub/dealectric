# Adjudication: which reading of a store page is right

Several independent reads of the same store pages disagree on some fields. You settle each disagreement by reading
the live page yourself. You are not told who gave which answer; the labels A, B, C are shuffled per question.

Your file lists questions: {slug, product, url, field, answers: {A: value, B: value, ...}}. "product" names the exact
item (model, size, bundle, pack count). For each, read the page and decide which answers are right (one, several, or
none; if none, give the right value).

## What each field means (the definition every reader was given)
- identity: "match" if the page sells that exact item (with a variant picker, the item is available to select there);
  "different_variant" (only another variant/colour/size/bundle), "different_product", "not_a_product_page" (home,
  collection, 404, catalog page without a buy box), "blocked".
- price: what a US shopper pays for this exact item today before entering any coupon code, in USD: the buy-box or
  sale price, including an automatic discount the store applies to every shopper without a code (one that shows only
  in the cart counts: add the item to the cart to see it, never check out). Not counted: first-order offers, member,
  Prime or sign-in prices, quantity tiers, codes printed on the page. If the store shows no price for the item, null.
- list_price: the crossed-out / compare-at figure shown with the item, else null.
- availability: in_stock / ships_later (orderable now, store says it ships later without calling it a pre-order) /
  preorder (store calls it pre-order or reservation) / sold_out / unavailable / unclear.
- others_from (Amazon): the lowest NEW offer from a seller other than the featured offer, read in the all-offers list
  (https://www.amazon.com/dp/<ASIN>/ref=olp-opf-redir?aod=1); used offers do not count; null if there is none.
- sold_by_amazon (Amazon): true if Amazon.com itself sells the featured offer.
Read the US view: if a store opens in another region or currency, switch to United States / USD first.
Prices to the cent. If the store has evidently changed so that you cannot tell which answer was right when it was
read about an hour ago, say "unsettled" and why.

## Reading rules on this Mac
Work from /Users/jiayiyao/Desktop/dealectric. Read nothing in the repo except tools/codesweep.py and your own file.
curl first; when blocked use the agent's Chrome on localhost:9222 in BACKGROUND tabs only:
```
python3.12 - <<'PY'
import sys,time; sys.path.insert(0,'tools'); import codesweep as C
t=C.Tab('https://example.com/products/x'); time.sleep(8)
print(t.eval("document.title")); print(t.eval("document.body.innerText.slice(0,6000)"))
t.close()
PY
```
Never Page.bringToFront, /json/new, Claude in Chrome or computer use, or another Chrome. One tab at a time; close what
you open; leave other tabs alone. On Amazon read pages only: do NOT add to cart (it triggers a bot check); if a bot
check appears, stop reading Amazon and mark those questions "unsettled". Don't log in, never check out, enter nothing
personal. Remove anything you add to a cart.

## Output
Write your results file (path in your instructions): a short line per question, then ONE ```json block:
{"items": [{"slug": ..., "field": ..., "correct": ["A"] | ["A","C"] | [] | "unsettled", "value": <the right value>,
"why": "<what the page shows>"}]}
