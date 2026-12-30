# Normalise (A) and Derive (B): which wireless charger gives a 25 W iPhone its full 25 W

All pages read 2026-12-30 unless a line says otherwise. US stores, USD. "Record" = Dealectric's own product record (cart-tested link prices, dated in the brief), not a page I opened.

**The four findings worth building on**
1. **All-in cost (B).** Belkin's round UltraCharge pad (WIA014, white) is $39.99 with a 36 W power supply and a 2 m cable in the box, and its Qi2 25 W certificate is on file. Apple's own route is $39.00 + $39.00 = $78.00. None of ChatGPT's cited pages gives an all-in cost or names a non-Apple charger. Belkin is not on our program list, and it is not on our current page.
2. **Plugged-in accessory (A).** With a USB-C accessory such as headphones connected, Apple cuts wireless charging to 10 W on the iPhone 17 Pro / Pro Max and 16 W on the iPhone 17. A text search of both cited Apple pages found no mention of it.
3. **iPhone 18 Pro (A).** Apple's spec page asks for a 35 W adapter, not 30 W. Apple's store page and support page still say 30 W for the same phone.
4. **25 W is a peak (B).** Apple's own "50% in 30 minutes" works out to about 14.5 W average into an iPhone 17's battery. Mac4Ever's 38% in 30 minutes works out to about 11 W.

## Which iPhones accept 25 W wireless, and what else caps them?

### Takeaway
Apple names seven models for 25 W: iPhone 18 Pro, 18 Pro Max, 17, 17 Pro, 17 Pro Max, 16 Plus and 16 Pro Max. The iPhone 16 and 16 Pro peak at 22.5 W and the Air at 20 W; the 17e and the 15 and earlier stop at 15 W or less.

### Cited Findings
**Angle A: phone ceiling, normalised**

| iPhone | Apple's peak on MagSafe Charger | Max load power in the WPC database | WPC record |
|---|---|---|---|
| 18 Pro / 18 Pro Max | 25 W | no entry in the list | n/a |
| 17 | 25 W | 25 W | [QI-25604](https://jpsapi.wirelesspowerconsortium.com/products/qi/25604), v2.2.1, 5 Feb 2026 |
| 17 Pro / 17 Pro Max | 25 W | 25 W | IDs 25602 / 25603, 22 Jan 2026 (list) |
| Air | 20 W | 25 W | ID 25601, 22 Jan 2026 (list) |
| 16 Plus | 25 W | 25 W | ID 24388, 9 Sep 2025 (list) |
| 16 Pro Max | 25 W | 25 W | [QI-24390](https://jpsapi.wirelesspowerconsortium.com/products/qi/24390), 29 Jan 2026 |
| 16 | 22.5 W | 25 W | [QI-24387](https://jpsapi.wirelesspowerconsortium.com/products/qi/24387), 29 Jan 2026 |
| 16 Pro | 22.5 W | **20 W** | [QI-24389](https://jpsapi.wirelesspowerconsortium.com/products/qi/24389), 11 Nov 2025 |
| 17e | 15 W | 15 W | ID 26211, v2.1.0, 19 May 2026 (list) |

- Apple's column: 25 W models, "iPhone Air will achieve 20W peak power. iPhone 16 and iPhone 16 Pro will achieve 22.5W peak power", and 17e / 15 and earlier under "up to 15W" — [Apple Support 105047](https://support.apple.com/en-us/105047)
- WPC column: "(list)" rows come from the [WPC certified-product list](https://jpsapi.wirelesspowerconsortium.com/products/qi), downloaded complete (12,280 records); linked rows are certificate pages I opened.
- **USB-C accessory limit:** with USB-C or Lightning accessories "such as headphones connected", charging is limited to 16 W on the iPhone 18 Pro / Pro Max, 10 W on the 17 Pro / Pro Max, 16 W on the 17 and Air, and 7.5 W on the 16 family, "to comply with regulatory standards" — [Apple Support 105047](https://support.apple.com/en-us/105047)
- **Heat:** "if the battery gets too warm, software might limit charging above 80 percent" — [Apple Support 105047](https://support.apple.com/en-us/105047)
- iPhone 13 mini and 12 mini get up to 12 W — [Apple Support 105047](https://support.apple.com/en-us/105047)
- iPhone 17: "MagSafe wireless charging up to 25W" and "Qi2 wireless charging up to 25W" — [Apple iPhone 17 specs](https://www.apple.com/iphone-17/specs/)
- iPhone Air: 20 W on both MagSafe and Qi2 — [Apple iPhone Air specs](https://www.apple.com/iphone-air/specs/)
- iPhone 18 Pro: 25 W on both MagSafe and Qi2 — [Apple iPhone 18 Pro specs](https://www.apple.com/iphone-18-pro/specs/)

**iOS version**
- Anker: 25 W needs "an iPhone 16 series or later running iOS 26 or above" and a case no thicker than 2.5 mm — [Anker A25N1](https://www.anker.com/products/a25n1-anker-prime-qi2-25w-foldable-3-in-1-wireless-charger)
- Belkin's timing claim is for "iPhone 16 from 0-50% in 29 minutes using iOS 26 or newer" — [Belkin WIA014](https://www.belkin.com/p/magnetic-charger-with-qi2-25w/WIA014ttWH.html)
- Macworld (Simon Jary, updated 21 Oct 2026): Qi2 25 W reaches full speed only on iOS 26 or later — [Macworld](https://www.macworld.com/article/2128673/what-is-qi2-is-qi2-iphone-wireless-charging-better-than-magsafe.html)

**Where sources conflict**
- iPhone 16 Pro ceiling: Apple 22.5 W; WPC 20 W; [ESR](https://www.esrtech.com/products/silver-cyclone-wireless-25w-qi2-charging-pad-stand-cryoboost) 20 W; [Macworld](https://www.macworld.com/article/2128673/what-is-qi2-is-qi2-iphone-wireless-charging-better-than-magsafe.html) 22 W.
- iPhone 16 ceiling: Apple 22.5 W; WPC 25 W; ESR 20 W.
- Anker's A25X7 page lists the whole "iPhone 18 Pro / 17 / 16 Series" at 25 W, which is looser than Apple — [Anker A25X7](https://www.anker.com/products/a25x7-anker-prime-qi2-wireless-charging-station-25w-3-in-1-stand)

### Inferences
- On an iPhone 16 or 16 Pro no charger reaches 25 W, by Apple's own statement. The page should say so before it recommends anything.
- For the 16 Pro, 22.5 W (Apple, on its MagSafe Charger) and 20 W (WPC, ESR) may both hold: the lower figure may be the Qi2 ceiling on third-party chargers. No source says this outright.
- Wired headphones or another USB-C accessory on a 17 Pro cut the ceiling to 10 / 25 = 40% of the headline rate.

### Gaps
- I opened no Apple page that states the iOS 26 requirement; it rests on Anker, Belkin and Macworld.
- The base iPhone 18 is on ESR's 25 W list but not on the Apple pages I read. Do not state a figure for it from these notes.

## Per charger: certificate, adapter needed, adapter in the box, cooling, price today

### Takeaway
All the chargers below claim 25 W. They differ on the wall adapter: 30 W (Apple), 35 W (ESR), 36 W (Belkin), 45 W (UGREEN, Anker foldable) or 65 W (Anker dock), and on whether it is in the box.

### Cited Findings
**Angle A: normalised table**

| Charger | WPC Qi2 25 W record | Adapter for 25 W | In the box? | Cooling | Price 2026-12-30 |
|---|---|---|---|---|---|
| Apple MagSafe Charger 1 m (A3502) | ID 23773, v2.2.1, 29 Jan 2026 | 30 W, or 15 V / 2.0 A and up | No | none stated | [$39.00 Apple](https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m); [$30.99 Amazon](https://www.amazon.com/dp/B0FQFKMMYB) |
| **Belkin UltraCharge round, WIA014 white** | [QI-24043](https://jpsapi.wirelesspowerconsortium.com/products/qi/24043), 16 Oct 2025 | 36 W | **Yes, 36 W** + 2 m tethered cable | passive | [$39.99, in stock](https://www.belkin.com/p/magnetic-charger-with-qi2-25w/WIA014ttWH.html) |
| Belkin UltraCharge square, no supply, BBB012-WH | part number not in the list | "36W USB-C power supply required" | No | not checked | [$29.99, in stock](https://www.belkin.com/p/magnetic-charger-with-qi2-25w/BBB012-WH.html) |
| ESR Cyclone pad | probably ID 27192 (see Gaps) | 35 W or more | No (record) | fan | [$46.99](https://www.esrtech.com/products/silver-cyclone-wireless-25w-qi2-charging-pad-stand-cryoboost) |
| UGREEN MagFlow Pro pad | not matched | 45 W ("45W Adapter Required") | No, "sold separately" | fan (TEC per record) | [$49.99](https://us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-wireless-charger) |
| UGREEN MagFlow 2-in-1 (55960) | ID 24287, W752, 23 Jul 2025 | 45 W (record) | No (record) | passive (record) | [$59.99](https://us.ugreen.com/products/ugreen-25w-magnetic-iphone-charger-apple-watch) |
| Belkin 2-in-1 foldable, WIZ039 | ID 23930, 22 Jul 2025 | not stated | Yes, 45 W | passive | [$59.99, in stock](https://www.belkin.com/p/2-in-1-foldable-magnetic-charger-with-qi2-25w/WIZ039ttWH.html) |
| TORRAS Ostand AirCircle with adapter | not matched | not stated | Yes, 45 W (record) | fan | [$68.99](https://torraslife.com/products/ostand-aircircle-qi2-25w-fast-fan-cooling-wireless-charger-with-adapter) |
| Belkin 3-in-1 stand, WIZ053 | ID 27043, 28 Sep 2026 | not stated | Yes, 45 W | passive | [$89.99, out of stock](https://www.belkin.com/p/3-in-1-charging-stand-with-qi2-25w/WIZ053ttBK.html) |
| ESR CryoBoost 3-in-1 station | 2C590 [QI-25378](https://jpsapi.wirelesspowerconsortium.com/products/qi/25378) or 2C588 | not stated | Yes, 50 W ([Macworld](https://www.macworld.com/article/2927742/esr-cryoboost-3-in-1-magnetic-25w-charging-station-qi2-2-review.html)) | fan | [$99.99, white](https://www.esrtech.com/products/white-3-in-1-qi2-2-25w-magnetic-charging-station-us-plug) |
| Satechi 3-in-1 foldable | ID 25621, 13 Jan 2026 (EA/AU/KR part numbers) | not stated | Yes, 45 W | none stated | [$103.99](https://satechi.com/products/3-in-1-foldable-wireless-charging-stand-with-qi2-25w) |
| Belkin 3-in-1 foldable, WIZ037 | ID 23777, 22 Jul 2025 | not stated | Yes, 45 W | passive | [$119.99, in stock](https://www.belkin.com/p/3-in-1-foldable-magnetic-charger-with-qi2-25w/WIZ037ttWH.html) |
| Belkin UltraCharge Pro dock, WIZ040 | [QI-23778](https://jpsapi.wirelesspowerconsortium.com/products/qi/23778), 15 Jul 2025 | not stated | Yes, 45 W | fan, on/off switch | [$129.99, in stock](https://www.belkin.com/p/3-in-1-magnetic-charging-dock-with-qi2-25w/P-WIZ040.html) |
| Anker Prime foldable, A25N1 | ID 24392, 21 Jul 2025 | 45 W | Yes, 45 W | fan, can be turned off | [$149.99 before offers](https://www.anker.com/products/a25n1-anker-prime-qi2-25w-foldable-3-in-1-wireless-charger) |
| Anker Prime dock, A25X7 | ID 24419, 15 Jul 2025 | 65 W | Yes, 65 W | TEC + fan | [$229.99 before offers](https://www.anker.com/products/a25x7-anker-prime-qi2-wireless-charging-station-25w-3-in-1-stand) |

- WPC IDs without a link come from the [WPC list](https://jpsapi.wirelesspowerconsortium.com/products/qi). Every one shows profile MPP25 and 25 W.
- The list holds 1,439 transmitter records with a Qi2 25 W profile, newest dated 2026-12-30 (my count).
- Apple's adapter rule, including "15V/2.0A or higher" — [Apple Support 105047](https://support.apple.com/en-us/105047)
- **iPhone 18 Pro needs more:** 50% in 30 minutes "with 35W adapter or higher paired with MagSafe Charger" — [Apple iPhone 18 Pro specs](https://www.apple.com/iphone-18-pro/specs/). Contradicted by Apple's [store page](https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m) and [support page](https://support.apple.com/en-us/105047), which pair the 18 Pro with 30 W. [Belkin's guide](https://www.belkin.com/company/blog/25w-wireless-charging-guide/) sides with 35 W.
- The black round Belkin (WIA014ttBK) is out of stock, "Coming Soon by Wed Jan 06 2027" — [Belkin](https://www.belkin.com/p/magnetic-charger-with-qi2-25w/WIA014ttBK.html)
- How to check a certificate: search by part number; a Qi2 25 W record reads version 2.2.1, profile MPP25, load power 25.0 — [Belkin guide](https://www.belkin.com/company/blog/25w-wireless-charging-guide/)

### Inferences
- "Qi2" alone on a box does not mean 25 W. The WPC list has Qi2 records at 15 W (profile MPP) and at 25 W (MPP25).
- Anker's 65 W and UGREEN's 45 W also feed the cooler: Anker says "for 25W charging and proper cooling", UGREEN that 45 W keeps the fan "at its full potential". They are not evidence that the phone draws more.

### Gaps
- ESR Cyclone: WPC ID 27192 is "ESR Magnetic Charging Pad", part 2C589, certified 11 Jul 2026. It is the only ESR 25 W pad I saw in the list, but ESR's page does not print the part number.
- UGREEN MagFlow Pro pad (75247) and TORRAS AirCircle: both brands have several 25 W records, and I could not tie one to these products. This does not mean they are uncertified.
- ESR's black station is $109.99 in the record (12-28); I read $99.99 on the white one today. Recheck the exact variant.
- Anker's page code on the A25N1 differs from the one in the record. Recheck in the cart before quoting a net price.

## Derived: all-in cost to get 25 W

### Takeaway
At store prices the cheapest complete kit I verified is Belkin's round pad at $39.99. Among products we link, the lowest totals are $58.65 (TORRAS, adapter included) and $63.53 (ESR Cyclone plus a 45 W adapter, on pre-order).

### Cited Findings
**Adapter prices used**
- Apple 40W Dynamic Power Adapter with 60W Max: $39.00 — [Apple](https://www.apple.com/shop/product/mgkn4am/a/40w-dynamic-power-adapter-with-60w-max)
- UGREEN Nexode Air 45W, foldable plug: $24.99 — [UGREEN US](https://us.ugreen.com/products/nexode-air-usb-c-charger-45w-gan-foldable-plug)
- INIU Cougar A12 30W, with USB-C cable: $10.99 — [INIU](https://iniushop.com/products/iniu-powercube-duo-30w-eu-usb-c-charger)

**Angle B: one line per figure (store prices, before tax and shipping)**

| Kit | Arithmetic | All-in |
|---|---|---|
| **Belkin WIA014 round** | 36 W supply included | **$39.99** |
| Apple MagSafe (Amazon) + INIU 30 W | 30.99 + 10.99 | $41.98 |
| Belkin BBB012 square + UGREEN 45 W | 29.99 + 24.99 | $54.98 |
| Belkin WIZ039 2-in-1 | 45 W included | $59.99 |
| TORRAS AirCircle kit | 45 W included | $68.99 |
| ESR Cyclone + UGREEN 45 W | 46.99 + 24.99 | $71.98 |
| UGREEN MagFlow Pro + UGREEN 45 W | 49.99 + 24.99 | $74.98 |
| Apple MagSafe + Apple 40 W, both from Apple | 39.00 + 39.00 | $78.00 |
| UGREEN 2-in-1 (55960) + UGREEN 45 W | 59.99 + 24.99 | $84.98 |
| ESR 3-in-1 station, white | 50 W included | $99.99 |
| Satechi 3-in-1 | 45 W included | $103.99 |
| Belkin WIZ040 dock | 45 W included | $129.99 |

**Through our links (link prices from the brief, cart-tested 12-28 or 12-29; adapter at today's store price)**
- TORRAS AirCircle kit: $58.65 with code WELCOMEBACK, adapter included
- ESR Cyclone: 38.54 + 24.99 = $63.53. Pre-order: ESR says it ships Jan 20, 2027 (brief)
- UGREEN 2-in-1 (55960): 38.98 + 24.99 = $63.97
- UGREEN MagFlow Pro: 43.99 + 24.99 = $68.98

### Inferences
- Apple route vs Belkin round pad: 78.00 − 39.99 = $38.01 more at Apple's prices.
- A buyer who already owns a 45 W USB-C adapter can drop $24.99 from any "+ UGREEN" row. The cheapest charger then is Belkin's $29.99 pad.
- For an iPhone 18 Pro, use a 35 W or larger adapter. That rules out the $41.98 kit on Apple's spec-page wording.
- Belkin's stock call matters: only the white round pad was in stock. If it sells out, the order changes.

### Gaps
- INIU 30 W: the 15 V / 2.0 A output that Apple asks for appeared only in search-result listings. INIU's page was rate-limited when I went to confirm it, so confirm before printing the $41.98 line.
- UGREEN Nexode Air 45W: I opened a voltage table only for the sister "Air Slim" model (15 V / 3 A, [Notebookcheck](https://www.notebookcheck.net/Pocket-sized-power-Ugreen-Nexode-Air-Slim-45W-review.1324697.0.html)).
- Apple's own 30 W adapter: its US product link redirected to a search page, so I have no Apple price for it.
- Shipping is not included. Belkin's free standard shipping starts at $75.

## Derived: time to 50%, and what "25 W" averages out to

### Takeaway
Maker claims for 50% run from 22 to 30 minutes. The named tests are slower: roughly 30 to 40 minutes. As an average into the battery that is about 11 to 14 W, well below the 25 W on the box.

### Cited Findings
**Maker claims**
- Apple MagSafe Charger, iPhone 17: 50% in 30 minutes with a 30 W adapter — [Apple](https://www.apple.com/iphone-17/specs/)
- Belkin WIA014, WIZ037 and WIZ039 (passive): iPhone 16, 50% in 29 minutes — [Belkin](https://www.belkin.com/p/magnetic-charger-with-qi2-25w/WIA014ttWH.html)
- Belkin WIZ040 (fan): iPhone 16, 50% in 25 minutes — [Belkin](https://www.belkin.com/p/3-in-1-magnetic-charging-dock-with-qi2-25w/P-WIZ040.html)
- Belkin WIZ053: iPhone 17 Pro, 50% in 29 minutes — [Belkin](https://www.belkin.com/p/3-in-1-charging-stand-with-qi2-25w/WIZ053ttBK.html)
- Anker A25N1: iPhone 17 Pro, 50% in 26 minutes — [Anker](https://www.anker.com/products/a25n1-anker-prime-qi2-25w-foldable-3-in-1-wireless-charger)
- Anker A25X7: iPhone 17 Pro, 50% in 22 minutes; iPhone 18 Pro, 28 minutes, on the same page — [Anker](https://www.anker.com/products/a25x7-anker-prime-qi2-wireless-charging-station-25w-3-in-1-stand)
- ESR Cyclone: iPhone 17 Pro, 0 to 60% in 30 minutes — [ESR](https://www.esrtech.com/products/silver-cyclone-wireless-25w-qi2-charging-pad-stand-cryoboost)

**Named tests**
- Mac4Ever (Didier Pulicani, 18 Oct 2025), UGREEN MagFlow article, after 30 minutes: iPhone 17 Pro 45%, 17 Pro Max 39%, 17 38%, Air 36%; 50% took roughly 35 to 40 minutes. The article does not say which MagFlow unit was used — [Mac4Ever](https://www.mac4ever.com/iphone/192059-test-des-chargeurs-ugreen-magflow-qi2-25w-ideals-pour-l-iphone-17)
- Macwelt (Thomas Bergbold, 14 Jan 2026), UGREEN MagFlow 2-in-1: iPhone 17 Pro 45% after 30 minutes — [Macwelt](https://www.macwelt.de/article/3021510/ugreen-magflow-qi2-2-test.html)
- Macworld (Simon Jary, 4 Oct 2025), ESR CryoBoost station: iPhone 16 Pro, 50% "in just over half an hour"; ESR's 15 W model took 40 minutes — [Macworld](https://www.macworld.com/article/2927742/esr-cryoboost-3-in-1-magnetic-25w-charging-station-qi2-2-review.html)
- Galaxus (Lorenz Keller, 9 Dec 2025), 20 to 80%: Apple's 25 W MagSafe Charger 65 minutes, Google Pixelsnap 54 minutes. Peak power measured on the charger's supply side with an iPhone: 31 W on both the Google and Aukey Qi2 25 W chargers, 18 W on a Belkin 15 W Qi2 charger. He names no iPhone model — [Galaxus](https://www.galaxus.ch/en/page/qi2-test-revelations-iphone-charges-faster-with-the-competition-40668)

**Battery sizes used** — [Macworld battery table](https://www.macworld.com/article/678413/iphone-battery-capacities-compared-all-iphones-battery-life-in-mah-and-wh.html)
- iPhone 17 14.5 Wh; 17 Pro 16.56 Wh (eSIM, the US model) or 15.53 Wh (physical SIM); 16 13.7 Wh

**Angle B: average power into the battery = battery Wh × share charged ÷ hours**

| Case | Arithmetic | Average |
|---|---|---|
| iPhone 17, Apple's claim | 14.5 × 0.50 ÷ 0.50 h | 14.5 W |
| **iPhone 17, Mac4Ever test** | 14.5 × 0.38 ÷ 0.50 h | **11.0 W** |
| iPhone 17 Pro, Mac4Ever / Macwelt test | 15.53 × 0.45 ÷ 0.50 h | 14.0 W |
| iPhone 16, Belkin passive pads (claim) | 13.7 × 0.50 ÷ (29/60) h | 14.2 W |
| iPhone 16, Belkin WIZ040 with fan (claim) | 13.7 × 0.50 ÷ (25/60) h | 16.4 W |
| iPhone 17 Pro, Anker A25N1 (claim) | 16.56 × 0.50 ÷ (26/60) h | 19.1 W |
| iPhone 17 Pro, ESR Cyclone (claim) | 16.56 × 0.60 ÷ 0.50 h | 19.9 W |
| iPhone 17 Pro, Anker A25X7 (claim) | 16.56 × 0.50 ÷ (22/60) h | 22.6 W |

### Inferences
- No charger holds 25 W for a whole half-charge on these figures. "Full 25 W" means the peak.
- Belkin's fan is worth 29 − 25 = 4 minutes to 50% on its own claims, same phone. The step up from the round pad costs 129.99 − 39.99 = $90, though that also buys the watch and AirPods pads.
- Galaxus's 31 W supply-side peak is above a 30 W adapter's rating. That fits with makers asking for 35 to 45 W, but Galaxus did not test adapters.
- The European tests are assumed to have used the physical-SIM 17 Pro. With the 16.56 Wh battery the result would be 14.9 W.

### Gaps
- No single named test covers Belkin, Apple, ESR, UGREEN and Anker on the same iPhone. Maker claims use different phones and conditions, so do not rank chargers by them.
- AppleInsider's Anker Prime review refused the fetch (403), so I did not use a 34-minute figure attributed to it elsewhere.

## Which "25 W" setups give an iPhone 15 W or less, and why

### Takeaway
I can source five causes: the wrong phone, the oldest MagSafe puck, a plugged-in USB-C accessory, an undersized adapter, and a 15 W Qi2 charger mistaken for a 25 W one. I found no named test of an uncertified "25 W" charger.

### Cited Findings
**Angle A**
- **Phone is the limit:** iPhone 17e, 15 and earlier stay at up to 15 W — [Apple Support 105047](https://support.apple.com/en-us/105047)
- **Oldest MagSafe puck:** part A2140 is listed under "up to 15W". The parts Apple lists for 25 W are A3502, A3503, A2580 and A3250, "noted on the device or its cable" — [Apple Support 105047](https://support.apple.com/en-us/105047)
- **USB-C accessory plugged in:** 10 W on the 17 Pro / Pro Max — [Apple Support 105047](https://support.apple.com/en-us/105047)
- **Undersized adapter:** below 30 W Apple does not promise 25 W, and 12 W adapters (5 V / 2.4 A) work but charge slower — [Apple Support 105047](https://support.apple.com/en-us/105047). Anker names an adapter under 45 W, a case over 2.5 mm and a non-MagSafe case as the usual reasons for slow charging — [Anker A25N1](https://www.anker.com/products/a25n1-anker-prime-qi2-25w-foldable-3-in-1-wireless-charger)
- **15 W Qi2 charger:** Qi2-certified devices without the 25 W certification charge at up to 15 W — [Belkin WIZ040](https://www.belkin.com/p/3-in-1-magnetic-charging-dock-with-qi2-25w/P-WIZ040.html). Two in our table are 15 W: ESR's $19.99 pad and INIU's SnapGo W21 (brief).

### Inferences
- The WPC lists A2580 and A3250 with 15 W Qi2 records from 2024 (IDs 14294, 14295), while Apple lists both for 25 W on iPhone. The WPC figure alone would mislead a buyer who owns one of these pucks.

### Gaps
- How far a 20 W adapter drops an iPhone 17 on a 25 W charger: no source with a number.
- Our record's "30 W adapter gives 20 W to the phone" for the UGREEN foldable is credited to Neowin. Neowin refused the fetch and searches did not confirm it. Recheck before reusing it.
- "Uncertified 25 W chargers give only 7.5 W or 15 W": no source with a measurement. Leave it out.

## Which of these do the cited rival pages NOT state?

### Takeaway
ChatGPT cited only two Apple pages. They cover Apple's charger with a 30 W adapter and nothing about other brands, total cost or the accessory limit.

### Cited Findings
- [Apple iPhone 17 specs](https://www.apple.com/iphone-17/specs/) states: 25 W on MagSafe and Qi2, 30 W adapter, 50% in 30 minutes.
- [Apple MagSafe Charger store page](https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m) states: $39.00, up to 25 W with a 30 W adapter, "certified for Qi2 25W", 50% in around 30 minutes, 15 W for iPhone 12 or later with a 20 W adapter, 7.5 W on Qi, adapter sold separately.

| Finding | iPhone 17 specs | MagSafe store page |
|---|---|---|
| All-in cost with adapter ($39.99 vs $78.00) | No | No |
| Any non-Apple 25 W charger, its adapter or its certificate | No | No |
| USB-C accessory limit (10 W / 16 W) | No | No |
| iPhone 18 Pro needs 35 W | No (other phone) | No, says 30 W |
| iPhone 16 / 16 Pro peak at 22.5 W, Air at 20 W | No | No; says "up to 25W" for a group that includes the Air |
| Average power into the battery | No | No |
| Named test results | No | No |

### Inferences
- Best lead fact: the all-in cost line, because it answers "which charger" and "what else must I buy" together and needs only sourced prices.
- Best supporting fact: the accessory limit. It is Apple's own statement, but on a support page ChatGPT did not cite.

### Gaps
- Checked by searching the served HTML of both pages for "headphones", "22.5W", "limited to 1" and "regulatory standards" (2026-12-30): no matching statement. Text that loads later by script would not show up.
- The two Bechtle PDFs ChatGPT retrieved (not cited) could not be read as text.

## Unsourced

### Takeaway
These were looked for and could not be sourced. Leave them off the page.

### Cited Findings
- None.

### Inferences
- None.

### Gaps
- A named wattage measurement for the Belkin WIA014, ESR Cyclone or UGREEN MagFlow Pro pad on an iPhone 17.
- Apple's price for its 30 W adapter.
- Any Baseus Qi2 25 W wall-powered charger on its US store: the store search returned power banks, although the WPC lists a Baseus "Wireless Charger" (E02054, ID 24677).
- UGREEN's and TORRAS's own statements of iPhone wattage by model: their US pages were rate-limited (429), and the store search text does not include them.
