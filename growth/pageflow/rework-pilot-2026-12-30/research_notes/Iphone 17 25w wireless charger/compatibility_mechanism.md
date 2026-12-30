# Compatibility (angle C) and mechanism (angle D): what decides whether an iPhone gets 25 W wirelessly

Every source was opened and read on 2026-12-30 (US pages) unless a line says otherwise. Each finding is tagged [C] or [D]. "Apple MagSafe article" = support.apple.com/en-us/105047, published by Apple on September 18, 2026.

**Best finding.** "25 W iPhone" is not one group. Apple gives 25 W peak to the iPhone 18 Pro and Pro Max, 17, 17 Pro and Pro Max, 16 Plus and 16 Pro Max; 22.5 W to the iPhone 16 and 16 Pro; 20 W to the iPhone Air. An otherwise perfect setup then drops to 16 W on an iPhone 17, or 10 W on a 17 Pro, while a USB-C accessory such as headphones is plugged into the phone. Neither page ChatGPT cited (Apple's iPhone 17 specs, Apple's MagSafe store page) states any of this. Belkin's guide states the 22.5 W and 20 W peaks but not the per-model accessory limits.

## Which iPhones take 25 W, and with which charger and adapter, in Apple's words?

### Takeaway
A MagSafe Charger needs a 30 W or higher adapter that offers 15 V/2.0 A. Seven iPhones are then rated 25 W peak, the iPhone 16 and 16 Pro 22.5 W, the iPhone Air 20 W, and the 17e, 15 and earlier up to 15 W.

### Cited Findings

**Per-phone peak on the MagSafe Charger [C]**

| iPhone | Apple's MagSafe peak | Qi2 line on Apple's spec page | WPC certificate for the phone (max load power, date) |
|---|---|---|---|
| 18 Pro, 18 Pro Max | 25 W | 25 W | No Apple iPhone 18 entry in the list read 2026-12-30 |
| Duo | Not in the MagSafe article; spec page says up to 25 W | 25 W | No entry in the list |
| 17 | 25 W | 25 W | 25 W, QI-25604, 2026-02-05 |
| 17 Pro / 17 Pro Max | 25 W | 25 W | 25 W, QI-25602 / QI-25603, 2026-01-22 |
| 16 Plus | 25 W | 25 W (16 / 16 Plus page) | 25 W, QI-24388, 2025-09-09 |
| 16 Pro Max | 25 W | 15 W on Apple's archived 16 Pro page | 25 W, QI-24390, 2026-01-29 |
| 16 | **22.5 W** | 25 W | 25 W, QI-24387, 2026-01-29 |
| 16 Pro | **22.5 W** | 15 W on Apple's archived page | **20 W**, QI-24389, 2025-11-11 |
| Air | **20 W** | **20 W** | Profile MPP25, 25 W, QI-25601, 2026-01-22 |
| 17e | 15 W | 15 W | 15 W (MPP), QI-26211, 2026-05-19 |
| 15 and earlier | 15 W (12 mini and 13 mini: 12 W) | not read | not read |
| 16e | No MagSafe; charges as a plain Qi phone | not read | 5 W (BPP), QI-24071, 2025-06-11 |

Sources for the table:
- MagSafe peaks, including "iPhone Air will achieve 20W peak power. iPhone 16 and iPhone 16 Pro will achieve 22.5W peak power" — [Apple MagSafe article](https://support.apple.com/en-us/105047)
- Spec pages: [iPhone 18 Pro](https://www.apple.com/iphone-18-pro/specs/), [iPhone Duo](https://www.apple.com/iphone-duo/specs/), [iPhone 17](https://www.apple.com/iphone-17/specs/), [iPhone 17 Pro](https://support.apple.com/en-us/125090), [iPhone 17 Pro Max](https://support.apple.com/en-us/125091), [iPhone Air](https://www.apple.com/iphone-air/specs/), [iPhone 17e](https://www.apple.com/iphone-17e/specs/), [iPhone 16 and 16 Plus](https://support.apple.com/en-us/121029), [iPhone 16 Pro](https://support.apple.com/en-us/121031)
- WPC records opened one by one: [iPhone 17](https://jpsapi.wirelesspowerconsortium.com/products/qi/25604), [iPhone 16 Plus](https://jpsapi.wirelesspowerconsortium.com/products/qi/24388), [iPhone 16 Pro Max](https://jpsapi.wirelesspowerconsortium.com/products/qi/24390), [iPhone 16](https://jpsapi.wirelesspowerconsortium.com/products/qi/24387), [iPhone 16 Pro](https://jpsapi.wirelesspowerconsortium.com/products/qi/24389), [iPhone Air](https://jpsapi.wirelesspowerconsortium.com/products/qi/25601). The 17 Pro, 17 Pro Max, 17e and 16e rows were read in the [WPC product list](https://jpsapi.wirelesspowerconsortium.com/products/qi), not on their own records.

**Adapter for Apple's puck [C]**
- 25 W tier: "30W or greater power adapter", "15V/2.0A or higher power adapter". Adapters above that still top out at 25 W — [Apple MagSafe article](https://support.apple.com/en-us/105047)
- 15 W tier (17e, 15 and earlier): 20 W or greater, 9V/2.22A or 9V/2.56A or higher. A 12 W (5V/2.4A) adapter works, but slower — [Apple MagSafe article](https://support.apple.com/en-us/105047)
- iPhone 17: "MagSafe wireless charging up to 25W with 30W power adapter or higher"; 50% in 30 minutes, tested by Apple in July 2025 — [iPhone 17 specs](https://www.apple.com/iphone-17/specs/)
- iPhone 18 Pro and Duo: Apple ties 50% in 30 minutes to a **35 W** adapter or higher — [iPhone 18 Pro specs](https://www.apple.com/iphone-18-pro/specs/), [iPhone Duo specs](https://www.apple.com/iphone-duo/specs/). Apple's MagSafe article lists the 18 Pro under the 30 W tier for 25 W peak. The two figures answer different questions (charge-time claim, peak power).
- iPhone Air needs the same 30 W adapter to get its 20 W — [iPhone Air tech specs](https://support.apple.com/en-us/125092)

**Which Apple puck [C]**
- Apple lists four part numbers for the 25 W tier: A3502, A3503, A2580 and A3250. A2140, the first MagSafe Charger, is listed for 15 W only. The number is printed on the device or its cable — [Apple MagSafe article](https://support.apple.com/en-us/105047)
- The 1 m puck costs $39.00, is "certified for Qi2 25W and Qi charging", and is sold without the adapter ("sold separately") — [Apple store page](https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m)
- WPC certificate for the current puck: A3502, version 2.2.1, MPP25, 25 W, 2026-01-29 — [QI-23773](https://jpsapi.wirelesspowerconsortium.com/products/qi/23773)
- The 2024 pucks A2580 and A3250 have WPC entries at 15 W (MPP, version 2.0.1, September 2024); a later entry "A2580-1" is 25 W (2026-01-29) — [WPC product list](https://jpsapi.wirelesspowerconsortium.com/products/qi)

**iOS version [C]**
- iPhone 16 needs iOS 26 or later for 25 W on Qi2 chargers — [UGREEN 2-in-1 Pro](https://us.ugreen.com/products/magflow-pro-qi2-25w-2-in-1-wireless-charger), [Anker A2933](https://www.anker.com/products/a2933-anker-prime-25w-qi2-wireless-car-charger). WPC says the same: the iPhone 17 line "natively", the iPhone 16 series "on iOS 26" — [WPC buyer page](https://www.wirelesspowerconsortium.com/blog-pages/best-qi2-25w-charging-stations/)
- The iPhone 16e is excluded — [Anker A2933](https://www.anker.com/products/a2933-anker-prime-25w-qi2-wireless-car-charger), [ESR Cyclone](https://www.esrtech.com/products/silver-cyclone-wireless-25w-qi2-charging-pad-stand-cryoboost)

### Inferences
- [C] Someone with a 2024 MagSafe puck (A2580 or A3250) and a 25 W-class iPhone needs only a 30 W adapter, not a new charger, because Apple lists both part numbers for 25 W.
- [C] For the 16 Pro, the sources point to 20 to 22.5 W, never 25 W: Apple 22.5 W, WPC 20 W, ESR 20 W (next section).

### Gaps
- Apple's own pages disagree. The [store page](https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m) puts "compatible iPhone 16 models" and the iPhone Air under "up to 25W"; the support article gives 22.5 W and 20 W. The support article is the more specific.
- Apple's archived 16 Pro page still says Qi2 15 W, while Apple's 16 / 16 Plus page says 25 W and WPC certified the 16 Pro under MPP25 in November 2025. The 16 Pro page looks out of date; Apple does not explain it.
- No Apple statement was found naming iOS 26 as the requirement; that comes from WPC and the makers.

## What does Qi2 25 W certification mean, and which chargers are on the list?

### Takeaway
A true Qi2 25 W charger shows Version 2.2.1 (or later), Power Profile MPP25 and Potential Load Power 25.0 in WPC's public database. Every brand in the brief's 25 W table has certified entries.

### Cited Findings
- [C] WPC: check three fields, "Version 2.2.1, Power Profile MPP25, Potential Load Power 25.0". A record reading 2.0.0, MPP or 15.0 is Qi2 at 15 W. Search by part number, because the database does not use the box name — [WPC buyer page](https://www.wirelesspowerconsortium.com/blog-pages/best-qi2-25w-charging-stations/)
- [C] WPC: "Qi2 compatible" or "Qi2 enabled" means the device is not Qi2 certified — [WPC buyer page](https://www.wirelesspowerconsortium.com/blog-pages/best-qi2-25w-charging-stations/)
- [C] Certified products are tested in independent authorized laboratories for safety and interoperability, and only they may carry the logo. Qi2 25W "raised the power level by nearly 70%", 0 to 50% in about 30 minutes — [WPC Qi page](https://www.wirelesspowerconsortium.com/standards/qi-wireless-charging/)
- [C] On 2026-12-30 the WPC list showed 1,540 MPP25 entries: 1,441 transmitters (chargers and power banks) and 99 receivers (phones, cases) — own count from the [WPC product list](https://jpsapi.wirelesspowerconsortium.com/products/qi). Method: the download was cut off, but rows run newest first and reached July 2024, before the first MPP25 entry (July 2025).

**Certificates opened, all MPP25 and 25.0 W [C]**

| Product | Part number | Qi-ID | Certified |
|---|---|---|---|
| Apple MagSafe Charger | A3502 | [23773](https://jpsapi.wirelesspowerconsortium.com/products/qi/23773) | 2026-01-29 |
| Anker Prime 3-in-1 Dock Stand | A25X7 | [24419](https://jpsapi.wirelesspowerconsortium.com/products/qi/24419) | 2025-07-15 |
| Anker Prime Foldable 3-in-1 | A25N1 | [24392](https://jpsapi.wirelesspowerconsortium.com/products/qi/24392) | 2025-07-21 |
| Anker Prime Wireless Car Charger | A2933 | [22693](https://jpsapi.wirelesspowerconsortium.com/products/qi/22693) | 2026-04-17 |
| Belkin UltraCharge Pro 3-in-1 | WIZ040 | [23778](https://jpsapi.wirelesspowerconsortium.com/products/qi/23778) | 2025-07-15 |
| Belkin UltraCharge Magnetic Charger | WIA013 | [24042](https://jpsapi.wirelesspowerconsortium.com/products/qi/24042) | 2025-11-06 |
| ESR Magnetic Charging Pad | 2C589 | [27192](https://jpsapi.wirelesspowerconsortium.com/products/qi/27192) | 2026-07-11 |
| ESR 3-in-1 Charging Station | 2C588 | [25151](https://jpsapi.wirelesspowerconsortium.com/products/qi/25151) | 2025-07-30 |
| ESR Magnetic Car Charger | 2B528 / 2B529 | [25165](https://jpsapi.wirelesspowerconsortium.com/products/qi/25165) / [25166](https://jpsapi.wirelesspowerconsortium.com/products/qi/25166) | 2025-08-12 |
| UGREEN 2-in-1 | W752 55960 | [24287](https://jpsapi.wirelesspowerconsortium.com/products/qi/24287) | 2025-07-23 |
| UGREEN 2-in-1 | W756 55963 | [24326](https://jpsapi.wirelesspowerconsortium.com/products/qi/24326) | 2025-07-31 |
| UGREEN 3-in-1 | W757 55964 | [24327](https://jpsapi.wirelesspowerconsortium.com/products/qi/24327) | 2025-07-25 |
| UGREEN car charger, no fan | W758 55967 | [24288](https://jpsapi.wirelesspowerconsortium.com/products/qi/24288) | 2025-08-05 |
| UGREEN MagFlow Pro 3-in-1 | W777 75249 | [26122](https://jpsapi.wirelesspowerconsortium.com/products/qi/26122) | 2026-05-14 |
| TORRAS Wireless Charger | WX8 | [25689](https://jpsapi.wirelesspowerconsortium.com/products/qi/25689) | 2026-01-06 |
| TORRAS Ostand Wireless Charger | WX 3A | [28236](https://jpsapi.wirelesspowerconsortium.com/products/qi/28236) | 2026-11-19 (version 2.3.1) |

- [C] The INIU SnapGo W21 is on the list at 15 W (version 2.0.1, 2024-11-14), so it cannot give 25 W — [WPC product list](https://jpsapi.wirelesspowerconsortium.com/products/qi)

### Inferences
- [C] UGREEN's five-digit store numbers (55960, 55963, 55964, 55967, 75249) match digits in our link codes, which ties those five records to our products. ESR 2C589 is probably the Cyclone, and the TORRAS records are probably the AirCircle and PolarCircle, but no source ties a record to a retail name. Do not print those Qi-IDs as matched.

### Gaps
- UGREEN's single pad (code UL75247), 2-in-1 Pro stand (75248), Pro car charger (75250) and foldable 2-in-1 (55313): UGREEN has certified pads W750, W773 and W723, 2-in-1s W776 and W713, and car charger W778, but none of those entries carries the store number.
- WPC's July 2025 news release would not open completely, so nothing here is quoted from it.
- The full Qi v2.2.1 specification text was not found.

## What does each charger need to deliver 25 W (adapter, box contents, case limit, cooling, car versions)?

### Takeaway
The adapter minimum runs from 30 W (Apple, TORRAS) to 65 W (Anker's dock), and the case limit from 2 mm (ESR, UGREEN's single pad) to 3 mm (UGREEN's Pro stations, Belkin's car mount). A 30 W adapter meets the maker's figure for Apple's puck and the TORRAS AirCircle, and for none of the other bare pads read here.

### Cited Findings

| Charger | Adapter the maker names for 25 W | Adapter in the box | Case limit | Cooling | Source |
|---|---|---|---|---|---|
| Apple MagSafe Charger | 30 W, 15 V/2.0 A | No | No thickness on the pages read | None stated | [Apple](https://support.apple.com/en-us/105047) |
| TORRAS Ostand AirCircle (bare) | "a plug of 30W or more" | No (a 45 W bundle is sold) | Not stated | Fan, can be switched off | [TORRAS](https://www.torraslife.com/products/ostand-aircircle-qi2-25w-fast-fan-cooling-wireless-charger) |
| TORRAS PolarCircle | Not read separately | Yes, 45 W | Not stated | Thermoelectric plate and fan | [TORRAS](https://www.torraslife.com/products/polarcircle-qi2-low-temp-wireless-charger-25w-fast-charge-with-power-adapter) |
| Belkin UltraCharge puck (WIA013 / WIA014) | 36 W | Page offers versions with and without the supply | "Case-compatible", no figure | Passive | [Belkin puck](https://www.belkin.com/p/magnetic-charger-with-qi2-25w/P-WIA013.html), [36 W per Belkin's guide](https://www.belkin.com/company/blog/25w-wireless-charging-guide/) |
| ESR Cyclone | 35 W or higher | No | 2 mm, magnetic | Fan (ESR: 11.7°F cooler) | [ESR](https://www.esrtech.com/products/silver-cyclone-wireless-25w-qi2-charging-pad-stand-cryoboost) |
| UGREEN MagFlow Pro pad | "45W Adapter Required" | No, sold separately | 2 mm, magnetic | Thermoelectric and fan | [UGREEN](https://us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-wireless-charger) |
| UGREEN MagFlow foldable 2-in-1 | 45 W or higher | Not read | Not stated | None stated | [UGREEN](https://us.ugreen.com/products/magflow-qi2-25w-2-in-1-foldable-wireless-charger) |
| UGREEN MagFlow Pro 2-in-1 | 45 W or higher; the display warns when input is low | Not stated | 3 mm, MagSafe-compatible | Thermoelectric | [UGREEN](https://us.ugreen.com/products/magflow-pro-qi2-25w-2-in-1-wireless-charger) |
| UGREEN MagFlow Pro 3-in-1 | 45 W or higher | Yes, 45 W | 3 mm, MagSafe-compatible | Thermoelectric | [UGREEN](https://us.ugreen.com/products/magflow-pro-qi2-25w-3-in-1-wireless-charger) |
| Anker Prime foldable (A25N1) | 45 W, original or single-port | Yes, 45 W | 2.5 mm, MagSafe | Fan | [Anker](https://www.anker.com/products/a25n1-anker-prime-qi2-25w-foldable-3-in-1-wireless-charger) |
| Anker Prime dock (A25X7) | 65 W or higher | Yes, 65 W | 2.5 mm, MagSafe | Thermoelectric and fan | [Anker](https://www.anker.com/products/a25x7-anker-prime-qi2-wireless-charging-station-25w-3-in-1-stand) |
| Belkin UltraCharge Pro 3-in-1 (WIZ040) | Supplied | Yes, 45 W | Not stated | Fan (Belkin: up to 12°F cooler) | [Belkin](https://www.belkin.com/p/3-in-1-magnetic-charging-dock-with-qi2-25w/P-WIZ040.html) |
| ESR CryoBoost Foldable 3-in-1 | Supplied | Yes, 50 W | 2 mm, magnetic | Fan | [ESR](https://www.esrtech.com/products/white-3-in-1-magnetic-foldable-wireless-charger-stand-qi2-25w-us-plug) |

**Car versions [C]**
- Anker A2933: 45 W or higher input; the box has a 60 W dual-port car adapter and a 3.3 ft cable. Anker answers the question about using the car's own USB-C port by saying the charger needs 45 W and to use the included adapter. Case limit 2.5 mm — [Anker](https://www.anker.com/products/a2933-anker-prime-25w-qi2-wireless-car-charger)
- Belkin WIC014 vent mount: 36 W car adapter and 4.9 ft cable included; cases up to 3 mm — [Belkin](https://www.belkin.com/p/magnetic-wireless-car-charger-vent-mount-with-qi2.2-25w/P-WIC014.html)
- UGREEN MagFlow Pro car charger: "a PD45W+ power adapter is required"; the box lists the charger, a 5 ft cable and a manual, no car adapter. 25 W on iPhone 17/16 with iOS 26+ — [UGREEN](https://us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-car-charger)
- ESR OmniLock: Qi2.2 certified, fan-cooled. Fits vent blades 10–32 mm wide and 1–4 mm thick; not bladeless, round or hidden vents — [ESR](https://www.esrtech.com/products/black-omnilock-magnetic-qi2-25w-air-vent-car-mount-charger)

**What one maker promises per iPhone [C]**
- ESR Cyclone: up to 25 W on iPhone 18/17, 16 Pro Max and 16 Plus (35 W input or more); **up to 20 W on iPhone Air, 16 Pro and 16** (35 W input or more); up to 15 W on iPhone 15 to 12 (20 W input or more) — [ESR](https://www.esrtech.com/products/silver-cyclone-wireless-25w-qi2-charging-pad-stand-cryoboost)
- ESR also rules out grips, stands, metal accessories and wallets between phone and pad — [ESR](https://www.esrtech.com/products/silver-cyclone-wireless-25w-qi2-charging-pad-stand-cryoboost)

**Makers' own charge times to 50% (not independent) [C]**
- Anker A25X7: 28 minutes (iPhone 18 Pro) and 22 minutes (17 Pro), both on [the same page](https://www.anker.com/products/a25x7-anker-prime-qi2-wireless-charging-station-25w-3-in-1-stand). Anker A25N1: 26 minutes (17 Pro) — [Anker](https://www.anker.com/products/a25n1-anker-prime-qi2-25w-foldable-3-in-1-wireless-charger)
- Belkin, iPhone 16 on iOS 26: 25 minutes on the [fan-cooled dock](https://www.belkin.com/p/3-in-1-magnetic-charging-dock-with-qi2-25w/P-WIZ040.html), 29 minutes on the [passive puck](https://www.belkin.com/p/magnetic-charger-with-qi2-25w/P-WIA013.html)
- UGREEN Pro 3-in-1: 26 minutes (17 Pro Max) — [UGREEN](https://us.ugreen.com/products/magflow-pro-qi2-25w-3-in-1-wireless-charger). Apple's puck: 30 minutes (iPhone 17) — [Apple](https://www.apple.com/iphone-17/specs/)

### Inferences
- [C] A shopper who already owns a 30 W adapter should look at Apple's puck or the TORRAS AirCircle; ESR (35 W), Belkin's puck (36 W) and UGREEN (45 W) mean buying a bigger adapter as well.
- [C] Belkin's two figures put the fan at 4 minutes to 50% on an iPhone 16 (29 − 25). Same maker and phone, but different products, so the fan is not isolated.

### Gaps
- The brief lists the ESR OmniLock with a 58 W adapter included; ESR's page text as read did not show it. Check before printing.
- Baseus was not researched beyond its WPC entries, and it is not in the brief's product table.
- UGREEN's plain (no-fan) car charger page showed no adapter figure in the text read.

## Why does a 25 W pad give 15 W or less, and what does heat do?

### Takeaway
The phone and the adapter each set a ceiling, and the lower one wins without a warning. Heat, the order of plugging in, and wired accessories can lower it further.

### Cited Findings

**Adapter ceiling [D]**
- WPC: "A 25W station connected to an old 20W brick will charge at less than 25W, and nothing on the device will tell you that's happening." It puts the need at a 30–40 W or larger adapter — [WPC buyer page](https://www.wirelesspowerconsortium.com/blog-pages/best-qi2-25w-charging-stations/)
- Belkin: "A Qi2 25W charger is a coil and a controller. The power comes from the adapter behind it." Below the minimum, it still charges "at whatever the adapter can feed it" — [Belkin guide](https://www.belkin.com/company/blog/25w-wireless-charging-guide/)
- Apple's 25 W tier needs 15 V at 2.0 A; its 15 W tier needs 9 V at 2.22 A — [Apple MagSafe article](https://support.apple.com/en-us/105047). UGREEN's 2-in-1 lists 9 V/3 A, 12 V/3 A and 15 V/3 A inputs — [UGREEN](https://us.ugreen.com/products/ugreen-25w-magnetic-iphone-charger-apple-watch)

**Phone ceiling [D]**
- Belkin: "Put a 25W charger under a 15W phone and the phone sets the pace" — [Belkin guide](https://www.belkin.com/company/blog/25w-wireless-charging-guide/)

**Negotiation [D]**
- Apple: plug the MagSafe Charger into power before placing the phone, which "allows MagSafe to verify it's safe to deliver maximum power." If the phone went on first, remove it, wait three seconds, and put it back — [Apple MagSafe article](https://support.apple.com/en-us/105047)
- ESR: charger and phone communicate, "via NFC on iPhones", to agree on the fastest safe power, and output then adjusts to temperature and battery status — [ESR guide](https://www.esrtech.com/blogs/charging/25w-qi2-wireless-charging-guide)

**Wired accessories cut the rate [C, D]**
- With USB-C or Lightning accessories such as headphones connected, Apple limits charging to **16 W on iPhone 18 Pro and Pro Max, 10 W on iPhone 17 Pro and Pro Max, 16 W on iPhone 17 and iPhone Air, and 7.5 W on the iPhone 16, 16 Plus, 16 Pro, 16 Pro Max and on 15 and earlier**, "to comply with regulatory standards" — [Apple MagSafe article](https://support.apple.com/en-us/105047). Apple's general page still gives one figure, 7.5 W — [About iPhone charge speeds](https://support.apple.com/en-us/120619)
- If a power cable and the MagSafe Charger are both connected, the iPhone charges through the connector — [Apple MagSafe article](https://support.apple.com/en-us/105047)

**Heat [D]**
- Apple: when the iPhone gets too warm, "charging may slow or stop until the temperature lowers". This applies to cable, MagSafe and other wireless chargers, cannot be turned off, and covers iOS 16 or later. Apple advises 32° to 95°F surroundings and removing the case if the phone heats up — [Thermally Limited Charging](https://support.apple.com/guide/iphone/understand-thermally-limited-charging-iph3006fbee4/ios)
- Apple: if the battery gets too warm, "software might limit charging above 80 percent" — [Apple MagSafe article](https://support.apple.com/en-us/105047)
- Apple describes 25 W as "peak power delivery"; actual power varies with iPhone model, adapter wattage and system conditions — [Apple MagSafe article](https://support.apple.com/en-us/105047)
- WPC on fans: "At 25W, under sustained load, measurably. At 15W it matters far less." — [WPC buyer page](https://www.wirelesspowerconsortium.com/blog-pages/best-qi2-25w-charging-stations/)
- Anker says its cooling keeps the phone below 98.6°F at 25 W and that "Without it, heat can trigger speed reductions" — [Anker A25N1](https://www.anker.com/products/a25n1-anker-prime-qi2-25w-foldable-3-in-1-wireless-charger)

**Cases [D]**
- Belkin names a case thicker than about 3 mm, or one with a metal plate or ring inside, as a cause of throttling — [Belkin slow-charging page](https://www.belkin.com/company/blog/why-is-my-phone-charging-so-slowly/). Per-charger limits of 2, 2.5 and 3 mm are in the table above.

### Inferences
- [D] A typical 20 W USB-C adapter tops out at 9 V, so it cannot offer the 15 V level Apple requires for 25 W. Apple's two adapter lines support this, but no source read here states it outright.
- [C] A UGREEN Pro 2-in-1 or 3-in-1 is an exception to WPC's "nothing will tell you": UGREEN says the display shows a low-input alert.

### Gaps
- No Apple figure for the temperature at which charging slows, or for how long 25 W is held.
- No Apple or WPC statement gives the exact watts a 25 W iPhone draws from a 25 W pad on a 20 W adapter. "15 W" is the common shorthand; the sources say only "less than 25W".

## Which of these facts do the cited rival pages not state?

### Takeaway
The saved chat cited only Apple's iPhone 17 spec page and Apple's 1 m MagSafe store page. Belkin's guide, not cited there, is the strongest page on this question and already covers part of the ground.

### Cited Findings

| Fact | [Apple iPhone 17 specs](https://www.apple.com/iphone-17/specs/) | [Apple MagSafe store page](https://www.apple.com/shop/product/mgd74ll/a/magsafe-charger-1-m) | [Belkin guide](https://www.belkin.com/company/blog/25w-wireless-charging-guide/) |
|---|---|---|---|
| 30 W adapter for Apple's puck | Yes | Yes | Yes |
| iPhone 16 and 16 Pro peak at 22.5 W, Air at 20 W | No | No (lists them under 25 W) | Yes |
| Per-model accessory limits (16 W / 10 W / 7.5 W) | No | No | No (word search of the page) |
| Plug in the charger before placing the phone | No | No | No (word search of the page) |
| Adapter minimum per third-party charger (30 / 35 / 45 / 65 W) | No | No | Belkin products only |
| Case limit per charger (2 / 2.5 / 3 mm) | No | No | No (word search of the page) |
| WPC certificate of the phone itself (16 Pro at 20 W) | No | No | No (word search of the page) |
| Older pucks A2580 and A3250 also give 25 W | No | No | No (word search of the page) |

### Inferences
- The strongest original material for the page is the cross-brand table (adapter, box, case limit) next to Apple's per-phone peaks and accessory limits. No single page read here combines them.

### Gaps
- The Belkin guide was checked by word search (headphones, accessory limits, 10W, 16W, thickness, A2580) plus its phone table, not read line by line.

## Unsourced

### Takeaway
These were looked for and could not be opened or confirmed. Do not print them.

### Cited Findings
- None.

### Inferences
- None.

### Gaps
- Anker support articles for the A25X7 and A1504 load as empty pages here. A search summary said Anker holds 25 W only below about 80% battery and that 28–31 W into the charger equals 25 W output. Worth opening in a browser: they would be the best mechanism figures.
- AppleInsider's Belkin review returned HTTP 403. A search summary gave a 24.5 W peak settling at 18–20 W on an iPhone 16 Pro (angle E).
- Apple's Accessory Design Guidelines PDF did not finish downloading, so the often-quoted 2.1 mm MagSafe case limit is not confirmed from Apple.
- Prices were not checked for this angle, apart from Apple's $39.00 puck.
