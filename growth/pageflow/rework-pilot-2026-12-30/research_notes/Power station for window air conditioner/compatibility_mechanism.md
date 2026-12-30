# Compatibility and mechanism: what decides whether a power station starts a window air conditioner (angles C and D)

All pages below were opened on 2026-12-31 unless a line says otherwise. US models only, except where marked. "LRA" = locked rotor amps, the current a compressor motor draws while its rotor is not yet turning. Station peak ratings marked "brief table" come from the project's own product table (read 2026-12-31) and were not re-read on the brands' stores, as instructed.

**Best finding (angle D).** One AC maker, Friedrich, prints LRA per model in its service manuals. Its 115 V fixed-speed window units draw about 5 to 6 times their running amps with the rotor locked: 24 A at 5,500 BTU, 32 A at 7,500–7,900 BTU, 50–57 A at 9,500 BTU, 57 A at 12,000 BTU. A 4,800 W peak is 40 A at 120 V. So a 2 kWh-class station's peak covers Friedrich's worst case up to about 8,000 BTU and does not cover it at 9,500 BTU and above. None of the eight cited rival pages I opened gives an LRA for any window unit. RuntimeMath says window-AC makers don't publish start-up figures, which these manuals contradict for Friedrich.

## Locked-rotor or start amps of fixed-speed window units by size, against inverter units

### Takeaway
Friedrich's published LRA runs from 24 A (5,500 BTU) to 63 A (14,000 BTU), far above the "3x running watts" rule the rival pages use. For inverter units I found no published start-current figure from Midea, LG or GE; the evidence is qualitative.

### Cited Findings

**Primary table, angle D: Friedrich 115 V window units, R-410A, 2010 service manuals.** BTU, rated amps and watts are from the specification table; "test amps" and LRA are from the performance-data table on the same or the paired page. The last two columns are my arithmetic.

| Model | Cooling BTU/h | Rated amps / watts | Test amps | LRA | LRA ÷ test amps | LRA × 115 V |
|---|---|---|---|---|---|---|
| XQ05M10A | 5,500 | 4.5 A / 491 W | 4.5 | 24.0 A | 5.3 | 2,760 VA |
| XQ06M10A | 6,000 | 4.9 A / 500 W | 4.9 | 25.0 A | 5.1 | 2,875 VA |
| XQ08M10A | 7,500 | 6.9 A / 701 W | 6.3 | 32.0 A | 5.1 | 3,680 VA |
| SS08M10 (Kühl) | 7,900 | 6.1 A / 677 W | 6.1 | 32.0 A | 5.2 | 3,680 VA |
| XQ10M10A | 9,500 | 9.0 A / 970 W | 9.8 | 57.0 A | 5.8 | 6,555 VA |
| SS10M10 (Kühl) | 9,500 | 7.7 A / 848 W | 8.0 | 50.0 A | 6.3 | 5,750 VA |
| SS12M10 (Kühl) | 12,000 | 10.0 A / 1,071 W | 10.0 | 57.0 A | 5.7 | 6,555 VA |
| SS14M10 (Kühl) | 14,000 | 12.0 A / 1,444 W | 12.0 | 63.0 A | 5.3 | 7,245 VA |

- Source for the XQ rows: X-Star service manual, document code X-Star-ServMan (4-10), 2010, performance data page — [Friedrich R-410A Service Manual (XQ models), p. 7](https://manualsonline.com/manuals/mfg/friedrich/r410a_7.html?p=7)
- Source for the SS rows: standard-chassis service manual, document code Kuhl-ServMan (5-10) — [Friedrich R-410A Service Manual (Kühl standard chassis), p. 8](https://manualsonline.com/manuals/mfg/friedrich/r410a_1.html?p=8)
- Heat-pump version YS10M10 (9,500 BTU, 115 V): 7.8 A cooling, 34.5 A LRA (3,968 VA) — [Friedrich R-410A Service Manual (Kühl standard chassis), p. 8](https://manualsonline.com/manuals/mfg/friedrich/r410a_1.html?p=8). Same BTU as SS10M10 but a much lower LRA, so BTU alone does not fix the start current.
- Friedrich through-the-wall units, 115 V (not window units): P09A 8,900 BTU, 8 A, LRA 40.5; P12A 11,500 BTU, 10.5 A, LRA 40.5; P09B 10,000 BTU, 10.8 A, LRA 50; P12B 12,000 BTU, 11.5 A, LRA 50 — [Friedrich P09A/P12A manual, p. 9](https://www.manualsdir.com/manuals/103630/friedrich-p012a.html?page=9)
- Older R-22 generation (Friedrich service manual, 2003, code 7-03), column headed "Locked Rotar Amp" [sic]: XQ05J10B 4.6 A running, 34 A; XQ06J10 5.1 A, 35 A; XQ08J10 4.5 A, 38 A; KQ05J10B-B 5.2 A, 29 A; KS10J10-B 9.1 A, 48.3 A; SS12J10AR-B 9.8 A, 44 A — [Friedrich Room Air Conditioners service manual, 2003](https://manualzilla.com/doc/6025752/service-manual). Method note: this page's text is scrambled and I read it only through a page reader; model-to-value matching is by row order. Treat as supporting, not headline.
- Where a shopper finds the number: "The L.R.A. can be found on the rating plate." From Friedrich's service manual for its R-32 Kühl, Kühl Q and Wallmaster units — [Friedrich R-32 service manual (PDF)](https://content.abt.com/documents/165092/friedrich-air-conditioner-KCM24B30A-service-manual.pdf)
- What the number means: Friedrich says that if the compressor does not start, the clamp-meter reading "will indicate the locked rotor amperage" — [Friedrich R-32 service manual (PDF)](https://content.abt.com/documents/165092/friedrich-air-conditioner-KCM24B30A-service-manual.pdf)
- Current fixed-speed Friedrich Kühl models list running figures only, no LRA: KCQ06A10A 6,000 BTU 4.8 A / 492 W; KCQ08A10A 8,000 BTU 6.5 A / 661 W; KCS10A10A 10,000 BTU 8.5 A / 826 W; KCS12A10A 12,000 BTU 9.5 A / 1,000 W — [Friedrich Kühl submittal 2023 (PDF)](https://www.friedrich.com/hubfs/2023%20Literature%20PDFs/Submittals/Room_Air_Conditioners_K%C3%BChl_Submittal_2023.pdf?hsLang=en)

**Inverter units, angle D**
- Friedrich's inverter Kühl running figures: KCVS08B10B 8,700 BTU 8.4 A / 680 W; KCVS12B10B 12,300 BTU 9.6 A / 1,030 W; KCVM14B10B 14,200 BTU 10.8 A / 1,210 W. The brochure describes a compressor that "ramps up"; it prints no LRA or start current — [Friedrich Kühl 2027 brochure (PDF)](https://www.friedrich.com/hubfs/2027%20Literature/2027%20Brochures/Kuhl_2027_Brochure_MFR-2234.pdf?hsLang=en)
- Mike Sokol (RVelectricity), 2022-11-22, on inverter-compressor mini-splits: a mini-split "doesn't have any inrush current," and "The inverter does pretty much what the SoftStart technology does, so no SS is required." He was speaking of mini-splits, not window units — [RVelectricity comments](https://rvelectricity.substack.com/p/introducing-softstart-home-for-residential/comments)

**Real starts that show LRA is a ceiling, not a verdict, angle D**
- Forum user Socal Tom, 2021-07-11: a newer 5,000 BTU Frigidaire starts reliably on a 1 kW generator, while a 1970s/80s 5,000 BTU unit would not start on a 2.5 kW generator — [TNTTT forum](https://www.tnttt.com/viewtopic.php?p=1279818). One owner's report, no meter reading.
- CleanTechnica, 2025-07-07: a BLUETTI Elite 200 V2 ran a portable air conditioner whose compressor drew 7.2 A at 119.7 V; the article gives 953 W. 45 minutes took the battery to 61%. No start-current reading — [CleanTechnica](https://cleantechnica.com/2025/07/07/bluetti-elite-200-v2-test-review/). (7.2 × 119.7 = 862 VA, so its amps and watts do not agree.)
- Bob Vila, page dated 2026-09-02: the Elite 200 V2 "powered a portable air conditioner for about 6 hours." The Anker SOLIX F3800 ran a window air conditioner, and when the AC or refrigerator started its cooling cycle "the surge did not affect the other devices." No AC model or start watts named — [Bob Vila](https://www.bobvila.com/reviews/best-portable-power-stations/)

### Inferences
- Compare amps with amps: station peak watts ÷ 120 V. 3,000 W = 25 A; 3,600 W = 30 A; 4,000 W = 33.3 A; 4,800 W = 40 A. (Peak ratings: brief table.)

| Station (peak, brief table) | Peak amps at 120 V | 5,500 BTU, 24 A | 7,500–7,900 BTU, 32 A | 9,500 BTU, 50–57 A | 12,000 BTU, 57 A |
|---|---|---|---|---|---|
| Growatt INFINITY 2000 PRO (4,800 W) | 40 | covered | covered | not covered | not covered |
| ALLWEI PPS2400 (4,800 W for 0.2 s) | 40 | covered | covered, for 0.2 s | not covered | not covered |
| Anker SOLIX C2000 Gen 2 (4,000 W; from our current page, duration not stated) | 33.3 | covered | barely | not covered | not covered |
| ALLPOWERS P1800, FOSSiBOT F1800, EcoFlow DELTA 3 (3,600 W) | 30 | covered | not covered | not covered | not covered |
| Anker SOLIX C1000 Gen 2, S2000, BLUETTI Elite 200 mini (3,000 W) | 25 | barely | not covered | not covered | not covered |

- "Not covered" means the peak rating is below the maker's worst-case figure. It does not prove the unit will fail to start: a motor stops drawing LRA as soon as it turns, and the Frigidaire report above shows small new units starting on much less. Say "not covered on paper", never "won't start".
- LRA × volts is volt-amperes, not watts. GeneratorChecker makes the same point. Comparing amps avoids the problem.
- LRA is stated at 115 V. At 120 V it would be about 4% higher (32 A becomes about 33.4 A), which uses up the C2000 Gen 2's margin.
- The rival pages' start figures for 8,000 BTU (2,010 W, 2,100 W, 1,600–2,200 W) are about half of Friedrich's 3,680 VA.
- For 10,000 BTU and up, an inverter window unit is the safer purchase than a bigger 2 kWh station. This rests on the inverter mechanism, not on a measured window-unit inrush figure.

### Gaps
- No LRA found for current Midea, LG, GE, Frigidaire, Hisense or Amana window units. The Friedrich figures are from 2010 models; its current submittals omit LRA. Page copy must say "Friedrich's 2010 manuals", not "window ACs draw".
- A search summary quoted a Lowe's Q&A answer giving "LRA - 19A" for a Midea 5,000 BTU unit. The page refused (403), so it is a lead only. Do not print it.
- No measured inrush for a Midea U, LG Dual Inverter or GE Profile ClearView on a power station.

## What station makers state about air conditioners

### Takeaway
Anker's and Growatt's own documents rule out their boost modes for compressor loads, and a reviewer reports the same of BLUETTI's; EcoFlow only says X-Boost suits heating devices better. EcoFlow also documents a separate trap: its AC-outlet timeout can switch off an air conditioner that cycles.

### Cited Findings

**Boost modes, angle C**
- **Anker SOLIX C2000 / C2000X Gen 2, SurgePad:** supports up to 3,000 W, designed for heating appliances, and "is not suitable for motor-driven devices such as refrigerators or air conditioners" — [Anker SOLIX support](https://service.ankersolix.com/article-description/What-is-the-SurgePad-function)
- **Anker SOLIX C1000 Gen 2, SurgePad:** 2,000 W base, up to 2,400 W with SurgePad; "not recommended for motor-driven devices like refrigerators or air conditioners" — [C1000 Gen 2 Troubleshooting & User Guide (PDF hosted by Amazon)](https://m.media-amazon.com/images/I/61cygJ8e2gL.pdf)
- **Growatt INFINITY 2000 series, Watt+:** "recommended for use with resistive loads, such as heating equipment. This function is not suitable for non-resistive loads (such as refrigerators), or loads with high voltage requirements or with voltage protection." It is off by default, cannot be used in pass-through, and the actual maximum output stays at 2,200 W — [Growatt INFINITY 2000 user manual (PDF, reseller copy)](https://stralendgroen.nl/wp-content/uploads/2025/01/Growatt-infinity-pro-2000-handleiding.pdf). Conflict: this manual rates 2,200 W with 4,400 W peak and Watt+ to 3,100 W, while the US product table gives 2,400 W, 4,800 W and 3,400 W. Use the restriction, not the wattages.
- **EcoFlow DELTA 3 Max, X-Boost (3,400 W on the US version, 2,400 W rated):** "more suitable for heating devices, such as an electric blanket, a water heater, or a heat pump"; "does not support devices with voltage protection"; such devices may "stop working due to low voltage"; on by default; unavailable while charging from AC — [EcoFlow DELTA 3 Max manual](https://manuals.ecoflow.com/ca/product/delta-3-max?lang=en_US); exact wording read in [a PDF copy](https://vancore.fr/wp-content/uploads/Manuel-utilisation-Batterie-Ecoflow-Delta-3-Max.pdf). EcoFlow does not name air conditioners as excluded, and it lists "a heat pump" as suited.
- **BLUETTI Elite 300, Power Lifting:** off by default, for pure resistive loads rated 2,400–4,800 W; output stays at 2,400 W. StorageReview's Dylan Bryan (2026-08-27) writes that it is "not a startup allowance for motors or compressors," and reports that BLUETTI's FAQ warns motor devices can draw two to four times rated power at startup and could overload the unit — [StorageReview](https://www.storagereview.com/review/bluetti-elite-300-review-3014wh-2400w-and-an-8ms-ups-switchover-in-a-58-pound-box). This is the reviewer quoting BLUETTI; I did not open BLUETTI's own page.

**Why a boost mode cannot help a compressor, angle D**
- X-Boost works by lowering the voltage the appliance receives, for example "from 120 volts down to about 90 volts" — [The Solar Lab](https://www.thesolarlab.com/how-tos/ecoflow-x-boost-explained)
- Friedrich prints a minimum voltage on its 115 V rating plates. The sample plate for EQ08N11-A reads "103 VOLT MIN." — [Friedrich Kühl Q inverter manual (PDF)](https://www.friedrich.com/hubfs/2025%20Literature%20PDFs/2025%20IOMs/93001022_00%20KUHL%20Q%20Inverter%20R-32%20IOM%20(Print).pdf?hsLang=en). The sample plate for YS10M10A reads "VOLTS MIN 108" — [Friedrich R-32 service manual (PDF)](https://content.abt.com/documents/165092/friedrich-air-conditioner-KCM24B30A-service-manual.pdf)

**Overload behaviour, angle C**
- Growatt: when total output exceeds the rating the product "will trigger overload protection, cut off the AC output, and prompt an overload alarm"; unplugging the load clears it. Its FAQ says that if a device's surge exceeds the station's instantaneous peak, choose a model with a higher rating — [Growatt INFINITY 2000 user manual (PDF, reseller copy)](https://stralendgroen.nl/wp-content/uploads/2025/01/Growatt-infinity-pro-2000-handleiding.pdf)
- BLUETTI Elite 200 V2: CleanTechnica pushed it to 3,300 W, past its 2,600 W rating; it shut itself off and worked again after a reset — [CleanTechnica](https://cleantechnica.com/2025/07/07/bluetti-elite-200-v2-test-review/)
- EcoFlow DELTA 3 Max: the overload warning blinks; the manual says to disconnect some devices. The manual page prints no surge rating — [EcoFlow DELTA 3 Max manual](https://manuals.ecoflow.com/ca/product/delta-3-max?lang=en_US)

**Surge duration, angle C**
- ALLWEI PPS2400 is the only candidate with a stated duration: 4,800 W for 0.2 seconds (brief table, not re-read).
- GeneratorChecker puts a compressor start at 100 to 500 milliseconds and says many inverters hold peak for under 200 milliseconds — [GeneratorChecker](https://generatorchecker.com/guides/surge-watts-explained/). It cites no test.

**AC-outlet timeout, angle C (a setting that can end cooling overnight)**
- EcoFlow DELTA 3 Max: the AC output "will automatically turn off if the port is idle for a certain period. When the power station is connected to an intermittent load like a refrigerator or air conditioner, this feature may be triggered." The fix EcoFlow gives is to set the AC timeout to "never" in the app — [EcoFlow DELTA 3 Max manual](https://manuals.ecoflow.com/ca/product/delta-3-max?lang=en_US), exact wording in [a PDF copy](https://vancore.fr/wp-content/uploads/Manuel-utilisation-Batterie-Ecoflow-Delta-3-Max.pdf)

### Inferences
- Size a compressor against the rated output and the published peak, never the boost figure (3,400 W X-Boost, 3,000 W SurgePad, 3,900 W or 4,800 W Power Lifting, 3,400 W Watt+).
- If X-Boost pulls voltage toward 90 V, that is below both minimums printed on Friedrich's sample plates (103 V and 108 V). This joins two sources; neither says it about the other's product.
- The timeout is most likely to matter when the AC's fan also stops between cycles, as in the Midea U's ECO mode noted below.

### Gaps
- No peak duration found for Growatt, Anker SOLIX, EcoFlow or BLUETTI.
- BLUETTI Elite 200 V2: no official surge figure or Power Lifting text opened. Search summaries conflict (3,600 W, 4,800 W, 5,200 W). BLUETTI's old community links now redirect to a new forum home page. Print no surge figure for it.
- Best Buy is reported in a search summary to list 4,800 W surge for the DELTA 3 Max; I did not open that page.
- No named reviewer found starting a named window AC on the Elite 200 V2, DELTA 3 Max, C2000 Gen 2 or INFINITY 2000 PRO with a surge reading.

## The unit's plug, sine wave and restart delay

### Takeaway
The plug device is a cord-damage detector, not a surge limiter, and I found no maker saying it trips on a power station. A brief power cut matters more: units wait about 3 minutes before the compressor restarts.

### Cited Findings
**Plug (LCDI), angle C**
- Friedrich ships all its room air conditioners with a Leakage Current Detection Interrupter (LCDI) cord — [Friedrich R-32 service manual (PDF)](https://content.abt.com/documents/165092/friedrich-air-conditioner-KCM24B30A-service-manual.pdf)
- Midea U (MAW06V1UWT to MAW12V1UWT): the cord "contains a current device that senses damage to the power cord," with TEST and RESET buttons on the plug — [Midea U owner's manual (PDF hosted by Amazon)](https://m.media-amazon.com/images/I/D1S4cpijyGL.pdf)
- GE: some newer cords include a current interrupter with Test and Reset buttons — [GE Appliances support](https://products.geappliances.com/appliance/gea-support-search-content?contentId=18420)
- US electrical code section 440.65 requires one of three factory-installed protective devices on room air conditioner cords (Mark Lamendola, 2023-04-03) — [EC&M](https://www.ecmweb.com/maintenance-repair-operations/article/21263207/nec-air-conditioning-and-refrigerating-equipment-part-7)

**What AC makers exclude, angle C**
- GE: no extension cord, surge protector or multi-outlet adapter — [GE Appliances support](https://products.geappliances.com/appliance/gea-support-search-content?contentId=18420)
- LG LW6015ER: no extension cord, no surge protectors or multi-outlet adapters; 15 A time-delay fuse or breaker — [LG manual, p. 9](https://www.manualslib.com/manual/1798286/Lg-Lw6015er.html?page=9)
- Midea U: no extension cord or adapter plug; use a properly grounded wall receptacle — [Midea U owner's manual (PDF hosted by Amazon)](https://m.media-amazon.com/images/I/D1S4cpijyGL.pdf)

**Restart after a brief cut, angle D**
- Midea U: "The Cool circuit has an automatic 3 minutes time delayed start if the unit is turned off and on quickly." After a power cut it restarts by itself with the previous settings — [Midea U owner's manual (PDF hosted by Amazon)](https://m.media-amazon.com/images/I/D1S4cpijyGL.pdf)
- Midea U in ECO mode: after the compressor shuts off the fan runs 3 minutes, then cycles on for 2 minutes at 10-minute intervals until the room warms — [Midea U owner's manual (PDF hosted by Amazon)](https://m.media-amazon.com/images/I/D1S4cpijyGL.pdf)
- Friedrich CP06/CP08 (older 6,000 and 8,000 BTU units): "When power is restored, wait 3 minutes to restart the air conditioner to prevent tripping of the compressor overload" — [Friedrich CP06/CP08 manual (PDF)](https://www.appliancefactoryparts.com/content/pdfs/130936-8.pdf)
- Friedrich: once the compressor's overload opens, it "may take anywhere from a few minutes to several hours" to reset — [Friedrich R-32 service manual (PDF)](https://content.abt.com/documents/165092/friedrich-air-conditioner-KCM24B30A-service-manual.pdf)

### Inferences
- The start repeats. A fixed-speed unit asks for its start current every time the thermostat calls, so a station has to pass it all night, not once.
- After a trip, leave the AC off for 3 minutes before resetting the station's AC output. Restarting sooner can trip the compressor's own overload.
- Sine wave is not a differentiator among these candidates if each is pure sine, but I did not verify that for every model.

### Gaps
- No AC or station maker statement found on LCDI plugs tripping on a power station or floating neutral. Do not claim they do or do not.
- No AC maker statement found for or against modified sine wave, or for or against power stations.
- LG Dual Inverter and GE Profile ClearView manuals: not read (LG's file was a spec PDF I could not extract; the GE manual host blocked automated reading).

## Soft-start options for window units

### Takeaway
Wired soft starters exist and one retailer's staff say they suit 8,000 BTU units, but no soft-starter maker page I opened lists window units. The plug-in kind is disputed by a competing maker.

### Cited Findings (angle C)
- Micro-Air EasyStart: "Up to 75% In-Rush Current Reduction." The page covers RV and residential systems and does not mention window units — [Micro-Air](https://www.microair.net/pages/easystart-soft-starters)
- Micro-Air, 2025-08-28: "if a product claims to be a soft starter but doesn't involve wiring into your air conditioner, it's not a genuine soft starter" — [Micro-Air blog](https://www.microair.net/blogs/news/are-plug-and-play-or-no-wiring-rv-soft-starters-actually-a-soft-starter). Micro-Air sells the wired kind.
- ActiveStart plug-in soft start: etrailer's Jameson C. says it "will work great with an 8k BTU rated window AC unit" on a 2,200–3,000 W generator (2026-04-14) — [etrailer](https://www.etrailer.com/question-848550.html). Retailer's opinion, no test.
- SoftStartRV SSR54FR (wired): the same etrailer expert says it works with 8,000 BTU units and there is no minimum BTU (2025-04-20). The question was about an RV unit — [etrailer](https://www.etrailer.com/question-803900.html)
- Mike Sokol, 2022-11-22: the original SoftStartRV "should work on any 120-volt window air conditioner up to 15kBTU," adding "I've not actually tried this in the lab to be 100% sure" — [RVelectricity comments](https://rvelectricity.substack.com/p/introducing-softstart-home-for-residential/comments)

### Inferences
- An inverter window unit does not need a soft starter, by Sokol's reasoning for inverter mini-splits.
- For a small window unit, the wiring and any warranty effect make a soft starter a poor first choice against buying an inverter unit. This is judgement, not a sourced figure.

### Gaps
- No soft-starter maker statement found naming window units or giving a minimum LRA. Micro-Air's Breeze product page returned a rate limit (429) and I did not retry it.
- No measured before-and-after start current for a window unit.

## What the cited rival pages do NOT state

### Takeaway
Of the eight cited rival pages I opened, none gives an LRA for a window unit, mentions the LCDI plug, or mentions EcoFlow's AC-outlet timeout. GeneratorChecker is the strongest and already covers the BLUETTI and Anker boost-mode limits.

### Cited Findings

| Page (its own date) | Start figure it uses | LRA for a window AC | Boost-mode limit | Inverter AC | Soft start | 3-minute delay | LCDI |
|---|---|---|---|---|---|---|---|
| [BuyerSheet](https://buyersheet.com/power-stations/best/window-ac/) (2026-12-30), cited by ChatGPT | 2,100 W, 8,000 BTU | no | no | one line, no figures | no | no | no |
| [GeneratorChecker](https://generatorchecker.com/guides/window-ac-on-power-station/) (Feb 2026, data 2026-09-25), cited by ChatGPT | 3x running; 2,010 W for an 8,000 BTU Frigidaire | no (a menu link to an LRA converter only) | yes: Power Lifting and SurgePad | yes: 1.1–1.5x, Midea MAW08V1QWT 710 W | yes: cuts about 55% | no | no |
| [RuntimeMath](https://runtimemath.com/can-a-power-station-run-a-window-air-conditioner) (2026-12-08) | 4x running; quotes Polaris, 1,200 W plus 3,600 W for 10,000 BTU | no; says makers don't publish start-up figures | no | mini-split tests only | no | no | no |
| [Lights On Lab](https://www.lightsonlab.com/blog/can-a-power-station-run-a-window-air-conditioner/) (2026-11-01) | 1,600–2,200 W, 8,000 BTU | no | no | yes: 200–400 W settled | yes: 50–70% | no | no |
| [HomePowerFacts](https://homepowerfacts.com/can-it-run/window-ac/) (2026-10-18) | 1,050 W, 5,000 BTU | no | no | no | no | no | no |
| [StationHours](https://stationhours.com/best-power-station-for-window-ac/) (data 2026-10-17) | 1,300 W, 5,000 BTU | no | no | no | no | "a few minutes", no figure | no |
| [PowerOutlast](https://poweroutlast.com/best-portable-power-station-for-air-conditioner/) (2026-09-10) | none; warns against 2–3x rules | names the term, no figure | yes, generic, no brand | yes, no figures | yes, RV and central | yes, no time given | no |
| [HowLongWillItRun](https://howlongwillitrun.com/appliances/window-ac-5000/) (2026-08-29) | 1,200 W, 5,000 BTU | no | no | no | no | no | no |

- GeneratorChecker's separate [surge guide](https://generatorchecker.com/guides/surge-watts-explained/) explains LRA × volts, but its worked example is an unnamed sump pump, not an air conditioner.

### Inferences
- Facts the rebuilt page could own, in order: (1) Friedrich's LRA by size against each station's peak amps; (2) the EcoFlow AC-timeout setting; (3) boost voltage against the minimum volts on the rating plate; (4) the 3-minute wait with a maker's wording.
- Our current page's 5,000 and 8,000 BTU advice holds against finding (1). It should not imply a 4,800 W-peak station covers a 10,000 or 12,000 BTU fixed-speed unit.

### Gaps
- Not opened: WattCrate, StationHours' portable-AC and DELTA 2 Max pages, and HomePowerFacts' portable-AC page (portable or RV units, outside this assignment). "None of the rivals" means the eight above.
- These pages were read through a page-reading tool that answers questions about the text, so an absence is that tool's answer, not a manual line-by-line check.

## Unsourced

### Takeaway
What was looked for and could not be used.

### Gaps
- Refused with 403 and left alone: Lowe's Q&A (Midea 5,000 BTU LRA), manualmachine.com (Friedrich and Frigidaire manuals), manuals.plus (Elite 200 V2 and INFINITY 2000 PRO), forum.solar-electric.com (Fedders and Danby inrush tests), diysolarforum.com, garagejournal.com, usermanual.wiki, ecmag.com, and the Berkeley Lab page for its inverter-AC test report.
- manualzilla.com refused a script download (403) but had already served the page reader, which served a second question from it; that is why its figures are marked supporting only.
- Timed out: Frigidaire FFRA051WA1 spec sheet, Midea MAW12V1QWT manual, DIY Chatroom start-up thread, a Lowe's-hosted BLUETTI manual.
- Not opened on purpose: BLUETTI, EcoFlow, Anker SOLIX and Growatt US store pages, and manuals held on their store file hosts.
