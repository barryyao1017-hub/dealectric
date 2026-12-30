# Eleven milliseconds decides the gaming-PC question

**Yes, a portable power station can stand in for a UPS on a gaming PC, if it switches to battery in 10 ms or less and its AC output covers the PC and monitor.** The deciding fact is in Intel's power-supply design guide: after wall power is lost, a PC's supply only has to keep its "power good" signal up for more than 11 ms. A station rated 10 ms fits inside that with 1 ms to spare [D]. Stations rated 15 or 20 ms do not. **Best buy: the EcoFlow DELTA 3 Plus ($719, ships now).** StorageReview timed it at just over 8 ms, its manual covers connecting a PC, and it has a USB link for shutdown, though that link needs a workaround on Windows 11. **Best value: the Anker SOLIX C1000 Gen 2 at $529.98 on Amazon, in stock**, rated 10 ms, with one reviewer reporting that his desktop stayed on. If the shopper only needs time to save and shut down, a real UPS is the better purchase: the CyberPower CP1500PFCLCD costs $239.95 and is rated for about 10 minutes at 500 W. A station buys about 1 hour 45 minutes at that load. It gives up voltage correction and simple automatic shutdown, and BLUETTI and Jackery refuse responsibility for workstation use.

*Conventions.* Read date is 2026-12-30 unless another date is given. **[D]** means derived here by arithmetic, not measured. "Record" means Dealectric's own daily store read, Amazon read or cart test, on the date shown. SR is StorageReview; SPA is Solar Power Auditor.

## Which one to buy, and for whom

| Shopper | Pick | Price and stock | Why | What they give up |
|---|---|---|---|---|
| Wants to keep playing or working through an outage | **EcoFlow DELTA 3 Plus**, 1,024 Wh, 1,800 W | [$719](https://us.ecoflow.com/products/delta-3-plus-portable-power-station), ships now (record, 12-28) | [Just over 8 ms](https://www.storagereview.com/review/ecoflow-delta-3-plus-review) measured; no workstation exclusion found; USB link | $189 more than the Anker [D]. T3's reviewer said the fans [ran almost constantly](https://www.t3.com/au/active/outdoor-tech/ecoflow-delta-3-plus-review) |
| Same job, lower price | **Anker SOLIX C1000 Gen 2**, 1,024 Wh, 2,000 W | [$529.98 on Amazon](https://www.amazon.com/dp/B0FN7MSY4L), in stock (record, 12-28) | [10 ms on every AC outlet](https://service.ankersolix.com/article-description/Which-Anker-SOLIX-C1000-Gen-2-AC-output-ports-support-UPS-and-what-is-the-switchover-time); SPA's [desktop stayed on](https://solarpowerauditor.com/power-stations/anker-solix-c1000-gen-2-review/) | No documented PC shutdown link; SPA gives no instrument or load |
| Mid-range PC, tight budget, can wait | **BLUETTI Elite 100 mini**, 1,004.8 Wh, 700 W | [$399](https://www.bluettipower.com/products/elite-100-mini-portable-power-station); $379.05 with DEALECTRIC; ships Jan 19 (record, 12-28) | Kept two gaming PCs running at about 530 and 600 W | 700 W total, so it does not suit a flagship PC plus monitor |
| Long outages, can wait | **BLUETTI Elite 300**, 3,014 Wh, 2,400 W | [$1,299](https://www.bluettipower.com/products/elite-300-portable-power-station); $1,234.05 with DEALECTRIC (cart test 12-29); early February (record, 12-28) | [8 ms](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box) measured; about 5.3 hours at 500 W [D] | BLUETTI's manual excludes workstations |
| Only needs to save and shut down | **CyberPower CP1500PFCLCD**, 1,000 W | [$239.95 on Amazon](https://www.amazon.com/dp/B00429N19W) (12-30; in stock per record, 12-28) | [4 ms rated, 10 minutes at half load, voltage regulation](https://www.avadirect.com/PFC-Sinewave-CP1500PFCLCD-1500-VA-1000-W-Sine-Wave-Tower-UPS/Product/4314891) | Minutes, not hours |

**Why the DELTA 3 Plus leads.** It is the only 1 kWh station here with an instrumented switchover time, a manual that covers PCs, a computer link and no wait. EcoFlow's UK series page also names [desktop computers](https://www.ecoflow.com/uk/delta-3-series-portable-power-station) among the devices its under-10 ms switchover is for. No published test shows it holding up a PC at a stated gaming load, so the page should say so. The nearest thing is an owner report: Slickdeals user avalon (2025-08-19) wrote that ["it catches it every time"](https://slickdeals.net/f/18530533-ecoflow-delta-3-plus-1024wh-lifepo4-power-station-delta-3-series-bag-549-free-shipping), with about 600 W plugged in.

**Why not the cheapest 1,800 W stations.** The DELTA 3 Classic is $510 in the cart and the FOSSiBOT F1800 is $388.55 with code. Both are rated 10 ms, and no independent switchover figure was found for either. For $20 more than the Classic, the Anker has at least one reported desktop test.

## The deciding fact: power-good can drop after 11 ms

Four numbers circulate because they measure different things at different loads. The first five rows come from one document, re-read directly for this report: [Intel's ATX Version 3 design guide, document 336521, revision 2.1a, November 2023](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf). It says it aligns to ATX specification 3.1.

| Figure | What it is | Load | Where |
|---|---|---|---|
| **More than 11 ms, required** | T5: AC loss until the power-good signal (PWR_OK) may drop | Both full and light load | Table 4-10, p. 44, note 3 |
| **12 ms, required** | T5 + T6: AC loss until the output voltages may leave their limits | 100% of full load | Table 4-8, p. 42 |
| More than 16 ms, recommended | T5 | 80% of full load | Table 4-10, p. 44, note 4 |
| 17 ms, recommended | T5 + T6 | 80% of full load | Table 4-8, p. 42 |
| 17 ms, the old requirement | Hold-up, before the current guide | 100% load | Revision history, p. 14 |
| 16 ms | The older power-good figure, [ATX 3.0](https://hwbusters.com/psus/nzxt-c1200-platinum-atx-v3-1-psu-review/6/) per Hardware Busters. SR also uses 16 ms as a general desktop minimum | Not stated | Superseded |

**The researchers do not conflict: 11 ms is the signal and 12 ms is the voltage.** The guide adds a further delay (T6) of more than 1 ms between them, so 11 + 1 = 12. Hold-up is specified at the low end of the input range, 115 VAC / 47 Hz in the US case.

**Use 11 ms as the deadline.** Intel says power-good should be withdrawn once mains power has been gone long enough that operation ["cannot be guaranteed"](https://cdrdv2-public.intel.com/336521/336521_Rev2p1a.pdf). The 11 ms floor also applies at light load, so a lightly loaded PC gets no extra guarantee.

| Station's switchover | Margin to 11 ms [D] | Margin to 12 ms [D] | Reading |
|---|---|---|---|
| About 8 ms, measured (DELTA 3 Plus, Elite 300) | 11 − 8 = +3 | +4 | Inside, with room |
| 10 ms, rated | 11 − 10 = **+1** | +2 | Inside, barely |
| 15 ms, rated (Elite 200 V2) | 11 − 15 = −4 | −3 | Depends on the PC's supply |
| 20 ms, rated (Jackery v2, AC180) | 11 − 20 = −9 | −8 | Depends on a better supply still |

**A negative margin is a risk, not a certain reboot.** Real supplies often beat the minimum. Hardware Busters' data on 974 units (published 2026-12-26) gives a [median full-load hold-up of 18.8 ms in 2026](https://hwbusters.com/psus/psu-hold-up-time-atx-3-1-12ms-17ms/), with 71% at 17 ms or more, 29% between 12 and 17 ms, and under 1% below 12 ms. Its author runs the lab, and makers submitted the units, so the sample is not random.

Power-good drops sooner than the voltage. Four measured supplies lost it at 14.1 to 17.1 ms:

| Power supply | AC loss to power-good drop | Hold-up | Source and stated conditions |
|---|---|---|---|
| XPG KYBER 850 | 14.1 ms | 15.8 ms | [Cybenetics, 2023-08-23](https://www.cybenetics.com/evaluations/psus/2224/); load and input voltage not stated |
| Thermaltake AX 3200W | 14.3 ms | 16.9 ms at full load | [Hardware Busters, 2026-09-20](https://hwbusters.com/psus/thermaltake-ax-3200w-atx-v3-1-psu-review/6/) |
| Gigabyte AE850PM PG5 | 16.5 ms | 20.2 ms | [Hardware Busters, 2026-07-21](https://hwbusters.com/psus/gigabyte-ae850pm-pg5-850w-atx-v3-1-psu-review/6/); test load not stated outright |
| NZXT C1200 Platinum | 17.1 ms | 19.8 ms | [Hardware Busters](https://hwbusters.com/psus/nzxt-c1200-platinum-atx-v3-1-psu-review/6/); the current page says 230 V input, which this read could not confirm |

A 10 ms station clears all four, a 15 ms station clears two, and a 20 ms station clears none [D].

**How new this is.** ChatGPT's saved chat (2026-11-07) recorded no search results or citations, so there are no "cited pages" to compare against. The page must not claim that no cited page states this. Its answer gave no hold-up figure and called its own switchover times illustrative. Among the station pages opened:

- [EcoFlow's blog](https://www.ecoflow.com/us/blog/pure-sine-wave-battery-backup) (2026-12-21) makes the comparison with 12 ms and concludes that a 10 ms switch leaves "only 2 ms".
- [ComputingForGeeks](https://computingforgeeks.com/power-station-vs-ups-homelab/) (updated 2026-12-29) gives 12 and 17 ms.
- Neither mentions power-good or 11 ms. That figure does appear on power-supply pages, including Hardware Busters and [Wikipedia](https://en.wikipedia.org/wiki/Power_good_signal), and **deep in our own current page**. The rebuild should move it to the top.
- The second gap in rival coverage is the set of loaded-PC tests below. No rival round-up opened collects them.

## Tests on real computers support it, up to about 740 W

| Station | Tester, date | Load | Switchover | Stayed on? |
|---|---|---|---|---|
| BLUETTI Elite 400 | [Dylan Bryan, SR, 2026-11-02](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels) | Dell T2 workstation, about 740 W benchmark | 6 ms out, 14.8 ms back (rated 15) | Yes, two cycles |
| BLUETTI Apex 300, 120 V mode | [Kevin OBrien, SR, 2026-11-09](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups) | Dell Pro Precision 9 T2, about 100 W and about 700 W | 16 ms at both loads | Yes |
| BLUETTI Elite 100 mini, **220–240 V Philippine unit** | [BossMac Suba, Back2Gaming, 2026-11-09](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/) | Gaming desktop, 528 W average, 599 W peak | Not timed; rated under 10 ms | Yes |
| BLUETTI Elite 100 mini, region not stated | [There's A Trick For That, via The Cool Down, 2026-09-06](https://www.thecooldown.com/green-tech/bluetti-elite-100-mini-backup-battery-review/) | Gaming workstation, about 600 W | Not timed | Yes |
| Anker SOLIX C1000 Gen 2 | [Scott Caine, SPA, 2026-10-06](https://solarpowerauditor.com/power-stations/anker-solix-c1000-gen-2-review/) | "My desktop PC", watts not stated | 10 ms, method not stated | Yes |
| OUPES UPS 1200 (0 ms online or 8–10 ms economy) | [lon.tv, 2026-10-25](https://blog.lon.tv/2026/10/25/oupes-ups-1200-review/); unit supplied free | Gaming desktop, gaming laptop and lights, about 650 W; then about 1,000 W | Not timed | Yes |

**Both stations with a timed switchover at a gaming-size load are sold out.** BLUETTI's US store listed the Elite 400 at $1,599 and the Apex 300 at $1,699, both sold out (record, 12-28). None of these tests names a graphics card, and none pairs a US 120 V gaming desktop with an instrumented time.

### Every measured switchover, side by side

| Unit | Maker's rating | Measured, wall to battery | Load | Source |
|---|---|---|---|---|
| BLUETTI Elite 400 | 15 ms | **6 ms** | About 740 W | [SR, 2026-11-02](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels) |
| BLUETTI Elite 300 | 10 ms | **8 ms** (8.25 back) | Workstation, about 100 W | [SR, 2026-08-27](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box) |
| EcoFlow DELTA 3 Max Plus | Under 10 ms | 8 ms | Workstation, watts not stated | [SR, 2025-09-30](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) |
| EcoFlow DELTA 3 Plus | Under 10 ms | **Just over 8 ms** | Workstation, watts not stated | [SR, 2025-01-02](https://www.storagereview.com/review/ecoflow-delta-3-plus-review) |
| EcoFlow DELTA 3 Ultra Plus | Under 10 ms | 8.25 ms | Workstation, watts not stated | [SR, 2025-09-30](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) |
| Jackery Explorer 2000 Plus | [20 ms](https://images.thdstatic.com/catalog/pdfImages/29/294b06bd-196e-4a98-882e-8b6dfd01b283.pdf) | 8.7 ms | EPYC workstation, idle | [SR, 2023-10-27](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) |
| EcoFlow RIVER 3 Plus | Under 10 ms | 9 ms | Workstation, watts not stated | [SR, 2025-02-12](https://www.storagereview.com/review/ecoflow-river-3-plus-review-compact-power-station-with-600w-output-ups-support) |
| Anker SOLIX C1000 Gen 2 | 10 ms | 10 ms, method not stated | Desktop PC, watts not stated | [SPA, 2026-10-06](https://solarpowerauditor.com/power-stations/anker-solix-c1000-gen-2-review/) |
| BLUETTI Elite 100 V2 | 10 ms | 10 ms, method not stated | Home office, watts not stated | [SPA, 2026-10-06](https://solarpowerauditor.com/power-stations/bluetti-elite-100-v2-review/) |
| Anker SOLIX F3800 | 20 ms | 13 ms (14 back) | ThinkStation P520, watts not stated | [SR, 2024-06-21](https://www.storagereview.com/review/anker-solix-f3800-do-we-really-need-gas-generators) |
| BLUETTI AC60 | Under 20 ms | About 13.8 ms; [14.875 ms](https://www.storagereview.com/review/bluetti-ac60-portable-power-station-review) in an earlier test | EPYC, idle | [SR, 2023-10-27](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) |
| BLUETTI AC70 | Under 20 ms | About 14 ms | EPYC, idle | Same page |
| UGREEN PowerRoam 1200 | Under 20 ms | About 15.3 ms | EPYC, idle | Same page |
| BLUETTI Apex 300, 120 V mode | 20 ms | 16 ms | About 100 W and 700 W | [SR, 2026-11-09](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups) |
| Anker SOLIX F2000 | 20 ms | **About 27.4 ms** | EPYC, idle | [SR, 2023-10-27](https://www.storagereview.com/review/portable-power-stations-actually-work-pretty-well-as-a-ups) |
| EcoFlow DELTA 2 | Under 30 ms | **About 38.5 ms**; stayed on "but just barely" | EPYC, idle | Same page |
| *UPS:* Eaton 5PX G2 | Under 10 ms | 8.6 ms | EPYC, idle | Same page |
| *UPS:* CyberPower CP1500PFCLCD | 4 ms | About 8–11 ms | Not stated for this test | [Custom PC Review, 2017-04-30](https://www.custompcreview.com/?p=41209) |

Three readings matter for the shopper:

- **Ratings miss both ways.** The F2000 and DELTA 2 were 7 to 9 ms slower than rated, and the Elite 400 was 9 ms faster [D]. A measured model deserves more trust than a rated one.
- **There are two gaps, not one.** The Elite 400 took 6 ms to reach battery and 14.8 ms to return to the wall. A test at home should cover both directions.
- **A normal UPS is not automatically faster.** SR's Eaton took 8.6 ms, and [APC rates the BR1500MS2](https://content.abt.com/documents/158109/apc-surge-protector-BR1500MS2-spec-sheet.pdf) at 8 ms typical and 10 ms maximum. The CyberPower measurement is nine years old and covers two models together, so print it only with its date.

**Advice the page can give:** save your work, start a game, cut power to the station at the breaker or a switched strip, restore it, and do it twice. An idle desktop does not show how the PC behaves in a game. Jackery's manual also tells buyers to [test several times](https://www.mrsolar.com/content/pdf/jackery/jackery-1000-v2.pdf) before relying on it.

## What a station lacks against a real UPS

### Automatic shutdown works on paper, less so on Windows

EcoFlow says the DELTA 3 Plus ["sends a signal before the battery is fully depleted"](https://www.ecoflow.com/uk/delta-3-series-portable-power-station) so that a server can save data and shut down. Its [US manual](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US) describes a USB-C link to macOS, Windows and Linux through Power Manager software, with the cable not included. The manual mentions monitoring and UPS settings, not shutdown.

**On Windows 11 the link can fail.** A developer reports that DELTA 3 Plus firmware from September 2026 fails with ["Code 10"](https://github.com/twolven/ecoflow-delta3-windows-ups), because Windows refuses the device's descriptor. The workaround is a different USB driver plus Network UPS Tools, with shutdown at 15% by default. This is one developer's report.

Three limits elsewhere in the range:

- The **DELTA 3 Max** ["does not support UPS-HID functionality"](https://www.ecoflow.com/uk/delta-3-max-plus-portable-power-station/support), and the [DELTA 3 Classic manual](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US) has no computer-link section.
- [Network UPS Tools' hardware list](https://networkupstools.org/stable-hcl.html) includes the DELTA 3 Plus and RIVER 3 Plus. It has no rows for BLUETTI, Anker, Jackery or OUPES.
- The RIVER 3 Plus has been [reported not to raise a low-battery alert](https://computingforgeeks.com/power-station-vs-ups-homelab/) in that software.

A conventional UPS does this as a standard feature. APC's PowerChute offers ["graceful shutdown"](https://www.se.com/th/en/work/support/product-support/ups-management-software-guide.jsp) over USB, and the BR1500MS2 [ships with a USB cable](https://content.abt.com/documents/158109/apc-surge-protector-BR1500MS2-spec-sheet.pdf). With an hour or more of battery, this matters little to someone at the desk. It matters for a PC left on overnight, which loses power hard when the station runs flat.

### Voltage correction is missing

In normal use the station passes wall power straight to the PC. EcoFlow warns that in this bypass mode ["the instability of grid power may cause improper operation or damage"](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US) to the appliance. A line-interactive UPS instead [raises or lowers the voltage](https://www.se.com/us/en/faqs/FA158913/) through a transformer without using its battery. The CyberPower page lists [1,445 joules](https://www.avadirect.com/PFC-Sinewave-CP1500PFCLCD-1500-VA-1000-W-Sine-Wave-Tower-UPS/Product/4314891) of surge protection and the APC [1,080](https://content.abt.com/documents/158109/apc-surge-protector-BR1500MS2-spec-sheet.pdf). No station manual the researchers read gives a joule figure.

EcoFlow's app has a "Disable Grid Bypass Output" setting that runs devices from the station's own AC output. The manual does not say how it affects switchover, so do not sell it as a 0 ms mode.

### Two brands disclaim workstation use

| Maker and model | What the manual says | Document |
|---|---|---|
| BLUETTI Elite 100 V2, Elite 200 V2, Elite 300 | "Not for devices like data servers or workstations that require high-performance UPS. BLUETTI assumes no liability for issues arising from violating this restriction." | US manuals, wording re-read directly: [100 V2](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/4bacc59f-3d8b-44be-9627-159956a5b92f.pdf), [200 V2](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf), [300](https://s4.bluettipower.com/bluetti/purchasePageBiz/2026/03/Elite%20300%20User%20Manual%20US%20EN-FR-1772623629263-39f7.pdf) |
| BLUETTI Elite 400 | Same exclusion | [Reported by SR](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels) |
| BLUETTI AC180 | "Test the function before use to avoid risk of data loss" | [Manual p. 9](https://pdf.lowes.com/productdocuments/459bd19a-7be5-43b3-a27d-8811c15761b2/63957094.pdf) |
| Jackery Explorer 1000 v2, 2000 v2, 1000 Plus, 2000 Plus | No 0 ms switching; do not connect data servers or workstations; test first; connect one device | [1000 v2](https://www.mrsolar.com/content/pdf/jackery/jackery-1000-v2.pdf), [2000 v2, EU edition](https://cdn-reichelt.de/documents/datenblatt/D400/JACK_EXP_2000_V2_ANL-EN.pdf), [1000 Plus](https://images.thdstatic.com/catalog/pdfImages/39/398d333f-e729-4db0-bd1c-97ee735b61bf.pdf), [2000 Plus](https://images.thdstatic.com/catalog/pdfImages/29/294b06bd-196e-4a98-882e-8b6dfd01b283.pdf) |
| EcoFlow DELTA 3 Plus, DELTA 3, DELTA 3 Classic | No server or workstation exclusion found | [Plus](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US), [3](https://manuals.ecoflow.com/us/product/delta-3?lang=en_US), [Classic](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US) |
| Anker SOLIX C1000 Gen 2 | No exclusion found | [User guide](https://m.media-amazon.com/images/I/61cygJ8e2gL.pdf) |

No manual read names a gaming PC. The fair wording is that the maker "won't stand behind workstation use", not that it bans gaming PCs.

### Settings and limits to print

- **EcoFlow: set the AC timeout to "never".** The manual says the AC port [switches off after an idle period](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US) and gives no default time. A sleeping PC could look idle [D].
- **The wall inlet caps the load, not the inverter.** US models here take 15 A at 120 V, which is 1,800 W [D]. The Elite 200 V2 (2,600 W), Elite 300 (2,400 W) and C1000 Gen 2 (2,000 W) all pass 1,800 W at most while plugged in. On the two BLUETTIs with a combined figure (100 V2 and 200 V2), that 1,800 W includes charging. None of this limits an 800 W PC.
- **Boost modes are not headroom.** EcoFlow says X-Boost is [unavailable on wall power and unsuitable for voltage-protected devices](https://manuals.ecoflow.com/us/product/delta-3-plus?lang=en_US).

## Every candidate, with its figures

Runtime is usable Wh ÷ load × 60, from a full battery [D]. "Rated" means no delivered-energy figure was found, so real runtime will be shorter.

### Stations

| Station | Switchover: rated; measured | AC output | Usable Wh | Minutes at 300 / 500 / 800 W [D] | Price and stock | Why it wins or loses |
|---|---|---|---|---|---|---|
| **EcoFlow DELTA 3 Plus** | 10 ms; just over 8 ms | 1,800 W | [910](https://www.storagereview.com/review/ecoflow-delta-3-plus-review) | 182 / 109 / 68 | [$719](https://us.ecoflow.com/products/delta-3-plus-portable-power-station), ships now (12-28) | **Top pick** |
| **Anker SOLIX C1000 Gen 2** | 10 ms; 10 ms (SPA) | 2,000 W; 1,800 W plugged in | [890](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/anker-solix-c1000-gen-2) | 178 / 107 / 67 | [$529.98 Amazon](https://www.amazon.com/dp/B0FN7MSY4L), in stock (12-28); [$579.99 Anker](https://www.ankersolix.com/products/c1000-gen2), ships Feb 16 (12-30) | **Value pick**; no shutdown link |
| **BLUETTI Elite 100 mini** | Under 10 ms; not timed | 700 W | [860](https://www.back2gaming.com/review/bluetti-elite-100-mini-portable-power-station/) (220–240 V unit) | 172 / 103 / over its limit | $399; $379.05 with code; Jan 19 (12-28) | Cheapest with gaming-PC tests; low output |
| **BLUETTI Elite 300** | 10 ms; 8 ms | 2,400 W; 1,800 W plugged in | [2,670](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box) | 534 / 320 / 200 | $1,299; $1,234.05 with code; early Feb (12-28) | Long-outage pick; price and wait |
| EcoFlow DELTA 3 Classic | [10 ms](https://manuals.ecoflow.com/us/product/delta-3-classic?lang=en_US); none | 1,800 W | About 850 (1,024 × [83%](https://www.thesolarlab.com/review/ecoflow-delta-3-classic)) | 170 / 102 / 64 | [$529](https://us.ecoflow.com/products/delta-3-classic-portable-power-station?variant=54691871227977), $510 in cart; no ship delay listed (12-28) | Unmeasured; no computer link |
| BLUETTI Elite 100 V2 | 10 ms; 10 ms (SPA) | 1,800 W | [890](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/bluetti-elite-100-v2) | 178 / 107 / 67 | [$549](https://www.bluettipower.com/products/elite-100-v2-portable-power-station); $521.55 with code; Jan 20 (12-28) | Wait, plus workstation exclusion |
| FOSSiBOT F1800 | [10 ms or less](https://us.fossibot.com/products/fossibot-f1800?variant=52274071929154) (record); none | 1,800 W | 1,024 rated | 205 / 123 / 77, rated | $409; $388.55 with code; Jan 9 (12-30) | Cheapest 1,800 W; no test, manual not read |
| EcoFlow DELTA 3 | [10 ms](https://manuals.ecoflow.com/us/product/delta-3?lang=en_US); none | 1,800 W | [870](https://www.outdoorgearlab.com/reviews/camping-and-hiking/power-station/ecoflow-delta-3) | 174 / 104 / 65 | $629; mid-January (12-28) | Costs more than the Classic, also unmeasured |
| EcoFlow DELTA 3 Max | [Under 10 ms](https://www.ecoflow.com/us/blog/pure-sine-wave-battery-backup); none | 2,400 W | 2,048 rated | 410 / 246 / 154, rated | [$949](https://us.ecoflow.com/products/ecoflow-delta-3-max-portable-power-station-2048wh?variant=55917251526729), ships now (12-28) | Longest runtime under $1,000 that ships now; unmeasured; no shutdown link |
| EcoFlow DELTA 3 Max Plus | Under 10 ms; 8 ms | Not in the notes | [1,640](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) | 328 / 197 / 123 | $1,199, **sold out** (12-28) | Not for sale |
| EcoFlow DELTA 3 Ultra Plus | Under 10 ms; 8.25 ms | 3,600 W (listing title) | [2,610](https://www.storagereview.com/review/ecoflow-delta-3-max-plus-ultra-plus-review-scalable-portable-power-stations-for-home-and-off-grid-use) | 522 / 313 / 196 | [$1,699](https://us.ecoflow.com/products/ecoflow-delta-3-ultra-plus-portable-power-station-3072wh), ships now (12-30) | Best long runtime without a wait; $465 over the Elite 300 |
| BLUETTI Elite 200 V2 | [15 ms](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf); not timed | 2,600 W; 1,800 W plugged in | [1,910](https://www.storagereview.com/review/portable-power-meets-lab-grade-reliability-bluetti-elite-200-v2-review) | 382 / 229 / 143 | $949 (12-30); $901.55 with code (12-28); late January | 4 ms past the floor on its rating. It did hold a 986 W–1.1 kW server rack |
| BLUETTI Elite 400 | 15 ms; 6 ms | 2,600 W | [3,070](https://www.storagereview.com/review/bluetti-elite-400-review-3840wh-2600w-6ms-ups-switchover-on-wheels) | 614 / 368 / 230 | $1,599, **sold out** (12-28) | Best evidence, not for sale |
| BLUETTI Apex 300 | 20 ms (120 V mode); 16 ms | 3,840 W | Not read | Not derived | $1,699, **sold out** (12-28) | Slow and unavailable |
| Jackery Explorer 1000 v2 | 20 ms; none | 1,500 W | 1,070 rated | 214 / 128 / 80, rated | [$559 Amazon](https://www.amazon.com/dp/B0D7PPG25F), in stock (12-28) | Rating is past the floor; exclusion |
| Jackery Explorer 2000 v2 | 20 ms; none | 2,200 W | 2,042 rated | 408 / 245 / 153, rated | [$999](https://www.jackery.com/products/jackery-explorer-2000-v2-portable-power-station) (12-28) | Same |
| BLUETTI AC180 | [20 ms](https://pdf.lowes.com/productdocuments/459bd19a-7be5-43b3-a27d-8811c15761b2/63957094.pdf); none | 1,800 W | [1,030 at 350 W](https://www.storagereview.com/review/bluetti-ac180-portable-power-station-review) | 206 / 124 / 77 | $549 last listed, **sold out** (12-28) | Slow and unavailable |
| Jackery Explorer 5000 Plus | [0 ms online, 20 ms default](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf) | 3,600 W in online mode | 5,040 rated | Not derived | $3,499 Amazon, in stock (12-28) | Only large station here with 0 ms at 120 V; oversized for a PC, about 134.5 lb |
| OUPES UPS 1200 | [0 ms online, 10 ms or less ECO](https://www.thesolarlab.com/review/oupes-ups-1200) | 1,200 W | 368 rated | 74 / 44 / 28, rated | About $449 with code when reviewed; **no current price** | Strong fit if 0 ms matters; ships in economy mode; needs a price |

The Jackery 5000 Plus has a trap worth stating: its 0 ms mode is off by default, works only on the NEMA 5-20 outlets, and [returns to the 20 ms mode after a restart](https://cdn.shopify.com/s/files/1/0752/9591/6344/files/Explorer_5000_Plus_User_Manual-US.pdf).

### Conventional UPS units

| UPS | Output | Transfer time | Runtime | Price |
|---|---|---|---|---|
| **CyberPower CP1500PFCLCD** | 1,500 VA / 1,000 W, sine wave | [4 ms](https://www.avadirect.com/PFC-Sinewave-CP1500PFCLCD-1500-VA-1000-W-Sine-Wave-Tower-UPS/Product/4314891) rated | 10 min at half load, 2.5 at full (same page); [6 min 40 s at 480 W](https://www.puravidabybrandt.com/?p=74926) measured by Pura Vida, 2026-06-19 | $239.95 at [Amazon](https://www.amazon.com/dp/B00429N19W) and AVADirect (ships in 3–5 days) |
| APC Back-UPS Pro BR1500MS2 | 1,500 VA / 900 W, sine wave | [8 ms typical, 10 ms maximum](https://content.abt.com/documents/158109/apc-surge-protector-BR1500MS2-spec-sheet.pdf) | [12 min 43 s at 450 W](https://smarthomecompared.com/ups/apc-back-ups-pro-br1500ms2), second-hand from APC's calculator | [$339.99 at Markertek](https://www.markertek.com/product/apc-br1500ms2/apc-br1500ms2-back-ups-pro-1500va-sinewave-power-supply-10-outlets-2-usb-charging-ports-avr-lcd), in stock |
| APC Back-UPS Pro Gaming BGM1500B | [1,500 VA / 900 W](https://www.se.com/us/en/product/BGM1500-US), sine wave | Not sourced | Not sourced | [$284.61 on Amazon](https://www.amazon.com/dp/B0C4R5JK74); stock not read |
| CyberPower OL1500RTXL2UN (online) | 1,500 VA / 1,350 W, sine wave | [0 ms](https://www.accu-tech.com/hubfs/Smart%20App%20Online%20UPS%20Series.pdf?hsLang=en) | 16 min at 500 W (same sheet) | [$1,775.95 at AVADirect](https://www.avadirect.com/Smart-App-Online-OL1500RTXL2UN-1500-VA-1350-W-125V-Black-Sine-Wave-3U-Rackmount-Tower-UPS/Product/10449574) |

### Derived figures, one line each

All of these are arithmetic from the inputs above, not measurements.

| Figure | Arithmetic |
|---|---|
| DELTA 3 Plus at 500 W | 910 ÷ 500 × 60 = 109 min |
| C1000 Gen 2, Elite 100 V2 at 500 W | 890 ÷ 500 × 60 = 107 min |
| DELTA 3 / DELTA 3 Classic at 500 W | 870 ÷ 500 × 60 = 104 min / 850 ÷ 500 × 60 = 102 min |
| Elite 100 mini at 500 W | 860 ÷ 500 × 60 = 103 min |
| Elite 200 V2 / Elite 300 at 500 W | 1,910 ÷ 500 × 60 = 229 min / 2,670 ÷ 500 × 60 = 320 min |
| Cautious check on Elite 200 V2, [BLUETTI's formula](https://s4.bluettipower.com/bluetti_lgf/support/2025/05/2e595f43-44bf-471a-8eff-da42abfbbcca.pdf) | 2,073.6 × 0.9 × 0.85 ÷ 510 × 60 = 187 min |
| Cost per minute at 500 W: Elite 100 mini | 379.05 ÷ 103 = $3.68 |
| Elite 300 / Elite 200 V2 | 1,234.05 ÷ 320 = $3.86 / 901.55 ÷ 229 = $3.94 |
| Elite 100 V2 / C1000 Gen 2 (Amazon) | 521.55 ÷ 107 = $4.87 / 529.98 ÷ 107 = $4.95 |
| DELTA 3 Classic / DELTA 3 Plus | 510 ÷ 102 = $5.00 / 719 ÷ 109 = $6.60 |
| CP1500PFCLCD | 239.95 ÷ 10 = $24.00 |
| OL1500RTXL2UN | 1,775.95 ÷ 16 = $111.00 |
| Price gap, DELTA 3 Plus over CP1500PFCLCD | 719 − 239.95 = $479.05 |
| Price gap, C1000 Gen 2 (Amazon) over CP1500PFCLCD | 529.98 − 239.95 = $290.03 |
| CP1500PFCLCD margin to 11 ms, on its rating | 11 − 4 = 7 ms |

Cost per minute favours stations, but only for someone who will use the minutes. The 500 W case is realistic: Back2Gaming's desktop averaged 528 W in a game. The 300 W and 800 W columns are planning loads, not sourced averages.

## What not to recommend, and why

- **Any 15 or 20 ms station chosen for a gaming PC:** the Elite 200 V2, Jackery v2 models and AC180. Their ratings are past Intel's floor, and better-rated stations cost less. Do not say they will fail: the Apex 300 held a workstation at about 700 W with a 16 ms gap.
- **EcoFlow DELTA 2 and Anker F2000**, including used ones. Both measured slower than their ratings.
- **BLUETTI Elite 30 V2.** It passes [980 W from the wall but inverts only 600 W](https://www.bluettipower.com/products/elite-30-v2-portable-power-station) (earlier Dealectric read, 12-09), so an 800 W PC runs until the outage and then overloads it.
- **EcoFlow RIVER 3 Plus.** It is quick at 9 ms, but 600 W and 286 Wh suit a small PC only, and it was unavailable on Amazon (record, 12-28).
- **The Elite 100 mini for a flagship PC.** The Cool Down reports that it [shut down at 900 W](https://www.thecooldown.com/green-tech/bluetti-elite-100-mini-backup-battery-review/) in a separate check.

## Corrections to the current page

| Current page | Change to |
|---|---|
| Leads with one supply's 14.1 ms and a margin column built on it | Lead with Intel's 11 ms floor. Keep 14.1 ms as one example of four (14.1 to 17.1 ms). It was a 2023 test with no stated load |
| 11 ms cited to Hardware Busters, deep in the text | Cite Intel 336521 rev 2.1a, Table 4-10, p. 44 |
| "A gaming PC resets when its power supply drops the power-good signal" | No strong source was found. Wikipedia says the signal controls the processor's reset line, but tags that as needing a citation. Use Intel's wording |
| "A 20 ms switchover is past the 14.1 ms window" as a verdict | Call it a risk, and add the Apex 300 result |
| "None of these tests used a named gaming PSU under GPU load" | Still true as worded, but add the loaded tests at 528 to 740 W |
| Table cell: DELTA 3 Plus "can send the PC a shutdown signal" | Put the Windows 11 fault beside it; it is only in the body text now |
| C1000 Gen 2 shown only at $579.99 with a Feb 16 wait | Add Amazon: $529.98, in stock (12-28) |
| C1000 Gen 2 and Elite 100 V2: "on the rating" only | Add SPA's reported 10 ms, noting that no method is given |
| Elite 100 V2, 2.0 h on rated capacity | 1.8 h (890 ÷ 500) |
| DELTA 3 Classic, 2.0 h on rated capacity | 1.7 h (850 ÷ 500) |
| AC180, 2.3 h on rated capacity | 2.1 h (1,030 ÷ 500) |
| Elite 300 and 200 V2 output shown as 2,400 and 2,600 W | Add 1,800 W while plugged in |
| Elite 200 V2's 15 ms credited to SR | Cite BLUETTI's US manual |
| Workstation exclusion given for the Elite 300 only | Add the Elite 100 V2, Elite 200 V2 and Jackery models |
| No conventional UPS in the table | Add the CP1500PFCLCD as the answer for "just save and shut down" |
| DELTA 3 Plus, "in stock, read 12-24" | $719, ships now (12-28) |

## Where sources and researchers disagree

| Question | Figures | How to handle it |
|---|---|---|
| Hold-up time | 11, 12, 16, 17 ms | Resolved above: signal or voltage, and which load |
| **Any independent figure for the C1000 Gen 2 or Elite 100 V2?** | Researchers: none. SPA: 10 ms on both | Attribute to Scott Caine by name. He gives no instrument, and other Dealectric research found his fridge runtimes inconsistent. Do not rank it with SR's instrumented tests |
| C1000 Gen 2 wait | Researchers: ships Feb 16. Record: in stock on Amazon | Both are true, for different sellers |
| DELTA 3 Plus switchover | SR: just over 8 ms. [Backup Power Hub](https://backuppowerhub.com/ecoflow-ups-mode-transfer-times/): 30 ms. [EveZone](https://evezone.evetech.co.za/performance-pulse/ecoflow-delta-3-plus-review-enough-power-to-run-a-gaming-pc-during-load-shedding) (South Africa): under 30 ms | Use SR and EcoFlow's manual. Backup Power Hub says it does no lab tests |
| Has anyone tied a station's rating to the ATX figure? | One researcher: no page read. EcoFlow's blog does, with 12 ms | Claim only the 11 ms power-good comparison as ours |
| CP1500PFCLCD transfer | 4 ms rated; 8–11 ms measured in 2017 | Print both with dates, or the rating alone |
| CP1500PFCLCD runtime near 500 W | 10 min (seller's spec); 6 min 40 s at 480 W (Pura Vida) | Print "about 7 to 10 minutes" |
| CP1500PFCLCD output | AVADirect's title says 900 W, its table 1,000 W | Use 1,000 W |
| BR1500MS2 price | $339.99 Markertek (read today); [$299.99](https://smarthomecompared.com/ups/apc-back-ups-pro-br1500ms2) and [$305.99](https://techfuelhq.com/reviews/apc-back-ups-pro-br1500ms2-review-2026/) second-hand | Use Markertek, or re-read |
| BR1500MS2 runtime at 450 W | 12.7 min; [14.5 min](https://techfuelhq.com/reviews/apc-back-ups-pro-br1500ms2-review-2026/) | "About 13 to 15 minutes, second-hand" |
| C1000 Gen 2 usable energy | 890 Wh (OutdoorGearLab); 884 at 300 W (SPA); [850 at about 250 W](https://www.notebookcheck.net/Lighter-stronger-and-faster-but-Anker-Solix-C1000-Gen-2-power-station-review.1190194.0.html) (Notebookcheck, **230 V unit**) | Use 890 |
| Elite 100 V2 wall input | 1,800 W (manual V5.1); [2,300 W](https://s4.bluettipower.com/bluetti_lgf/support/2026/05/81a69e72-f8b6-41e9-a057-24a767ff28a5.pdf) (V3.1) | Use 1,800 W: newer, and marked 120 V |
| Elite 200 V2 US manual | One researcher found only the EU edition | A 120 V edition exists and was re-read. It says 15 ms, with the same exclusion |

**Non-US evidence to label:** Back2Gaming's Elite 100 mini (220–240 V, Philippines), Notebookcheck's C1000 Gen 2 (230 V), the Jackery 2000 v2 manual (EU edition), and TechRadar's Elite 100 V2 review (UK 230 V unit). EcoFlow's shutdown-signal and DELTA 3 Max statements come from its UK pages.

## Re-read or leave out before publishing

**Re-read first:**

- C1000 Gen 2 price and stock on Amazon, because the value pick depends on it.
- CP1500PFCLCD seller and stock on Amazon.
- OUPES UPS 1200: current US price, stock and maker's page. With a price it could be the pick for 0 ms at a sensible size.
- Elite 100 mini manual: check for the workstation exclusion and a plugged-in limit. No researcher found it.
- EcoFlow's US pages for the shutdown-signal wording.
- Whether EcoFlow firmware newer than September 2026 fixes the Windows fault.
- Quotes from web pages came through a reading tool. Check the wording before printing them as quotes. The Intel, BLUETTI and APC PDF text was read directly.

**Could not be sourced, so leave out:**

- Any test of a power station with a named graphics card, or a US 120 V gaming desktop with an instrumented switchover time.
- An instrumented switchover time for the C1000 Gen 2, Elite 100 V2, Elite 200 V2, DELTA 3, DELTA 3 Classic, DELTA 3 Max, AC180, or either Jackery v2.
- Hold-up of a named 850 W supply at a 300 to 500 W gaming load.
- Whole-system wall draw for RTX 50-series PCs.
- Transfer time and runtime for the APC BGM1500B.
- Surge joules for any station.
- Delivered energy for the Jackery v2 models, FOSSiBOT F1800, DELTA 3 Max and OUPES.
- The claim that simulated sine wave shuts down gaming power supplies. CyberPower's page refused access.
- Hobotech figures quoted by WhatPowerFor, whose originals were not found.
- TechRadar's Elite 100 V2 UPS test. An earlier Dealectric read (12-14) says a roughly 200 W office setup stayed on, but the text was cut off today.

## Conclusion

The usual advice, "look for 10 ms", turns out to be right for a more precise reason than the pages that repeat it give. Ten milliseconds is the slowest common rating that fits inside what every power supply built to Intel's current guide must tolerate. That turns a vague caution into a rule a shopper can check on a spec sheet, and it explains why a cheaper 10 ms station is a better choice here than a larger 15 ms one.

The purchase then turns on time, not speed. Real UPS units measured or rated at 4 to 11 ms are not clearly faster than the best stations, so nobody should pay $500 or more for a station expecting better protection. They should pay it to keep playing. The recommendation is most likely to change if someone publishes an instrumented C1000 Gen 2 test, which could make the cheaper Anker the outright pick, or if the Elite 400 returns to stock.
