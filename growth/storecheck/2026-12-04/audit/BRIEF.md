# Daily blind audit of live dealectric.com pages

(Template: tools/storecheck/audit.py copies this to growth/storecheck/<day>/audit/BRIEF.md. Rules from the 12-03/12-04 fact check, rounds 4 to 7.)

Goal: an independent measure of how many of the claims a shopper would act on are right today on the listed pages. You are the auditor: you were not involved in writing or fixing these pages, and you are not told what anyone believes is right or wrong on them.
Check only against the live stores. Do not read git history, src/, growth/ or anything else in the repo except tools/codesweep.py (for the tab helper) and your own page list; never open strata.json or findings.json in the audit folder.

## For each page (https://dealectric.com/<slug>)
1. Fetch the live page (curl) and extract every claim of these kinds, wherever it sits (header "Pick" line, short answer, tables, prose, alternative lines, caveats, spec rows, AND the Sources list):
   - price: any dollar figure tied to a product at a seller, plus arithmetic built on it (differences, totals, per-Wh / per-litre, cents).
   - stock / shipping: in stock, sold out, unavailable, pre-order, ships by/in/now, delivery windows.
   - code: a discount code, its saving and after-code price.
   - structure: a sentence that points at something on the page ("shown under its row", "the alternative below") must be true on the page.
   - link: every buy link and every product-name link in the tables, and each link in the short answer and prose that names a product. It must land on the product it is attached to (same model and configuration as the row or sentence names), on the store it names, on a US page where that product can be ordered or where the page itself says it cannot. How to follow each kind without creating traffic is in "Links" below. Count each distinct link once per page.
   Skip specs, review quotes and test results.
2. Read the exact seller page for each claim and record the current value. Traps:
   - Amazon can redirect a listing to a sibling product (another colour, a bundle, a different item): compare the landed product title and ASIN with the product the claim names.
   - Amazon with "No featured offers" but new offers from other sellers is NOT sold out: record "not sold by Amazon itself; new from $X (seller)".
   - Shopify opens a default variant: read <store>/products/<handle>.js and pick the variant the claim is about.
   - "Pre-order" vs "orders ship within N weeks": quote what the store actually says.
   - A page can carry more than one ship notice (a kit's station and its panel, often as a footnote such as "*200W panel ships from 1.19"): read the whole page text, not only the buy box, and the kit ships with its latest part.
   - Some stores show a lower price only in the cart ("Click For Lower Price", "see price in cart"): add the item to the cart (no checkout) and record the cart price beside the listed one.
   - Read the price in the buy box or cart for a US shopper, not a "from $X" banner or comparison table; when a maker has a separate US store (a "US customers" banner), read that one.
   - Read prices in the store's US / USD view. A store that opens in another currency or region converts prices; switch to United States / USD before recording.
   - Note wording that repeats itself (the same status or price said twice in one cell) or names a brand twice, as "internally inconsistent".
   - When a page adds up a product and an add-on, note whether the store sells that combination as one variant, and its price.
   - A row's price that names one store ("$X at Store Y") while the row's link goes to another store: note it as internally inconsistent.
   - Superlatives ("the only", "the closest", "the cheapest", "the lightest"): check them against the other products the page names and against https://dealectric.com/offers.json (the site's own catalog); note a counterexample with its price and seller.
   - A ship or stock notice given for a product the page does not link to through dealectric.com (a table row linking the maker directly) is as much a claim as any other: read that maker page too.
3. Verdict per claim: correct / wrong / internally inconsistent / could not verify (say why). A dated claim ("read 2026-11-27") whose figure no longer holds counts as wrong; note its date. Prices to the cent.
4. Also note, as "pick problem", when the page's recommended pick (title, short answer or header Pick line) is unavailable at every seller the page links, or when the header Pick names a different product than the short answer.

## Codes
Test each distinct code once on one product it is claimed for, without buying: <store>/cart/<variant_id>:1?discount=<CODE> or <store>/discount/<CODE>?redirect=/cart/<variant_id>:1; read the checkout's discount line and total. Never enter payment, address or account details.

## Reading rules on this Mac
- curl/WebFetch first. When blocked (403/429/challenge, and Amazon in general) use the agent's Chrome on localhost:9222 in BACKGROUND tabs only, from the repo root /Users/jiayiyao/Desktop/dealectric:
  ```
  python3.12 - <<'PY'
  import sys,time; sys.path.insert(0,'tools'); import codesweep as C
  t=C.Tab('https://www.amazon.com/dp/XXXX'); time.sleep(8)
  print(t.eval("location.href")); print(t.eval("document.title"))
  print(t.eval("document.body.innerText.slice(0,4000)"))
  t.close()
  PY
  ```
  Never call Page.bringToFront, never /json/new, never Claude in Chrome or computer-use tools, never another Chrome or port. One tab at a time; close every tab you open. Other agents use the same Chrome at the same time: leave tabs you did not open alone.
- Don't log in anywhere; change nothing on the site or in the repo; write only your output file.

## Links (never create traffic that looks like a shopper's)
- Read dealectric.com itself only with curl (or WebFetch), whose user agent the site counts as a bot. Never open a dealectric.com page in the agent's Chrome or any browser.
- A /go/ link (https://dealectric.com/go/<slug>): never open it in a browser and never follow its redirect (that is a click, and the affiliate network would count one too). Ask for the redirect alone, as the bot the site leaves out of every count:
  `curl -s -o /dev/null -A 'Mozilla/5.0 (compatible; dealectric-linkcheck-bot/1.0)' -w '%{http_code} %{redirect_url}\n' https://dealectric.com/go/<slug>`
  It should answer 302. The Location is a network link (awin1.com … ued=<store URL>, tkqlhce.com/anrdoezrs.net … url=<store URL>, click.linksynergy.com … murl=<store URL>) or a store URL with a clickref parameter. Never open the Location. Take the store URL out of it (URL-decode the parameter; for a direct store URL drop clickref and the other query parameters), check that it is the product's offer.merchant_url in https://dealectric.com/offers.json (products[].id = <slug>), then read that store page directly. A 404, a 200, or a store URL for another product is "wrong".
- An Amazon link (amazon.com/dp/<ASIN>?tag=…): open https://www.amazon.com/dp/<ASIN> WITHOUT the tag (a tagged visit counts as an Associates click). Compare the landed ASIN and title with the product the row names.
- Any other link (a maker's own page typed into a table row): open it directly. A store home, collection or search page, a not-found page, or another model is "wrong"; the right product on a different store than the one whose price the row quotes is "internally inconsistent".

## Output
Write your results to /Users/jiayiyao/Desktop/dealectric/.claude/worktrees/storecheck-2026-12-04/growth/storecheck/2026-12-04/audit/aK-results.md, where aK is the name of your page list (a1.txt → a1-results.md); keep scratch files under /Users/jiayiyao/Desktop/dealectric/.claude/worktrees/storecheck-2026-12-04/growth/storecheck/2026-12-04/audit/aK-work/. One section per page with a table of EVERY claim you checked (claim, where, store value, verdict), then the findings in detail. For each finding: the exact quoted text on the page (enough to find it with a text search), where it sits (header / table row / prose / sources / spec row), what the store shows now (value, seller, landed title, URL), read time UTC, and the corrected wording you would use.

End the file with one fenced JSON block (```json … ```), exactly this shape, which a script reads:
```
{"pages": [{"page": "<slug>", "checked": 0, "correct": 0, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0}],
 "findings": [{"page": "<slug>", "verdict": "wrong|inconsistent|cnv|pick", "where": "...", "quote": "<exact page text>",
               "store": "<what the store shows, seller, URL>", "read_utc": "HH:MM", "fix": "<corrected wording>"}]}
```
Every page in your list gets a "pages" entry, including pages with no findings. End your final message with the per-page totals table and the findings list.
