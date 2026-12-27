# Blind audit a1, live pages read 2026-12-26 06:56 UTC

Stores were read 2026-12-26 between 06:57 and 07:33 UTC: Shopify product data by curl and then again in the agent's Chrome (US exit, USD), checkouts and carts in fresh isolated browser contexts, no personal data entered. /go/ links were checked with the bot user agent only and never followed. One claim that stands in several places is one row when the verdict is the same everywhere; a wrong sentence is one row per place. A model-name link to the maker's page was not counted as inconsistent when the row also has a Buy link to the store whose price it quotes.

## silent-hall-effect-keyboard

https://dealectric.com/silent-hall-effect-keyboard

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| TK75HE V2 $84.99, list $109.99 | header, row, use table, sources | ANSI/Black/Phoenix V3 $84.99, compare-at $109.99 (gamakay.com) | correct |
| TK75HE V2 $76.50 with GK10 | header, row, prose, use table | checkout total $76.50, −$8.49 | correct |
| TK75HE V2 in stock | short answer, prose, use table, sources | ANSI Phoenix V3 variants available | correct |
| NS75 $69.99, list $99.99, Phoenix option in stock | row, prose, use table, sources | $69.99 / $99.99, available | correct |
| NS75 $63 with GK10 | row, prose, use table | cart $63.00 | correct |
| TK75 TMR $99.99, list $159.99, in stock | row, prose, use table, sources | $99.99 / $159.99, available | correct |
| TK75 TMR $90 with GK10 | row, prose, use table | cart $90.00 | correct |
| Phoenix V3 same price as Mercury V3 ($0 difference) | row, prose, sources | both $84.99 | correct |
| Gaps to TK75HE V2: $15 less / $15 more; $13.50 with code | prose, use table | arithmetic holds at today's prices | correct |
| Phoenix V3 switches from $13.99; $0.31 a switch; $27.98 for two | short answer, prose, sources | $13.99, available; arithmetic holds | correct |
| Hall Effect v1 switches from $3.99, still sold | not recommended, sources | 10-pack Phoenix $3.99 available | correct |
| Wooting 80HE $249.99, ANSI / Zinc Alloy / White, batch NA-white-1 | row, prose, use table, sources | configurator: $249.99, batch NA-white-1 | correct |
| Wooting back-order, expected at warehouse 29 Dec 2026 | row, prose, use table, sources | "1 item in back-order · Latest expected at warehouse on 29 Dec 2026" | correct |
| Wooting $165.00 more than TK75HE V2 | prose | 249.99 − 84.99 = 165.00 | correct |
| NuPhy Air75 HE $129.95 on Amazon | row, sources | $129.95, in stock, sold by NuPhy | correct |
| NuPhy store $129.95; about 15% automatic holiday discount | sources | structured data $129.95 InStock; "Holiday Sale, SAVE $19, automatically applied" | correct |
| HE68 Lite $40.49 on Amazon | table row | $47.49 (sold by EPOMAKER, Black) | **wrong** |
| HE68 Lite $40.49 on Amazon, $44.50 less than the TK75HE V2 | prose | $47.49, so $37.50 less | **wrong** |
| HE68 Lite $40.49 on Amazon | sources | $47.49 | **wrong** |
| HE68 Lite $42.49 at Epomaker | prose, sources | $42.49, Black variant available | correct |
| HE68 Lite is the lowest price on this page | use table, not recommended | still lowest at $47.49 or $42.49 | correct |
| Links: 3 /go/ links (Gamakay) | header, rows, use table | 302 to the matching gamakay.com product; equals offers.json | correct |
| Links: Amazon B0DP42TFQL and B0F7R7QMZH | rows, prose | land on the same ASINs, NuPhy Air75 HE and HE68 Lite (Black) | correct |
| Links: Wooting, NuPhy, Epomaker maker pages | rows, prose | each lands on the named model | correct |

### Findings

1. **wrong**, table row (Epomaker HE68 Lite), Price
   - Quote: "$40.49 on Amazon (checked 2026-12-23)"
   - Store: $47.49, sold by EPOMAKER, ships from Amazon, title "EPOMAKER HE68 Lite Hall Effect Gaming Keyboard … (Black)"; https://www.amazon.com/dp/B0F7R7QMZH
   - Read: 07:12 UTC
   - Fix: $47.49 on Amazon (checked 2026-12-26); $42.49 at Epomaker, now the cheaper of the two

2. **wrong**, prose, "Price gaps to the TK75HE V2"
   - Quote: "$44.50 less than the TK75HE V2 at Gamakay before code GK10"
   - Store: $47.49, sold by EPOMAKER, ships from Amazon, title "EPOMAKER HE68 Lite Hall Effect Gaming Keyboard … (Black)"; https://www.amazon.com/dp/B0F7R7QMZH
   - Read: 07:12 UTC
   - Fix: The black Epomaker HE68 Lite costs $47.49 on Amazon (checked 2026-12-26), $37.50 less than the TK75HE V2 at Gamakay before code GK10 (84.99 − 47.49).

3. **wrong**, sources (Epomaker HE68 Lite)
   - Quote: "$40.49 on Amazon (checked 2026-12-24) and $42.49 at Epomaker (read 2026-12-24)"
   - Store: $47.49, sold by EPOMAKER, ships from Amazon, title "EPOMAKER HE68 Lite Hall Effect Gaming Keyboard … (Black)"; https://www.amazon.com/dp/B0F7R7QMZH
   - Read: 07:12 UTC
   - Fix: $47.49 on Amazon (checked 2026-12-26) and $42.49 at Epomaker (read 2026-12-26)

## balcony-solar-generator-railing-panels

https://dealectric.com/balcony-solar-generator-railing-panels

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Two-panel kit link opens checkout with both items at $1,242.60 | header | checkout: kit "Sold out" and removed; cable alone, $56.05 | **wrong** |
| Kit: "late January 2027" ship notice | short answer | product page "Out of Stock", no ship date | **wrong** |
| Two-panel kit ships "late January 2027" | table row 1 | Out of Stock, no ship date | **wrong** |
| Two-panel /go/ link, both items in cart | table row 1 | kit removed as sold out; $56.05 | **wrong** |
| AC180 ships late January | alternative line, header and row 1 | Out of Stock, no ship date | **wrong** |
| Premium 100 V2 + 200 W: $1,185.60 with DEALECTRIC, ships Jan 19 | alternative line, header and row 1 | checkout $1,185.60; "200W Solar Panel ships from January 19" | correct |
| One-panel kit: "late January 2027" | table row 2 | Out of Stock, no ship date | **wrong** |
| One-panel /go/ link, both items in cart at $910.10 | table row 2 | kit removed as sold out; $56.05 | **wrong** |
| AC180 ships late January; 200W panel from Jan 20 | alternative line, row 2 | Out of Stock, neither notice on the page | **wrong** |
| ALLPOWERS P1800 + SP037 $628.20 with DEALECTRIC10, ships Dec 31 | alternative line, row 2 | cart $628.20; "from Dec 31, 2026" | correct |
| Elite 100 V2 + 200W $849 / $806.55 with code | row 3, prose, sources | checkout $849.00 → $806.55 | correct |
| Elite 100 V2 kit ships Jan 25, 2027 (panel is last) | row 3, alternative line, prose, sources | station Jan 20, 200 W panel Jan 25 | correct |
| 20 A MC4-to-XT60 cable is in stock | table row 3 | "Out of Stock"; checkout "Sold out" | **wrong** |
| ALLPOWERS P1800 + SF200 $574.20 with DEALECTRIC10, ships Jan 11 | alternative line, row 3 | checkout $574.20; "from Jan 11, 2027" | correct |
| Two-panel kit store price $1,308 ($1,249 + $59) | row 1, prose | listed at $1,249 (sold out) and $59 | correct |
| One-panel kit store price $958 ($899 + $59) | row 2, prose | listed at $899 (sold out) and $59 | correct |
| Elite kit costs less than either AC180 kit | row 3, prose | $849 < $899 < $1,249 | correct |
| BLUETTI Special Sale on now, no end date | sale line | no such banner on the home or product pages read | could not verify |
| Both AC180 kits ship "late January 2027" | prose, refill time | Out of Stock, no ship date | **wrong** |
| Bundle and standalone AC180: "late January 2027" | prose, bundle saving | Out of Stock, no ship date | **wrong** |
| Bundle $1,249, −$62.45 with code = $1,186.55; AC180 $549 → $521.55; 2-pack $798 | prose, bundle saving | listed prices unchanged; arithmetic holds | correct |
| Separate total $1,319.55 with code; bundle saves $133 | prose, bundle saving | code also takes 5% off the 2-pack ($758.10): $1,279.65, saving $93.10 | **internally inconsistent** |
| Bundle saves $98 at store prices | prose, bundle saving | 1,347 − 1,249 = 98 | correct |
| Two-panel kit ships "late January 2027" | "Your balcony" table | Out of Stock | **wrong** |
| One-panel kit: "late January 2027" for the station | "Your balcony" table | Out of Stock | **wrong** |
| Two-panel paragraph: link opens checkout with both items; notice "late January 2027" | prose | kit sold out and removed | **wrong** |
| One-panel paragraph: link opens checkout with both items; panel Jan 20, station late January | prose | kit sold out and removed; no notices | **wrong** |
| SP200L $399, $379.05 with code | prose | checkout $399.00 → $379.05 | correct |
| SP200L ships Jan 25, 2027 | prose, sources | "expected to ship on Jan. 25 for orders placed on or after Dec. 14" | correct |
| 20 A cable $29 | prose, sources | $29.00 | correct |
| 20 A cable is in stock | prose | Out of Stock | **wrong** |
| SP200L 3-pack $1,197 | not recommended | $1,197 | correct |
| AC180 and kits: late January 2027; panel Jan 20 | sources | Out of Stock, no notices | **wrong** |
| Extension cable 5 m $59, 10 m $79 | sources | $59 (available), $79 (10 m sold out) | correct |
| 20 A cable is in stock | sources | Out of Stock | **wrong** |
| Links: 4 kit alternatives and Elite 100 V2 /go/ links | header, rows | 302 to the matching store product; equal offers.json | correct |

### Findings

1. **pick**, header Kit line and short answer
   - Quote: "Best for most: the BLUETTI AC180 with two 200 W panels in series"
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180. BLUETTI is the only seller the page links for this kit.
   - Read: 07:07 UTC
   - Fix: Lead with a kit that can be ordered, for example the BLUETTI Elite 100 V2 + 200W bundle ($806.55 with code DEALECTRIC, ships Jan 25, 2027), and say the AC180 kits are out of stock at BLUETTI (checked 2026-12-26).

2. **wrong**, header Kit line
   - Quote: "which opens BLUETTI's checkout with both in the cart and the discount applied (tested 2026-12-23)"
   - Store: BLUETTI checkout: "Out of stock … AC180+2*200W Solar … Sold out", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45791800885467:1,48836183392475:1?discount=DEALECTRIC
   - Read: 07:09 UTC
   - Fix: Out of stock at BLUETTI (checked 2026-12-26), with no buy link until the kit returns

3. **wrong**, short answer
   - Quote: "BLUETTI lists "late January 2027 (AC180 power station)" for the kit."
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26).

4. **wrong**, table row 1, Who it's for
   - Quote: "The kit ships in "late January 2027", per BLUETTI's AC180 power station notice"
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26)

5. **wrong**, table row 1, Buy
   - Quote: "opens BLUETTI's checkout with both in the cart and the discount applied; tested 2026-12-23"
   - Store: BLUETTI checkout: "Out of stock … AC180+2*200W Solar … Sold out", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45791800885467:1,48836183392475:1?discount=DEALECTRIC
   - Read: 07:09 UTC
   - Fix: Out of stock at BLUETTI (checked 2026-12-26). The same words stand in row 2.

6. **wrong**, alternative line, header and under row 1
   - Quote: "Checked Dec 23: the AC180 power station ships late January."
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: Checked Dec 26: the AC180 is out of stock at BLUETTI, with no ship date.

7. **wrong**, table row 2, Who it's for
   - Quote: "BLUETTI lists "late January 2027" for the AC180 station, the kit's last part"
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26)

8. **wrong**, table row 2, Buy
   - Quote: "$910.10 through this link"
   - Store: BLUETTI checkout: "Out of stock … AC180+200W Solar … Sold out", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45427542491355:1,48836183392475:1?discount=DEALECTRIC
   - Read: 07:08 UTC
   - Fix: Out of stock at BLUETTI (checked 2026-12-26)

9. **wrong**, alternative line under row 2
   - Quote: "Checked Dec 25: the AC180 station (its last part; the 200W panel ships from Jan 20) ships late January."
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180. Neither notice is on the page now; the standalone 200 W panel says Jan. 25.
   - Read: 07:07 UTC
   - Fix: Checked Dec 26: the AC180 is out of stock at BLUETTI, with no ship date.

10. **wrong**, table row 3, Who it's for
   - Quote: "The separately sold BLUETTI 20 A MC4-to-XT60 solar charging cable is in stock (checked 2026-12-23)."
   - Store: BLUETTI, Solar Charging Cable (20A MC4 to XT60), $29.00: "Out of Stock"; checkout marks it "Sold out"; https://www.bluettipower.com/products/apex300-solar-charging-cable
   - Read: 07:10 UTC
   - Fix: The separately sold BLUETTI 20 A MC4-to-XT60 solar charging cable is out of stock at BLUETTI (checked 2026-12-26).

11. **wrong**, prose, "June refill time"
   - Quote: "Both AC180 kits ship in "late January 2027", when BLUETTI says their power stations will ship."
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: Both AC180 kits are out of stock at BLUETTI, with no ship date (checked 2026-12-26).

12. **wrong**, prose, "Bundle saving"
   - Quote: "BLUETTI lists "late January 2027 (AC180 power station)" for the bundle and "late January 2027" for the standalone AC180 (checked 2026-12-23)."
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: BLUETTI lists the bundle and the standalone AC180 as out of stock (checked 2026-12-26).

13. **inconsistent**, prose, "Bundle saving"
   - Quote: "The bundle saves $98 at store prices or $133 when comparing the prices with the code."
   - Store: Code DEALECTRIC also takes 5% off the SP200L 2-pack: checkout $798.00 → $758.10. The page itself prints the single panel at $379.05 with the code. Separate total with code: 521.55 + 758.10 = $1,279.65.
   - Read: 07:31 UTC
   - Fix: The separate total is $1,347 at store prices or $1,279.65 with the code on both items. The bundle saves $98 at store prices or $93.10 with the code.

14. **wrong**, "Your balcony" table, row 1
   - Quote: "(ships in "late January 2027" per BLUETTI's AC180 power station notice)"
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: (out of stock at BLUETTI, checked 2026-12-26)

15. **wrong**, "Your balcony" table, row 2
   - Quote: "(BLUETTI lists "late January 2027" for the AC180 station, the kit's last part)"
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: (out of stock at BLUETTI, checked 2026-12-26)

16. **wrong**, prose, two-panel kit paragraph
   - Quote: "BLUETTI's shipping notice for the two-panel kit reads "late January 2027 (AC180 power station)" (checked 2026-12-23)."
   - Store: BLUETTI checkout: "Out of stock … AC180+2*200W Solar … Sold out", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45791800885467:1,48836183392475:1?discount=DEALECTRIC
   - Read: 07:09 UTC
   - Fix: BLUETTI lists the two-panel kit as out of stock (checked 2026-12-26). Also drop "The link opens BLUETTI's checkout with both items in the cart".

17. **wrong**, prose, one-panel kit paragraph
   - Quote: "BLUETTI says the 200 W panel ships from Jan 20, 2027, and lists "late January 2027" for the AC180 station, the kit's last part (checked 2026-12-23)."
   - Store: BLUETTI checkout: "Out of stock … AC180+200W Solar … Sold out", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45427542491355:1,48836183392475:1?discount=DEALECTRIC
   - Read: 07:08 UTC
   - Fix: BLUETTI lists the one-panel kit as out of stock (checked 2026-12-26). Also drop "The link opens BLUETTI's checkout with both items in the cart".

18. **wrong**, prose, Elite 100 V2 paragraph
   - Quote: "is sold separately for $29 (read 2026-11-13) and is in stock (checked 2026-12-23)"
   - Store: BLUETTI, Solar Charging Cable (20A MC4 to XT60), $29.00: "Out of Stock"; checkout marks it "Sold out"; https://www.bluettipower.com/products/apex300-solar-charging-cable
   - Read: 07:10 UTC
   - Fix: is sold separately for $29 and is out of stock at BLUETTI (checked 2026-12-26)

19. **wrong**, sources (BLUETTI US prices)
   - Quote: "The one-panel kit ships in "late January 2027" with the AC180 station, its last part. Its 200 W panel ships from Jan 20, 2027 (checked 2026-12-23)"
   - Store: BLUETTI's page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; https://www.bluettipower.com/products/ac180
   - Read: 07:07 UTC
   - Fix: BLUETTI lists the standalone AC180 and both kits as out of stock (checked 2026-12-26).

20. **wrong**, sources (20 A cable)
   - Quote: "It costs $29 (read 2026-11-13) and is in stock (checked 2026-12-23)"
   - Store: BLUETTI, Solar Charging Cable (20A MC4 to XT60), $29.00: "Out of Stock"; checkout marks it "Sold out"; https://www.bluettipower.com/products/apex300-solar-charging-cable
   - Read: 07:10 UTC
   - Fix: It costs $29 and is out of stock (checked 2026-12-26)

21. **cnv**, store sales line
   - Quote: "BLUETTI: Special Sale, no end date given (on now)"
   - Store: No "Special Sale" banner on bluettipower.com's home page or the product pages read; the network feed was not checked.
   - Read: 07:32 UTC
   - Fix: Drop the line unless the network still lists the sale.

### Notes (not counted)

- The alternative line gives the Premium 100 V2 as 1,800 W; BLUETTI's page says 2,000 W output. Specs are outside this audit, so it is not counted.
- The product data in offers.json still marks bluetti-ac180, bluetti-ac180-200w-solar-kit, bluetti-ac180-2x200w-solar-kit and the 20 A cable as in stock.
- /cart/add accepts the AC180 and early checkout text shows the discounted kit price. The "Sold out" notice appears only once the checkout has finished loading, so a cart-only test passes wrongly.

## renogy-400w-12v-complete-solar-panel-kit-with-3-6kwh-battery

https://dealectric.com/renogy-400w-12v-complete-solar-panel-kit-with-3-6kwh-battery

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $1,899.99 at Renogy | title, header, price line | $1,899.99 for the AGM option, variant 43178651091059 | correct |
| In stock | header | available, add to cart active | correct |
| Buy link lands on the kit | header | 302 to renogy.com, same product; equals offers.json | correct |
| Winter Power Sale, no end date given | sale line | product page: "Winter Power Sale … Ends In: 12 D 00 H 40 M" | **wrong** |
| Winter Power Sale is on now, up to 10% off, already in the price | sale line | $2,089.99 → $1,899.99 (9.1% off) | correct |
| New Launch Offer, up to 14% off, on now | sale line | not shown on the home or kit page | could not verify |
| Kit appears in the linked off-grid table | compared side by side | row present, $1,899.99 | correct |
| Renogy discount codes page link | header | 200 | correct |

### Findings

1. **wrong**, store sales line
   - Quote: "Winter Power Sale, no end date given: Enjoy up to 10% OFF (on now)"
   - Store: Renogy's kit page: "Winter Power Sale: Enjoy up to $200 OFF … Ends In: 12 D 00 H 40 M", which runs out about Jan 7, 2027 08:00 UTC; https://www.renogy.com/products/renogy-400w-complete-kit-for-workshop-shed
   - Read: 07:19 UTC
   - Fix: Winter Power Sale, until about Jan 6, 2027 by the store's countdown (on now)

2. **cnv**, store sales line
   - Quote: "New Launch Offer, no end date given: Enjoy up to 14% OFF (on now)"
   - Store: Not shown on Renogy's home page or the kit page; the network feed was not checked.
   - Read: 07:32 UTC
   - Fix: Drop the line unless the network still lists the offer.

### Notes (not counted)

- $1,899.99 is the AGM battery option. The Pro lithium option is $2,299.99. The page discusses both and never says which one its price buys. Not counted, since the price and link are right for the AGM kit.
- The "Who it's for" and "Caveats" headings are empty.

## 2k-alternatives-to-a-4k-bird-feeder-camera

https://dealectric.com/2k-alternatives-to-a-4k-bird-feeder-camera

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Metal 2 2K $179.99; $162 with DEALECTRIC10, saves $17.99 | header, row | $179.99; checkout −$17.99 = $162.00 before tax | correct |
| Saves $20 versus the 4K | short answer, prose | 199.99 − 179.99 = 20.00 | correct |
| Metal A $109.99; $99 with code, saves $10.99 | row | $109.99; cart $99.00 | correct |
| Feeder 2K Solar Bundle (Standard Set) $99.99; $90 with code, saves $9.99 | row | Standard Set $99.99; cart $90.00 | correct |
| Nook Solar 2K Basic $89 | row | $89, 2K selected | correct |
| Individual Premium $69.99/year | rows, prose | $69.99/year | correct |
| $158.99 for Nook Solar plus a year of Premium | prose | 89 + 69.99 = 158.99 | correct |
| Feeder 2 Pro (Gift Set) $199.99; $180 with code, saves $19.99 | row | Gift Set $199.99; cart $180.00 | correct |
| Birdbuddy Home Basic $199.00 | row, sources | $199 | correct |
| Metal 2 4K (Gift Set) $199.99; $180 with code, saves $19.99 | row | Gift Set $199.99; cart $180.00 | correct |
| Christmas sale Dec 1–28, free gift packaging | sale line, prose | "December 01 - December 28"; free gift packaging banner | correct |
| Sold and shipped by Birdfy; all five orderable | rows | all available | correct |
| Links: 5 /go/ links (Birdfy) | header, rows | 302 to the matching birdfy.com product; equal offers.json | correct |
| Links: Birdbuddy Nook Solar and Home | rows | land on the named models with the 2K and Basic options | correct |
| Link: Birdfy Christmas sale page | sale line | loads the sale page | correct |

### Findings

None.

## 10-foot-charging-cord-level-2-or-14-30-dryer-outlet

https://dealectric.com/10-foot-charging-cord-level-2-or-14-30-dryer-outlet

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| EVDANCE Flux ETL / Wi-Fi $139.95 | header, row, use table | $139.95, available | correct |
| Flux $104.97 with DEALECTRIC25, saves $34.98 | header, row, use table | checkout $104.97, −$34.98 | correct |
| EVDANCE 14-30 24 A J1772 $239.95; $179.97 with code | use table | $239.95; cart $179.97 | correct |
| EVDANCE deal ends December 28, 2026 | sale line, use table | "CHRISTMAS DEAL Ends Dec 28" | correct |
| Sale "Your price $123.16"; sale price already counts in the page's prices | sale line | $123.16 needs code EDSF12; page price is $139.95 | **internally inconsistent** |
| DEWALT DXPAEV016 $299.00 at Home Depot | table row | Home Depot returned an error page twice | could not verify |
| DEWALT price is Home Depot's, the row's only link goes to DEWALT's site | table row, header pick | DEWALT page shows no price, seller or order button | **internally inconsistent** |
| DEWALT page is the named model | header, row | DXPAEV016, 16 A, J1772, 6-20 plug with 5-15 adapter | correct |
| ELEGRP 25 ft $116.99 | row | $116.99, 25FT available | correct |
| ELEGRP is the lower-priced option beside DEWALT | use table | $116.99 against the $299 printed | correct |
| Tesla Mobile Connector $300 plus a separate 6-20 adapter | row, use table | $300; 6-20 adapter sold separately ($35–$45) | correct |
| Ampure 10-foot TurboCord sold out | not recommended, sources | "SOLD OUT", $199 | correct |
| Links: 2 /go/ links (EVDANCE) | header, row, use table | 302 to the matching variants; equal offers.json | correct |
| Links: ELEGRP, Tesla | rows | land on the named products | correct |

### Findings

1. **inconsistent**, store sales line
   - Quote: "Your price $123.16 (12% off) (on now)"
   - Store: EVDANCE: "Your price with code $123.16 … CODE EDSF12 … enter at checkout". The page's $139.95 does not include it, although the line goes on to say a sale price already counts. It names neither the product nor the code; https://www.evdances.com/products/evdance-flux-level-1-nema-5-15-plug-12a-nacs-portable-ev-charger?variant=51589500830018
   - Read: 07:19 UTC
   - Fix: EVDANCE: Christmas deal until Dec 28, 12% off with its own code EDSF12 (the Flux comes to $123.16). DEALECTRIC25 takes off more ($104.97). The page's prices are before either code.

2. **inconsistent**, table row (DEWALT) and header Pick
   - Quote: "$299.00 (Home Depot, 2026-12-21)"
   - Store: The row's only link goes to DEWALT's own page, which shows no price, seller or order button; https://dewaltevcharger.com/export-chargers/chargers/16-amp-portable-ev-charger
   - Read: 07:15 UTC
   - Fix: Link the row and the pick to the Home Depot product page for DXPAEV016, or say DEWALT's page does not sell it.

3. **cnv**, table row (DEWALT), Price
   - Quote: "$299.00 (Home Depot, 2026-12-21)"
   - Store: Home Depot returned "Error Page" for the page's source link and for a search on DXPAEV016. The source link is a DEWALT category address, not a product page.
   - Read: 07:16 UTC
   - Fix: Re-read the price on Home Depot's product page and cite that page.

### Notes (not counted)

- Home Depot could not be read, so the availability of the page's pick at a seller is unconfirmed.

## best-amplifier-for-passive-subwoofer

https://dealectric.com/best-amplifier-for-passive-subwoofer

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Crown XLS 1002 $500 on Amazon | header, row | Amazon served a "Continue shopping" checkpoint twice | could not verify |
| Link: Amazon B011TI97VE is the Crown XLS 1002 | header, row, prose | same checkpoint; landed title not seen | could not verify |
| Dayton SPA250DSP $277.98 on Amazon | row | $277.98, 6 left, sold by Foresight Distributors | correct |
| Behringer NX3000D $339 on Amazon | row, sources | $339.00, sold by Sweetwater Sound | correct |
| Behringer NX3000D $339.00 at Guitar Center | sources | $339.00, add to cart | correct |
| Fosi M01-BT $89.99 | row, use table, sources | $89.99, available | correct |
| Fosi M03 sold out, no longer listed, URL returns 404 | row, use table, prose, sources | 404; a store search for M03 does not return it | correct |
| Fosi M03 row "Buy" link | table row, prose | the product address is a 404 and a browser ends on the Fosi home page | **wrong** |
| Holiday returns through Jan 31, 2027 | sources | Amazon listings: "refund/replacement until Jan 31, 2027" | correct |
| Link: Fosi M01-BT /go/ | row, use table | 302 to the M01-BT; equals offers.json | correct |
| Links: Dayton and Behringer on Amazon, Behringer at Guitar Center | rows, prose | land on the named models | correct |
| M01-BT is the other desktop amp in the table | use table | true on the page | correct |

### Findings

1. **cnv**, header Pick and table row (Crown XLS 1002)
   - Quote: "$500 on Amazon (checked 2026-12-23)"
   - Store: Amazon answered https://www.amazon.com/dp/B011TI97VE twice with a "To continue, please click the Continue shopping button" checkpoint, which was not clicked. Price, stock and landed title were not seen.
   - Read: 07:26 UTC
   - Fix: No change proposed; re-read the listing.

2. **cnv**, header Pick, table row and prose (Crown XLS 1002 link)
   - Quote: "Crown XLS1002 2-Channel Class D DriveCore Power Amplifier (buy on Amazon:"
   - Store: Same Amazon checkpoint; the landed product could not be compared.
   - Read: 07:26 UTC
   - Fix: No change proposed; re-read the listing.

3. **wrong**, table row (Fosi Audio M03), Buy link, and the link in the M03 paragraph
   - Quote: "$75.99 (sold out; last listed price) on fosiaudio.com, 2026-12-06"
   - Store: The store address behind /go/fosi-audio-m03-subwoofer-amplifier returns 404, and a browser ends on the home page https://fosiaudio.com/. The row still offers "Buy".
   - Read: 07:30 UTC
   - Fix: Keep "sold out" and remove the Buy link, or point it to the Fosi M01-BT ($89.99, in stock).

### Notes (not counted)

- The page's pick is the Crown, which could not be read. No pick problem is recorded, but its availability is unconfirmed.

## bluetti-apex-200-b500k

https://dealectric.com/bluetti-apex-200-b500k

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Bundle $3,299 | title area, price lines | $3,299.00 | correct |
| $3,134.05 with DEALECTRIC, saves $164.95 | title, header, code block | checkout $3,134.05, −$164.95 | correct |
| Pre-order, dispatch "early March 2027 (Apex 200)" | summary, header, stock block | "Ships starting early March" for orders from Dec. 14 | correct |
| Notice was mid-February on 12-13, early March by 12-16 | stock block | past state; cannot be read today | could not verify |
| Buy link opens checkout with the bundle and code | header | bundle in cart, code applied | correct |
| BLUETTI Special Sale on now, no end date | sale line | no such banner on the home or product pages read | could not verify |
| Bought separately $2,698, $601 less than the bundle | caveats | $1,399 + $2,099 = $3,498, $199 more than the bundle | **wrong** |
| Code last accepted 2026-12-08, bundle then $3,199 | caveats | contradicts "last passed 2026-12-24 … at $3,299" on the same page | **internally inconsistent** |
| Bundle appears in the linked cost-per-kWh table | compared side by side | row present; page title says "From $282/kWh" | correct |
| BLUETTI discount codes page link | header | 200 | correct |

### Findings

1. **wrong**, caveats
   - Quote: "came to $2,698, $601 less than this bundle's $3,299 store price (read 2026-12-16)"
   - Store: BLUETTI now lists the Apex 200 at $1,399 and the B500K for Apex at $2,099, together $3,498; https://www.bluettipower.com/products/apex-200-b500k and https://www.bluettipower.com/products/b500k-expansion-battery
   - Read: 07:26 UTC
   - Fix: Bought separately at BLUETTI's US store on 2026-12-26, the Apex 200 ($1,399) and the B500K ($2,099) come to $3,498, $199 more than this bundle's $3,299.

2. **inconsistent**, caveats
   - Quote: "the code was last accepted in BLUETTI's cart 2026-12-08, when the bundle was $3,199"
   - Store: The same page says "last passed 2026-12-24: the store accepted the code and took $164.95 off this product at $3,299". Today's checkout confirms that: $3,134.05.
   - Read: 07:11 UTC
   - Fix: Drop the clause.

3. **cnv**, stock and shipping
   - Quote: "by 2026-12-16 that had moved to early March 2027"
   - Store: A past state of the store page; today it says "Ships starting early March" for orders placed on or after Dec. 14.
   - Read: 06:58 UTC
   - Fix: No change proposed.

4. **cnv**, store sales line
   - Quote: "BLUETTI: Special Sale, no end date given (on now)"
   - Store: No "Special Sale" banner on bluettipower.com's home page or the product pages read; the network feed was not checked.
   - Read: 07:32 UTC
   - Fix: Drop the line unless the network still lists the sale.

### Notes (not counted)

- The code terms say "excluding accessories", yet today's checkouts took 5% off BLUETTI's extension cable ($59.00 → $56.05). Not counted.

```json
{
 "pages": [
  {
   "page": "silent-hall-effect-keyboard",
   "checked": 24,
   "correct": 21,
   "wrong": 3,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "checked": 36,
   "correct": 16,
   "wrong": 18,
   "inconsistent": 1,
   "cnv": 1,
   "pick": 1
  },
  {
   "page": "renogy-400w-12v-complete-solar-panel-kit-with-3-6kwh-battery",
   "checked": 8,
   "correct": 6,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "2k-alternatives-to-a-4k-bird-feeder-camera",
   "checked": 15,
   "correct": 15,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "10-foot-charging-cord-level-2-or-14-30-dryer-outlet",
   "checked": 14,
   "correct": 11,
   "wrong": 0,
   "inconsistent": 2,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "best-amplifier-for-passive-subwoofer",
   "checked": 12,
   "correct": 9,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 2,
   "pick": 0
  },
  {
   "page": "bluetti-apex-200-b500k",
   "checked": 10,
   "correct": 6,
   "wrong": 1,
   "inconsistent": 1,
   "cnv": 2,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "wrong",
   "where": "table row (Epomaker HE68 Lite), Price",
   "quote": "$40.49 on Amazon (checked 2026-12-23)",
   "store": "$47.49, sold by EPOMAKER, ships from Amazon, title \"EPOMAKER HE68 Lite Hall Effect Gaming Keyboard … (Black)\"; https://www.amazon.com/dp/B0F7R7QMZH",
   "read_utc": "07:12",
   "fix": "$47.49 on Amazon (checked 2026-12-26); $42.49 at Epomaker, now the cheaper of the two"
  },
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "wrong",
   "where": "prose, \"Price gaps to the TK75HE V2\"",
   "quote": "$44.50 less than the TK75HE V2 at Gamakay before code GK10",
   "store": "$47.49, sold by EPOMAKER, ships from Amazon, title \"EPOMAKER HE68 Lite Hall Effect Gaming Keyboard … (Black)\"; https://www.amazon.com/dp/B0F7R7QMZH",
   "read_utc": "07:12",
   "fix": "The black Epomaker HE68 Lite costs $47.49 on Amazon (checked 2026-12-26), $37.50 less than the TK75HE V2 at Gamakay before code GK10 (84.99 − 47.49)."
  },
  {
   "page": "silent-hall-effect-keyboard",
   "verdict": "wrong",
   "where": "sources (Epomaker HE68 Lite)",
   "quote": "$40.49 on Amazon (checked 2026-12-24) and $42.49 at Epomaker (read 2026-12-24)",
   "store": "$47.49, sold by EPOMAKER, ships from Amazon, title \"EPOMAKER HE68 Lite Hall Effect Gaming Keyboard … (Black)\"; https://www.amazon.com/dp/B0F7R7QMZH",
   "read_utc": "07:12",
   "fix": "$47.49 on Amazon (checked 2026-12-26) and $42.49 at Epomaker (read 2026-12-26)"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "pick",
   "where": "header Kit line and short answer",
   "quote": "Best for most: the BLUETTI AC180 with two 200 W panels in series",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180. BLUETTI is the only seller the page links for this kit.",
   "read_utc": "07:07",
   "fix": "Lead with a kit that can be ordered, for example the BLUETTI Elite 100 V2 + 200W bundle ($806.55 with code DEALECTRIC, ships Jan 25, 2027), and say the AC180 kits are out of stock at BLUETTI (checked 2026-12-26)."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "header Kit line",
   "quote": "which opens BLUETTI's checkout with both in the cart and the discount applied (tested 2026-12-23)",
   "store": "BLUETTI checkout: \"Out of stock … AC180+2*200W Solar … Sold out\", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45791800885467:1,48836183392475:1?discount=DEALECTRIC",
   "read_utc": "07:09",
   "fix": "Out of stock at BLUETTI (checked 2026-12-26), with no buy link until the kit returns"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "BLUETTI lists \"late January 2027 (AC180 power station)\" for the kit.",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26)."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "table row 1, Who it's for",
   "quote": "The kit ships in \"late January 2027\", per BLUETTI's AC180 power station notice",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26)"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "table row 1, Buy",
   "quote": "opens BLUETTI's checkout with both in the cart and the discount applied; tested 2026-12-23",
   "store": "BLUETTI checkout: \"Out of stock … AC180+2*200W Solar … Sold out\", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45791800885467:1,48836183392475:1?discount=DEALECTRIC",
   "read_utc": "07:09",
   "fix": "Out of stock at BLUETTI (checked 2026-12-26). The same words stand in row 2."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "alternative line, header and under row 1",
   "quote": "Checked Dec 23: the AC180 power station ships late January.",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "Checked Dec 26: the AC180 is out of stock at BLUETTI, with no ship date."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "table row 2, Who it's for",
   "quote": "BLUETTI lists \"late January 2027\" for the AC180 station, the kit's last part",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26)"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "table row 2, Buy",
   "quote": "$910.10 through this link",
   "store": "BLUETTI checkout: \"Out of stock … AC180+200W Solar … Sold out\", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45427542491355:1,48836183392475:1?discount=DEALECTRIC",
   "read_utc": "07:08",
   "fix": "Out of stock at BLUETTI (checked 2026-12-26)"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "alternative line under row 2",
   "quote": "Checked Dec 25: the AC180 station (its last part; the 200W panel ships from Jan 20) ships late January.",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180. Neither notice is on the page now; the standalone 200 W panel says Jan. 25.",
   "read_utc": "07:07",
   "fix": "Checked Dec 26: the AC180 is out of stock at BLUETTI, with no ship date."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "table row 3, Who it's for",
   "quote": "The separately sold BLUETTI 20 A MC4-to-XT60 solar charging cable is in stock (checked 2026-12-23).",
   "store": "BLUETTI, Solar Charging Cable (20A MC4 to XT60), $29.00: \"Out of Stock\"; checkout marks it \"Sold out\"; https://www.bluettipower.com/products/apex300-solar-charging-cable",
   "read_utc": "07:10",
   "fix": "The separately sold BLUETTI 20 A MC4-to-XT60 solar charging cable is out of stock at BLUETTI (checked 2026-12-26)."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "prose, \"June refill time\"",
   "quote": "Both AC180 kits ship in \"late January 2027\", when BLUETTI says their power stations will ship.",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "Both AC180 kits are out of stock at BLUETTI, with no ship date (checked 2026-12-26)."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "prose, \"Bundle saving\"",
   "quote": "BLUETTI lists \"late January 2027 (AC180 power station)\" for the bundle and \"late January 2027\" for the standalone AC180 (checked 2026-12-23).",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "BLUETTI lists the bundle and the standalone AC180 as out of stock (checked 2026-12-26)."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "inconsistent",
   "where": "prose, \"Bundle saving\"",
   "quote": "The bundle saves $98 at store prices or $133 when comparing the prices with the code.",
   "store": "Code DEALECTRIC also takes 5% off the SP200L 2-pack: checkout $798.00 → $758.10. The page itself prints the single panel at $379.05 with the code. Separate total with code: 521.55 + 758.10 = $1,279.65.",
   "read_utc": "07:31",
   "fix": "The separate total is $1,347 at store prices or $1,279.65 with the code on both items. The bundle saves $98 at store prices or $93.10 with the code."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "\"Your balcony\" table, row 1",
   "quote": "(ships in \"late January 2027\" per BLUETTI's AC180 power station notice)",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "(out of stock at BLUETTI, checked 2026-12-26)"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "\"Your balcony\" table, row 2",
   "quote": "(BLUETTI lists \"late January 2027\" for the AC180 station, the kit's last part)",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "(out of stock at BLUETTI, checked 2026-12-26)"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "prose, two-panel kit paragraph",
   "quote": "BLUETTI's shipping notice for the two-panel kit reads \"late January 2027 (AC180 power station)\" (checked 2026-12-23).",
   "store": "BLUETTI checkout: \"Out of stock … AC180+2*200W Solar … Sold out\", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45791800885467:1,48836183392475:1?discount=DEALECTRIC",
   "read_utc": "07:09",
   "fix": "BLUETTI lists the two-panel kit as out of stock (checked 2026-12-26). Also drop \"The link opens BLUETTI's checkout with both items in the cart\"."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "prose, one-panel kit paragraph",
   "quote": "BLUETTI says the 200 W panel ships from Jan 20, 2027, and lists \"late January 2027\" for the AC180 station, the kit's last part (checked 2026-12-23).",
   "store": "BLUETTI checkout: \"Out of stock … AC180+200W Solar … Sold out\", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45427542491355:1,48836183392475:1?discount=DEALECTRIC",
   "read_utc": "07:08",
   "fix": "BLUETTI lists the one-panel kit as out of stock (checked 2026-12-26). Also drop \"The link opens BLUETTI's checkout with both items in the cart\"."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "prose, Elite 100 V2 paragraph",
   "quote": "is sold separately for $29 (read 2026-11-13) and is in stock (checked 2026-12-23)",
   "store": "BLUETTI, Solar Charging Cable (20A MC4 to XT60), $29.00: \"Out of Stock\"; checkout marks it \"Sold out\"; https://www.bluettipower.com/products/apex300-solar-charging-cable",
   "read_utc": "07:10",
   "fix": "is sold separately for $29 and is out of stock at BLUETTI (checked 2026-12-26)"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "sources (BLUETTI US prices)",
   "quote": "The one-panel kit ships in \"late January 2027\" with the AC180 station, its last part. Its 200 W panel ships from Jan 20, 2027 (checked 2026-12-23)",
   "store": "BLUETTI's page shows the AC180 and every AC180 kit \"Out of Stock\" with no ship date; https://www.bluettipower.com/products/ac180",
   "read_utc": "07:07",
   "fix": "BLUETTI lists the standalone AC180 and both kits as out of stock (checked 2026-12-26)."
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "wrong",
   "where": "sources (20 A cable)",
   "quote": "It costs $29 (read 2026-11-13) and is in stock (checked 2026-12-23)",
   "store": "BLUETTI, Solar Charging Cable (20A MC4 to XT60), $29.00: \"Out of Stock\"; checkout marks it \"Sold out\"; https://www.bluettipower.com/products/apex300-solar-charging-cable",
   "read_utc": "07:10",
   "fix": "It costs $29 and is out of stock (checked 2026-12-26)"
  },
  {
   "page": "balcony-solar-generator-railing-panels",
   "verdict": "cnv",
   "where": "store sales line",
   "quote": "BLUETTI: Special Sale, no end date given (on now)",
   "store": "No \"Special Sale\" banner on bluettipower.com's home page or the product pages read; the network feed was not checked.",
   "read_utc": "07:32",
   "fix": "Drop the line unless the network still lists the sale."
  },
  {
   "page": "renogy-400w-12v-complete-solar-panel-kit-with-3-6kwh-battery",
   "verdict": "wrong",
   "where": "store sales line",
   "quote": "Winter Power Sale, no end date given: Enjoy up to 10% OFF (on now)",
   "store": "Renogy's kit page: \"Winter Power Sale: Enjoy up to $200 OFF … Ends In: 12 D 00 H 40 M\", which runs out about Jan 7, 2027 08:00 UTC; https://www.renogy.com/products/renogy-400w-complete-kit-for-workshop-shed",
   "read_utc": "07:19",
   "fix": "Winter Power Sale, until about Jan 6, 2027 by the store's countdown (on now)"
  },
  {
   "page": "renogy-400w-12v-complete-solar-panel-kit-with-3-6kwh-battery",
   "verdict": "cnv",
   "where": "store sales line",
   "quote": "New Launch Offer, no end date given: Enjoy up to 14% OFF (on now)",
   "store": "Not shown on Renogy's home page or the kit page; the network feed was not checked.",
   "read_utc": "07:32",
   "fix": "Drop the line unless the network still lists the offer."
  },
  {
   "page": "10-foot-charging-cord-level-2-or-14-30-dryer-outlet",
   "verdict": "inconsistent",
   "where": "store sales line",
   "quote": "Your price $123.16 (12% off) (on now)",
   "store": "EVDANCE: \"Your price with code $123.16 … CODE EDSF12 … enter at checkout\". The page's $139.95 does not include it, although the line goes on to say a sale price already counts. It names neither the product nor the code; https://www.evdances.com/products/evdance-flux-level-1-nema-5-15-plug-12a-nacs-portable-ev-charger?variant=51589500830018",
   "read_utc": "07:19",
   "fix": "EVDANCE: Christmas deal until Dec 28, 12% off with its own code EDSF12 (the Flux comes to $123.16). DEALECTRIC25 takes off more ($104.97). The page's prices are before either code."
  },
  {
   "page": "10-foot-charging-cord-level-2-or-14-30-dryer-outlet",
   "verdict": "inconsistent",
   "where": "table row (DEWALT) and header Pick",
   "quote": "$299.00 (Home Depot, 2026-12-21)",
   "store": "The row's only link goes to DEWALT's own page, which shows no price, seller or order button; https://dewaltevcharger.com/export-chargers/chargers/16-amp-portable-ev-charger",
   "read_utc": "07:15",
   "fix": "Link the row and the pick to the Home Depot product page for DXPAEV016, or say DEWALT's page does not sell it."
  },
  {
   "page": "10-foot-charging-cord-level-2-or-14-30-dryer-outlet",
   "verdict": "cnv",
   "where": "table row (DEWALT), Price",
   "quote": "$299.00 (Home Depot, 2026-12-21)",
   "store": "Home Depot returned \"Error Page\" for the page's source link and for a search on DXPAEV016. The source link is a DEWALT category address, not a product page.",
   "read_utc": "07:16",
   "fix": "Re-read the price on Home Depot's product page and cite that page."
  },
  {
   "page": "best-amplifier-for-passive-subwoofer",
   "verdict": "cnv",
   "where": "header Pick and table row (Crown XLS 1002)",
   "quote": "$500 on Amazon (checked 2026-12-23)",
   "store": "Amazon answered https://www.amazon.com/dp/B011TI97VE twice with a \"To continue, please click the Continue shopping button\" checkpoint, which was not clicked. Price, stock and landed title were not seen.",
   "read_utc": "07:26",
   "fix": "No change proposed; re-read the listing."
  },
  {
   "page": "best-amplifier-for-passive-subwoofer",
   "verdict": "cnv",
   "where": "header Pick, table row and prose (Crown XLS 1002 link)",
   "quote": "Crown XLS1002 2-Channel Class D DriveCore Power Amplifier (buy on Amazon:",
   "store": "Same Amazon checkpoint; the landed product could not be compared.",
   "read_utc": "07:26",
   "fix": "No change proposed; re-read the listing."
  },
  {
   "page": "best-amplifier-for-passive-subwoofer",
   "verdict": "wrong",
   "where": "table row (Fosi Audio M03), Buy link, and the link in the M03 paragraph",
   "quote": "$75.99 (sold out; last listed price) on fosiaudio.com, 2026-12-06",
   "store": "The store address behind /go/fosi-audio-m03-subwoofer-amplifier returns 404, and a browser ends on the home page https://fosiaudio.com/. The row still offers \"Buy\".",
   "read_utc": "07:30",
   "fix": "Keep \"sold out\" and remove the Buy link, or point it to the Fosi M01-BT ($89.99, in stock)."
  },
  {
   "page": "bluetti-apex-200-b500k",
   "verdict": "wrong",
   "where": "caveats",
   "quote": "came to $2,698, $601 less than this bundle's $3,299 store price (read 2026-12-16)",
   "store": "BLUETTI now lists the Apex 200 at $1,399 and the B500K for Apex at $2,099, together $3,498; https://www.bluettipower.com/products/apex-200-b500k and https://www.bluettipower.com/products/b500k-expansion-battery",
   "read_utc": "07:26",
   "fix": "Bought separately at BLUETTI's US store on 2026-12-26, the Apex 200 ($1,399) and the B500K ($2,099) come to $3,498, $199 more than this bundle's $3,299."
  },
  {
   "page": "bluetti-apex-200-b500k",
   "verdict": "inconsistent",
   "where": "caveats",
   "quote": "the code was last accepted in BLUETTI's cart 2026-12-08, when the bundle was $3,199",
   "store": "The same page says \"last passed 2026-12-24: the store accepted the code and took $164.95 off this product at $3,299\". Today's checkout confirms that: $3,134.05.",
   "read_utc": "07:11",
   "fix": "Drop the clause."
  },
  {
   "page": "bluetti-apex-200-b500k",
   "verdict": "cnv",
   "where": "stock and shipping",
   "quote": "by 2026-12-16 that had moved to early March 2027",
   "store": "A past state of the store page; today it says \"Ships starting early March\" for orders placed on or after Dec. 14.",
   "read_utc": "06:58",
   "fix": "No change proposed."
  },
  {
   "page": "bluetti-apex-200-b500k",
   "verdict": "cnv",
   "where": "store sales line",
   "quote": "BLUETTI: Special Sale, no end date given (on now)",
   "store": "No \"Special Sale\" banner on bluettipower.com's home page or the product pages read; the network feed was not checked.",
   "read_utc": "07:32",
   "fix": "Drop the line unless the network still lists the sale."
  }
 ]
}
```
