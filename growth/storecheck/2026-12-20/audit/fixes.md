# Audit fixes, 2026-12-20 run (fixed 2026-12-21)

39 findings, every store re-read in Agent Chrome background tabs (12-21, ~05:00–06:30 UTC). 36 fixed in `src/`, 3 auditor errors. Nothing was built or committed.

## By cause
- **repeat:7**, typed figures weeks old with no record or never reread: 17. Dabbsson 3000L $969 (7 places), DELTA 3 Max Plus $1,149, EverFrost spare $359.99, the $1,159.99 bundle, BODEGACOOLER $269.99, Vatrer $1,499.99, Central Computer $1,184.99, KB7 "not in stock", Corsair $229.99.
- **miss**: 12. DELTA 3 Max Plus "available", F3000's "3 to 7 weeks" notice (3), Zowietek code price and ship note, A229 Ultra "unavailable on Amazon", LiTime's one-discount $846 (2) and its "no code applied" line, the dead Anker source link, GK001 named where GK10 gives $90.
- **repeat:4**: 2. DS925+ called "sold out". Amazon has it from a third party at $886.
- **repeat:65**: 2. LiTime code block: the saving and the cart total didn't add up.
- **repeat:81**: 1. UGREEN sale had no end date.
- **repeat:33**: 1. Unscoped "cheapest tri-mode at Gamakay".
- **bad_fix**: 1. DEALECTRIC8 was onboarded today at 8%, but every cart takes 10%.
- **auditor_error**: 3. Koolatron, TerraMaster and ASUS rows. The name links the maker's page, while the price cell says "on Amazon" and the buy link opens Amazon. This meets patterns 18 and 50, so nothing changed.

## What changed
- **Pages (`src/gaps.py`)**
  - best-3000w-power-station: all 13 findings.
  - The same stale facts on other pages:
    - DELTA 3 Max Plus: which-ecoflow-power-station-to-buy, 3000w-power-station-most-watt-hours-per-pound, 3000w-power-stations-that-add-extra-batteries.
    - F3000: best-3000wh-power-station.
  - electric-cooler-with-wheels-battery-runtime and electric-coolers-for-camping-battery-included (EverFrost spare).
  - best-nas-for-nextcloud-self-hosted-cloud, plus the DS925+ "sold out" text on 12 more NAS pages.
  - hall-effect-keyboard-with-screen. The short answer now names the KB7 as the biggest screen. The Corsair stays the pick.
  - does-8k-polling-rate-keyboard-have-lower-latency and best-dash-cam-under-300.
  - Zowietek $182.68 → $179.10 on 3 recorder pages.
  - LiTime's $846 attribution on 4 golf-cart and 48V pages.
- **Records (`src/products.py`, by hand: deals, prose, Amazon other-seller fields)**
  - Zowietek recorder and ZowieBox:
    - Deal set to 179.10, ending 12-25. The old 182.68 included the cart's pre-added $3.58 Seel line.
    - The recorder's ship note now gives the cart's 3–5 days and the policy's 14 days.
  - LiTime 48V: deal, summary, fit and caveats.
  - DS925+: `amz_others_from` 886 (12-21), with its ship note and caveat.
  - New track-only record `turtle-beach-command-series-kb7`.
- **`src/coupons.json`**
  - DEALECTRIC8: value 10 and new terms. The 48V test row gets the no-code total, $846.
  - YK8SNYCD: 12-21 tests on all three products, with the no-code totals.
- **`src/seasonal.json`**: UGREEN Christmas phases run Dec 8–22.
- **`src/build.py`**: new `auto_cart_test()`. When the store's automatic discount stacks with a code, the code block now gives the no-code checkout total and the net saving: LiTime "$36 below $846", Zowietek $169.15. This changes wording on every product page with such a cart.

## Not fixed / open
- best-3000w-power-station:
  - **DELTA 3 Max Plus row:** it tracks the "+ 800W Alternator Charger" record but shows the station alone. Its cells are corrected, but it needs a station-alone record.
  - **Pick (not a listed finding):** the header pick was the sold-out ALLPOWERS R3500 at a checkout price. After the Dabbsson price fix, the build moves the pick to the Dabbsson 3000L on Amazon at $1,069, matching the short answer. This was not swapped by hand. Confirm after the build.
- **best-nas-for-nextcloud-self-hosted-cloud:** its pick, the UGREEN DXP4800 Plus, is sold out at ai.ugreen.com, its only linked seller (auditor). I didn't swap it.
- **KB7 on 6 other keyboard pages** (low-profile pages): it sits in rows without `track`. I didn't add the new record to their lists.
- **Not re-read:** the UGREEN "Up to 45% Off" phase and the Vanguard 96 (no Pro) at $119.99 (12-01).
