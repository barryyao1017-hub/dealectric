# Rework pilot, 2026-12-30 (Barry; DLC-518)

Question: does rebuilding a dead comparison page at the same URL, from deep research, bring shoppers to it?

- **Pages**: from the cleanup's rework bucket (45+ days live, no shopper in 28 days), the ones that carry a brand with an
  exclusive code and that ChatGPT fetched in the last 28 days: 25 candidates, 20 to be treated, in waves of five.
- **Control**: the other rework-bucket pages, left as they are (growth/cleanup-2026-12-30.csv, bucket "rework").
- **Method**: per page, the deep-research skill on Opus 5.6 high (three researchers covering the page builder's six
  angles in pairs: A+B, C+D, E+F; then a report writer), then `tools/abpage.py`'s own compose, verify and apply (Opus 5.6
  high) with the page in `abpage.REWORK`: same URL, new title, h1 and opening. Same gates as every page.
- **Files**: `briefs/` (what each researcher was given), `research_notes/<title>/`, `reports/<title>.md`,
  `brief.py` and `rework_run.py` (the two scripts as run from a scratchpad; they read the cleanup's page table).
- **Read on**: 2027-01-27 (28 days): shopper visits, clicks and sales per treated page against the control, and whether
  ChatGPT's reads of them changed.

## Wave 1 (published 2026-12-30)
best-self-heating-lithium-battery, best-2000wh-power-station, best-power-banks-for-flying,
iphone-17-25w-wireless-charger, best-power-station-for-12v-fridge

## Notes from wave 1
- Researchers' price reads of brand stores from this Mac drew 429 and 403 answers while the store check was running:
  later waves take our brands' prices from the records and do not read those stores.
- No researcher may retry a refused page with a browser user agent, or touch another agent's scratch files.

## Wave 2 (published 2026-12-31)
best-trolling-motor-with-battery, power-station-to-run-a-chest-freezer-for-3-days, best-power-station-for-travel-trailer,
solar-generator-that-can-run-a-well-pump, can-a-power-station-be-a-ups-for-a-gaming-pc

## Notes from wave 2
- The chest freezer page's pick (a Pecron pair) is a product we do not link: applied with `keep_pick`, so the page opens
  with no buy link of ours. The gate's first refusal ("/go/ link cut") was this, not a fault.
- Brand stores still answered this Mac's price tool with 429 when researchers were told to leave our brands' stores
  alone, so the limit was on the Mac that day, not caused by one wave.

## Wave 3 (published 2026-12-30 Pacific)
best-4patriots-solar-generator-alternative, power-station-to-keep-reptile-heat-on-in-a-power-outage,
bluetti-apex-200-vs-apex-300, best-power-station-for-window-air-conditioner

## Notes from wave 3
- The Mac's clock moved from JST to Pacific time mid-wave: every build then differed from the committed docs by its
  dates, and `abpage.apply` skipped pages over "uncommitted changes" until one clean rebuild was committed.
- Two openings were edited by hand after the text-budget gate (fastloop, ranks 3 and 6) cut them: 4Patriots (search
  words Patriot Power Generator, specifications, price added) and Apex 200 vs 300 (specifications, expansion). Facts
  unchanged; each draft.json carries a `hand_edit` note. Cause on the Apex page: a pre-order pick's stock line and
  ships-now alternative sit above the opening and share its chunk.
- The window air conditioner page's pick (Pecron F3000LFP) is not linked: `keep_pick`. Pecron also won the chest
  freezer page.
- Found for the records, not fixed here: the Apex 200 has three 20 A outlets plus a TT-30, not four (14 records).
