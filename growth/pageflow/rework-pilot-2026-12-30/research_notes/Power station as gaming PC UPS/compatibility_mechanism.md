# Power station as a gaming-PC UPS: compatibility (angle C) and mechanism (angle D)

All pages and documents below were read on 2026-12-30. "Read directly" means I extracted the PDF text myself; the other pages were read through a fetch tool that summarises, so check a quote against the page before printing it in quotation marks. No price was read for this file (use the brief's table).

## The ATX hold-up requirement, and what happens at 10, 20 and 30 ms (angle D)

### Takeaway
Intel's current ATX guide makes a PSU ride through only 12 ms without input at full load, and lets it drop its "power good" signal after 11 ms. So a station rated 10 ms fits inside the required minimum, one rated 15 ms fits only the *recommended* 80%-load figure, and one rated 20 or 30 ms fits neither.

### Cited Findings

**The specification (read directly, PDF pages 42 and 44; Intel document 336521, Rev 2.1a, November 2023)**
- Section 4.2.9: "The power supply shall maintain output regulations per Table 4-2 despite a loss of input power at the low-end nominal range-115 VAC / 47 Hz or 230 VAC / 47 Hz according to Table 4-8." — [Intel ATX Version 3 Design Guide 2.1a](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- Table 4-8, Voltage Hold-Up Time (T5 + T6): REQUIRED 12 ms at 100% of full load; RECOMMENDED 17 ms at 80% of full load — [Intel](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- Table 4-10, T5 "AC loss to PWR_OK hold-up time": required > 11 ms (for both full and light load), recommended > 16 ms (at 80% of full load) — [Intel](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- Table 4-10, T6 "PWR_OK inactive to DC loss delay": > 1 ms, required and recommended — [Intel](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- PWR_OK "should be de-asserted to a low state when any of the +12 VDC, +5 VDC, or +3.3 VDC output voltages fall below its voltage threshold, or when mains power has been removed for a time sufficiently long enough, such that power supply operation cannot be guaranteed" (section 4.3.1) — [Intel](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)
- What changed: the guide's revision history says "Before only a Required level was 17 ms @ 100% load. Now there is both a Required level and Recommended level." — [Intel, p. 14](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)

**What real PSUs do (Hardware Busters, article by crmaris, published 2026-12-26; author discloses that they founded and run Cybenetics, the lab behind the data)**
- 974 public Cybenetics results for ATX, SFX and SFX-L units tested 2021-2026, hold-up measured at full load; server and ATX12VO units excluded — [Hardware Busters](https://hwbusters.com/psus/psu-hold-up-time-atx-3-1-12ms-17ms/)
- Tested in 2026 (209 units): 71% held 17 ms or more, 29% held 12 to under 17 ms, under 1% held less than 12 ms — [Hardware Busters](https://hwbusters.com/psus/psu-hold-up-time-atx-3-1-12ms-17ms/)
- Tested in 2025 (241 units): 73% / 26% / 1%. In 2022 (75 units): 69% / 21% / 9%. In 2021 (102 units): 64% / 17% / 20% — [Hardware Busters](https://hwbusters.com/psus/psu-hold-up-time-atx-3-1-12ms-17ms/)
- Median hold-up: 18.9 ms (2022), 21.5 ms (2023), 18.8 ms (2026) — [Hardware Busters](https://hwbusters.com/psus/psu-hold-up-time-atx-3-1-12ms-17ms/)
- The author's view: "I still think 12 ms at full load sets the bar too low." — [Hardware Busters](https://hwbusters.com/psus/psu-hold-up-time-atx-3-1-12ms-17ms/)
- Limits the author gives: manufacturers submitted the units, so the sample is not random, and one platform sold under two names counts twice — [Hardware Busters](https://hwbusters.com/psus/psu-hold-up-time-atx-3-1-12ms-17ms/)
- Example of power-good dropping before the voltage does: MSI MAG A1200PLS (ATX 3.1), hold-up "exceeds 17 ms", but PWR_OK hold-up "is below 16 ms" — [Hardware Busters review](https://hwbusters.com/psus/msi-mag-a1200pls-pcie5-atx-v3-1-psu-review/6/)

**Named switchover tests that bear on the mechanism**

| Station | Measured | Maker's rating at the time | Tester, date |
|---|---|---|---|
| EcoFlow DELTA 3 Plus | just over 8 ms (workstation connected) | 10 ms | [StorageReview, Dylan Dougherty, 2025-01-02](https://www.storagereview.com/review/ecoflow-delta-3-plus-review) |
| EcoFlow RIVER 3 Plus | 9 ms | <10 ms | [StorageReview, Dylan Dougherty, 2025-02-12](https://www.storagereview.com/review/ecoflow-river-3-plus-review-compact-power-station-with-600w-output-ups-support) |
| BLUETTI Elite 300 | 8 ms to battery; 8.25 ms back to the wall | 10 ms or less | [StorageReview, Dylan Bryan, 2026-08-27](https://www.storagereview.com/review/bluetti-elite-300-review) |
| Jackery Explorer 2000 Plus | 8.7 ms | none listed in the article (its manual says within 20 ms) | [StorageReview, Kevin OBrien, 2023-10-27](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) |
| BLUETTI AC60 | about 13.8 ms | <20 ms | same article |
| BLUETTI AC70 | about 14 ms | <20 ms | same article |
| Ugreen PowerRoam 1200 | about 15.3 ms | <20 ms | same article |
| Anker SOLIX F2000 | about 27.4 ms (slower than its rating) | 20 ms | same article |
| EcoFlow DELTA 2 | about 38.5 ms (slower than its rating) | <30 ms | same article |
| Eaton 5PX G2 1000W (a normal UPS, baseline) | 8.6 ms | <10 ms | same article |

- Method for the 2023 rows: a Tyan AMD EPYC workstation "at idle", Quarch power module logging every 125 µs — [StorageReview](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)
- The DELTA 2's 38.5 ms did not crash that workstation: it "passed the test with our Tyan workstation, but just barely", and the author calls that PSU "incredibly overbuilt" — [StorageReview](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups)
- StorageReview says many desktops are designed around a 16 ms hold-up minimum. That is the older guidance; the current required figure is 12 ms at full load — [StorageReview](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups); superseded by [Intel](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf)

### Inferences
One line of arithmetic each, station rating against the ATX figures above:

| Station's switchover | vs required power-good (>11 ms, any load) | vs required hold-up (12 ms, full load) | vs recommended (17 ms, 80% load) |
|---|---|---|---|
| 10 ms | 1 ms inside | 12 − 10 = 2 ms inside | 7 ms inside |
| 15 ms (Elite 200 V2) | 4 ms outside | 15 − 12 = 3 ms outside | 2 ms inside |
| 20 ms (Jackery v2, AC180) | 9 ms outside | 8 ms outside | 3 ms outside |
| 30 ms (first EcoFlow DELTA) | 19 ms outside | 18 ms outside | 13 ms outside |

- A 20 ms rating is longer than the median PSU's full-load hold-up in 2026 (18.8 ms), so on the rating alone it is worse than a coin toss at full load. The rating is a ceiling, though: the 2000 Plus is rated 20 ms and measured 8.7 ms.
- A gaming PC rarely loads its PSU fully, and hold-up stretches as load falls, which is why slow stations often work in casual tests. The risk is highest in a game, when the draw is highest. An outage test at the desktop proves little: test with a game running.
- "Outside the spec" means the PSU maker never promised it, not that the PC will certainly reboot.

### Gaps
- I found no named test that cut wall power to a power station while an RTX-class PC was under gaming load and logged both the switchover time and the PC's outcome.
- The Hardware Busters article does not break results down by load, PWR_OK or ATX 3.0 versus 3.1.

## What each maker's manual says about UPS use and excluded equipment (angle C)

### Takeaway
The trap is that a fast rating and an exclusion sit in the same manual: BLUETTI rates the Elite 100 V2 and Elite 300 at 10 ms and still says the UPS feature is not for "data servers or workstations", with no liability. Jackery says the same at 20 ms. EcoFlow's DELTA 3 series and Anker's C1000 Gen 2 rate 10 ms and I found no such exclusion in their UPS sections. No maker's manual I read names a gaming PC as excluded.

### Cited Findings

| Model | Switchover in the manual | What the manual excludes or requires | Document |
|---|---|---|---|
| EcoFlow DELTA 3 Plus | "standby UPS with a transfer time of 10 ms" | UPS section names no excluded equipment. Not for "life-sustaining medical equipment" | [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US) |
| EcoFlow DELTA 3 | "standby UPS with a transfer time of 10 ms" | Same, plus the grid-input condition below | [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3?lang=en_US) |
| EcoFlow DELTA 3 Classic | "standby UPS with a transfer time of 10 ms" | Same; no computer-link section | [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US) |
| EcoFlow RIVER 3 Plus | "within 10 ms" | Connected appliances must total under 600 W in UPS use | [EcoFlow US manual](https://manuals.ecoflow.com/us/product/river-3-plus?lang=en_US) |
| EcoFlow DELTA (first generation) | "within 30ms" | "does not support 0ms switching. Please do not connect the product to any device that requires 0ms UPS, such as data servers and workstations." | [Manual p. 12, ManualsLib](https://www.manualslib.com/manual/2503300/Ecoflow-Delta.html?page=12) |
| BLUETTI Elite 100 V2 | "within 10 ms" / "≤10 ms" | "Not for devices like data servers or workstations that require high-performance UPS. BLUETTI assumes no liability for issues arising from violating this restriction." | [Manual V5.1, EN/FR, pp. 17-21, read directly](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf) |
| BLUETTI Elite 300 | 10 ms | Same exclusion, word for word | [US manual V1.0, pp. 19-21, read directly](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) |
| BLUETTI Elite 200 V2 | "within 15 ms" / "≤15 ms" | Same exclusion, word for word | [EU manual V3.0, pp. 17-22, read directly](https://cdn.shopify.com/s/files/1/0557/7159/4918/files/Elite_200_V2_User_Manual_EU_EN-DE-1-26.pdf) (EU edition; US edition not found) |
| BLUETTI AC180 | "≤20ms" | "Test the function before use to avoid risk of data loss." | [Manual at Lowe's, p. 9, read directly](https://pdf.lowes.com/productdocuments/459bd19a-7be5-43b3-a27d-8811c15761b2/63957094.pdf) |
| Anker SOLIX C1000 Gen 2 | "UPS supports 10 ms" | UPS section names no excluded equipment | [User guide copy on manuals.plus, p. 10, read directly](https://manuals.plus/anker-solix/c1000-gen-2-portable-power-station-manual.pdf); [Anker support](https://service.ankersolix.com/article-description/Which-Anker-SOLIX-C1000-Gen-2-AC-output-ports-support-UPS-and-what-is-the-switchover-time): every AC outlet supports it, 10 ms |
| Jackery Explorer 1000 v2 (JE-1000D) | "within 20ms" | "does not support 0ms switching. Do not connect to equipment with high uninterruptible power requirements such as data servers and workstations. Please test several times to confirm compatibility before use and it is recommended to connect to only one device." No liability for equipment failure or lost data | [Manual at Mr. Solar, p. 4, read directly](https://www.mrsolar.com/content/pdf/jackery/jackery-1000-v2.pdf) (US dealer's copy with Jackery's Australian contact address) |
| Jackery Explorer 2000 v2 (JE-2000D) | "within 20ms" | Same text as the 1000 v2 | [EU manual at Reichelt, p. 5, read directly](https://cdn-reichelt.de/documents/datenblatt/D400/JACK_EXP_2000_V2_ANL-EN.pdf) (EU edition) |
| Jackery Explorer 1000 Plus / 2000 Plus | "within 20ms", called "a non-professional UPS function" | Same exclusion | US manuals, read directly: [1000 Plus p. 7](https://images.thdstatic.com/catalog/pdfImages/39/398d333f-e729-4db0-bd1c-97ee735b61bf.pdf), [2000 Plus p. 8](https://images.thdstatic.com/catalog/pdfImages/29/294b06bd-196e-4a98-882e-8b6dfd01b283.pdf) |
| Jackery Explorer 5000 Plus | Backup UPS ≤20 ms (default); Online UPS 0 ms | See the online-UPS section | [US manual, pp. 4 and 11, read directly](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf) |
| DJI Power 1000 V2 | within 0.01 seconds (10 ms), in DJI's lab | None listed on the page read | [heliguy, a DJI dealer](https://www.heliguy.com/blogs/knowledge-base/what-is-the-ups-mode-of-dji-power-1000-v2-how-do-i-use-it/) |
| DJI Power 2000 | No time given in the UPS section | Uses "a computer" as its example load, but: "only supports basic UPS feature and does not support 0ms seamless switching. DO NOT connect the power station to devices that require 0ms UPS, such as a medical equipment." One device at a time | [Manual v1.2 at Costco UK, p. 16, read directly](https://www.costco.co.uk/mediapermalink/674131_UserManual) (UK retailer's copy) |

**Limits that apply while it is acting as a UPS**
- EcoFlow: in UPS use the station "requires more power input from the grid than it provides to connected loads"; "Otherwise, the power station is unable to function as a UPS since its batteries won't maintain a charge." — [DELTA 3 Classic US manual](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US), [DELTA 3 US manual](https://manuals.ecoflow.com/us/product/delta-3?lang=en_US)
- Anker C1000 Gen 2: AC input in bypass mode 1,800 W max, although the station is rated 2,000 W on battery — [user guide, p. 19](https://manuals.plus/anker-solix/c1000-gen-2-portable-power-station-manual.pdf)
- BLUETTI Elite 100 V2: AC input 1,800 W max (charging + bypass) in manual V5.1; an older V3.1 manual says 2,300 W — [V5.1](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf); contradicted by [V3.1](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/81a69e72-f8b6-41e9-a057-24a767ff28a5.pdf). Use V5.1: it is the newer version, and its EN/FR text suggests the North American edition.
- Overload boost does not rescue a PC. Anker: SurgePad "does not function in bypass mode" and "does not support precision instruments and other devices that have voltage protection" — [user guide, p. 11](https://manuals.plus/anker-solix/c1000-gen-2-portable-power-station-manual.pdf). EcoFlow says the same of X-Boost, which is also unavailable while the station is on wall power — [DELTA 3 Classic US manual](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US)

### Inferences
- A gaming PC with a high-end GPU is electrically close to a workstation, so the BLUETTI and Jackery wording is best told to the shopper as "the maker won't stand behind it", not as "it won't work". StorageReview measured the Elite 300 at 8 ms and called that well within PC needs, while noting that BLUETTI disclaims the use.
- On paper (rating plus manual text), the cleanest fits among our linked models are the EcoFlow DELTA 3 Plus, DELTA 3 and DELTA 3 Classic and the Anker C1000 Gen 2: 10 ms and no workstation exclusion found. Only the DELTA 3 Plus among them also has a measured switchover here.
- The Elite 200 V2 costs more than the Elite 100 V2 but switches more slowly on paper (15 ms against 10 ms), so for this job the bigger model is the weaker choice.

### Gaps
- US-edition manuals for the Elite 200 V2, Explorer 1000 v2 and Explorer 2000 v2 were not found; the copies cited are EU or carry an Australian contact.
- "No exclusion found" for EcoFlow rests on the fetch tool's reading of the manual pages. Anker's rests on a manuals.plus copy, because Anker's own guide page did not load.
- The Power 2000 and Power 1000 V2 were not checked for official US sale.

## Which stations are online (0 ms), and which can tell the PC to shut down (angles C and D)

### Takeaway
Almost every station here is a standby UPS, with a real gap at switchover. Two exceptions have a 0 ms online mode: the Jackery Explorer 5000 Plus, which drops back to 20 ms mode after any restart, and the OUPES UPS 1200. For automatic shutdown, only EcoFlow's DELTA 3 Plus and RIVER 3 Plus have a documented computer link and an entry in the Network UPS Tools list.

### Cited Findings

**0 ms / online mode**
- Jackery Explorer 5000 Plus: "The backup UPS function is enabled by default." For 0 ms, turn on Online UPS in the app or press the DC and AC buttons together — [US manual p. 11, read directly](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf)
- Same page: in online mode "only NEMA 5-20 output ports work and support 0 ms switching, with a maximum output power of 3600W" — [US manual p. 11](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf)
- Same page: "The system settings will return to backup UPS mode once the product restarts in online UPS mode." — [US manual p. 11](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf)
- Size of that answer: 5,040 Wh and about 134.5 lb — [US manual p. 4](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf)
- OUPES UPS 1200: 368 Wh, 1,200 W, double conversion with 0 ms in Online Mode, 10 ms or less in ECO Mode; about $449 with the reviewer's code when reviewed — [The Solar Lab, undated](https://www.thesolarlab.com/review/oupes-ups-1200)
- The OUPES ships in economy mode (stated 8-10 ms); online mode "uses more electricity, produces more heat, and runs the internal cooling fan harder". A gaming desktop stayed on through a power cut in both modes. OUPES supplied the unit free — [lon.tv, 2026-10-25](https://blog.lon.tv/2026/10/25/oupes-ups-1200-review/)

**Shutdown signalling**
- DELTA 3 Plus: "When in UPS mode, DELTA 3 Plus can communicate with other devices using a USB-C data cable"; macOS, Windows and Linux; the cable is not included — [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US)
- RIVER 3 Plus: USB-B port with the USB-B to USB-A cable included, used with EcoFlow's Power Manager software on a computer or NAS — [EcoFlow US manual](https://manuals.ecoflow.com/us/product/river-3-plus?lang=en_US)
- DELTA 3 Classic: its manual has no computer or NAS link section; USB is described only for charging — [EcoFlow US manual](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US)
- Network UPS Tools (NUT) hardware list: Ecoflow Delta 3 Plus, USB, driver usbhid-ups, support level 3; River 3 Plus is listed by USB with no driver or level shown in its row. No rows for BLUETTI, Anker, Jackery or DJI — [NUT hardware list](https://networkupstools.org/stable-hcl.html)
- EcoFlow support entered NUT in a change merged on 2025-03-13. Its author had tested only a RIVER 3 Plus — [NUT pull request 2837](https://github.com/networkupstools/nut/pull/2837)
- It is not plug-and-play everywhere: a DELTA 3 Plus was not detected by NUT 2.8.2 on pfSense 2.8.1 — [Netgate forum](https://forum.netgate.com/topic/199753/pfsense-2.8.1-nut-2.8.2_5-package-ecoflow-ups). A RIVER 3 Plus owner's NUT service still stopped after an update to 2.8.4 — [Rockstor forum, 2025-12-02](https://forum.rockstor.com/t/problems-with-nut/10813)
- OUPES UPS 1200: a rear USB connection is meant to let a connected computer shut down by itself; the review names no operating systems — [lon.tv](https://blog.lon.tv/2026/10/25/oupes-ups-1200-review/)

### Inferences
- With hours of battery instead of minutes, missing shutdown signalling matters less for a player at the desk. It matters for a PC left on overnight: when the battery runs out, the PC loses power hard.
- If the buyer wants the PC to shut itself down, the choice among our linked models narrows to the DELTA 3 Plus; the cheaper DELTA 3 Classic does not document the link.

### Gaps
- EcoFlow's manuals describe monitoring and "UPS settings", but none I read says in words that Power Manager shuts a PC down automatically. StorageReview's RIVER 3 Plus review mentions "automatic shutdown capabilities" without showing a test.
- No manufacturer document was opened for the OUPES UPS 1200, and its current price was not checked.

## Waveform, surge protection and voltage regulation (angle D)

### Takeaway
While the wall is live the PC runs on raw grid power passed straight through, so a station does not clean up sags and surges the way a line-interactive UPS does. The makers say as much, mostly in their bypass notes.

### Cited Findings
- EcoFlow: "When powering appliances in bypass mode, the instability of grid power may cause improper operation or damage to the appliance." — [DELTA 3 Classic US manual](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US); same warning in the [DELTA 3 Plus manual](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US)
- Anker: "The grid supplies power directly to AC devices (bypass mode)." — [C1000 Gen 2 user guide, pp. 16-17](https://manuals.plus/anker-solix/c1000-gen-2-portable-power-station-manual.pdf)
- Jackery: with the wall connected, "the AC power comes from the mains, not the battery of the product" — [Explorer 1000 v2 manual, p. 4](https://www.mrsolar.com/content/pdf/jackery/jackery-1000-v2.pdf)
- BLUETTI offers a Grid Self-Adaption mode, switched on in the app, that adjusts "to handle power fluctuations, protecting the unit and connected devices" — [Elite 100 V2 manual V5.1, p. 19](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf)
- Popular Mechanics: "Portable power stations oftentimes lack the same level of voltage regulation and surge protection" as a UPS — [Amber Joglar, via AOL, 2026-04-01](https://www.aol.com/articles/replace-ups-backup-portable-power-194845199.html)
- Power-factor-corrected PSUs (the kind in gaming PCs): APC says its Back-UPS and Smart-UPS SC models can take up to 8 ms to transfer, after which such a PSU draws an inrush, so it sizes the UPS at the PSU's rated output × 1.25 (its example: 600 W, giving 750 W) — [Schneider Electric FA158939](https://www.se.com/eg/en/faqs/FA158939/)

### Inferences
- APC's rule applied to an 850 W PSU: 850 × 1.25 = 1,063 W of output wanted. The 1,800 W stations here clear it; a 600 W RIVER 3 Plus does not. The rule was written for APC's own units, so treat it as a sanity check.
- A plain surge protector between the wall and the station is a sensible addition, but I found no maker document that recommends one, so do not attribute it.

### Gaps
- CyberPower's pages on active-PFC supplies and simulated sine wave refused the fetch (HTTP 405) and were not retried, so the "simulated sine wave can shut down an active-PFC PSU" claim has no opened source here.
- I found no joule or clamping figure for surge protection in any station manual read.

## What the rival pages leave out

### Takeaway
None of the rival pages I could read ties a station's rating to the current ATX figures (12 ms hold-up, 11 ms power-good). The BLUETTI exclusion is already stated by one rival page; the ATX comparison is the stronger new fact.

### Cited Findings
The brief records no search results or citations for this question (ChatGPT's 2026-11-07 answer cited none), so there is no cited rival list. These are pages my own searches returned:

| Page | States | Does not state |
|---|---|---|
| [StorageReview round-up, 2023](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) | Measured times; a 16 ms hold-up minimum | The current 12 ms requirement, power-good timing, maker exclusions, USB signalling |
| [StorageReview Elite 300, 2026](https://www.storagereview.com/review/bluetti-elite-300-review) | 8 ms measured; about 16 ms hold-up; BLUETTI's server/workstation exclusion | The 12 ms and 11 ms figures; shutdown signalling |
| [UDPOWER gaming PC guide, 2026-08-14](https://udpwr.com/blogs/portable-power-station-knowledge/gaming-pc-backup-power) | Its own models' 10 ms ratings; sine wave for active PFC | Any hold-up figure, exclusions, USB signalling, surge protection |
| [Popular Mechanics via AOL, 2026-04-01](https://www.aol.com/articles/replace-ups-backup-portable-power-194845199.html) | Transfer time matters; weaker regulation and surge protection | Any figure in ms, any hold-up figure, exclusions, shutdown signalling |
| [Hardware Busters, 2026-12-26](https://hwbusters.com/psus/psu-hold-up-time-atx-3-1-12ms-17ms/) | 12 ms and 17 ms; the 974-PSU data | Power stations, transfer times, power-good timing |

### Inferences
- **Best finding for the page:** the ATX guide requires only 12 ms of hold-up at full load and lets power-good drop after 11 ms, so 10 ms is the slowest common rating that fits the requirement; 15 and 20 ms do not. None of the five pages above makes that comparison.
- Second-best: the Jackery 5000 Plus's 0 ms mode is off by default and resets to 20 ms mode after a restart. None of the five states it.
- Our current page uses one PSU's measured 14.1 ms window. The spec floor and the 974-unit distribution are a broader basis and could replace or sit beside it.

### Gaps
- PC Gamer's UPS guide returned only navigation text, so what it states is unknown.
- Anker's and EcoFlow's own blog posts on this exact topic were not used: Anker's blog sits on its store site, which the brief puts off limits, and EcoFlow's did not answer. Anker's appears in search results for this question, so check it before claiming that nobody states the ATX comparison.

## Unsourced

### Takeaway
Looked for and not obtained; leave these out of the page.

### Cited Findings
- None (this section lists only what could not be sourced).

### Inferences
- None.

### Gaps
- REI's two EcoFlow manual PDFs, a device.report copy of a DJI manual, a manuals.plus copy of the Power 1000 V2 manual and a B&H PDF all refused the request (HTTP 403). None was retried in another form.
- DJI's own US Power 1000 V2 FAQ redirected to a 404 page, so DJI's 10 ms figure rests on a dealer's page.
- DELTA 2 Max manual: downloaded but could not be read.
- Not researched: DELTA 3 Max, DELTA 3 Ultra Plus, DELTA 3000 Gen4, Anker S2000 and C2000 Gen 2, BLUETTI Apex and FridgePower, and the ALLPOWERS, FOSSiBOT, GEYOTO, Growatt, ALLWEI, Dabbsson, VTOMAN and Tenergy models in the brief's table. No UPS claim should be made for them from this file.
