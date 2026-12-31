# Daily store check

Barry, 2026-11-29/30: one routine visits each store once a day and an agent deals with what it finds. It replaces the
two routines that each visited every store daily, the cart sweep (`tools/codesweep.py`, launchd 06:37) and the catalog
upkeep (`tools/upkeep/run.py`, 10:04). Both are **paused, not deleted**, while the merged run is watched for a few days
(trial from 2026-11-30); their code stays, and this routine calls it.

Why: the 11-29 sweep tested everything and then lost the day on a git clash with nobody there; a programmatic code
retirement leaves hand-written "with code" prices on pages; and two routines meant two visits and two publishes a day.
The rule (Barry): **scripts only read the stores and write down what they answered; an agent with the context decides
what the answers mean**, retries what failed, retires codes, has every affected page reread, and publishes once.

## The run

The Claude scheduled task `dealectric-daily-store-check-w` (05:00 daily; prompt in
`~/.claude/scheduled-tasks/dealectric-daily-store-check-w/SKILL.md`, one file since 2026-12-30: part 1 the worker changes,
part 2 the full routine, folded in from the deleted task `dealectric-daily-store-check`) works in a fresh worktree of origin/main and calls
Recording (since 2026-12-31, DLC-517): the run saves what it saw before each decision (the price sweep row by row, the agent's own looks at a store through `run.py note`, a snapshot of each stage's inputs, every model job's prompt and answer) to a private folder outside the repo, `~/.config/dealectric-recordings/store-check/<run>/`, kept 14 days. It is on only while the worktree carries the git-ignored marker `.dlx-record`, which `python3.12 tools/recorder.py start store-check` writes; a save that fails never stops the run. The flywheel's gray lane reruns a live run from this.

`tools/storecheck/run.py`:

| Step | Who | What |
|---|---|---|
| `check` | script + agents | Reads every product in Agent Chrome tabs (stock, ship date, price, where the link lands), while Haiku agents read every store product (see "Agent reads"); then cart-tests the codes (order below) and sends doubtful cart answers to auditor agents ("Code audit"), Amazon prices alongside, then the kit carts and the link check. Results only: nothing in a record, a code or a page changes. |
| `status` | script | What the stores answered and what needs the agent. |
| `retry` | agent | Second pass on failed reads and unanswered cart checks (after a wait when a store was limiting). |
| `retest BRAND CODE` | agent | Confirms a refusal: the control code, then the code again on products it last passed on. |
| `settle` | script, then agent review | Reads become record changes (`tools/upkeep` classify + apply); cart answers are recorded (`codes.py`, never retiring a code); alternatives researched; every product whose facts changed is listed. The agent checks the flagged items (a price move of 30%+, a moved or delisted listing) before going on. Any stock or shipping fact the agent writes beyond the status (dispatch or delivery time, a variant or bundle part out of stock, regions, parcels) goes in the record's dated `ship_notes`, which product pages show at the top beside the price, never in `caveats` (Barry 12-20). |
| `retire BRAND CODE --reason` | agent | The decommission. The products that showed the code join the page reread. |
| `seasonal`, `seasonal-apply` | script, then agent | The brands' sale events (Barry 12-16, growth/seasonal/README.md): CJ and Awin promotions plus the `store_sale` banners the agent readers saw, filed by shopping event. The agent works the CHECK flags and the NEW CODES list, then `seasonal-apply` writes `src/seasonal.json`; the build turns the phases into dated sale lines and the page flow into event pages. |
| `pages` | script (one model call per page) + agent review | Whole-page reread of every page naming a product whose stock, ship date, price, alternative **or code** changed. Since 12-30 (Barry, DLC-521) each reread of a comparison page checks **every** product on it against today's records, and the 30 pages checked longest ago are added (`tools/upkeep/fullcheck.py`; "Whole-page checks" below). The agent then greps for any retired code still named in hand-written text. |
| `lint` | script, then agent | Builds, then `tools/storecheck/claimlint.py` lists every sentence on today's pages that contradicts the records (see Mistake patterns). The agent fixes each flag in `src/` or confirms it, and runs `lint` again until only confirmed flags remain. |
| `publish` | script | One build, commit, push (rebase and rebuild if main moved), Worker deploy when the link map changed, IndexNow, /go/ check, report. Since 12-30 (DLC-515): it stops with exit 1 before any push when the day's commit did not land; the Worker deploy is tried twice and a failure exits 2 after the pages are live and leaves a marker (`python3.12 tools/deploypending.py status`) that every later publish, the page flow's too, retries. The deploy is marked as owed before the push that changes the link map, so a run that stops between the two leaves it owed; the rebuild commit after a rebase is checked like the first one. |
| code tracker | script, then agent | After a published run: `tools/codetracker.py` rebuilds the code rows (state, end date, last check, orders by code) and the agent uploads them to the Dealectric Code Tracker dashboard (`growth/codes/tracker/README.md`). It reads only, and a failure here never fails the run. |

Files: reads `growth/stock/<day>/reads.jsonl` (the link check reads them too), cart rows
`growth/codes/<day>-checks.jsonl`, the run's state and report `growth/storecheck/<day>/state.json` and `REPORT.md`,
record and page detail `growth/stock/<day>/CHANGES.md` (the upkeep's format). The daily update reads the start and end
lines in `~/Library/Logs/claude-automations/dealectric-storecheck.log`.

## US exit while the Mac is abroad (`tools/usproxy`, Barry, since 2026-12-12; TEMPORARY, remove on return 12-31, DLC-447)

Removal on return: `python3.12 tools/usproxy/ctl.py uninstall`, then delete `tools/usproxy/`, the two `usproxy` lines in
`tools/codesweep.py` and this section (DLC-447 has the full checklist).

From 12-10 the Mac was in Tokyo and ugreen, torras, esr, wuben, blackview, bambulab and others sent Agent Chrome to
their JP shops (JPY prices, JP carts; `nonus.py` quarantines those reads). Since 12-12 the stores are read from a US
address: one dedicated IPRoyal ISP proxy (Phoenix, AZ; order #91379995, auto-renew **off**, expires 2027-01-11 10:05
JST; keychain item `iproyal-isp-proxy`, account barrryyao@gmail.com via Google sign-in).

- `relay.py` (launchd `com.jiayiyao.dealectric.usproxy`, log `dealectric-usproxy.log`) listens on 127.0.0.1:8899 and
  sends everything through the proxy, Google, YouTube and Claude included (Barry 12-12: Agent Chrome is fully US when
  he uses it too); only loopback is direct. It fails closed: with the proxy down, a read fails instead of landing on a
  JP shop.
- Agent Chrome uses it through `--proxy-server` in agent-vault's `chrome_args`, so every launch picks it up; the
  plain-HTTP cart checks (`codecheck.py`, `shopperread.py`) pick it up through `usproxy.apply()` in `codesweep.py`.
- **Load on the proxy (12-19, after IPRoyal's "nearing the usage thresholds" alert of 12-18).** Two leaks were cut.
  First, `apply()` set `HTTPS_PROXY` for the store check's whole process tree, so the Claude and Codex agents'
  model traffic (api.anthropic.com, the Codex backend on chatgpt.com, api.openai.com) went through the proxy as well.
  `NO_PROXY` now sends those hosts direct, while Agent Chrome, which uses `--proxy-server`, still exits in the US.
  Second, the relay refuses 41 hosts with a 403 before any tunnel opens: ad and analytics pixels, Instafeed and Loox
  widgets, Shopify's telemetry endpoints and Chrome's background beacons (`BLOCK` in `relay.py`). Never list a
  network's tracking, a store's own domain or a discount-popup tool there. Every 15 minutes the log shows a `stats`
  line with upstream tunnels and blocked requests per host.
- `python3.12 tools/usproxy/ctl.py status|on|off|restart`. `restart` relaunches Agent Chrome and refuses while a
  routine script runs. Switch **off** when the Mac is back in the US or the order expires (a lapsed proxy fails every
  read), then restart Agent Chrome.
- Switching on also needed the profile to forget Japan: the redirecting stores' cookies expired and the HTTP cache
  cleared (a cached redirect kept us.ugreen.com on ugreen.jp).
- Checked 12-12: the same five product pages landed on JP shops in JPY direct and on the US stores in USD through the
  relay. The IP is registered to a hosting network (ip-api `hosting: true`, Scamalytics fraud score 0), so watch for
  more bot challenges than from a home line.

## Agent reads and code audit (Barry, 2026-12-06)

**Why.** The script reader parses each store its own way, and its misses were one-offs that kept coming back: an
automatic discount that shows only in the cart (BougeRV, Lofree, Redodo, Rexing, VIVIDSTORM), a store that answered in
pounds because a cookie in the shared Chrome said GB (Blackview), a guessed variant. In the 12-05/06 test on 26 store
products (`growth/storecheck/shopperview-test-2026-12-05-b/report.md`), blind Opus adjudicators scored the script
reader's screenshot successor at 86.5% of fields right, and an agent on the auditor's brief with its powers (rendered
page, variants, US view, a no-code cart) at 99.0% on Haiku 5.5 and Sonnet 5.5 alike (Fable 5.2 95.2%): the powers
matter, not the model.

**Agent reads** (`tools/storecheck/agentread.py`, brief `reader-brief.md`). Every store product (not Amazon) goes to a
Haiku 5.5 agent, 20 products per agent, 10 agents at a time, each in its own isolated browser context of the Agent
Chrome (`codesweep.new_context`, passed as `$DLC_BROWSER_CONTEXT`): its own cookies, cart and region, so no agent
inherits another reader's code or a foreign-region cookie, and it is still the one Agent Chrome. The agent reads the
page, the variants, the US view and one unit in a cart with no code. `merge` turns the answers into the classify status
shape plus `list_price` and `auto` (the store's automatic cart discount); `settle` takes the agent's status over the
script's for every product the agent answered (an agent that could not tell leaves the script's), writes the list
price, and writes or drops a record's automatic-total `deal` (`apply.auto_deal`; a sale-price `deal` with `regular` is
left alone). An agent that finds another product, variant or no buy box records nothing and raises a STORE IDENTITY
flag. The script reader still runs: Amazon, the link check and the kit carts use its reads, and it is the fallback.
Measured on 4 products on 12-06: 3 minutes, about 150,000–290,000 tokens per product (mostly cache reads; about $0.01
per product at Haiku's list price).

**Amazon** is left to the script reader and `amzprice.py` (Barry 12-06). Five readers at once tripped Amazon's
"Continue shopping" check in the Agent Chrome for hours on 12-05; it is never clicked. Barry helps an agent read the
Amazon products on weekends.

**Trial** until 2026-12-08: settle uses the agents' answers; `agentread.py diff` lists where they disagree with the
script reader and the run's agent reads up to 10 of them itself and reports right / wrong / unclear.

**Rival records: buyable, "no store" or "not retail"** (Barry 12-07, follow-up to DLC-428/429). Every `track_only`
record carries `buy_ok: "<date>"` (a reader found the exact product with a price at its url), `no_store: "<date>: <why>"`
(nobody sells it new in the US: the build drops its rows) or `not_retail: "<date>: <how>"` (bought another way: a
subscription, a dealer quote, used, a factory option, separate parts; its rows stay, unlinked); the build refuses one
with none (`tools/rivalcheck.py`: check, seturl, nostore, notretail, missing). No-store and not-retail records are left out
of the daily agent and script reads except once a week, on the weekday they were marked (`agentread.due`), and settle
flags NO-STORE BUYABLE when that weekly read finds one for sale again. Rival records on amazon.com (no program, an
Amazon url) are left to the script reader like ours. 12-07: 476 of 601 rivals stamped buy_ok from that day's agent
reads; the other 125 (spec pages, help articles, dealers, blocked stores, no url) were researched by Sonnet agents on
`rival-backfill-brief.md` and re-pointed or marked no store; 25 of the 35 no-store marks were then moved to not_retail
(services, dealer quotes, used decks, a factory option, part bundles), whose rows stay. Rows link the exact item on
Amazon first (record `asin`, `tools/rivalamazon.py`: read, judge, apply), else the record's url.

**Disagreement judge** (`tools/storecheck/judge.py`, brief `judge-brief.md`, Barry 12-07). Where the Haiku agent
and the script reader disagree on stock, price or ship date (12-06: 65 of 659 products, 9.9%; 12-07: 176 of 1,333,
13.2%), a Fable 5.2 agent gets the record's facts and both answers with their evidence, reads the store itself on the
reader brief, says which reader was right (`haiku`, `script`, `both`, `neither`), and settle records the judge's own
read for that product. Products where the readers agree go by Haiku. The script's statuses are classified once in the
check stage (`status-script.json`, reused by settle while newer than `reads.jsonl`). Every run reports
"agent vs script reader: N of M products disagree (X%)". While Fable is paused the judge is skipped and the
disagreements go by Haiku, as before; there is no fallback model. Cost at list price about $0.5 per product, so about
$95 a day at 12-07's volume. Test 12-07 (plumbing, on Sonnet while Fable was paused): the three Haiku misses the run
agent found by hand (SORA 500 "1.20", the Elite 200 V2 kit's panel footnote, the ALLPOWERS R2500 V2 kit's pre-order)
all came back "script right" with the store's own lines quoted.

**Reader audit** (`tools/storecheck/readaudit.py`, Barry 12-06): are the Haiku readers right? Once the agents' reads
are merged, a random sample of them (seeded by the day) is read again, blind, by Fable 5.2 agents on the same brief,
each in its own browser context: 10 products whose Haiku answer would change the record (stock, price, ship date, list
price, automatic discount, a page that no longer sells the item), which catches invented changes, and 10 whose answer
matches the record, which catches missed changes. The Fable agents are not told the stratum or Haiku's answer.
`compare` lists every field where the two disagree; the run's agent re-reads the store for each and sets its cause
(`haiku`, `fable`, `drift`, `unclear`); `close` puts Fable's answer into agent-status.json for every `haiku` finding,
so settle writes the right fact, and logs the day to `readaudit-log.jsonl`. `summary` (also in the daily update) gives
the 7-day share of fields Haiku got wrong per stratum. Test 12-06: 4 products, 20 fields, no disagreement, 2.5 min,
about $0.54 per product at Fable's list price. The page-level blind audit (step 9c, "Daily audit") still runs too.

**Fable pause** (Barry 12-06): when Fable's usage limit is reached, the three Fable checks (reader audit, code audit,
the step-9c blind audit) are skipped, with no fallback model, until the time in `fable-paused.json`; delete the file to
resume early. Set on 12-06 after the first run used up Fable's quota (code audit 117 pairs $29, reader audit $7 at list
price); it resets Dec 9 4 pm PT, so the 12-07, 12-08 and 12-09 runs go without Fable audits.

**Code audit** (`tools/storecheck/codeaudit.py`, brief `code-audit-brief.md`). After the cart checks, a pair goes to an
auditor (a Fable 5.2 agent in its own browser context; Barry 12-06: the auditor is Fable, the readers Haiku) when its answer shows a sign of doubt:

| Signal | Why (the case it would have caught) |
|---|---|
| refused, above all after a pass at the last run | the BLUETTI kits wrongly marked refused |
| changed since the last run: accepted ↔ refused, or the share taken off moved | |
| the cart held lines other than our item: an add-on, a protection plan, a gift (`lines`, `addons` on the cart row) | BougeRV's Worry-Free line, the Seel line Creality added |
| the amount differs from the code's stated percent or dollar value, or a discount line in the cart is not our code | GGP10 (automatic), Lumary |
| a kit or bundle, or a variant the read could not match by name | |
| the test errored, timed out, was inconclusive or rate-limited | |
| the first test of a new code | |

Strongest signals first, at most 12 pairs a day per store (or the store's cart `budget`), rotating daily within a
signal, one auditor per store. The auditor carts the item, applies the code, reads every line and discount, and reads
the cart again without the code. `apply` records each definite answer as the pair's newest row (`"auditor": true`), so
`settle` counts it; an auditor that could not cart the item never overturns a cart answer. Every answer that overturns
the script is listed as OVERTURNED in `status` for the run's agent to review. On 12-04's answers (retested 12-06) 233
of 371 pairs showed a signal (198 of them kits, mostly BLUETTI and ALLPOWERS) and 107 went to the auditor; three of four
"refused after a pass" pairs, a BLUETTI kit among them, were accepted when audited.

## Mistake patterns (fact check 12-03, blind audits from 12-04)

A fact check of the 44 pages the 12-02 run touched found about 33 still wrong, and a blind audit of 12 of them (after a
first fix) still found 24 wrong claims of 117. Every pattern below was seen at least once, and each now has a guard.
**When an audit finds a new kind of mistake, add a row here and a guard (code, the page-step prompt, or a step in the
scheduled task's SKILL.md) before the next run.**

| # | Pattern (example) | Guard |
|---|---|---|
| 1 | An Amazon ASIN now opens another product (Sherpa 100AC → 100PD, RIVER 3 → RIVER 2, the Elite 30 mini kit → the station alone) and its price was recorded as ours. | `read.py` records the landed ASIN and title; `classify.amazon_identity` turns a mismatch into status `unknown` with an `IDENTITY` flag in `settle` (titles that never carry the model: `amz_title_ok` on the record); `amzprice.py` drops a redirected ASIN's price. The agent works every IDENTITY flag: find the right listing or mark the record sold out. |
| 2 | Two records for one product, or a second listing, read on the same day give two answers (DS225+). | Duplicate slugs are refused at build; a second listing is an alternative, never a second record. |
| 3 | A Shopify read takes the default variant when the record means another (F4-424 Pro 16 GB vs 32 GB, F4-425 Pro N305 vs N350, a kit vs its add-on panel's pre-order label). | `settle` flags a price move on a guessed variant (`n_variants > 1`, not matched by name); the agent reads the variant the record names. Labels count only on the variant itself, never on a "Recommended add-on". |
| 4 | "Sold out on Amazon" for a listing with no Amazon offer but new units from other sellers (DS425+ from $517.49, DS925+, TS-464). | `amz_others_from`/`amz_others_date` on the record; pages say "not sold by Amazon itself; other sellers from $X", never "sold out". The alternative line and the product page header follow it. |
| 5 | "Pre-order, ships Mar 4" where the store says "orders placed since Nov. 26 ship within 7–13 weeks" (S2000, Elite 200 V2, Elite 100 V2, C2000 Gen 2). | The `lead` field quotes the store's own words; the generator prints it instead of "pre-order". The page step quotes the store's words; `claimlint` flags "pre-order" for a record with a `lead`. |
| 6 | Typed figures that the record change never reached: a table cell, a Sources line, a spec row, a range written "6-12" instead of "6–12", a comparison ("$50 more") built on the old price. | Page-step prompt: every mention counts, in every number and dash form, and every comparison that used a moved price is rechecked. `claimlint` lists every sentence naming a record with a figure the record does not hold. |
| 7 | Figures for products we hold no record of, read weeks ago and since changed (AFERIY $602.10 → $699 sold out, Bambu X2D $589 → $599, EcoFlow DELTA Pro Ultra X $7,899 → $8,199). | `claimlint` flags every dollar figure whose own read date is more than 14 days old; the agent re-reads it or rewrites it as a past price. |
| 8 | A sentence points at something the page does not show, or a pick's alternative appears under another pick (the EP40's alternative under the P125M). | Prompt rule against structure claims that are not there; `pick_alt` uses the pick row's own alternative only. |
| 9 | CHECK flags from `settle` left unresolved (the 12-02 run had one and nobody worked it). | SKILL.md: every IDENTITY and guessed-variant flag is worked before `pages`. |
| 10 | Read dates printed in UTC ("checked 2026-12-04" on the evening of 12-03). | `build.local_day()` prints every Amazon read in US Pacific time. |
| 11 | A `{buy:slug}` written in place of the product's name ("the {buy:qidi-box} already includes") came out as "the $228: <link> already includes" (about 50 sentences site-wide). | `build.sub_buy` names the product when the prose before the placeholder does not; `claimlint` flags "the $X: <link>". |
| 12 | A store's automatic discount credited to the wrong thing (ALLPOWERS's 5% under $1,000 is its first-order WELCOME OFFER, not the Black Friday sale). | Name the discount by the label the cart shows; `deal.first_order` for a first-order offer. |
| 13 | "Sold on Amazon.com" on the product page of a sold-out or third-party-only listing; a buy line promising "the kit listing" Amazon no longer shows. | The product page header and buy line follow `in_stock` and `amz_others_from`. |
| 14 | A fix that was itself wrong (the QIDI Plus4 at $699 instead of $649; an auditor's $1,044 from a collection page against $1,099 on the product page). | Read the product page the record or row links, not a collection or offer card; when two reads disagree, read again before editing. |
| 15 | A superlative that ignored another row ("the closest in-stock option is the Growatt at $799" with the ECO-WORTHY at $759 in the same table). | Page-step prompt: recheck every "cheapest / closest / only / lowest" claim against the whole page when any row moves. |
| 16 | "Other sellers from $891.98" quoted an offer that delivers in April–June 2027 (DS925+, Amazon Germany), when the cheapest new unit arriving this month was $899.99. | `amz_others_from` is the lowest new offer that delivers within about two weeks; a cheaper slow offer goes in the caveat with its delivery window. |
| 17 | A sentence that names the product only in the sentence before ("Synology DS925+: … It is sold out.") slipped past the lint. | `claimlint` carries the product into a following sentence that starts with "It". |
| 18 | A row's price from one seller next to a link to another (F4-425 Plus: Amazon's $539.99 for the N95 in a row linking TerraMaster's store, where it is $599.99). | A price cell names its seller when the row links a different one. |
| 19 | A store that shows a lower price only in the cart ("Click For Lower Price", RV Upgrade Store) had its listed price quoted, and the "EPO costs about $90 extra" sum was built on it; in the cart the gap was $127–$144. | When a listing says the price shows in the cart, add it to the cart (no checkout) and quote the cart price, with the listed one beside it. |
| 20 | A kit page carries two ship notices, the station's ("late December") and the panel's ("*200W panel ships from 1.19", BLUETTI's month.day form). An auditor and then the agent's own quick read saw only the first and called the panel date stale. | The kit ships with its latest part. Read the reader's whole `stock_lines` (`tools/upkeep/read.py`), never a cut-off grep, before calling a ship date stale. |
| 21 | A wait counted from a past read date ("Four weeks from Nov. 27 is Dec. 25") stayed on the page after the date it was counted from moved. | `claimlint` flags "N weeks/days from <date>" more than 3 days old (kind `relative`): count from today or quote the store's own date. |
| 22 | The header's "Pick:" named a linked product (Kasa EP40) while the short answer recommended an unlinked one (Hughes PWD30EPOW). | `claimlint` kind `pick`: the header pick must be named in the short answer. Fix with `keep_pick` and the seller's page, or put the answer's product first. |
| 23 | A page added a printer and its add-on at separate prices ($449 + $228 = $677) when the maker sells them together for less (Q2 Combo $599). | When a page sums a product and an add-on from one maker, check the maker's listing for a combo or bundle variant first. |
| 24 | `{price:slug}` put the product's stock note inside a sum ("$949 (BLUETTI expects … early January) ÷ 2,073.6"); an Amazon product page said "Dealectric has no BLUETTI code" while DEALECTRIC works at BLUETTI's store. | Generator fixed: no stock note inside a calculation; Amazon pages say the brand's code works only at the brand's own store. |
| 25 | Amazon prices typed into prose ("in stock on Amazon at $366.99, read 2026-12-03") went stale within hours: the AS5402T moved to $406.99 from another seller the same evening, on five pages. | In page text an Amazon price is `{price:slug}` (filled from the daily `amazon_prices.json` with its date), never a typed figure; the page-step prompt says so. |
| 26 | An Amazon listing that now opens another product (FOSSiBOT F2400 → a pink unit from a third party at $2,999) was called "unavailable" next to a link that sells something. | `amzprice` reports the redirect; the record gets `amz_redirect` (what the listing opens now) and pages say "its Amazon listing now opens …". |
| 27 | "Other sellers from $899.99" was read as false because Amazon Germany (an Amazon company) offered a $891.98 import arriving in April–June 2027. | Pages say "not sold by Amazon.com" and "other US sellers"; a record's `amz_others_note` names the cheaper slow offer, and the generator prints it beside the figure. |
| 28 | QNAP's store page carries a hidden "Pre-order / Long lead time" block while the page a shopper sees says "In stock"; a "2–4 week lead time" read from it stayed on pages for weeks. | Read stock from the rendered text (`read.py` drops hidden elements), never from the page source; recheck any QNAP lead time against the visible "Availability" line. |
| 29 | A table row named for a bundle ("QIDI Q2 with a QIDI Box: the $599 Q2 Combo") showed the printer-alone price and linked the printer-alone variant. | A row's name, price and link describe the same item; when the link opens only part of a bundle, the name says so. |
| 30 | A page that adds up many units (10 batteries for 60 kWh) missed the store's multi-pack variant (EcoFlow's 4-pack, $594 less for 8) and a spend-threshold gift (Anker: a free B6000 over $15,000), so its "cheapest build" figures were $594 to $2,000 too high. | Before a sum of several units, read the listing's pack variants (`.js`) and the store's promo bar; the page-step prompt says so. |
| 31 | A typed Amazon status ("not sold by Amazon.com (read …; other sellers from $517.49)") sat beside a `{buy:}` token that now writes the same status itself, so the cell said it twice; when the price moved, the typed half would also go stale. | Never type an Amazon price or availability next to a `{buy:}` or `{price:}` token: the token says it. claimlint kind `double` flags the same status and figure twice in one cell or sentence. |
| 32 | A prose line summing up read dates ("Prices are from the makers' stores on 2026-11-14, except …") disagreed with the dates the table printed (2026-12-02). | Never restate per-cell read dates in prose: say "on the dates shown in the table" and name only reads the table does not show. |
| 33 | "The only Synology DSM unit Amazon.com sells now is the DS225+" was false (Amazon.com also sells the DS223j, which the page never lists). | Scope an "only" or "none" claim to the page ("the only Synology unit on this page"), unless the whole store was searched that day. |
| 34 | A typed name in front of a `{buy:}` token that names the product itself: "QIDI Q2 QIDI Q2 ($449 …)", "MOJAWA Run Plus MOJAWA Run Plus", and the brand joined twice ("Anker SOLIX SOLIX S2000", "TP-Link Tapo Tapo"). | Generator: `buy_named_before` now sees two-letter models and the model's first words; `full_name` / `bm` drop a brand word the name repeats. claimlint kind `double` flags a name twice in a row in one cell. |
| 35 | One cell gave the same stock status twice with two dates ("unavailable on Amazon when read on 2026-12-02 … (this listing sold out when read on 2026-12-03 …)"), or a typed "It was sold out …" followed a token that had just said it. | Never type a stock status next to a `{buy:}` token; the token prints the record's status and date. claimlint `double` also flags two dated statuses in one cell, and "It was/is sold out" right after a sentence that gave one. |
| 36 | A line added to one part of a page contradicted another: the short answer still said "none of the stations here could be bought for $600" after the R2500 V2 line (in stock at $584.10 with a code) was added; "replaces the F2000 in the table above" where the table had neither; "We don't link to the DELTA Pro Ultra X" over a table that links its maker page; "the better buy per Wh" when another row is cheaper per Wh. | After any edit, reread the short answer, the header pick and every pointer ("above", "below", "in the table", "we don't link") against the whole page, and every superlative against every row. |
| 37 | BLUETTI's Elite 300 and Elite 200 V2 were called "pre-order" while BLUETTI's page shows "Buy Now" and "Orders placed on or after Nov. 30: ships starting early February". | Same rule as the Anker case: a store that sells now and ships later gets a record `lead` in its own words, and prose never says "pre-order" unless the store does. |
| 38 | "Unavailable on Amazon" for the TerraMaster F4-424 Pro, while another Amazon listing of the same 32 GB model (B0CPPD51B9) was in stock at $773.99, sold by TerraMaster. | Before writing "unavailable on Amazon" for a product, search Amazon for the same model and configuration; when another listing has it, link that one (a row `asin`, refreshed daily) instead. |
| 39 | The header line "5% off a first order at ALLPOWERS's checkout, $718.20 through this link" read as if the 5% gave $718.20 (the link's 10% code does; the two don't stack). | Generator: the short form now gives the automatic discount's own total and says a code replaces it. |
| 40 | A short label at the start of a cell ("Vantrue N4S", "Frostbite 257 mm", "Wasserstein Solar Panel for Blink") in front of a `{buy:}` token came out with the product named again ("Vantrue N4S Vantrue Nexus 4S", "Wasserstein Black, 1 pack" from a model field holding a colour). | Generator: a cell-start label holding the brand or a distinctive name word counts as naming the product; a colour-only model field is never used as a name. In prose the token keeps its name ("such as the Sun Gold Power SG48100P"). |
| 41 | The Kobra S1 Max was priced from Anycubic's global store ($699, Combo $899), whose own banner sends US shoppers to the US store ($599, Combo $799). | Read and link the maker's US store: when a page shows a region or currency selector or a "US customers shop here" banner, follow it before recording a price. |
| 42 | Prose set the C1000 Gen 2's Amazon price against Anker's "ships within 5–9 weeks" without saying Amazon delivers on Jan 21, which implied Amazon was the faster route. | When prose compares an Amazon offer with a store's ship wait, give Amazon's delivery date too (read it on the listing). |
| 43 | A template printed a missing value: "tracking cookie: None days", "1 days". | Generator: the cookie line is left out when the program has no cookie length, and the unit is singular for 1. |
| 44 | The Anker E10 bundle's short answer and two fit rows said "in California and Texas it ships now", leaving out that its Power Dock (the automatic switch) follows in early January; the table and prose already said so. | A kit's latest-part date goes in every mention of the kit (short answer, fit rows, alternatives), not only the table: search the page for each mention after setting a kit's ship notice. |
| 45 | The Prusa CORE One+ was priced from the page's "from $1,299 / from $999" headline; the US buy box and cart show $1,202.78 and $925 (import duties included). The fix session first rejected the auditor's correct reading on the strength of that headline. | Read the buy box or cart for a US shopper, never a "from $X" banner or comparison table. When an auditor's figure differs from yours, read the buy box before rejecting it. |
| 46 | A sold-out product's price was shown as if current ("$2,999.99 (sold out)") while the store showed no price, and other lines built "$600 less" on it. | Generator: a sold-out price reads "(sold out; last listed price)". Arithmetic on a sold-out product's price says "last listed". |
| 47 | A short answer suggested the BLUETTI Apex 300 "for essentials" with no stock note, while it was sold out at every seller the page links. | Every product a short answer recommends carries its stock state when it is not in stock. |
| 48 | "The Max4 ships now" while its included free Polar Cooler (needed for some materials) "will be shipped separately within 1 month". | A free gift or included part that ships later is part of the ship notice, like a kit's panel (pattern 20). |
| 49 | A sale price typed into a table row with no product record (Kobra S1 Max, $599 Black Friday price ending within hours) is never re-read by the daily check; the stale lint only flags it after 14 days. | Give any row whose price is a sale price a record (or an `asin`) so the daily read covers it; until then, the page step rereads rows whose cell says "Black Friday" or "sale" each day. |
| 50 | Two RV rows quoted RV Upgrade Store cart prices but linked powerwatchdog.com/shop, where the shopper finds another price. | A row's link goes to the store whose price the row quotes; set its `seller` too. claimlint `seller` flags a price cell naming a store whose domain differs from the row link. |
| 51 | "Other sellers from $899.99" when the lowest new offer was $891.98 (a 2027-delivery import). | An "other sellers from" figure is the lowest new offer on the listing, or the sentence names what it leaves out ("US sellers from"). |
| 52 | The Elite 30 mini kit's Amazon listing opened the station alone, and its page gave three statuses: "Unavailable on Amazon", "Sold out on this Amazon listing … the buy link shows current stock" and "Amazon had no new unit". The listing was not sold out; it sold another product. | When an Amazon listing opens another product, set `amz_redirect` on the record (what it opens, ASIN, price, seller): the product page then gives one status saying so, and no "sold out" or "current stock" line. The store check's IDENTITY flag says to. |
| 53 | A table row's model cell read "2000L" with no brand while every other row named its brand. | A row's model names the brand. |
| 54 | "Jackery Explorer 2000 v2, pre-order, ships by Dec. 11" sat in 30+ cells, sentences and source lines on a dozen pages; a day later Jackery's store had the station in stock (only the 100 W Air bundles on pre-order, until Feb. 1). No record carries the Jackery, so the daily read never saw it. | `tools/storecheck/typedships.py` lists every store URL with a typed ship notice on a row that has no record (128 on 12-04), with the pages it sits on; the store check rereads them and fixes every place listed. A product quoted on many pages gets a record. |
| 55 | The EcoFlow DELTA Pro Ultra X "ships mid-December" (from the inverter page) while the main product page said orders placed after Dec. 1 ship in late December. | Read the ship notice on the product page the row links, and the order-date line when there is one; EcoFlow's own pages disagree. |
| 56 | A `{buy:}` token in prose rendered "$649 on iallpowers.com, $584.10 through this link" with no word that the R2500 V2 was a pre-order, so a short answer offered it as the under-$600 pick without its dispatch date. | Generator: prose `{buy:}` adds the record's pre-order or ship-time note unless the row or paragraph already gives one (`ship_note`); 119 notices on 72 pages came back. |
| 57 | "The closest in-stock 2,048 Wh option is the ECO-WORTHY PS2400 at $759" while the Dabbsson 2000L (2,048 Wh, a record of ours) was $659 on Amazon. | A "closest", "cheapest" or "only" claim is checked against every record in the class, not just the page's rows (pattern 36). |
| 58 | "Left out: the BLUETTI Elite 300 at $1,234.05" gave the price after our code as if it were the store price ($1,299). | A price after the code says so ("through our link") next to the store price. |
| 59 | "Argus Eco Ultra (camera; 6 W Solar Panel 2 sold separately)" in a model cell, a table cell, a Fits row, prose and a source line, while the Amazon listing we link ships "Argus Eco Ultra Camera*1 / Solar Panel" and Reolink's own store sells "1 Camera + 1 Solar Panel". | "Sold separately" / "in the box" is read from the box list of the listing we link (Amazon "What's in the box", the maker's variant title), not from the maker's spec page. When the wattage of a bundled part is not given, say so. |
| 60 | "Not an option before late January" and "too late to count on this winter" for the Anker S2000, true of Anker's store (7–13 weeks) while AnkerDirect on Amazon had it at $749.99 delivered Jan 8. | Before a page says a product cannot arrive in time, read its Amazon listing (by brand + model) too; when Amazon sells it from the brand, give the record that asin so the page shows both. |
| 61 | Superlatives answered against the page's own rows: "most energy for the money" (S2000 at $0.50/Wh while the page's P1800 was $0.39/Wh), "most heated build volume for the money" (Max4 at $20.29/L while the Kobra S1 Max row was $13.96/L), "cheapest route" (Argus 4 Pro kit while Eco Ultra + panel cost less). | A "most … for the money", "cheapest", "best value" claim is recomputed from every row on the page (and every record in the class, pattern 57) at today's prices after any price change; if another row wins, the claim is narrowed ("largest heated volume here") or the row is named. |
| 62 | "Sold out in every version" and "once Pecron restocks it" for the Pecron F3000LFP, a table row with no record, while Pecron's store had it on pre-order at $899 ("Ships Late Dec"). | A row without a record is not read by the daily check; `typedships.py` lists such typed notices; re-read each from the store before a page relies on it, or give the product a record. |
| 63 | The golf page's vívoactive 5 row linked Garmin's Forerunner 265 page, and the H2D row linked another store than the one whose price it quoted (12-04, DLC-418): links typed into rows with no record were never followed by any daily check, and the audit did not score links. | `tools/storecheck/rowlinks.py` (check stage, after the Amazon read) opens every typed row URL in background Agent Chrome tabs and compares the landed title, heading and URL with the row's model (and each typed ASIN's Amazon title, which `amzprice.py` now keeps); the agent fixes or confirms each flag (`growth/storecheck/rowlinks-ok.json`). The audit brief scores every link as a claim and says how to check /go/ links without a click: the bot-agent redirect request only, never the Location; Amazon without the tag; dealectric.com by curl only. |
| 64 | An Amazon listing with no buy box showed only "See All Buying Options" (no figure); the read took that as "no other sellers", cleared `amz_others_from` on the DS425+, DS925+ and TS-464, and the page step wrote "no new units from other sellers" on 14 NAS pages while the offer list had new units from $517.49, $899.99 and $642.99 (12-04). | `classify` marks such a read `others_unpriced` and `apply` keeps the last figure instead of clearing it; only a read that shows no offers at all clears it. Before a page says "no other sellers", open the listing's offer list (`/gp/offer-listing/<ASIN>`). |
| 65 | Lumary's codes page showed "after code $149.99 / $169.99" while Lumary's checkout took an automatic 18% / 30% with no code ($123.00 / $119.00), so the code price was worse than doing nothing (audit 12-04). | When a cart test shows an automatic discount larger than the code's, the codes page must give the automatic price and say the code does not beat it; the agent rereads such rows when the cart test's `applications` name an automatic discount. (Guard in the generator still to build.) |
| 66 | The Black Friday hub was not reread after the sale ended: stale "nothing announced" sale dates, ship notes, "no code applies" rows and an Amazon list that kept redirected and unavailable listings (27 of 52 audit findings, 12-04). | `build.py` lists on the hub only Amazon records in stock with no `amz_redirect`; the hub's sale table and rows need a rework or retirement now that the season is over (raised for Barry). |
| 68 | The FridgePower 2-pack's alternative line said "Checked Nov 26: ships Jan 11" while its record and the page said late February (audit 12-06): a kept alternative printed the product's status frozen on the day it was researched. | Generator: `alt_text` prints the record's current status (sold out, `lead` or "ships <preorder>") and its `verified` date whenever the record was read after the alternative was checked. |
| 69 | AnywhereCam's codes page said "The codes below are re-tested in AnywhereCam's cart every morning" over no code at all (audit 12-06). | Generator: `bf_brand_block` drops the sentence when the brand has no live code. |
| 70 | IMALENT's DZYJ10YHM was described as "10% off" while every cart took 8.0% (audit 12-06). | `coupons.json` value and terms follow the share the cart takes; the run agent reads the code audit's `mismatch` pairs (amount differs from the stated value) and corrects the code's terms when every product shows the same share. |
| 71 | Haiku readers took yearless dates already past for next year's ("ship around June 26" read in December became Jun 26, 2027; "late Nov" became Nov 2027), and pages then said the Redodo charger ships in June 2027 (12-06). | `agentread.to_status` turns a date over 180 days out whose year the store never printed into "date passed"; brief trap; the run agent checks every 2027 ship date whose store text gives no year. |
| 67 | ALLPOWERS's product page, variant data and cart.js all accepted the P1800 + SP037 and + SF200 kits, while the auditor's checkout removed them as "SOLD OUT" (12-04). | Unconfirmed by the agent (we never open checkout); a kit that the auditor finds sold out only at checkout is reread the next day and, if repeated, the cart test gains a checkout-availability read. |
| 72 | Haiku readers (12-07): BLUETTI's "expected to ship in 1.20" (Jan 20) taken as a passed date, so the SORA 500 was recorded as shipping now; the Elite 200 V2 kits' "*200W panel ships from 1.19" missed (pattern 20 again); an ALLPOWERS kit option's own "PRE-ORDER … dispatch from Dec 11" missed. In the trial sample of 10 agent/script disagreements the agents were right on 5, wrong on 4, unclear on 1. | reader-brief.md Traps: BLUETTI month.day dates are coming dates; read the kit's own card in the bundle picker; a badge on the selected kit option is the item's. The run agent rereads every BLUETTI/ALLPOWERS kit whose ship date the agent read moved earlier. |
| 73 | 82 records written with repr()'s single-quoted keys ('price': …, by tools/onboard.py on 12-07) took no change all day: settle and setfact.py printed each change and queued the pages, the page step rewrote the pages to the new figures, and the records kept the old ones (Revopoint POP 3 Plus $526 in the record, $619 on its pages). | tools/upkeep/apply.py `_set` raises on a single-quoted key instead of returning the record unchanged; onboard.py writes double-quoted keys; the 82 records were normalized. After settle, spot-check that a few changed records read back with the new value. |
| 74 | A settle change the agent overturned by hand (DDPAI N5 Pro $259 → $179, a non-US price; S5000 kit $7,699.99 → $3,599.99, the station alone) stayed in the day's change list beside the correction, and the page step wrote the wrong figure on some pages. Same lesson as the 12-04 stale-read note. | Before `pages`, remove every overturned settle change from growth/storecheck/<day>/state.json "changed" and growth/stock/pending-pages.json (a setfact correction alone does not); after `pages`, grep today's added lines for each overturned figure. (Code guard to build: setfact.py drops a contradicted same-day settle change.) |
| 75 | 12-13 (worker trial, blind audit): (a) the store's past dispatch date (ALLPOWERS "Estimated dispatch: from Dec 7/11, 2026" still printed on 12-13) became "no date given" in the record and "no ship date given" on pages; 73 ALLPOWERS sentences site-wide say it, some may be true. (b) The page step attributed today's Amazon read ($49.98 Tribit StormBox Micro 3) to the maker's store; tribit.com was $64.99. (c) The page step stamped reads with the wall-clock date after midnight JST (1,218 "read 2026-12-14"). | (c) fixed: tools/upkeep/pages.py takes the run day. (a) and (b) not guarded yet: the reader brief must quote a passed dispatch date into `preorder` ("estimated dispatch Dec 11, 2026, already past") instead of "no date given", and claimlint `seller` should catch an Amazon-only figure called the maker's price. Open: a hand pass over the 73 ALLPOWERS "no ship date given" sentences against each kit's page. |
| 76 | 12-16 (blind audit): Amazon's "Exclusive Prime price" read as the listing's price (Anker Nano Charger Neo $19.99; everyone else pays $25.99). | `tools/amzprice.py` JS_READ takes the List Price when the buy box says the price is Prime-only and keeps the other as `prime_price` (tested on B0H7C7BH83). |
| 77 | 12-16 (blind audit): a kit read on the store's default variant (BLUETTI Elite 30 V2 + 60 W opened on Blush Pink, no ship notice) cleared the kit's pre-order; the /go/ link opened the same wrong variant. | No guard yet: a record on a multi-variant product needs `?variant=` (or `cart_variant`). Fixed by hand for this record; a build check for multi-variant URLs without one is open. |
| 78 | 12-16 (blind audit): a cart read in the shared Agent Chrome profile carried a code the store had attached earlier (Vatrer VIPD2026: $246.99 read, $259.99 in a fresh checkout). | No guard yet: cart reads should run in a fresh browser context. Fixed by hand for this record. |
| 79 | 12-16 (blind audit): a product page the store deleted (Anker SOLIX PS200/PS400 Bifacial, 404) kept "the buy link shows current stock", and a two-code line said "the first code saves the most" when both saved $73.10. | `build.py`: a record's `"delisted"` field prints "No longer listed" instead; the code line says "the codes save the same" on a tie. |
| 80 | 12-20 (page step): rereads that moved a row from a program brand's Amazon record to the maker store's rival record wrote it as `{'slug': <rival>}` (Epomaker HE68 Lite, SPYPOINT FLEX-M2 ×4); the build died on a KeyError in compare_row_v2. | build.py refuses a row whose `slug` is a track_only record and says to write `{'track': ...}`. |
| 81 | 12-18 (blind audit): the seasonal step filed 88 of 102 sale phases with no end date, so pages said "no end date given" beside sale pages that print one (Nature's Generator Dec 8-22, BIQU to Dec 31); also a garbled UGREEN headline, a DDPAI duplicate and a Creality phase pointing at the laser-engraver store. | No automatic guard yet. On 12-20 every phase with a sale page was read for printed dates (16 dated, 2 dropped); when working the seasonal CHECK lines, open the phase's page and copy its dates. |
| 82 | 12-18 (blind audit): the legacy Black Friday pages kept November's sale table ("Nothing announced ... when we checked (2026-11-29)") while the brands ran Christmas sales. | build.py: after Cyber Monday, bf_sale_html and bf_sale_summary show each brand's live phases from src/seasonal.json, or "No sale on file". |
| 83 | 12-18 (blind audit): UGREEN prints a product code on 14 product pages we list, and QIDI, Revopoint and EINSTAR codes passed on products outside their `slugs`; pages said "no code applies". | No automatic guard yet. On 12-20 each was cart-tested and added (12 UGREEN codes live, 2 pending for the sweep; 11 products added to DEALCTRIC5, SAS07, EINSTARSAS). |
| 84 | 12-13 and 12-18 (page step): rereads of a product's own record deleted its `"alt"` (Revopoint INSPIRE 2 twice, TEAC AD-850-SE) and several `"deal"` entries; the guard checked only 9 fact fields, so settle's kept alternative was gone by the build. | `tools/upkeep/pages.py` parses the record before and after every edit and drops any edit that adds, removes or changes a field outside `PROSE_KEYS` (the alternative's note and reason are prose; its slug, dates and status are not). |
| 85 | 12-19 (retire): `run.py retire` ran while `src/build.py` refused to load (UGREEN Amazon records); it exited before writing anything, and `\| tail -3` hid that, so OUTLET32 stayed live until a rerun. | `retire` prints `NOT RETIRED ...` and exits 2 when the build refuses. Read a step's exit code and last line, never only a tail. `Day.save()` now merges into the state file under a lock, so steps that overlap (a retire during `pages`) keep each other's writes. |
| 86 | 12-21: a reread of a product's own page (the record's prose in products.py) dropped the record's `"alt"` and rewrote its `lead`; Revopoint INSPIRE 2 lost its Amazon alternative for the third time (12-13, 12-18, 12-21), orphaning the Amazon record, which the build refuses. | Pattern 84's guard (main, 12-20: the page step drops any edit to a field outside PROSE_KEYS) covers it; this run started before that fix landed. |
| 87 | 12-21: a wrong "sold out" read (Revopoint INSPIRE 2, store showed Add to cart and "ships approximately 30 days after payment") went to the page step as "in stock → sold out" and 14 sentences on 8 pages said sold out; one page swapped its pick to another scanner. Reverting the record did not reread the pages, because the day's change list still held the wrong move. | No guard yet. When a settled read is reverted, also correct its entry in the day's `state["changed"]` and reread its pages (the step-7 sample caught the swapped pick). |
| 88 | 12-21: reads on the store's default variant again: Bambu P2S read $649 (the Combo the page opens on) for the $449 standalone record; CRST surge protectors read on the 6 ft cord for 15 ft records; Hostinger read the $2.99/month rate for a record that holds the 48-month total. | Pattern 77 again: records on multi-variant pages need `?variant=` (set today for CRST and Einstar; P2S has no variant id on Bambu's store). A price move of 30% or more is checked by hand in step 5. |
| 89 | 12-24: with no agent read (the `claude` sign-in expired mid-run), settle took the script's read of a guessed variant for 8 records (Jackery 1000 v2 $1,099 sold out for the $559 station), read delivery estimates as pre-orders (VIOFO, VIVIDSTORM, Creality), dropped the last-part ship date of 27 BLUETTI/Anker/TEAC records, and took QIDI's $30 deposit as the Q3D's price. | Found by hand in the settle diff and restored; the records' urls are pinned with `?variant=`. No code guard yet: when the agent reads are missing, read every settle change by hand. |
| 90 | 12-24: page rereads put our own status word in quotation marks as the store's words ("Lectron says it 'ships now'"), 124 places, also beside "sold out"; and kept an ended sale's name beside a new price (Arzopa "$43 OFF", $139.99 to $126.99). | The reread prompt (`tools/upkeep/pages.py`) forbids quoting our status words, requires price - discount = checkout price, and forbids changing a row's `slug`; all 124 quotes removed. |
| 91 | 12-26 (blind audit 12-24): the BLUETTI AC180, its kits and the 20 A MC4-to-XT60 cable were out of stock with greyed-out buttons, while about 70 pages said "ships late January" and the kit links opened a checkout without the kit. The cart accepts these products, so cart tests pass; the agent readers of 12-26 also said in stock, from the buttons of other products lower on the page. | `reader-brief.md` says which button counts. When a BLUETTI read says in stock, compare it with `available` in the product's `.js` file; that is right for the AC180 (false on every variant). |
| 92 | 12-26 (blind audit 12-24): one sale filed twice because the store renamed it ("2026 Christmas Sales" until Jan 4, "Christmas Sales" with no end date); about ten brands had such pairs. A one-product coupon that needs the store's own untested code (EVDANCE "Your price $123.16") was filed as a sale. | `harvest.py apply` updates the sale on file when event, cycle and headline match (`same_sale`). Skip a "sale" whose headline is one product's price with a code. |
| 93 | 12-26: page rereads deleted a working code of ours (DLECT10 10% on about 25 pages, also BVBF07, AFSC20, DEALECTRIC6) because the change named only the store's new automatic sale (5%) or a price move, so pages quoted a higher price than our link gives. | `tools/upkeep/pages.py` now adds "OUR CODE STILL WORKS: ..." from the build's `best_offer` to every changed product in the brief, and the prompt forbids deleting it. After `pages`, compare codes in the edits' old and new text. |
| 94 | 12-26: the settle step removed the alternative of a product that ships again, which left its Amazon stand-in record with no sold-out original; the build then refused, and `facts.py diff` failed inside the page step, so 11 price moves missed the reread. soundcore's stand-in had been retired once and was created again. | After `settle`, run `cd src && python3.12 -c "import build"`; retire each stand-in the gate names (`RETIRED`, toward the original; take it out of the pages' products lists) before running `pages`. |
| 95 | 12-26 (blind audit): the judge answered "unknown" on the BLUETTI Apex 300 + B300K + SolarX 4K while the reader and the store data both said sold out, so "ships early February" and a buy price stayed. | `run.py settle`: a judge's "unknown" no longer overrules `available: false` on the page's only or named variant. |
| 96 | 12-26 (blind audit): prices moved between the read and the publish of a two-day run (Enabot's sale ended, Autel, Aurzen and GardePro went up, Vantrue went on sale), though the cart tests a day later already charged the new ones; 16 records. | `run.py lint` lists CART PRICE lines (`cart_price_gaps`): each product whose newest cart test charged another price than its record. Reread and fix each, except known cart fees, list-price carts (soundcore) and kits tested by one part. |
| 97 | 12-26 (blind audit): the codes pages linked products whose store page is gone (Anker SOLIX PS400, PS200); a row quoting a reseller linked the maker; "Sol-Ark's page" opened solar-electric.com; alternative reasons carried typed Amazon prices and delivery dates. | `buy_anchor()` in build.py drops the link of a delisted product everywhere; `row_link_label` needs the whole brand or a 4-letter word in the host; an alternative's `reason` holds no price or date. |
| 98 | 12-28 (page sample): the alternative researcher picked ALLWEI's station + 2 × 200 W panel kit, but the apply step matched it by store page without the variant and linked the bare station, so pages offered "two 200 W panels" with a station-only link. Three UGREEN page codes also still stated the discount of an earlier test after their cart discount changed. | `same_page()` in tools/upkeep/alts.py: a candidate is a listed product only on the same variant (or, when one names none, within 3% of its price); otherwise it gets its own record. Codes step: compare each fixed code's `value` with its newest cart test and correct the stated value. |
| 99 | 12-29 (cart price check): the run took 40 hours and the Christmas sales ended in the middle; about 95 products (Revopoint, Birdfy, Amazfit, Vantrue, DDPAI, EINSTAR, ALLPOWERS) no longer cost what the first day's read said. | `tools/storecheck/pricesweep.py`, run after `settle` and before `pages` whenever the reads are more than 12 hours old: it compares each Shopify product's price and availability with the run's read. Reread the MOVE lines and fix their records first. |
| 100 | 12-28 (blind audit): the three brand deals pages printed the cart test's subtotal as the store price. ALLPOWERS's cart sometimes adds its own purchase insurance, and prices moved after the test, so 19 of 45 ALLPOWERS rows were wrong and their text named a code that ended Dec 14. | `bfbp_on_record()` in build.py: the row's store price is the record's and its code is `codes_for()`'s, the one the /go/ link carries. Those pages' typed text carries no sale prices or dated code lists. |
| 101 | 12-28 (blind audit): about 50 kit records compared the kit with its parts at November's part prices. | A kit's `parts` field ([(slug, count)]); the build writes the comparison from today's records. Lint OLDPARTS flags a typed one. |
| 102 | 12-28 (blind audit): a page still offered the EcoFlow TRAIL 300 DC on an Amazon listing that now opens the smaller TRAIL 200 DC; the record already said so (`amz_redirect`). | Lint REDIRECT: any page that links a listing whose record carries `amz_redirect`. |
| 103 | 12-28 (blind audit): a multi-option product's link named no variant, so the store opened a cheaper or different version (Kiwibit Beako Pro, BougeRV CRX3, TRAIL 300 DC kit, QIDI Q2 and Plus5 Combo, MetroY; ten links). | `pricesweep.py` prints an OPTION line with the variant to add. |
| 104 | 12-28 (blind audit): the deals hubs' "no code applies" rows showed the page price although the store takes money off in the cart by itself (ALLWEI 8%, Renogy, EcoFlow); test records whose subtotal already had the code off read as a second price. | `no_code_cell()` and the subtotal correction beside COUPONS in build.py. |
| 105 | 12-28 (blind audit): stores the price sweep cannot read (ankersolix.com) kept their sale prices after the sale ended Dec 28. | After a sale's end date, reread that brand's records with `upkeep/read.py` in the same run; the sweep's list of stores it could not answer is the to-do list. |
| 106 | 12-30 (Barry's question on a kit price): the Apex 300's old $1,499 stood on 12 comparison pages and in 24 kit records a month after it went to $1,699, with sums and a "not recommended" resting on it. Rereads only corrected the day's changed products, and the kit-against-parts lint skipped sold-out kits. | Whole-page checks on every reread plus 30 rolling pages (`tools/upkeep/fullcheck.py`); claimlint `oldparts` covers sold-out kits. |
| 107 | 12-30 (reader audit): on a bad connection 500 of 1,892 agent reads came back "blocked" (blank page, 429, broken tunnel), and `to_status` filed them as "another product", which wiped the script reader's good answer. | A blocked or unclear read says nothing about the product: it keeps the script's answer and the judge still sees it. When many reads are blocked, read those products again before `settle` (new batches of `agentread.run_batch`, then `merge`, then `readaudit.py close` once more, because `merge` rewrites the statuses). |
| 108 | 12-30 (settle review): the code auditor reported LiTime, BougeRV and Heybike carts with Seel's pre-ticked "Worry-Free Purchase" inside the subtotal, so 26 tests said a $899.99 battery cost $925.48. | `codeaudit.without_addons` takes the plan out of the subtotal, the total and a percentage code's saving, as the script's own cart test does. |
| 109 | 12-30 (settle review): QIDI's Q3D costs $30 to reserve, and the reader's cart total of $30 became "automatic discount" on a $679 printer. | A cart total under a quarter of the price is a deposit, never a discount (`agentread.to_status`). |
| 110 | 12-31 (price sweep): BLUETTI reopened the sold-out Elite 400 and Elite 10 mini for pre-order hours after the read, and `setfact.py` left "Checked ...: sold out." under the new pre-order state and a cart total from the old price. | `setfact.py` rewrites the managed line with the stock state and drops a cart discount measured at another price. After the sweep, read the ship banner of every BLUETTI product on sale, new page-flow records included (three bundles stood as "ships now"). |
| 111 | 12-31 (blind audit): QIDI says the Q3D ships "approximately 3 months after order placement and full payment"; the reader turned that into Mar 25, then Mar 30, 2027, and 7 places on one page quoted it. | A wait counted from the shopper's own order never becomes a date (`agentread.AFTER_ORDER`, `apply.preorder_text`): the record says "about 3 months after order and full payment". |
| 112 | 12-31 (blind audit): "late December" was read as Dec 25, so from the 26th the page said "no ship date given" (RIVER 2 Pro). | "Late" is the month's last day (reader brief). |
| 113 | 12-31 (blind audit): the Bambu Lab H2D's link named no option, the store opened the AMS Combo, and a correct $1,449 was overwritten with $1,649. | The link names the option (`?id=`). A price that moves to exactly another record of the same product page (H2D AMS Combo) is the wrong option, not a price change. |
| 114 | 12-31 (blind audit): "Checked Dec 31: sold out" stood beside our own Amazon link to the same station in stock. | The alternative line names the store that is sold out (`build.alt_text`). |
| 115 | 12-31 (blind audit): sale lines for sales that need a code, that the store had replaced, or filed twice; a rival's code typed on a row with no record (Kiwibit 2BJX540). | At step 6b leave out sales that need a code and drop duplicates; a code we do not hold is never typed as a price a shopper gets. |

## Rival records (`track_only`, DLC-429, since 2026-12-07)

Every product named in a comparison table has a record in `src/products.py` (Barry, 12-07). Before, 832 table rows (797
with a typed price, on 366 pages) named products no record held, so no daily read ever saw them (patterns 49, 54, 62).
A record for a brand we have no program with (or none yet) carries `"track_only": True, "program": None`; the row points
at it with `"track": <slug>` (a row's `"slug"` still means our buy link). `products.PRODUCTS` is what we sell and leaves
them out, so no product page, /go/ link, offers.json entry, code or alternative is made for one; `products.ALL_PRODUCTS`
(the store check's reads, `src/facts.py`, the page index, `setfact.py`, `claimlint`) includes them. Their changes queue
page rereads like any record's; the page step edits the row's typed cells and every sentence quoting them. A STORE
IDENTITY or moved-listing flag on a rival record is worked like any other: fix its url or mark it sold out. The backfill
was `tools/trackbackfill.py` (690 records). Cost of reading them: DLC-428.

## Typed text and every move reread (DLC-429 steps 3 and 4, Barry 2026-12-07)

Comparison pages carry no `{buy:}`, `{price:}`, `{after:}`, `{deal:}`, `{amzp:}` or `{kit:}` tokens any more: on 12-07
`tools/detokenize.py` typed out 1,724 tokens on 488 pages as the build rendered them that day, and the build refuses a
token since. Nothing on such a page updates itself, so `src/facts.py` queues every move of a listed product's price
(Amazon's included, however small), list price, stock, ship note (any rewording) or code, and the page step rereads them
the same morning: `pages` merges the build's facts diff into the settle step's changes, so Amazon moves are not left for
the next day. The page step runs 10 workers and up to 600 pages a run (was 3 and 60). Patterns 25, 31 and 56 (Amazon
prices typed beside tokens, a status said twice beside a token, a {buy:} that dropped the ship note) change meaning:
there is no token to lean on, so the page step corrects every typed figure itself. A typed "last passed <date>" for a
code is not a fact the snapshot follows; claimlint's stale check flags it after 14 days.

## Code dates in typed text (`codedates.py`, Barry 2026-12-07)
Every code a page names carries the date it last passed a cart test, refreshed each day. Generated text prints it at
every build ("tested daily in BLUETTI's cart, last passed <date>"). For the typed text of `src/gaps.py` and
`src/compare.py`, `publish` runs `tools/storecheck/codedates.py` before the build: once per sentence or table cell, a
test phrase that already follows the code ("last passed …", "accepted in BLUETTI's cart on …", "cart-tested …") gets the
new date in its own wording, and a mention with none gets "(tested daily in <brand>'s cart, last passed <date>)"
("checked by hand" for hand-checked codes). The date is the latest pass on a product the sentence links, else on a
kit for a kit phrase, else on any product; a code the store blocked today keeps its last real pass date (Barry). Source
lines, titles, descriptions and row model names are left alone. No model call; a re-run changes nothing.

## Daily audit (`audit.py`, Barry, since 2026-12-04)

The fact check of 12-03/12-04 ran seven rounds of blind auditors over the same 44 pages. Wrong claims fell from 21% (round 1) to 1–2% by round 3 and stayed there: each round fixed only the instances it was shown, so a known kind kept coming back (a row quoting one store and linking another was found again in round 7 on five rows), stores moved under the fixes (Jackery's ship date changed overnight), and each auditor caught old errors the others missed. So the audit now measures the routine itself, every day, after it publishes (SKILL step 9c):

- **Two strata, one blind sample.** `flagged`: pages the run touched (the page step's edits, every changed product's pages, lint hits); errors there are wrong fixes. `fine`: the rest of the site, drawn by 30-day shopper visits (four in five) and uniformly (one in five); errors there are misses. 7 pages per auditor, 2 auditors, the strata mixed in each list; auditors never learn which is which.
- **Auditors**: Agent tool, `general-purpose`, model `fable`, effort `high` (Barry). Brief: `growth/storecheck/audit-brief.md` (traps from rounds 1 to 7); they end their results with a JSON block.
- **Every finding gets a cause** from the agent's own store read: `miss`, `bad_fix`, `drift`, `repeat:<pattern>`, `auditor_error`. A miss or bad fix becomes a pattern row with a guard; a repeat means the guard failed and is tightened. Either way the whole kind is fixed site-wide, never just the quoted instance.
- **Log**: `growth/storecheck/audit-log.jsonl` (one line per audited page and per finding). `audit.py summary` gives the 7-day line the daily update prints. A daily figure (about 300 claims) is too noisy to compare day to day; read the 7-day one (about 2,000 claims).
- **Targets**: 1% or less wrong overall, zero repeats of a known pattern. Baseline on the 44 audited pages: rounds 3–7 at 0.8–2.5% wrong (round 7: 11 of 674).
- The measured rate is a floor: auditors miss errors too (an Argus Eco Ultra panel claim survived six rounds).

## Changes made outside the run (`src/facts.py`, `tools/setfact.py`, since 2026-12-03)

The page reread used to start only from this run's own settle step, so a record fixed by hand in another session
updated the generated prices and left every hand-written sentence quoting the old figure (the iDock M10, 12-02). Now:
a fact changed by hand goes through `tools/setfact.py`, which edits the record and rereads the pages at once; and every
build compares the records with `growth/stock/facts.json` and queues the pages of any product whose price, stock, ship
date or code moved, whoever moved it. The `pages` step marks the products it handled in the snapshot so the publish
build does not queue them twice; what the publish build finds is left in the queue for the next run's `pages`. The page
step's edits to a record may not change its price, stock, ship date, url or program (`pages.py` drops such an edit).

## Check order (`plan.py`)

Every live code is still tested on every product it applies to, every day, because each product page says "tested
daily, last passed <date>" and that date has to stay true. The order within a store puts first what matters most, so
it is answered before a store starts limiting:

1. products with a buy-link click or a sale in the last 30 days, on the code their buy line shows;
2. pairs never tested, and products whose store price moved;
3. pairs the cart refused at their last test;
4. pairs left unanswered at the last run;
5. the other codes on the products in 1;
6. everything else, the pair tested longest ago first.

Trims: a product the read just found unavailable is not cart-checked; a pair on a code's `excluded` list is re-tested
weekly, not daily; a store with a `budget` in `stores.json` (ALLPOWERS, the one store that really limits us: 8 of 514
checks on 11-29) gets that many checks a day from the top of the order, so only its tail rotates, and every code keeps
at least one check a day. Raise or add a budget only for a store that limits us for days.

The made-up control code runs when a store is new and every 30 days (`stores.json` `control_rejected`), not daily. A
store whose control is *accepted* has that day's answers dropped; an unanswered control discards nothing.

Cart calls and reads all run inside Agent Chrome tabs. Requests outside the browser are refused by the stores (the
8 stores that went untested for weeks until 11-29, DLC-392).

## Codes: what the script records and what the agent decides (`codes.py`)

- Accepted on at least one product: every answer is recorded. A product it was refused on stops showing it at the build
  (as before). A pair refused at two tests running joins the code's `excluded` list in `src/coupons.json`
  (`{slug, since, reason}`); an accept takes it off.
- Refused on every product, no check unanswered: a strike (`fail_streak`). The answers are held back, the pages keep the
  last passing date, and the code is a **candidate**. The agent re-tests it. Accepted on the re-test: a blip, settle
  again. Refused again with two strikes running, or past its end date: `retire`. Refused again on a first strike with
  nothing else saying it ended: left for tomorrow.
- Refused on some, unanswered on others: nothing changes that day.
- No answer at all for 3 days running: listed for the agent to find out why (that is how DLC-392 would have surfaced).
- **Code ask**: only when a code issued to Dealectric alone (`exclusive`) stops before its agreed end date. The agent
  drafts the email for Barry and never sends it. A code that ended on its date is left alone.

## Whole-page checks (Barry, 2026-12-30, DLC-520/521)

- **Why:** a reread was told what changed that day and to leave other products alone, so an old price survived every
  reread. The BLUETTI Apex 300 stayed at $1,499 for a month on a page reread 11 times.
- **What the model gets on top of the day's changes:** a fact sheet (price, price with our code, stock, ship note, earlier
  prices) for every product on the page, and the figures on the page that match an old price of one of them. Old prices
  come from the git history of `src/products.py`.
- **What the script refuses:** an edit that only re-dates or rewords; a code-test date the page did not have; a new dollar
  figure that is not on the page, in the records or the result of a sum that holds. After one retry a page with a refused
  figure is held whole ("FAILED ... held whole"), because half a correction makes a page contradict itself.
- **Memory:** `growth/stock/fullcheck.json` keeps each page's last check and the figures two checks on different days called
  right; a figure comes up again when its sentence or the product's price changes.
- **Report:** the "Whole-page checks" line under "Pages" in REPORT.md: pages, corrections, held pages, pages never checked.
- **Off:** `run.py pages --no-full`, or a file `growth/stock/FULLCHECK_OFF`. `--rolling N` changes the 30. If the check cannot
  load, the run does plain rereads and says so.
- **Not covered:** products with no record, and a record that is itself wrong (it trusts the records, so a misread price
  spreads to every page that names the product).
- **Trial (12-30):** 50 pages, 78 edits read by hand, none false; 35 of 38 known errors fixed.
- **First run (12-30, by hand, 49 pages):** every edit read and the large price moves checked at the stores. Three faults, each now a
  rule in the prompt: an older record overwrote a figure the page had read later (EcoFlow DELTA 3 Max); a store's "6–8 weeks" became
  a worked-out date (Anker S2000); an automatic cart discount that had ended became the price (Nature's Generator L6000, LENZ).

## Trial and the legacy jobs

Paused 2026-11-30: `launchctl disable gui/501/com.jiayiyao.dealectric.codesweep` (and booted out), and the scheduled
task `dealectric-weekly-upkeep` switched off. The upkeep task was deleted on 2026-12-30 (Barry, DLC-403), so there is no
one-step way back any more: going back would mean `launchctl enable gui/501/com.jiayiyao.dealectric.codesweep &&
launchctl bootstrap gui/501 ~/Library/LaunchAgents/com.jiayiyao.dealectric.codesweep.plist`, a new scheduled task for
`tools/upkeep/run.py` (its old prompt is kept as a recovery copy in `~/.claude/scheduled-tasks/dealectric-weekly-upkeep/`),
and switching `dealectric-daily-store-check-w` off. Never run a legacy job and the store check on the same day. Gap mining,
which the sweep's shell script ran after it, is off with it (the page flow replaced it).
