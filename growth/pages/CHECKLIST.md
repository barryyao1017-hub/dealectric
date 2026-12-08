# Page checklist (DLC-429, 2026-12-07)

One list for every page in `src/gaps.py` or `src/compare.py`, whether a session writes it by hand (the
`hand-written-pages` skill) or the page flow builds it (`page-flow` skill, `tools/abpage.py`). The build enforces the
items marked **(build)**; the rest are rules the daily store check, its audit and claimlint keep finding when skipped.

## Records: every product on the page has one
- [ ] Every table row points at a record: `"slug"` for one of ours (our buy link), `"track"` for a rival record, `"kit"`
      for a kit, or `"asin"` for an Amazon-only row. **(build: a `track` with no record is refused)**
- [ ] A product with no record gets one in `src/products.py` before the page uses it. A brand we have no program with:
      `"track_only": True, "program": None`, with brand, name, model, category, the store `url` of the exact variant,
      `price` as read, `in_stock`, `preorder` or `lead` in the store's own words, and `verified` (the read date). The
      store check reads it daily; it gets no page, /go/ link or buy line. A brand we do have a program with gets a full
      record (`tools/gappage.py` validates one).
      The rival record's `url` must be a page where that exact product can be bought (a buy box with a price: the maker's US store first, else a major retailer), never a spec page, help article, dealer locator or 404. Confirm it with `python3.12 tools/rivalcheck.py check <slug>` (stamps `buy_ok`), or, when nowhere sells it new in the US, `rivalcheck.py nostore <slug> --why "..."`, or, when it is bought another way with no store page (a subscription, a dealer quote, used, a factory option, separate parts), `rivalcheck.py notretail <slug> --why "<how it is bought>"`. **(build: refuses a rival record with none of `buy_ok`, `no_store`, `not_retail`; Barry 12-07.)**
- [ ] Rival products (Barry 12-07; a rival is a product we have no affiliate program for), in this order: (a) if Amazon US sells the exact same item (variant, pack, kit), the row links it through our Associates tag: give the rival record the listing's `"asin"` after checking it is the same item, and only when Amazon prices it today at no more than 15% above the seller's own price (and not under half of it): a third-party markup keeps the seller's link (`tools/rivalamazon.py apply` enforces this); the build makes the row's `https://www.amazon.com/dp/<ASIN>?tag=dealectric-20` link and shows Amazon's dated price, and the site footer carries the Amazon Associates line; (b) otherwise the row links the seller's own US product page with a plain link (no /go/, no sponsored tag: we earn nothing) and shows its price and read date: the record's `url`, confirmed with `tools/rivalcheck.py check`; (c) a product nobody sells new in the US (a `no_store` record) is not listed at all: no table row, no pick, no mention; the build drops such rows. A rival bought another way, with no store page to link (a `not_retail` record: a subscription, a dealer or installer quote, the used market, a factory option, parts sold separately), keeps its row without a link, and the text says how it is bought; it may still be the pick.
- [ ] No second record for a product we already list: search `src/products.py` for the brand and model first; the same
      store page means the same record. A second *listing* (Amazon vs the brand's store) may have its own record.
- [ ] Product facts change only through `tools/setfact.py`, never by hand.

## The page's products list
- [ ] The entry's `"products"` lists every record the page names, nicknames included ("the 300 W Anker").
      **(build: refused with no list, with a slug no record holds, or when a row, token or link names a product the list
      leaves out)** `python3.12 tools/pagelist.py fill <page slug>` adds what rows, tokens, links and names show; add a
      nickname's slug by hand. The page index, and so every reread after a price, stock, ship-date or code change, goes
      by this list.

## Copy
- [ ] Every price, code, stock and ship note is typed text with the date it was read and the seller it came from, ours
      and rivals alike (since 2026-12-07; Amazon: "$299.99 on Amazon (checked 2026-12-06)"). **(build: refuses a
      `{buy:}`, `{price:}`, `{after:}`, `{deal:}`, `{amzp:}` or `{kit:}` token)** A draft written with tokens is typed
      out by `python3.12 tools/detokenize.py <page slug>` (gappage and abpage run it on insert). The page goes to the
      reread whenever a listed product's price, stock, ship date or code moves, so the typed figures are kept true there.
- [ ] Every code named in the text is followed by its test date ("tested daily in BLUETTI's cart, last passed
      2026-12-06"); the store check's `publish` adds or refreshes it each day (`tools/storecheck/codedates.py`).
- [ ] Written for the shopper, in the third person; never addressed to the answering assistant
      (`growth/claude-line-rules.md`). Honest picks: the page leads with the product that wins, ours or not.
- [ ] Ship notes quote the store ("orders ship within 7–13 weeks"); "pre-order" only when the store says so.
- [ ] Every "cheapest / only / most for the money" claim checked against every row and every record in the class.
- [ ] Sources list each figure's page with its read date.

## Links and disclosure
- [ ] Our offers go through `/go/<slug>` (the build writes them from `slug` rows and tokens); Amazon records link
      `amazon.com/dp/<ASIN>?tag=dealectric-20` directly. Affiliate links carry `rel="sponsored nofollow"` (the build).
- [ ] A rival row's `url` is the maker's product page for the exact variant; `tools/storecheck/rowlinks.py` checks it daily.
- [ ] The disclosure page and the Amazon Associates line appear wherever Amazon links do (the build).

## Page record fields
- [ ] `ptype` (numbered / finder / product / …) and `flow.cluster` set, so the ledger files the page's visits under the
      right cluster and page type (`tools/pageflow/ledger.py`); `published`, `checked`, `updated`.
- [ ] Linked from its hub page; named in chat or reports as a link to the live page.

## Building and publishing
- [ ] Edit, build and commit under the repo lock: `python3.12 tools/repolock.py run <name> -- sh -c '<edit; python3.12
      src/build.py; git add …; git commit …'` (or a temporary worktree when another session is at work in the checkout).
- [ ] `python3.12 tools/pagelist.py check` and `python3.12 tools/storecheck/claimlint.py` on the page before pushing.
- [ ] Never hand-edit `docs/`; never `--no-verify`. Worker deploy (`bash worker/deploy.sh`) when `worker/src/links-map.json`
      changed.
