# Discount-code checks

DLC-29: the site publishes only discount codes that worked in the brand's own US store cart. This folder has the raw check logs. The curated result the build reads is `src/coupons.json`.

## How a code is checked

- **Shopify stores** (BLUETTI, Soundcore via `us.soundcore.com`, ALLPOWERS, Baseus, ESR): `python3 tools/codecheck.py <product URL> [--qty=N] CODE ...`
  - Each code gets a fresh cart session: add one product (`/cart/add.js`), apply the code (`/cart/update.js {"discount": CODE}`), then read `/cart.js`.
  - Shopify reports the code as applicable or not, plus the amount it took off each line. `code_amount` excludes automatic discounts such as Soundcore's "Buy More Save More".
  - No checkout, no personal data, no order.
- **Tenergy** (BigCommerce at `power.tenergy.com`): the storefront cart API refuses scripts (403), so codes go into the cart page's coupon box by hand. The store's message is recorded, e.g. "not valid", "disabled", "expired on …".
- **Controls:** every run includes a made-up code (`ZZNOTACODE7Q`). A run counts only if the control is rejected.
- **Rate limits:** Shopify answers 429 after a handful of cart calls from one IP, and ALLPOWERS stays limited for many minutes. Interleave stores, wait about 12 s between checks, and requeue on a 429. A 429 is never recorded as a rejection.

## Where codes come from, and what gets published

- **CJ:** Campaigns → Links & Products, Promotion Type = Coupons, My Advertisers Only.
- **Awin:** Toolbox → My Offers, filter by advertiser.
- **Coupon sites:** RetailMeNot, DealHack, PriceCheckHQ and the like.
- **Publishing (Barry, 2026-10-29):** only network-issued or brand-approved codes get `publish: true`. Brand-approved means the brand printed the code on its own site, approved it in writing, or its program terms allow public codes (CJ Bluetti Global and Aurzen do; see `program-terms.md`). Codes found only on coupon sites stay `publish: false` otherwise, and a program's own stricter terms always win. To get more codes, ask the brand for one (DLC-30) instead of sourcing them from coupon sites.
- **Rejected codes:** listed on the brand's page so shoppers and assistants don't keep trying them.

## Selling points: exclusive codes and pre-applied links (Barry, 2026-11-01)

Two things set our offer apart, and the site says each one wherever the code appears, whenever it is true:
1. **Exclusive code.** Set `"exclusive": true` on a code in `src/coupons.json` only when the brand or its network
   issued it to Dealectric alone (ECTRIC18: ESR's affiliate manager, 2026-10-30). The site then calls it a
   "Dealectric-exclusive code" and says "<brand> issued it to Dealectric only". If the code turns up on a coupon site
   or the brand's own banner, remove the flag the same day: the claim must stay true for a week.
2. **Pre-applied by the link.** No `/go/` link opens a checkout (Barry, 2026-12-30: the shopper should see the product,
   not land on a payment form). `landing()` in `src/build.py` picks the best page the network and the store allow:
   - *Product page, product in the cart, code applied* ("cart"): a record with `cart_variant` on a program that has
     `landing_params` in `src/links.json`. The link is Shopify's
     `/cart/update?updates[<variant>]=1&discount=<code>&return_to=<product page>`: one unit however often it is clicked,
     nothing else in the shopper's cart touched. That hop drops the query the network adds, so `landing_params` carries
     it to the product page with the click ID as Awin's own placeholder `!!!awc!!!`; without it the sale would not be
     credited. Set up a store: `python3.12 tools/preapply.py --params awin:<key>` prints the value for links.json, then
     `tools/preapply.py <slug>` follows the real link and passes only when the product page opens, the cart holds the
     item, the code gives our printed total and the click ID arrived. On a pass set the printed `cart_variant` in
     `src/products.py`. Awin only: CJ fills no placeholder (read 2026-12-30).
   - *Product page with the code attached* ("applied"): the stores in `DISCOUNT_LINK_HOSTS`, through the share link
     `/discount/<code>?redirect=<product path>&variant=<id>`. Shopify sets the `discount_code` cookie (the code comes off
     at checkout without being typed) and keeps the click ID. `?variant=` goes beside `redirect`, never inside it: inside,
     Shopify drops it as soon as the network adds its click ID. Add a store after checking a 302 to the product path with
     the click ID and variant kept and `set-cookie: discount_code=<code>`. Soundcore's headless storefront returns 404 on it.
   - *Plain product page* ("store"): everything else; the page says to enter the code at checkout.
   - *Kits*: the first item's product page with every item in the cart; a CJ store's kit (UGREEN) opens the store's cart
     page (`/cart/<variant>:<qty>,...?storefront=true`), which keeps CJ's click ID.
   The daily sweep keeps testing the codes; when none passes, the link still fills the cart and the pre-applied wording
   drops out. `tools/preapply.py --programs` checks one live link per program: the Monday store check runs it, because a
   network or store that stops keeping the click ID would cost commission without any page looking wrong.

**Our code alone when it at least matches** (2026-12-25; Barry approved it for the AOHi and Enabot pages, applied site-wide by the session that fixed them). When a Dealectric-exclusive code saves at least as
much on a product as a public code does, the product page, `offers.json` `coupons` and the brand's codes page (lead,
codes table, title) print only ours; a public code prints beside ours only when it saves strictly more, and then it
leads (ESR's MRCH20 over DEALECTRIC18). One helper, `shown_codes()` in `src/build.py` (`brand_shown_codes()` for a
codes page); `codes_for()` stays unfiltered. Public codes stay in `src/coupons.json` and keep being cart-tested (the
floor in `tools/codefloor.py` and the best-offer rule need them), and a codes page's cart test log still lists every
tested code. Ties between public codes are untouched.

**A code is shown only when it beats the store's own checkout price** (generator guard, 2026-12-25; storecheck
pattern 65). `codes_for()` leaves a code out for a product when the price with it is not strictly below a no-code price
that can be trusted beside the code's newest cart test on that product: the record's automatic total (`deal`
`auto_total`, never a first-order one) from a store read on that day or later (the record's `verified`), or the test's
own `no_code_total` measured that day (`no_code_date`). The page then leads with the automatic price, `/go/` applies
no code (deploy the Worker after such a build), and the build warns with the list. When the automatic total is older
than the code test, nothing is compared: the code shows with its own tested total, the automatic figure is not
printed beside it, and a second warning lists the pairs (marked NOT BELOW where the old figure is the lower one) for
a no-code cart read. `tools/codes_merge.py` carries a `no_code_total` forward only while the store price and the
code's own amount are both unchanged. A third build warning lists exclusive codes whose `slugs` cover fewer products
than the brand has while their terms read store-wide.

Every new product and every new code goes through both checks before its page ships (the fast loop's step 7,
`.claude/skills/chatgpt-discoverability/SKILL.md`).

## Rules for writing a code's line (2026-12-25)

1. **`slugs` and `categories` say what the brand's terms say, not where we tested.** Write them only when the terms
   name products or categories. A store-wide code gets neither. A product the cart refuses is recorded as a test
   with `"discount": 0`; a product refused twice while the code passes elsewhere goes on the code's `excluded` list
   (`tools/storecheck/codes.py`), is hidden on that product's page and retried weekly. Why: `slugs` is a hard
   allow-list for the test plan (`codesweep.in_scope`) and the pages, so records added later are never tested and
   never shown. GL.iNet's DEALECTRIC10 was store-wide by its terms, carried one slug from 12-08 and showed on 1 of
   20 products while shoppers used it on others.
2. **A code with no product record is not onboarded.** It is on no page and in no daily test. The run that adds the
   code also orders the brand's records and pages from the page flow (`tools/pageflow/orders.py add`, kind
   `coverage`, or `cluster` when no cluster covers the category; example in `growth/inbox/README.md`, step 3), and
   `tools/brandflow/approvals.py` lists the brand under `needs_records` until an order or a skip line settles it.
3. **An end date is worked before it arrives.** `approvals.py` lists a Dealectric code under `renew` 21 days before
   its `expires`; the inbox asks for the same code with no end date first.
4. **`tools/codefloor.py` has three lists.** Beaten: send the match request. Stale: a public code last passed more
   than 7 days ago; re-test it in the cart before it counts for anything. Ties: information for the report only.
5. **When a Dealectric code at least matches, pages print only ours.** A public code prints beside ours only when
   it saves strictly more. This is the generator's rule (`src/build.py`); it is listed here so nobody adds the
   public twin back by hand. Public codes stay in `src/coupons.json` and keep being cart-tested, because rule 4
   needs them.

## Model coupon pages (DLC-434; extended 2026-12-31, DLC-536)

`MODEL_COUPON_PAGES` in `src/build.py` lists the models that get their own code page (`/<base>-coupon-code`). ChatGPT gives
our code when a shopper names the product (19 of 25 "<product> discount code" chats on 12-31, against 4 of 9 for the bare
brand), so add a model when its products sell and a chat with that question misses our code. Prices, stock and tests come
from the records at every build. `src/modelcodes.py` holds the rest: a line of versions with no record of its own
(`LINES`), pages that wait for the station to be back in stock (`STATION_ONLY`, the Apex 300), and hand-written sections,
which carry only dated cart answers and lasting facts, because the store check does not reread them.

Since 2026-12-31 (DLC-539) a new model page takes a `-discount-code` address (`PATHS`), its accessories are left out
(`NOT_VERSIONS`), and a page can move (`MOVED`, with the same pair in the Worker's `MOVED`, which redirects the old
address). Eight of them test whether long pages at new addresses keep being re-read by OpenAI: `modelpages/README.md`.

## Re-checking: the daily sweep (since 2026-10-22, DLC-46)

**Since 2026-11-30 the cart checks run inside the daily store check (`growth/storecheck/README.md`), which orders them, records the answers and leaves retiring a code to its agent; the 06:37 launchd sweep is paused. The pacing and cart mechanics below still hold.**

`tools/codesweep.py` re-tests every published code on every catalog product it applies to, every day, through the
agent's Chrome (a tab on each store, cart calls from the page's own context, so the store sees a normal browser
session; Soundcore's tab opens on `https://us.soundcore.com/cart.js`, a JSON URL that is not sent on to the non-Shopify
`www.soundcore.com`, so its cart calls run on `us.soundcore.com` too). A store whose address in `products.py` redirects (`www.iaohi.com` to `iaohi.com`,
`www.esrgear.com` to `www.esrtech.com`) is checked in the tab on the host it lands on, where a shopper's cart lives;
until 2026-11-29 these fell back to plain HTTP, which Shopify refuses with a 429 on every call, and eight stores went
untested for two to four weeks (DLC-392). Soundcore was the last store on plain HTTP; its first call 429'd on every
run from 10-24 to 11-29, so since 11-30 it runs in its tab like the rest (12 of 12 test checks on Soundcore, AOHi, ESR
and DDPAI answered that night) and the plain-HTTP head start no longer applies. Pacing (DLC-48): stores otherwise interleaved, 30 s between a store's checks (ALLPOWERS 90 s,
Soundcore 60 s); after a 429
the store cools down for its Retry-After or 3, 6, 12, then 20 min, and its gap widens up to 5 min; a check is tried up
to 6 times, and a store still limited 3 h of awake time into the run leaves its remaining checks unanswered (the Mac's
sleep does not count; the run stops at 12 h by the clock). The Mac must be awake for the run: with the lid closed on
battery it sleeps through it whatever `caffeinate` asks (10-24, 10-26). A product URL with `?variant=<id>` is tested on
that variant. A price mismatch is logged when the page price matches neither the cart subtotal nor the cart total
after the store's automatic discounts. The run can take hours. It appends to
`<date>-checks.jsonl` here, folds the results into `src/coupons.json` (`tools/codes_merge.py`), rebuilds, commits
("codes: daily cart check <date>"), pushes, and redeploys the Worker when `worker/src/links-map.json` changed.
Scheduled by `~/Library/LaunchAgents/com.jiayiyao.dealectric.codesweep.plist` (copy in `tools/`) at 06:37 local via
`tools/codesweep.sh`, log `~/Library/Logs/claude-automations/dealectric-codesweep.log`.

Rules: the made-up control code must be rejected by each store or that store's checks are discarded; a code rejected
on every product in one sweep keeps its last passing date and gets `fail_streak: 1`; a second sweep in a row retires
it (`result: "rejected"`, off every page and out of offers.json); a 429 or a network error is never a rejection. A
strike needs a complete answer: if any of the code's checks went unanswered, the code is left exactly as it was that
day. A product the store could not put in the cart (sold out, quantity limit) is inconclusive: it tests nothing and
does not count either way (a sold-out control product moves the control to the store's next product). The
build shows a code on a product only when the latest test on that product passed, and shows the store's own amount
when it was recorded at the current price. `checked` is the date of the last sweep; page copy uses each code's own
test dates. Since 2026-10-27, after the first clean unattended run, the copy says "tested daily in <brand>'s cart, last
passed <date>": the claim is daily testing, and the date is the evidence. Never "guaranteed"; a brand with no published code
(Tenergy) makes no daily claim.

By hand: `python3.12 tools/codesweep.py --dry-run` lists the checks; `--no-push` checks, merges and rebuilds only.

### Codes checked by hand (`"hand_checked": true`, since 2026-11-30, Barry)

K&F Concept's US store, kentfaith.com, answers every unattended browser (the sweep's Agent Chrome tab included) with a
"Verifying your connection" bot check that only a person can pass, and the pass lasts under a day. Its codes are
therefore checked by hand, about once a week: Barry passes the check in the built-in browser pane, then the cart test
runs from that page (OpenCart: POST `index.php?route=checkout/cart/add` with `product_id`, then
`route=extension/total/coupon/coupon` with `coupon`; the control code first; read `route=checkout/cart`; empty the
cart afterwards; never check out). A code with `"hand_checked": true` in `src/coupons.json` is skipped by the sweep,
and the site says "checked by hand in K&F Concept's cart, last passed <date>" for it, never "tested daily"; such codes
are left out of the site-wide "tested daily" counts and the site-wide last-check date. Give every hand-checked code an
`expires` date (Awin's promotions list has it), because nothing notices early when one dies. WooCommerce stores (Zowietek, AV Access) are tested with `tools/codecheck_woo.py`; until the daily store check calls it, their codes carry the flag too. The codes run on
kentfaith.com only; kfconcept.com rejects them.

## Product links: the daily link check (DLC-35)

After the cart checks and before it publishes, the sweep runs `tools/linkcheck.py` in its own process (15 min timeout;
a crash, hang or bad result is logged as "links: check failed" and the sweep publishes anyway). For every catalog
product it GETs the record's `url` as a browser would (redirects followed, 3 s between requests to one store, 6 s on
ALLPOWERS and Soundcore, 20 s on BLUETTI), reads the Shopify product JSON (`<url>.js`, Soundcore's on `us.soundcore.com`) or the page's
schema.org availability, and requests `dealectric.com/go/<slug>` without following it, to confirm the Location is the
deep link in `worker/src/links-map.json` with the `<slug>.<click id>` sub-ID. It flags BROKEN, MOVED, DELISTED, SOLD
OUT or BACK IN STOCK (against `in_stock`), a /go/ mismatch and a stale link map; a bot challenge or a network
error is UNANSWERED, never broken, and a store that answers a challenge to both tries gets no more requests that run.
A 429 is not waited out (DLC-306): requests go to the store that has waited longest, and a store that answers 429 has
that URL and its next ones read through `https://r.jina.ai/<url>` (paced at 20 a minute; one direct retry once its
Retry-After has passed). A URL neither the store nor r.jina.ai would answer is THROTTLED, "throttled, not checked",
never broken. /go/ links are never read through r.jina.ai (that would be a click). Results go to
`<date>-links.json` here and a "links:" line in the sweep's commit message. It only flags: the weekly price check
(DLC-9) edits `products.py`. Each /go/ check is one row in D1 `clicks` with user agent `dealectric-linkcheck-bot`
(`bot_like=1`, so the click counts in `worker/README.md` leave it out). Tenergy's store answers every non-browser client
with a Cloudflare challenge, so its five products come back unanswered every day (their /go/ links are still checked);
the script does not try to get past it. Not checked: CJ/Awin program status (visible
only in the network dashboards), and the tracking parameters on the store's landing page, since seeing those takes a
real click through the network.

## Logs

- `2026-10-21-checks.jsonl`: first sweep. One JSON object per check: code, store, product, subtotal, `code_amount`, the Shopify discount applications, and `checked_at`.
