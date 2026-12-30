# Page checklist (DLC-429, 2026-12-07)

One list for every page in `src/gaps.py` or `src/compare.py`, whether a session writes it by hand (the
`hand-written-pages` skill) or the page flow builds it (`page-flow` skill, `tools/abpage.py`). The build enforces the
items marked **(build)**; the rest are rules the daily store check, its audit and claimlint keep finding when skipped.

## Records: every product on the page has one
- [ ] A record's `url` names the exact variant when the store page opens on another option (the price sweep prints OPTION
      lines), and a kit's comparison with its parts is the record's `"parts": [(slug, count)]`, which the build writes from
      today's prices, never typed. **(lint: OLDPARTS)**
- [ ] Every table row points at a record: `"slug"` for one of ours (our buy link), `"track"` for a rival record, `"kit"`
      for a kit, or `"asin"` for an Amazon-only row. **(build: a `track` with no record is refused)**
- [ ] A product with no record gets one in `src/products.py` before the page uses it. A brand we have no program with:
      `"track_only": True, "program": None`, with brand, name, model, category, the store `url` of the exact variant,
      `price` as read, `in_stock`, `preorder` or `lead` in the store's own words, and `verified` (the read date). The
      store check reads it daily; it gets no page, /go/ link or buy line. A brand we do have a program with gets a full
      record (`tools/gappage.py` validates one).
      The rival record's `url` must be a page where that exact product can be bought (a buy box with a price: the maker's US store first, else a major retailer), never a spec page, help article, dealer locator or 404. Confirm it with `python3.12 tools/rivalcheck.py check <slug>` (stamps `buy_ok`), or, when nowhere sells it new in the US, `rivalcheck.py nostore <slug> --why "..."`, or, when it is bought another way with no store page (a subscription, a dealer quote, used, a factory option, separate parts), `rivalcheck.py notretail <slug> --why "<how it is bought>"`. **(build: refuses a rival record with none of `buy_ok`, `no_store`, `not_retail`; Barry 12-07.)**
- [ ] **Check `src/links.json` for the brand before treating a product as a rival** (Barry 12-08). A brand we have a
      (live) program with gets a record of ours under that program and our `/go/` link, never a rival record and never
      Amazon, even when Amazon is cheaper: `python3.12 tools/onboard.py BRAND --program P` turns the brand's rival
      records into ours, and a new product gets a record under the program (the page flow's links step makes one for a
      row on the program's store). The one exception is a product the store our program credits does not sell (a
      reseller-only item, or one only Amazon carries): its record or row says so in `"program_uncredited": "<date>:
      <why>"`, and it is then shown as a rival is. An Amazon record of a program brand is allowed only as the
      ships-now alternative of a sold-out record of ours (its `alt`). (12-08: the page flow gave Creality's Otter Lite
      and RaptorX Amazon links although Creality is our CJ program.) **(build: refuses a rival record, an Amazon
      record or a row with no record of a brand we have a program with, unless it carries `program_uncredited`;
      `src/rivalrule.py`)**
- [ ] Rival products (a product of a brand we have no program with; Barry 12-07, cheapest-wins 12-08), in this order:
      (a) **the cheapest wins**: if Amazon US sells the exact same item (variant, pack, kit), give the rival record the
      listing's `"asin"` after checking it is the same item (`tools/rivalamazon.py`); the row then links Amazon through
      our Associates tag whenever Amazon's price today is below the seller's, the same, or within a small margin above
      it (5% of the seller's price; never under half of it, a used or wrong unit), and the seller's page
      otherwise. The build decides this at every build from both prices (`src/rivalrule.py`, the one place the margin
      lives), shows the dated price of the store it links, and the footer carries the Amazon Associates line;
      (b) otherwise the row links the seller's own US product page with a plain link (no /go/, no sponsored tag: we
      earn nothing) and shows its price and read date: the record's `url`, confirmed with `tools/rivalcheck.py check`;
      (c) a product nobody sells new in the US (a `no_store` record) is not listed at all: no table row, no pick, no
      mention; the build drops such rows. A rival bought another way, with no store page to link (a `not_retail`
      record: a subscription, a dealer or installer quote, the used market, a factory option, parts sold separately),
      keeps its row without a link, and the text says how it is bought; it may still be the pick. Write prose about
      where to buy a rival without fixing the store ("$X at <seller>, $Y on Amazon, read <date>"): the linked store
      can change as prices move.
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
- [ ] **No buy link opens a store's checkout** (Barry 2026-12-30: the shopper should see the product first). `/go/<slug>`
      opens the product page with the product in the cart and our code applied wherever the network lets us (Awin
      programs with `landing_params` in `src/links.json`, records with `cart_variant`); else the product page with the
      code attached (`DISCOUNT_LINK_HOSTS`); else the plain product page. A kit link opens its first product's page with
      every item in the cart (a CJ store's kit: the store's cart page). Never write a `/cart/<variant>:1` link, and never
      write that a link "opens checkout": say "opens the product page with it in the cart and code X already applied", and
      only when `landing()` in `src/build.py` says so. Check a link with `python3.12 tools/preapply.py <slug>`.
      **(build: refuses a link that opens a checkout, and page text that says one does)**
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
