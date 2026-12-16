# Dealectric learnings

What shoppers' behavior has taught us, kept current by the learning loop's review (rules: `README.md` here). Every
page builder reads this before choosing or writing a page. A lesson is evidence, not a rule of the site: the project's
conventions in CLAUDE.md win where they differ.

## Sales

- **L-1** [trial · since 2026-11-21 · last 2026-12-16 · season: none] Most orders are code-only (no click): 112 of 145 net orders 10-28..12-10. ChatGPT shows our code beside the store and the shopper types it, so `/go/` clicks and page visits see ~8% of orders. Judge pages by the sales their products and codes earn, not by clicks. Evidence: D1 sales by sub-ID, 12-11 read. Review 12-16: holds, 108 of 140 orders 11-17..12-14 had no click (18 of 24 in the week to 12-14).
- **L-2** [trial · since 2026-12-11 · last 2026-12-16 · season: none] An own-name Dealectric code is what earns: orders per product page 0.63 for BLUETTI and ALLPOWERS, 0.20 for other brands with an own code (QIDI, 3DMakerpro, Birdfy, GL.iNet), 0.03 with a public affiliate code, 0.01 with none. Ask every brand for one; favor brands that have one. Evidence: 12-11 read. Review 12-16: holds; the week to 12-14 sold 13 orders outside BLUETTI/ALLPOWERS, all but 3 at brands with an own code (QIDI 5, GardePro 4, GL.iNet 3).
- **L-3** [trial · since 2026-11-17 · last 2026-12-11 · season: none] Every sale outside BLUETTI/ALLPOWERS so far came from ChatGPT, often from a product link written straight into the answer. Evidence: sales vs dash_hc through 12-11.

## Pages that draw

- **L-4** [trial · since 2026-11-18 · last 2026-12-11 · season: none] Numbered pages (a capacity, wattage, count or price cap in the question and slug) are the strongest non-seasonal shape, ~1.5x; "for-<use>" pages 0.6x; question slugs, situation/use-case pages, X-vs-Y and one-link "what do I need for X" kit pages draw nobody. Power: kits by budget, Wh, AC watts or panel watts. Evidence: comparison pages 14+ days old, 12-11; kit pages 11-17..12-04.
- **L-5** [trial · since 2026-12-11 · last 2026-12-11 · season: none] Cluster beats page type for visits per page: solar-kit 5.2, dash-cam 3.8, keyboard 3.4, portable-monitor 2.3, power-station 0.9, lithium-battery 0.4. Evidence: comparison pages 14+ days old, 10-28..12-10.
- **L-6** [trial · since 2026-12-11 · last 2026-12-16 · season: none] The visited clusters (dash cam, monitor, keyboard) have almost no own-code brands, and own-code brands have few visited pages: the gap between traffic and money. Evidence: 12-11 read. Review 12-16: sharper: dash-cam, portable-monitor and power-bank drew ~250 shoppers and 0 orders in 28 days (~290 pages), while 3d-printer earned $503 on 22 shoppers.
- **L-7** [trial · since 2026-12-11 · last 2026-12-11 · season: none] The first 14 days predict a page: 3+ visits then and 90% keep drawing (6.9 later visits per page); 0 and 30% do (0.6). Evidence: ledger, 12-11.
- **L-8** [trial · since 2026-12-11 · last 2026-12-11 · season: none] The page flow's score did not predict visits (45 pages 9-13 days old: top half 0.68 visits/page, bottom half 1.35); its demand term was 0 on 307 of 316 lines. Weight the queue by these lessons, not by the score alone. Evidence: 12-11 read.

## Being handed over by ChatGPT

- **L-9** [trial · since 2026-11-18 · last 2026-12-05 · season: none] The buy link is handed over when our through-link price is the strictly lowest same-item price in the answer, our page is in the results, and the page's first ~400 characters carry store price, code price, code name, test date and the `/go/` URL. A daily-fetched hub page that leads with that full offer sentence hands over best. Evidence: 160-product check 11-18; Mole harvest 11-28.
- **L-10** [trial · since 2026-11-14 · last 2026-12-05 · season: none] Where OpenAI's catalog binds a product (a card with the store's own buy button: BLUETTI since ~11-28), the buy slot goes to the card and our part shrinks to the code. Un-carded products (kits, bundles, brand-store-only items) get our link. Prefer un-carded lines; on carded ones, lead with the code. Evidence: 1,013 chats 11-07..11-13; 24 chats 12-05.
- **L-11** [trial · since 2026-12-06 · last 2026-12-06 · season: none] OpenAI refetched ~90% of Article-typed pages and ~1% of Product-typed ones, so product pages relayed stale codes; product pages became Articles about the Product 12-06 (DLC-423 checks the refetches). Evidence: OAI-SearchBot fetches 11-20..12-06.
- **L-12** [trial · since 2026-11-13 · last 2026-12-05 · season: none] Demand first: an open question no one searches draws no one. Measured-result questions ("which X runs Y longest") are open ~40% of chats; situation questions ~3%. OAI-SearchBot crawls what the hubs link, so every page must be linked from a hub. Evidence: gap and open-query pilots, 11-08..11-20.

## Seasons

- **L-13** [trial · since 2026-12-03 · last 2026-12-16 · season: winter 2026-27 to 2027-03-01] Power/solar demand falls ~50% after Cyber Monday every year (Google Trends, 5 years): December is the trough, one storm-driven jump of +30-170% has come between Dec 18 and Jan 20, the lasting rise starts in March and peaks June-July, with a second high October to Black Friday. BLUETTI orders went 3.3/day (Nov 14-20) to 0.5/day (Dec 1-10); no brand replaced it. Revisit 2027-01-20 when the pre-ordered kits ship (DLC-445). Evidence: Trends 12-04; D1 12-10. Review 12-16: holds; solar-kit clicks 54 → 15 and orders 5 → 2, week to 12-14 vs the week before.
