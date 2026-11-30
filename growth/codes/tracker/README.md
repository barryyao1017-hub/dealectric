# Code tracker

Barry, 2026-11-30: one place that tracks every discount code we hold, by brand and cluster: its discount, when it
ends, when it was last cart-checked, and the orders it earned. It is the dashboard
[Dealectric Code Tracker](https://claude.ai/artifact/HfGaQSKfEu6dxcT1cwoBXV), linked from the Command Center board
beside the daily store check, which keeps it current.

The tracker reads; it never tests a code or changes a record. The codes themselves live in `src/coupons.json`, kept
by the daily store check (`growth/storecheck/README.md`).

| File | What |
|---|---|
| `tools/codetracker.py` | Joins `src/coupons.json`, `src/products.py`, `growth/pageflow/clusters.json`, the latest `growth/codes/<date>-checks.jsonl` and D1 `sales` into four row files. |
| `out/codes.json` | One row per code: state, kind, discount, what it applies to, end date and days left, last check, orders. Not committed. |
| `out/brands.json` | One row per partner brand: live codes, best code, next end date, orders. Not committed. |
| `out/clusters.json` | One row per cluster, plus "outside the clusters". Not committed. |
| `out/daily.json` | One row per day for the last 42 days: live codes, brands with a code, orders by code. Not committed. |
| `history.json`, `sales_cache.json` | Local working files (the day counts; the last D1 read). Not committed: the repo is public and these carry order figures. |
| `page/index.html` | Source of the dashboard page (the live copy is the artifact's `files/index.html`). |

## What the words mean

- **State**: Live (shown on the site), Failed last check (shown, refused at its newest test), Awaiting first test,
  Works, not shown (`publish: false`), Ended (past `expires`), Rejected, Inconclusive.
- **Kind**: Dealectric-only (`exclusive`), Network or brand, Coupon site.
- **Cluster**: from the categories of the products the code covers. A code or brand counts in every cluster it has
  products in; a category outside the seven clusters lands in "outside the clusters".
- **Ends**: `expires` as a date; "No end date" when the key is present and empty (the brand said it runs on); "Not
  known" when the key is absent.
- **Needs a look**: ends within 14 days, failed its last check, never passed, or untested for more than 3 days (7 for
  `hand_checked` codes).
- **Orders by code**: CJ names the code on the order. Awin names none, but every link of ours carries a click
  reference, so an Awin order with no click reference can only have come through a code assigned to us; it is
  credited to the brand's Dealectric-only code (the first one listed when a brand has two). Declined orders are left
  out. A brand whose code has no voucher tracking on Awin (Giraffe Tools, Wuben) earns nothing by code.
- **Past days** are rebuilt from git: the last commit of `src/coupons.json` on or before each day.

## Refresh (the daily store check's last step)

1. `python3.12 tools/codetracker.py` (needs the Cloudflare token in the keychain for the D1 read; `--no-sales`
   reuses the last read).
2. Upload each of the four `out/*.json` files to the artifact as an asset (Artifact tool, `asset: true`, one call per
   file).
3. For each dataset (`datasets/codes`, `brands`, `clusters`, `daily`): read it, then `update` `source.url` to the new
   `/_blob/<id>` and `updated` to `{at: <UTC now>, by: "Daily store check"}`, pinned with `if_version`.

The page needs no change for a data refresh. Old uploads are not removed by the routine (about 370 KB a day); clear
unreferenced ones by hand now and then.
