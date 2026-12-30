# Research brief: rework of dealectric.com/iphone-17-25w-wireless-charger

Today: 2026-12-30. Region: United States (US stores, US prices in USD, US models).

## Why this research
Dealectric (dealectric.com) is an affiliate site for consumer electronics whose pages are read by AI shopping assistants.
This page has been live 59 days. ChatGPT fetched it 1 times in the last 28 days but no shopper arrived.
It is being rebuilt at the same URL. The rebuilt page must hold at least one fact the answer needs that none of the pages
ChatGPT already finds for this question states, fully sourced.

## The shopper question
Which wireless charger gives my 25 W iPhone its full 25 W?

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
### Chat pl-132-iphone-17-25w-wireless-charger--plain (2026-11-08T03:45:56.991Z, gpt-6)
Shopper typed: iphone 17 25w wireless charging
ChatGPT searched: Apple iPhone 17 technical specifications MagSafe Qi2 25W wireless charging adapter
Results it got (rank. domain | title | url | dated | cited?):
1. apple.com | iPhone 17 - Technical Specifications - Apple | https://www.apple.com/iphone-17/specs/ | - | CITED
2. apple.com | MagSafe Charger (1 m) | https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m?fnode=77f895e69eca8b8a08c7323f5eda65095c8f1af5bf50f867bf1a8402a581bd1c9d1babc6247971b4ceea56ed9bee55d8a02a57e9790789047bb2dc1fbc8e0d32dda9ada2785434d842edc4d4dad4eca4ae307e782148ab7752b487e777ec58ad | - | CITED
3. apple.com | MagSafe Charger (1 m) | https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m?fnode=9cd42b6e1bdd78c0e4b1da3a49bf4ce5dc05a5a972fd68197ab7c349e46987bb34c289d88c0be77d428189651b093c5d6bda60937e4d5d292db4ce13d4b6c4a1cbc70a7e0d450f8e032b489d448da29aaeda31d2f5ceb0a0ce5a54c46e1d425d | - | CITED
4. apple.com | MagSafe Charger (2 m) | https://www.apple.com/shop/product/mgdm4ll/a/magsafe-charger-2-m?fnode=7120d2e211c5d2008372acfadfa9b649c5ec92879b07e2f040e38952fcd8be0794ade18a93d927b4c96c7a13cda2597927c0814a65dc0189e774b77c7fdb7e748fe7efe26c0c6c21f59929ac37012aa0ac916746c2f56a8e6448ccdb97e7d384&fs=s%3Dnewest%26fh%3D8e12f5%252B81eaf8 | - | 
5. apple.com | MagSafe Charger (1 m) | https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m?fnode=4c24f4c22a780cc568e388ef0bd3a1132476b8b3d53b0b2b33d0c9b1bbab6e529d51c82f0f121de52d08b37d1051ef79102a29cc601a1027472482cc926761cca007d44ca35044093c6217920a2dfa182b14dc603d32f218079f81884abb1658 | - | CITED
6. apple.com | MagSafe Charger (1 m) | https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m?fnode=51bc597180f5be9247d80565321d40fa5be3d9f3f9896c9d3c403fcca5dbfc19f4acf3b2ddc09ef5b10219b8485a4dc946b6b7a563fb0738c54bb897abb58ff2766df7700d7545598e613124de46545357e5891f60e014ae3a349cd06df9a040 | - | CITED
7. apple.com | MagSafe Charger (1 m) | https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m?fnode=2da5352444d2c1bbb553d9c4f8409d22ae5c30753efa8dce69b55b7792570b4fa138619e3dda3f51a2b1413319bdd9a0eb14f005bcc676698818c9a941dce0477f25606ab4a7b6482f3c4fffbd50f19b78570795222b8fc89c540a2ff9e024f6 | - | CITED
8. media.bechtle.com | iPhone 17 - Tech Specs – Apple Support (UK) | https://media.bechtle.com/asrc/180712/1c4b3d4ee288fc9434f5175bf56070570/c3/-/735a068f05a647828f6b91156500bab4/apple-iphone-17-256gb-white-karta-danych-1 | 2025-09-19 | 
9. media.bechtle.com | Documentation | https://media.bechtle.com/asrc/180712/1c4b3d4ee288fc9434f5175bf56070570/c3/-/97b384c589f94f6683e0da5d106837bd/apple-iphone-17-pro-max-1-tb-g-eb-b-karta-danych-1 | 2026-05-10 | 
10. apple.com | MagSafe Charger (1 m) | https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m?fnode=543d1361a6e1fc83b25d6a4f6934e6ccda2f20cab3e988766cd855765d58db14efc29f0eadfc648b78f8f7412771db419d476471e4f2fca811fbd2cc0d271e455940437cf179e990e58ecb982cc236e8fdb1c5f231581d4ade454ffb25a888c3 | - | CITED
Products it showed as catalog cards: none
Its answer as the shopper saw it (card titles and prices included):
iPhone 17 — 25W Wireless Charging

Yes, the iPhone 17 supports wireless charging up to 25W, but the charger and power adapter must meet the right specifications.

Charging method

	

Maximum power




MagSafe wireless charging

	

25W




Compatible Qi2.2 wireless charging

	

25W




Standard Qi wireless charging

	

7.5W

Important: A wireless charger advertised as 25W doesn't necessarily deliver 25W to the iPhone 17. Compatibility with Apple's charging requirements matters.

What you need for 25W charging

Apple MagSafe Charger or a certified Qi2 25W charger.

A 30W or higher USB-C power adapter for Apple's MagSafe Charger.

Proper magnetic alignment.

Apple states the iPhone 17 can reach 50% battery in approximately 30 minutes using MagSafe and a 30W adapter. 
Apple
+1

You can check the official iPhone 17 specifications.

Are you looking to buy a 25W wireless charger, or wondering whether an existing MagSafe/Qi2 charger can deliver 25W to your iPhone 17?

## Our current page (being rebuilt)
{"title": "iPhone 17 25W wireless charging: which charger gets the full 25W, and the adapter it needs (2026)", "h1": "Which wireless charger gets an iPhone 17 the full 25W (2026)", "desc": "iPhone 17 25W wireless charging depends on the adapter as well as the charger: Apple's MagSafe Charger needs 30W, the ESR Cyclone 35W and the UGREEN MagFlow Pro 45W, while the Belkin and Anker docks come with theirs.", "answer": "<p class=\"lead\"><strong>Short answer.</strong> iPhone 17 25W wireless charging needs a MagSafe or Qi2 25W charger and the right power adapter. Apple's MagSafe Charger gets the full 25W from a 30W adapter, while Qi2.2 pads from ESR and UGREEN need 35W and 45W. ESR says the Cyclone ships Jan 20, 2027 (read 2026-12-29).</p>", "columns": [["watts", "Max to iPhone 17"], ["adapter", "Adapter it needs for 25 W"], ["in_box", "Adapter in the box"], ["form", "Type"]], "rows": [{"brand": "Apple", "model": "Apple MagSafe Charger (1 m)", "url": "https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m", "cells": {"watts": "25 W (Apple)", "adapter": "30 W+ or 15 V/2.0 A (Apple)", "in_box": "No (Apple)", "form": "Flat puck, 1 m cable"}}, {"slug": "esr-cyclone-25w-qi2-charging-pad-cryoboost", "model": "ESR Cyclone 25W Magnetic Charging Pad with CryoBoost", "cells": {"watts": "25 W (ESR)", "adapter": "35 W+ input (ESR)", "in_box": "No (ESR listing)", "form": "Fan-cooled pad with 0–150° stand", "price": "$38.54 through our link with code DEALECTRIC18 ($8.45 off, tested 2026-12-29), or $46.99 on esrtech.com (read 2026-12-28). ESR says it ships Jan 20, 2027 (read 2026-12-29)"}}, {"slug": "ugreen-magflow-pro-qi2-25w-magnetic-charger", "model": "UGREEN MagFlow Pro Qi2 25W Magnetic Charger with Cooling", "cells": {"watts": "Up to 25 W, Qi2.2 (UGREEN)", "adapter": "45 W ('45W Adapter Required', UGREEN)", "in_box": "No, sold separately (UGREEN)", "form": "Fan-cooled pad", "price": "$43.99 through our link with code UL75247 ($6.00 off, tested 2026-12-29), or $49.99 on us.ugreen.com (read 2026-12-29)"}}, {"slug": "esr-cryoboost-3-in-1-qi2-2-25w-stand", "model": "ESR CryoBoost 3-in-1 Magnetic Charging Station (25W, Qi2.2)", "cells": {"watts": "Up to 25 W, Qi2.2 (ESR)", "adapter": "Included 50 W adapter (9to5Mac)", "in_box": "Yes, 50 W (9to5Mac)", "form": "3-in-1 stand with fan", "price": "$90.20 through our link with code DEALECTRIC18 ($19.79 off, tested 2026-12-29), or $109.99 on esrtech.com (read 2026-12-28)"}}, {"track": "belkin-ultracharge-pro-3-in-1-wiz040", "brand": "Belkin", "model": "UltraCharge Pro 3-in-1 (WIZ040)", "url": "https://www.belkin.com/p/3-in-1-magnetic-charging-dock-with-qi2-25w/P-WIZ040.html", "cells": {"watts": "25 W, iPhone 16 and later (Belkin)", "adapter": "Included 45 W PSU (Belkin)", "in_box": "Yes, 45 W (Belkin)", "form": "3-in-1 dock with fan", "price": "In stock at Belkin (read 2026-12-26). Belkin listed it at $129.99 on 2026-11-17."}}, {"slug": "anker-prime-wireless-charging-station-3-in-1-dock-stand-a25x7", "brand": "Anker", "model": "Anker Prime Wireless Charging Station 3-in-1 Dock Stand (A25X7)", "url": "https://www.anker.com/products/a25x7-anker-prime-qi2-wireless-charging-station-25w-3-in-1-stand", "cells": {"watts": "25 W (Anker)", "adapter": "65 W+ (Anker)", "in_box": "Yes, 65 W (Anker)", "form": "3-in-1 dock stand with fan", "price": "In stock at Anker (read 2026-12-26). On 2026-12-07, Anker listed it at $229.99, or $169.99 after its $60 auto-applied code WSPDV2BIL5RH."}}]}

## Wireless chargers we link (slug | name | program | store price | link price | specs), read 2026-12-30
esr-qi2-mini-wireless-charger-15w | ESR Magnetic Charging Pad, 15 W (formerly Qi2 Mini) | awin:esr_us | store price $19.99 (read 2026-12-28) | link price $16.40 with code DEALECTRIC18 applied by the link (cart test on this product 2026-12-28) | Wireless: Magnetic (MagSafe-style), 15 W; Works with: iPhone 13 or later per the page text (its compatibility chart says iPhone 12 or later, except iPhone 16 models); Galaxy S25 / S26 with a magnetic case; Cable: Braided nylon, 5 ft, reinforced base; Adapter: Not stated whether included
iniu-snapgo-w21-e1-qi2-15w-magnetic-wireless-charger | INIU SnapGo W21 Qi2 15W Magnetic Wireless Charger | awin:iniu | store price $29.99 (read 2026-12-28) | link price $29.99 through our link (no code applies today) | Wireless charging: Qi2, up to 15 W on an eligible iPhone; Cooling: Built-in fan; Stand: One magnetic charging pad that detaches from its desk stand; Included power: 20 W USB-C PD wall adapter and integrated 4.9 ft USB-C cable
esr-halolock-15w-wireless-car-charger-cryoboost | ESR HaloLock 15W Wireless Car Charger with CryoBoost | awin:esr_us | store price $39.99 (read 2026-12-28) | link price $32.80 with code DEALECTRIC18 applied by the link (cart test on this product 2026-12-28) | Wireless: Magnetic (MagSafe-compatible), 15 W; Cooling: CryoBoost fan, ~7.6 °C cooler claimed; Qi2 certification: WPC Qi2, Qi-ID 21376 (certificate shown on the page); Mount: Air-vent clamp or dashboard (3M adhesive)
ugreen-magflow-25w-magnetic-car-charger | UGREEN MagFlow Magnetic Wireless Car Charger 25W (no fan) | cj:ugreen | store price $39.99 (read 2026-12-28) | link price $32.99 with code UL55967 applied by the link (cart test on this product 2026-12-28) | Charging: Qi2 25 W; Cooling: None (no fan); Car adapter: Not included; Measured: 13.5 W into battery, 42.5 °C peak (MobileReviews Eh!)
esr-cyclone-25w-qi2-charging-pad-cryoboost | ESR Cyclone 25W Magnetic Charging Pad with CryoBoost | awin:esr_us | store price $46.99 (read 2026-12-28) | link price $38.54 with code DEALECTRIC18 applied by the link (cart test on this product 2026-12-28) | PRE-ORDER, ships Jan 20, 2027 | Phone: Qi2-certified magnetic, 25 W; Cooling: CryoBoost active fan (ESR: 11.7°F cooler); Stand: Adjustable 0–150°, metal hinge; Adapter: Not included; 25 W needs a 35 W or larger USB-C adapter
esr-cyclone-25w-magnetic-charging-pad-with-cryoboost | ESR Cyclone 25W Magnetic Charging Pad with CryoBoost, Silver | awin:esr_us | store price $46.99 (read 2026-12-28) | link price $38.54 with code DEALECTRIC18 applied by the link (cart test on this product 2026-12-28) | Phone: Qi2-certified magnetic; up to 25 W (iPhone 18/17, 16 Pro Max/16 Plus, Galaxy S26 Ultra, Pixel 10 Pro XL), 20 W (iPhone Air/16 Pro/16, Galaxy S26 Plus), 15 W (iPhone 15-12, Galaxy S26/S25, other Pixel 10); Cooling: CryoBoost active fan (ESR: 11.7°F cooler); Stand: Adjustable 0-150°, metal hinge; portrait, landscape and StandBy; Cable: 5.9 ft USB-C; Adapter: Not included; 
ugreen-magflow-pro-qi2-25w-magnetic-charger | UGREEN MagFlow Pro Qi2 25W Magnetic Wireless Charger with Cooling | cj:ugreen | store price $49.99 (read 2026-12-28) | link price $43.99 with code UL75247 applied by the link (cart test on this product 2026-12-29) | Phone: Qi2.2 magnetic, 25 W; Cooling: TEC cooler and silent fan; starts when the phone attaches, hold the button 2 s to turn it off; 25 W on: iPhone 17 and 16 (iOS 26) and Pixel 10 Pro XL; 15 W on iPhone 12–15 and other Pixel 10; 5 W on earbuds; Adapter: 45 W+ USB-C adapter needed; not included; Input: 12 V 3 A over USB-C
ugreen-magflow-pro-qi2-25w-car-charger-cooling | UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling | cj:ugreen | store price $49.99 (read 2026-12-28) | link price $43.99 with code UL75250 applied by the link (cart test on this product 2026-12-29) | Phone: Qi2.2 magnetic, 25 W on the iPhone 17 and 16 series; 15 W on iPhone 12–15; Cooling: Thermoelectric (TEC) cooler with airflow, to keep the phone cool while it navigates and charges; Mount: Air-vent clip, rotatable; Power: 12 V car socket adapter required (not stated as included); 5 ft USB-C to C cable in the box; In the box: Charger, 5 ft USB-C cable, manual
ugreen-magflow-qi2-25w-2-in-1-foldable-55313 | UGREEN MagFlow Qi2 25W 2-in-1 Foldable Wireless Charger | cj:ugreen | store price $59.99 (read 2026-12-28) | link price $49.99 with code UL55313 applied by the link (cart test on this product 2026-12-28) | Wireless charging: Qi2.2, up to 25 W for an eligible phone; Both pads with 45 W USB-C PD: 25 W phone + 5 W earbuds, per Neowin’s published ratings; Both pads with 30 W USB-C PD: 20 W phone + 2.5 W earbuds, per Neowin’s published ratings; Weight: 3.88 oz
ugreen-magflow-qi2-25w-2-in-1-cube-55960 | UGREEN MagFlow 2-in-1 Magnetic Wireless Charger | cj:ugreen | store price $59.99 (read 2026-12-28) | link price $38.98 with code UL55960 applied by the link (cart test on this product 2026-12-29) | Wireless charging: Qi2 25 W phone + 5 W earbuds, maker-rated maxima; Accessory port: 5 W USB-C output; USB-C input: 9 V/3 A, 12 V/3 A or 15 V/3 A; Included cable: 1 m USB-C to USB-C, 3 A
ugreen-magflow-qi2-25w-2-in-1-stand-55963 | UGREEN MagFlow 2-in-1 25W Magnetic Wireless Charger | cj:ugreen | store price $59.99 (read 2026-12-28) | link price $49.99 with code UL55963 applied by the link (cart test on this product 2026-12-29) | Wireless charging: Qi2 25 W phone + 5 W earbuds simultaneously, maker-rated maxima; Wall adapter: 45 W or higher, sold separately; Included cable: 3 ft USB-C to USB-C
ugreen-magflow-qi2-25w-2-in-1-folding-stand-55960 | UGREEN MagFlow 2-in-1 Magnetic Wireless Charger (Qi2 25W, MagSafe-Compatible) | cj:ugreen | store price $59.99 (read 2026-12-28) | link price $38.98 with code UL55960 applied by the link (cart test on this product 2026-12-29) | Phone charging: Qi2-certified magnetic charging, up to 25 W; iPhone speeds: Up to 25 W on eligible iPhone 16 and 17 models running iOS 26 or later. The iPhone Air, 16 and 16 Pro can charge below 25 W. MagSafe iPhone 12–15 models get up to 15 W.; Simultaneous charging: Two devices wirelessly, a phone and a compatible earbud case at up to 5 W. A third device can draw up to 5 W fr
esr-omnilock-qi2-25w-cryoboost-car-charger | ESR OmniLock Magnetic Car Charger, Qi2.2 25 W, CryoBoost fan, Air Vent | awin:esr_us | store price $62.99 (read 2026-12-28) | link price $51.66 with code DEALECTRIC18 applied by the link (cart test on this product 2026-12-28) | Charging: Qi2.2 certified, 25 W; Cooling: CryoBoost fan, under 25 dB, runs while charging; Car adapter: 58 W, included; Vent fit: Bladed vents 10–32 mm wide, 1–4 mm thick; not round, bladeless or hidden vents; Magnets: N52, up to 1,600 g hold
torras-ostand-aircircle-qi2-25w-with-adapter | TORRAS Ostand AirCircle Qi2 25W Fast & Fan Cooling Wireless Charger with Adapter | cj:torras | store price $68.99 (read 2026-12-28) | link price $58.65 with code WELCOMEBACK applied by the link (cart test on this product 2026-12-29) | Wireless charging: Qi2.2, up to 25 W on eligible phones; Cooling: Built-in fan with a 3-second toggle; Stand: 360° rotating ring stand; Included power: 45 W IceNano US wall adapter and 5 ft USB-C cable
anker-prime-wireless-car-charger-aircool-a2933 | Prime Wireless Car Charger AirCool (A2933) | impact:anker | store price $89.99 (read 2026-12-28) | link price $89.99 through our link (no code applies today) | Specs: see the maker's page
torras-polarcircle-qi2-25w-tec-charger-with-adapter | TORRAS PolarCircle Qi2 25W TEC Cooling Wireless Charger with Adapter | cj:torras | store price $91.99 (read 2026-12-28) | link price $78.20 with code WELCOMEBACK applied by the link (cart test on this product 2026-12-29) | Wireless charging: Qi2.2, up to 25 W on eligible phones; Cooling: Thermoelectric plate and built-in fan with a 3-second toggle; Stand: 360° rotating ring stand; Included power: 45 W IceNano US wall adapter and 5 ft USB-C cable
ugreen-magflow-pro-qi2-25w-2-in-1-stand | UGREEN MagFlow Pro Qi2 25W 2-in-1 Wireless Charging Stand with Cooling | cj:ugreen | store price $99.99 (read 2026-12-28) | link price $87.99 with code UL75248 applied by the link (cart test on this product 2026-12-28) | Phone: Qi2.2 magnetic, 25 W; the stand tilts up to 90°; Earbuds: AirPods / Qi pad in the base; Cooling: TEC active cooling; UGREEN quotes 68 °F against up to 108 °F on a plain charger; Display: LED watt/temperature display; shows each device's power, temperature and status, and warns when the adapter is under 45 W; 25 W on: iPhone 17 and 16 (iOS 26); 15 W on iPhone 12–15
esr-cryoboost-3-in-1-qi2-2-25w-stand | ESR CryoBoost 3-in-1 Magnetic Charging Station, Qi2.2 25 W | awin:esr_us | store price $109.99 (read 2026-12-28) | link price $90.20 with code DEALECTRIC18 applied by the link (cart test on this product 2026-12-28) | Phone: Qi2.2 magnetic, 25 W; Watch: Apple Watch pad; Earbuds: Qi pad; Cooling: CryoBoost active fan; Adapter: 50 W, included
anker-maggo-2-pro-a110r | MagGo 2 Pro (A110R) | impact:anker | store price $109.99 (read 2026-12-28) | link price $92.99 at checkout through our link (WS24VTT1BD (auto-applied: 'Save $17 with our auto-applied code') comes off in the cart by itself) | Specs: see the maker's page
ugreen-magflow-qi2-25w-3-in-1-foldable-55964 | UGREEN MagFlow 3-in-1 Foldable Magnetic Wireless Charger, Qi2 25 W | cj:ugreen | store price $139.99 (read 2026-12-28) | link price $99.99 with code UL55964 applied by the link (cart test on this product 2026-12-29) | Phone charging: Qi2 25 W peak on an eligible phone; Apple Watch and earbuds: Up to 5 W each; Total wireless output: 35 W maximum, rated by UGREEN; In the box: 45 W USB-C wall adapter and 1 m USB-C cable; Design: Foldable stand with ThermalGuard
esr-cryoboost-3-in-1-omnilock-car-bundle | ESR 25W CryoBoost 3-in-1 Magnetic Charger (Qi2) and OmniLock Car Charger (Air Vent) Bundle, US Plug | awin:esr_us | store price $149.13 (read 2026-12-28) | link price $122.29 with code DEALECTRIC18 applied by the link (cart test on this product 2026-12-29) | Phone output, stand and car: Qi2 25 W (ESR); Apple Watch / AirPods output on the stand: 5 W / 5 W (Macworld); Stand's total output: 35 W (25 + 5 + 5); Wall charger with the stand: 50 W USB-C (Macworld review of the stand); Car input needed for Qi2.2 speed: 35 W minimum (9to5Mac)
anker-prime-qi2-25w-foldable-3-in-1-wireless-charger-a25n1 | Prime Qi2 25W Foldable 3-in-1 Wireless Charger (A25N1) | impact:anker | store price $149.99 (read 2026-12-28) | link price $119.99 at checkout through our link (Save $30.00 (WSPDV2R2XDUI) comes off in the cart by itself) | Specs: see the maker's page
ugreen-magflow-pro-qi2-25w-3-in-1-wireless-charger | MagFlow Pro Qi2 25W 3-in-1 Wireless Charger | cj:ugreen | store price $159.99 (read 2026-12-28) | link price $129.99 with code UL75249 applied by the link (cart test on this product 2026-12-28) | Specs: see the maker's page
anker-prime-wireless-charging-station-3-in-1-dock-stand-a25x7 | Prime Wireless Charging Station 3-in-1 Dock Stand (A25X7) | impact:anker | store price $229.99 (read 2026-12-26) | link price $169.99 at checkout through our link (Save $60 (auto-applied code, no typing needed) comes off in the cart by itself) | Specs: see the maker's page
apple-magsafe-charger-1m-25w-amazon | Apple MagSafe Charger (1 m), up to 25 W wireless for iPhone 17 with a 30 W adapter | amazon.com with our tag (ASIN B0FQFKMMYB; no price in the record) | Wireless output to iPhone 17: Up to 25 W with a 30 W or higher adapter; Cable: 1 m USB-C, built in; Model: MGD74LL/A; In the box: MagSafe Charger with built-in USB-C cable; no power adapter

## Brands we have a program with (never a rival row, never an Amazon row: our record and link)
3DMakerpro, ACOPOWER, AGM, Aiper, aliencell, ALLPOWERS, ALLWEI, AlorAir, Amazfit, aniioki, Anker, Anker SOLIX, ANRAN, ANTHBOT, ANYKING, AnywhereCam, AOHi, AOSU, apolosign, ARCCAPTAIN, arcctv, Arenti, Arzopa, Attack Shark, audeze, AULA, Aurzen, Autel Energy, Autel Robotics, AV Access, azdome, Bambu Lab, Baseus, bigblue, BIQU, Birdfy, Blackview, blazevideo, BLUETTI, BMX, Botslab, BougeRV, CarpuTech, carverall, Creality, datouboss, DDPAI, EarFun, EASYLONGER, EasySMX, EcoFlow, EINSTAR, EKSA, Enabot, Eonon, ESR, eSUN, Euhomy, EVDANCE, EVIQO, ExxPower, Fanttik, FeiyuTech, fenderaudio, fibreseek, FOPO, Fosi Audio, FOSSiBOT, Fugoo, Gamakay, GardePro, geeetech, GEYOTO, Giraffe Tools, GKU, GL.iNet, gobelpower, Growatt, Hcalory, Heybike, hiby, Himiway, Hohem, IMALENT, Ingnok, INIU, itehilus, JJNSOLAR, JMGO, K&F Concept, KAWA, Kentfaith, Keychron, keygeak, Kiwibit, laserpecker, Lectron, Leica, LENZ, LiThink, LiTime, Lofree, LONGER, Lumary, Lumintop, MakeID, Mango Power, MANGOAL, Maono, Marshall, megear, Meike, Minoston, Mobile Pixels, MOJAWA, Mokwheel, MOVA, MUNBYN, Nature's Generator, NEBULA, New Bee, niimbot, Nitecore, nova3d, NUU, OM System, OneOdio, oossxx, OSCAL, OUKITEL, Petcube, Phrozen, Pioneer, Power Queen, ProtoArc, QCY, QIDI, ravpower, Redodo, Renogy, Revopoint, Rexing, Satechi, SHARGE, SIRUI, skilhunt, Smartish, Sofirn, SOLAKAKA, Soundcore, Sovol, Spytec GPS, SteelSeries, Sun Gold Power, SwitchBot, Syncwire, TEAC, Tenergy, TENWAYS, TESmart, TESSAN, Timeusb, TORRAS, TP-Link Tapo, TREBLAB, Tribit, tronxy, twotrees, UGREEN, UPERFECT, VANKYO, Vantrue, varmilo, Vatrer, VEVOR, VIOFO, VIVIDSTORM, viviebike, Wasserstein, WattCycle, WECREAT, Weikav, wildguarder, WOSPORTS, Wuben, WYBOT, Xencelabs, XGIMI, Yaber, zendureeumarketing, ZERO BREEZE, ZOSI, Zowietek
