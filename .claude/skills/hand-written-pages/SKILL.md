---
name: hand-written-pages
description: How a session writes or edits a Dealectric page by hand (a src/gaps.py or src/compare.py entry outside the page flow) so the daily routines keep it true - records for every product (track_only for rivals), the page's products list, ptype and cluster, copy rules, links, disclosure, building under the repo lock. Use when adding a comparison or "best" page by hand, adding a row or naming a new product on an existing page, adding a rival product, or when the build refuses a page's products list.
---

# Hand-written pages

The checklist is `growth/pages/CHECKLIST.md`; the page flow's pages meet the same one. Read it before writing.

Read `growth/learnings/LEARNINGS.md` too before choosing or writing a page: what our own shoppers' visits and sales
have shown works (page shapes, clusters, codes, what the opening must carry), kept current by the learning loop (DLC-454).

Why it matters: the daily store check reads every **record** and, when a price, stock, ship date or code moves, rereads
every page whose **products list** names it (`growth/stock/page-index.json`, built from the lists; `src/facts.py`
queues changes made outside the store check). A product with no record, or a page whose list leaves it out, is never
reread: its figures go stale unseen (store check patterns 49, 54, 62).

Steps for a new page:
1. Research and draft the page (the `chatgpt-discoverability` skill for titles and copy; `page-flow` when it belongs to
   a cluster's decision map, which it usually does: prefer adding the line to the map).
2. Records first. For each product: ours already? (`grep -n '<model>' src/products.py`). Ours, by a brand we have a
   program with: a full record. A rival: a `track_only` record (fields in the checklist) whose url sells it: run `tools/rivalcheck.py check <slug>`, or `nostore` / `notretail` (the build refuses a rival with none of the three).
   **Rival products** (a product of a brand we have no program with; Barry 12-07, cheapest-wins 12-08; details in `growth/pages/CHECKLIST.md`). Every page
   builder follows these, in this order:
   0. **Check `src/links.json` for the brand before treating a product as a rival** (Barry 12-08). A brand we
      have a program with is never a rival: its product gets a record of ours under the program and our `/go/` link,
      never Amazon, even when Amazon is cheaper (`tools/onboard.py BRAND --program P` makes its rival records ours).
      Only a product the program's store does not sell carries `"program_uncredited": "<date>: <why>"` and is
      shown as a rival. (12-08: Creality's Otter Lite and RaptorX got Amazon links though Creality is our CJ program.)
   1. **The cheapest wins.** If Amazon US sells the exact same item (model, variant, size, pack, kit; a colour
      variant counts), the rival record (or row) carries the listing's `"asin"`, confirmed by a same-item check
      (`tools/rivalamazon.py`). The row links Amazon through our Associates tag when Amazon's price today is below the
      seller's, the same, or within a small margin above it (5%; never under half: used or wrong), and
      the seller's page otherwise. The build re-decides this every day from both prices (`src/rivalrule.py`).
   2. **Else the seller's own US page**, a plain link (no `/go/`, no sponsored tag: we earn nothing) with its price and
      the date read: the record's `url`, confirmed buyable with `tools/rivalcheck.py check <slug>` (stamps `buy_ok`).
   3. **Bought another way** (`rivalcheck.py notretail <slug> --why "<how it is bought>"`): a subscription, a dealer or
      installer quote, the used market, a factory option, parts sold separately. The row stays, without a link, and the
      text says how it is bought and gives no store price it does not have; it may still be the pick.
   4. **Nobody sells it new in the US** (`rivalcheck.py nostore <slug> --why "..."`: discontinued, foreign-market only,
      gone from every store): left off the page entirely, no row, no pick, no mention. A new page never adds one; the
      build drops such rows on existing pages and the page step rewrites the text around them. It comes back if the
      weekly read finds it on sale again.
   The build refuses a rival record with none of `buy_ok`, `not_retail`, `no_store`, and a rival record, Amazon record or
   record-less row of a brand we have a program with (unless `program_uncredited`).
   Amazon-only products: an `asin` row or an Amazon record.
3. Write the entry: rows with `slug` / `track` / `kit` / `asin`; every price, code and stock note typed with its read
   date (a draft with `{buy:slug}`-style tokens: `python3.12 tools/detokenize.py <slug>` types them out as the build
   rendered them; the build refuses tokens); `ptype`, `flow.cluster`, `published`, `checked`.
4. `python3.12 tools/pagelist.py fill <slug>`, then add any nickname the page uses to `"products"` by hand.
5. Build, `python3.12 tools/pagelist.py check`, claimlint, commit and push under the repo lock (checklist, last part).

Buy links never open a store's checkout, and no page says one does (Barry 2026-12-30): what each `/go/` link opens, the
wording and the check are in the checklist, "Links and disclosure".

Editing an existing page: a new row or a newly named product needs its record and a place in `"products"` (step 4
again). Never change a record's price, stock or ship date by hand: `tools/setfact.py`.

A brand whose program approves us: `python3.12 tools/onboard.py <Brand> --program <network:key>` turns its rival
records into ours and gives their rows our buy link (the daily inbox runs it).

## Stock and shipping go up top (Barry 2026-12-20)

Stock and shipping open the page, beside the price and the code. On a product page the build's top block states the
stock with its check date for every product (in stock, sold out, pre-order, ships in weeks) and lists the record's
`ship_notes`: stock and shipping facts beyond that status (dispatch or delivery time, regions it does not ship to,
separate parcels, a variant or bundle part out of stock, sold by / shipped by), each with the date read. Put such facts
in `ship_notes`, placed just before `"caveats"`, never in `caveats` (the bottom list: limits, what is not in the box,
warranty and returns). On comparison, code and coupon pages, state a product's stock or ship date in the same sentence
or cell as its price, never only further down.

## Product guides (DLC-475, Barry 2026-12-20)

A product page can carry a researched buyer's guide in its record: `guide` = [(heading, [paragraph, ...]), ...],
`guide_sources` = [(claim, url), ...], `guide_read` = date, placed just before `"caveats"` (the store check treats
caveats as the record's last field). It renders after the specs; price, stock, code and the check date stay in the
generated block at the top. Guide text holds lasting facts only: the build refuses one that names a price, a code,
stock, a sale or a ship date. Why: OpenAI re-reads pages in proportion to their original text (12-20 reading on DLC-423);
the guides test whether that brings the best sellers' product pages back into its re-read rotation. How they were made
(worker research, Codex draft, Claude fact-check against the opened sources): `growth/productguides/README.md`.
