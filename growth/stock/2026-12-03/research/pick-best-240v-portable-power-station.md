# best-240v-portable-power-station: replacement research (2026-12-03)

Method: WebSearch + WebFetch only (23 searches, 12 fetches; 7 fetches failed: every Shopify store and Amazon
returned 429/503/403 to WebFetch). Stock and price figures marked "store check" or "picks/reads" come from the
session's own browser reads of 12-02/12-03 (`our-power-records.json`, `picks/reads/*.json`, the published page),
not from me. Nothing below marked "needs a browser read" was confirmed live.

## 1. Verdict

**New pick: BLUETTI Apex 300 + B300K on Amazon ($2,400, ships now per the 12-03 store check), for 240 V loads up
to 16 A (3,840 W).** It is the only station that keeps 240 V live while charging from 120 V (BLUETTI's statement,
confirmed by StorageReview) AND ships today, and at $434 per kWh it undercuts the Pecron's $469.
**Runner-up: EcoFlow DELTA Pro Ultra ($4,399 at EcoFlow, ships mid-December)**, the only orderable unit that keeps
240 V live on 120 V charging at the Pecron's 30 A; it costs 83% more than the Pecron and is not a ships-now item.
No orderable unit matches the F5000LFP on all three counts (stays live, 30 A, under $500/kWh), so the page must say
the pick is a step down in current: 16 A instead of 30 A. The F5000LFP itself has no other US seller with stock
that I could confirm.

Judgment call for the page owner: the page's premise is "one unit, no second unit or hub". The Apex 300 alone
(one box, 2,764.8 Wh, $1,699) meets that strictly but is sold out at BLUETTI and on Amazon. The orderable listing
is one Apex 300 inverter plus one B300K expansion battery (two boxes, one inverter, no hub). The page already
treats the DELTA Pro Ultra the same way (inverter + battery), so I counted it as in.

## 2. Candidates

Columns are the page's own. "Stays on" = 240 V output while recharging from a 120 V outlet. Read date 2026-12-03
unless stated.

| Candidate | 240 V while charging from 120 V | 240 V outlet | Max A at 240 V | Continuous AC | Capacity | Price / seller / stock words | Earns | In or out |
|---|---|---|---|---|---|---|---|---|
| **PECRON F5000LFP** (current pick) | Stays on: "120V Charging While Using 240V Output" (Pecron); confirmed by The Solar Lab: can "charge using regular 120V wall power while outputting 240V" (https://www.thesolarlab.com/review/pecron-f5000lfp) | 1× 240 V twist-lock | 30 A | 7,200 W | 5,120 Wh | $2,399 at pecron.com, all 16 variants `available: false`; "Orders placed from Nov. onward are expected to ship in early Jan. 2027 ... expect to resume F5000LFP sales in late Dec." (picks/reads/462900ef2b37.json). Amazon: the 12-03 search read for "pecron f5000lfp" (picks/reads/cbe41c8b6e86.json) shows no F5000LFP listing in the first 12 results. offgridstores.com: search snippet says sold out at $2,199 (undated; fetch 429). shopsolarkits.com/products/pecron-f5000: fetch 429, needs a browser read. shopabunda.com shows "in stock $2,199, sold by Pecron Direct" but it is an Amazon-mirror site, not a named retailer | No | OUT today: cannot be ordered; pre-order not even open |
| **BLUETTI Apex 300 + B300K** (Amazon B0FJ1SV6JR) | Stays on: "Charge the Apex 300 at 120V without interrupting 240V output" (bluettipower.com, page source read 11-17); StorageReview (Kevin OBrien, 2026-11-09): "the inverter can be charged at 120V while it supplies 240V loads" (https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups) | NEMA 14-50R "rated at 120/240V and 50A" (StorageReview) | 16 A (3,840 W ÷ 240 V; the inverter, not the 50 A outlet, is the limit) | 3,840 W "Max. total, 120V/240V" | 5,529.6 Wh (2,764.8 + 2,764.8) | $2,400 on Amazon, "ships now, as last read" (store check 12-02; the page's own alt line says checked 12-03). I could not re-read Amazon (503) | Amazon | **IN: pick** |
| BLUETTI Apex 300 alone | Same as above | Same | 16 A | 3,840 W | 2,764.8 Wh | $1,699 sold out at bluettipower.com, no restock date; Amazon B0F42JY551 sold out (store check 12-03). All 40+ Apex 300 bundles at BLUETTI: sold out (records 12-02). offgridstores.com snippet "in stock $1,645" and ussolarsupplier.com "$1,296, 998 in stock" are undated drop-ship listings, not trusted | Awin / Amazon | OUT: sold out |
| **EcoFlow DELTA Pro Ultra** (inverter + 1 battery) | Stays on: "When charging EcoFlow DELTA Pro Ultra with 120V, it can output 240V normally." 240 V charging disables AC output: "When charging at 240V using X-Stream charging via an AC inlet, AC output is not available." (EcoFlow US FAQ, us.ecoflow.com DELTA Pro Ultra pages; wording from search extract, page fetch 429) | EcoFlow spec sheet: "120V/240V, 30A outlet" (L14-30R from memory, NEMA type not re-read) | 30 A (7,200 W ÷ 240 V) | 7,200 W | 6,144 Wh | $4,399 (regular $5,799) at us.ecoflow.com, "ships mid-December" (page's own read 12-03). Amazon B0HJZLG3H2 "DELTA Pro Ultra Inverter + Batteries" $5,029 in the 12-03 search read (bundle size and stock unread) | No (EcoFlow store); Amazon listing would earn | **IN: runner-up**. Pre-order about 12 days out; fails RULES ±25% price band ($1,799–$2,999) |
| Anker SOLIX S5000 | Stays on per The Gadgeteer (Vincent Nguyen, 2026-10-29, updated 12-01): "can keep its 240V output available while charging from a 120V outlet"; Anker's page silent | NEMA L14-30R | 18.75 A | 4,500 W | 5,024 Wh | $3,599.99 sold out at ankersolix.com (store check 12-02/03). Amazon: sold there at launch ($2,499.99, 9to5Toys); current Amazon stock unread | Rakuten / Amazon | OUT unless Amazon has it: needs a browser read. If in stock it outranks the Apex 300 on current (18.75 A vs 16 A) |
| Jackery Explorer 5000 Plus | Off: "240V Ports: No Output" (Jackery) | L14-30R + 14-50R | 30 A | 7,200 W | 5,040 Wh | $3,499 on Amazon B0DFGLG35L, in stock (page's read 12-03); Jackery store pre-order, ships by Jan. 1 | Amazon | Row stays; cannot be pick (240 V off while charging) |
| Anker SOLIX F3800 Plus | Off (Anker) | L14-30R | 25 A | 6,000 W | 3,840 Wh | $2,999.99 sold out at Anker (12-03); Amazon unread | Rakuten | OUT: sold out, and off |
| Anker SOLIX F3800 (non-Plus) | Off: Anker's F3800 page carries the same line, "The 240V output cannot be used while the device is charging via 120V AC" (https://www.ankersolix.com/products/f3800, search extract) | L14-30R + 14-50 (not re-read) | 25 A | 6,000 W | 3,840 Wh | Price and stock not read | Rakuten / Amazon | OUT as pick: off |
| EcoFlow DELTA Pro 3 | Not stated for a 120 V input. EcoFlow says only "uninterrupted power at 120/240V ... even during pass-through charging"; its FAQ is silent; 120 V and 240 V outlets cannot run together | L14-30 + 6-20R (EcoFlow FAQ) | 16.7 A (4,000 W ÷ 240 V) | 4,000 W | 4,096 Wh | $2,799 at us.ecoflow.com, all 26 variants `available: false`, "Currently Sold Out – Restock Date TBD" (picks/reads/5fae582cc4fc.json). Not in the first 12 Amazon results for "ecoflow delta pro 3" (12-03 read) | No / Amazon | OUT: sold out; column not stated |
| EcoFlow TITAN 5000 Plus (our record, Amazon B0HN1WCQNZ) | Not stated (no maker or reviewer statement found) | Listings disagree: "NEMA L14-50R" vs "NEMA 14-50R" | 30 A (7,200 W ÷ 240 V) | 7,200 W (10 kW with PV) | 5,017.6 Wh | Amazon price unread (an EcoFlow ASIN B0HN1MNNH3 showed $3,199 in the 12-03 search read, identity unconfirmed); a retailer lists $3,699. pv magazine calls it a residential storage system | Amazon | OUT as pick: distinguishing column unknown. Possible "30 A, battery only" row after a manual read |
| Nature's Generator L6000 (our record) | Not stated for 240 V. Help center: on the included 120 V cord "the system can support up to 1800W of output power in Power Relay Mode" (https://naturesgenerator.com/pages/manual/lithium-6000-does-power-relay-mode-affect-the-battery-life-of-the-natures-generator-lithium-6000) | Not read | 25 A (6,000 W ÷ 240 V) | 6,000 W | 3,840 Wh | $2,399.99, ships now as last read 12-02; $2,280 with DEALECTRIC5 (page) | Awin | OUT as pick: column not stated, and capped at 1,800 W while on the 120 V cord |
| OUPES Guardian 6000 (V2) | Off. PCMag lists "no 240V output while AC charging" as a con (via Digg summary); OUPES support: with 120 V input it "supports 120V AC output and DC output" (search extract, oupes.com/pages/product-support) | Not read | 25 A (6,000 W ÷ 240 V) | 6,000 W (3,600 W at 120 V) | 4,608 Wh | Price and stock unread (Shopify 429); Slickdeals history $1,699 | No (Amazon listing would) | OUT as pick: off |
| OUPES Titan 5 | n/a: 4,000 W, no 240 V split-phase found | n/a | n/a | 4,000 W | 5,040 Wh | $2,449, sold out (oupes.com extract) | No | OUT: not a 240 V unit, sold out |
| OSCAL PowerMax 6000 (our record) | Not stated (manual extract gives 120 V 1,800 W / 240 V 2,200 W charging only) | Not read | 25 A for 5 min, then 20.8 A (5,000 W) | 6,000 W, drops to 5,000 W after 5 min (Gear Diary) | 3,600 Wh | $1,659.99 sold out; kits with panels ship Dec 14 (records 12-02) | Awin | OUT as pick: column not stated; station sold out |
| OUKITEL P5000 Plus (Amazon B0GZVDVF3W, $1,779 in 12-03 search read) | Not stated | Not established: Amazon title says "120V/240V" but no maker page confirms a US split-phase outlet (EU P5000E Plus is 220–240 V single-phase) | ? (3,600 W ÷ 240 V = 15 A if real) | 3,600 W | 5,120 Wh | $1,779–$1,849 on Amazon (search read 12-03) | Amazon | OUT: columns cannot be filled from a maker page |
| Zendure SuperBase V6400 | Not stated | Not read | 15.8 A (3,800 W ÷ 240 V) | 3,800 W | 6,438 Wh | Third-party retailers only, $3,999–$5,949, stock claims conflict, undated | No | OUT: unverifiable stock, column not stated |
| Hysolis Apollo 5K | n/a | n/a | n/a | 3,000 W at 120 V | 5,376 Wh | n/a | No | OUT: 240 V needs two units + split-phase kit (shopsolarkits.com kit page) |
| Goal Zero Yeti Pro 4000 | n/a | n/a | n/a | 3,600 W at 120 V (sales sheet) | 3,994 Wh | n/a | No | OUT: Goal Zero staff: 240 V needs two units and a chaining cable |
| Dabbsson DBS3500 | n/a | n/a | n/a | 3,600 W at 120 V | 3,430 Wh | n/a | Amazon | OUT: 240 V needs two units + parallel connector (dabbsson.com) |
| Pecron E3800LFP / E3600LFP | n/a | n/a | n/a | 120 V single | 3,840 Wh | "Ships Early Jan" (pecron.com) | No | OUT: two units for 240 V; The Solar Lab notes the E3800 240 V bundle "Can't AC Charge while outputting 240V" |
| Mango Power E | n/a | n/a | n/a | 3,000 W at 120 V | 3,533 Wh | $1,499 sold out (record 12-02) | Awin | OUT: 240 V needs two units + mSocket Pro (mangopower.com) |
| Growatt HELIOS 3600 | n/a | n/a | n/a | 3,600 W at 120 V | 3,686 Wh | $1,599 in stock (record) | Awin | OUT: 240 V needs two units + Double Voltage Hub (our record) |
| SUNGOLDPOWER | n/a | n/a | n/a | n/a | n/a | n/a | Awin | OUT: our records are installed 48 V inverter + rack-battery kits, not portable stations |
| Jackery HomePower 3600 Plus, EcoFlow TITAN 5000 Classic | n/a | n/a | n/a | n/a | n/a | n/a | Amazon | OUT: already in the page's "Not recommended" (two units; 120 V only) |

## 3. Ranking by the page's rule

The page ranks on (1) 240 V stays live while recharging from 120 V, then (2) amps at 240 V = watts ÷ 240, then
(3) cost per kWh. Orderable candidates only (ships now or within about 14 days):

| Rank | Unit | Stays on | Amps at 240 V | Cost per kWh | Ships |
|---|---|---|---|---|---|
| 1 | BLUETTI Apex 300 + B300K (Amazon) | Yes (maker + StorageReview) | 3,840 ÷ 240 = **16 A** | $2,400 ÷ 5.5296 kWh = **$434** | now |
| 2 | EcoFlow DELTA Pro Ultra | Yes (maker FAQ) | 7,200 ÷ 240 = **30 A** | $4,399 ÷ 6.144 kWh = **$716** | mid-December |
| 3 | Jackery Explorer 5000 Plus (Amazon) | No | 7,200 ÷ 240 = 30 A | $3,499 ÷ 5.04 kWh = $694 | now |
| 4 | Nature's Generator L6000 | Not stated | 6,000 ÷ 240 = 25 A | $2,399.99 ÷ 3.84 kWh = $625 ($2,280 with code = $594) | now |

For reference, not orderable: PECRON F5000LFP 30 A, $2,399 ÷ 5.12 = $469; Anker S5000 18.75 A, $3,599.99 ÷ 5.024
= $717; F3800 Plus 25 A, $2,999.99 ÷ 3.84 = $781; DELTA Pro 3 16.7 A, $2,799 ÷ 4.096 = $683.

On the page's rule alone (amps second), the DELTA Pro Ultra would rank above the Apex 300 bundle. I put the Apex
300 bundle first because RULES.md orders ships-now ahead of a pre-order and requires a price within ±25% of the
original ($1,799–$2,999): the Ultra is a mid-December pre-order at 183% of the Pecron's price.

## 4. Reasoning

The page exists for the shopper whose 240 V load (the page's example is a well pump) must keep running while the
station is topped up from a wall outlet or a 120 V generator. Only two orderable units do that by their makers'
own statements. The Apex 300 + B300K ships now from Amazon at almost exactly the Pecron's price ($2,400 vs $2,399),
holds slightly more energy (5,529.6 vs 5,120 Wh), costs less per kWh ($434 vs $469), earns through Amazon, and has
an independent test behind the charging claim (StorageReview measured 2.39 kWh delivered from the single unit and
a 16 ms transfer). Its weakness is real and must lead the copy: 3,840 W is 16 A at 240 V, enough for a well pump
or mini-split, not for a 24 A dryer or a 4,500 W water heater. The DELTA Pro Ultra is the honest answer for those
30 A loads, but it costs $2,000 more, ships in mid-December rather than today, and does not earn at EcoFlow's
store, so it is the runner-up and the "up to 30 A, kept running while you recharge from 120 V" line in the fit
table rather than the pick.

## 5. To verify in a browser

- https://www.amazon.com/dp/B0FJ1SV6JR : Apex 300 + B300K price ($2,400?), "Ships from / Sold by" (Amazon or
  BLUETTI's storefront, not a reseller), delivery date.
- https://www.amazon.com/dp/B0F42JY551 : Apex 300 alone still unavailable (if back, it is the strict one-box pick
  at about $1,699).
- https://us.ecoflow.com/products/delta-pro-ultra : $4,399, the exact shipping words and date, the FAQ sentence
  "When charging EcoFlow DELTA Pro Ultra with 120V, it can output 240V normally", and the 240 V outlet's NEMA type.
- https://www.amazon.com/dp/B0HJZLG3H2 : what the $5,029 DELTA Pro Ultra listing contains and whether it ships now.
- https://www.amazon.com/s?k=anker+solix+s5000 : whether the S5000 is sold by Anker/Amazon and in stock, and at what
  price (it would take the pick on current, 18.75 A, if in stock at or under $2,999).
- https://www.bluettipower.com/products/apex-300-home-battery-backup : the sentence "Charge the Apex 300 at 120V
  without interrupting 240V output" is still on the page.
- https://shopsolarkits.com/products/pecron-f5000 and https://offgridstores.com/products/pecron-f5000lfp : F5000LFP
  stock and lead time at the two retailers that list it.
- https://www.amazon.com/dp/B0HN1WCQNZ plus EcoFlow's TITAN 5000 Plus manual: price, stock, and whether 240 V stays
  on during 120 V charging (candidate for a new row).

## 6. Uncertain

- Amazon stock, seller and price for every Amazon listing here: I could not read Amazon; the Apex 300 + B300K
  figures are the session's own 12-02/12-03 store check.
- Anker S5000 on Amazon: not established either way.
- The DELTA Pro Ultra FAQ sentence comes from a search extract of us.ecoflow.com, not a page I fetched; its 240 V
  outlet NEMA type (L14-30R) is from memory.
- The Apex 300 claim has one dissenting owner report: a BLUETTI community thread where a user could only get grid
  input while outputting 240 V in a specific mode (community.bluettipower.com/t/.../42674, 41408). Maker and
  StorageReview both say it works.
- DELTA Pro 3, TITAN 5000 Plus, L6000, OSCAL PowerMax 6000, Zendure SuperBase V: no maker or reviewer statement
  found for 240 V output during 120 V charging ("not stated").
- OUPES Guardian 6000: the "off" finding rests on a Digg summary of PCMag and a search extract of OUPES support;
  neither page was fetched. Its current price and stock were not read.
- OUKITEL P5000 Plus: whether the US unit has a true 120/240 V split-phase outlet is not established.
- Whether "one inverter + one expansion battery" satisfies the page's "one unit" premise is the page owner's call.

## Decision after browser reads (2026-12-03, about 23:35 to 00:20 PST)

The research pick (BLUETTI Apex 300 + B300K on Amazon) was not orderable: the listing redirects to 2x B300K with delivery Jan 27 and the Apex 300 is sold out at BLUETTI. New pick EcoFlow DELTA Pro Ultra ($4,399 at EcoFlow, ships mid-December, 240 V stays on during a 120 V charge per EcoFlow's FAQ). Pecron F5000LFP kept as an out-of-stock row.
