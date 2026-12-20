# Stock and shipping notes moved up top (Barry 2026-12-20)

Barry: stock and shipping open every page, beside the price and the code, not in the caveats at the bottom.

- Product pages: the top block now states stock for every product with its check date (in stock included; Amazon
  records use the daily Amazon read, or say stock was not confirmed when that read had no price). The store check's
  managed caveat ("Checked <date> on <store>: ...") stays first in `caveats` (the Dealectric connector reads it there)
  but renders in the top block only, and only when it says more than the status line.
- New record field `ship_notes` (just before `caveats`): stock and shipping facts beyond the status, each dated, shown
  under the status line.
- Migration: the 3,719 non-managed caveats were sorted by the worker (Codex gpt-6.3-astra, judge tier); 249 judged
  stock/shipping were reviewed by hand: 217 moved to `ship_notes`, 12 kept in caveats (mainly price comparisons),
  20 dropped (stock snapshots 3+ weeks older than the record's latest check and superseded by it, a note that went
  against the record's current status, and one addressed to "recommending"). `migration-log.json` lists each record's
  moved and dropped notes.
- Comparison, code and coupon pages already gave a product's stock beside its price (short answer, table, code
  table); unchanged.
