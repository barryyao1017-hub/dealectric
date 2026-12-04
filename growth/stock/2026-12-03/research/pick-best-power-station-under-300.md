# best-power-station-under-300: replacement research (2026-12-03, evening PT)

Method limits: WebSearch + WebFetch only. Every Shopify store (pecron.com, us.ecoflow.com, dabbsson.com, jackery.com,
oukitelpower.com) answered WebFetch with HTTP 429, Amazon with 503, Walmart with a bot check, manuals.plus with 403.
So **no maker store page and no Amazon page was read live by me**. Prices below come from (a) a third-party Amazon
price tracker with a same-day timestamp, (b) search-result snippets of store pages (undated), (c) deal posts, and
(d) the browser reads already saved in `SCRATCH/reads/` by the parent session. Each figure says which.

## 1. Verdict

**New pick: Dabbsson 600L (768 Wh semi-solid LiFePO4, 600 W), $299.00 on Amazon, sold by Dabbsson-US, in stock** per
the CheapestWh tracker (data stamped 2026-12-04 06:03 UTC = Dec 3 evening PT). 768 ÷ 299 = 2.6 rated Wh per dollar,
against 2.1 for the sold-out Pecron, and 4,000 rated cycles to 80%+. It needs a browser read before it goes on the
page: the price sits $1 under the page's line and I could not open Amazon or dabbsson.com.
**Runner-up (verifiable, and already ours): ALLPOWERS VOLIX P300**, 256 Wh / 300 W, $122.55 on Amazon (same tracker)
= 2.1; $139.00 at ALLPOWERS' store, ships Dec 15 = 1.8.
The Pecron E500LFP cannot be kept: unavailable at pecron.com and "Currently unavailable" on Amazon (parent's reads,
2026-12-03 23:35 PST); the only other US listing seen under $300 is a Walmart snippet at $298 (1.9), unread.

## 2. Candidates

Columns: capacity | continuous AC (boost) | cycles (to what) | wall recharge | price, seller, stock words, date, how read | earns | in/out

### (1) Same product at another seller
| Candidate | Figures | Price / seller / stock | Earns | In or out |
|---|---|---|---|---|
| Pecron E500LFP, pecron.com | as on page | $269 (compare-at $329), variant `available: false`. Parent's browser read, 2026-12-03 23:35 PST (`reads/d704deb9648c.json`) | no | OUT: sold out |
| Pecron E500LFP, Amazon B0DC6P7SLH | as on page | "Currently unavailable. We don't know when or if this item will be back in stock." No price, no buy box. Parent's browser read, 2026-12-03 23:35 PST (`reads/4e4014101d31.json`); my own WebFetch got 503 | Amazon | OUT: unavailable |
| Pecron E500LFP, Walmart https://www.walmart.com/ip/9180708804 | as on page | $298.00 in a search snippet (undated; another snippet of the same search said $189 "at Pecron's site", which contradicts the browser read). Seller and stock unknown: Walmart served a bot check. **Needs a browser read** | no | OUT unless read; even at $298 it is 576 ÷ 298 = 1.9, below the Dabbsson |
| Pecron E500LFP, resellers | as on page | buildthepower.com $329 "In Stock & Ready to Ship" (snippet, undated; over $300). mightygenerators.com $269 "Notify me when back in stock". outboundpower.com $329 out of stock | no | OUT: over the line or out of stock |

### (2) The page's other rows
| Candidate | Figures | Price / seller / stock | Earns | In or out |
|---|---|---|---|---|
| EcoFlow RIVER 2 Max 500 | 499 Wh, 500 W, 3,000 to 80%+, 60 min | $309.00, unavailable at us.ecoflow.com (page's own read, 12-03). Note: the page's ASIN B0CVZQ5RN1 now opens "RIVER 520 Gen4 ... 512Wh", $569.00, delivery Jan 25, sold by EcoFlow Inc. (parent's read, `reads/2b445ecfc183.json`) | Amazon | OUT: over $300 and unavailable; the row's Amazon link no longer points at this model |
| BLUETTI Elite 30 mini | 288 Wh, 300 W, 6,000+ (no %), 80% in 46 min | $249.99, ships early January 2027 (page, 12-03) | awin:bluetti_us | OUT: ships > 14 days; 1.2 Wh/$ |
| BLUETTI Elite 30 V2 | 288 Wh, 600 W, 3,000+ (no %), 80% in 45 min | $299.99 on Amazon, in stock, sold by Bluetti (CheapestWh tracker, ASIN B0FMHJG8P2, 2026-12-04 06:03 UTC); BLUETTI store ships early January | Amazon / awin | Orderable, but 288 ÷ 299.99 = 0.96: last by the rule |

### (3) Our listed products (from our-power-records.json, store price ≤ $300)
| Candidate | Figures | Price / seller / stock | Earns | In or out |
|---|---|---|---|---|
| ALLPOWERS VOLIX P300 | 256 Wh LiFePO4; 300 W (600 W surge); 4,000 cycles to >70% (spec sheet quoted by mychooz; ALLPOWERS' page not re-read); 0–100% in about 1 h (ALLPOWERS, per our record) | Amazon B0GN8T9VL3: $122.55, in stock, sold by GiarideDirect (tracker, 12-04 06:03 UTC; whether GiarideDirect is ALLPOWERS' own storefront needs confirming). ALLPOWERS store: $139.00, pre-order, ships Dec 15 (our record, 12-02) = 12 days out | Amazon; cj:allpowers | IN: runner-up. 2.1 on Amazon, 1.8 at the store |
| Tenergy T320 | 300 Wh LiFePO4, 200 W (400 W surge); cycles and recharge not read today | $225.99, in stock (our record, 12-02) | cj:tenergy | IN but low: 300 ÷ 225.99 = 1.3, and only 200 W |
| ALLPOWERS R600 | 299 Wh, 600 W | $219, sold out (our record, 12-02) | cj:allpowers | OUT: sold out |
| BLUETTI Elite 10 Mini | 128 Wh, 200 W, 3,000+ to 80% | $129.99 at BLUETTI (our record, 12-02); Amazon $139.99 "ships later" (tracker) | awin | Low: 128 ÷ 129.99 = 0.98 |

### (4) Other makers
| Candidate | Figures (source) | Price / seller / stock | Earns | In or out |
|---|---|---|---|---|
| **Dabbsson 600L** | 768 Wh (25.6 V / 30 Ah) semi-solid-state LiFePO4; 600 W continuous, 1,200 W surge, P-Boost up to 900 W for heating loads while holding output at 600 W; "4000 Cycles to 80%+ Capacity", at 25 °C; AC 0–100% in about 1.6 h (manual; AC input defaults to 300 W and is raised to 600 W in the app); EPS switchover under 15 ms; 17.6 lb. All from search snippets of https://www.dabbsson.com/products/600l-portable-power-station and the manual at https://manuals.plus/asin/B0DTSPV741, not from an opened page | **Amazon B0DTSPV741: $299.00, in stock, sold by Dabbsson-US** (https://cheapestwh.com/, "fetched from Amazon's Creators API once a day", stamped 2026-12-04 06:03 UTC; the site does not say whether coupons are included). dabbsson.com: $269.00 (compare $499) in one snippet, $299.00 and $284.00 in others, all undated; stock words unread | Amazon. No Dabbsson program in our records | **IN: winner**, if the browser read confirms ≤ $300 and in stock |
| LIBRIDS C600 | 640 Wh LiFePO4, 600 W (1,200 W peak), 4,000+ cycles (no %; reviewer and listing text only), about 90 min, 10 ms UPS (The Gadgeteer 2026-07-06, specpicks) | Amazon B0GSDX8LTM: $293.99, in stock, sold by LIBRIDS DIRECT (tracker, 12-04) | Amazon | OUT: no maker US product page or manual found, so the cycle and recharge columns cannot be filled from the maker; 640 ÷ 293.99 = 2.2, below the Dabbsson anyway |
| GRECELL T-500 | 519 Wh Li-ion NMC, 500 W | Amazon B09ZKT5FQZ: $259.99, in stock, sold by GRECELL-US (tracker) | Amazon | OUT on merit: 2.0, and NMC (cycle column not read; LiFePO4 preferred) |
| OUKITEL P800 | 512 Wh LiFePO4, 800 W; cycles and recharge not read | oukitelpower.com $299 (compare $399) and us.oukitel.com $279 in snippets, undated; store pages 429 | no | Possible row: 512 ÷ 299 = 1.7 (1.8 at $279). Below the Dabbsson and the P300. Needs a browser read |
| Pecron E600LFP | 614 Wh, 1,200 W | No current US price found (last Pecron-store deal post: $246, Sept 2025). pecron.com 429 | no | Unknown. Would need ≤ $239 to tie the Dabbsson. Needs a browser read |
| Pecron E300LFP | 288 Wh | $179.00 on Amazon in a tracker snippet from November; not in the tracker's Dec 4 table | Amazon | Low: 1.6 at best; price not current |
| OUPES Exodus 700 | 576 Wh LiFePO4, 700 W | Amazon $329.00, in stock (tracker) | Amazon | OUT: over $300 |
| EcoFlow RIVER 3 Plus + EB300 (572 Wh) | 572 Wh, 600 W | $319 on Amazon (9to5Toys, 2026-12-03) | Amazon | OUT: over $300 |
| EcoFlow RIVER 520 Gen4 / RIVER 260 Gen4 | 512 Wh / 256 Wh | $309 and $229 at EcoFlow, pre-orders (9to5Toys 12-01 says ships Dec 10; the page's own 12-03 read says mid-January) | — | OUT: over the line / 1.1 |
| EcoFlow RIVER 3 (245 Wh) | 245 Wh, 300 W | $196 on Amazon in an August 2026 article; nothing current | Amazon | Low: about 1.25 |
| Anker SOLIX C300 | 288 Wh, 300 W | $279.99 on Amazon in Bob Vila's Cyber Monday 2026 roundup; $299.99 in a Yahoo piece. Earlier 2026 lows $149.99–$229.99 | Amazon | Low today: about 1.0 |
| Jackery Explorer 500 v2 | 512 Wh, 500 W | $319 on Amazon in June 2026, $449 at Jackery; nothing current | Amazon | Over $300 as last seen |
| Jackery 240 v2 / 300 Plus, DJI Power 500, UGREEN PowerRoam 600, VTOMAN, FOSSiBOT F800, BLUETTI AC2A / EB3A / AC50B | — | No current US price surfaced in search; store pages blocked | — | Not established |
| Segway Lumina 500 | 512 Wh | $399.99, out of stock at Segway (page's 11-27 read); nothing newer found | — | OUT as last read |
| AliExpress listings (Slickdeals, Nov 27–Dec 1): EcoFlow RIVER 2 Pro $248, RIVER 3 Plus + EB300 $239, OUKITEL P1000 Plus 1,024 Wh $291, OSCAL PowerMax 1800 SE 1,024 Wh $253, Jackery Explorer 1000 v2 $301 | — | AliExpress marketplace, sellers not identified | no | OUT: not the maker's US store, Amazon or a named US retailer. Flagged because, if any counted, a 1 kWh unit near $290 (3.5 Wh/$) would beat every row |

## 3. Ranking by the page's rule (rated Wh per dollar, then continuous AC watts), orderable at ≤ $300

| Rank | Model | Wh ÷ price | Wh/$ | AC W | Cycles | Lifetime energy | Lifetime kWh/$ | Wall refill |
|---|---|---|---|---|---|---|---|---|
| 1 | Dabbsson 600L (Amazon) | 768 ÷ 299 | 2.6 | 600 | 4,000 to 80%+ | 768 × 4,000 = 3,072 kWh | 3,072 ÷ 299 = 10.3 | 768 ÷ 96 min = 8.0 Wh/min (maker 1.6 h); 768 ÷ 105 = 7.3 (The Solar Lab's 1 h 45 min) |
| – | LIBRIDS C600 (not verifiable) | 640 ÷ 293.99 | 2.2 | 600 | 4,000+ (no %) | 2,560 kWh | 8.7 | 640 ÷ 90 = 7.1 |
| 2 | ALLPOWERS VOLIX P300 (Amazon) | 256 ÷ 122.55 | 2.1 | 300 | 4,000 to >70% | 256 × 4,000 = 1,024 kWh | 8.4 | 256 ÷ 60 = 4.3 |
| – | GRECELL T-500 (NMC) | 519.48 ÷ 259.99 | 2.0 | 500 | not read | — | — | — |
| (2) | ALLPOWERS VOLIX P300 (ALLPOWERS store, ships Dec 15) | 256 ÷ 139 | 1.8 | 300 | same | 1,024 kWh | 7.4 | 4.3 |
| ? | OUKITEL P800 (unread) | 512 ÷ 299 | 1.7 | 800 | not read | — | — | — |
| 3 | Tenergy T320 | 300 ÷ 225.99 | 1.3 | 200 | not read | — | — | — |
| 4 | BLUETTI Elite 30 V2 (Amazon) | 288 ÷ 299.99 | 0.96 | 600 | 3,000+ (no %) | 864 kWh | 2.9 | 230 ÷ 45 = 5.1 to 80% |

For reference, the old pick: Pecron 576 ÷ 269 = 2.1, 2,016 kWh, 7.5 kWh/$, 6.4 Wh/min. If dabbsson.com's own price is
$269 the 600L is 768 ÷ 269 = 2.9 and 11.4 kWh/$; at $284, 2.7 and 10.8.
Calendar check for the page's line: 4,000 cycles ÷ 365 = 11.0 years at one cycle a day.
What reaches the outlet: The Solar Lab reports 85% efficiency (load not stated, no Wh figure printed); 0.85 × 768 =
653 Wh is my arithmetic, not their number.

## 4. Reasoning

The Dabbsson 600L wins on the page's first key by a clear margin: 2.6 rated Wh per dollar at the Amazon price against
2.1 for the VOLIX P300 (and 2.1 for the Pecron it replaces), and it also wins the tie-breaker the page uses, 600 W
continuous against the P300's 300 W. It carries the page's other columns better than any row the page has had: a
maker-stated 4,000 cycles to 80%+ (so 3,072 kWh rated lifetime energy, half again the Pecron's), about 8 Wh per minute
from the wall, and an independent test (The Solar Lab: 85% efficiency, 1 h 45 min full recharge, 14 W inverter-on
draw). It fits RULES.md as a substitute for the Pecron: same chemistry and inverter size, one third more capacity,
ships now, $299 against $269 (+11%, inside ±25%), and it earns through the Amazon tag where the Pecron did not at
pecron.com. The VOLIX P300 is the honest runner-up because it is ours, LiFePO4 and orderable, but it is a 300 W unit
half the Pecron's size with a cycle figure stated to 70%, so it answers "cheapest per Wh among small units" more than
"most stored energy under $300". The weak point of the Dabbsson pick is price fragility: at $299.00 one dollar of
movement on Amazon puts it over the page's line, so the page should name the seller and date, and the browser read
should also take dabbsson.com's price.

## 5. To verify in a browser

- https://www.amazon.com/dp/B0DTSPV741 : title is the plain 600L (no panel bundle); price ≤ $300 and whether a coupon
  clip is involved (count only what the page prints); "Ships from / Sold by" Dabbsson-US or Amazon; delivery date.
- https://www.dabbsson.com/products/600l-portable-power-station : today's price ($269, $284 or $299?), stock and
  shipping words, any code printed on the page; spec lines: 768 Wh (25.6 V / 30 Ah), semi-solid-state LiFePO4, 600 W
  rated, 1,200 W surge, P-Boost 900 W and its limits, "4000 Cycles to 80%+ Capacity" with the 25 °C footnote,
  AC full-charge time (1.6 h) and the 300 W default input, EPS under 15 ms, weight, warranty.
- https://www.dabbsson.com/pages/user-manual : the 600L manual, for the recharge time and P-Boost wording (the
  manuals.plus copy returned 403).
- https://www.thesolarlab.com/review/dabbsson-600l-review-a-capable-power-station-for-under-300 : 85% efficiency (and
  the load, if stated), 1 h 45 min, 14 W idle, the two noise complaints; reviewer name and date.
- https://www.amazon.com/dp/B0GN8T9VL3 : VOLIX P300 at $122.55, in stock, and whether GiarideDirect is ALLPOWERS' own
  storefront.
- https://iallpowers.com/products/allpowers-volix-p300-portable-power-station : $139.00, ship date still Dec 15;
  ALLPOWERS' own cycle wording (our record's "to more than 70%" comes from mychooz's quote of the spec sheet).
- https://www.walmart.com/ip/9180708804 : Pecron E500LFP price ($298?), seller, stock.
- https://www.pecron.com/products/pecron-e600lfp-portable-power-station (find the live handle) : E600LFP price and
  stock; it only matters at ≤ $239.
- https://oukitelpower.com/products/oukitel-p800-portable-power-station-800w-512wh : $299 or $279, stock, cycles,
  recharge, if a third row is wanted.
- https://www.amazon.com/dp/B0CVZQ5RN1 : the page's EcoFlow row links here, and the listing is now the RIVER 520 Gen4
  at $569; the row's link and "$569 on Amazon" text describe a different model.

## 6. Uncertain

- The Dabbsson's Amazon price, seller and stock rest on one third-party tracker (cheapestwh.com, an Amazon Associates
  site unknown to us) with a same-day stamp; I could not open Amazon. The tracker does not say whether coupons are in
  its prices. Its table shows 51 of 84 catalogued units and carries no EcoFlow RIVER, Anker C300, Jackery, DJI,
  UGREEN or Pecron small models, so it is not a census of Amazon.
- dabbsson.com's price today and its stock words: three different snippet prices, none dated.
- Dabbsson's specs were read from search snippets of the maker page and manual, not from the opened pages. The
  1.6 h recharge depends on switching AC input to 600 W in the app; at the 300 W default it would be roughly double.
- The Solar Lab review is unsigned and undated, and gives efficiency as a percent without the Wh or the load.
- No current US price could be established for: Pecron E600LFP and E300LFP, Jackery 240 v2 / 300 Plus / 500 v2,
  DJI Power 500, UGREEN PowerRoam 600, Segway Lumina 500, VTOMAN, FOSSiBOT F800, BLUETTI AC2A / EB3A / AC50B,
  EcoFlow RIVER 3 and RIVER 3 Plus alone. On the last dated prices found, none reaches 2.6 Wh/$, but a short sale on
  any 500 Wh unit at $199 or less would.
- Whether Dabbsson runs an affiliate program we could join (only Amazon earning is assumed here).
- The page's premise ("$300 is the top of the small class, 288 to 576 Wh") shifts if a 768 Wh unit is the pick; the
  sentence would need rewriting, not just the row.

## Decision after browser reads (2026-12-03, about 23:35 to 00:20 PST)

New pick Dabbsson 600L ($299 on Amazon B0DTSPV741 and at dabbsson.com, in stock). Pecron E500LFP kept as a sold-out row (pecron.com, Amazon and Walmart all unavailable).
