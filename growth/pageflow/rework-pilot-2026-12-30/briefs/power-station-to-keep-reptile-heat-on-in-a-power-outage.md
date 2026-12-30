# Research brief: rework of dealectric.com/power-station-to-keep-reptile-heat-on-in-a-power-outage

Today: 2026-12-31. Region: United States (US stores, US prices in USD, US models).

## Why this research
Dealectric (dealectric.com) is an affiliate site for consumer electronics whose pages are read by AI shopping assistants.
This page has been live 56 days. ChatGPT fetched it 1 times in the last 28 days but no shopper arrived.
It is being rebuilt at the same URL. The rebuilt page must hold at least one fact the answer needs that none of the pages
ChatGPT already finds for this question states, fully sourced.

## The shopper question
power station to keep reptile heat on in a power outage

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
### Chat pl-042-power-station-to-keep-reptile-heat-on-in--plain (2026-11-07T21:27:40.180Z, gpt-6)
Shopper typed: power station to keep reptile heat on in a power outage
ChatGPT searched: portable power station reptile heat lamp outage LiFePO4 UPS transfer time thermostat ceramic heat emitter safety
Results it got (rank. domain | title | url | dated | cited?):
1. petco.com | How to Keep Your Reptile Warm During a Power Outage | https://www.petco.com/pet-education/reptile/general/caring-for-your-pet-reptiles-during-a-power-outage | 2026-07-16 | 
2. petco.com | Protect Your Reptile During a Power Outage: Keep Them Warm & Safe | https://www.petco.com/pet-education/reptile/general/caring-for-your-reptile-during-a-power-outage | 2025-10-22 | 
3. www-apigw-lb.petco.com | How to Keep Your Reptile Warm During a Power Outage | https://www-apigw-lb.petco.com/pet-education/reptile/general/caring-for-your-pet-reptiles-during-a-power-outage | 2023-02-03 | 
4. www-apigw-lb.petco.com | Protect Your Reptile During a Power Outage: Keep Them Warm & Safe | https://www-apigw-lb.petco.com/pet-education/reptile/general/caring-for-your-reptile-during-a-power-outage | 2014-08-26 | 
5. dealectric.com | Power station to keep reptile heat on in a power outage (2026): heat mat and emitter runtimes · Dealectric | https://dealectric.com/power-station-to-keep-reptile-heat-on-in-a-power-outage | 2026-11-04 |  (ours)
6. animalstart.com | How to Protect Your Reptile’s Habitat During Power Outages Using Smart Thermostats | Animal Start | https://www.animalstart.com/article/how-to-protect-your-reptiles-habitat-during-power-outages-using-smart-thermostats | 2025-08-25 | CITED
7. breedclarity.com | What Should You Do About Reptile Heating and Lighting During a Power Cut? | BreedClarity | BreedClarity | https://breedclarity.com/en-gb/reptiles/guides/reptile-care-during-power-outage/ | 2026-07-12 | 
8. pets.co.uk | Reptile Vivarium Temperature in Winter - Pets.co.uk | https://www.pets.co.uk/blog/reptile-vivarium-temperature-in-winter-heating-thermostats-and-power-cut-safety | 2026-08-11 | CITED
9. petnovaworld.com | Reptile Power Outage Plan: Keep Your Tank Warm Without Power | https://petnovaworld.com/reptile-power-outage-plan-how-to-keep-your-tank-warm-without-electricity/ | 2026-10-14 | 
10. furrycritter.com | Frog-Eyed Gecko Tech & Monitoring Devices | Furry Critter Network | https://www.furrycritter.com/pages/products_gear/reptiles/frog_eyed_gecko_tech.htm | - | 
11. animalstart.com | Reptile Controllers With Backup Power Options for Power Outages | Animal Start | https://www.animalstart.com/article/reptile-controllers-with-backup-power-options-for-power-outages/ | 2025-05-25 | 
12. furrycritter.com | Short-Tailed Python Tech & Monitoring Devices | Furry Critter Network | https://www.furrycritter.com/pages/products_gear/snakes/short_tailed_python_tech.htm | - | 
Products it showed as catalog cards: none
Its answer as the shopper saw it (card titles and prices included):
For keeping a reptile enclosure warm during a power outage, I recommend a LiFePO4 portable power station with at least 1,000Wh of battery capacity, especially if you want to run a heat lamp or ceramic heat emitter overnight.

The most important factor is how many watts your reptile's heating equipment uses, because heating devices drain batteries much faster than lights or electronics.

How long will a power station keep the heat on?

Assuming approximately 85% usable energy after inverter losses:

Heating equipment

	

1,000Wh battery

	

2,000Wh battery




50W heat source

	

17 hours

	

34 hours




75W heat source

	

11 hours

	

23 hours




100W heat source

	

8.5 hours

	

17 hours




150W heat source

	

5.7 hours

	

11 hours




200W total heating

	

4.3 hours

	

8.5 hours

These are estimates assuming continuous operation. A thermostat that cycles the heater off can significantly extend runtime.

Power stations worth considering

BLUETTI Elite 200 V2

2,073Wh · Long outage backup

$899.00 at Best Buy

Approximately 17 hours with a continuous 100W heater, before additional standby consumption.

EcoFlow - DELTA 3 Max (2048 Wh Capacity) Portable Power Stat…

2,048Wh · Alternative long-runtime option

$879.00 at Best Buy

Similar heating runtime, with ample output capacity for typical reptile equipment.

Jackery - Explorer 300 v2 (288Wh) Portable Power Station for…

288Wh · Short outages or low-wattage heat

$269.00 at Best Buy

Better for a small heat mat than a 100W heat lamp.

Keep the thermostat connected, use a separate thermometer, and ensure heating fixtures remain clear of insulation and flammable materials. If you need automatic backup, choose a model with UPS/EPS functionality and test the switchover before relying on it. 
Animal Start
+1

Let me size the battery for your reptile
Reptile
Ball python
Bearded dragon
Leopard gecko
Other
Heating equipment wattage
25W heat mat
50W heater
100W ceramic emitter / lamp
150W heater
200W total
Desired backup duration
8 hours
12 hours
24 hours
48 hours

Estimated minimum battery capacity

2900 Wh
Conservative continuous-heating estimate, excluding additional power-station standby draw.
Find the right power station

### Chat ab-40-power-station-to-keep-reptile---plain (2026-11-08T11:58:26.447Z, gpt-6)
Shopper typed: power station to keep reptile heat on in a power outage
ChatGPT searched: EcoFlow DELTA 2 Max BLUETTI AC180 Anker SOLIX C1000 battery capacity LiFePO4 official specifications
Results it got (rank. domain | title | url | dated | cited?):
1. ecoflow.no | EcoFlow DELTA 2 Max - User Manual(en) | https://www.ecoflow.no/media/content/pdf/Ecoflow/EcoFlow-DELTA-2-Max-User-Manual%28en%29.pdf | - | 
2. ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com | DELTA 2 Max_User Manual | https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1753868554882/DELTA%202%20Max_User%20Manual.pdf | - | 
3. ankersolix.com | Anker SOLIX C1000 Portable Power Station 1800W - Anker SOLIX US | https://www.ankersolix.com/products/C1000 | - | 
4. ucdenver.edu | Delta 2 Max Battery Facts | https://www.ucdenver.edu/docs/librariesprovider38/ep-documents/ecoflow-instructions/delta-2-max-battery-facts.pdf?sfvrsn=9fe27cb4_5 | 2024-10-29 | 
5. bluetti.com | (电子版)Bluetti Product Datasheet V5.1-20240919 | https://bluetti.com/wp-content/uploads/2025/04/Bluetti-Product-Datasheet-V5.1.pdf | 2024-09-24 | 
6. service.anker.com |  | https://service.anker.com/article-description/Introduction-to-Anker-SOLIX-C1000 | - | 
7. webstaurantstore.com | EcoFlow DELTA 2 Max - User Manual(en) | https://www.webstaurantstore.com/documents/specsheets/delta_2_max_spec.pdf | - | 
8. img.hsni.com | Specifications | https://img.hsni.com/images/content/f231be99-22e7-4b29-a264-5c1af34b53a9EcoFlowDELTA2Max-UserManualV1.0EN-US.pdf | 2023-04-04 | 
9. unpluggedwatts.com | 1000 Watt Power Stations Compared: 4 Models, Real Specs | https://www.unpluggedwatts.com/1000-watt-power-station-comparison/ | 2026-11-03 | 
10. solarwaypoint.com | Anker Solix C1000 vs Bluetti AC180 vs EcoFlow DELTA 2 Comparison - Solar Waypoint | https://www.solarwaypoint.com/compare-power-stations/anker-solix-c1000-vs-bluetti-ac180-vs-ecoflow-delta-2/ | 2025-04-04 | 
11. idealbatteries.com | Ideal Batteries — Home storage lineup | https://www.idealbatteries.com/home-storage-lineup.html | - | 
12. lightsonlab.com | Power Station Comparison Chart | Lights On Lab | https://lightsonlab.com/power-station-comparison/ | - | 
13. overlandsetup.com | Portable Power Station Specifications Index | OverlandSetup.com | https://overlandsetup.com/power-stations/ | - | 
14. powermatchlab.com | Portable Power Station Specifications, 2026: A Catalog Dataset Report · PowerMatchLab | https://www.powermatchlab.com/research/portable-power-station-specs-2026 | - | 
15. campingsolar.us | Power Station Specs Compared from the Makers’ Manuals | https://www.campingsolar.us/power-station-specs/ | - | 
16. beastcompare.com | Anker SOLIX C1000 vs EcoFlow DELTA 2 Max vs Jackery | https://www.beastcompare.com/articles/anker-solix-c1000-vs-ecoflow-delta-2-max-vs-bluetti-ac180-vs-jackery-explorer-1000-v2-benchmarks-2026 | 2026-09-22 | 
17. gavler.com | Portable Power Station Buying Guide 2026 — Gavler | https://gavler.com/brief/portable-power-station-buying-guide-2026 | 2026-09-10 | 
18. willitrunpower.com | Portable power stations | Willrun | https://willitrunpower.com/stations/ | - | 
Products it showed as catalog cards: none
Its answer as the shopper saw it (card titles and prices included):
For keeping your reptile warm during a power outage, I recommend a LiFePO4 portable power station with at least 1,000Wh of battery capacity. If you need heat to last overnight or through a full day, consider 2,000Wh or more.

The most important factor is how many watts your reptile's heating equipment consumes. Heat lamps, ceramic heat emitters, radiant heat panels, and under-tank heaters can have very different power requirements.

How long will a power station run reptile heating?

Assuming the heater runs continuously, with approximately 85% usable energy after inverter losses:

Heater wattage

	

1,000Wh station

	

2,000Wh station




50W

	

17 hours

	

34 hours




75W

	

11 hours

	

23 hours




100W

	

8.5 hours

	

17 hours




150W

	

5.7 hours

	

11 hours




250W

	

3.4 hours

	

6.8 hours

A thermostat that cycles the heater on and off can extend these runtimes considerably.

Recommended power stations

BLUETTI AC180 Solar Portable Power Station | 1,800W 1,152Wh

1,152Wh · Budget-friendly choice

$499.00

Around 9.8 hours for a continuously running 100W heater.

Anker SOLIX C1000 Portable Power Station, 1,056Wh - 1,800W

1,056Wh · Compact option

$449.99

Around 9 hours for a 100W heater. Supports automatic backup switching, but test compatibility with your thermostat.

EcoFlow DELTA 2 Max Portable Power Station

2,048Wh · Longer outages

$1,199.00

Around 17.4 hours for a 100W heater. Expandable battery capacity.

These runtimes are estimates, not guarantees. Keep the thermostat connected, monitor enclosure temperatures, and test the complete backup setup before relying on it. A power station should be kept outside the enclosure, away from water and heat sources.

Calculate the battery size you need

Total heating wattage

100W

Desired backup duration

12 hours

Estimated heater operating time

100% — runs continuously
50% — thermostat runs heater half the time
25% — heater runs one-quarter of the time

Minimum estimated battery capacity

1,412 Wh
Includes an approximate 15% allowance for inverter losses, but not additional reserve or unexpected cold conditions.

Two questions so I can recommend the right size:

What reptile do you have — ball python, bearded dragon, leopard gecko, snake, or something else?

What heating equipment are you running, and how many watts? For example, one 100W ceramic heat emitter or two 150W heat lamps.

With those details, I can help size a power station for an overnight or 24-hour outage without overspending.

### Chat ab-40-power-station-to-keep-reptile---plain (2026-11-08T12:46:30.941Z, gpt-6)
Shopper typed: power station to keep reptile heat on in a power outage
ChatGPT searched: EcoFlow DELTA 2 BLUETTI AC180 Jackery Explorer 1000 v2 capacity UPS transfer specifications reptile heater thermostat
Results it got (rank. domain | title | url | dated | cited?):
1. faq.jackery.com | Explorer 1000 V2 Basic Information – Jackery | https://faq.jackery.com/hc/en-us/articles/52303615153051-Explorer-1000-V2-Basic-Information | 2026-08-20 | CITED
2. ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com | DELTA 2 USER MANUAL | https://ecoflow-service-us-prod.oss-us-west-1.aliyuncs.com/cms/manual/1726036585595/DELTA%202%20USER%20MANUAL.pdf | - | 
3. ecoflow.no | DELTA 2 USER MANUAL | https://www.ecoflow.no/media/content/pdf/Ecoflow/EcoFlow-DELTA-2-USER-MANUAL.pdf | - | 
4. aperturent-static.s3.amazonaws.com | EcoFlow DELTA 2 | https://aperturent-static.s3.amazonaws.com/documents/EcoFlowDelta2PortablePowerStation.pdf | 2022-09-13 | 
5. websiteoss.ecoflow.com | # DELTA 1000 | https://websiteoss.ecoflow.com/cms/upload/2024/8/20/EcoFlow%20DELTA-User%20Manual%20V1.1%20%28EN-US%29_1724120671655.pdf | 2024-08-20 | 
6. websiteoss.ecoflow.com | EcoFlow  DELTA | https://websiteoss.ecoflow.com/cms/upload/2022/6/18/EcoFlow%20DELTA%20-User%20Manual%20V1.0%20%28EN%29_1655485067712.pdf | 2022-05-20 | 
7. helpcenter.eu.jackery.com | Explorer 1000 V2 Basic Information – Jackery Europe | https://helpcenter.eu.jackery.com/hc/en-gb/articles/52683026571291-Explorer-1000-V2-Basic-Information | 2026-07-10 | 
8. backupcalc.com | Power Station Runtime by Model: EcoFlow, Jackery, Anker, Bluetti | BackupCalc | https://backupcalc.com/power-stations/ | - | 
9. r.jackery.net | Jackery Explorer 1000 user manual | https://r.jackery.net/productGuide/Jackery%20Explorer%201000%20User%20Manual.pdf | 2024-07-24 | 
10. trek4tech.com | EcoFlow Delta 2 vs Jackery Explorer 1000 v2 (2026): Which to Buy? | Trek4Tech | https://www.trek4tech.com/compare/ecoflow-delta-2-vs-jackery-explorer-1000-v2 | 2026-06-13 | 
11. blackboxsupplies.com | Can a Power Station Run a Space Heater? The Real Runtime | https://www.blackboxsupplies.com/guides/can-a-portable-power-station-run-a-space-heater | - | 
12. jackery.com | Jackery Explorer 1000 v2 Portable Power Station | https://www.jackery.com/products/jackery-explorer-1000-v2?aff=3155 | - | 
13. techradar.com | Best portable power station | https://www.techradar.com/best/portable-power-stations | 2026-10-13 | 
14. jackery.com | Jackery Explorer 1000 v2 Portable Power Station | https://www.jackery.com/products/jackery-explorer-1000-v2?aff=3341 | - | 
15. jackery.com | Jackery 1000 v2 Solar Generator | Explorer 1000 v2 Kits | https://www.jackery.com/products/jackery-explorer-1000-v2?aff=3377 | - | 
16. jackery.com | Jackery Portable Power Station Explorer 1000 | https://www.jackery.com/products/explorer-1000-portable-power-station?aff=213 | - | 
17. thegearaudit.com | EcoFlow DELTA 2 vs Jackery 1000 v2: Power and Portability | https://thegearaudit.com/ecoflow-delta-2-vs-jackery-explorer-1000/ | 2026-07-08 | 
18. recentprofit.com | Jackery Explorer 1000 v2 vs EcoFlow DELTA 2: Which 1kWh Station? | RecentProfit | https://recentprofit.com/guides/jackery-explorer-1000-v2-vs-ecoflow-delta-2 | 2026-10-16 | 
19. theoutagebrief.com | Guides – The Outage Brief | https://theoutagebrief.com/category/guides/ | - | 
Products it showed as catalog cards: none
Its answer as the shopper saw it (card titles and prices included):
To keep your reptile warm during a power outage, I recommend a LiFePO4 portable power station that can run your heat lamp, ceramic heat emitter, or heat mat.

The most important factor is battery capacity (Wh), not just output wattage (W). Reptile heaters can consume a lot of energy, especially during overnight outages.

What size power station do you need?

Here are estimated runtimes assuming the heater runs continuously and accounting for approximately 15% power loss.

Heating equipment

	

500Wh station

	

1,000Wh station

	

2,000Wh station




25W heat mat

	

17 hours

	

34 hours

	

68 hours




50W ceramic heater

	

8.5 hours

	

17 hours

	

34 hours




100W heat lamp

	

4.3 hours

	

8.5 hours

	

17 hours




150W heat emitter

	

2.8 hours

	

5.7 hours

	

11.3 hours

Actual runtime depends on thermostat cycling, inverter efficiency, and any additional devices connected.

For most reptile setups, I'd start with a 1,000Wh power station. If you need to keep a 100–150W heater running through a full 12–24-hour outage, consider 2,000Wh or more.

Power stations worth considering

Jackery Solar Generator 1000 v2

1,070Wh · Approximately 9 hours at 100W

$699.00

Good compact choice for overnight backup. Includes automatic power switching, but test it with your thermostat. 
Jackery

BLUETTI AC180 Solar Portable Power Station | 1,800W 1,152Wh

1,152Wh · Approximately 9.8 hours at 100W

$899.00

Slightly more capacity for longer heating backup.

EcoFlow DELTA 2 Max Portable Power Station

2,048Wh · Approximately 17.4 hours at 100W

$1,049.00

Better for longer outages, multiple enclosures, or higher-wattage heaters.

Keep the heater connected through a reptile-rated thermostat, monitor enclosure temperatures with an independent thermometer, and test the entire setup before relying on it. Avoid fuel-burning heaters indoors.

Let me calculate exactly what you need
What reptile do you have?
Bearded dragon
Ball python
Leopard gecko
Other reptile
Combined heating wattage
50W
100W
150W
250W or more
How long should backup heating last?
8 hours
12 hours
24 hours
48 hours
Automatically switch to battery when power goes out

Estimated minimum battery capacity

1500 Wh
Assumes continuous heater operation and 85% usable efficiency. Extra reserve is advisable.
Find my best power station

## Our current page (being rebuilt)
{"title": "Power station to keep reptile heat on in a power outage (2026): heat mat and emitter runtimes", "h1": "What power station keeps a reptile enclosure's heat on during a power outage?", "desc": "Hours of heat-mat and ceramic-heat-emitter backup for eight power stations. Each figure counts the station's measured idle draw. Also covers the ECO and auto-off settings to turn off before the power goes.", "answer": "<p class=\"lead\"><strong>Short answer.</strong> A portable power station to keep reptile heat on in a power outage must idle low. For keepers who already own one, the LiFePO4 EcoFlow DELTA 2 Max idles at 13.6 W (The Solar Lab) and delivered 1,800 Wh (StorageReview), so it runs a 24 W heat mat about 48 h, or a 100 W ceramic heat emitter that a thermostat cycles half the time about 28 h. The original Amazon listing now opens the EcoFlow DELTA 3 Max (ASIN B0FQV6LMVX), sold by EcoFlow for $949.00 on Amazon (checked 2026-12-26). The LiFePO4 BLUETTI Elite 200 V2 idles near 10 W and runs longer, about 56 h and 32 h. It suits keepers who can wait for shipping in late January 2027 (BLUETTI US store, read 2026-12-30). Another station at about 2 kWh, the EcoFlow DELTA 3 Max, costs $949 at EcoFlow US (read 2026-12-18) and ships now (<a href=\"https://dealectric.com/go/ecoflow-delta-3-max\" rel=\"sponsored nofollow noopener\">Buy at EcoFlow</a>). It idles near 27 W (The Solar Lab), so it runs the mat about 32 h and the emitter about 21 h.</p>", "columns": [["delivered", "Usable energy (measured)"], ["idle", "Idle draw, AC on, nothing plugged in"], ["mat", "24 W heat mat"], ["emitter", "100 W emitter, thermostat at 50%"], ["ups", "UPS transfer time"]], "rows": [{"slug": "ecoflow-delta-2-max", "model": "EcoFlow DELTA 2 Max (2,048 Wh)", "cells": {"delivered": "1,800 Wh at 350 W (StorageReview)", "idle": "13.6 W, inverter on (The Solar Lab)", "mat": "About 48 h", "emitter": "About 28 h", "ups": "No named test found", "price": "The original Amazon listing now opens a different model (checked 2026-12-26)."}}, {"slug": "bluetti-elite-200-v2", "model": "BLUETTI Elite 200 V2 (2,073.6 Wh)", "cells": {"delivered": "1,910 Wh (StorageReview)", "idle": "About 10 W (The Gadgeteer); 9.5 W (The Solar Lab)", "mat": "About 56 h", "emitter": "About 32 h", "ups": "15 ms (BLUETTI spec)"}}, {"slug": "ecoflow-delta-3-max", "brand": "EcoFlow", "model": "EcoFlow DELTA 3 Max (2,048 Wh)", "url": "https://dealectric.com/go/ecoflow-delta-3-max", "seller": "Buy at EcoFlow", "cells": {"delivered": "About 1,618 Wh (79% efficiency, The Solar Lab)", "idle": "About 27 W (The Solar Lab)", "mat": "About 32 h", "emitter": "About 21 h", "ups": "10 ms (EcoFlow spec)", "price": "$949 at EcoFlow US (read 2026-12-18), ships now (read 2026-12-18)"}}, {"slug": "bluetti-ac180", "model": "BLUETTI AC180 (1,152 Wh)", "cells": {"delivered": "1,030 Wh at 350 W (StorageReview)", "idle": "About 15 W (BLUETTI manual)", "mat": "About 26 h", "emitter": "About 16 h", "ups": "≤20 ms (BLUETTI manual)", "price": "Last listed price at BLUETTI US was $549 (read 2026-12-24). Sold out with no ship date given (read 2026-12-26)."}}, {"slug": "anker-solix-c1000-gen-2", "model": "Anker SOLIX C1000 Gen 2 (1,024 Wh)", "cells": {"delivered": "907 Wh at 1 kW (The Technology Man)", "idle": "About 17 W, Smart AC off (The Technology Man)", "mat": "About 22 h", "emitter": "About 13.5 h", "ups": "Under 10 ms, measured (The Technology Man)", "price": "$529.98 on Amazon (checked 2026-12-29)"}}, {"slug": "jackery-explorer-1000-v2", "model": "Jackery Explorer 1000 v2 (1,070 Wh)", "cells": {"delivered": "902 Wh (nextpit)", "idle": "18 W standby (Jackery)", "mat": "About 21 h", "emitter": "About 13 h", "ups": "≤20 ms (Jackery)"}}, {"slug": "bluetti-elite-100-v2", "model": "BLUETTI Elite 100 V2 (1,024 Wh)", "cells": {"delivered": "About 819 Wh (80% inverter efficiency, The Solar Lab)", "idle": "About 16 W (The Solar Lab)", "mat": "About 20 h", "emitter": "About 12 h", "ups": "10 ms (BLUETTI spec)", "price": "$549 at BLUETTI US (read 2026-12-24), ships Jan 20, 2027"}}, {"slug": "bluetti-elite-30-v2", "model": "BLUETTI Elite 30 V2 (288 Wh)", "cells": {"delivered": "231 Wh on AC (The Technology Man)", "idle": "About 19 W, Eco off (The Technology Man)", "mat": "About 5 h", "emitter": "About 3 h", "ups": "Under 10 ms, measured (The Technology Man)", "price": "$285.00 through our link with code DEALECTRIC ($14.99 off, tested 2026-12-29). At BLUETTI US, it costs $299.99, with Light Gray shipping in early January 2027 and Deep Gray in mid-February 2027 (read 2026-12-30)."}}]}

## Portable power stations we link (slug | name | program | store price | link price | specs), read 2026-12-31
ecoflow-trail-200-dc | EcoFlow TRAIL 200 DC Portable Power Station, 192 Wh | impact:ecoflow | store price $119.00 (read 2026-12-28) | link price $119.00 through our link (no code applies today) | Battery: 192 Wh LiFePO₄; USB-C output: 140 W on USB-C1 and 100 W on USB-C2, rated individually; Total output: 220 W DC; Weight: 4.03 lb; AC outlets: None
easylonger-es270-cpap-travel-battery | EASYLONGER ES270 CPAP Travel Battery, 99.9 Wh, 100 W USB-C | awin:easylonger | store price $132.99 (read 2026-12-28) | link price $119.70 with code HOLIDAY10 applied by the link (cart test on this product 2026-12-29) | Capacity: 99.9 Wh; DC output: 12 V, 19 V or 24 V; Other outputs: 100 W USB-C, 10 W wireless pad; AC outlet: None; Pass-through: Yes, runs the CPAP while charging
allpowers-volix-p300-256wh | ALLPOWERS VOLIX P300 Portable Power Station, 256 Wh LiFePO4, 300 W | cj:allpowers | store price $139.00 (read 2026-12-28) | link price $125.10 with code DEALECTRIC10 applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships Jan 15, 2027 | Capacity: 256 Wh LiFePO4 (12.8 V, 20 Ah per the spec sheet quoted by mychooz); Cycle life: 4,000+ cycles (9to5Toys); the spec sheet mychooz quotes gives 4,000 cycles to more than 70% capacity; AC output: 300 W continuous, 600 W surge, pure sine; 1 AC outlet; Outlets: 5 in all: 1 AC, 1 USB-C, 2 USB-A, 1 car port; USB / DC: USB-C 100 W max, 2× USB-A 18 W, car port 120 W (spec she
fossibot-fdc300 | FOSSiBOT FDC300 DC Portable Power Station, 288 Wh | impact:fossibot | store price $149.00 (read 2026-12-28) | link price $139.00 with code 26CE10 applied by the link (cart test on this product 2026-12-29) | Battery: 288 Wh LiFePO₄; USB-C output: Two ports rated up to 140 W each, plus one 30 W port; Weight: 5.86 lb; AC outlets: None
tenergy-t320-300wh-power-station | Tenergy T320 Portable Power Station, 300 Wh LiFePO4, 200 W | cj:tenergy | store price $225.99 (read 2026-12-26) | link price $225.99 through our link (no code applies today) | Capacity: 300 Wh rated (12.8 V, 23.4 Ah); Chemistry: LiFePO4, ~2,000 cycles; AC output: 2× 110 V pure sine, 200 W continuous / 400 W surge; USB: USB-C PD 45 W, 2× USB-A 12 W; DC: 12 V car port 10 A, 2× DC5521 12 V 8 A (120 W shared)
ecoflow-river-260-gen4 | EcoFlow RIVER 260 Gen4 Portable Power Station | impact:ecoflow | store price $249.00 (read 2026-12-28) | link price $249.00 through our link (no code applies today) | Battery: 256 Wh LiFePO₄; Runtime examples: EcoFlow estimates 3.6 charges for a 60 Wh laptop or 20 hours for a 5 W Wi-Fi router, one device at a time; Continuous AC and startup surge: 300 W total continuous, 600 W surge, and up to 600 W X-Boost for compatible appliances; US AC outlets: Two 120 V, 60 Hz outlets, one three-prong and one two-prong; Standalone US price: $249, with a
bluetti-elite-30-mini | BLUETTI Elite 30 mini Portable Power Station (288 Wh, 300 W) | awin:bluetti_us | store price $249.99 (read 2026-12-28) | link price $237.50 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships early February 2027 | Battery: 288 Wh; 6,000+ cycles (BLUETTI); AC output: 300 W (600 W Power Lifting), 7 ports, built-in retractable 140 W USB-C cable; Solar input: 100 W max, 12–28 V, 8 A, XT60 (BLUETTI's FAQ); Wall charging: 80% in 46 min, full in 103 min (BLUETTI); UPS: Under 10 ms; 5 W standby draw
easylonger-es960-pro-cpap-battery | EASYLONGER ES960 PRO CPAP Battery Backup, 297.6 Wh LiFePO4, 100 W USB-C | awin:easylonger | store price $280.48 (read 2026-12-28) | link price $252.44 with code HOLIDAY10 applied by the link (cart test on this product 2026-12-29) | Capacity: 297.6 Wh, LiFePO4, rated for 3,000+ cycles; DC output: 12 V, 19 V or 24 V, remembers the setting; Other outputs: 100 W USB-C, 2 × 18 W USB-A, 2 × 12 V / 15 A car sockets, 15 W wireless pad; AC outlet: None; Recharge: About 5–6 hours from the wall, or from a 100–120 W solar panel
allwei-pps600-1 | ALLWEI PPS600-1 Portable Power Station | goaffpro:allwei | store price $299.00 (read 2026-12-28) | link price $275.08 at checkout through our link (ALLWEI 5折扣 comes off in the cart by itself) | Battery: 512 Wh nominal LiFePO₄; Net carry weight: 13.9 lb in the spec table and model manual; Continuous AC output: 500 W total at 60 Hz. The US store lists 120 V and the model manual lists 110 V.; Peak AC output: 1,000 W (ALLWEI rating); US store option: 500W Power Station, standalone
bluetti-elite-30-v2 | BLUETTI Elite 30 V2 Portable Power Station | awin:bluetti_us | store price $299.99 (read 2026-12-30) | link price $285.00 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships early January 2027 (Light Gray; Deep Gray in mid-February) | Capacity: 288 Wh; Chemistry: LiFePO4, 3,000+ cycles; AC output: 600 W continuous; 1,500 W Power Lifting; 2 outlets (9 outputs in all); USB: USB-C 140 W (PD 3.1), USB-C 100 W, 2× USB-A 15 W; DC: 12 V car port, 2× DC5521 (10 A shared)
ecoflow-river-2-pro | RIVER 2 Pro | impact:ecoflow | store price $389.00 (read 2026-12-28) | link price $389.00 through our link (no code applies today) | PRE-ORDER, ships late December 2026 | Specs: see the maker's page
bluetti-elite-100-mini | BLUETTI Elite 100 mini Portable Power Station, 1,004.8 Wh, 700 W | awin:bluetti_us | store price $399.00 (read 2026-12-28) | link price $379.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships Jan 19, 2027 | Capacity: 1,004.8 Wh; Battery: LFP (UltraCell LFP), 6,000+ cycles; AC output: 700 W total across 3 AC outlets; Ports: 9 total: 3 AC, 6 DC; USB-C 140 W + 65 W; AC charging: About 90 min to 80% (BLUETTI lab conditions)
fossibot-f1800-1024wh | FOSSiBOT F1800 Portable Power Station, 1,024 Wh LiFePO4, 1,800 W | impact:fossibot | store price $409.00 (read 2026-12-30) | link price $388.55 with code IMPALL applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships Jan 9, 2027 | Battery: 1,024 Wh LiFePO4, rated for 4,000 cycles to at least 80% capacity; Runtime at 100 W: About 8–9 hours, according to FOSSiBOT. Actual runtime depends on the load and conditions.; Continuous AC output: 1,800 W total across three pure sine wave US household outlets, 110–120 V, 50/60 Hz; Startup headroom: 3,600 W surge in the spec table. FOSSiBOT’s FAQ gives 2,700 W for up 
tenergy-t600-600wh-power-station | Tenergy T600 Portable Power Station | cj:tenergy | store price $437.99 (read 2026-12-26) | link price $437.99 through our link (no code applies today) | Battery: 600 Wh rated LiFePO₄; Carry weight: 17 lb; Continuous AC output: 500 W total at 110 V across two outlets
allpowers-p1800-1024wh | ALLPOWERS P1800 Portable Power Station, 1,024 Wh, 1,800 W | cj:allpowers | store price $439.00 (read 2026-12-28) | link price $395.10 with code DEALECTRIC10 applied by the link (cart test on this product 2026-12-29) | Capacity: 1,024 Wh; Chemistry: LiFePO4, 3,000+ cycles to 70% (spec table); the manual rates ≥4,000 to 70%; AC output: 1,800 W continuous; 3,600 W peak; 4 outlets; USB: 2× USB-C (140 W max), 2× USB-A 18 W; DC: 12 V car port 120 W
geyoto-n1000-jumper-cable | GEYOTO N1000 Portable Power Station with Jumper Cable | impact:geyoto | store price $459.99 (read 2026-12-28) | link price $437.00 with code DEALECTRIC5 applied by the link (cart test on this product 2026-12-28) | Battery: 1,024 Wh LiFePO4 (51.2 V, 20 Ah), rated for 4,000 cycles; Runtime examples: GEYOTO estimates about 6.8 hours for a 120 W refrigerator or 17.1 hours for a 48 W Wi-Fi router, each powered on its own.; Continuous AC and startup surge: 1,800 W total pure sine wave output, 3,000 W peak; US AC outlets: Four household outlets, 100–120 V AC at 60 Hz; Vehicle battery assist: De
allpowers-p1800-100w-amazon | ALLPOWERS P1800 + 100 W Solar Panel, 1,024 Wh LiFePO4, 1,800 W | cj:allpowers | store price $478.00 (read 2026-12-28) | link price $430.20 with code DEALECTRIC10 applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships Jan 11, 2027 (SE100 100W solar panel) | Capacity: 1,024 Wh; Chemistry: LiFePO4, 3,000+ cycles to 70% (spec table); the manual rates ≥4,000 to 70%; AC output: 1,800 W continuous; 3,600 W peak; 4 outlets; USB: 2× USB-C (140 W max), 2× USB-A 18 W; DC: 12 V car port 120 W
ecoflow-delta-3-classic-1-024-wh | DELTA 3 Classic (1,024 Wh) | impact:ecoflow | store price $529.00 (read 2026-12-28) | link price $510.00 at checkout through our link (D3C-19 comes off in the cart by itself) | Specs: see the maker's page
bluetti-elite-100-v2 | BLUETTI Elite 100 V2 Portable Power Station, 1,024 Wh LiFePO4, 1,800 W | awin:bluetti_us | store price $549.00 (read 2026-12-28) | link price $521.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships Jan 20, 2027 | Capacity: 1,024 Wh LiFePO4, 4,000+ cycles to 80%; AC output: 1,800 W continuous, 2,700 W Power Lifting mode, 2 outlets; USB-C: 1× 140 W + 1× 100 W; 2× USB-A, 2× DC5521, 12 V car port; AC charging: 1,200 W TurboBoost, 0 to 80% in about 45 min; Solar input: 1,000 W max (12 to 60 V, 20 A)
anker-solix-c1000-gen-2-ankersolix | Anker SOLIX C1000 Gen 2 Portable Power Station, 1,024 Wh LiFePO4, 2,000 W | rakuten:ankersolix | store price $579.99 (read 2026-12-30) | link price $579.99 through our link (no code applies today) | PRE-ORDER, ships Feb 16, 2027 | Capacity: 1,024 Wh LiFePO4; at least 80% capacity after 4,000 cycles (Anker); AC output: 2,000 W continuous, 3,000 W peak, 120 V 60 Hz; Outlet type: 120 V household outlets only; no 30 A RV (TT-30) or 240 V outlet; Ports: 10 in all: AC outlets, USB-C up to 140 W, USB-A 12 W (USB-A and the small USB-C share 20 W), 12 V car socket 120 W; Weight: 24.9 lb; 15.12 × 8.19 × 9.61 in
ecoflow-delta-3-1024wh | EcoFlow DELTA 3 Portable Power Station, 1,024 Wh LiFePO4, 1,800 W | impact:ecoflow | store price $629.00 (read 2026-12-28) | link price $629.00 through our link (no code applies today) | PRE-ORDER, ships mid-January 2027 | Capacity: 1,024 Wh (51.2 V, 20 Ah); expandable to 5 kWh through the XT150 port with the DELTA 3, DELTA Pro 3, DELTA 2, DELTA 2 Max or DELTA Max extra battery; Chemistry: LiFePO4; 80%+ capacity after 4,000 cycles; battery pack rated IP65; AC output: 6× 120 V pure sine outlets, 1,800 W continuous, 3,600 W surge; X-Boost runs devices rated up to 2,200 W (EcoFlow's US page; the man
ecoflow-delta-3 | DELTA 3 | impact:ecoflow | store price $629.00 (read 2026-12-28) | link price $629.00 through our link (no code applies today) | PRE-ORDER, ships mid-January 2027 | Specs: see the maker's page
bluetti-elite-100-mini-charger-1-bundle | BLUETTI Elite 100 mini + Charger 1 Bundle (1,004.8 Wh, 700 W) | awin:bluetti_us | store price $649.00 (read 2026-12-28) | link price $616.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships Jan 19, 2027 (Elite 100 mini power station) | Battery: 1,004.8 Wh LFP; 6,000+ cycles; AC output: 700 W total across 3 AC outlets; 9 ports in all; Alternator charger: Charger 1, 560 W from the vehicle's alternator (BLUETTI); Solar input: Up to 350 W (BLUETTI); BLUETTI's line for this bundle: 1,004.8Wh | 700W | 560W Alernative
allpowers-s2000-pro-1451wh | ALLPOWERS S2000 Pro Portable Power Station, 1,451 Wh, 2,400 W | cj:allpowers | store price $664.05 (read 2026-12-28) | link price $597.65 with code DEALECTRIC10 applied by the link (cart test on this product 2026-12-28) | Capacity: 1,451 Wh; Chemistry: NMC (ternary lithium), 2,500+ cycles; AC output: 2,400 W continuous (rated 2,000 W once the battery is below about 60%); 4,000 W peak; 4 outlets; USB: 2× USB-C 100 W, 2× USB-A 18 W, 2× USB-A 12 W; DC: 12 V / 10 A car port
ecoflow-delta-3-classic-500w-alternator-charger-bundle | EcoFlow DELTA 3 Classic + 500 W Alternator Charger Bundle (1,024 Wh, 1,800 W) | impact:ecoflow | store price $669.00 (read 2026-12-28) | link price $669.00 through our link (no code applies today) | Battery: 1,024 Wh LiFePO₄; Continuous AC output: 1,800 W; Included alternator charger: EcoFlow 500 W Alternator Charger with XT60 cable; Driving recharge: About 2.5 hours to full according to EcoFlow
ecoflow-delta-3-500w-alternator-charger-bundle | EcoFlow DELTA 3 + 500 W Alternator Charger Bundle (1,024 Wh, 1,800 W) | impact:ecoflow | store price $689.00 (read 2026-12-28) | link price $689.00 through our link (no code applies today) | PRE-ORDER, ships mid-January 2027 (DELTA 3) | Battery: 1,024 Wh LiFePO₄; Continuous AC output: 1,800 W; Included alternator charger: EcoFlow 500 W Alternator Charger with XT60 cable; Charging settings: Up to 500 W in the 48 V station setting and 360 W in the 24 V setting; Expansion: Up to 5 kWh with a compatible EcoFlow extra battery
allpowers-r2500-v2-1920wh | ALLPOWERS R2500 V2 Portable Power Station (1,920 Wh, 2,500 W) | cj:allpowers | store price $699.00 (read 2026-12-28) | link price $629.10 with code DEALECTRIC10 applied by the link (cart test on this product 2026-12-29) | Capacity: 1,920 Wh LiFePO4, 3,500+ cycles (ALLPOWERS gives no end-of-life percentage); AC output: 4× 100–120 V, 2,500 W continuous; surge 4,000 W in the spec table, 5,000 W peak in the feature list; USB: 2× USB-C (200 W max), 2× USB-A 12 W, 2× USB-A 36 W; DC: Car port and 2× DC5525, 12 V / 10 A, 120 W; Solar input: 1,000 W, 12–150 V, 20 A
bluetti-pioneer-na | BLUETTI Pioneer Na Sodium-Ion Portable Power Station, 900Wh / 1,500W | awin:bluetti_us | store price $699.00 (read 2026-12-28) | link price $664.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | Battery: 900 Wh, sodium-ion; AC output: 1,500 W (2,250 W lifting power); AC charging: 1,400 W; Solar input: 500 W; AC + solar charging: 1,900 W; 80% in 35 min
ecoflow-delta-3-plus-1024wh | EcoFlow DELTA 3 Plus Portable Power Station, 1,024 Wh LiFePO4, 1,800 W | impact:ecoflow | store price $719.00 (read 2026-12-28) | link price $719.00 through our link (no code applies today) | Capacity: 1,024 Wh (51.2 V, 20 Ah); expandable to 5 kWh through the XT150 port with the DELTA 3, DELTA Pro 3, DELTA 2, DELTA 2 Max or DELTA Max extra battery; Chemistry: LiFePO4; 80%+ capacity after 4,000 cycles; battery pack rated IP65; AC output: 6× 120 V pure sine outlets, 1,800 W continuous, 3,600 W surge; X-Boost runs devices rated up to 2,200 W (EcoFlow's US page; the man
bluetti-elite-100-v2-charger-1-bundle | BLUETTI Elite 100 V2 + Charger 1 Bundle (1,024 Wh, 1,800 W) | awin:bluetti_us | store price $749.00 (read 2026-12-28) | link price $711.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships Jan 20, 2027 (Elite 100 V2) | Battery: 1,024 Wh LiFePO₄; Continuous AC output: 1,800 W total at 120 V; Included alternator charger: BLUETTI Charger 1, rated up to 560 W; Station DC input: Up to 1,000 W, 12–60 V, 20 A maximum
anker-solix-s2000 | Anker SOLIX S2000 Portable Power Station, 2,010 Wh LFP, 1,500 W | rakuten:ankersolix | store price $749.99 (read 2026-12-30) | link price $749.99 through our link (no code applies today) | PRE-ORDER, ships Feb 23, 2027 | Capacity: 2,010 Wh; Weight: 35.7 lb; AC output: 1,500 W rated / 3,000 W peak; AC input: Up to 1,600 W with UltraFast Mode; default cap 1,150 W (full in 2.3 h); Cycle life: 6,000 cycles to 80% capacity; 10,000 cycles to 60%
growatt-infinity-2000-pro | Growatt INFINITY 2000 PRO Portable Power Station, 2,048 Wh LiFePO4, 2,400 W | awin:growatt | store price $799.00 (read 2026-12-28) | link price $799.00 through our link (no code applies today) | Capacity: 2,048 Wh LiFePO4 (51.2 V, 40 Ah), 4,000 cycles to 80%; AC output: 2,400 W continuous, 4,800 W peak; Watt+ mode runs resistive loads to 3,400 W; Outlets: 4 × 120 V AC, 1 × TT-30 (30 A RV), 2 × USB-C 100 W, 4 × USB-A, car port, 2 × DC5521, 30 A Anderson; AC input: 1,800 W, about 2 hours to full; Solar input: 1,200 W max, 12–60 V
bluetti-elite-200-mini | BLUETTI Elite 200 mini Portable Power Station, 2,009.6 Wh LiFePO4, 1,500 W | awin:bluetti_us | store price $849.00 (read 2026-12-28) | link price $806.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships Jan 18, 2027 | Battery size: 2,009.6 Wh LiFePO4; 6,000+ cycles to at least 80% capacity (BLUETTI); Continuous AC output: 1,500 W; 3,000 W surge (BLUETTI's Amazon listing); Price ceiling: BLUETTI's US store lists the Elite 200 mini at $849 (read 2026-12-24); Weight you can carry: 41.4 lb (BLUETTI's Amazon listing; its spec chart gives 40.4 lb); 22.9 L body; BLUETTI says it is 22% lighter and 1
allwei-pps2400 | ALLWEI PPS2400 Portable Power Station, 2,048 Wh, 2,400 W | goaffpro:allwei | store price $879.00 (read 2026-12-28) | link price $808.68 at checkout through our link (ALLWEI 5折扣 comes off in the cart by itself) | Base battery: 2,048 Wh LiFePO4; Continuous AC output: 2,400 W total at 120 V (ALLWEI rating); Surge: 4,800 W for 0.2 seconds (ALLWEI rating); With one extra battery: 4,096 Wh with one B200 PRO; Expansion limit: 10,240 Wh with four B200 PRO batteries
bluetti-elite-200-v2 | BLUETTI Elite 200 V2 Portable Power Station | awin:bluetti_us | store price $949.00 (read 2026-12-30) | link price $901.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships late January 2027 | Capacity: 2,073.6 Wh; Chemistry: LiFePO4, 6,000+ cycles to 80%; AC output: 2,600 W continuous; 3,900 W Power Lifting; 4 outlets (9 outputs in all); USB: 2× USB-C 100 W, 2× USB-A 15 W; DC: 12 V / 10 A car port
bluetti-elite-100-v2-charger-2-bundle | BLUETTI Elite 100 V2 + Charger 2 Bundle (1,024 Wh, 1,800 W) | awin:bluetti_us | store price $949.00 (read 2026-12-28) | link price $901.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships Jan 20, 2027 (Elite 100 V2) | Battery: 1,024 Wh LiFePO4; 4,000+ cycles to 80%; AC output: 1,800 W continuous (2,700 W Power Lifting), 2 outlets; Alternator + solar charger: Charger 2, up to 1,200 W from the alternator and solar together (BLUETTI); Solar input: 1,000 W max, 12–60 V, 20 A; BLUETTI's line for this bundle: 1,800W | 1,024Wh | 1,200W Car + Solar Dual Charger
ecoflow-delta-3-max | DELTA 3 Max | impact:ecoflow | store price $949.00 (read 2026-12-28) | link price $949.00 through our link (no code applies today) | Specs: see the maker's page
ecoflow-delta-3-max-2 | DELTA 3 Max | impact:ecoflow | store price $949.00 (read 2026-12-28) | link price $949.00 through our link (no code applies today) | Specs: see the maker's page
ecoflow-delta-3-max-3 | DELTA 3 Max | impact:ecoflow | store price $949.00 (read 2026-12-28) | link price $949.00 through our link (no code applies today) | Specs: see the maker's page
bluetti-fridgepower | BLUETTI FridgePower | awin:bluetti_us | store price $999.00 (read 2026-12-28) | link price $949.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships late March 2027 | Specs: see the maker's page
ecoflow-delta-3-800w-alternator-charger-bundle | EcoFlow DELTA 3 + 800 W Alternator Charger Bundle (1,024 Wh, 1,800 W) | impact:ecoflow | store price $999.00 (read 2026-12-28) | link price $999.00 through our link (no code applies today) | Battery: 1,024 Wh LiFePO₄; Continuous AC output: 1,800 W; Included alternator charger: EcoFlow 800 W Alternator Charger with XT150 cable; Driving recharge: Up to 800 W. EcoFlow estimates about 1.3 hours to full.
anker-solix-c2000-gen-2 | C2000 Gen 2 | rakuten:ankersolix | store price $999.99 (read 2026-12-30) | link price $999.99 through our link (no code applies today) | PRE-ORDER, ships Feb 23, 2027 | Specs: see the maker's page
bluetti-pioneer-na-charger-2-bundle | BLUETTI Pioneer Na + Charger 2 Bundle (900 Wh, 1,500 W) | awin:bluetti_us | store price $1,149.00 (read 2026-12-28) | link price $1,091.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | Battery: 900 Wh sodium-ion; 4,000+ cycles; AC output: 1,500 W (2,250 W lifting power); Alternator + solar charger: Charger 2, up to 1,200 W from the alternator and solar together (BLUETTI); Solar input: 500 W max, 12–60 V, 10 A; Cold limits: Charges down to -15°C (5°F), discharges down to -25°C (-13°F)
fossibot-f3600-pro | F3600 Pro | impact:fossibot | store price $1,179.00 (read 2026-12-28) | link price $1,120.05 with code IMPALL applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships Jan 10, 2027 | Specs: see the maker's page
bluetti-b300k-expansion-battery | BLUETTI B300K Expansion Battery for Apex 300 / Apex 200, 2,764.8 Wh | awin:bluetti_us | store price $1,199.00 (read 2026-12-28) | link price $1,139.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships Jan 20, 2027 | Capacity: 2,764.8 Wh; Fits: Apex 300 / Apex 200
bluetti-elite-300 | BLUETTI Elite 300 Portable Power Station | awin:bluetti_us | store price $1,299.00 (read 2026-12-28) | link price $1,234.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships early February 2027 | Capacity: 3,014.4 Wh; Chemistry: LiFePO4, 6,000+ cycles; AC output: 2,400 W continuous; 4,800 W Power Lifting; 4× 120 V + 1× TT-30; USB: USB-C 140 W, USB-C 100 W, 2× USB-A 15 W; DC: 12 V / 30 A XT90, 12 V car port (30 A shared)
mango-power-e-expansion-battery | Mango Power E Expansion Battery, 3,533 Wh | awin:mangopower | store price $1,299.00 (read 2026-12-28) | link price $1,299.00 through our link (no code applies today) | PRE-ORDER, ships Jan 12, 2027 (Mango Power E Expansion Battery) | Capacity: 3,533 Wh; a Mango Power E plus one battery holds 7,066 Wh; Works with: Mango Power E only, one battery per unit; In the box: Battery, E+ connection cable, user manual, warranty card; Shipping: Free to the contiguous US; pre-order: Mango Power lists Jan 12, 2027 as the battery’s ship date and notes an additional 1–2 weeks for shipping (read 2026-12-28). The battery com
bluetti-elite-200-v2-charger-2-bundle | BLUETTI Elite 200 V2 + Charger 2 Bundle (2,073.6 Wh, 2,600 W) | awin:bluetti_us | store price $1,349.00 (read 2026-12-28) | link price $1,281.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships late January 2027 (Elite 200 V2 power station) | Battery: 2,073.6 Wh LiFePO4; 6,000+ cycles to 80%; AC output: 2,600 W continuous; 3,900 W Power Lifting; Alternator + solar charger: Charger 2, up to 1,200 W from the alternator and solar together (BLUETTI); Solar input: 1,000 W max, 12–60 V, 20 A; BLUETTI's line for this bundle: 2,600W | 2,080Wh | 1,200W Car + Solar Dual Charger
bluetti-apex-200 | BLUETTI Apex 200 Expandable Power Station (2,560 Wh, 3,200 W, 120 V) | awin:bluetti_us | store price $1,399.00 (read 2026-12-28) | link price $1,329.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships early March 2027 | Capacity: 2,560 Wh LiFePO4; 6,000+ cycles to 70%; AC output: 3,200 W continuous (3,600 W with an expansion battery or AC/solar input); 5,400 W Power Lifting for resistive loads; Outlets: 4× 120 V 20 A, 1× TT-30R (RV 30 A), 12 V/30 A Anderson, USB-C 140 W + 100 W; no 240 V outlet; Expansion: Up to 6× B300K or B500K, 33.28 kWh; up to 3 units via Hub A1; Solar input: 3,000 W
ecoflow-delta-3000-gen4 | DELTA 3000 Gen4 | impact:ecoflow | store price $1,499.00 (read 2026-12-28) | link price $1,499.00 through our link (no code applies today) | PRE-ORDER, ships Jan 31, 2027 | Specs: see the maker's page
natures-generator-l3600-expandable-power-station | Nature's Generator L3600 Expandable Power Station, 3,072 Wh LiFePO4, 3,600 W, 150 W wind input | awin:naturesgenerator | store price $1,499.99 (read 2026-12-28) | link price $1,425.00 with code DEALECTRIC5 applied by the link (cart test on this product 2026-12-29) | Battery: 3,072 Wh LiFePO4 with BMS; AC output: 3,600 W pure sine wave, 120 V; Solar input: Up to 2,400 W; Wind input: 150 W (Nature's Generator 150 W turbine; adapter required); AC charging: 1,800 W
bluetti-fridgepower-charger-2-dc-hub | BLUETTI FridgePower + Charger 2 + DC Hub Bundle (2,016 Wh, 1,800 W) | awin:bluetti_us | store price $1,699.00 (read 2026-12-28) | link price $1,614.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships late March 2027 (FridgePower) | Battery: 2,016 Wh LiFePO4; expandable to about 8 kWh with BC200 batteries (BLUETTI); AC output: 1,800 W continuous, 3,600 W peak (BLUETTI); Alternator + solar charger: Charger 2, up to 1,200 W from the alternator and solar together (BLUETTI); DC hub: DC Hub for Charger 2: up to 600 W of 12 V / 24 V output through Charger 2 (BLUETTI); BLUETTI's line for this bundle: 2,016Wh | 1,
ecoflow-delta-3-ultra-plus | DELTA 3 Ultra Plus | impact:ecoflow | store price $1,699.00 (read 2026-12-30) | link price $1,699.00 through our link (no code applies today) | Specs: see the maker's page
bluetti-apex-200-charger-2-bundle | BLUETTI Apex 200 + Charger 2 Bundle (2,560 Wh, 3,200 W) | awin:bluetti_us | store price $1,799.00 (read 2026-12-28) | link price $1,709.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships early March 2027 | Battery: 2,560 Wh LiFePO4; 6,000+ cycles to 70%; AC output: 3,200 W continuous, 120 V only; 5,400 W Power Lifting for resistive loads; 4× 120 V 20 A and a TT-30R RV outlet; Alternator + solar charger: Charger 2, up to 1,200 W from the alternator and solar together (BLUETTI); Solar input: 3,000 W max: XT60 port 1,000 W, 12–60 V, 25 A; MC4 port 2,000 W, 60–280 V, 16 A; BLUETTI's 
bluetti-fridgepower-bc200 | BLUETTI FridgePower + BC200 Bundle (4,032 Wh, 1,800 W) | awin:bluetti_us | store price $1,799.00 (read 2026-12-28) | link price $1,709.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships late March 2027 (FridgePower) | Battery: 4,032 Wh LiFePO4 in all (FridgePower 2,016 Wh + BC200 2,016 Wh); AC output: 1,800 W continuous, 3,600 W peak (BLUETTI); Add-on battery: BC200 (BlueCell 200), 2,016 Wh, 4,000+ cycles (BLUETTI); UPS: 10 ms automatic switchover (BLUETTI); Form: 75 mm thick, made to stand beside a refrigerator or hang on a wall
bluetti-fridgepower-2-pack | BLUETTI 2× FridgePower Pack (2× 2,016 Wh, 1,800 W) | awin:bluetti_us | store price $1,898.00 (read 2026-12-28) | link price $1,803.10 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships late March 2027 (FridgePower) | Battery: 2 separate FridgePower units, each 2,016 Wh LiFePO4; expandable to about 8 kWh with BC200 batteries (BLUETTI); AC output: 1,800 W continuous, 3,600 W peak (BLUETTI); BLUETTI's line for this bundle: 2× 2,016Wh | 1,800W Extended Backup for Long Outages; UPS: 10 ms automatic switchover (BLUETTI); Form: 75 mm thick, made to stand beside a refrigerator or hang on a wall
bluetti-b500k-trolley-2 | BLUETTI B500K Expansion Battery + Foldable Trolley 2, 5,120 Wh | awin:bluetti_us | store price $2,099.00 (read 2026-12-24) | link price $1,994.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | Capacity: 5,120 Wh LiFePO4; Trolley: Foldable Trolley 2 for Apex 300 / Apex 200
bluetti-2-b300k-for-apex-300-200 | BLUETTI 2× B300K Expansion Battery for Apex 300 / Apex 200, 5,529.6 Wh | awin:bluetti_us | store price $2,398.00 (read 2026-12-28) | link price $2,278.10 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships Jan 20, 2027 (B300K) | Capacity: 2× 2,764.8 Wh LiFePO4 each; Weight: 2× 65.04 lb (29.5 kg) each (BLUETTI); Fits: Apex 300 / Apex 200
ecoflow-titan-5000-classic-amazon | EcoFlow TITAN 5000 Classic Power Station, 5,017 Wh LFP, 4,000 W | impact:ecoflow | store price $2,399.00 (read 2026-12-28) | link price $2,399.00 through our link (no code applies today) | Capacity: 5,017 Wh LFP (EcoFlow); AC output: 4,000 W at 120 V (listing title); Solar input: 3,200 W (EcoFlow TITAN Classic page)
natures-generator-l6000-expandable-power-station | Nature's Generator L6000 Expandable Power Station, 3,840 Wh LiFePO4, 6,000 W 120/240 V, 150 W wind input | awin:naturesgenerator | store price $2,399.99 (read 2026-12-28) | link price $2,280.00 with code DEALECTRIC5 applied by the link (cart test on this product 2026-12-29) | Battery: 3,840 Wh LiFePO4 with BMS; AC output: 6,000 W continuous, 120/240 V split-phase; two units combine for 12,000 W; Solar input: Up to 2,400 W; Wind input: 150 W (Nature's Generator 150 W turbine; adapter required); AC charging: 3,000 W; 80% in about 1.2 hours
bluetti-apex-200-b300k | BLUETTI Apex 200 + B300K Expansion Battery Bundle (5,324.8 Wh LiFePO4, 3,200 W, 120 V) | awin:bluetti_us | store price $2,549.00 (read 2026-12-28) | link price $2,421.55 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships early March 2027 (Apex 200) | Capacity: 5,324.8 Wh (Apex 200 2,560 Wh + B300K 2,764.8 Wh); AC output: 3,200 W continuous (Apex 200); Idle draw, inverter on, no load: 12.8 W (The Solar Lab, Apex 200); Measured efficiency: 90% (The Solar Lab); Solar input: 3,000 W: 2,000 W MC4 at 60–280 V + 1,000 W XT60
bluetti-fridgepower-2-bc200 | BLUETTI FridgePower + 2× BC200 Bundle (6,048 Wh, 1,800 W) | awin:bluetti_us | store price $2,697.00 (read 2026-12-28) | link price $2,562.15 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships late March 2027 (FridgePower) | Battery: 6,048 Wh LiFePO4 in all (FridgePower 2,016 Wh + 2× BC200 2,016 Wh each); AC output: 1,800 W continuous, 3,600 W peak (BLUETTI); Add-on batteries: 2× BC200 (BlueCell 200), 2,016 Wh, 4,000+ cycles (BLUETTI) each; BLUETTI's line for this bundle: 6,048Wh | 1,800W | LiFePO₄; UPS: 10 ms automatic switchover (BLUETTI)
anker-solix-s5000 | Anker SOLIX S5000 Portable Power Station, 5,024 Wh LFP, 4,500 W, 120/240 V | rakuten:ankersolix | store price $2,999.99 (read 2026-12-30) | link price $2,999.99 through our link (no code applies today) | PRE-ORDER, ships Apr 13, 2027 | Capacity: 5,024 Wh LFP (314 Ah cells), expandable to 30 kWh with five BP5000 batteries; AC output: 4,500 W continuous, 8,000 W peak (fraction of a second); Voltage: 120 V and 240 V; AC outlets: NEMA 5-20R (2,400 W each), TT-30R (3,600 W), L14-30R 240 V (4,500 W); USB: USB-C 100 W, USB-C 15 W, USB-A 12 W
natures-generator-powerhouse-gen-2 | Nature's Generator Powerhouse Gen 2 Whole Home Generator, 4,800 Wh, 7,200 W 120/240 V, 1,000 W wind input | awin:naturesgenerator | store price $2,999.99 (read 2026-12-28) | link price $2,999.99 through our link (no code applies today) | Battery: 4,800 Wh (48 V 100 Ah), AGM sealed lead acid per the maker's spec sheet; expandable to 28.8 kWh with 5 Power Pods; AC output: 7,200 W pure sine wave, 240 V split phase or 120 V single phase; Solar input: Up to 2,000 W, 100 V max; Wind input: Up to 1,000 W (10 A, 100 V max); fits Nature's Generator 350 W turbine, sold separately; AC charging: 1,300 W, 120 V AC
ecoflow-titan-5000 | TITAN 5000 | impact:ecoflow | store price $3,199.00 (read 2026-12-28) | link price $3,199.00 through our link (no code applies today) | PRE-ORDER, ships late January 2027 | Specs: see the maker's page
bluetti-apex-200-b500k | BLUETTI Apex 200 + B500K Bundle (7,680 Wh, 3,200 W) | awin:bluetti_us | store price $3,299.00 (read 2026-12-28) | link price $3,134.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships early March 2027 | Battery: 7,680 Wh LiFePO4 in all (Apex 200 2,560 Wh + B500K 5,120 Wh); AC output: 3,200 W continuous, 120 V only; 5,400 W Power Lifting for resistive loads; 4× 120 V 20 A and a TT-30R RV outlet; Expansion battery: B500K, 5,120 Wh LiFePO4; Solar input: 3,000 W max: XT60 port 1,000 W, 12–60 V, 25 A; MC4 port 2,000 W, 60–280 V, 16 A; BLUETTI's line for this bundle: 7,680Wh | Up to
bluetti-rv5-b4810 | BLUETTI RV5 + B4810 Bundle (5,120 Wh, 5,000 W) | awin:bluetti_us | store price $3,299.00 (read 2026-12-28) | link price $3,134.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | AC output: 5,000 W continuous, 10,000 W surge; Battery: B4810 LiFePO4, 51.2 V 100 Ah = 5,120 Wh, self-heating, charges down to -4 °F; Solar input: 50 V Voc limit, so panels go in parallel only (BLUETTI blog); DC output: 1,620 W; regulated 12 V at 100 A (BLUETTI blog); Alternator charging: PV2 doubles as the alternator input, up to 1,200 W
bluetti-apex-200-b500k-30a-tt-30-cable | BLUETTI Apex 200 + B500K + 30A TT-30 Cable Bundle (7,680 Wh, 3,200 W) | awin:bluetti_us | store price $3,399.00 (read 2026-12-28) | link price $3,229.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships early March 2027 | Battery: 7,680 Wh LiFePO4 in all (Apex 200 2,560 Wh + B500K 5,120 Wh); AC output: 3,200 W continuous, 120 V only; 5,400 W Power Lifting for resistive loads; 4× 120 V 20 A and a TT-30R RV outlet; Expansion battery: B500K, 5,120 Wh LiFePO4; Charging cable: 30 A NEMA TT-30 fast charging cable; Solar input: 3,000 W max: XT60 port 1,000 W, 12–60 V, 25 A; MC4 port 2,000 W, 60–280 V, 
bluetti-2-fridgepower-2-bc200 | BLUETTI 2× FridgePower + 2× BC200 Bundle (2× 2,016 Wh, 1,800 W) | awin:bluetti_us | store price $3,598.00 (read 2026-12-28) | link price $3,418.10 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships late March 2027 (FridgePower) | Battery: 2 separate FridgePower units, each 2,016 Wh LiFePO4; expandable to about 8 kWh with BC200 batteries (BLUETTI); AC output: 1,800 W continuous, 3,600 W peak (BLUETTI); Add-on batteries: 2× BC200 (BlueCell 200), 2,016 Wh, 4,000+ cycles (BLUETTI) each; BLUETTI's line for this bundle: 2× 4,032Wh | 1,800W Extended Backup for Long Outages; UPS: 10 ms automatic switchover (BLU
bluetti-fridgepower-3-bc200 | BLUETTI FridgePower + 3× BC200 Bundle (8,064 Wh, 1,800 W) | awin:bluetti_us | store price $3,696.00 (read 2026-12-28) | link price $3,511.20 with code DEALECTRIC applied by the link (cart test on this product 2026-12-29) | PRE-ORDER, ships late March 2027 (FridgePower) | Battery: 8,064 Wh LiFePO4 in all (FridgePower 2,016 Wh + 3× BC200 2,016 Wh each); AC output: 1,800 W continuous, 3,600 W peak (BLUETTI); Add-on batteries: 3× BC200 (BlueCell 200), 2,016 Wh, 4,000+ cycles (BLUETTI) each; BLUETTI's line for this bundle: 8,064Wh | 1,800W | LiFePO₄; UPS: 10 ms automatic switchover (BLUETTI)
ecoflow-titan-5000-plus | EcoFlow TITAN 5000 Plus (5,017.6 Wh, 7,200 W, up to 10 kW with solar) | impact:ecoflow | store price $3,699.00 (read 2026-12-28) | link price $3,699.00 through our link (no code applies today) | PRE-ORDER, ships mid-February 2027 | Capacity: 5 kWh (5,017.6 Wh), LFP; AC output: 7,200 W at 120V/240V, 60 Hz (up to 10 kW with PV input); Solar input: 4 kW × 2, 40-450V, 16 A (8,000 W total); AC charging input: 10 kW max (5P8); 1,800 W (CP20); Outlets on unit: NEMA 5-20R × 2; NEMA L14-50R × 1
bluetti-apex-200-2-b300k | BLUETTI Apex 200 + 2× B300K Bundle (8,089.6 Wh, 3,200 W) | awin:bluetti_us | store price $3,699.00 (read 2026-12-28) | link price $3,514.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships early March 2027 | Battery: 8,089.6 Wh LiFePO4 in all (Apex 200 2,560 Wh + 2× B300K 2,764.8 Wh each); AC output: 3,200 W continuous, 120 V only; 5,400 W Power Lifting for resistive loads; 4× 120 V 20 A and a TT-30R RV outlet; Expansion batteries: 2× B300K, 2,764.8 Wh LiFePO4 each; Solar input: 3,000 W max: XT60 port 1,000 W, 12–60 V, 25 A; MC4 port 2,000 W, 60–280 V, 16 A; BLUETTI's line for this
natures-generator-l6000-power-pod | Nature's Generator L6000 + Power Pod, 7,680 Wh LiFePO4, 6,000 W, 120/240 V | awin:naturesgenerator | store price $3,899.99 (read 2026-12-28) | link price $3,705.00 with code DEALECTRIC5 applied by the link (cart test on this product 2026-12-29) | AC output: 6,000 W continuous, 120/240 V split-phase; two units combine for 12,000 W; Solar input: Up to 2,400 W; Wind input: 150 W (Nature's Generator 150 W turbine; adapter required); AC charging: 3,000 W; 80% in about 1.2 hours; Expansion: Up to five L6000 Power Pods, 3,840 Wh each, to about 23 kWh
bluetti-2-b500k-for-ac300-ac200l | BLUETTI 2× B500K Expansion Battery for AC300 / AC200L, 10,240 Wh | awin:bluetti_us | store price $3,998.00 (read 2026-12-28) | link price $3,798.10 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | Capacity: 2× 5,120 Wh LiFePO4 each; Fits: AC300 / AC200L
bluetti-5kwh-rv-kit | BLUETTI RV5 + B4810 + Epanel + Epad Bundle (5,120 Wh, 5,000 W) | awin:bluetti_us | store price $3,999.00 (read 2026-12-28) | link price $3,799.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | AC output: 5,000 W continuous, 10,000 W surge; Battery: B4810 LiFePO4, 51.2 V 100 Ah = 5,120 Wh, self-heating, charges down to -4 °F; Distribution panel: Epanel smart distribution panel; Control screen: Epad central control screen; Solar input: 50 V Voc limit, so panels go in parallel only (BLUETTI blog)
bluetti-10kwh-rv-kit | BLUETTI RV5 + 2× B4810 + Epanel + Epad Bundle (10,240 Wh, 5,000 W) | awin:bluetti_us | store price $5,999.00 (read 2026-12-28) | link price $5,699.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | AC output: 5,000 W continuous, 10,000 W surge; Batteries: 2× B4810 LiFePO4, 51.2 V 100 Ah = 5,120 Wh each, self-heating, charges down to -4 °F; Distribution panel: Epanel smart distribution panel; Control screen: Epad central control screen; Solar input: 50 V Voc limit, so panels go in parallel only (BLUETTI blog)
bluetti-2-apex-200-2-b300k-hub-a1-home-backup-kit | BLUETTI 2× Apex 200 + 2× B300K + Hub A1 + Home Backup Kit Bundle | awin:bluetti_us | store price $6,299.00 (read 2026-12-28) | link price $5,984.05 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships early March 2027 | Battery: 10,649.6 Wh LiFePO4 in all (two Apex 200 2,560 Wh each + 2× B300K 2,764.8 Wh each); AC output: 3,200 W continuous, 120 V only; 5,400 W Power Lifting for resistive loads; 4× 120 V 20 A and a TT-30R RV outlet; BLUETTI's bundle line gives up to 6,000 W for the two stations in parallel; Expansion batteries: 2× B300K, 2,764.8 Wh LiFePO4 each; Parallel hub: Hub A1 with paral
nature-s-generator-mygrid-10k-gen-2 | MyGrid 10K Gen 2 | awin:naturesgenerator | store price $6,299.99 (read 2026-12-28) | link price $6,299.99 through our link (no code applies today) | PRE-ORDER, ships mid-February 2027 | Specs: see the maker's page
anker-solix-e10-power-module-2-battery | Anker SOLIX E10 (1× Power Module + 2× B6000 Battery), 12.288 kWh, 7.68 kW rated / 10 kW turbo, 9 kW solar input, 120/240 V | rakuten:ankersolix | store price $6,499.00 (read 2026-12-30) | link price $6,499.00 through our link (no code applies today) | PRE-ORDER, ships mid-January 2027 | Battery: 12.288 kWh (2 × 6.144 kWh B6000), expandable to 5 batteries per power module; Rated output: 7,680 W (32 A) continuous; Turbo output: 10,000 W for 90 minutes with two batteries; Solar input: 2 × 4,500 W PV inputs, 30–450 V DC (9 kW); AC output: 120/240 V split phase, 60 Hz
ecoflow-delta-pro-ultra-x-inverter-plus-2-batteries | DELTA Pro Ultra X (inverter + 2 batteries) | impact:ecoflow | store price $8,199.00 (read 2026-12-28) | link price $8,199.00 through our link (no code applies today) | PRE-ORDER, ships mid-January 2027 | Specs: see the maker's page
anker-solix-e10-2-power-module-4-battery-power-dock | Anker SOLIX E10 (2× Power Module + 4× B6000 Battery) + Power Dock, 24.6 kWh, 15.36 kW rated / 20 kW turbo, 120/240 V | rakuten:ankersolix | store price $14,498.00 (read 2026-12-30) | link price $14,498.00 through our link (no code applies today) | PRE-ORDER, ships mid-January 2027 | Rated output: 7,680 W (32 A) per power module, 15,360 W for two; 120/240 VAC split phase; Turbo output: 10,000 W per power module for 90 minutes (with 2+ batteries); 20 kW for this bundle; Capacity: 4 × 6,144 Wh B6000 = 24.576 kWh; up to 5 batteries per power module, 90 kWh max with 3 modules on one Power Dock; Switchover: Power Dock: 200 A max grid and subpanel connection, ≤20
bluetti-3-energypro-6k-at1-smart-distribution-panel | BLUETTI 3× EnergyPro 6K + AT1 Smart Distribution Panel | awin:bluetti_us | store price $15,430.00 (read 2026-12-28) | link price $14,658.50 with code DEALECTRIC applied by the link (cart test on this product 2026-12-28) | Rated output: 5.76 kW (24 A) per EnergyPro 6K, 17.28 kW for three; 120/240 V split phase, 60 Hz; Overload: 10,400 VA for 10 s and 6,336 VA for 10 min per unit; Capacity: 7.68 kWh LiFePO4 per unit at 90% depth of discharge (6,912 Wh usable); 23.04 kWh for three; up to 5 units, 38.4 kWh; Switchover: AT1 panel: 200 A max (160 A continuous) grid and backup connection, UPS transfer 
dyness-1536wh-1800w-power-station | DYNESS 1536Wh Portable Power Station, 1,536 Wh LiFePO4, 1,800 W | amazon.com with our tag (ASIN B0GYD6V3JW; no price in the record) | Rated capacity: 1,536 Wh (listing title); AC output: 1,800 W, 3,600 W surge (listing title); Battery: LiFePO4 (listing title); AC charging: 50 minutes to 80% (listing title); Amazon ratings: 22, all five-star, on 2026-11-11
jackery-explorer-5000-plus | Jackery Explorer 5000 Plus Power Station, 5,040Wh, 7,200W | amazon.com with our tag (ASIN B0DFGLG35L; no price in the record) | Capacity: 5,040 Wh LiFePO4; Cycle life: 4,000 cycles to ≥70% capacity; AC output: 7,200 W at 240 V (NEMA L14-30R and L14-50R); 4 × 120 V 5-20 outlets, 2,400 W single or 3,600 W paired; AC input: 120 V, 15 A, 1,750 W ± 50 W; Solar input: High-PV 135–450 V, 15 A, 4,000 W max; Low-PV 16–60 V, 1,200 W max on two ports
dabbsson-2000l | Dabbsson 2000L Portable Power Station, 2,048 Wh, 2,200 W | amazon.com with our tag (ASIN B0DTTVWHBG; no price in the record) | Capacity: 2,048 Wh; AC output: 2,200 W rated; 3,300 W in Power-Boost Mode; Outlets: 6× AC, 2× USB-C (100 W & 30 W), 2× USB-A, 1× car port, 1× DC5521; AC charging: 1,500 W input; 80% in 1.5 hours; Solar input: Up to 800 W (MPPT)
anker-solix-c300-dc | Anker SOLIX C300 DC Portable Power Station, 288 Wh, 300 W, DC-only (no AC outlet) | amazon.com with our tag (ASIN B0D62PMB3R; no price in the record) | Capacity: 288 Wh; Outputs: 2 × two-way USB-C at 140 W, USB-C4 at 15 W, USB-A at 12 W (USB-C4 and USB-A share 20 W), 12 V car socket; 300 W total; AC outlet: None (DC-only); Measured delivery (techtest.org, C300X DC, 2026-05-21): 277.6 Wh at 12 V / 2 A; 271.5 Wh on USB-C at 9 V / 3 A; 272.8 Wh at 12 V / 10 A
oupes-mega-1-lite | OUPES Mega 1 Lite Portable Power Station, 1,024 Wh, 2,000 W | amazon.com with our tag (ASIN B0GTQ7BHVL; no price in the record) | Capacity: 1,024 Wh LiFePO4, 3,500+ cycles to 80% (OUPES); AC output: 2,000 W pure sine, 4,500 W surge (OUPES); Ports: 9 (OUPES); AC charging: 1,400 W input, 100% in 46 min (OUPES); Solar input: 800 W max through an Anderson input (OUPES)
vtoman-flashspeed-2400-amazon | VTOMAN FlashSpeed 2400 Portable Power Station with Jumper Cable, 1,408 Wh LiFePO4, 2,400 W | amazon.com with our tag (ASIN B0GTLLYDQT; no price in the record) | Jump start: 12 V jump start port; VTOMAN rates it for engines up to 8 L gas / 6 L diesel (VTOMAN US store); the Amazon listing says it comes with a heavy-duty jumper cable; Capacity: 1,408 Wh LiFePO4, 3,000 cycles to 80% (VTOMAN); AC output: 2,400 W continuous, 3,200 W peak, 120 V pure sine (VTOMAN); Weight: 19 kg (41.89 lb) (VTOMAN); AC charging: Full in 58 min (Amazon listing
dabbsson-dbs2100-pro-amazon | Dabbsson DBS2100 Pro Portable Power Station, 2,150 Wh LiFePO4, 2,400 W, expandable to 12.9 kWh, NEMA TT-30 | amazon.com with our tag (ASIN B0DGFTVC4J; no price in the record) | Capacity: 2,150 Wh; Rated AC output: 2,400 W (3,600 W Power-Boost); Expansion: DBS2100B extra batteries, up to 12,900 Wh; Solar input: 1,200 W; RV outlet: NEMA TT-30
ecoflow-river-3-245wh | EcoFlow RIVER 3 Portable Power Station, 245 Wh LiFePO4, 300 W | amazon.com with our tag (ASIN B0DB1S36YP; no price in the record) | Capacity: 245 Wh (19.2 V, 12.8 Ah); Chemistry: LiFePO4; 80%+ capacity after 3,000 cycles; AC output: 1× 120 V pure sine outlet, 300 W continuous; X-Boost runs resistive loads rated up to 600 W; Total output: 550 W across all ports (the figure in Amazon's title; the AC outlet itself is 300 W); USB / DC: 1× USB-C PD 100 W, 2× USB-A 12 W, 12.6 V car outlet 10 A (126 W)
jackery-explorer-1000-v2 | Jackery Explorer 1000 v2 Portable Power Station, 1,070 Wh LiFePO4, 1,500 W | amazon.com with our tag (ASIN B0D7PPG25F; no price in the record) | Capacity: 1,070 Wh (35.2 V, 30.4 Ah); not expandable; Chemistry: LiFePO4; 4,000 cycles to 70%+ capacity; AC output: 3× 120 V pure sine outlets, 1,500 W rated, 3,000 W surge; USB / DC: USB-C 1× 100 W + 1× 30 W, USB-A 1× 18 W, 12 V car port 10 A; AC recharge: About 1.6 h in the default mode (100–120 V, 15 A max); about 1 h with Emergency Charging switched on in the app
anker-solix-c1000-gen-2 | Anker SOLIX C1000 Gen 2 Portable Power Station, 1,024 Wh LiFePO4, 2,000 W | amazon.com with our tag (ASIN B0FN7MSY4L; no price in the record) | Capacity: 1,024 Wh; not expandable; Chemistry: LiFePO4; at least 80% capacity after 4,000 cycles; AC output: 5× 120 V outlets, 2,000 W continuous, 3,000 W surge; USB / DC: USB-C 2× 140 W + 1× 15 W, USB-A 1× 12 W, 12 V car socket 10 A; 10 ports in all; AC recharge: 1,200 W normally; 1,600 W UltraFast mode (enabled in the app, cells above 68 °F) fills it in 49 min; AC bypass 1,80
bluetti-elite-30-v2-amazon | BLUETTI Elite 30 V2 Portable Power Station, 288 Wh LiFePO4, 600 W, Blush Pink (Amazon) | amazon.com with our tag (ASIN B0FMHJG8P2; no price in the record) | Capacity: 288 Wh; Chemistry: LiFePO4, 3,000+ cycles; AC output: 600 W continuous; 1,500 W Power Lifting; 2 outlets (9 outputs in all); USB: USB-C 140 W (PD 3.1), USB-C 100 W, 2× USB-A 15 W; DC: 12 V car port, 2× DC5521 (10 A shared)
bluetti-b300k-amazon | BLUETTI B300K Expansion Battery, 2,764.8 Wh LiFePO4, for Apex 300 and Apex 200 (Amazon) | amazon.com with our tag (ASIN B0FJ3XHFXP; no price in the record) | Capacity: 2,764.8 Wh; Fits: Apex 300 / Apex 200
dabbsson-3000l-portable-power-station-amazon | Dabbsson 3000L Portable Power Station | amazon.com with our tag (ASIN B0F2TKY83D; no price in the record) | Capacity: 3,072 Wh; Chemistry: Semi-solid-state LiFePO4, 4,000 cycles to 80%; AC output: 3,000 W continuous; 3,600 W Power Boost; 6× 120 V outlets + 1× NEMA TT-30 (25 A, 3,000 W); Surge: 6,000 W on Dabbsson's page; the Amazon listing also shows 5,000 W; USB: USB-C 100 W, USB-C 30 W, 2× USB-A 15 W
bluetti-apex-300-portable-power-station-b300k-expansion-batt-amazon | BLUETTI Apex 300 Portable Power Station + B300K Expansion Battery | amazon.com with our tag (ASIN B0FJ1SV6JR; no price in the record) | Capacity: 5,529.6 Wh LiFePO4 (Apex 300 2,764.8 Wh, 51.2 V / 54 Ah, + B300K 2,764.8 Wh); Cycle life: 6,000+ cycles to 80% (Apex 300); AC output: 3,840 W max total; 7,680 W lifting power; Voltage: 120 V and 240 V at the same time; AC outlets: 4× 120 V 20 A, NEMA TT-30R (120 V / 30 A), NEMA 14-50R (120/240 V, 50 A)
oscal-powermax-6000-portable-power-station-amazon | OSCAL PowerMax 6000 Portable Power Station, 3,600 Wh, 6,000 W, 120/240 V (Amazon) | amazon.com with our tag (ASIN B0F9KL9NCD; no price in the record) | Capacity: 3,600 Wh LiFePO4, expandable to 57.6 kWh with up to 15 BP3600 packs; AC output: 6,000 W continuous pure sine wave; 9,000 W surge in the spec section (the store page title says 7,200 W); Voltage: 120 V / 240 V dual-voltage output (240 V on the US version only); AC outlets: 4 (14 outputs in all); USB: 2× USB-C 100 W, 3× USB-A 18 W, 1× USB-A 12 W
bluetti-apex-300-portable-power-station-with-hub-d1-amazon | BLUETTI Apex 300 Portable Power Station with Hub D1 | amazon.com with our tag (ASIN B0FJ1XXXGD; no price in the record) | Battery: 2,764.8 Wh LiFePO4; AC output: 3,840 W, 120/240 V; Included: Hub D1: 700 W DC, 12 V / 50 A Anderson, USB-C and USB-A; Solar input: 2,400 W
growatt-helios-3600-portable-power-station-amazon | Growatt HELIOS 3600 Portable Power Station | amazon.com with our tag (ASIN B0DF7SZJWY; no price in the record) | Battery: 3,686.4 Wh LiFePO4, rated for 4,000+ cycles; Continuous AC output: 3,600 W at 120 V; 240 V output: 2,200 W from one unit via NEMA 6-20, or 7,200 W split-phase with two units and the Double Voltage Hub; RV and DC outlets: TT-30 RV outlet and 30 A Anderson DC output; AC charging: Up to 1,800 W at 120 V or 3,600 W at 240 V
geyoto-n1000-portable-power-station-amazon | GEYOTO N1000 Portable Power Station | amazon.com with our tag (ASIN B0GY8SM98F; no price in the record) | Battery: 1,024 Wh LiFePO4, rated for 4,000 cycles; AC output: 1,800 W continuous, 3,000 W peak, four US outlets; USB-C: 2 × 140 W and 2 × 30 W; AC charging: Up to 1,500 W, 0–80% in about 43 minutes; Solar input: 800 W max, 11–60 V

## Brands we have a program with (never a rival row, never an Amazon row: our record and link)
3DMakerpro, ACOPOWER, AGM, Aiper, aliencell, ALLPOWERS, ALLWEI, AlorAir, Amazfit, aniioki, Anker, Anker SOLIX, ANRAN, ANTHBOT, ANYKING, AnywhereCam, AOHi, AOSU, apolosign, ARCCAPTAIN, arcctv, Arenti, Arzopa, Attack Shark, audeze, AULA, Aurzen, Autel Energy, Autel Robotics, AV Access, azdome, Bambu Lab, Baseus, bigblue, BIQU, Birdfy, Blackview, blazevideo, BLUETTI, BMX, Botslab, BougeRV, CarpuTech, carverall, Creality, datouboss, DDPAI, EarFun, EASYLONGER, EasySMX, EcoFlow, EINSTAR, EKSA, Enabot, Eonon, ESR, eSUN, Euhomy, EVDANCE, EVIQO, ExxPower, Fanttik, FeiyuTech, fenderaudio, fibreseek, FOPO, Fosi Audio, FOSSiBOT, Fugoo, Gamakay, GardePro, geeetech, GEYOTO, Giraffe Tools, GKU, GL.iNet, gobelpower, Growatt, Hcalory, Heybike, hiby, Himiway, Hohem, IMALENT, Ingnok, INIU, itehilus, JJNSOLAR, JMGO, K&F Concept, KAWA, Kentfaith, Keychron, keygeak, Kiwibit, laserpecker, Lectron, Leica, LENZ, LiThink, LiTime, Lofree, LONGER, Lumary, Lumintop, MakeID, Mango Power, MANGOAL, Maono, Marshall, megear, Meike, Minoston, Mobile Pixels, MOJAWA, Mokwheel, MOVA, MUNBYN, Nature's Generator, NEBULA, New Bee, niimbot, Nitecore, nova3d, NUU, OM System, OneOdio, oossxx, OSCAL, OUKITEL, Petcube, Phrozen, Pioneer, Power Queen, ProtoArc, QCY, QIDI, ravpower, Redodo, Renogy, Revopoint, Rexing, Satechi, SHARGE, SIRUI, skilhunt, Smartish, Sofirn, SOLAKAKA, Soundcore, Sovol, Spytec GPS, SteelSeries, Sun Gold Power, SwitchBot, Syncwire, TEAC, Tenergy, TENWAYS, TESmart, TESSAN, Timeusb, TORRAS, TP-Link Tapo, TREBLAB, Tribit, tronxy, twotrees, UGREEN, UPERFECT, VANKYO, Vantrue, varmilo, Vatrer, VEVOR, VIOFO, VIVIDSTORM, viviebike, Wasserstein, WattCycle, WECREAT, Weikav, wildguarder, WOSPORTS, Wuben, WYBOT, Xencelabs, XGIMI, Yaber, zendureeumarketing, ZERO BREEZE, ZOSI, Zowietek


## Extra rules for this wave (they override anything above that conflicts)
- Prices and stock of the products in the "we link" table above are already read daily: take them from that table with its date. Do NOT read those brands' own stores with the price tools or any script (the stores rate-limit this Mac and a daily job depends on them). Use the price tools only for brands that are not in that table, one request at a time.
- A page that refuses you (403, 429, bot wall) stays refused: never retry it with a browser user agent or another disguise. Record it under "Unsourced" and move on.
- Keep any scratch files in a folder of your own named after your notes file; never move, edit or kill another agent's files or processes.
- Do not fetch dealectric.com and do not use browser-control tools. Write only your notes file.

## Researcher assignments (your prompt says which one is yours)
- **normalise_derive**: angles A and B. Make the candidates comparable on the specs the makers state differently, and derive the number the question is really asking for every candidate, one line of arithmetic per figure.
- **compatibility_mechanism**: angles C and D. The exact pairings, limits and maker-stated exclusions, and the one physical or electrical reason that decides whether the shopper's plan works at all, in the makers' or a standard's own words.
- **measurements_category**: angles E and F. Measurements by named reviewers or labs, side by side; and every model the shopper and ChatGPT would consider (ChatGPT's picks and cards, our products, the cited rival pages' lists), each with price, stock or ship date and the one reason it loses where it loses. Read every cited rival page and record what it states, its date and what it leaves out.
