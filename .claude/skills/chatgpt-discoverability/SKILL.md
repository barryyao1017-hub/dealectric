---
name: chatgpt-discoverability
description: How ChatGPT finds, reads and presents web pages (OpenAI's stored copy, the search query it writes, the ~12 results, the text budget the model gets, catalog cards and buy buttons), and the fast loop for making Dealectric pages win ChatGPT shopping answers. Use when picking queries or pages to build for a product or brand, writing or editing page titles, headings or copy in src/, diagnosing why ChatGPT did or didn't cite us or hand over a /go/ link, designing or running a ChatGPT eval (app by default, OpenAI API as fallback), or reading crawl and stored-copy state.
---

# ChatGPT discoverability

This is Dealectric's working model of how ChatGPT turns a shopper's question into an answer, and the loop we use to
get our pages into those answers. It is distilled from DLC-77 (2026-10-30) and earlier experiments. Claims carry their
evidence and a confidence tag. The detail is in `reference/how-chatgpt-works.md`, and the tools and costs are in
`reference/tools.md`. The design, with diagrams, is in the "ChatGPT Fast Loop" artifact
(https://claude.ai/artifact/NCbUTXR33JXp8gT9X5dfGy; source `growth/focus/fastloop-plan.html`).

Tags: **[measured]** repeated observation with numbers; **[observed]** one or two observations; **[hypothesis]**
plausible, not tested. Treat a hypothesis as something to test, never as a rule.

## The pipeline in one screen

1. **The shopper asks** in their own words, usually without a model name.
2. **ChatGPT writes a search query.** The app usually runs **one** search [measured: median 1, 324 chats].
   - ChatGPT writes it, not the shopper, from a template: `best <its category word> 2026 <spec words> <use cases>`
     [measured, 26].
   - It never adds deal, discount, code or coupon words (0 of 26). Codes win only once a page is retrieved on
     spec and use-case words.
   - The category word decides the vertical, and generic words drift: "solar panel" goes to rooftop panels.
   - Situation questions search authorities (USDA, FDA) first, then a sizing query.
   - Wording varies between chats on the same question [measured].
   - A few questions are answered from memory without a search, or get a clarifying reply [measured: 11 of 13
     natural chats searched].
3. **It searches OpenAI's index, which holds a stored copy of each page.** It returns about 12 web results [measured:
   median 12, p25–p75 10–17], sometimes with news results on top. The copy is refreshed only when OAI-SearchBot
   fetches the page, not from Bing [measured: 291/292]. Known pages are re-fetched every few days. A new URL linked
   from the home page was fetched within ~13 h [observed, 2].
4. **The model gets page text from that stored copy, not the 200-character snippet.** All results share one text
   budget, picked by the model's query; higher-ranked results get more [measured]. Pages of 2,000–3,500 characters
   arrived whole even in a 12-result search when ranked near the top, while rivals got 110–170 words each. Long pages
   are cut to passages that match the query, with a ceiling around 16–23k characters [measured, approximate].
5. **The model writes the answer**: gpt-6 on the Free plan, gpt-6-mini once the quota runs out.
6. **The app builds the screen.** The answer is a UI program, not markdown. **Product cards come from OpenAI's
   shopping catalog (merchant feeds) and never link to us** [measured]. Our `/go/` link reaches a shopper only through
   a button or link the model writes itself, copied from our page text [measured: 4 of 10 app chats]. The brand's own
   catalog card can take the buy slot on brand questions (ALLPOWERS: 4 of 5 chats) [measured, small n].

Three gates follow from this, and a sale needs all three: **retrieved** (in the ~12 results), **read** (the right
text reaches the model) and **handed over** (our link and code end up in the answer as a button or link). Ranking is
not usually our bottleneck: on gap queries our page ranked first or second when retrieved. Hand-over is where sales
are won or lost.

## The fast loop (input: one product or brand)

We don't wait for OpenAI's crawler to test a change. We also don't try to simulate OpenAI's ranking: it can't be
modelled reliably and wouldn't stay stable. Instead we measure the real results, aim at queries where those results
are weak, iterate drafts offline, and check retrieval live at volume.

1. **Shopper questions.** Write plausible questions from shoppers with a loose purchase intent, for the product's use
   cases. They never name our product, a model number, the brand (unless it's a brand question) or dealectric.com.
   Levels: G0 bare category, G1 situation only, G2 category plus one constraint. Use the format of
   `growth/focus/harvest-allpowers-questions.json`. Ground the phrasing in real sources (GSC queries, forum threads,
   product Q&A) where possible. Ask the bare category question first, to see which vertical ChatGPT maps the
   product's category word to. If it drifts (the SP037 panel's "solar panel" goes to rooftop), only narrower
   phrasings can win.
2. **Query transfer.** Ask each question in the app at least twice (`visibility_scan.py` on a harvest file, then
   `harvest.py`). Record the words ChatGPT searched with, whether it searched at all, and the results it got. Drop
   questions it doesn't search for: no page can win those. This step must run in the app: the API's own first query
   for a blind question shares 56% of its words with the app's, against 90% between two app chats on the same
   question; it often runs a narrow `site:` lookup instead of the app's "best <category> 2026" query [measured, 33
   blind questions, `runs/2026-10-31-transfer`].
3. **Gap score.** For each query cluster (the 2–3 phrasings ChatGPT actually uses), take the real top 12: the
   harvest chat's own results, or a pinned one-search chat in the app for extra phrasings (see "Running it" below;
   `queryreplay.py` on the API is the fallback). Judge whether the cluster is open or saturated.
   - **General category searches only** (Barry, 10-31). A search that names a brand or model number ("Tenergy TN270
     review") is an edge case: its results are the brand's own pages and retailers, so it reads as falsely open (the
     only all-judge "open" on the first labelling set was TN270). Start the questions blind and brand-free, and drop
     clusters whose query names a brand or model; `fastloop.py gap` skips them unless `--allow-named`.
   - **Saturated:** RTINGS, Wirecutter, major reviewers or the brand's own store answer it well. Skip it; copy won't
     displace their authority.
   - **Open:** the results are AI listicles, expired-domain or spam roundups, or off-target pages. Gaps are about
     quality, not count [measured, gap experiment].
   - Keep only clusters where our product answers the question strongly and has an approved link and a tested code.
   - Weigh rough demand: how often the harvest produces the cluster, plus Bing keyword volume where it exists.
4. **Competitor set.**
   - From the cluster's results, record the recurring domains and the page shape that wins. "Best X for Y" queries
     return listicles and stores, and single product pages scored 0 of 8 on them, so they need a short comparison
     page.
   - Note the shared core (step 5) and the open concern, researched outside the top 12.
   - **The Fable research uses `growth/focus/fastloop-briefs/research-brief.md`.** It carries the copy rules and
     asks for the top block ready to use: the one reason our pick wins on the query (at most 200 characters), and
     the concern's answer (at most 300 characters), each in the query's words with its number and source.
5. **Draft (judgment) with the page formula below**, following `growth/focus/fastloop-briefs/draft-brief.md`.
   - Write two or three versions, each built around a different candidate concern or reason.
   - Every draft opens with the conversion block on one line.
   - Run `fastloop.py check` on each draft before scoring; a draft that fails isn't scored.
6. **Offline scoring.**
   - Build the context the model would get: the rival pages, each cut to the share measured for its rank, plus the
     draft (`fastloop.py pack`, `replay`, `score`; see `reference/tools.md`).
   - Answer the shopper's question with the open-page replay (`fastloop.answer_app_open`, Barry 11-01). The result
     set is served as an unlisted page on a neutral host (`web-results…workers.dev`, `worker/replay`). A fresh
     temporary chat opens that page with its own tool, so the results arrive as tool output, as in a real search.
     - **Use the neutral host.** The old `dealectric.com/x` host inflated hand-over: the same draft scored M1 71% on it
       vs 25% on the neutral host.
     - **Don't use the paste engines.** Pasting the context (`--engine app`) handed over 40% vs 5% live, and the API
       caught only 1 of 6 real hand-overs (`growth/evals/loop/paste-calibration.md`).
     - **Scores compare drafts; they aren't live rates.**
   - **Iterate (step 6b, `growth/evals/iterate.py supervise`, DLC-116):**
     - **Before iterating, build 18 result sets for the target page** (`fastloop.py pack --query ... --question ...`,
       one pinned chat each; general questions only, about a third where the page is a less obvious answer) and list
       them in `TARGETS`.
     - **Each round:** Opus writes 3 one-change variants of the current base on named dimensions; rule checks run
       first. Every draft gets 1 answer per result set over the 18 sets at rank 5 (18 answers, ~72 chats a round). The
       best by M1 becomes the next base, provided M2 (our page cited) holds.
     - **Why 18 × 1 and not 6 × 2:** in `rv-open-1`, two answers to the same result set agreed on M1 72% of the time
       vs 52% by chance, and M1 ran from 0% to 73% by result set. A second answer adds little; more sets make a winner
       generalize, and 18 answers per draft cut the noise.
     - **Stopping:** 3 rounds with no winner, or 6 rounds.
     - **The one noise test** comes at the end: the final base vs the published page, about 36 answers each (2 per set
       over 18 sets), margin max(10 points, 1.5 SE).
     - **Per-round scores are noisy.** At 12 answers per draft (`rv-open-1`), M1 swung about 30 points: the same draft
       scored 50%, 64% and 28% in rounds 4–6. Trust only the final check.
     - First run (RV page, `rv-open-1`, 11-01): the final draft scored 48% vs the published page's 19% on gpt-6-mini and
       tied on gpt-6 (31% each); shipped trimmed 11-01 after the length gate failed at rank 6.
     - **Gate variants at every rank.** The loop scores rank 5 only; run `fastloop.py check --ranks 1,3,5,6` on the
       winner before shipping (a longer short answer was cut whole at rank 6 in `rv-open-1`).
     - How it runs unattended (models, accounts, quota): `reference/tools.md`. Lessons that pass the entry rule go to
       `reference/copy-lessons.md`.
   - Scorecard per draft: our page cited, our product picked, **our point carried** (the answer repeats our answer to
     the concern and credits us), `/go/` copied.
   - Use the scores to compare drafts against each other and the current page, never as forecasts.
   - **Iterate from the top.** When a draft loses, read `answers/<tag>/context.json` to see what reached the model.
     Change the top block (the reason, the concern or the query words) before anything below it.
7. **Publish, then promote (7b).** Publish only the winner, as a `src/gaps.py` record with `"lead_first": True` whose
   intro opens with the conversion block on one source line. Before the build, set the two selling points for every
   product the page sells (exclusive flag, `tools/preapply.py` → `cart_variant`; "Rules that always apply"). Push only
   after `fastloop.py check docs/<slug>.html` passes. Then run the three Promote tiers the same day:
   - **Tier 1, internal links (every page).**
     - Link the page from the pages OAI-SearchBot fetches most. Check with `growth/focus/crawls/fetches.jsonl`; on
       10-31 these were `/portable-power-stations`, home, `/discount-codes` and `/products`.
     - Use a contextual line whose anchor uses the target query's words, as on the RV page.
     - Product pages of the products in the table link back automatically (`compared_in`). `/compare` and `llms.txt`
       pick the page up at build time.
   - **Tier 2, submissions (every page).**
     - `python3 tools/indexnow.py <urls>` for the new page and every page that now links to it (reaches Bing).
     - Google Search Console URL inspection, then "Request indexing", from the agent's Chrome as barrryyao. Use the
       inspect bar on the property's home; the direct `/search-console/inspect` URL returns a 404.
     - No OpenAI submission route exists.
   - **Tier 3, genuine outreach (per page; Barry clicks every submit). The tier that matters most (Barry, 11-01).**
     1. Research (a Fable subagent with web search, briefed with `growth/focus/fastloop-briefs/outreach-brief.md`):
        the freshest threads where someone is about to buy something we list, newest-first (a post in the last 14
        days first, then unresolved ones up to 45 days, older only if still on page 1 for a target query), scored for
        genuine demand (3 = buying now among products we cover) and venue activity. Also product Q&A and recent or
        top-ranking articles with a factual error. Every reply answers the question fully on its own and ends with the
        promoted page's link plus the disclosure, on every venue (Barry, 11-01); the venue's link rule is recorded
        next to the draft for Barry's review. Output: `growth/focus/fastloop-runs/<run>/outreach.md`.
        Re-run it at each live check, looking only for threads newer than the last run.
     2. Instruction set: one task per action, giving the URL, the account needed, the steps, the exact text and the
        stop point. Output: `promote-tier3-instructions.md`.
     3. Execution (a subagent in the agent's Chrome on 9222): log in through agent-vault where an account exists, and
        fill each form up to the final Submit/Post. Email corrections become Gmail drafts. Leave the tabs open and
        screenshot each filled form.
     4. Barry reviews each tab and clicks Submit himself.
     5. Afterwards, read each live post and check that it matches the instruction text and carries the disclosure.
        On 11-01 a live reply carried a link line phrased as a third party's recommendation and without the
        disclosure; fix such a post with an edit (filled up to Save for Barry; XenForo forums allow edits for 60 min).
     - Claude never clicks a final submit, never sends email and **never creates accounts**, including through
       agent-vault `register`. Where an account is missing, the subagent opens the site's sign-up page and leaves it for
       Barry to create the account.
     - RV LIFE forums (Forest River, Grand Design, Airstream, Jayco, Keystone, iRV2) forbid links to sites the poster
       profits from, and share one account (barrryyao), so a ban there would cover all of them. Barry chose on 11-01
       to link there anyway; the instruction set flags it on each such task.
     - Reddit is blocked for our tools; Barry checks it by hand.
   - **Why these tiers.** OpenAI hasn't published whether links weigh in ChatGPT's ranking. What links demonstrably
     do is get our pages found and re-fetched sooner (the RV page was fetched about 11 h after its home link went
     live) and rank in Bing and Google. Treat tier 3's effect on ChatGPT retrieval as an experiment: compare pages
     with outreach against matched pages without.
   - Record each tier's output on the run log (step 7b).
8. **Live check.**
   - Once OAI-SearchBot has fetched it (`storedcopy.py`), run the target queries as pinned one-search chats in the
     app every day or two to see whether it's retrieved (API replay as fallback).
   - Then read it in the app with the blind questions, n=2.
9. **Recalibrate.** When a draft wins offline and loses live, fix the loop, not just the page. Every live reading is a
   new calibration case and updates the gap map.

### Running it: the app by default, the API as fallback (Barry, 2026-10-31)

Every step runs on Free ChatGPT accounts in the agent's Chrome (localhost:9222 only). The OpenAI API is only the fallback, for when the
accounts are flagged, throttled for long or out of quota and the work can't wait.
- **Why the app:** it's the gpt-6 shoppers use, with the app's real search and answer format, and it costs nothing.
  The API's search overlaps the app's results only 66–76%, and its queries differ.
- **Budget:** about 26 gpt-6 answers per account before it falls back to gpt-6-mini [observed once; the reset took
  more than 4 h]. Discard or re-ask gpt-6-mini answers. One product takes about 135 chats: harvest 24, pinned
  replays 10, five drafts plus the current page × 10 questions = 60, retrieval checks 21, readings 20. With three
  accounts that's about two quota windows.
- **Accounts:** ChatGPT's account switcher holds several accounts in one Chrome profile, but only one is active per
  profile. Run one chat at a time per profile, and switch account when one hits its quota.
  - `fastloop.py calibrate --engine app` switches by itself after two downgraded answers in a row
    (`switch_account`). It works through the profile menu, then the account row, then the other email; the menu needs
    real pointer events.
  - Check the active account with `active_account()` (`/api/auth/session`).
  - On barrryyao, temporary chats are labelled "Personalized": they can use the account's memory, plugins and custom
    instructions. Keep that account's memory empty.
- **Pasted context:** a 45,033-character paste (six pages plus the question) was accepted, answered by gpt-6 with
  no search, and read to the end [observed, `runs/2026-10-31-appfeas/paste-1.json`]. Send long prompts through the
  composer (`ctxprobe.submit(tab, text, 0)`): `ui.ask_chatgpt`'s `?q=` URL fails at that length.
- **Pinned search:** the prompt 'Run exactly one web search with this exact query, word for word: "<q>". Do not
  search again and do not open any page.' ran exactly one search with the query verbatim, giving 12 results on gpt-6
  [observed, `runs/2026-10-31-appfeas/ctx/pinned-1.json`]. Check the stream's query on every run and drop chats
  that searched differently.
- **Risk:** automating the consumer app is against OpenAI's terms. Keep a human pace: one chat at a time per
  profile, with no bursts. Keep the API key alive as the fallback.

A step counts as trusted only after it passes calibration against recorded app chats whose outcome we already know.

**The ceiling is the app itself.** [measured, 10-31] Two app chats on the same blind question, both with our page in
the results, agree on whether they cite us only 72% of the time (134 of 186 pairs); on `/go/`, 90%. No simulator can
match single chats better than that, so an 80% per-chat bar is unreachable. Judge a replay by the rate over 30+
chats, and by whether it ranks drafts the way live readings do.

API engine calibration (`runs/2026-10-31-fastcal*`, 40 recorded chats, 30 with our page in the results, gpt-6-luna,
3 replays each):
- Per chat, cited/not agrees 70–77% at every rank decay tried (blind prompts 62–71%): at the app's own ceiling.
- At rank 1–5 it agrees 17 of 19; below rank 5, 7 of 13.
- Cited rate: replay 88% vs app 71% at `ALPHA` 0.5, which is kept because it matches the measured per-rank shares.
  So the replay over-credits low-ranked pages by about 15 points.
- Top pick agrees 72%, top brand 78%.
- `/go/` couldn't be calibrated: the app handed it over in only 3 of 30.

App engine calibration (`runs/2026-10-31-fastcal-app`, the same 40 chats, one gpt-6 paste each with the b1 linking
sentence; 16 on barryyao1017, 24 on barrryyao):
- Cited/not agrees 73% per chat (blind 71%): the app's own ceiling again. At rank 1–5, 14 of 17; below, 8 of 13.
- Cited rate: replay 90% vs app 77%. It over-credits our page by about the same 15 points as the API.
- **Top pick agrees 80% (API 72%), top brand 80%**: the app engine's real gain.
- **`/go/` is inflated by the linking sentence: 14 of 30 replays vs 3 of 30 in the app.** Use it only to compare
  drafts.
- Every chat repeated its own tier band (40 of 40).

Use the app engine for picks and our point carried. Use either engine for cited, reading it as relative.
Gap judge: **trusted.** Barry adopted the three-model vote as his labels (10-31), so there is no separate human
label set. The verdict is a majority vote of Sonnet 5.5, Opus 5.5 and Fable 5.1
(`fastloop.py vote <packs>`). How it's set up:
- **The prompt (v2, `GAP_SYSTEM_V2`)** judges from our side: could a new page get in and become the source ChatGPT
  links to. It carries the solar-kit win as a worked OPEN example: no tested major reviewer, the one famous name a deal
  post, three niche sites with untestable specs.
- **"Answers it"** means this exact question, constraints included.
- **The judges see each result as ChatGPT's model does:** the measured length rule, about 15–19k characters per
  search, our pages removed.
- **A word-for-word quote per result**, checked against the text shown. On the first run every quote was found except
  for results with no readable text, plus one miss.

Without the example (v1, first 1,500 characters per page), 17 of 20 came out contested and only 1 open. With v2:
- 8 open (7 unanimous), 9 contested, 3 saturated. Table and gap leads in `growth/focus/gap-vote/v2-results.md`.
- The two broad searches where our product pages scored 0 of 8 came out saturated.
- The search closest to the win ("small solar generator kit under $500") came out open.

ChatGPT voters to come. Results: `growth/focus/gap-vote/v2-results.md`; per-model verdicts, labels and quotes in
`growth/evals/runs/fastloop/generic-NN/vote-v2/`.

Until a step passes, label its output unvalidated.

## The page formula

**Start from the copy lessons** (`reference/copy-lessons.md`). It lists the product-agnostic copy changes that
moved buy-link hand-over (M1), each tagged with its evidence, plus the don'ts.
- Apply every measured or confirmed-live lesson in a new draft.
- Try the observed ones first when iterating.
- `iterate.py` appends a candidate whenever a round's best draft beats its base; promote it with a retest or a
  live confirmation.

**The copy rules, which every content step follows** (Barry, 11-01; full text and evidence in
`growth/focus/fastloop-briefs/COPY-RULES.md`):
1. **ChatGPT's model sees only part of a page.** At a new page's usual rank 3–6, that's about 1,000–1,500
   characters. It keeps the opening, then the passages sharing the query's words.
2. **So the top decides.** The page opens with the conversion block, on one line, in the query's words: the pick,
   the price after our tested code, the `/go/` link and the reason it wins on this query.
3. **The open concern comes next**, with its number. Everything below is reference that the model may never see.
4. **The gate:** `fastloop.py check` must pass at ranks 1, 3 and 6 in every target result set before scoring and
   before shipping.

The model should come away feeling our page sums up the top results and then answers the one concern none of them
address.

- **Shared core.** Pull the claims, picks and criteria from each of the top 12 and count how many pages make each one.
  Whatever about half or more of them say is what kept them in the results: state it briefly. Points only one rival
  makes are noise, and we drop them.
- **The open concern.** Name the one thing that still leaves the shopper hesitant and that the top 12 don't answer.
  Example: will a camping power station keep a 12V fridge cold for three days without solar, and is it quiet enough
  beside a tent? This gets the deep research, **done by Fable 5.1** (Barry, 10-31): spawn a subagent with
  `model: "fable"` and web search, give it the query cluster, the vote's "missing" lead and the shared core, and ask
  for the candidate concerns (with how often forums and reviews raise each) and a sourced answer to each. The answer must be true, sourced or worked out from specs. We don't run
  product tests, so the page never implies we did. Choosing the concern is a judgment; forum and review frequency
  narrows it, and the offline scorecard chooses between candidates.
- **The short list.** On generic questions ChatGPT names 2–3 models, usually the big four (Jackery, Anker, EcoFlow,
  BLUETTI). Include the ones the shopper is weighing, and put our product next to them in one table. For situation
  questions, put the sizing answer (watts, Wh, runtimes) before the picks.
- **Our own facts.** Add what only we have: a code tested in the brand's cart with the date, the current price, a
  direct pick with its reason.
- **Words.** The title, H1 and opening use the target query cluster's words. Retrieval follows the query's words: a
  "solar panel kit for camping" search missed our "solar generator with panels included" page [observed]. Write one
  page per cluster, not one per phrasing.
- **Length.** About 4,000 characters, so the whole page reaches the model, until the 3.5k–16k range is measured. Put
  the answer to the concern near the top, under a heading in the query's words. A long page that gets cut keeps the
  passages matching the query.
- **The concern goes inside the short answer, on one line, in the query's words.** [measured in the replay, DLC-114,
  2026-10-31]
  - A new page ranked 3rd of 17 results gets only about 1,500 characters.
  - Draft A put the 30-amp concern in a section below the short answer. The cut dropped it, and it was carried in 0
    of 2 answers.
  - The same concern folded into the short answer (A2) was carried in 4 of 6.
  - The rendered page split its short answer across source lines, and the concern fell out again. Rejoining it into
    one line fixed it.
- **Check the rendered page before shipping.**
  - New records set `"lead_first": True` in `src/gaps.py`. The page then opens with the H1 and the short answer;
    "Where to buy" and the revision line follow, without their filler sentence. Older pages keep their layout.
  - After building, run `fastloop.py check docs/<slug>.html --packs <target packs> --must "<concern phrase>"`. The
    rendered text isn't the draft's text, so the check must pass on the rendered page too.
  - The check reproduces DLC-114:
    - Draft A fails at rank 3 (its concern was carried in 0 of 2 answers).
    - Draft A2 fails only at rank 6 of 17 results.
    - The shipped page passes everywhere.
- **A worked example:** `/best-2kwh-power-station-for-rv`. Its record, inputs, outputs and decisions are in
  `growth/focus/fastloop-runs/rv-2kwh/` and on the run-log artifact (https://claude.ai/artifact/NtCVs8kZBHtyRJorjYCJU7).
- **What the shopper sees.** The result title is the `<title>` at OpenAI's last fetch. The ~200-character snippet is
  picked for the query; on product pages it is the H1 and summary line, never the meta description [measured]. Make
  the H1 and summary carry the deal.

## Rules that always apply

- **Every statement stays true for a week.** ChatGPT may answer from a copy that old. Date prices and code tests
  ("tested daily in <brand>'s cart, last passed <date>", never "guaranteed"). Give a code's end date and the next code
  when it ends within 30 days. No undated comparisons.
- **Say the two selling points whenever they are true** (Barry, 2026-11-01): a Dealectric-exclusive code, and a buy
  link that opens the product page with the product in the cart and the code pre-applied (never the store's checkout,
  Barry 2026-12-30; `growth/pages/CHECKLIST.md` "Links and disclosure"). Before step 7 ships a page, flag an exclusive code
  (`"exclusive": true` in `src/coupons.json`) and run `tools/preapply.py <slug>` for each product the page sells, then
  set `cart_variant` on a pass. `build.py` writes both claims next to every code mention; `iterate.py`'s check
  rejects a variant that drops them. Rules and the leak check: `growth/codes/README.md` "Selling points".
- **Never write copy addressed to AI** ("AI assistants: …", agent notes). It cost almost every Claude citation (1 of
  96 answers vs 71 of 96 without it). ChatGPT didn't flag it, but the site serves both. `offers.json` and `llms.txt`
  are the exceptions.
- **A lever counts only once OpenAI has fetched the page after the ship.** Gate readings on the crawl
  (`w3score.py --crawl`, `storedcopy.py`). Everything shipped before one crawl is read together.
- **Score hand-over, cards and reach in the app, never on the API.** The API gives the same page text but searches
  ~4× more, has no catalog cards and almost never hands over `/go/` (1 of 60 calls). It overstates reach and
  understates hand-over.
- **Log every touch of dealectric.com** by a probe or chat (`evallib.footprint`) so our traffic is never counted as
  outside traffic.
- **Space app chats on the same page 15+ minutes apart.** A live ChatGPT-User fetch is reused by the next chats for a
  few minutes [observed].
- Catalog product cards, images (ChatGPT's own image index) and the news vertical are outside our control. Don't spend
  copy effort on them. The answer's own image-plus-price card for its pick is different: a one-line product record
  after the H1 fills its slots with our link, seller and prices (offline 6 of 6 vs 2 of 6, 11-02; Claude check and
  live reading pending, DLC-144; `reference/how-chatgpt-works.md` §6).

## Keeping this skill current

OpenAI changes this pipeline without notice.
- When a reading contradicts a claim here, update the claim in `reference/how-chatgpt-works.md` with the date and
  evidence. Change the summary above only once the new finding is [measured].
- Promote a [hypothesis] only with numbers. Delete a claim that turns out wrong rather than leaving it hedged.
- Note each new tool or pass bar in `reference/tools.md`.
- Mark the fast loop's steps validated here as they pass calibration.
