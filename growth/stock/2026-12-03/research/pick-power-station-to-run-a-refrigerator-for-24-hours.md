# power-station-to-run-a-refrigerator-for-24-hours — replacement research (2026-12-03)

Method: WebSearch / WebFetch only, 35 calls. cnet.com refuses this fetcher; Amazon returned 503; every Shopify store
(us.fossibot.com, jackery.com, pecron.com) returned 429; Best Buy timed out; B&H 403. So **no store or Amazon page was
read live in this pass.** Stock below comes from (a) the page's own 12-03 browser reads, (b) `src/amazon_prices.json`
(daily `amzprice.py`, 2026-12-03 08:17Z), (c) the parent's earlier browser reads in `picks/reads/`, (d) search-result
snippets (undated). Everything marked NBR needs a browser read before it is published.

## 1. Verdict

- **New pick by the page's rule: Jackery HomePower 3000 on Amazon** ($1,499, ASIN B0FFSLG3WZ, in stock per amzprice
  12-03): 26.4 h on a 679 kWh/yr fridge, $56.8 per fridge hour, the cheapest CNET-measured unit that clears 24 h and
  (per our own Amazon read) can be bought today. Seller and delivery date are NBR.
- **Runner-up: Jackery HomePower 3600 Plus on Amazon** ($1,899, B0FM8653F1, in stock per amzprice 12-03): 31.6 h,
  $60.1 per fridge hour. It is the only orderable unit that clears 24 h under BOTH of the page's scalings (28.4 h by
  the page's conservative cross-check; the HomePower 3000 falls to 23.6 h there). If the page wants to keep saying
  "with room to spare", this is the pick instead; the cost gap is 6%.
- **Before either: check the F3600 Pro at us.fossibot.com and Amazon** (NBR). Search snippets show FOSSiBOT's separate
  US storefront listing it at $1,699 "Fast (3–7 days), delivery from USA"; if that is orderable, the page keeps its
  pick at $47.1 per fridge hour, still the best. The page read www.fossibot.com, a different storefront.
- No unmeasured unit can take the rank; none of the orderable 3 kWh+ units I checked has a named-tester fridge runtime.

## 2. Candidates

CNET runtimes are from Watt Power Station's tabulation (https://wattpowerstation.com/guides/portable-power-station-for-refrigerator/,
fetched 12-03; figures match the page). CNET's article
(https://www.cnet.com/home/yard-and-outdoors/lab-data-portable-power-station-how-long-fridge-running-emergency-backup/,
published 2026-07-23, 19 units) could not be read: Watt Power Station lists 10 units plus the F3600 Pro, and says
"CNET also tested 9 units we don't track yet". **Those 8 remaining results are unknown** (NBR).

### 2a. CNET-measured units

| Model | Rated Wh | CNET h | Wh per fridge h | h @585 | h @679 | Price, seller | Stock / shipping words, date, source | Earns | In / out |
|---|---|---|---|---|---|---|---|---|---|
| FOSSiBOT F3600 Pro | 3,840 | 44.65 | 86.0 | 40.1 | 36.1 | $1,199 US version, www.fossibot.com | "Coming soon", US variant `available: false` (parent's browser read 12-03 23:35 PST, `reads/`) | no | Out at this store |
| same, us.fossibot.com | | | | | | $1,699 (was $2,699) per search snippet, undated | Snippet: "Fast(3-7 days), delivery from USA"; stock not read (429). https://us.fossibot.com/products/fossibot-f3600-pro | no | **NBR; wins if orderable** |
| same, Amazon | | | | | | Amazon search (parent's read 12-03) shows FOSSIBOT results at $1,628 (B0HBBQN891, B0HRZCPJZZ), $1,699.99 (B0GXYQW3JL), $1,999 (B0HG1LMGQ7), $1,179 (B0FP9RTPXL), $1,089 (B0HBBYR22C); titles not captured | Which, if any, is the F3600 Pro is unknown. A 2025 Slickdeals post has the non-Pro F3600 on Amazon as B0F2MMGYVV from the "FOSSiBOT Official Store" | Amazon | **NBR** |
| Jackery HomePower 3600 Plus | 3,584 | 38.58 | 92.9 | 34.9 | 31.6 | $1,899, Amazon B0FM8653F1 | `in_stock: true`, $1,899 (amazon_prices.json, 12-03 08:17Z). Seller, delivery date NBR. Jackery store: station alone sold out, bundles pre-order to Jan 15 / Feb 22 (page, 12-03) | Amazon | **In (runner-up)** |
| Jackery HomePower 3000 | 3,072 | 32.05 | 95.9 | 29.1 | 26.4 | $1,499, Amazon B0FFSLG3WZ | `in_stock: true`, $1,499 (amazon_prices.json, 12-03 08:17Z). Seller, delivery NBR. Jackery store: sold out (page, 12-03) | Amazon | **In (rule winner)** |
| Anker SOLIX F3000 | 3,072 | 28.97 | 106.0 | 26.5 | 24.3 | $2,599.99, Amazon B0G4W3M398 | `in_stock: true` (amazon_prices.json, 12-03 08:17Z); seller NBR. Anker store $1,899.99 sold out, 6–10 weeks (page) | Amazon | In, last: $107/h, and only 0.3 h over 24 |
| Pecron E3600LFP | 3,072 | 28.15 | 109.1 | 25.8 | **23.7** | not read | pecron.com 429 (NBR) | no | Out: under 24 h on the 679 fridge |
| Anker SOLIX C2000 Gen 2 | 2,048 | 27.40 | 74.7 | 24.2 | 21.5 | $1,199.99 Anker | 8–15 weeks (page) | Rakuten | Out: under 24 h; lead time |
| BLUETTI Elite 200 V2 | 2,073.6 | 26.32 | 78.8 | 23.4 | 20.9 | $949 BLUETTI | early January (page) | Awin | Out: under 24 h; lead time |
| BLUETTI FridgePower | 2,016 | 23.43 | 86.0 | 21.0 | 18.9 | $949 BLUETTI | late February (page) | Awin/Amazon | Out |
| Dabbsson 2000L | 2,048 | 21.00 | 97.5 | 19.1 | 17.4 | — | — | Amazon | Out: under 24 h |
| Goal Zero Yeti 1500 (6th gen) | 1,505 | 16.50 | 91.2 | 14.9 | 13.5 | — | — | — | Out |
| Oscal PowerMax 2400 | 1,872 | 12.58 | 148.8 | 11.8 | 11.1 | — | — | Awin | Out |

Other sellers of the two Jackery units, from search snippets only (undated, unverified): Best Buy lists the 3600 Plus
alone (J3GW9H6P6S) and both units in bundles, no price or stock in the snippet; The Solar Store 3600 Plus $1,699 and
HomePower 3000 $1,399 "in stock"; Off Grid Stores HomePower 3000 $1,199–$1,349, mixed stock. None of these earns.

### 2b. Orderable 3 kWh+ units with NO CNET result known to us (cannot take the measured rank)

Stock and price as in `our-power-records.json` (read 12-02), not re-read. "Needs" = the CNET runtime each would have
had to post to reach 24 h on the 679 fridge (the measured 3,072 Wh units posted 28.15–32.05 h, so none can be assumed).

| Model | Wh | Price / seller (12-02) | Ships | Earns | Needs CNET h ≥ | Named-tester fridge / low-load figure found |
|---|---|---|---|---|---|---|
| ALLPOWERS R3500 | 3,168 | $1,199 ALLPOWERS | now | CJ | 28.4 | exspenditure.com: 100% → 58% in 6 h on a 180 W fridge + router + lights + laptop. Mixed load, not a fridge runtime |
| Growatt HELIOS 3600 | 3,686 | $1,599 Growatt | in stock | Awin | 27.7 | BatterySkills "48-hour simulated outage", no figures published. None usable |
| EcoFlow DELTA 3 Ultra | 3,072 | Amazon, price not in record | now | Amazon | 28.6 | The Solar Lab: about 5.7 days idle. Off-Grid Benchmark ran a 120 W fridge + freezer + router; no fridge-only hours. None usable |
| Dabbsson 3000L | 3,072 | Amazon | now | Amazon | 28.6 | none found (its 2 kWh sibling got only 21.0 h from CNET) |
| EcoFlow Titan 5000 / Jackery Explorer 5000 Plus | ~5,000 | Amazon | now | Amazon | 26.6 | none searched; far above the page's price class |

Sold out or long lead (our records 12-02/03, parent's read): EcoFlow DELTA Pro 3 ("Currently Sold Out – Restock Date
TBD", us.ecoflow.com 12-03), BLUETTI Apex 300, Elite 300 (early Feb), Elite 400 (early March), Anker F3800 Plus,
S5000 (Bob Vila measured about 86 h on a fridge; sold out), ALLPOWERS R4000, Mango Power E, Oscal PowerMax 3600.
Any of these, or the units in 2b, may be among CNET's 8 unread results.

## 3. Ranking by the page's rule

Formula (page): Wh per fridge hour = rated Wh ÷ CNET hours; hours on a 679 kWh/yr fridge = rated Wh ÷ (Wh per fridge
hour + 20.5); cost per fridge hour = price ÷ those hours. Gate: ≥ 24 h on the 679 fridge and orderable.

| Rank | Unit | Arithmetic | h @679 | Price | $ per fridge hour | Page's cross-check (CNET h × 57 ÷ 77.5) |
|---|---|---|---|---|---|---|
| (0) | F3600 Pro, only if orderable (NBR) | 3,840 ÷ 44.65 = 86.0; 3,840 ÷ 106.5 = 36.1 | 36.1 | $1,699 us.fossibot.com snippet ($1,628 if an Amazon result is it) | 1,699 ÷ 36.1 = **$47.1** ($45.1) | 32.8 h |
| 1 | Jackery HomePower 3000 | 3,072 ÷ 32.05 = 95.9; 3,072 ÷ 116.4 = 26.4 | 26.4 | $1,499 Amazon | 1,499 ÷ 26.4 = **$56.8** | **23.6 h (under 24)** |
| 2 | Jackery HomePower 3600 Plus | 3,584 ÷ 38.58 = 92.9; 3,584 ÷ 113.4 = 31.6 | 31.6 | $1,899 Amazon | 1,899 ÷ 31.6 = **$60.1** | 28.4 h |
| 3 | Anker SOLIX F3000 | 3,072 ÷ 28.97 = 106.0; 3,072 ÷ 126.5 = 24.3 | 24.3 | $2,599.99 Amazon | 2,599.99 ÷ 24.3 = **$107.0** | 21.3 h |
| — | Pecron E3600LFP | 3,072 ÷ 28.15 = 109.1; 3,072 ÷ 129.6 = 23.7 | 23.7 | — | fails the gate | 20.7 h |

The same order holds on plain price ($1,499 < $1,899 < $2,599.99), which is how the page's fit table words it
("the cheapest unit here that stays above 24 h").

Page text that goes stale with any change: the prose still computes the F3000 at Anker's $1,899.99 (= $78) while its
price cell shows Amazon's $2,599.99 (= $107), as the 12-03 fact check already noted; the header says "Pick: HomePower
3600 Plus" while the short answer and fit table name the F3600 Pro.

## 4. Reasoning

The HomePower 3000 beats the 3600 Plus on the rule the page states: $400 cheaper and $56.8 against $60.1 per fridge
hour, both at Jackery's list price on Amazon and both recorded in stock there this morning. The win is narrow and less
safe: its 26.4 h is only 2.4 h over the line, and the page's own stricter scaling (whole runtime × 57 ÷ 77.5) puts it
at 23.6 h, where the 3600 Plus stays at 28.4 h. So the honest wording is "cheapest that clears 24 h by this page's
formula: HomePower 3000; clears it either way: HomePower 3600 Plus". I would name the 3000 as the pick only with
that sentence beside it; if the page keeps a single unqualified "runs 24 hours with room to spare" claim, the 3600
Plus is the one that supports it. Both are the same maker and both earn through Amazon, so RULES.md does not separate
them further. Independent sources: CNET's fridge test itself is the named measurement for both; for the 3600 Plus,
Outdoor Tech Lab (JC Courtland) reports a 19-hour winter outage and 3,537 Wh measured after 25 cycles
(https://www.outdoortechlab.com/jackery-homepower-3600-plus-review/; the review's dates are inconsistent, so treat it
as weak). No second independent review of the HomePower 3000 was read in this pass.

## 5. To verify in a browser

1. https://us.fossibot.com/products/fossibot-f3600-pro — is the F3600 Pro orderable (button text, price, "Fast (3–7
   days), delivery from USA")? Is us.fossibot.com FOSSiBOT's own store? If yes, the pick stays (at that price).
2. https://www.amazon.com/s?k=fossibot+f3600+pro — titles and sellers of B0HBBQN891, B0HRZCPJZZ, B0GXYQW3JL,
   B0HG1LMGQ7: is any the F3600 Pro (3,840 Wh, not the older F3600), sold by FOSSiBOT's storefront, with a delivery date?
3. https://www.amazon.com/dp/B0FFSLG3WZ — HomePower 3000 alone (not a panel bundle), $1,499, "Sold by" (Amazon or
   Jackery's storefront), delivery within 14 days.
4. https://www.amazon.com/dp/B0FM8653F1 — HomePower 3600 Plus alone, $1,899, seller, delivery date.
5. https://www.amazon.com/dp/B0G4W3M398 — SOLIX F3000 $2,599.99: seller and delivery (list price or reseller mark-up?).
6. https://www.cnet.com/home/yard-and-outdoors/lab-data-portable-power-station-how-long-fridge-running-emergency-backup/
   — the 8 results Watt Power Station does not tabulate (model, hours). Any with 3 kWh+ that ships now must be run
   through the table above; the units in 2b are the ones to look for.
7. https://www.pecron.com/products/pecron-e3600lfp-portable-power-station — only if a near-miss row is wanted
   (23.7 h at 679, 25.8 h at 585).

## 6. Uncertain

- The other 8 CNET results. A cheaper orderable unit could be among them (ALLPOWERS R3500 at $1,199 would need
  28.4 h; Growatt HELIOS 3600 at $1,599 would need 27.7 h).
- Whether the F3600 Pro can be bought at us.fossibot.com or Amazon today, and at what price.
- Who sells the two Jackery units on Amazon and when they deliver. Jackery's own store has both sold out as single
  units, so Amazon stock may be thin; amzprice records only price and an in-stock flag.
- All 2b prices and stock are the 12-02 record reads, not re-read today.
- I chose not to read CNET through an archive copy because the site blocks this fetcher.

## Decision after browser reads (2026-12-03, about 23:35 to 00:20 PST)

Pick kept: FOSSiBOT F3600 Pro. The earlier read was of the global store (Coming soon, $1,199); FOSSiBOT's US store us.fossibot.com takes the order at $1,179 as a pre-order, restock expected December 18, 2026. Row now links the US store.
