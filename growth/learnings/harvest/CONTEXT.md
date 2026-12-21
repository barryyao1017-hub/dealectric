# Harvest context: what the review needs to know before it picks searches (H-14, H-15)

Read this whole file before writing candidates or orders. Sections are also quoted into the worker's drafting prompt
(`harvest.py draft`) and into each order's brief, so keep their headings.

## The change (H-5)

Around 12-17 ChatGPT's app search changed, undocumented (the developer API did not). On 66 searches of Nov 1–22
re-run with the identical prompt on 12-21 (`growth/evals/runs/2026-12-21-index-shift/`):

| Kind of site | Nov 1–22 | 12-21 |
|---|---|---|
| Independent review sites (us, 1Lumen, OffGridCurrent…) | 50% | 23% |
| Major publications (TechRadar, RTINGS, Wired…) | 12% | 8% |
| Makers' own sites | 19% | 25% |
| Retailers | 10% | 13% |
| Papers, government, PDF manuals, file hosts | 2% | 25% |

Results per search went from 21 to 32. We were in 13 of the 62 non-Black-Friday searches, down from 21. Review
content of every size lost slots to primary sources. It is not a penalty on us: some of our pages still hold #1.
It may pass. `harvest.py score` records the site kinds of every search it scores, so each batch shows whether it
still holds.

## What works now

Our pages that kept #1 on 12-21 each answer one precise question that few other pages answer exactly:

- [universal-travel-adapter-with-built-in-220v-to-110v-voltage-converter](https://dealectric.com/universal-travel-adapter-with-built-in-220v-to-110v-voltage-converter): "Is there a universal travel adapter that also converts 220V to 110V for US devices?"
- [cheapest-nas-for-infuse-apple-tv-4k-remux](https://dealectric.com/cheapest-nas-for-infuse-apple-tv-4k-remux): one exact use (Infuse, 4K remux, SMB/NFS), one exact constraint (cheapest).
- [best-nas-under-1000-for-small-office-10-users](https://dealectric.com/best-nas-under-1000-for-small-office-10-users): a price cap and a user count.
- [1kwh-power-station-with-1000w-solar-input-two-ports](https://dealectric.com/1kwh-power-station-with-1000w-solar-input-two-ports): a capacity, a solar wattage and a port count.
- [usb-c-cable-240w-and-40gbps](https://dealectric.com/usb-c-cable-240w-and-40gbps) stayed in the results but fell from #1 to #12.

What they share:
- The title and H1 are the question in the shopper's words.
- The first sentence answers it directly ("Yes, …" or "The cheapest … is X").
- The deciding figure comes from a primary or measured source, named and linked: NAS Compares' 112.53 MB/s read, Synology's own 40-user load test, the solar input's voltage math from the maker's specs.
- They state what the product does not do (the TC03 runs electronics, not a hair dryer).

What fell out: broad "best X for Y" lines where dozens of listicles compete. Examples:
- [best-2kwh-power-station-for-rv](https://dealectric.com/best-2kwh-power-station-for-rv) lost all 6 of its searches, though it was crawled 12-20 and its copy is current.
- [best-2-bay-nas-under-300-home](https://dealectric.com/best-2-bay-nas-under-300-home).
- An X-vs-Y page (UGREEN vs Anker 160W).
- The triple-screen extenders and the trolling-motor battery.

Listicles are not barred: most of the independent sites still in the results are listicles. There are fewer slots,
and the crowded searches are where we were squeezed out.

The evidence is thin: about 20 searches with us in them, each re-run once. These pages are where to start, not a
rule. **The shape is not limited to spec pages.** Any shape the page flow builds, or one ordered as a `shape`
experiment, qualifies when the harvest shows its search is weak and the page can answer it exactly. Examples:
- "will X run Y and for how long" (measured or worked-out figures);
- compatibility ("does X work with Y");
- the alternative to a market leader (H-9);
- one brand's lineup (H-8);
- a troubleshooting or sizing question whose answer is a product.

What a page needs, whatever its shape, is a precise question, an exact answer at the top, and a deciding fact the
shopper can verify at its source.

## Writing candidate questions

- **Demand first.** Every question is one real buyers ask: grounded in a forum, Reddit, store Q&A or review thread, with its URL in `asked`.
  - A need made up to fit a spec sheet is not a candidate, however precise. Examples from the first trial: "fits a 25×21×3-inch storage slot", "a lithium titanate preset".
  - Prefer needs many buyers of the category share: a runtime for a common use, a compatibility, a size or weight limit for a common situation, a price cap.
- Write them as a US shopper would type them into ChatGPT. Pin one precise need: a number, a limit, a compatibility or a use with its spec. One need per question.
- A product we link must honestly be in the top three answers. Name the fact that puts it there.
- Never name Dealectric. Name a brand or model only when the shopper already has a rival in mind ("alternative to Bird Buddy that…").
- No page of ours may answer it already: check the ledger and the cluster's map.
- Skip seasonal and deal questions (Black Friday, "deals"), and questions about price alone.
- Vary the needs across a product's real breakpoints (capacity, size, wattage, compatibility, environment, a user count).
- **H-14 (reinforce):** start from searches we lost (`harvest.py lost`), ChatGPT's own searches where we were absent (`reviews/<day>/demand.md`), and the products and pages in `leads.md`. Write the precise questions their buyers ask next.
- **H-15 (the unseen catalog):** start from `harvest.py dark`. A brand with no cluster (its `cluster` is empty) needs a `cluster` order before its search orders can be built. Take brands in rank order (own Dealectric code first), and aim for a few products per brand rather than every product.
  - A product with no honest precise question is a finding: `draft` records it in `no-honest-question.jsonl`. Report the list in the review; don't force a page for it.
- Write about 2.5 candidates per page wanted, because about 40% turn out open. Aim for about 50 pages per experiment over its first two or three batches.

## Judging the harvest

`score` marks a search **open** when all three hold:
- the worker judge finds at most one thin exact answer;
- no page of ours was in any of its chats;
- ChatGPT searched in at least half of the chats.

Read `report.md`. The judge has seen only the titles and the start of the answer.
- **Check the borderline rows yourself**: a "contested" search with two weak pages can still be worth a page.
- **Drop rows with misleading open verdicts**: an "open" search that ChatGPT answered from memory, or one whose results are about something else, says nothing about whether a page would win.
- **Treat "missing" as the brief's core**: it is the gap the page fills.

## Writing the order

Use one `search` order per open search you keep (`harvest.py order <qid>` drafts it; finish it and run
`tools/pageflow/orders.py add --file`). The page flow builds on the question directly. The brief is all its
researchers and writer know about why this page exists, so it carries:
1. the question, and ChatGPT's own search words, which the title, H1 and first sentence use;
2. the gap ("missing"), and what the pages holding the slots get wrong or leave out;
3. the honest picks and the fact that puts ours among them;
4. the exemplar from "What works now" that this page should resemble, and what to copy from it;
5. the shape, if it isn't a numbered or finder page;
6. what the page must not do: no broad roundup, no padding before the answer, nothing the sources do not support.

## Sizing and timing

- About 1.6 minutes a chat. 4 chats a search means about 15 searches an hour.
- The window runs from after the daily update (about 11:00) to 22:30, about 400 chats a day. The page flow takes ChatGPT from 23:00.
- 125 candidates per experiment take about 2.5 days of chats.
- Score each day as searches finish, and order the open ones the same day, so pages start building while the harvest goes on.
