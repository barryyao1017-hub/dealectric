# Fact check of the pages OpenAI refetches daily, 2026-12-08 (run 1)

One Fable 5.2 checker per page (brief: `BRIEF.md`), reading each seller-changeable fact against the seller's own page
or cart; a Fable judge per page was to re-verify. Workflow run `wf_22a68ded-3e1`.

**Stopped by the Fable usage limit** (resets Dec 9 4 pm PT): 163 of 431 pages checked, 268 not checked, no judge ran.
Per-page write-ups: `pages/`; all findings: `findings-run1.jsonl`; raw result: `run1-result.json`.

| | Claims |
|---|---|
| Checked | 7,916 |
| Matched the store | 6,429 (81%) |
| Wrong | 1,073 (13.6%) |
| Inconsistent within our site | 322 (4.1%) |
| Could not verify | 77 |
| Not checked (pages past 40 products) | 871 |

Findings are **unjudged**. By kind (keyword split): stock / ship date ~720, price ~440, code amount or status ~250.

## Causes found
1. **Page reread backlog (most of it).** 1,142 of the 1,388 wrong/inconsistent findings (82%) are on pages waiting in
   `growth/stock/pending-pages.json`: 718 pages queued since 12-04..12-08, 701 never tried. The store check read the
   new facts but has not yet rewritten the prose: on 12-07 it reread 420 pages, left 320 over its cap and dropped 17
   whose edits broke `src/` (Python syntax). Example: the AC180 pages still say DEALECTRIC was refused on 12-07.
2. **Code savings included the Seel add-on's share** (10 rows, e.g. BVBF07 "$11.12" on a $151.99 fridge; the cart takes
   $10.63). Fixed in `tools/codesweep.py` (b36444191) and the 12-07 rows corrected.
3. **Pre-order note garbled** (`stock_note`): half-cut brackets, "ships an unannounced date", passed dates shown as
   ship dates. Fixed (db8cc5bf4).
4. **Home page count** 330 vs a 340-row code table (hand-checked codes). Fixed (db8cc5bf4).
5. **Day-over-day moves**: prices read 12-07 that changed by 12-08 (UGREEN NAS, Amazon). Inherent to a daily read.
