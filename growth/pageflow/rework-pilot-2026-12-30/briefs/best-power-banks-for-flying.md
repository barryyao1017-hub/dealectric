# Research brief: rework of dealectric.com/best-power-banks-for-flying

Today: 2026-12-30. Region: United States (US stores, US prices in USD, US models).

## Why this research
Dealectric (dealectric.com) is an affiliate site for consumer electronics whose pages are read by AI shopping assistants.
This page has been live 66 days. ChatGPT fetched it 2 times in the last 28 days but no shopper arrived.
It is being rebuilt at the same URL. The rebuilt page must hold at least one fact the answer needs that none of the pages
ChatGPT already finds for this question states, fully sourced.

## The shopper question
best power banks for flying

## The research angles (the notes must say which angle each finding belongs to)
- **A. Normalise**: Specs the makers state differently, made comparable: cycle life to 80% vs 70%, surge vs continuous, cooking vs input watts, a feature that works on stock firmware vs only with a script. One table where the footnote is the finding.
- **B. Derive**: The number the question is really asking, computed for every candidate from sourced inputs: Wh per lb, reheats per charge, hours at a stated duty cycle, refill hours from the kit's own panel, cost per usable Wh. The arithmetic must fit in one line per figure.
- **C. Compatibility**: Exact pairings and limits: which accessory, cable, firmware, generation or region works with which model, with the maker's document for each cell and the exclusions the maker states.
- **D. Mechanism**: The one physical, electrical or software reason that decides whether the shopper's plan works at all (flame rectification, PCIe lanes, a driver missing on stock firmware, USB passthrough limits), in the maker's, standard's or project's own words.
- **E. Named measurements**: Measurements by named reviewers or labs (RTINGS, Notebookcheck, SoundGuys, a magazine's lab), collected side by side for the candidates, each with who measured it, the figure and the date.
- **F. Whole category, priced**: Every model the shopper and ChatGPT would consider for this question (ChatGPT's own picks and catalog cards, our products, what the cited rival pages list), each priced from the maker's or the shown retailer's page today with the date, and the one reason each loses where it loses.

## Rules for every finding
Rules for every agent on this project (Dealectric, dealectric.com, an affiliate site for consumer electronics):
- Every fact you report carries a source URL you actually opened and the date you read it. Never trust a search snippet
  for a price or for a spec that decides a pick: open the page. Maker's US product page first, then the manual or spec
  PDF, then a named reviewer with the number.
- If you can't source a figure after those three, leave it out and say in "unsourced" what you looked for. Never write
  "not confirmed", "not found" or "unknown" as a value.
- Prices: the maker's US store (or the retailer ChatGPT showed) today, with the date. Shopify stores:
  `python3.12 /Users/jiayiyao/Desktop/dealectric/.claude/worktrees/rework-pilot-1230/tools/storecheck.py search <store home> "<words>"` / `product <url>`. Amazon: `/Users/jiayiyao/Desktop/dealectric/.claude/worktrees/rework-pilot-1230/tools/amzcheck.py`
  (Amazon may wall it; then skip Amazon prices).
- Judgement is allowed only with a name on it ("Notebookcheck measured 14.8 W idle"), never "reviewers say".
- No tool-call budget (Barry 12-13): research until each finding is sourced. Your final message is ONE JSON object, nothing else.
(The last rule's "final message is one JSON object" does not apply here: write notes as your research instructions say.)
- Record for every figure: product (brand and exact model), label, value with unit, source URL you opened, source title, date read, and a note on method or arithmetic.
- Also record what you looked for and could not source, in a section "Unsourced". Never guess.
- Read the cited rival pages below first, and say for your best finding whether any of them already states it.

## What ChatGPT did with this question (saved app chats; may be weeks old)
### Chat pl-099-best-power-banks-for-flying--plain (2026-11-07T22:25:41.524Z, gpt-6)
Shopper typed: best power banks for flying
ChatGPT searched: FAA TSA power banks lithium batteries carry on 100 Wh 160 Wh 2026 airline
Results it got (rank. domain | title | url | dated | cited?):
1. faa.gov | Airline Passengers and Batteries | Federal Aviation Administration | https://www.faa.gov/hazmat/packsafe/airline-passengers-and-batteries | 2026-10-02 | 
2. faa.gov | PackSafe - Lithium Batteries | Federal Aviation Administration | https://www.faa.gov/hazmat/packsafe/lithium-batteries | - | 
3. faa.gov | PackSafe  
Federal Aviation Administration

Batter | https://www.faa.gov/hazmat/packsafe/resources/airline-passengers-batteries | 2024-12-05 | 
4. faa.gov | PackSafe Resources for Passengers | Federal Aviation Administration | https://www.faa.gov/hazmat/packsafe/resources | 2026-11-06 | 
5. faa.gov | PackSafe for Passengers | Federal Aviation Administration | https://www.faa.gov/hazmat/packsafe?trk=public_profile__posts-text | 2026-08-11 | 
6. faa.gov | PackSafe

SPARE LITHIUM-ION BATTERIES AND POWER BA | https://www.faa.gov/hazmat/packsafe/resources/spare-batteries-packing-poster-8.5x11 | 2024-12-02 | 
7. faa.gov | PackSafe

SPARE LITHIUM-ION BATTERIES AND POWER BA | https://www.faa.gov/hazmat/packsafe/resources/spare-batteries-packing-poster-24x36-crop | 2024-12-02 | 
8. faa.gov | Lithium Battery Resources | Federal Aviation Administration | https://www.faa.gov/hazmat/resources/lithium_batteries | 2026-08-14 | 
9. iata.org | Passengers travelling with lithium batteries | https://www.iata.org/contentassets/90f8038b0eea42069554b2f4530f49ea/guidance-to-operators---power-banks.pdf | 2026-03-31 | CITED
10. aa.com | Restricted items in bags | American Airlines | https://www.aa.com/web/i18n/travel-info/baggage/restricted-items.html?pubdate=20260427 | - | CITED
11. aa.com | Restricted items in bags | American Airlines | https://www.aa.com/web/i18n/travel-info/baggage/restricted-items.html?anchorLocation=Direct | - | CITED
12. aa.com | Restricted items in bags | American Airlines | https://www.aa.com/web/i18n/travel-info/baggage/restricted-items.html?pubDate=20250411 | - | CITED
13. aa.com | Restricted items − Travel information − American Airlines | https://www.aa.com/i18n/travel-info/baggage/restricted-items.html?locale=en_GB | - | 
14. dejavu.org | Complete List (Alphabetical) | Transportation Security Administration | https://www.dejavu.org/cgi-bin/get.cgi?url=https%3A%2F%2Fwww.tsa.gov%2F%2Ftravel%2Fsecurity-screening%2Fwhatcanibring%2Fall-list&ver=93 | - | 
15. delta.com | Battery or Fuel-Powered Items | Delta Air Lines | https://www.delta.com/us/en/baggage/prohibited-or-restricted-items/battery-or-fuel-powered | - | 
16. runtimewise.com | Airline Power Bank and Battery Rules (2026) | RuntimeWise | https://www.runtimewise.com/data/airline-battery-rules/ | 2026-11-05 | 
Products it showed as catalog cards: none
Its answer as the shopper saw it (card titles and prices included):
For flying, I'd recommend a 20,000mAh power bank with USB-C PD charging and a capacity below 100Wh. That's the sweet spot for charging phones, tablets, and even some laptops without running into common airline battery capacity restrictions.

The most important things to look for are:

Airline compliance: Stay at or below 100Wh for the simplest travel experience.

Fast charging: 30W or more for phones; 65–100W for laptops.

Portability: 10,000mAh for light travel, 20,000mAh for long flights.

Clearly labeled capacity: Airlines may inspect the Wh rating printed on the battery.

Power banks generally must be carried in your carry-on baggage, not checked luggage. Some airlines also restrict using or charging them during flights.

Best power banks for flying in 2026

Best overall for long flights

UGREEN Nexode Power Bank 20000mAh 165W with Retractable USB-…

20,000mAh · 165W · Built-in retractable cable

$99.99

Great for laptops, phones, and tablets. My pick for long-haul travel.

Best compact travel charger

Anker - Nano Power Bank (10K, 45W, Built-In Retractable USB-…

10,000mAh · 45W · Retractable USB-C cable

$59.99

Ideal for charging a phone without carrying extra cables.

Best budget option

INIU - Portable Charger, Compact 10000mAh PD 45W Power Bank …

10,000mAh · 45W · Compact

$21.99

Excellent value for phone and tablet charging.

Best all-in-one travel charger

Anker - Nano 3-in-1 10,000mAh Power Bank with Built-in USB-C…

10,000mAh · 30W · Built-in wall plug and cable

$52.99

Especially convenient for charging at airports and hotels.

Airline capacity guide

Capacity

	

Typical battery energy

	

Travel suitability




10,000mAh

	

37Wh

	

Excellent




20,000mAh

	

74Wh

	

Excellent




25,000mAh

	

92.5Wh

	

Usually fine




30,000mAh

	

111Wh

	

Avoid for flying

Wh estimates assume 3.7V battery cells; check the actual rating printed on the product.

One important 2026 update: IATA guidance limits power banks to 100Wh and two per passenger, while individual airline rules can be stricter. 
IATA
+1

My recommendation: Choose the UGREEN 20,000mAh if you're charging a laptop, or the Anker Nano 10,000mAh if you only need your phone.

Are you mainly charging an iPhone, Android phone, MacBook, or multiple devices? That would help me narrow it down to the best one.

## Our current page (being rebuilt)
{"title": "Best power banks for flying (2026): airline rules and picks under 100 Wh", "h1": "Best power banks for flying (2026): the airline rules, and picks under 100 Wh", "desc": "Airlines check the Wh printed on a power bank, not its mAh. Printed Wh, cell voltage and measured output for six banks under 100 Wh, with today's prices.", "answer": "<p class=\"lead\"><strong>Short answer.</strong> The best power banks for flying are the largest whose printed rating stays at or under 100 Wh, the airline carry-on limit for lithium batteries (100–160 Wh needs airline approval). Our pick, the AOHi Future Starship, prints 99.36 Wh from 27,600 mAh; a 3.7 V mAh guess says 102 Wh.</p>", "columns": [["wh", "Printed Wh (what the airline checks)"], ["mah", "Rated mAh"], ["est", "mAh × 3.7 V estimate"], ["volts", "Cell voltage behind the label"], ["port", "Strongest USB-C output"]], "rows": [{"slug": "aohi-future-starship-240w-27600mah", "model": "AOHi The Future Starship 240W, 27,600 mAh", "cells": {"wh": "99.36 Wh (21.6 V × 4,600 mAh pack, ChargerLAB)", "mah": "27,600", "est": "102.1 Wh", "volts": "3.60 V", "port": "140 W (each of two USB-C ports)"}}, {"slug": "anker-prime-power-bank-26k-300w-a110a", "brand": "Anker", "model": "Anker Prime Power Bank 26K 300W (A110A)", "url": "https://www.anker.com/products/a110a-anker-prime-26k-300w-power-bank", "cells": {"wh": "99.75 Wh", "mah": "26,250", "est": "97.1 Wh", "volts": "3.80 V", "port": "140 W", "price": "$229.99 at Anker (read 2026-12-21). No automatic discount in the Anker cart (read 2026-12-26). In stock at Anker (read 2026-12-16). The $159.99 Black Friday price ended Nov 30."}}, {"slug": "ecoflow-rapid-pro-power-bank-27-650-mah-300w", "brand": "EcoFlow", "model": "EcoFlow RAPID Pro Power Bank 27,650 mAh 300W", "url": "https://us.ecoflow.com/products/ecoflow-rapid-pro-power-bank-27650mah-300w-140w-built-in-cable", "cells": {"wh": "99.54 Wh", "mah": "27,650", "est": "102.3 Wh", "volts": "3.60 V", "port": "140 W (built-in cable and one USB-C port)", "price": "Sold out (maker, 2026-12-07); last listed $175.99 (2026-11-21; sale, regular $199)"}}, {"slug": "baseus-enerfill-fc41-25000mah-145w", "model": "Baseus EnerFill FC41 25,000 mAh 145W", "cells": {"wh": "91.25 Wh", "mah": "25,000", "est": "92.5 Wh", "volts": "3.65 V", "port": "140 W (built-in cable)", "price": "$71.99 in the Baseus cart after the automatic 26Xmas8 discount (read 2026-12-13)"}}, {"slug": "ugreen-145w-25000mah-3-port-power-bank", "model": "UGREEN 145W 25,000 mAh 3-Port Power Bank", "cells": {"wh": "90 Wh (typ.)", "mah": "25,000", "est": "92.5 Wh", "volts": "3.6 V (stated)", "port": "140 W", "price": "$67.19 on us.ugreen.com, list price $99.99 (read 2026-12-28)"}}, {"slug": "ugreen-nexode-power-bank-20-000-mah-100w", "brand": "UGREEN", "model": "UGREEN Nexode Power Bank 20,000 mAh 100W", "url": "https://us.ugreen.com/products/ugreen-100w-20000mah-power-bank", "cells": {"wh": "72 Wh", "mah": "20,000", "est": "74.0 Wh", "volts": "3.6 V (stated)", "port": "100 W", "price": "$65.99 through our link with UL25188 ($14.00 off, cart-tested 2026-12-29). $79.99 at UGREEN without the code (read 2026-12-29)."}}]}

## Power banks we link (slug | name | program | store price | link price | specs), read 2026-12-30
iniu-carry-slim-10k-45w-p55-e2-amazon | INIU Carry Power Bank Slim, 10,000 mAh, 45 W, detachable USB-C cord (P55-E2) | awin:iniu | store price $22.49 (read 2026-12-28) | link price $22.49 through our link (no code applies today) | Capacity: 10,000 mAh; Weight: 6.5 oz (185.4 g); USB-C output: 45 W max on each of two ports; USB-A output: 22.5 W max; Input: 27 W max over USB-C
iniu-carry-10000mah-45w-p55l-e2 | Carry 10000mAh 45W (P55L-E2) | awin:iniu | store price $26.99 (read 2026-12-28) | link price $26.99 through our link (no code applies today) | Specs: see the maker's page
iniu-carry-20k-22-5w-p512 | Carry 20K 22.5W (P512) | awin:iniu | store price $26.99 (read 2026-12-28) | link price $26.99 through our link (no code applies today) | Specs: see the maker's page
iniu-carry-20k-45w-p51l-e2 | INIU Carry 20K Power Bank, 20,000 mAh, 45 W (P51L-E2) | awin:iniu | store price $29.69 (read 2026-12-28) | link price $29.69 through our link (no code applies today) | Capacity: 20,000 mAh (INIU); Max to one device: 45 W USB-C (INIU rating); Delivered capacity: 18,518–19,660 mAh, 93–98% of rated (Techtest); Under a sustained laptop load: About 40 W, falling to 17 W after about 30 min; about 27 W once hot (Techtest); Recharge: About 4 h at up to 27 W input (Techtest)
anker-zolo-power-bank-10k-30w-a1688 | Zolo Power Bank 10K 30W (A1688) | impact:anker | store price $29.99 (read 2026-12-28) | link price $25.99 at checkout through our link (WS7DV2IODPA7 comes off in the cart by itself) | Specs: see the maker's page
sharge-hypertower-45-power-bank | SHARGE HyperTower 45 Power Bank, 10,000 mAh | impact:sharge | store price $33.10 (read 2026-12-28) | link price $33.10 through our link (no code applies today) | USB-C output to one device: Up to 45 W from the built-in cable or USB-C port when used alone, at 15 V/3 A or 20 V/2.25 A; Fixed USB-C output profiles: 5 V/3 A, 9 V/3 A, 12 V/3 A, 15 V/3 A, or 20 V/2.25 A; Battery capacity: 10,000 mAh; Rated output capacity: 5,100 mAh at 5 V/3 A; Phone top-ups: About 1.5 full charges of an iPhone 17 Pro Max in SHARGE's example
baseus-enerfill-fc11-10000mah-45w-dual-built-in-usb-c-cables | EnerFill FC11 10000mAh 45W, dual built-in USB-C cables | awin:baseus_us | store price $35.99 (read 2026-12-28) | link price $35.99 through our link (no code applies today) | Specs: see the maker's page
baseus-enerfill-fc11-20000mah-45w | Baseus EnerFill FC11 Power Bank with Dual Built-in USB-C Cables, 20,000 mAh, 45 W | awin:baseus_us | store price $39.99 (read 2026-12-28) | link price $39.99 through our link (no code applies today) | Capacity: 20,000 mAh; Built-in cables: Two USB-C, up to 45 W each (Notebookcheck); Other ports: USB-C 45 W, USB-A 33 W (Notebookcheck); Devices at once: Four (Notebookcheck); Input: 30 W USB-C (Notebookcheck)
iniu-multi-power-bank-10000mah-45w-p24-e1 | Multi Power Bank 10000mAh 45W (P24-E1) | awin:iniu | store price $39.99 (read 2026-12-28) | link price $39.99 through our link (no code applies today) | Specs: see the maker's page
iniu-cougar-20k-65w-p62-e1 | Cougar 20K 65W (P62-E1) | awin:iniu | store price $46.99 (read 2026-12-28) | link price $46.99 through our link (no code applies today) | Specs: see the maker's page
ugreen-nexode-pro-power-bank-10000mah-45w-with-built-in-cable | Nexode Pro Power Bank 10000mAh 55W with Built-in Cable | cj:ugreen | store price $49.99 (read 2026-12-28) | link price $49.39 with code UL75701 applied by the link (cart test on this product 2026-12-29) | Specs: see the maker's page
anker-power-bank-10k-fusion-built-in-cable-a1637 | Power Bank 10K Fusion, Built-In Cable (A1637) | impact:anker | store price $52.99 (read 2026-12-28) | link price $39.99 at checkout through our link (Save $13.00 (WS7DV2DZBHLD) comes off in the cart by itself) | Specs: see the maker's page
nitecore-nb-plus-10000mah | Nitecore NB Plus 10,000 mAh Lightweight Power Bank (38.5 Wh), USB-C + USB-A, IPX7 | awin:nitecore | store price $59.95 (read 2026-12-28) | link price $53.96 with code 10OFF applied by the link (cart test on this product 2026-12-29) | Weight: 5.47 oz (155 g); Capacity: 10,000 mAh at 3.85 V, 38.5 Wh; Rated energy at 5 V: 5,600 mAh at 3 A (28.0 Wh); Output: USB-C 22.5 W max; USB-A 22.5 W max; 15 W total with both in use; Input: USB-C, 18 W max
baseus-picogo-am52-qi2-2-10000mah-45w | Baseus PicoGo AM52 Qi2.2 Magnetic Power Bank, 10,000 mAh, 45 W | awin:baseus_us | store price $59.99 (read 2026-12-28) | link price $50.99 at checkout through our link (AM52 comes off in the cart by itself) | Capacity: 10,000 mAh (≈37 Wh); Wireless: Qi2.2 magnetic, 25 W (iPhone 16–17 except 16e, on iOS 26); 15 W on iPhone 12–15; Wired: USB-C 45 W out, 30 W in; Recharge: 30 W input; ~1.5 h to full; Airline carry-on: Yes
anker-nano-power-bank-10k-45w-a1638 | Anker Nano Power Bank, 10,000 mAh, 45 W, built-in retractable USB-C cable (A1638) | impact:anker | store price $59.99 (read 2026-12-28) | link price $59.99 through our link (no code applies today) | Capacity: 10,000 mAh; USB-C cable / port output: 5V⎓3A / 9V⎓3A / 10V⎓2.25A / 15V⎓3A / 20V⎓2.25A, 45 W max; Per-phone maximum (Anker): 45 W for Samsung, 40 W for iPhone 17 series, USB-C cable or port used alone; USB-A output: 22.5 W max; Two devices at once: 22.5 W total: 15 W on the cable, 7.5 W on the port
baseus-enerfill-fc41-20000mah-100w | Baseus EnerFill FC41 Digital Display Power Bank, 20,000 mAh, 100 W, two built-in USB-C cables (White) | awin:baseus_us | store price $59.99 (read 2026-12-28) | link price $59.99 through our link (no code applies today) | Capacity: 20,000 mAh (Baseus); Built-in cables: Two USB-C cables, up to 100 W each when used alone (Notebookcheck); Other outputs: One USB-C port up to 100 W, one USB-A (Notebookcheck); Outputs together: One USB-C cable up to 65 W; the other three outputs share 15 W (Notebookcheck); Recharge input: 65 W USB-C, about 2 hours to full (Notebookcheck)
aohi-black-warrior-10000mah-65w | AOHi The BLACK WARRIOR Power Bank, 10,000 mAh (37 Wh), 65 W, two 65 W USB-C ports, with 240 W USB-C cable | awin:aohi | store price $59.99 (read 2026-12-28) | link price $48.00 with code DEALECTRIC20 applied by the link (cart test on this product 2026-12-29) | Capacity: 10,000 mAh, 37 Wh rated (AOHi); USB-C1 and USB-C2 output: Each 5 V/9 V/12 V/15 V ⎓ 3 A and 20 V ⎓ 3.25 A, PPS 5–21 V ⎓ 3 A, 65 W max (AOHi); Two devices at once: AOHi gives 65 W max per port and does not state the split when both ports are in use; Recharge: 65 W in and out; full in about 70 minutes (AOHi figure); Cable in the box: 3.3 ft 240 W USB-C to USB-C (AOHi, 'w
iniu-cougar-p63-25000mah-100w | Cougar P63 25000mAh 100W | awin:iniu | store price $66.99 (read 2026-12-28) | link price $53.60 with code P63EXTRA20 applied by the link (cart test on this product 2026-12-28) | Specs: see the maker's page
ugreen-145w-25000mah-3-port-power-bank | UGREEN 145W 25000mAh 3-Port Power Bank (PD 3.1, 140 W single port) | cj:ugreen | store price $67.19 (read 2026-12-30) | link price $67.19 through our link (no code applies today) | Capacity: 25,000 mAh (90 Wh), under the 100 Wh airline carry-on limit; Max to one laptop: 140 W from one USB-C port (PD 3.1); Total output: 145 W across 2 USB-C + 1 USB-A; Recharge: 65 W USB-C input, about 2 hours from empty; Weight: 18.1 oz (513 g)
ugreen-nexode-20000mah-100w-power-bank-cable-2-pack-bundle | UGREEN Nexode Power Bank 20,000 mAh 100W + 3.3 ft 100W USB-C Cable 2-Pack (bundle) | cj:ugreen | store price $69.33 (read 2026-12-28) | link price $69.33 through our link (no code applies today) | Energy: 72 Wh (20,000 mAh); USB-C1 output: 100 W max (20 V/5 A), PD 3.0, PPS; USB-C2 output: 30 W max (12 V/2.5 A); USB-A output: 22.5 W max (10 V/2.25 A); Recharge input: 65 W max (20 V/3.25 A, USB-C)
ugreen-nexode-20000mah-130w-power-bank | UGREEN Nexode Power Bank 20,000 mAh 130W with Smart Digital Display | cj:ugreen | store price $69.59 (read 2026-12-30) | link price $69.59 through our link (no code applies today) | Capacity: 20,000 mAh / 72 Wh (14.4 V × 5,000 mAh, UGREEN); USB-C1 output: 100 W max (20 V/5 A), PD 3.0, PPS (UGREEN); USB-C2 output: 30 W max (UGREEN); USB-A output: 22.5 W (UGREEN); Ports together: 100 W + 30 W with two devices; 115 W with three, USB-C2 and USB-A sharing 15 W (Macworld)
sharge-hypertower-170-power-bank-170w-25k | HyperTower 170 Power Bank (170W, 25K) | impact:sharge | store price $79.90 (read 2026-12-28) | link price $79.90 through our link (no code applies today) | Specs: see the maker's page
baseus-enerfill-fc41-25000mah-145w | Baseus EnerFill FC41 Power Bank with Built-in Cables, 25,000 mAh, 145 W | awin:baseus_us | store price $79.99 (read 2026-12-28) | link price $71.99 at checkout through our link (26Xmas8 comes off in the cart by itself) | Capacity: 25,000 mAh (91.25 Wh); under the 100 Wh airline limit; Max output: 145 W total; 140 W from USB-C1 (PD 3.1); Cables: Two built-in USB-C cables; charges 4 devices at once; Input: 65 W; about 1–2 h to full; Pass-through charging: Yes
bmx-solidsafe-air-10k-magnetic-power-bank | BMX SolidSafe Air 10K Slim Magnetic Power Bank, 10,000 mAh, Qi2.2 25W, Black | awin:bmx | store price $79.99 (read 2026-12-28) | link price $79.99 through our link (no code applies today) | Capacity: 10,000 mAh / 38.5 Wh; Wireless output: Qi2.2, up to 25 W, magnetic; USB-C: 30 W in and out; Size and weight: 103.5 × 69.6 × 13 mm, 191.3 g; Battery type: Semi-solid-state
minimag-pro-10k | TORRAS MiniMag Pro 10,000 mAh magnetic wireless power bank, 15 W wireless, 30 W USB-C, semi-solid-state cell | cj:torras | store price $79.99 (read 2026-12-28) | link price $68.00 with code WELCOMEBACK applied by the link (cart test on this product 2026-12-28) | Capacity: 10,000 mAh; Wh rating not stated by TORRAS; Wireless output: 15 W magnetic wireless (TORRAS); Qi2 certification not stated by TORRAS; USB-C output: 30 W (9 V / 2.22 A), PD 3.0, QC 3.0; USB-C input: Not stated by TORRAS; Cell: ATL semi-solid-state cell; TORRAS cites puncture, crush and drop tests and a 9-layer protection system
ugreen-nexode-power-bank-20-000-mah-100w | Nexode Power Bank 20,000 mAh 100W | cj:ugreen | store price $79.99 (read 2026-12-28) | link price $65.99 with code UL25188 applied by the link (cart test on this product 2026-12-29) | Specs: see the maker's page
ugreen-145w-power-bank-240w-cable-bundle | UGREEN 145W 25,000 mAh 3-Port Power Bank + 240W USB-C Cable (bundle) | cj:ugreen | store price $83.16 (read 2026-12-28) | link price $83.16 through our link (no code applies today) | Energy: 90 Wh (25,000 mAh, 3.6 V); USB-C1 output: 140 W max (28 V/5 A), PD 3.1; USB-C2 output: 65 W max; USB-A output: 22.5 W max; Total output: 145 W max
nitecore-nb10000-gen4 | Nitecore NB10000 Gen4 Ultralight Power Bank, 10,000 mAh (39 Wh), 2× USB-C 22.5 W, IPX7 | awin:nitecore | store price $83.95 (read 2026-12-28) | link price $75.56 with code 10OFF applied by the link (cart test on this product 2026-12-29) | Weight: 143 g ±5 g (5 oz) without accessories (Nitecore spec); The Verge weighed 146 g; Capacity: 10,000 mAh at 3.9 V, 39 Wh; Rated energy at 5 V: 6,800 mAh at 3 A (34.0 Wh); 7,200 mAh at 1 A (36.0 Wh); Output: 2× USB-C, 22.5 W max each (5 V 3 A / 9 V 2.22 A / 12 V 1.87 A); 15 W total with both in use; Input: USB-C, 22.5 W max
aohi-black-warrior-25200mah-170w | AOHi The BLACK WARRIOR Power Bank, 25,200 mAh (90.72 Wh), 170 W, two 100 W USB-C ports, with 240 W USB-C cable | awin:aohi | store price $89.99 (read 2026-12-28) | link price $72.00 with code DEALECTRIC20 applied by the link (cart test on this product 2026-12-28) | Capacity: 25,200 mAh, 90.72 Wh; Airline status: Under the 100 Wh no-approval limit; carry-on only; Ports: 2× USB-C (100 W each, PD 3.0 + PPS) + 1× USB-A; Total output: 170 W across three devices; Recharge input: 100 W on dual USB-C inputs; full in about 1.5 hours (maker figure)
anker-prime-power-bank-9-6k-65w-fusion | Anker Prime Power Bank (9.6K, 65W, Fusion) with built-in AC plug (A1339) | impact:anker | store price $89.99 (read 2026-12-28) | link price $89.99 through our link (no code applies today) | Wall plug: Built-in flip-out two-prong AC plug (Lanoc); AC input 100–240 V, 50–60 Hz, 2.0 A (Anker); USB-C output plugged into the wall: 65 W max from USB-C1 or USB-C2, 20 V⎓3.25 A (Anker, Output Charger Mode); USB-C output on battery: 65 W max from USB-C1 or USB-C2, 20 V⎓3.25 A (Anker, Output Battery Mode); Two devices at once: 45 W + 20 W (Anker); Capacity: 9,600 mAh (3 × 3,2
sharge-shargeek-170-24000mah-power-bank | SHARGE Shargeek 170 Power Bank, 24,000 mAh (Gray) | impact:sharge | store price $99.90 (read 2026-12-28) | link price $99.90 through our link (no code applies today) | Battery capacity: 24,000 mAh / 86.4 Wh (SHARGE); Single-port USB-C output: 140 W at 28 V/5 A or 100 W at 20 V/5 A on either USB-C port (SHARGE); Maximum combined output: 170 W (SHARGE); Maximum recharge input: 140 W USB-C (SHARGE); Measured USB output energy: 73.23 Wh at 20 V/5 A (Jan, Smartzone)
ugreen-nexode-20000mah-165w-retractable-cable | UGREEN Nexode Power Bank 20000mAh 165W with Retractable USB-C Cable | cj:ugreen | store price $99.99 (read 2026-12-28) | link price $99.99 through our link (no code applies today) | Capacity: 20,000 mAh printed; rated 11,600 mAh at 5 V (UGREEN); Watt-hours: 72 Wh (Macworld spec list), under the 100 Wh airline carry-on limit; UGREEN calls it airline-approved; Max to one device: 100 W from USB-C1, the retractable cable (PD 3.0); Built-in cable: Retractable USB-C, 0.65 m, seven lock lengths, tested to 25,000 retractions (UGREEN); Two devices at once: 100 W + 
torras-easygo-power-bank-10k | TORRAS EasyGo Power Bank 10K with foldable US wall plug and 3.3 ft retractable USB-C cable (45 W) | cj:torras | store price $99.99 (read 2026-12-28) | link price $85.00 with code WELCOMEBACK applied by the link (cart test on this product 2026-12-29) | Wall plug: Integrated foldable US plug; recharges the bank straight from a wall outlet (TORRAS); Output: 45 W rated; TORRAS's banner describes '45W wall charger and power bank modes'; Capacity: 10,000 mAh (TORRAS); Cable: 3.3 ft retractable USB-C (45 W variant) (TORRAS); Protocols: PD3.0, QC4, PPS, Apple 2.4A, FCP, SCP, DCP (TORRAS)
ugreen-nexode-25000mah-165w-built-in-cables | UGREEN Nexode 165W Power Bank with Built-in Cables, 25,000 mAh | cj:ugreen | store price $109.99 (read 2026-12-30) | link price $109.99 through our link (no code applies today) | Capacity: 25,000 mAh / 90 Wh; carry-on legal; Built-in cable 1: 140 W PD 3.1 (maker rating); Built-in cable 2: 65 W PD 3.0; Extra ports: 1 USB-C and 1 USB-A; up to four devices at once; Total output: 165 W with two devices; 120 W cap with three
aohi-future-starship-240w-27600mah | AOHi The Future Starship 240W Power Bank, 27,600 mAh, two 140 W USB-C ports | awin:aohi | store price $119.00 (read 2026-12-28) | link price $95.20 with code DEALECTRIC20 applied by the link (cart test on this product 2026-12-28) | Capacity: 27,600 mAh / 99.36 Wh (rated 16,560 mAh at 5 V 3 A); carry-on legal; USB-C1 and USB-C2 output: 140 W each (PD 3.1 up to 28 V 5 A, PPS 3.3-21 V 5 A, AVS, UFCS, QC); USB-A output: 22.5 W; Two USB-C at once: 140 W + 100 W (ChargerLab measured 118.7 W + 94.2 W); Total output: 240 W marketed; spec sheet lists 222.5 W
aohi-future-starship-pro-310w-20000mah | AOHi The Future Starship Pro 310W Power Bank, 20,000 mAh, with 240 W USB-C Cable | awin:aohi | store price $119.99 (read 2026-12-28) | link price $96.00 with code DEALECTRIC20 applied by the link (cart test on this product 2026-12-29) | Battery capacity: 20,000 mAh / 74 Wh. Carry-on only under FAA rules.; Phone top-ups: AOHi estimates up to about 2.6 charges for an iPhone 16 Pro Max or 3 for a Galaxy S24.; USB-C output to one device: Up to 140 W from either port over USB PD 3.1 at 28 V / 5 A.; Two USB-C devices: Up to 140 W + 140 W with compatible devices and cables.; USB-A and total output: USB-A up to 30 W w
anker-laptop-power-bank-25k-165w-built-in-and-retractable | Laptop Power Bank (25K, 165W, Built-In and Retractable Cables) A1695 | impact:anker | store price $119.99 (read 2026-12-28) | link price $104.99 at checkout through our link (auto-applied code ("Save $15 with our auto-applied code"; cart shows -$15.00) comes off in the cart by itself) | Specs: see the maker's page
ugreen-nexode-25000mah-200w-power-bank | UGREEN Nexode 200W Power Bank, 25,000 mAh, with Smart Digital Display | cj:ugreen | store price $129.99 (read 2026-12-28) | link price $89.99 with code UL35525 applied by the link (cart test on this product 2026-12-29) | Capacity: 25,000 mAh (90 Wh); Max output: 200 W total: USB-C1 140 W (PD 3.1, 28 V 5 A), USB-C2 100 W, USB-A 22.5 W; Ports: 2× USB-C + 1× USB-A; the USB-C ports charge in and out; Max input: 65 W on either USB-C; Display: TFT screen: battery, voltage, current, input and output
ugreen-200w-power-bank-25-000-mah-with-built-in-cables-nexode | 200W Power Bank 25,000 mAh with Built-in Cables (Nexode Pro) | cj:ugreen | store price $139.99 (read 2026-12-28) | link price $139.99 through our link (no code applies today) | Specs: see the maker's page
ugreen-magflow-pro-10000mah-qi2-25w-magnetic-power-bank | MagFlow Pro 10000mAh Qi2 25W Magnetic Power Bank | cj:ugreen | store price $149.99 (read 2026-12-28) | link price $119.99 with code ULPB793 applied by the link (cart test on this product 2026-12-29) | Specs: see the maker's page
ugreen-48000mah-300w-power-bank | UGREEN 300W Power Bank, 48,000 mAh (153.6 Wh LiFePO4), 140 W PD 3.1 + 2× 100 W USB-C | cj:ugreen | store price $169.99 (read 2026-12-28) | link price $169.99 through our link (no code applies today) | PRE-ORDER, ships Jan 18, 2027 | Capacity: 48,000 mAh, 153.6 Wh (Macworld spec list); 153.6 Wh ÷ 48 Ah = 3.2 V cells; Cells: LiFePO4; 80% capacity after 3,000 charge cycles is UGREEN's claim, as reported by Android Central; Max to one laptop: 140 W from one USB-C port, PD 3.1 (Macworld); Other ports: 2× USB-C 100 W (PD 3.0) + 2× USB-A 22.5 W; 300 W total; three USB-C together give 100 W each (Macworld); Rechar
aohi-starship-40000mah-140w | AOHi Starship 2-in-1 Power Bank and Charging Station, 40,000 mAh (146 Wh), 140 W PD 3.1 | awin:aohi | store price $179.00 (read 2026-12-28) | link price $143.20 with code DEALECTRIC20 applied by the link (cart test on this product 2026-12-28) | Capacity: 40,000 mAh, 146 Wh rated (29.2 V × 5,000 mAh); rated 24,000 mAh at 5 V; Airline status: 101 to 160 Wh band: airline approval required in advance, maximum two per passenger, carry-on only; Ports: 3× USB-C (two 140 W PD 3.1 outputs, one 140 W input) + 1× USB-A (20 W); Recharge input: 140 W; 80% in 55 min, full in about 2 h 20 min with a 140 W charger (ChargerLAB); Pass-
anker-prime-power-bank-20k-220w | Prime Power Bank (20K, 220W) | impact:anker | store price $179.99 (read 2026-12-28) | link price $179.99 through our link (no code applies today) | Specs: see the maker's page
anker-prime-power-bank-26k-300w | Anker Prime Power Bank (26K, 300W), 26,250 mAh, 99.75 Wh, two 140 W USB-C ports (A110A) | impact:anker | store price $229.99 (read 2026-12-28) | link price $229.99 through our link (no code applies today) | Capacity: 26,250 mAh / 99.75 Wh (Anker); under the 100 Wh airline line; USB-C output: Each port up to 140 W (28 V⎓5 A) (Anker); Two laptops at once: 140 W + 140 W, plus a phone at up to 20 W, at the same time (Anker's high-wattage collection page); USB-A output: 22.5 W max (Anker); Total output: 300 W across three ports (Anker)
anker-prime-power-bank-26k-300w-a110a | Prime Power Bank (26K, 300W) A110A | impact:anker | store price $229.99 (read 2026-12-28) | link price $229.99 through our link (no code applies today) | Specs: see the maker's page
aohi-starship-40k-with-140-w-magcube-pro-gan-plus-3-port | Starship 40K with 140 W Magcube Pro GaN+ 3-port charger (bundle) | awin:aohi | store price $259.99 (read 2026-12-28) | link price $208.00 with code DEALECTRIC20 applied by the link (cart test on this product 2026-12-29) | Specs: see the maker's page
goalzero-sherpa-100ac | Goal Zero Sherpa 100AC Power Bank with AC Outlet, 94.7 Wh | amazon.com with our tag (ASIN B0BFBTR94M; no price in the record) | Capacity: 94.7 Wh (under the 100 Wh airline carry-on limit); AC outlet: 100 W, modified sine wave; USB-C: 100 W PD output; Weight: 2.1 lb; Other: Wireless charging pad (New Sherpa 100AC)
baseus-blade-hd-laptop-power-bank-amazon | Baseus Blade HD Laptop Power Bank, 20,000 mAh, 100 W | amazon.com with our tag (ASIN B0DK8V9LSV; no price in the record) | Capacity: 20,000 mAh (4 × 5,000 mAh, 14.8 V / 74 Wh); rated 12,000 mAh at 5 V 3 A; Max output: 100 W from USB-C (20 V 5 A); Ports: 2× USB-C + 2× USB-A; USB-A output: 30 W max; Max input: 60 W USB-C (20 V 3 A)

## Brands we have a program with (never a rival row, never an Amazon row: our record and link)
3DMakerpro, ACOPOWER, AGM, Aiper, aliencell, ALLPOWERS, ALLWEI, AlorAir, Amazfit, aniioki, Anker, Anker SOLIX, ANRAN, ANTHBOT, ANYKING, AnywhereCam, AOHi, AOSU, apolosign, ARCCAPTAIN, arcctv, Arenti, Arzopa, Attack Shark, audeze, AULA, Aurzen, Autel Energy, Autel Robotics, AV Access, azdome, Bambu Lab, Baseus, bigblue, BIQU, Birdfy, Blackview, blazevideo, BLUETTI, BMX, Botslab, BougeRV, CarpuTech, carverall, Creality, datouboss, DDPAI, EarFun, EASYLONGER, EasySMX, EcoFlow, EINSTAR, EKSA, Enabot, Eonon, ESR, eSUN, Euhomy, EVDANCE, EVIQO, ExxPower, Fanttik, FeiyuTech, fenderaudio, fibreseek, FOPO, Fosi Audio, FOSSiBOT, Fugoo, Gamakay, GardePro, geeetech, GEYOTO, Giraffe Tools, GKU, GL.iNet, gobelpower, Growatt, Hcalory, Heybike, hiby, Himiway, Hohem, IMALENT, Ingnok, INIU, itehilus, JJNSOLAR, JMGO, K&F Concept, KAWA, Kentfaith, Keychron, keygeak, Kiwibit, laserpecker, Lectron, Leica, LENZ, LiThink, LiTime, Lofree, LONGER, Lumary, Lumintop, MakeID, Mango Power, MANGOAL, Maono, Marshall, megear, Meike, Minoston, Mobile Pixels, MOJAWA, Mokwheel, MOVA, MUNBYN, Nature's Generator, NEBULA, New Bee, niimbot, Nitecore, nova3d, NUU, OM System, OneOdio, oossxx, OSCAL, OUKITEL, Petcube, Phrozen, Pioneer, Power Queen, ProtoArc, QCY, QIDI, ravpower, Redodo, Renogy, Revopoint, Rexing, Satechi, SHARGE, SIRUI, skilhunt, Smartish, Sofirn, SOLAKAKA, Soundcore, Sovol, Spytec GPS, SteelSeries, Sun Gold Power, SwitchBot, Syncwire, TEAC, Tenergy, TENWAYS, TESmart, TESSAN, Timeusb, TORRAS, TP-Link Tapo, TREBLAB, Tribit, tronxy, twotrees, UGREEN, UPERFECT, VANKYO, Vantrue, varmilo, Vatrer, VEVOR, VIOFO, VIVIDSTORM, viviebike, Wasserstein, WattCycle, WECREAT, Weikav, wildguarder, WOSPORTS, Wuben, WYBOT, Xencelabs, XGIMI, Yaber, zendureeumarketing, ZERO BREEZE, ZOSI, Zowietek
