# BLUETTI Apex 200 vs Apex 300: normalised specs and derived costs (angles A and B)

Read date for every source: 2026-12-31, unless a line says otherwise.
- **Prices:** Dealectric's daily store check of BLUETTI's US store, read 2026-12-28 (B500K + trolley 2026-12-24). They come from the brief's table and, for the Apex 300 configurations, from `src/products.py`. I did not open the store. Store links below only identify the listing.
- **Apex 300 prices are last-listed prices.** The station and all its bundles were sold out on 2026-12-28. The Apex 200 is a pre-order shipping early March 2027.
- **Manuals:** the Apex 300 manual and four pages of the Apex 200 manual were read as page images.

**Best findings, in order**
1. **[B] A panel-wired Apex 300 system costs about the same as BLUETTI's panel-wired Apex 200 bundle and holds more.** Apex 300 + 2× B500K + $699 kit = $6,298 for 13,004.8 Wh at 120/240 V. The only Apex 200 bundle with a panel kit is $6,299 for 10,649.6 Wh at 120 V. The Apex 200 bundle has more output (6,000 W against 3,840 W).
2. **[A] The two can be joined.** BLUETTI's Apex 200 manual says a connected Apex 300 acts as its expansion battery: up to 7,440 W and 5,324.8 Wh. No rival page I read states this.
3. **[B] At light loads the smaller Apex 200 runs longer,** because BLUETTI's manuals give it about 10 W of self-consumption against about 20 W. The crossover is a 115 W average load on the bare units and 365 W with one B500K each. Backup Power Hub says the Apex 300 runs about 8% longer on the same load.
4. **[A] In 240 V mode the Apex 300's 120 V outlets are derated** to 1,920 W per pair, and its TT-30R falls to 16 A. The Apex 200 gives 3,200 W on its TT-30R.

## Each model's spec sheet and manual figures, and which expansion batteries fit

### Takeaway
Rated capacity differs by only 204.8 Wh. The real differences are 240 V output, idle draw, solar input, weight and the end-of-life point behind the shared "6,000+ cycles".

### Cited Findings

**Side by side [A]**

| Spec | Apex 200 | Apex 300 | What makes it comparable |
|---|---|---|---|
| Rated battery | 2,560 Wh (51.2 V, 50 Ah) [1] | 2,764.8 Wh (51.2 V, 54 Ah) [2] | Apex 300 +204.8 Wh, +8% |
| Usable by BLUETTI's own formula | 95% depth × "over 90%" inverter [1] | same factors [2] | × 0.855: 2,189 Wh against 2,364 Wh |
| Efficiency, same reviewer | 90% [3] | about 85% [4] | 2,304 Wh against 2,350 Wh, so the gap shrinks to 46 Wh |
| Continuous AC | 3,200 W; 3,600 W with an expansion unit [1] | 3,840 W [2] | Add one battery and the gap is 240 W, not 640 W |
| Motor-type surge | Alone: 3,840-4,800 W for 10 s. With expansion: 4,320-5,400 W for 10 s [1] | 3,840 W for 2 min; 5,400 W for 10 s with an expansion battery [5] | With a battery attached, both give up to 5,400 W for 10 s |
| Power Lifting (resistive heat only) | 5,400 W; "actual output power is still 3,200 W" [1] | 7,680 W; device runs below its rated power [6] | Not a surge rating on either |
| Output voltage | 120 V on every AC port [1] | 120 V, or 120/240 V by selector [2] | Only the Apex 300 runs 240 V loads |
| Largest 120 V outlet | TT-30R 3,200 W (3,600 W with expansion) [1] | TT-30R 3,600 W in 120 V mode, 16 A in 240 V mode [2] | 16 A × 120 V = 1,920 W |
| 5-20R outlets | 3 [1] | 4; 1,920 W per pair in 240 V mode [2] | See the conflict note below |
| Self-consumption, maker | about 10 W [1] | about 20 W [2] | 240 against 480 Wh a day |
| Idle, measured | 12.8 W [3] | about 20 W [4]; about 19.5 W [7] | 307 against 468-480 Wh a day |
| Wall charging, included cord | 1,800 W max [1] | 1,800 W max including bypass [2] | Same |
| Wall charging, high-current port | 3,200 W (30 A) [1] | 3,840 W (50 A port) [2] | |
| Solar input | 3,000 W: 1,000 W XT60 (12-60 V) + 2,000 W MC4 (60-280 V, 16 A) [1] | 2,400 W: 2 × 1,200 W XT60 (12-60 V, 20 A) [2] | Apex 200 +600 W; its larger port needs a string of 60 V or more |
| AC + solar together | 3,200 W; 4,600 W with expansion [1] | 3,840 W; 6,240 W with 1-6 B300K [2] | Bare, the Apex 200 can add only 200 W of wall power to full solar |
| Weight | 59.3 lb [1] | 83.78 lb [2] | 24.5 lb apart |
| Cycle rating | 6,000+ to **70%** [8] | 6,000+ to **80%** [9] | Different end points |
| Station warranty | 5 years [8] | 5 years [9] | Same |
| ECO auto-off | **Off** by default [1] | **On** by default: AC shuts off after 4 h under 10 W [6] | The Apex 300 manual says to disable it for refrigerators |

Sources for the table:
1. [Apex 200 US manual V1.0](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf), pp. 18, 28, 29, 31
2. [Apex 300 US manual, December 2025 file](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20Manual%20US%20EN-FR-1766559036434-ebae.pdf), pp. 26, 27, 29
3. [The Solar Lab, Apex 200](https://www.thesolarlab.com/review/bluetti-apex-200) (undated)
4. [The Solar Lab, Apex 300](https://www.thesolarlab.com/review/bluetti-apex-300) (undated, voltage mode not stated)
5. [Backup Power Hub comparison](https://backuppowerhub.com/compare/bluetti-apex-200-vs-apex-300/), updated 2026-11-14. This surge line is second-hand: the manual pages I read do not list a timed surge.
6. [Apex 300 US manual, earlier copy at US Solar Supplier](https://ussolarsupplier.com/cdn/shop/files/Apex_300_User_Manual_US_EN.pdf), p. 18
7. [ESS News, Tristan Rayner, 2025-09-17](https://www.ess-news.com/?p=6613), inverters on
8. [TechWriter EDC, Blair Witkowski](https://techwriteredc.com/bluetti-apex-200-review/), also [Backup Power Hub](https://backuppowerhub.com/compare/bluetti-apex-200-vs-apex-300/). The Apex 200 manual states neither figure in its spec table.
9. [Apex 300 US spec sheet](https://ussolarsupplier.com/cdn/shop/files/APEX_Spec_1.pdf)

**Measured usable energy, Apex 300 [A]**
- 2.39 kWh delivered before shutdown (about 86%). With two B300K: 7.38 kWh of 8,294.4 Wh (about 89%). Load was a large blower fan on a power meter — [StorageReview, Kevin OBrien, 2026-11-09](https://www.storagereview.com/review/bluetti-apex-300-review-3840w-240v-grid-input-limit-ups)
- 2,290 Wh (83%) running a dehumidifier — [Outdoor Life, Laura Lancaster, 2025-05-20](https://outdoorlife.com/gear/bluetti-apex-300-the-latest-entry-in-the-stackable-power-station-wars)
- 2.55 kWh at 3.8 kW and 2.58 kWh at 2 kW on a UK unit (Trusted Reviews), as reported by [Backup Power Hub](https://backuppowerhub.com/compare/bluetti-apex-200-vs-apex-300/). I could not open the original, and it is not the US model.
- Backup Power Hub says no measured usable capacity exists for the Apex 200 — [same page](https://backuppowerhub.com/compare/bluetti-apex-200-vs-apex-300/)

**Expansion batteries [A]**

| | Apex 200 | Apex 300 |
|---|---|---|
| Maker's list | Up to 6 B300 Pro, B300K, B500 Pro or B500K, 33,280 Wh max ([Apex 200 manual, p. 24](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf)) | Up to 6 B300K, 19,353.6 Wh ([Apex 300 manual, p. 22](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20Manual%20US%20EN-FR-1766559036434-ebae.pdf)); also 6 B300S or 4 B300 ([spec sheet](https://ussolarsupplier.com/cdn/shop/files/APEX_Spec_1.pdf)) |
| B500K | Yes, 6 | Yes, 6: "Connect up to 6 * B500K batteries for each Apex 300" ([BLUETTI B500K data sheet, p. 9](https://cdn-reichelt.de/documents/datenblatt/D400/BLUETTI_B500K_DB-EN.pdf)). The December 2025 manual does not list it. |
| Mixing models | "Not recommended" ([p. 24](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf)) | Mixing B300 and B300S "is not recommended" ([p. 22](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20Manual%20US%20EN-FR-1766559036434-ebae.pdf)) |
| Two units in parallel (Hub A1) | 6,000 W, 66,560 Wh ([p. 25](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf)) | 7,680 W, 38,707.2 Wh with B300K ([p. 23](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20Manual%20US%20EN-FR-1766559036434-ebae.pdf)) |
| Three units | 6,000 W, 99.84 kWh ([Reviewed, TJ Donegan, 2026-11-05](https://www.reviewed.com/tech/content/bluetti-apex-200-power-station-review)) | 11,520 W, 58,060.8 Wh with B300K ([p. 23](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20Manual%20US%20EN-FR-1766559036434-ebae.pdf)); 100 kWh with 18 B500K ([data sheet, p. 7](https://cdn-reichelt.de/documents/datenblatt/D400/BLUETTI_B500K_DB-EN.pdf)) |

- **Apex 200 joined to an Apex 300:** "The connected Apex 200 or Apex 300 unit functions as an expansion battery and adds capacity through the expansion battery port."
  - BLUETTI's figures: Apex 200 + Apex 300, up to 7,440 W and 5,324.8 Wh; with 5 B300K, 19,148.8 Wh.
  - Limits: only one additional Apex unit, with up to 5 battery packs in total. Each unit charges and discharges independently.
  - Source: [Apex 200 manual, p. 25](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf)
- **B300K:** 2,764.8 Wh, 65.04 lb — [B300K manual, CA90 version, p. 16](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/B300K_User_Manual_US-AU_EN_CA90.pdf). Rated 4,000+ cycles with a 3+1 year warranty — [BLUETTI B300K flyer](https://s4.bluettipower.com/b2b-optimization/B300K%20flyer%20en%20V2.0.pdf)
- **B500K:** 5,120 Wh, 99.21 lb — [B500K manual, p. 15](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/B500K_User_Manual_EN_9580b249-a7e0-48bc-a574-4f86970d952b.pdf). Rated 3,500+ cycles to 80%, warranty "TBD" — [B500K data sheet, p. 17](https://cdn-reichelt.de/documents/datenblatt/D400/BLUETTI_B500K_DB-EN.pdf)
- **Lifting:** BLUETTI recommends three people for 70.5 to 121.3 lb — [B500K manual, p. 6](https://cdn.shopify.com/s/files/1/0536/3390/8911/files/B500K_User_Manual_EN_9580b249-a7e0-48bc-a574-4f86970d952b.pdf). By that table the 83.78 lb Apex 300 is a three-person lift and the 59.3 lb Apex 200 a two-person lift.

### Inferences
- **[A] Cycle life on one end point.** If fade is linear (my assumption, not BLUETTI's), the Apex 200 reaches 80% at 6,000 × 20 ÷ 30 = 4,000 cycles, against 6,000 for the Apex 300. At one cycle a day that is 11 against 16 years. For outage-only use it does not matter.
- **[A] An expanded system ages at the battery's rating.** The add-on batteries are rated 3,500+ (B500K) and 4,000+ (B300K) cycles, so the stations' cycle gap matters less once batteries hold most of the energy.
- **[A] StorageReview's two runs imply each B300K added 2,495 Wh:** (7,380 − 2,390) ÷ 2 = 2,495 Wh, or 90% of its rating.
- **[B] Wh per lb:** Apex 200, 2,560 ÷ 59.3 = 43.2. Apex 300, 2,764.8 ÷ 83.78 = 33.0. B300K, 42.5. B500K, 51.6.
- **[B] Solar refill at 70% of rated input (my assumption):** Apex 200, 2,560 ÷ (3,000 × 0.7) = 1.2 h. Apex 300, 2,764.8 ÷ (2,400 × 0.7) = 1.6 h. Backup Power Hub already states both.

### Gaps
- **Outlet-count conflict, needs a fix on our side.** The Apex 200 manual lists **3** × NEMA 5-20R plus one TT-30R. Our record and current page data say 4 × 120 V 20 A plus a TT-30R. Electrek's sponsored post says "four app-controllable Smart AC outlets", which fits 3 + the TT-30R.
- **B300K warranty conflict:** BLUETTI's flyer and StorageReview say 3+1 years; our record says 5 years.
- **B500K cycle conflict:** the data sheet says 3,500+. Retail listings seen only in search results say 4,000+ or 6,000+. I used the data sheet.
- **Idle in 240 V mode, and idle with batteries attached:** no figure I could open. BLUETTI's old community threads on this now redirect to a new forum home page.

## Prices today

### Takeaway
At list price the Apex 300 costs $200 to $500 more than the Apex 200 in the same configuration. It is sold out, so its figures are last-listed prices.

### Cited Findings

| Configuration | Apex 200 | Apex 300 (sold out, last listed) | Gap |
|---|---|---|---|
| Station alone | [$1,399](https://www.bluettipower.com/products/apex-200-expandable-power-station) | [$1,699](https://www.bluettipower.com/products/apex-300-home-battery-backup) | $300 |
| + 1 B300K | [$2,549](https://www.bluettipower.com/products/apex-200-b300k) | [$2,799](https://www.bluettipower.com/products/apex-300-b300k) | $250 |
| + 2 B300K | [$3,699](https://www.bluettipower.com/products/apex-200-2-b300k) | [$3,899](https://www.bluettipower.com/products/apex-300-2-b300k) | $200 |
| + 1 B500K | [$3,299](https://www.bluettipower.com/products/apex-200-b500k) | [$3,799](https://www.bluettipower.com/products/b500k2-apex-300) | $500 |
| + 2 B500K | no single-unit bundle in our records | [$5,599](https://www.bluettipower.com/products/b500k2-2-apex-300) | - |
| Two stations + 2 B300K + Hub A1 | [$6,299](https://www.bluettipower.com/products/2-apex-200-2-b300k-hub-a1-home-integration-kit), **panel kit included** | [$6,099](https://www.bluettipower.com/products/2-apex-300-2-b300k-hub-a1), no panel kit | - |

- B300K alone: $1,199, pre-order, ships Jan 20, 2027 — [listing](https://www.bluettipower.com/products/apex-300-b300k-expansion-battery)
- B500K + Foldable Trolley 2: $2,099 — [listing](https://www.bluettipower.com/products/b500k2-foldable-trolley)
- Apex 300 Home Integration Kit (single unit): $699, ships now — [listing](https://www.bluettipower.com/products/apex-300-home-integration-kit)
- Apex 300 + B300K + kit: $3,399 — [listing](https://www.bluettipower.com/products/apex-300-b300k-home-backup-kit-single-apex-300). Apex 300 + B500K + kit: $4,099 — [listing](https://www.bluettipower.com/products/b500k2-apex-300-home-integration-kit). Both sold out.
- Code DEALECTRIC took 5% off the Apex 200 configurations in the cart test of 2026-12-28 (brief's table). Station: $1,329.05. With B300K: $2,421.55. With B500K: $3,134.05.

### Inferences
- A flat 5% off both sides leaves every ranking below unchanged. The ratios use list prices.

### Gaps
- Hub A1's own price is not in the brief or our records.
- No Apex 200 panel kit is priced separately in our records. Whether a third-party 120 V transfer switch or inlet suits it belongs to the compatibility notes.

## Derived cost per Wh, hours and break-even points

### Takeaway
On stored energy alone the Apex 300 never becomes the cheaper system. It does when the buyer wants BLUETTI's own panel hookup, and it is the only choice for any 240 V load.

### Cited Findings
- ENERGY STAR lists 1,673 non-compact refrigerators of 18 to 28 cu ft, averaging 522 kWh a year (range 130 to 785) — [ENERGY STAR certified refrigerators dataset, my query](https://data.energystar.gov/resource/p5st-her9.json)
- A Goulds 1 hp, 230 V two-wire well-pump motor draws 1,770 W at service factor and 23.5 A with the rotor locked — [Goulds / Xylem BC2WIRE R12, December 2022](https://cdn.shopify.com/s/files/1/0837/7555/3811/files/2_Wire_motor_Data_sheet.pdf)
- BLUETTI's runtime formula for both stations: capacity × 95% × 90% ÷ (load + self-consumption) — [Apex 200 manual, p. 31](https://s4.bluettipower.com/bluetti_lgf/cms/2026/11/e3a67d1b-5699-4265-8bc7-6378153b7474.pdf); [Apex 300 manual, p. 29](https://s4.bluettipower.com/bluetti/purchasePageBiz/2025/12/Apex%20300%20User%20Manual%20US%20EN-FR-1766559036434-ebae.pdf)

### Inferences

**[B] Cost per Wh at each step.** Rated = price ÷ rated Wh. Usable = price ÷ (rated Wh × 0.855).

| Configuration | Apex 200: Wh, $/rated Wh, $/usable Wh | Apex 300: Wh, $/rated Wh, $/usable Wh |
|---|---|---|
| Station alone | 2,560: 1,399 ÷ 2,560 = $0.546; $0.64 | 2,764.8: 1,699 ÷ 2,764.8 = $0.615; $0.72 |
| + 1 B300K | 5,324.8: 2,549 ÷ 5,324.8 = $0.479; $0.56 | 5,529.6: 2,799 ÷ 5,529.6 = $0.506; $0.59 |
| + 2 B300K | 8,089.6: 3,699 ÷ 8,089.6 = $0.457; $0.53 | 8,294.4: 3,899 ÷ 8,294.4 = $0.470; $0.55 |
| + 1 B500K | 7,680: 3,299 ÷ 7,680 = **$0.430**; $0.50 | 7,884.8: 3,799 ÷ 7,884.8 = $0.482; $0.56 |
| + 2 B500K | not sold as a bundle | 13,004.8: 5,599 ÷ 13,004.8 = $0.431; $0.50 |

- **Cheapest step:** Apex 200 + 1 B500K costs $400 less than Apex 200 + 2 B300K and holds 409.6 Wh less. That is $0.430 against $0.457 per Wh.
- **Built from separate batteries, six B300K:** Apex 200, (1,399 + 6 × 1,199) ÷ 19,148.8 = $0.449. Apex 300, (1,699 + 6 × 1,199) ÷ 19,353.6 = $0.460.

**[B] Break-even 1: stored energy only. There is none.**
- Both stations take the same batteries, so the price gap stays $300 when bought in parts and the capacity gap stays 204.8 Wh.
- The Apex 300's extra energy costs 300 ÷ 204.8 = $1.46 per Wh. A B300K costs 1,199 ÷ 2,764.8 = $0.43 per Wh. The Apex 300 stays dearer per Wh through all six batteries.
- What the $300 buys is 240 V output, 640 W more continuous power (240 W more once a battery is attached) and the single-unit panel kit.

**[B] Break-even 2: wired to the panel with BLUETTI's own kit. The Apex 300 wins.**

| System, with BLUETTI's panel kit | Price | Wh | $/Wh | Output |
|---|---|---|---|---|
| Apex 300 + kit | 1,699 + 699 = $2,398 | 2,764.8 | $0.867 | 3,840 W, 120/240 V |
| Apex 300 + B300K + kit | $3,399 | 5,529.6 | $0.615 | 3,840 W, 120/240 V |
| Apex 300 + B500K + kit | $4,099 | 7,884.8 | $0.520 | 3,840 W, 120/240 V |
| Apex 300 + 3 B300K + kit | 1,699 + 3 × 1,199 + 699 = $5,995 | 11,059.2 | $0.542 | 3,840 W, 120/240 V |
| **Apex 300 + 2 B500K + kit** | 5,599 + 699 = **$6,298** | **13,004.8** | **$0.484** | 3,840 W, 120/240 V |
| **2 Apex 200 + 2 B300K + Hub A1 + kit** | **$6,299** | **10,649.6** | $0.591 | 6,000 W, 120 V only |

- The Apex 200 has no single-unit panel bundle in our records, so its entry price for a BLUETTI-supplied hookup is $6,299. The Apex 300's is $2,398.
- At that $6,299, the Apex 300 route holds 13,004.8 − 10,649.6 = 2,355.2 Wh more (+22%) and adds 240 V.
- The Apex 200 route still wins on 120 V output: 6,000 W against 3,840 W.

**[B] Break-even 3: average load. Below it the Apex 200 runs longer.**
- Bare units, BLUETTI's figures: 2,560 ÷ (L + 10) = 2,764.8 ÷ (L + 20) gives L = (51,200 − 27,648) ÷ 204.8 = **115 W**.
- Bare units, reviewers' idle figures (12.8 W and 19.5 W): L = (49,920 − 35,389) ÷ 204.8 = 71 W.
- With one B300K each: (5,324.8 × 20 − 5,529.6 × 10) ÷ 204.8 = 250 W.
- With one B500K each: (7,680 × 20 − 7,884.8 × 10) ÷ 204.8 = **365 W**.
- This assumes the batteries add no idle draw, which nobody has published.

**[B] Hours for a fridge plus essentials**
- Load: the fridge averages 522 kWh ÷ 8,760 h = 60 W. I add 40 W for a router, a few LED lights and phone charging (my assumption). Total 100 W, or 2,400 Wh a day.
- Hours = rated Wh × 0.855 ÷ (100 + self-consumption).

| Configuration | Apex 200 | Apex 300 |
|---|---|---|
| Fridge only, 60 W | 2,189 ÷ 70 = 31.3 h | 2,364 ÷ 80 = 29.5 h |
| Station alone, 100 W | 2,189 ÷ 110 = 19.9 h | 2,364 ÷ 120 = 19.7 h |
| + 1 B300K, 100 W | 4,553 ÷ 110 = 41.4 h | 4,728 ÷ 120 = 39.4 h |
| + 1 B500K, 100 W | 6,566 ÷ 110 = 59.7 h | 6,742 ÷ 120 = 56.2 h |
| + 2 B300K, 100 W | 6,917 ÷ 110 = 62.9 h | 7,092 ÷ 120 = 59.1 h |
| Station alone, 500 W | 2,189 ÷ 510 = 4.3 h | 2,364 ÷ 520 = 4.5 h |

- The fridge's average is energy per year, not starting power. BLUETTI warns that compressors can start at 2 to 4 times their rating (both manuals' FAQ).

**[B] Hours for a 240 V load (1 hp well pump, 1,770 W while running)**
- Apex 200: none at any capacity, because every AC port is 120 V.
- Apex 300 alone: 2,364 ÷ (1,770 + 20) = 1.3 h of pumping, about 79 minutes.
- Apex 300 + 1 B500K: 6,742 ÷ 1,790 = 3.8 h.
- **Starting is the tight part.** 23.5 A × 230 V = 5,405 VA locked-rotor, against 5,400 W for 10 s with a battery attached, a second-hand figure. Treat a 1 hp start as marginal and check the nameplate.
- A 4,500 W, 240 V water-heater element is over the Apex 300's 3,840 W limit.

**[B] Joining the two stations**
- Apex 200 + Apex 300 = 1,399 + 1,699 = $3,098 for 5,324.8 Wh. The Apex 200 + B300K gives the same 5,324.8 Wh for $2,549.
- The extra $549 buys a second inverter (7,440 W combined against 3,600 W) and 240 V output from the Apex 300.
- An Apex 200 owner who later needs 240 V could therefore add an Apex 300 instead of a battery. The Apex 200 manual does not say how 240 V output behaves while the two are joined.

**[B] Other ratios**
- Dollars per continuous watt: Apex 200, 1,399 ÷ 3,200 = $0.437. Apex 300, 1,699 ÷ 3,840 = $0.442. Effectively equal.
- Dollars per lifetime kWh (linear fade, 6,000 cycles): Apex 200, 1,399 ÷ (2.56 × 0.85 × 6,000) = $0.107. Apex 300, 1,699 ÷ (2.7648 × 0.90 × 6,000) = $0.114.

### Gaps
- **Usable Wh for the Apex 200** rests on BLUETTI's formula and The Solar Lab's 90%. No published full-discharge figure was found.
- **The Solar Lab's 90% and 85%** come with little method, so the 46 Wh usable gap is indicative only.
- **The Apex 300 timed surge** needs the current manual page before it goes on the page.

## What the cited rival pages do NOT state

### Takeaway
Backup Power Hub already covers price per Wh for the bare stations and the $1.46 marginal cost. Nothing I read covers the panel-wired crossover, the light-load crossover from both manuals' self-consumption, or joining the two stations.

### Cited Findings
- **Backup Power Hub comparison** (updated 2026-11-14, prices 2026-12-30).
  - States: $1,399 and $1,699, $0.55 and $0.61 per Wh, $1.46 per extra Wh, 85% usable estimates, the 70% and 80% cycle end points, and one-appliance runtimes.
  - Publishes no idle draw for either unit, and says the Apex 300 runs about 8% longer on the same load.
  - Source: [page](https://backuppowerhub.com/compare/bluetti-apex-200-vs-apex-300/)
- **BLUETTI's own comparison blog** (the page ChatGPT cites). I did not open it because it sits on the store's site. This comes from a domain-limited search result and our 2026-11-17 reading in `growth/focus/ab/bluetti-apex-200-vs-apex-300/angle-B.json`.
  - It gives no dollar figures.
  - Its runtime model subtracts 20 W for the Apex 300 and nothing for the Apex 200: 121.6 h against 59.1 h at a 20 W load.
  - Source: [blog](https://www.bluettipower.com/blogs/buying-guide/apex-200-vs-apex-300)

### Inferences
- **Correction to BLUETTI's light-load figure:** with the Apex 200 manual's own 10 W, a 20 W load runs 2,189 ÷ 30 = 73.0 h, not 121.6 h. The Apex 300 stays at 2,364 ÷ 40 = 59.1 h.

| Finding | Backup Power Hub | BLUETTI blog |
|---|---|---|
| Panel-wired crossover ($6,298 against $6,299) | Not stated | Not stated: no prices |
| Cost per Wh at each battery step | Not on this page | Not stated: no prices |
| Load at which the Apex 200 outlasts the Apex 300 | Not stated; says the reverse | Shown at 20 W only, without the Apex 200's own draw |
| Apex 300 used as the Apex 200's battery (7,440 W) | Not in the extract I read | Not seen; the measurements notes should confirm |
| 1,920 W per outlet pair in 240 V mode | **Stated** | Not seen |

- A web search for the 7,440 W pairing returned no page that states it. The manual is the only source I have.

### Gaps
- **Absence claims are only as good as the reading.** Both pages reached me through extraction or search, not a line-by-line read. Check the live pages before printing "no other page says this".
- **BLUETTI's Apex 200 and Apex 300 product pages,** also cited by ChatGPT, were not opened, under this wave's rule.

## Unsourced

### Takeaway
These were looked for and left out of every calculation.

### Cited Findings
- None.

### Inferences
- None.

### Gaps
- **Trusted Reviews, Apex 300:** HTTP 530. Quoted second-hand only.
- **Best Buy, B500K listing:** timed out.
- **manuals.plus copy of an Apex manual:** HTTP 403, not retried.
- **BLUETTI Apex-series flyer on bluetti.com:** HTTP 404.
- **BLUETTI community threads on 120 V against 240 V idle:** redirect to a new forum home page. Search extracts mention owner readings of roughly 18 to 25 W, not used.
- **DIY Solar Forum, Apex 200 spec page:** timed out.
- **Measured idle draw of a B300K or B500K attached to either station:** nothing found.
