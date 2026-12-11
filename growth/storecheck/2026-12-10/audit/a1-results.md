# Audit a1 — live pages read 2026-12-11, 10:05–10:27 UTC

Auditor notes that apply to every page:

- dealectric.com pages and offers.json were read with curl only. Every `/go/` link was asked for its redirect alone as `dealectric-linkcheck-bot`; no Location was opened. Amazon listings were opened without the tag.
- This Mac is on a Japan IP (Cloudflare trace `loc=JP`). Amazon in the agent's Chrome has a US delivery ZIP set, so Amazon prices, stock and delivery dates are the US view. Shopify stores were checked for `Shopify.country` / currency: all reads below are USD. Two UGREEN hosts (ai.ugreen.com, nas.ugreen.com) redirect a Japan visitor to store.ugreen.jp (404), so those two products were read from the same host's product JSON and same-origin product HTML (country US, USD) instead of the rendered page. growattportable.com showed country JP but USD prices.
- curl was refused (429/403) by teacusa.com, ugreen, tesmart, terra-master and lenovo; those were read in background tabs of the agent's Chrome, one at a time, all closed.
- Identical statements repeated in several places on a page are one row, with every place listed.
- Scratch files: `a1-work/`.

---

## 1. best-cassette-deck

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | TEAC W-1200 $599.99 on teacusa.com (checked 2026-12-10) | header Pick | $599.99, teacusa.com (10:07) | correct |
| 2 | /go/teac-w-1200-dual-cassette-deck | header, table, prose | 302 → tkqlhce → teacusa.com/products/w-1200-dual-cassette-deck = offers.json merchant_url; page is "TEAC W-1200 Dual Cassette Deck - Black" | correct |
| 3 | "Checked Dec 11: ships Jan 4." | alternative line (header + table row) | "Backorder … Expected Ship Date 1-4-2027" | correct |
| 4 | Same W-1200 on Amazon $599.99 (checked 2026-12-10) | alternative line | $599.99, In Stock, ships from Amazon, sold by GRAMOPHONE (10:07) | correct |
| 5 | "delivers Dec 8" | alternative line (header + table row) | "FREE delivery Wednesday, December 16"; Prime "Tomorrow, December 12" | **wrong** |
| 6 | Price said twice in one line: "$599.99, delivers Dec 8, $599.99 on Amazon" | alternative line (header + table row) | — | **internally inconsistent** |
| 7 | Amazon link B07G9NBW1L | alternative line | lands on B07G9NBW1L "TEAC W-1200B Dual Cassette Deck…", Black | correct |
| 8 | W-1200 $599.99, from TEAC USA ships Jan 4, 2027 (read 2026-12-11) | short answer | as rows 1, 3 | correct |
| 9 | Amazon "was $599.99 with delivery Dec 8 when checked 2026-12-07" | short answer + prose under the use table | $599.99; delivery Dec 16 (Prime Dec 12) | **wrong** (dated 12-07; delivery date has passed) |
| 10 | "$599.99 (pre-order, ships Jan 4, 2027) on teacusa.com, 2026-12-10" | table row | $599.99, Backorder, ship date 1-4-2027 (store's word is "Backorder", not pre-order) | correct |
| 11 | Tascam 202MKVII $549, in stock at Sweetwater (2026-11-21) | table row + prose | $549.00, "In Stock!" (10:20) | correct |
| 12 | Sweetwater link (name + buy cell) | table row | lands on TASCAM 202MKVII Dual Cassette Deck with USB | correct |
| 13 | naks.com CR-7A link | table row | 200, "Nakamichi CR-7A" | correct |
| 14 | naks.com Dragon link | table row | 200, "Nakamichi Dragon Auto Reverse Cassette Deck" | correct |
| 15 | Wikipedia Revox B215 link | table row | 200, "Revox B215" | correct |
| 16 | audio-database TC-KA7ES link | table row | 200, "SONY TC-KA7ES" | correct |
| 17 | AD-850-SE from TEAC USA ships Mar 16, 2027 (read 2026-12-07) | use table + prose | "Backorder … Expected Ship Date 3-16-2027" (10:07) | correct |
| 18 | "the same AD-850-SE is in stock on Amazon at $599.99 (checked 2026-12-07)" | use table + prose | B0BT5574V8 $599.99, "Only 1 left in stock", ships from Amazon, sold by Zentra, LLC (10:08). Listing is titled "TEAC AD-850 Cassette Deck CD Player" (no "-SE") | correct (model suffix not shown on the listing) |
| 19 | W-1200 $599.99 at TEAC USA, order placed now ships Jan 4, 2027 (read 2026-12-11) | prose | as rows 1, 3 | correct |
| 20 | AD-850-SE costs the same as the W-1200; $599.99 at TEAC USA | prose | both $599.99 | correct |
| 21 | /go/teac-ad-850-se-cassette-deck-cd-player | prose | 302 → teacusa.com/products/ad-850-cassette-deck-cd-player = merchant_url; "TEAC AD-850-SE Cassette Deck CD Player - Black" | correct |
| 22 | SkyFi restored CR-7A listings sold out, "usually a 3 month lead-time" (2026-11-08) | Not recommended + sources | both listings Sold out; text "usually have a 3 month lead-time" (10:21) | correct |
| 23 | Sources: W-1200 $599.99, ships Jan 4, 2027, black and silver; teac-usa.com link | sources | teac-usa.com redirects to teacusa.com; Black and Silver both $599.99 | correct |
| 24 | Sources: AD-850-SE $599.99, ships Mar 16, 2027; link | sources | as row 17 | correct |
| 25 | /teac-w-1200-dual-cassette-deck internal link | table row | 200 | correct |

### Findings

**1a. wrong — stale Amazon delivery date in the alternative line.**
Quote: `Same W-1200 deck on Amazon, $599.99, delivers Dec 8, $599.99 on Amazon (checked 2026-12-10)`
Where: header alternative line and the same line under the W-1200 table row.
Store now: https://www.amazon.com/dp/B07G9NBW1L — "TEAC W-1200B Dual Cassette Deck…", $599.99, In Stock, "FREE delivery Wednesday, December 16" (Prime: "Tomorrow, December 12"), ships from Amazon, sold by GRAMOPHONE. Read 10:07 UTC. Dec 8 is three days in the past and sits next to "checked 2026-12-10".
Fix: `Same W-1200 deck on Amazon, in stock, $599.99 on Amazon (checked 2026-12-11)` (drop the delivery date, or regenerate it with each read).

**1b. internally inconsistent — the price is said twice in that line.**
Quote: `$599.99, delivers Dec 8, $599.99 on Amazon`
Where: same line, header and table row.
Fix: say the price once (see 1a).

**1c. wrong — dated Amazon delivery claim no longer holds.**
Quote: `the same deck on Amazon was $599.99 with delivery Dec 8 when checked 2026-12-07` (short answer) and `which was $599.99 with delivery Dec 8 when checked 2026-12-07` (prose under the use table).
Store now: as 1a; price still $599.99, delivery Dec 16 (Prime Dec 12). Read 10:07 UTC.
Fix: `while the same deck on Amazon was $599.99 and in stock when checked 2026-12-11`.

Notes (not counted): TEAC's store calls the state "Backorder", the page says "pre-order"; the date matches.

---

## 2. power-station-to-run-a-refrigerator-for-24-hours

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | F3600 Pro $1,179 on us.fossibot.com (checked 2026-12-10) | header Pick | Unit Only $1,179.00 (was $2,599.00), USD, country US (10:13) | correct |
| 2 | /go/fossibot-f3600-pro | header, table | 302 → usfossibot.sjv.io … u=us.fossibot.com/products/fossibot-f3600-pro = merchant_url | correct |
| 3 | US store: $1,179 pre-order, restock expected December 18, 2026, orders ship in the order received | short answer, use table | "Pre-order · Restock expected on December 18, 2026 · Orders ship in the order received" | correct |
| 4 | Global store: US version "Coming soon" at $1,199, notify-me only | short answer + sources | www.fossibot.com: US Version $1,199, unavailable, "COMING SOON / NOTIFY ME WHEN AVAILABLE" (10:13) | correct |
| 5 | Status cell quote incl. "Free Shipping, Fast(3-5 Business Days), delivery from USA" | table row | exact text on page | correct |
| 6 | "$1,179 (pre-order, ships Dec 18, 2026) on us.fossibot.com, 2026-12-10" | table row | $1,179; store says restock expected Dec 18 (not a ship date as such) | correct |
| 7 | Sources: $1,179, list $2,599 | sources | $1,179.00 / $2,599.00 | correct |
| 8 | HomePower 3600 Plus: station alone sold out at Jackery; only solar bundles can be ordered | table row, use table, cost paragraph | station $1,899 "Sold Out"; two bundles orderable (10:13) | correct |
| 9 | Bundles "shipping by Jan. 15 (with SolarSaga 500 X) or Jan. 17 (with 200 W panels) (Jackery, read 2026-12-06)" | table row | "Bundles with 500X: Pre-order · Ships by Jan. 17"; "Bundles with 200W: Pre-order · Ships by Jan. 21" | **wrong** |
| 10 | On Amazon the station alone is shipped and sold by Jackery Inc | table row, use table, sources | "Shipper / Seller Jackery Inc" (10:08) | correct |
| 11 | Amazon "delivery January 19–21" | table row, use table, sources (read 2026-12-03) | "FREE delivery January 14 - 19" | **wrong** |
| 12 | $1,899 on Amazon (checked 2026-12-10 / 2026-12-07) | table row, cost paragraph, use table, sources | $1,899.00 | correct |
| 13 | Amazon link B0FM8653F1 | table row, sources | lands on B0FM8653F1 "Jackery HomePower 3600 Plus Power Station, 3584Wh", style HomePower 3600 Plus | correct |
| 14 | jackery.com HomePower 3600 Plus link | table row, sources | lands on the product | correct |
| 15 | Sources: "solar bundles on pre-order, shipping by Jan. 15 or Feb. 22; … read 2026-12-03" | sources | Jan. 17 (500 X) and Jan. 21 (200 W); also disagrees with the table's own "Jan. 17" | **wrong** |
| 16 | HomePower 3000: sold out at Jackery, notice for when pre-orders open, $1,499 last listed | table row, cost paragraph, use table, sources | $1,499.00, all three options "Sold Out", "Notify Me When Available for Pre-order" (10:13) | correct |
| 17 | HomePower 3000 in stock on Amazon (read 2026-12-07) | table row, cost paragraph, use table, sources | B0FFSLG3WZ $1,397.00 (list $1,499.00), "Only 2 left in stock", shipper/seller Amazon.com (10:08) | correct |
| 18 | HomePower 3000 links (jackery.com ×2, amazon.com/dp/B0FFSLG3WZ) | table row, sources | all land on the HomePower 3000 | correct |
| 19 | SOLIX F3000: station alone sold out at Anker, restock notice only | table row | both options "Sold Out", "Get Restock Updates / Notify Me" (10:14) | correct |
| 20 | "Anker says F3000 orders ship within 6–10 weeks" (2026-12-03) | table row, cost paragraph, sources | no ship window anywhere on the page: "Due to overwhelming demand, Anker SOLIX F3000 is temporarily out of stock. Our team is ramping up production to restock as quickly as possible. Click Notify Me…" | **wrong** (dated 12-03; no longer shown) |
| 21 | F3000 $1,899.99 (sold out; last listed price) | table row, cost paragraph, sources | page shows no price while sold out; its structured data still carries 1899.99 | correct |
| 22 | /go/anker-solix-f3000 | table row | 302 → linksynergy … murl=ankersolix.com/products/f3000 = merchant_url | correct |
| 23 | C2000 Gen 2: orders placed on or after Dec 1 ship within 8–15 weeks; by Mar 26, 2027 counting from 2026-12-11 | table row, use table, sources | "all C2000 Gen 2 orders placed on or after December 1st will ship within 8–15 weeks" (10:15); 12-11 + 105 days = Mar 26, 2027 | correct |
| 24 | C2000 Gen 2 $999.99 | table row, use table, sources | $999.99 (was $1,199.99) | correct |
| 25 | /go/anker-solix-c2000-gen-2 | table row, use table | 302 → murl=ankersolix.com/products/c2000-gen2 = merchant_url | correct |
| 26 | BP2000 expansion battery sold out (2026-12-03) | use table, sources | $899.99, "Sold Out", Notify Me (10:15) | correct |
| 27 | Elite 200 V2 expected to ship in early January for orders on or after Nov. 17 | table row, use table, Not recommended, sources | exact notice on the page (10:16) | correct |
| 28 | Elite 200 V2 $949 | table row, use table, Not recommended, sources | US$949.00 | correct |
| 29 | "$901.55 through this link … discount applied by the link; tested 2026-12-11" | table row, Not recommended | checkout: "DEALECTRIC (-$47.45)", subtotal $901.55 (10:16) | correct |
| 30 | /go/bluetti-elite-200-v2 | table row, Not recommended | 302 → awin … ued=bluettipower.com/cart/46252054544603:1?discount=DEALECTRIC. Not the merchant_url (product page) but a cart link for the Elite 200 V2's only variant with the code, as the page says | correct |
| 31 | Alternative: Growatt INFINITY 2000 PRO, ships now, $799 | table row | $799.00, Add to cart, no pre-order notice (10:17) | correct |
| 32 | /go/growatt-infinity-2000-pro | table row | 302 → awin … ued=growattportable.com product = merchant_url; that host now forwards to us.growattstore.com, same product | correct |
| 33 | FridgePower expected to ship in late February 2027 for orders on or after Nov. 30 | table row, sources | "expected to ship in late February for orders placed on or after Nov. 30 (PST)" (10:16) | correct |
| 34 | FridgePower $949 | table row, Not recommended, sources | "FridgePower" option US$949.00 (the page opens on "FridgePower+Display 1" at US$999.00) | correct |
| 35 | FridgePower "$901.55 through this link", "code DEALECTRIC at checkout; tested 2026-12-11" | table row | checkout: "DEALECTRIC (-$47.45)", $901.55 (10:16) | correct |
| 36 | /go/bluetti-fridgepower | table row | 302 → ued=bluettipower.com/products/fridgepower-battery-backup = merchant_url | correct |
| 37 | Cost per fridge hour: $33, $60, $57, $78 | prose | 1,179÷36.1=32.7; 1,899÷31.6=60.1; 1,499÷26.4=56.8; 1,899.99÷24.3=78.2 | correct |
| 38 | F3600 Pro "is the cheapest unit here that stays above 24 h on that fridge" | use table | others above 24 h: $1,899, $1,499 (Amazon $1,397), $1,899.99 | correct |
| 39 | Internal product links (5) | table rows | all 200 | correct |

### Findings

**2a. wrong — Jackery bundle ship dates have moved.**
Quote: `as pre-orders shipping by Jan. 15 (with SolarSaga 500 X) or Jan. 17 (with 200 W panels) (Jackery, read 2026-12-06)`
Where: table row, Jackery HomePower 3600 Plus, store status cell.
Store now: https://www.jackery.com/products/jackery-homepower-3600-plus — "Bundles with 500X: Pre-order · Ships by Jan. 17" and "Bundles with 200W: Pre-order · Ships by Jan. 21". Station alone $1,899 Sold Out. Read 10:13 UTC.
Fix: `as pre-orders shipping by Jan. 17 (with SolarSaga 500 X) or Jan. 21 (with 200 W panels) (Jackery, read 2026-12-11)`.

**2b. wrong — Amazon delivery window for the HomePower 3600 Plus.**
Quote: `shipped and sold by Jackery Inc, delivery January 19–21` (table row); `shipped and sold by Jackery Inc, with delivery January 19–21` (use table); `shipped and sold by Jackery Inc, delivery January 19–21 (read 2026-12-03)` (sources).
Store now: https://www.amazon.com/dp/B0FM8653F1 — $1,899.00, "FREE delivery January 14 - 19", Shipper / Seller Jackery Inc. Read 10:08 UTC.
Fix: `delivery January 14–19 (read 2026-12-11)` in all three places.

**2c. wrong — the F3000 ship window is no longer on Anker's page.**
Quote: `Anker says F3000 orders ship within 6–10 weeks` — in the table status cell `(Anker, 2026-12-03)`, the cost paragraph `(sold out there; Anker says F3000 orders ship within 6–10 weeks, read 2026-12-03)` and the sources line.
Store now: https://www.ankersolix.com/products/f3000 — station and the +400W panel option both "Sold Out"; notice reads "Due to overwhelming demand, Anker SOLIX F3000 is temporarily out of stock. Our team is ramping up production to restock as quickly as possible. Click Notify Me to be the first to know when it's back." No ship window; the word "weeks" appears nowhere in a ship notice. Read 10:14 UTC.
Fix: `Station alone sold out at Anker, restock notice only; Anker gives no ship or restock date (read 2026-12-11)`.

**2d. wrong — sources line carries older, different bundle dates.**
Quote: `solar bundles on pre-order, shipping by Jan. 15 or Feb. 22; 3,584 Wh; read 2026-12-03`
Where: sources. It also disagrees with the table row on the same page (Jan. 15 / Jan. 17).
Store now: as 2a (Jan. 17 and Jan. 21). Read 10:13 UTC.
Fix: `solar bundles on pre-order, shipping by Jan. 17 (500 X) or Jan. 21 (200 W); 3,584 Wh; read 2026-12-11`.

Notes (not counted): the HomePower 3000 row prices it at Jackery's sold-out $1,499 and links only Jackery, while Amazon sells it in stock at $1,397.00 (sold by Amazon.com); at that price its cost per fridge hour would be 1,397 ÷ 26.4 = $53. FOSSiBOT's price cell compresses "restock expected December 18" to "ships Dec 18".

---

## 3. best-alternative-to-synology-4-bay-nas-home

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | DXP4800 Plus $619.99 on ai.ugreen.com (checked 2026-12-10) | header Pick | variant 45573994512578 "DXP4800 Plus" $619.99 (was $729.99), available, USD/US (10:18) | correct |
| 2 | /go/ugreen-nasync-dxp4800-plus | header, table, use table | 302 → tkqlhce … url=ai.ugreen.com/products/ugreen-nasync-dxp4800-plus-nas-storage?variant=45573994512578 = merchant_url | correct |
| 3 | "$619.99 on ai.ugreen.com, 2026-12-10" | table row | $619.99 | correct |
| 4 | QNAP TS-464-8G "unavailable on Amazon (read 2026-12-10)"; "Checked Dec 11: sold out." | table row + its alternative line | B0BQ5TWCL8: no featured offer, 18 new offers from $642.99 + $20 delivery (Platinum Micro, Inc.) (10:11) | **wrong** |
| 5 | Amazon link B0BQ5TWCL8 | table row | lands on B0BQ5TWCL8 "QNAP TS-464-8G-US 4 Bay Desktop NAS" | correct |
| 6 | Second Amazon listing, sold by Amazon.com, $639 (checked 2026-12-10) | alternative line | B0GN3ZW73Q $639.00, In Stock, shipper/seller Amazon.com (10:08) | correct |
| 7 | Amazon link B0GN3ZW73Q | alternative line | lands on B0GN3ZW73Q "QNAP TS-464-8G-US 4 Bay Desktop NAS" | correct |
| 8 | TerraMaster F4-425 Plus $539.99 on Amazon (checked 2026-12-10) | table row, price paragraph | B0GW883KMF $539.99 (list $599.99), In Stock, sold by TERRAMASTER (10:09) | correct |
| 9 | Row names CPU "Intel N150 … on NASCompares' review unit"; its Buy link and price are the N95 listing | table row | lands on "TERRAMASTER F4-425 Plus NAS 4-Bay, Intel N95 4-Core CPU, 8GB RAM" | **internally inconsistent** |
| 10 | terra-master.com F4-425 Plus name link | table row | lands on F4-425 Plus (N150 $649.99, N95 $599.99, both out of stock) | correct |
| 11 | Synology DS925+ "unavailable on Amazon (read 2026-12-10)"; "Checked Dec 11: sold out." | table row + its alternative line | B0F43SZHWV: no featured offer, 3 new offers: $899.99 Holiday Electronics Deal (free delivery Dec 21), $896.43 Amazon Germany (delivery May 4 – June 23, 2027), $1,288.00 trippodoshop (10:11) | **wrong** |
| 12 | Amazon link B0F43SZHWV | table row | lands on B0F43SZHWV "SYNOLOGY DS925+ 4-Bay DiskStation…" | correct |
| 13 | Asustor AS5404T $582.99 on Amazon, ships now | alternative line | B0C5M8RMMM $582.99, In Stock, ships from Amazon, sold by A+NAS (10:11) | correct |
| 14 | Amazon link B0C5M8RMMM | alternative line | lands on B0C5M8RMMM "Asustor AS5404T 4 Bay NAS…" | correct |
| 15 | UGREEN $619.99 (read 2026-12-08) is $19.01 less than the TS-464-8G at $639.00 on its second listing, sold by Amazon.com | price paragraph, Not recommended | $619.99; $639.00; 639.00 − 619.99 = 19.01 | correct |
| 16 | "first Amazon listing has only third-party sellers, from $642.99 (read 2026-12-03)" | price paragraph | from $642.99 (+ $20 delivery) | correct |
| 17 | TerraMaster N95 $539.99 is $80.00 under the UGREEN; TerraMaster's own store had the N95 at $599.99 (2026-12-03) | price paragraph | 619.99 − 539.99 = 80.00; store N95 $599.99, out of stock (10:21) | correct |
| 18 | TS-464-8G in stock on second listing; DS925+ not sold by Amazon.com, other US sellers from $899.99 (2026-12-03) | use table | as rows 6, 11 | correct |
| 19 | "$619.99 on the UGREEN US store (read 2026-12-08)" | use table | $619.99 | correct |
| 20 | QNAP's own store had it in stock at $639.00 on 2026-12-03 | Not recommended + sources | store.qnap.com: $639.00, "In stock" (10:21) | correct |
| 21 | Sources: DXP4800 Plus $619.99; nas.ugreen.com link | sources | nas.ugreen.com forwards to ai.ugreen.com, same product, $619.99 | correct |
| 22 | Sources: store.qnap.com link | sources | lands on TS-464-8G-US | correct |
| 23 | Internal product links (3) | table rows | all 200 | correct |
| 24 | "Faster than 2.5GbE for the least money: TerraMaster F4-425 Plus" | use table | no cheaper 5/10GbE NAS on the page or in offers.json | correct |
| 25 | "Any of the four" | use table | table has four models | correct |

### Findings

**3a. wrong — QNAP TS-464-8G is not unavailable or sold out on its first Amazon listing.**
Quote: `unavailable on Amazon (read 2026-12-10)` in the QNAP TS-464-8G row, and under it `Checked Dec 11: sold out. Close match that ships now: QNAP TS-464-8G-US 4 Bay Desktop NAS`.
Store now: https://www.amazon.com/dp/B0BQ5TWCL8 — "QNAP TS-464-8G-US 4 Bay Desktop NAS", no featured offer ("See All Buying Options"), 18 new offers: $642.99 + $20 delivery Dec 17–21 (Platinum Micro, Inc.), $656.24 + $25.75 (Adorama), $690.49 free delivery (Newegg Business) and more. Read 10:11 UTC. The page's own price paragraph says the same listing "has only third-party sellers, from $642.99", so the row also contradicts the prose.
Fix: `not sold by Amazon itself on this listing; new from $642.99 plus $20 delivery (Platinum Micro, read 2026-12-11)` and `Checked Dec 11: third-party sellers only. Same TS-464-8G sold by Amazon.com on a second listing, $639 …`.

**3b. wrong — Synology DS925+ is not unavailable or sold out on Amazon.**
Quote: `unavailable on Amazon (read 2026-12-10)` in the Synology DS925+ row, and under it `Checked Dec 11: sold out. Close match that ships now: Asustor Nimbustor 4 Gen2 AS5404T 4-Bay NAS`.
Store now: https://www.amazon.com/dp/B0F43SZHWV — "SYNOLOGY DS925+ 4-Bay DiskStation (up to 9-Bay), AMD Ryzen V1500B, 4GB RAM", no featured offer, 3 new offers: $899.99 from Holiday Electronics Deal (free delivery Dec 21, fastest Dec 14), $896.43 from Amazon Germany (delivery May 4 – June 23, 2027), $1,288.00 + $82.88 from trippodoshop. Read 10:11 UTC. The use table on the same page says "other US sellers from $899.99".
Fix: `not sold by Amazon itself; new from $899.99 (Holiday Electronics Deal, read 2026-12-11)` and `Checked Dec 11: third-party sellers only, from $899.99. Close match sold with Amazon shipping: Asustor …`.

**3c. internally inconsistent — the TerraMaster row describes an N150 unit but prices and links the N95 one.**
Quote: `Intel N150, Twin Lake, on NASCompares' review unit` with `$539.99 on Amazon (checked 2026-12-10)` in the same row.
Store now: https://www.amazon.com/dp/B0GW883KMF — "TERRAMASTER F4-425 Plus NAS 4-Bay, Intel N95 4-Core CPU, 8GB RAM (Diskless)", $539.99. TerraMaster's own store lists N150 at $649.99 and N95 at $599.99. Read 10:09 and 10:21 UTC. Only the price paragraph says "(N95 version)".
Fix: price cell `$539.99 on Amazon for the N95 / 8 GB version (checked 2026-12-11)`, and CPU cell `Intel N95 at this price; NASCompares tested the N150 version`.

Notes (not counted): from this Mac's Japan IP ai.ugreen.com and nas.ugreen.com forward to store.ugreen.jp, which 404s; the US product JSON and HTML on ai.ugreen.com were read instead. A US shopper is not expected to see that redirect.

---

## 4. tribit-stormbox-micro-3

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | $59.99 on Amazon (checked 2026-12-10) | price line | $59.99 (list $64.99), Black (10:11) | correct |
| 2 | Amazon link B0GF6PPS4S | Buy line + button | lands on B0GF6PPS4S "Tribit StormBox Micro 3 Portable Bluetooth Speaker, 13W, IP68 Waterproof" | correct |
| 3 | "Sold on Amazon.com" | header | In Stock, ships from Amazon, sold by Thousandshores Inc, free delivery Dec 16 | correct |
| 4 | "Discount code: none"; link to /tribit-discount-codes | code line | page exists (200) and covers Tribit | correct |
| 5 | "appears in these tables" (two page links) | Compared side by side | both pages 200 and name the StormBox Micro 3 | correct |
| 6 | "the only compact speaker here with both a strap you can wrap around a headrest and a microphone for calls" | summary | no counterexample in offers.json (Soundcore Boom Go 3i has the strap but no mic; JBL Clip 5 no mic; Marshall Emberton III has a mic, strap only with the Brown colour) | correct |
| 7 | offers.json id "tribit-stormbox-micro-3" | machine-readable line | present, price 59.99 | correct |

No findings.

---

## 5. kvm-switch-for-a-mac-and-pc-4k-144hz

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | UGREEN USB-C Switch $42.99 on us.ugreen.com (checked 2026-12-10) | header Pick | $42.99 (was $69.99), USD/US (10:18) | correct |
| 2 | /go/ugreen-usb-c-switch-2-computers-4-port-10gbps | header, table, prose | 302 → tkqlhce … url=us.ugreen.com/products/ugreen-usbc-switch-2-port = merchant_url; "UGREEN USBC Switch - 2-Port, 4 x USB 3.2, 10Gbps Data" | correct |
| 3 | "Checked Dec 11: sold out." | alternative line (header + table row) | available: false, "Sold out" | correct |
| 4 | RSHTECH USB 3.2/USB C Switch "$29.99 on Amazon (checked 2026-12-10)" | alternative line (header + table row) | "Prime Member Price $29.99 … This price is exclusively for Amazon Prime members"; "Regular Price $37.99" (10:12) | **wrong** |
| 5 | Amazon link B0DYTFBGLQ | alternative line | lands on B0DYTFBGLQ "RSHTECH USB 3.2/USB C Switch 10Gbps 2 Computers Share 4 Devices, RSH-A201C" | correct |
| 6 | RSHTECH "ships now" | alternative line | In Stock, ships from Amazon, sold by Vante Tech, free delivery Dec 16 | correct |
| 7 | UGREEN switch "sold out on 2026-11-27" | short answer, use table, prose | still sold out | correct |
| 8 | "$42.99 (sold out; last listed price) on us.ugreen.com, 2026-12-10" | table row | $42.99, sold out | correct |
| 9 | TESmart HKS201-M24 $269.00 (maker, 2026-11-21) | table row, cost line, sources | US Plug $269.00, available (10:18) | correct |
| 10 | tesmart.com/products/hks201-m24 link | table row | lands on the HDMI 2.1 2x1 KVM for 2 PCs, handle hks201-m24 | correct |
| 11 | TESmart DKS202-M24 "$329.90 (sold out; last listed price) on tesmart.com" | table row, sources | US Plug $329.90, sold out (CA/UK/AU plugs available) (10:19) | correct |
| 12 | /go/tesmart-dks202-m24 | table row | 302 → awin … ued=tesmart.com/products/dks202-m24 = merchant_url | correct |
| 13 | AV Access iDock B10 $279.99 on avaccess.com | table row, use table, sources | $279.99 US$, InStock, Add to cart (10:19) | correct |
| 14 | /go/av-access-idock-b10-kvm-dock-1-laptop-plus-1-desktop | table row, use table | 302 → awin … ued=avaccess.com/products/idock-b10/ = merchant_url | correct |
| 15 | HKS202-M24 "$359.00 (maker, last listed price; relisted as HKS202-M24-V2, sold out on 2026-12-11)" | table row, Not recommended | hks202-m24-v2: US Plug $359.00, sold out (10:18) | correct |
| 16 | tesmart.com/products/hks202-m24-v2 link | table row | lands on "HDMI 2.1 Dual 4K144Hz KVM … 2 PCs & 2 Monitors" | correct |
| 17 | 269.00 − 42.99 = 226.01 | cost line | 226.01 | correct |
| 18 | iDock B10 "in stock on avaccess.com when read on 2026-12-07" | use table | InStock | correct |
| 19 | UGREEN CM691 "$42.99, sold out on us.ugreen.com when read on 2026-12-06" | prose | $42.99, sold out | correct |
| 20 | HKS202-M24 "last listed at 359.00 (sold out on tesmart.com when read on 2026-12-11)" | Not recommended + sources | old handle hks202-m24: all four plugs sold out, $359.00 | correct |
| 21 | Sources store lines: UGREEN 42.99 sold out; HKS201 269.00; DKS202 329.90 sold out; B10 279.99; links | sources | as above; every link lands on its product | correct |
| 22 | Sources: Level1Techs KVM "from 350.00, sold out" | sources | "from $350.00"; 5 Gigabit option orderable (Add To Cart, InStock); only "10 Gigabit (USB 3.2 Gen 2) (Sold Out)" (10:25) | **wrong** |
| 23 | "(the 111% sum below)" | table row | "That is 111% of the link" is below the table | correct |
| 24 | Internal product links (3) | table rows | all 200 | correct |
| — | Pick is sold out at the only seller the page links for it | header Pick | us.ugreen.com sold out | **pick problem** |

### Findings

**5a. wrong — the RSHTECH price is a Prime-only price.**
Quote: `RSHTECH USB 3.2/USB C Switch 10Gbps, same 10 Gb/s 2-computer switch, wired remote; 2 USB-A + 2 USB-C ports, $29.99 on Amazon (checked 2026-12-10)`
Where: alternative line in the header and under the UGREEN table row.
Store now: https://www.amazon.com/dp/B0DYTFBGLQ — "RSHTECH USB 3.2/USB C Switch 10Gbps 2 Computers Share 4 Devices, RSH-A201C". Buy box: "Prime Member Price $29.99 … This price is exclusively for Amazon Prime members"; "Regular Price $37.99, FREE delivery Wednesday, December 16"; ships from Amazon, sold by Vante Tech; In Stock. Read 10:12 UTC.
Fix: `$37.99 on Amazon, $29.99 for Prime members (checked 2026-12-11)`.

**5b. wrong (low weight, sources only) — Level1Techs KVM is not sold out.**
Quote: `from 350.00, sold out`
Where: sources, the Level1Techs line (it describes the table row removed on 2026-11-21).
Store now: https://www.store.level1techs.com/products/p/14-kvm-switch-single-monitor-2computer-64pfg-7l6da — "from $350.00"; options "5 Gigabit (USB 3.2 Gen 1)" (orderable) and "10 Gigabit (USB 3.2 Gen 2) (Sold Out)"; structured data InStock, $350.00–$450.00. Read 10:25 UTC.
Fix: `from 350.00; the 10 Gb/s USB version sold out, the 5 Gb/s version in stock (read 2026-12-11)`.

**5c. pick problem — the header Pick cannot be bought at the seller the page links.**
Quote: `Pick: UGREEN USB-C Switch, 2 computers to 4 USB 3.2 devices (video goes straight to the monitor): $42.99 on us.ugreen.com (checked 2026-12-10)`
Where: header.
Store now: https://us.ugreen.com/products/ugreen-usbc-switch-2-port — $42.99, sold out. Read 10:18 UTC. The page says so itself and offers the RSHTECH switch (in stock on Amazon) as the alternative, but the Pick line, the table's first row and the short answer still lead with a product no linked seller can ship.
Fix: lead with the RSHTECH switch while the UGREEN is sold out, e.g. `Pick: RSHTECH USB 3.2/USB C Switch 10Gbps, $37.99 on Amazon ($29.99 for Prime members); the UGREEN USB-C Switch ($42.99) is sold out on us.ugreen.com`.

---

## 6. obd-gps-tracker-driving-vs-parked-updates

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | Pulse OBD $14.95 on spytec.com (checked 2026-12-10) | header Pick, table row, use table | Monthly Plan $14.95/mo; variant 41548603555891 $14.95, available (10:19) | correct |
| 2 | /go/spytec-pulse-obd | header, table, use table | 302 → awin … ued=spytec.com/products/obd-vehicle-gps-tracker?variant=41548603555891 = merchant_url | correct |
| 3 | $12.95/month annual plan, $155.40 billed once a year (read 2026-12-08) | short answer, cost paragraph, sources | "Annual Plan $12.95/mo … Renews every year", total $155.40 | correct |
| 4 | Pulse OBD first-year cost $155.40, hardware free | table row | "Free tracker included with every plan"; $155.40 | correct |
| 5 | Bouncie $89.99 device + $9.65/mo; first year $205.79 | table row, cost paragraph, sources | bouncie.com/pricing: Bouncie Device $89.99 USD; Monthly Subscription $9.65 USD (10:20); 89.99 + 115.80 = 205.79 | correct |
| 6 | bouncie.com/pricing link (name + "Bouncie's page") | table row | lands on Bouncie's pricing page | correct |
| 7 | Bouncie: no activation fee, no contract | cost paragraph, sources | "No Contracts. No Hidden Fees. No Activation Fees." | correct |
| 8 | Vyncs Basic 4G+ $99.99/yr + $45.99 activation; first year $145.98 | table row, cost paragraph, sources | "$99.99 … Plus One-time $45.99 activation fee" (10:20) | correct |
| 9 | Vyncs Pro 4G+ $119.99/yr + $45.99 activation; first year $165.98 | table row, cost paragraph, sources | "$119.99 … Plus One-time $45.99 activation fee" | correct |
| 10 | vyncs.com/pricing.aspx links | table rows | land on Vyncs's pricing page with both plans | correct |
| 11 | Pulse Hardwired $14.95 on spytec.com; first year $155.40 | table row, use table, sources | Monthly $14.95/mo, Annual $12.95/mo ($155.40), available (10:19) | correct |
| 12 | /go/spytec-pulse-hardwired | table row, use table | 302 → awin … ued=spytec.com/products/swift-wired?variant=42693749178419 = merchant_url; "Pulse Hardwired Vehicle GPS Tracker" | correct |
| 13 | Three-year costs $466.20 / $345.96 / $405.96 / $437.39 | cost paragraph | 3×155.40; 45.99+3×99.99; 45.99+3×119.99; 89.99+36×9.65 | correct |
| 14 | 10 × $14.95 = $149.50 against $155.40 | cost paragraph | $14.95 month to month; 149.50 | correct |
| 15 | Vyncs Basic lowest first-year and three-year cost on the page; Spytec cheapest of the every-few-seconds trackers in year one; Bouncie under Spytec over three years | cost paragraph | holds at the prices read | correct |
| 16 | Vyncs upgrades $30 + $20; $195.98; Pro is $30.00 less | Not recommended + sources | "20 seconds GPS sampling $30", "Live map auto refresh $20" on Basic | correct |
| 17 | Sources: Spytec $12.95 annual / $14.95 month to month, both trackers | sources | as rows 3, 11 | correct |
| 18 | Internal product links (2) | table rows | both 200 | correct |

No findings.

Notes (not counted): the sources line says Bouncie's dollar amounts "did not render on the page (read 2026-11-11)"; today the page shows $89.99 and $9.65, matching the RottenWiFi figures the page uses, so the maker can now be cited directly.

---

## 7. best-11-inch-android-tablet

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | Galaxy Tab S11 128 GB Wi-Fi $699.99 on Amazon (checked 2026-12-10) | header Pick, table row | $699.99 (list $999.99), In Stock, shipper/seller Amazon.com (10:12) | correct |
| 2 | Amazon link B0FGKTLFGD | header, table, prose | lands on B0FGKTLFGD "Samsung Galaxy Tab S11 128GB WiFi Android Tablet … Silver" | correct |
| 3 | Lenovo Yoga Tab (2025) sold out on 2026-12-08, last listed $499.99 | short answer, table row, use table, prose | "Notify Me"; $499.99 (was $659.99); "Lenovo Yoga Tab is no longer available." (10:23) | correct |
| 4 | lenovo.com ZAG60266US link (name + "Lenovo's page") | table row | lands on Yoga Tab, part ZAG60266US | correct |
| 5 | Galaxy Tab S10 FE 128 GB Wi-Fi $349.99 on Amazon (checked 2026-12-10) | table row | $349.99 (list $549.99), shipper/seller Amazon.com, "FREE delivery January 3 - 16" (10:12) | correct |
| 6 | Amazon link B0DVZWKCDV | table row, prose | lands on B0DVZWKCDV "Samsung Galaxy Tab S10 FE 128GB WiFi … Gray" | correct |
| 7 | Galaxy Tab A11+ 128 GB Wi-Fi $199.99 on Amazon (checked 2026-12-10) | table row | $199.99 (list $299.99), In Stock, shipper/seller Amazon.com (10:12) | correct |
| 8 | Amazon link B0FVXMHHRP | table row | lands on B0FVXMHHRP "Samsung Galaxy Tab A11+ 6GB RAM, 128GB Storage … Gray" | correct |
| 9 | samsung.com Tab A11+ name link | table row | lands on "Galaxy Tab A11+, Samsung US" | correct |
| 10 | Samsung US: Tab S11 128 GB at $999.99 (2026-11-11) | prose (two comparisons) + sources | $699.99, "was $999.99 Save $300.00" (10:22) | **wrong** (dated 11-11) |
| 11 | Samsung US: Tab S10 FE at $549.99 (2026-11-11); "from $549.99" | prose + sources | 128 GB $349.99, "was: $549.99"; "From $349.99" (10:23, 10:27) | **wrong** (dated 11-11) |
| 12 | Tab A11+ "$299.99 at Samsung"; Samsung US $299.99 (2026-11-11) | use table (undated) + prose + sources | 128 GB Wi-Fi $199.99, "$299.99 Save $100.00" (10:22) | **wrong** |
| 13 | Internal product links (2) | table rows | both 200 | correct |

### Findings

**7a. wrong — Samsung's own price for the Tab S11 is now $699.99, not $999.99.**
Quote: `the Tab S11 128 GB at $999.99 on 2026-11-11, a gap of $999.99 − $549.99 = $450` (prose); `At Samsung US prices that day, $999.99 − $299.99 = $700 less` (prose); `Tab S11 128 GB Wi-Fi at $999.99 on Samsung US, 2026-11-11` (sources).
Store now: https://www.samsung.com/us/tablets/galaxy-tab-s11/buy/galaxy-tab-s11-128gb-gray-wi-fi-sku-sm-x730nzaaxar/ — 128 GB | 11" | Gray | Wi-Fi, $699.99, "was $999.99 Save $300.00". Read 10:22 UTC. Samsung now matches Amazon's $699.99, so the page's dollar gaps are $350 (vs S10 FE) and $500 (vs A11+).
Fix: `Samsung's US store listed the S10 FE at $349.99 and the Tab S11 128 GB at $699.99 on 2026-12-11, a gap of $699.99 − $349.99 = $350`; `$699.99 − $199.99 = $500 less`; sources `Tab S11 128 GB Wi-Fi at $699.99 (was $999.99) on Samsung US, 2026-12-11`.

**7b. wrong — Samsung's own price for the Tab S10 FE is now $349.99.**
Quote: `Samsung's US store listed the S10 FE at $549.99` (prose); `microSD up to 2 TB, from $549.99 (Samsung US)` (sources).
Store now: https://www.samsung.com/us/tablets/galaxy-tab-s10-fe/ — "From $349.99 before trade-in"; buy page 128 GB "was: $549.99 / $349.99". Read 10:23 and 10:27 UTC.
Fix: as in 7a; sources `from $349.99 (was $549.99) (Samsung US, 2026-12-11)`.

**7c. wrong — the Tab A11+ is $199.99 at Samsung, not $299.99.**
Quote: `14 h 54 min browsing; $299.99 at Samsung` (use table, undated); `Tab A11+ 128 GB Wi-Fi at $299.99 on Samsung US, 2026-11-11` (sources); also the `$999.99 − $299.99 = $700 less` line in 7a.
Store now: https://www.samsung.com/us/tablets/galaxy-tab-a11-plus/buy/galaxy-tab-a11-plus-128gb-gray-wi-fi-sku-sm-x230nzaixar/ — 128 GB | 11" | Gray | Wi-Fi, $199.99, "$299.99 Save $100.00". Read 10:22 UTC. The page's own table row gives $199.99 on Amazon, so the use table also disagrees with the table above it.
Fix: `14 h 54 min browsing; $199.99 at Samsung and on Amazon (checked 2026-12-11)`; sources `Tab A11+ 128 GB Wi-Fi at $199.99 (was $299.99) on Samsung US, 2026-12-11`.

Notes (not counted): the Tab S10 FE on Amazon is $349.99 but shows "FREE delivery January 3 - 16", not in-stock delivery; the page makes no stock claim for it.

---

## Totals

| Page | Checked | Correct | Wrong | Inconsistent | Could not verify | Pick problem |
|---|---|---|---|---|---|---|
| best-cassette-deck | 25 | 22 | 2 | 1 | 0 | 0 |
| power-station-to-run-a-refrigerator-for-24-hours | 39 | 35 | 4 | 0 | 0 | 0 |
| best-alternative-to-synology-4-bay-nas-home | 25 | 22 | 2 | 1 | 0 | 0 |
| tribit-stormbox-micro-3 | 7 | 7 | 0 | 0 | 0 | 0 |
| kvm-switch-for-a-mac-and-pc-4k-144hz | 24 | 22 | 2 | 0 | 0 | 1 |
| obd-gps-tracker-driving-vs-parked-updates | 18 | 18 | 0 | 0 | 0 | 0 |
| best-11-inch-android-tablet | 13 | 10 | 3 | 0 | 0 | 0 |
| **All** | **151** | **136** | **13** | **2** | **0** | **1** |

```json
{"pages": [
  {"page": "best-cassette-deck", "checked": 25, "correct": 22, "wrong": 2, "inconsistent": 1, "cnv": 0, "pick": 0},
  {"page": "power-station-to-run-a-refrigerator-for-24-hours", "checked": 39, "correct": 35, "wrong": 4, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "best-alternative-to-synology-4-bay-nas-home", "checked": 25, "correct": 22, "wrong": 2, "inconsistent": 1, "cnv": 0, "pick": 0},
  {"page": "tribit-stormbox-micro-3", "checked": 7, "correct": 7, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "kvm-switch-for-a-mac-and-pc-4k-144hz", "checked": 24, "correct": 22, "wrong": 2, "inconsistent": 0, "cnv": 0, "pick": 1},
  {"page": "obd-gps-tracker-driving-vs-parked-updates", "checked": 18, "correct": 18, "wrong": 0, "inconsistent": 0, "cnv": 0, "pick": 0},
  {"page": "best-11-inch-android-tablet", "checked": 13, "correct": 10, "wrong": 3, "inconsistent": 0, "cnv": 0, "pick": 0}
 ],
 "findings": [
  {"page": "best-cassette-deck", "verdict": "wrong", "where": "alternative line, header and W-1200 table row", "quote": "Same W-1200 deck on Amazon, $599.99, delivers Dec 8, $599.99 on Amazon (checked 2026-12-10)", "store": "Amazon B07G9NBW1L TEAC W-1200B: $599.99, In Stock, FREE delivery Wednesday, December 16 (Prime: December 12), ships from Amazon, sold by GRAMOPHONE; https://www.amazon.com/dp/B07G9NBW1L", "read_utc": "10:07", "fix": "Same W-1200 deck on Amazon, in stock, $599.99 on Amazon (checked 2026-12-11)"},
  {"page": "best-cassette-deck", "verdict": "inconsistent", "where": "alternative line, header and W-1200 table row", "quote": "$599.99, delivers Dec 8, $599.99 on Amazon", "store": "price is stated twice in one line; Amazon shows $599.99 once; https://www.amazon.com/dp/B07G9NBW1L", "read_utc": "10:07", "fix": "State the price once: Same W-1200 deck on Amazon, in stock, $599.99 (checked 2026-12-11)"},
  {"page": "best-cassette-deck", "verdict": "wrong", "where": "short answer; prose under the use table", "quote": "the same deck on Amazon was $599.99 with delivery Dec 8 when checked 2026-12-07", "store": "Amazon B07G9NBW1L: $599.99, In Stock, FREE delivery Wednesday, December 16 (Prime: December 12); the Dec 8 date has passed; https://www.amazon.com/dp/B07G9NBW1L", "read_utc": "10:07", "fix": "while the same deck on Amazon was $599.99 and in stock when checked 2026-12-11"},
  {"page": "power-station-to-run-a-refrigerator-for-24-hours", "verdict": "wrong", "where": "table row Jackery HomePower 3600 Plus, store status cell", "quote": "as pre-orders shipping by Jan. 15 (with SolarSaga 500 X) or Jan. 17 (with 200 W panels) (Jackery, read 2026-12-06)", "store": "Jackery: 'Bundles with 500X: Pre-order · Ships by Jan. 17'; 'Bundles with 200W: Pre-order · Ships by Jan. 21'; station alone $1,899 Sold Out; https://www.jackery.com/products/jackery-homepower-3600-plus", "read_utc": "10:13", "fix": "as pre-orders shipping by Jan. 17 (with SolarSaga 500 X) or Jan. 21 (with 200 W panels) (Jackery, read 2026-12-11)"},
  {"page": "power-station-to-run-a-refrigerator-for-24-hours", "verdict": "wrong", "where": "table row Jackery HomePower 3600 Plus; use table; sources", "quote": "shipped and sold by Jackery Inc, delivery January 19–21", "store": "Amazon B0FM8653F1 Jackery HomePower 3600 Plus: $1,899.00, FREE delivery January 14 - 19, Shipper / Seller Jackery Inc; https://www.amazon.com/dp/B0FM8653F1", "read_utc": "10:08", "fix": "shipped and sold by Jackery Inc, delivery January 14–19 (read 2026-12-11)"},
  {"page": "power-station-to-run-a-refrigerator-for-24-hours", "verdict": "wrong", "where": "table row Anker SOLIX F3000 status cell; cost paragraph; sources", "quote": "Anker says F3000 orders ship within 6–10 weeks", "store": "Anker SOLIX: station and +400W panel option both Sold Out; 'Due to overwhelming demand, Anker SOLIX F3000 is temporarily out of stock. Our team is ramping up production to restock as quickly as possible. Click Notify Me'; no ship window on the page; https://www.ankersolix.com/products/f3000", "read_utc": "10:14", "fix": "Station alone sold out at Anker, restock notice only; Anker gives no ship or restock date (read 2026-12-11)"},
  {"page": "power-station-to-run-a-refrigerator-for-24-hours", "verdict": "wrong", "where": "sources, Jackery HomePower 3600 Plus line", "quote": "solar bundles on pre-order, shipping by Jan. 15 or Feb. 22; 3,584 Wh; read 2026-12-03", "store": "Jackery: bundles ship by Jan. 17 (500 X) and Jan. 21 (200 W); the line also disagrees with the table row's Jan. 15 / Jan. 17; https://www.jackery.com/products/jackery-homepower-3600-plus", "read_utc": "10:13", "fix": "solar bundles on pre-order, shipping by Jan. 17 (500 X) or Jan. 21 (200 W); 3,584 Wh; read 2026-12-11"},
  {"page": "best-alternative-to-synology-4-bay-nas-home", "verdict": "wrong", "where": "table row QNAP TS-464-8G price cell and its alternative line", "quote": "Checked Dec 11: sold out. Close match that ships now: QNAP TS-464-8G-US 4 Bay Desktop NAS", "store": "Amazon B0BQ5TWCL8 QNAP TS-464-8G-US: not sold by Amazon itself, no featured offer; 18 new offers from $642.99 + $20 delivery (Platinum Micro, Inc.), $656.24 + $25.75 (Adorama); price cell says 'unavailable on Amazon (read 2026-12-10)' while the page's price paragraph says third-party sellers from $642.99; https://www.amazon.com/dp/B0BQ5TWCL8", "read_utc": "10:11", "fix": "not sold by Amazon itself on this listing; new from $642.99 plus $20 delivery (Platinum Micro, read 2026-12-11). Checked Dec 11: third-party sellers only. Same TS-464-8G sold by Amazon.com on a second listing, $639"},
  {"page": "best-alternative-to-synology-4-bay-nas-home", "verdict": "wrong", "where": "table row Synology DS925+ price cell and its alternative line", "quote": "Checked Dec 11: sold out. Close match that ships now: Asustor Nimbustor 4 Gen2 AS5404T 4-Bay NAS", "store": "Amazon B0F43SZHWV SYNOLOGY DS925+: not sold by Amazon itself, no featured offer; new from $899.99 (Holiday Electronics Deal, free delivery Dec 21), $896.43 (Amazon Germany, delivery May 4 - June 23, 2027), $1,288.00 (trippodoshop); price cell says 'unavailable on Amazon (read 2026-12-10)' while the use table says other US sellers from $899.99; https://www.amazon.com/dp/B0F43SZHWV", "read_utc": "10:11", "fix": "not sold by Amazon itself; new from $899.99 (Holiday Electronics Deal, read 2026-12-11). Checked Dec 11: third-party sellers only, from $899.99. Close match sold with Amazon shipping: Asustor Nimbustor 4 Gen2 AS5404T"},
  {"page": "best-alternative-to-synology-4-bay-nas-home", "verdict": "inconsistent", "where": "table row TerraMaster F4-425 Plus, CPU cell against price cell and Buy link", "quote": "Intel N150, Twin Lake, on NASCompares' review unit", "store": "The row's Buy link and $539.99 price are Amazon B0GW883KMF 'TERRAMASTER F4-425 Plus NAS 4-Bay, Intel N95 4-Core CPU, 8GB RAM (Diskless)'; TerraMaster's store lists N150 $649.99 and N95 $599.99; https://www.amazon.com/dp/B0GW883KMF", "read_utc": "10:09", "fix": "Price cell: $539.99 on Amazon for the N95 / 8 GB version (checked 2026-12-11). CPU cell: Intel N95 at this price; NASCompares tested the N150 version"},
  {"page": "kvm-switch-for-a-mac-and-pc-4k-144hz", "verdict": "wrong", "where": "alternative line, header and UGREEN table row", "quote": "2 USB-A + 2 USB-C ports, $29.99 on Amazon (checked 2026-12-10)", "store": "Amazon B0DYTFBGLQ RSHTECH RSH-A201C: 'Prime Member Price $29.99 ... This price is exclusively for Amazon Prime members'; Regular Price $37.99; In Stock, ships from Amazon, sold by Vante Tech; https://www.amazon.com/dp/B0DYTFBGLQ", "read_utc": "10:12", "fix": "$37.99 on Amazon, $29.99 for Prime members (checked 2026-12-11)"},
  {"page": "kvm-switch-for-a-mac-and-pc-4k-144hz", "verdict": "wrong", "where": "sources, Level1Techs line", "quote": "from 350.00, sold out", "store": "Level1Techs store: from $350.00; '5 Gigabit (USB 3.2 Gen 1)' option orderable, only '10 Gigabit (USB 3.2 Gen 2) (Sold Out)'; structured data InStock $350.00-$450.00; https://www.store.level1techs.com/products/p/14-kvm-switch-single-monitor-2computer-64pfg-7l6da", "read_utc": "10:25", "fix": "from 350.00; the 10 Gb/s USB version sold out, the 5 Gb/s version in stock (read 2026-12-11)"},
  {"page": "kvm-switch-for-a-mac-and-pc-4k-144hz", "verdict": "pick", "where": "header Pick line", "quote": "Pick: UGREEN USB-C Switch, 2 computers to 4 USB 3.2 devices (video goes straight to the monitor): $42.99 on us.ugreen.com (checked 2026-12-10)", "store": "us.ugreen.com: $42.99, sold out, the only seller the page links for the pick; the page says so and names the RSHTECH switch (in stock on Amazon) as the alternative; https://us.ugreen.com/products/ugreen-usbc-switch-2-port", "read_utc": "10:18", "fix": "Pick: RSHTECH USB 3.2/USB C Switch 10Gbps, $37.99 on Amazon ($29.99 for Prime members); the UGREEN USB-C Switch ($42.99) is sold out on us.ugreen.com"},
  {"page": "best-11-inch-android-tablet", "verdict": "wrong", "where": "prose 'What the differences mean' (two lines); sources", "quote": "the Tab S11 128 GB at $999.99 on 2026-11-11, a gap of $999.99 − $549.99 = $450", "store": "Samsung US Tab S11 128 GB Gray Wi-Fi: $699.99, 'was $999.99 Save $300.00'; https://www.samsung.com/us/tablets/galaxy-tab-s11/buy/galaxy-tab-s11-128gb-gray-wi-fi-sku-sm-x730nzaaxar/", "read_utc": "10:22", "fix": "Samsung's US store listed the S10 FE at $349.99 and the Tab S11 128 GB at $699.99 on 2026-12-11, a gap of $699.99 − $349.99 = $350"},
  {"page": "best-11-inch-android-tablet", "verdict": "wrong", "where": "prose 'What the differences mean'; sources ('from $549.99 (Samsung US)')", "quote": "Samsung's US store listed the S10 FE at $549.99", "store": "Samsung US Tab S10 FE: 'From $349.99 before trade-in'; 128 GB 'was: $549.99' now $349.99; https://www.samsung.com/us/tablets/galaxy-tab-s10-fe/", "read_utc": "10:23", "fix": "Samsung's US store listed the S10 FE at $349.99 (was $549.99) on 2026-12-11"},
  {"page": "best-11-inch-android-tablet", "verdict": "wrong", "where": "use table, Galaxy Tab A11+ row; prose ($999.99 − $299.99 = $700 less); sources", "quote": "14 h 54 min browsing; $299.99 at Samsung", "store": "Samsung US Tab A11+ 128 GB Gray Wi-Fi: $199.99, '$299.99 Save $100.00'; the page's own table gives $199.99 on Amazon; https://www.samsung.com/us/tablets/galaxy-tab-a11-plus/buy/galaxy-tab-a11-plus-128gb-gray-wi-fi-sku-sm-x230nzaixar/", "read_utc": "10:22", "fix": "14 h 54 min browsing; $199.99 at Samsung and on Amazon (checked 2026-12-11)"}
 ]}
```
