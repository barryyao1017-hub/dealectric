# Is the store reader bottlenecked by the model? (2026-12-05, second run)

Barry (via the ground-truth session): give Sonnet 5.5 the auditor's exact brief and powers, run Fable 5.2 on the same
brief at the same time, score both plus the screenshot reader with blind Opus 5.5 adjudicators.

Same 40 products as the first run (items.json). All readers ran within the same ~30 minutes.
- **worker**: the screenshot reader as tested this morning (v1: two screenshots + page text, Sonnet 5.5).
- **worker_v2**: the same reader plus three powers: a no-code cookie-less cart read on Shopify stores, the Amazon
  all-offers list, and US view (region cookies dropped, the store's /en-us market when its main market is foreign).
- **sonnet_agent / fable_agent**: Sonnet 5.5 and Fable 5.2 as agents on audit/BRIEF.md (page, US view, no-code cart,
  Amazon offers list, never add to cart on Amazon, never solve a bot check), two agents each, 20 products per agent.
- **Adjudication**: every field where any reader disagreed went to two blind Opus 5.5 adjudicators (labels shuffled,
  sources hidden), who read the live page and a clean cart themselves.

## Result (26 store products; Amazon not measurable today)

| Reader | Right | Wrong | Accuracy |
|---|---|---|---|
| worker (v1 screenshot) | 90 | 14 | 86.5% |
| worker_v2 (screenshot + cart + US view) | 100 | 4 | 96.2% |
| sonnet_agent | 103 | 1 | 99.0% |
| fable_agent | 99 | 5 | 95.2% |

**Sonnet with the same powers is not worse than Fable** (99.0% vs 95.2%, a 4-field gap on 104, inside noise). The
model is not the bottleneck; the powers are. Fable's 5 misses were judgement calls on definitions (it counted a code
the UGREEN button attaches by itself, read a cart-only "was $119" as a list price) and a shared-cart leftover code that
made it skip Redodo's automatic 5%.

**Amazon**: Amazon's "Click the button below to continue shopping" bot check came up in the Agent Chrome during the
run and blocked nearly every reader and both adjudicators (v1 worker 12 of 14 blocked). Nobody clicked it. All
Amazon fields are left out of the score; the Amazon offers-list power is untested.

## Haiku 5.5 (added 12-06, Barry)
Two Haiku 5.5 agents on the same brief and powers, the 26 store products only (Amazon still behind its bot check),
read the morning after the others. Every field where Haiku differed from the 12-05 settled answer went to a fresh blind
Opus 5.5 adjudicator on 12-06; there was one.

| Reader | Right | Wrong | Accuracy | Time per product | Tokens per product (harness figure) |
|---|---|---|---|---|---|
| haiku_agent | 103 | 1 | 99.0% | 50–65 s | 13.5k–15.3k |
| sonnet_agent | 103 | 1 | 99.0% | 34–42 s | 7.6k–10.5k |
| fable_agent | 99 | 5 | 95.2% | 81–84 s | 9.5k–10.6k |

Haiku's one miss: Redodo identity "different_variant" (it took the Options switcher's "Group 31 Basic", a separate
product, for the item; the page sells the named low-temp battery). It got every cart-only discount, Hcalory's $188,
UGREEN's no-auto-code $149.99 and the null list prices right. Caveat: read a day later, so a store change overnight could
hide or add a miss; the one adjudicated field showed no change. It was slower than Sonnet (more tool calls per product).
Its readers also reported shared-cart leftovers in the Agent Chrome (VIVIDSTORM VS3CJM, TORRAS WelcomeBack, ALLPOWERS
DEALECTRIC10) and one clicked Add to Cart three times on Creality before emptying it.

## Misses by cause
- worker v1 (14): cart-only automatic discounts 6 (BougeRV, VIVIDSTORM, Redodo, Lofree, Rexing, Hcalory), GB region
  3 (Blackview), real misreads 5 (Baseus $51.99 not on the page, BLUETTI kit identity, eSUN redirect, Tenways "unclear").
- worker_v2 (4): eSUN redirect read as a product page (2), Hcalory sold-out price (the 6% auto discount is inferred, the
  item can't be carted), Lofree list price taken from the cart's strike-through.
- sonnet_agent (1): eSUN availability "unclear" instead of "unavailable".
- fable_agent (5): UGREEN price and list price (counted a page code), Lofree list price, Redodo (skipped the 5% because
  the shared cart held another reader's code), Hcalory (as worker_v2).

## Cost and time per product read
| Reader | Time | Tokens |
|---|---|---|
| worker v1 | ~2 min for 40 with 4 tabs (~8 s model time each) | ~28.6k (measured) |
| worker_v2 | 67 s for 26 with 4 tabs (~10 s model time each) | ~32.5k (measured) |
| sonnet_agent | 34–42 s each, one at a time (11–14 min per 20) | harness reports 7.6k–10.5k; cumulative billed tokens are far higher and were not measured |
| fable_agent | 81–84 s each incl. Amazon waits (27–28 min per 20) | harness reports 9.5k–10.6k; same caveat |

## Fields worth a human check (the adjudicators' least certain calls)
1. hcalory-tb2s-plus price: $188.00 (6% Cyber Monday auto) vs $199.99. Sold out, so inferred from 3 sibling heaters.
2. ugreen-nexode-pro-160w price: $149.99 vs $99.99 (code UL95127 that the store's own button attaches).
3. ugreen-nexode-pro-160w list price: null vs $149.99 (struck only in the sticky bar).
4. lofree-flow-lite-2-100 list price: null vs $119.00 (struck only in the cart).
5. rexing-r4-pro price: $204.00 ("Buy More, Save More – $20 Off" on a single unit) vs $224.00.
6. redodo-12v-100ah-trolling-motor-low-temp price: $222.30 (5% auto) vs $233.99.
7. bluetti-apex-300-b300k-home-backup-kit-single identity: match (kit selectable, sold out) vs different_variant.
8. blackview-active-10-pro price: $479.99 sold out (US view) vs null.
9. vividstorm-s-pro-floor-rising-ust-alr price: $1,383.72 (22% auto) vs $1,774.00.
10. tenways-cgo600-pro-c availability: in_stock vs unclear.

Files: score.md (field-level), adjudicate/j*-results.md, audit/*-results.md, worker*.jsonl, agent-usage.json.
