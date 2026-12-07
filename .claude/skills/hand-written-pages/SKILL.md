---
name: hand-written-pages
description: How a session writes or edits a Dealectric page by hand (a src/gaps.py or src/compare.py entry outside the page flow) so the daily routines keep it true - records for every product (track_only for rivals), the page's products list, ptype and cluster, copy rules, links, disclosure, building under the repo lock. Use when adding a comparison or "best" page by hand, adding a row or naming a new product on an existing page, adding a rival product, or when the build refuses a page's products list.
---

# Hand-written pages

The checklist is `growth/pages/CHECKLIST.md`; the page flow's pages meet the same one. Read it before writing.

Why it matters: the daily store check reads every **record** and, when a price, stock, ship date or code moves, rereads
every page whose **products list** names it (`growth/stock/page-index.json`, built from the lists; `src/facts.py`
queues changes made outside the store check). A product with no record, or a page whose list leaves it out, is never
reread: its figures go stale unseen (store check patterns 49, 54, 62).

Steps for a new page:
1. Research and draft the page (the `chatgpt-discoverability` skill for titles and copy; `page-flow` when it belongs to
   a cluster's decision map, which it usually does: prefer adding the line to the map).
2. Records first. For each product: ours already? (`grep -n '<model>' src/products.py`). Ours, by a brand we have a
   program with: a full record. A rival: a `track_only` record (fields in the checklist) whose url sells it: run `tools/rivalcheck.py check <slug>`, or `nostore` / `notretail` (the build refuses a rival with none of the three).
   Rival products (Barry 12-07; a rival is a product we have no affiliate program for), in this order: (a) if Amazon US
   sells the exact same item (variant, pack, kit), the row links it through our Associates tag: give the rival record the
   listing's `"asin"` after checking it is the same item; the build makes the row's `https://www.amazon.com/dp/<ASIN>?tag=dealectric-20`
   link and shows Amazon's dated price, and the site footer carries the Amazon Associates line; (b) otherwise the row links
   the seller's own US product page with a plain link (no /go/, no sponsored tag: we earn nothing) and shows its price and
   read date: the record's `url`, confirmed with `tools/rivalcheck.py check`; (c) a product nobody sells new in the US (a
   `no_store` record) is not listed at all: no table row, no pick, no mention; the build drops such rows. A rival bought another way, with no store page to link (a `not_retail` record: a subscription, a dealer or installer quote, the used market, a factory option, parts sold separately), keeps its row without a link, and the text says how it is bought; it may still be the pick. Amazon-only: an `asin` row or
   an Amazon record.
3. Write the entry: rows with `slug` / `track` / `kit` / `asin`; every price, code and stock note typed with its read
   date (a draft with `{buy:slug}`-style tokens: `python3.12 tools/detokenize.py <slug>` types them out as the build
   rendered them; the build refuses tokens); `ptype`, `flow.cluster`, `published`, `checked`.
4. `python3.12 tools/pagelist.py fill <slug>`, then add any nickname the page uses to `"products"` by hand.
5. Build, `python3.12 tools/pagelist.py check`, claimlint, commit and push under the repo lock (checklist, last part).

Editing an existing page: a new row or a newly named product needs its record and a place in `"products"` (step 4
again). Never change a record's price, stock or ship date by hand: `tools/setfact.py`.

A brand whose program approves us: `python3.12 tools/onboard.py <Brand> --program <network:key>` turns its rival
records into ours and gives their rows our buy link (the daily inbox runs it).
