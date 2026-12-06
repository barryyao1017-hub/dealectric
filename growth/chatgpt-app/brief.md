# Dealectric ChatGPT app: go/no-go brief (2026-11-06)

**Status 2026-12-06: upload blocked on verification.** Listing copy rewritten around picking electronics and where to buy (brand's own store or Amazon), with the ranking stated as research-led and every affiliate link marked; shortDescription cut to OpenAI's 30-character limit ("Pick electronics, find deals"). `demo_recording_url` is left out of the ZIP so it can be entered in the dashboard's Review details; `build_zip.sh` now builds without it. platform.openai.com/plugins refuses any upload until the org ("Personal") has a verified developer identity (Settings → Organization → General → Verifications: Individual or Business). That is Barry's.

**Status 2026-12-05: v2 live (DLC-422, Barry's yes).** `/mcp` 2.0.0 adds `what_matters` and `recommend` over the
page-flow decision maps (7 clusters, `/decision-maps.json`), so the app is a buying advisor first: what matters, the
real cut-offs, products that fit (rivals included), then store price, stock and tested code. The listing in
`plugin/plugin.json` is rewritten to match (no discount pitch); the ZIP is rebuilt once the demo video URL is set. ALLPOWERS, Aurzen, Lofree and
Creality now get plain store links and no code (the CJ "software" question below, DLC-183). Claude's directory:
`claude-connector.md`. Submitting to either directory is still Barry's step.

**Status 2026-11-06: built (Barry's yes).** The server is `worker/src/mcp.js` at `https://dealectric.com/mcp`, with
three tools: `search_products`, `check_codes` and `price_history`. Its data is `/offers.json` plus the new
`/price-history.json` (48 products, 336 daily readings since 10-21). Calls are logged in D1 `mcp_calls`, and the
privacy page has a new section on them. Worker usage notes: `worker/README.md`.

Changes from the plan below:
- **Amazon records are left out of the app.** Their tagged links and prices follow Amazon's own rules, which name
  approved sites, not apps.
- **The tool is `search_products`,** not `find_products`.
- **Checkout links:** `/go/<slug>?via=app` sends the three checkout-landing BLUETTI records (Elite 200 V2, AC200L, Elite
  30 V2 solar kit) to their product page instead. The AC200L product page rendered no buy button in October (DLC-71),
  so that one may be a dead end inside the app.

**Submission package ready (2026-11-06, DLC-184):** `plugin/plugin.json` and `plugin/mcp.json` both pass the Agent
Plugins schemas. `plugin/assets/` holds the icons, drawn from the site favicon. `build_zip.sh` packs them into
`dealectric-plugin.zip`. The listing:
- **Name:** "Dealectric", subtitle "Price and code checks", category "Shopping".
- **Commerce:** declared true. It says purchases happen on the brands' stores through affiliate links and never at a
  checkout page.
- **Availability:** US only.
- **Test cases:** five positive and three negative. Each positive prompt was run against the live server on 11-06, and
  the results matched the expected behaviour written in the case.
- **Category check:** "Shopping" is my guess at the dashboard's category title; OpenAI doesn't publish the list.

**Re-check 2026-11-18 (DLC-183):** OpenAI's submission page was re-read and the steps below still hold (upload at
platform.openai.com/plugins; verification under organization settings → General). The five positive prompts were re-run
on the live server. Four matched. The out-of-catalog one did not: "iPhone 17 Pro" answered with a card case made for
the iPhone 17, added to the catalog since 11-06. Fixed in `mcp.js` 1.0.1 (product names now match on whole words; up to
three words must all match), and the prompt now names a Dyson V15, which no accessory in the catalog is made for.
The commerce text now names Rakuten too. No product the tools return can open a checkout: all 95 checkout-style
product records carry a `store_url`, and the multi-item `kit-` links are not in `/offers.json`.

Submission steps, in order:
1. Barry verifies the OpenAI developer account (individual or Agentify LLC) on platform.openai.com.
2. Add the server for testing: chatgpt.com/plugins → + → Add custom MCP server → `https://dealectric.com/mcp`, no
   auth. Then record a short screen video of the three default prompts and put it at a URL reviewers can open.
3. Put that URL in `review.demo_recording_url` in `plugin/plugin.json` and run `bash growth/chatgpt-app/build_zip.sh`.
4. Upload `dealectric-plugin.zip` in the Apps/Plugins dashboard. The portal shows a domain-verification token: set it
   with `npx wrangler secret put OPENAI_APPS_CHALLENGE` (from `worker/`). It is then served at
   `/.well-known/openai-apps-challenge`.
5. Wait for the automated tool scan. Barry reviews the policy attestations and clicks Submit for review.

Still Barry's:
- OpenAI developer verification.
- The video walkthrough.
- The yes on submitting.
- Before submitting, check each CJ and Awin program's terms for limits on promoting through software or apps.
  `growth/codes/program-terms.md` doesn't mention any, but it wasn't written with apps in mind.

**Recommendation: conditional go.** Build a small MCP server on the existing Worker. It must stand on its own as a
price-and-code checker, not as a link list. Then submit. The rules allow physical-goods commerce and don't mention
affiliate links either way. Two rules could be read against us (below), so treat approval as uncertain. A rejection costs
the build time and nothing else: OpenAI allows an appeal or a corrected resubmission.

## Why

Agents don't create backlinks. An app gets suggested by ChatGPT on what the app's tool descriptions say and on use. It
does not depend on ranking in OpenAI's index. The guidelines say plugins that show "strong real-world utility and high
user satisfaction" may get directory placement or proactive suggestions. The same server can also be offered to Claude
and to MCP registries. I haven't checked their rules.

## What OpenAI's live guidelines say (read 2026-11-06)

Sources: [submission guidelines](https://developers.openai.com/apps-sdk/app-submission-guidelines),
[developer guidelines](https://developers.openai.com/apps-sdk/app-developer-guidelines),
[submission flow](https://developers.openai.com/plugins/deploy/submission). Apps are now submitted as "plugins".

| Rule | Effect on us |
|---|---|
| Commerce only for physical goods | Fits: every product we list is physical. |
| Affiliate or referral links | **Not mentioned.** No rule for or against them. |
| "Must not exist primarily as an advertising vehicle"; must deliver standalone functionality | **Main risk.** A tool that only returns buy links could be read as advertising. Mitigation: the tools answer questions with checked data (does this code work today, is this a good price, which model fits), and links are secondary. |
| Name and description: "Do not advertise pricing ... discounts, or promotions" | This applies to the listing text, not to tool results. The description has to say what the app does ("checks whether a brand's discount codes work in its own cart") without pitching savings. Second risk: a reviewer may count describing discount codes at all as advertising them. |
| Plugins may not "link directly to a checkout or other transactional page" | **Conflicts with our pre-applied links**, which open the store's checkout with the code applied (`cart_variant`). In the app, link to product pages only (the `/go/` "store" kind). This removes one of our two selling points inside ChatGPT. |
| No model-readable text that steers the model toward us over other plugins; descriptions must match behaviour | Same as our Claude-line rule (DLC-59). Plain descriptions only. |
| Minimal data, no tracking or profiling, never reconstruct the chat; published privacy policy | Log only tool name, arguments, time and click IDs. `/privacy` exists; add an MCP section. |
| Verified individual or organization; support contact | Barry verifies, as himself or as Agentify LLC. `/contact` exists. |
| Availability can be limited by country (`publication.countries`) | US only, consistent with the US-only rule (DLC-155). |

## What we would build

- **Endpoint:** a remote MCP server at `https://dealectric.com/mcp` on the existing Worker. It needs no sign-in
  (allowed: "none" auth), so reviewers need no demo account. Domain check: serve the token at
  `/.well-known/openai-apps-challenge`.
- **Tools** (read-only, from data we already have):
  1. `check_code(product or brand)`: the codes published for it, the last cart test date and the result (subtotal →
     total).
  2. `price_check(product)`: today's store price, the lowest and highest in the cart-test log, and whether the price
     dropped. Built from `growth/codes/*-checks.jsonl`, which holds 847 checks since 10-21.
  3. `find_products(category, budget, need)`: matching catalog products with key specs, dated price, code status and
     a `/go/` product-page link.
- **Data:** `build.py` writes `offers.json` and a new price-history JSON. The Worker reads them, so the Daily sweep
  keeps the data fresh with no new job.
- **Logging:** one D1 row per tool call. `/go/` links from the app carry an `mcp` tag in the sub-ID, so a sale through
  the app shows up in CJ and Awin.
- **Listing assets:** name "Dealectric", short and long descriptions, square icon, 5 positive and 3 negative test
  prompts, a video walkthrough URL, release notes, and links to website, support, privacy and terms (all exist).

Effort: about one working session for the server and data, plus a session for tests and the submission package. Work
laptop note: the corporate proxy blocks dealectric.com, so live tests of the endpoint run from the old Mac or through
the Agent Chrome.

## What Barry does (about 1 hour)

1. **Yes or no** on building and deploying `/mcp` (public endpoint on dealectric.com).
2. **OpenAI developer verification**, as an individual or for Agentify LLC (his ID, so his step).
3. **Record the video walkthrough** (a few minutes of screen recording in ChatGPT Developer Mode) and upload it where
   reviewers can open it.
4. **Yes or no on submitting**, and on the policy attestations. Both are outward-facing, so consent-by-brief applies.

## How we'd judge it

- **Approval:** approved, or rejected with a reason. A rejection for "advertising vehicle" ends the ChatGPT route;
  the server stays useful for Claude and the MCP registries.
- **Use:** outside tool calls per week in D1, and `/go/` clicks and sales tagged `mcp`. There is no stop date (Barry's
  rule). Read it in the Daily report once live.

## Similar apps (web research 2026-11-06)

The details come from search snippets of ChatGPT directory listings, press releases and directory sites. The
chatgpt.com listing pages need a login, so I didn't open them.

| App | Where | What it does | Overlap with us |
|---|---|---|---|
| Price AI Assistant ("Find prices and coupons") | ChatGPT directory | Product search, retailer price comparison, coupons, cashback, restaurants | Broad version of `search_products` + codes |
| Pricewatcha ("Product price analytics") | ChatGPT directory | Catalog price history (low, high, average, trend), watchlists, alerts | Same as `price_history`, plus alerts |
| Refermate ("Find deals and rewards") | ChatGPT directory | Cashback, coupons, product alternatives; splits its commission with the user | Coupons, on an affiliate model |
| Minty (Apr 2026) | ChatGPT directory | Cashback and coupon offers mid-chat; also sells brand spots | Coupons; ad-funded as well |
| ShopBack, Cashback Hive | ChatGPT directory | Cashback rates, codes, tracked links by brand or category | Coupons with tracked links |
| Klarna Shopping Search (May 2026) | ChatGPT directory | Price comparison across millions of products and many retailers | Broad version of `search_products` |
| ShopSavvy | MCP server (no directory listing found) | Prices across 40k+ retailers, price history, buy-or-wait advice | `price_history` at scale |
| Kindred | B2B API, MCP, data feed | 374k offers at 75k merchants, each "tested daily" by a checkout bot | Our cart-test claim, sold to apps |

What this means:
- **Approval risk is lower than this brief assumed.** At least four approved apps make money from affiliate commissions
  on coupons and tracked links (Refermate, Minty, ShopBack, Cashback Hive). So "advertising vehicle" is evidently not read
  as covering affiliate-funded deal apps.
- **Our tested codes are not unique.** Kindred claims daily checkout tests at scale and sells them to agents and apps.
  None of the consumer apps above says its codes are cart-tested, but any of them could buy Kindred's data.
- **Our catalog is narrow.** We have 48 products from about a dozen direct-to-consumer brands. The others cover thousands
  of merchants, and the cashback apps also pay the shopper. Where we can still win is depth on our brands' own stores:
  the store's price on a given day, whether a code passed in that cart, and the price history for that store.

## Open questions this brief can't settle

- Whether a reviewer reads "discount codes" in the description as advertising. Only a submission answers that.
- How much traffic early apps get. OpenAI publishes no numbers, and developers on its forum say discovery is opaque.
