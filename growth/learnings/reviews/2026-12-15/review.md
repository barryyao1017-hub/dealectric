# Learning loop review, 2026-12-16 (data through 2026-12-14 Pacific)

First review, run in a hand session (Opus 5.5) so Barry could see the reasoning before the scheduled Fable runs.
Pack: `pack.md` here. Windows: W = 12-08..12-14, P = 12-01..12-07, M = 11-17..12-14.

## What I saw

| | W | P | M |
|---|---|---|---|
| orders | 24 | 13 | 140 |
| commission | $684 | $426 | $5,540 |
| shoppers (visitors) | 360 | 277 | 1,378 |
| `/go/` clicks | 113 | 159 | 877 |

1. **The money is spreading out.** Over M, BLUETTI and ALLPOWERS made 96 of 140 orders and $4,409 of $5,540. In W they made 5 of 24.
   The other 19 came from ten brands: QIDI 5, GardePro 4, GL.iNet 3, Birdfy 2, and one each for ESR, MUNBYN, EarFun,
   EVDANCE and 3DMakerpro. W beat P on orders and commission even with solar-kit clicks down from 54 to 15 (L-13).
2. **QIDI is the quiet earner.** It took 15 orders and $522 over M, all but 3 with no click, on 88 3d-printer pages that drew only
   22 shoppers. The QIDI page ChatGPT reads most is [/qidi-discount-codes](https://dealectric.com/qidi-discount-codes)
   (13 reads), then [/qidi-q2](https://dealectric.com/qidi-q2) and the `/go/qidi-q2` link. That fits L-1 and L-2: our
   code is relayed in the answer and typed at the store.
3. **Traffic and money live in different clusters.** Over M:

   | cluster | pages | shoppers | orders | commission | $ per page |
   |---|---|---|---|---|---|
   | solar-kit | 209 | 148 | 70 | $3,347 | 16.01 |
   | 3d-printer | 88 | 22 | 14 | $503 | 5.72 |
   | travel-router | 32 | 10 | 3 | $157 | 4.92 |
   | power-station | 318 | 130 | 25 | $1,128 | 3.55 |
   | dash-cam | 104 | 107 | 0 | $0 | 0 |
   | portable-monitor | 109 | 95 | 0 | $0 | 0 |
   | power-bank | 80 | 50 | 0 | $0 | 0 |
   | keyboard | 81 | 106 | 3 | $22 | 0.27 |

   The page flow ranks clusters by visits per page: the ledger prior, and the "proven" tier set from early visits. So
   it keeps feeding the three zero-money clusters first. Codes alone don't explain the gap: power-bank has five brands
   with a code and still has no orders. That stays a hypothesis (H-3), not a lesson.
4. **The click filter hides real shoppers.** 7 of 41 orders that carry our sub-ID came from clicks that `dash_hc`
   excluded: real phones and desktops with no referrer and no assistant tag. Orders and product matching are fine; click
   counts run low. Logged as DLC-455 rather than changed here, because the dashboard, the ledger and this loop share
   that filter.
5. **GardePro orders don't match our records.** 4 of 5 GardePro orders ($144-$169) fit no record price, with or without
   DEALECTRIC15, so shoppers are buying sets we don't list (H-4).
6. The "internal" platform rose from 40 to 126 shoppers week over week (flagged daily). These are visits arriving from
   our own pages with no outside source recorded. Not explained yet; nothing acted on.

## What I changed

- **Page flow:** moved dash-cam, portable-monitor and power-bank from tier `proven` to `adjacent` in
  `growth/pageflow/clusters.json`. Their map refreshes now come after the money-proven clusters, and they share the 20%
  build slice instead of the 70% one. Their pages stay up. Expected: more research goes to earning clusters, with
  outside-BLUETTI/ALLPOWERS orders holding at 10+ a week. Check 2027-01-13 (`actions.jsonl`).
- **Hypotheses opened** (the daily runs now record their evidence, 28 days backfilled):
  - H-1: QIDI's orders come from our code relayed by ChatGPT.
  - H-2: winter money moves to the non-power clusters that have an own code.
  - H-3: traffic without money in five clusters.
  - H-4: GardePro sets missing from our records.
- **Lessons:** L-1, L-2, L-6 and L-13 re-tested and stamped 2026-12-16. L-6 now carries the sharper numbers. L-4, L-5,
  L-7 to L-12 had no new evidence this week and keep their dates. Nothing promoted or archived: every lesson is in its
  first review.

## Left for Barry

Nothing needs your yes. You set the tiers, and they now follow money rather than visits. Say if you'd rather they didn't.

## About the loop itself

- The ledger's per-page sales count only orders with our sub-ID, which is ~20% of orders. The page flow should read
  cluster money from `trend.jsonl` (code-only orders matched to products) instead. Next review: give `propose.py` a
  money term, once H-2 and H-3 have a few more weeks.
- The pack's "pages published" counts records by their `published` date, which rebuilds move (1,601 in 28 days). Use
  first-commit dates (`ledger.added_dates`) next time.
- Product pages show clicks but ~0 page views: ChatGPT links `/go/` straight from the answer. Judging those pages by
  views is wrong; judge them by clicks and orders.
