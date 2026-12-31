# Audit a2, live pages read 2026-12-31 10:52 to 11:16 UTC

Read from a US connection with curl and background tabs in the agent's Chrome. Codes were tried at checkout in isolated carts; nothing was bought. A claim repeated with the same value in several places is one row; a wrong claim gets one row per place it must be fixed.

## https://dealectric.com/oscal-powermax-6000-3x-pm400-se-solar-kit

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Store price $2,499.98, list $3,699.98 | code box | $2,499.98 / $3,699.98, variant 68036591780060 (US Standard, 3PCS) | correct |
| Saving $249.99, $2,249.99 after code (arithmetic) | code box | 10% of $2,499.98 = $249.99; $2,249.99 | correct |
| Code takes $249.99 off this kit | code box | Kit is sold out, so the code cannot be tried on it. The code itself still works: RKNZF5TVK1F2 took $24.99 off a $249.98 PM200 SE panel at store.oscal.hk checkout. | could not verify |
| Sold out on OSCAL US store | title / summary / stock line | all 8 variants unavailable, "Sold Out" button | correct |
| No longer a pre-sale | summary under the title | The kit page shows "Pre-sale Notice / Estimated shipping date for the power station: December 14th / Bundle shipping: ... we will ship the solar panels first; the power station will be shipped later", and is sold out (store.oscal.hk, read twice, 10:55 and 11:15). | wrong |
| Kit shown as shipping now, not pre-sale | Stock and shipping line | Same kit page: "Pre-sale Notice", station estimated December 14th (now past), panels ship first and separately. Nothing on it says the kit ships now. | wrong |
| Buy link (one distinct link) | Buy | 302 to the exact product URL in offers.json; page opens the named product | correct |
| OSCAL Christmas Sale on now | Store sales line | store.oscal.hk home and menu now show "New Year Sale" (/pages/power-new-year-sale). The linked /pages/christmas-sale still answers 200, but rendered with no products or offer text and is no longer in the menu. | wrong |
| Parts prices and $269.95 kit saving | Caveats | PowerMax 6000 alone (US Standard) $1,799.99, sold out; PM400 SE (US Standard) $399.98, sold out (store.oscal.hk). The old sum is right for the old prices. | wrong |

Note: The page offers no in-stock alternative to a sold-out kit.

**Finding 1: could not verify** (code box, read 11:13 UTC)
- Page text: "Tested in OSCAL's cart; last passed 2026-11-29: the store accepted the code and took $249.99 off this product at $2,499.98."
- Store: Kit is sold out, so the code cannot be tried on it. The code itself still works: RKNZF5TVK1F2 took $24.99 off a $249.98 PM200 SE panel at store.oscal.hk checkout.
- Fix: No change needed to the dated line; could add that the code was last accepted on another OSCAL product on 2026-12-31.

**Finding 2: wrong** (summary under the title, read 11:15 UTC)
- Page text: "no longer a pre-sale but sold out on OSCAL's US store on 2026-12-01"
- Store: The kit page shows "Pre-sale Notice / Estimated shipping date for the power station: December 14th / Bundle shipping: ... we will ship the solar panels first; the power station will be shipped later", and is sold out (store.oscal.hk, read twice, 10:55 and 11:15).
- Fix: sold out on OSCAL's US store (read 2026-12-31); the kit page still carries a pre-sale notice with a December 14 ship date for the power station

**Finding 3: wrong** (Stock and shipping line, read 11:15 UTC)
- Page text: "on 2026-12-01 it showed the kit as shipping now rather than on pre-sale"
- Store: Same kit page: "Pre-sale Notice", station estimated December 14th (now past), panels ship first and separately. Nothing on it says the kit ships now.
- Fix: Sold out. OSCAL's kit page still shows a pre-sale notice: station estimated to ship December 14 (a date now past), panels shipped first in a separate parcel (read 2026-12-31).

**Finding 4: wrong** (Store sales line, read 11:16 UTC)
- Page text: "OSCAL: Christmas Sale, no end date given (on now)"
- Store: store.oscal.hk home and menu now show "New Year Sale" (/pages/power-new-year-sale). The linked /pages/christmas-sale still answers 200, but rendered with no products or offer text and is no longer in the menu.
- Fix: OSCAL: New Year Sale (on now), linking https://store.oscal.hk/pages/power-new-year-sale

**Finding 5: wrong** (Caveats, read 11:12 UTC)
- Page text: "OSCAL listed the PowerMax 6000 alone at $1,659.99 (sold out on 2026-11-18) and the PM400 SE at $369.98; at those prices the parts come to $2,769.93, so this kit saves $269.95."
- Store: PowerMax 6000 alone (US Standard) $1,799.99, sold out; PM400 SE (US Standard) $399.98, sold out (store.oscal.hk). The old sum is right for the old prices.
- Fix: OSCAL lists the PowerMax 6000 alone at $1,799.99 and the PM400 SE at $399.98, both sold out (read 2026-12-31); at those prices the parts come to $2,999.93, so this kit saves $499.95.

## https://dealectric.com/does-the-559-power-station-include-solar-kit-under-700

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| BLUETTI kit $849 | header, table, prose, sources | $849.00, bluettipower.com | correct |
| DEALECTRIC: $42.45 off, $806.55 | header, table, prose | checkout $806.55, savings $42.45 | correct |
| BLUETTI 200W panel ships Jan 25, sets the kit date | alternative line, short answer, table, prose, sources | "*200W panel ships from 1.25" (shows once the 200W option is open) | correct |
| BLUETTI station alone ships Jan 20 | table, sources | "expected to begin shipping on Jan. 20 for orders placed on or after Dec. 22" | correct |
| Home Outlet Direct $559 station alone, in stock | short answer, prose, sources | $559.00, available, panel not included | correct |
| Home Outlet Direct black 200W kit $879, sold out | prose, sources | $879.00, unavailable | correct |
| $320 above ($879 - $559) | prose | $320 | correct |
| Jackery US station ships now | short answer, prose, sources | $559.00, available to order | correct |
| Jackery US black 200W kit $879, sold out | short answer, prose, sources | $879.00, "Sold Out" | correct |
| EcoFlow kit $659, available | short answer, table, sources | $659.00, variant 54691871293513 available | correct |
| EcoFlow $629 at checkout by itself | table | checkout total $629.00; page says "Flash Sale Ends 12/31: $629" | correct |
| EcoFlow Holiday Sale Dec 26-31 on now | Store sales line | "Holiday Sale" in the menu, flash sale ends 12/31 | correct |
| P1800 + SP037 $698 | table, prose | $698.00 | correct |
| DEALECTRIC10 on SP037 kit: $69.80 off, $628.20 | table, prose | checkout -$69.80, $628.20 | correct |
| SP037 kit first-order 5% ($663.10) | table | "Welcome offer - 5% off your first order" -$34.90 = $663.10 | correct |
| SP037 kit is a pre-order for Dec 31 | table, U.S. order status | The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none. | wrong |
| SP037 kit price marked pre-order | table, Price | The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none. | wrong |
| SP037 kit is a pre-order | "If you want" table, More solar row | The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none. | wrong |
| SP037 kit is a pre-order | prose under the "If you want" table | The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none. | wrong |
| ALLPOWERS takes pre-orders for the SP037 kit | Sources | The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none. | wrong |
| P1800 + SF200 $638 | table, prose | $638.00, variant 48279218028697 | correct |
| DEALECTRIC10 on SF200 kit: $63.80 off, $574.20 | alternative line, table, prose | checkout -$63.80, $574.20 | correct |
| SF200 kit first-order 5% ($606.10) | table | -$31.90 = $606.10 | correct |
| SF200 kit pre-order, ships Jan 11 | alternative line, table, prose, sources | "PRE-ORDER ... SF200 - Estimated dispatch: from Jan 11, 2027" | correct |
| All four offers in the table; both ALLPOWERS kits meet the budget; BLUETTI exceeds it | prose | 4 rows; $698 and $638 list; $806.55 | correct |
| EcoFlow's separate solar lead sold out | "If you want" table, Panels you can leave in place row | EcoFlow Solar to XT60/XT60i Charging Cable: XT60i 11.48 ft/3.5 m is available at $24.99; only the 2.5 m XT60i and the XT60 lengths are sold out (us.ecoflow.com/products/solar-charging-cable). | wrong |
| 2.5 m XT60i lead sold out | sources | XT60i (8.2ft/2.5m) unavailable | correct |
| Buy link bluetti-elite-100-v2-200w | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link allpowers-p1800-sf200 | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link allpowers-p1800-sp037 | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link ecoflow-delta-3-classic-2x100w-rigid | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Maker and retailer links in Sources | sources | all 200 on the named product or policy page | correct |
| Header pick against the short answer | header Pick line | The question is a kit under $700. The BLUETTI kit is $806.55 after the code and ships Jan 25. The short answer names a different product, the EcoFlow DELTA 3 Classic + 2 x 100 W, which is orderable now at $659 ($629 at checkout). | pick problem |

Note: The alternative line under the BLUETTI row names the SF200 kit (Jan 11), while the EcoFlow row on the same page has the same 1,024 Wh, 1,800 W and 200 W of solar and can be ordered now.

**Finding 1: wrong** (table, U.S. order status, read 11:16 UTC)
- Page text: "Pre-order for Dec 31, 2026, the ship date for the SP037 400W solar panel (read 2026-12-28)."
- Store: The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.
- Fix: In stock; ALLPOWERS states local delivery in 3 to 5 days (read 2026-12-31).

**Finding 2: wrong** (table, Price, read 11:16 UTC)
- Page text: "$698 (pre-order, ships Dec 31, 2026)"
- Store: The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.
- Fix: $698

**Finding 3: wrong** ("If you want" table, More solar row, read 11:16 UTC)
- Page text: "ALLPOWERS P1800 + SP037 is on pre-order for Dec 31, 2026, the date ALLPOWERS gives for the SP037 400W solar panel (read 2026-12-28)."
- Store: The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.
- Fix: ALLPOWERS P1800 + SP037 is in stock, with local delivery in 3 to 5 days (read 2026-12-31).

**Finding 4: wrong** (prose under the "If you want" table, read 11:16 UTC)
- Page text: "It is on pre-order for Dec 31, 2026, the ship date for the SP037 400W solar panel."
- Store: The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.
- Fix: It is in stock (read 2026-12-31).

**Finding 5: wrong** (Sources, read 11:16 UTC)
- Page text: "ALLPOWERS takes pre-orders and lists Dec 31, 2026 for the SP037 400W solar panel, which sets the kit’s ship date (read 2026-12-28)."
- Store: The kit page has no pre-order label or dispatch date: $698.00, "Add to cart", "Local delivery, 3-5 days delivery" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.
- Fix: ALLPOWERS lists the kit in stock with no pre-order date (read 2026-12-31).

**Finding 6: wrong** ("If you want" table, Panels you can leave in place row, read 10:53 UTC)
- Page text: "EcoFlow’s separately sold lead was sold out."
- Store: EcoFlow Solar to XT60/XT60i Charging Cable: XT60i 11.48 ft/3.5 m is available at $24.99; only the 2.5 m XT60i and the XT60 lengths are sold out (us.ecoflow.com/products/solar-charging-cable).
- Fix: EcoFlow sells the lead separately: the 3.5 m XT60i version is in stock at $24.99 (read 2026-12-31).

**Finding 7: pick problem** (header Pick line, read 10:59 UTC)
- Page text: "Pick: BLUETTI Elite 100 V2 + 200W: $849 on bluettipower.com; $806.55 with code DEALECTRIC"
- Store: The question is a kit under $700. The BLUETTI kit is $806.55 after the code and ships Jan 25. The short answer names a different product, the EcoFlow DELTA 3 Classic + 2 x 100 W, which is orderable now at $659 ($629 at checkout).
- Fix: Pick: EcoFlow DELTA 3 Classic + 2 × 100 W Rigid Solar Panels: $659 on us.ecoflow.com, $629 at checkout: https://dealectric.com/go/ecoflow-delta-3-classic-2x100w-rigid-solar-kit

## https://dealectric.com/litime-48v-51-2v-150ah-lithium-golf-cart-and-utv-battery

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Price $1,699.99 | code box | $1,699.99, 1 Pack 51.2V 150Ah | correct |
| DEALECTRIC8 takes $169.99 (10%) | title, code box | checkout -$169.99 | correct |
| $1,530 after code | title, code box | $1,530.00 | correct |
| In stock | stock line | available, "Order today, ships in 1 business day" | correct |
| Store's automatic 6% off $799+ | Code line | With no code, a $1,699.99 cart reaches checkout at $1,699.99: no automatic discount (litime.com, two fresh carts, 11:00 and 11:08). | wrong |
| Christmas Power Sale, 5% off $599, on now | Store sales line | No such sale: litime.com/pages/christmas-sale redirects to all products, the home page shows no sale banner, and a $1,699.99 cart gets no 5% off. | wrong |
| Buy link | Buy | 302 to the exact product URL in offers.json; page opens the named product | correct |

Note: "Who it's for" and "Caveats" are empty headings.

**Finding 1: wrong** (Code line, read 11:08 UTC)
- Page text: "it replaces the store's automatic 6% off orders of $799 or more"
- Store: With no code, a $1,699.99 cart reaches checkout at $1,699.99: no automatic discount (litime.com, two fresh carts, 11:00 and 11:08).
- Fix: Delete the clause; LiTime's checkout takes nothing off this order by itself (read 2026-12-31).

**Finding 2: wrong** (Store sales line, read 11:12 UTC)
- Page text: "LiTime: Christmas Power Sale, no end date given: 5% OFF with $599 Purchase (on now)."
- Store: No such sale: litime.com/pages/christmas-sale redirects to all products, the home page shows no sale banner, and a $1,699.99 cart gets no 5% off.
- Fix: Remove the LiTime sale line.

## https://dealectric.com/syncwire-discount-codes

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| Aux cable $10.99 | table, prose | $10.99, 1m / 3.3ft / Black, available | correct |
| Extension cable sold out | product table | The listing is in stock: 2m / Black $10.99, other 2m colours $11.99, 3m / Silver $12.99; 2m Black went into the cart (www.syncwire.com/products/headphone-extension-cable-3-3ft-1-meter). The 3.3 ft (1 m) length the catalog record describes is no longer offered at all. | wrong |
| Extension cable sold out | Product by product | The listing is in stock: 2m / Black $10.99, other 2m colours $11.99, 3m / Silver $12.99; 2m Black went into the cart (www.syncwire.com/products/headphone-extension-cable-3-3ft-1-meter). The 3.3 ft (1 m) length the catalog record describes is no longer offered at all. | wrong |
| Y splitter $11.99 | table, prose | $11.99, Silver, available (Black is $10.99) | correct |
| Buy link, aux cable | table | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link, extension cable | table | 302 to the listing in offers.json; right product name, but it now sells only 2 m and 3 m | correct |
| Buy link, Y splitter | table | 302 to the exact product URL in offers.json; page opens the named product | correct |

**Finding 1: wrong** (product table, read 11:07 UTC)
- Page text: "$10.99 (sold out; last listed price)"
- Store: The listing is in stock: 2m / Black $10.99, other 2m colours $11.99, 3m / Silver $12.99; 2m Black went into the cart (www.syncwire.com/products/headphone-extension-cable-3-3ft-1-meter). The 3.3 ft (1 m) length the catalog record describes is no longer offered at all.
- Fix: $10.99 for the 2 m Black cable, in stock (read 2026-12-31); name the length in the product name, since the 3.3 ft version is gone

**Finding 2: wrong** (Product by product, read 11:07 UTC)
- Page text: "the Syncwire Headphone Extension Cable is sold out at Syncwire's store (checked 2026-12-06); its last listed price was $10.99"
- Store: The listing is in stock: 2m / Black $10.99, other 2m colours $11.99, 3m / Silver $12.99; 2m Black went into the cart (www.syncwire.com/products/headphone-extension-cable-3-3ft-1-meter). The 3.3 ft (1 m) length the catalog record describes is no longer offered at all.
- Fix: the verified store price of the Syncwire Headphone Extension Cable (2 m, Black) is $10.99, in stock (read 2026-12-31)

## https://dealectric.com/tessan-65w-gan-desktop-power-hub-3-outlets-6-usb

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| $37.99, list $44.99 | title, summary, price box | $37.99 / $44.99, 65W/5 FT/Black | correct |
| No TESSAN code applies | code line | DEALECTRIC10, the only code on the TESSAN codes page, leaves the total at $37.99 | correct |
| In stock | stock line | 65W/5 FT/Black available (White is sold out) | correct |
| Christmas AERO Sale on now | Store sales line | tessan.com home, hot-deals and flash-sale pages name no Christmas AERO Sale. It may be an affiliate-network promotion, which cannot be read without signing in. | could not verify |
| Buy link | Buy | 302 to the exact product URL in offers.json; page opens the named product | correct |

Note: The Warranty and Returns lines end in a double full stop.

**Finding 1: could not verify** (Store sales line, read 11:14 UTC)
- Page text: "TESSAN: Christmas AERO Sale, no end date given: Give the Gift of Power (on now)."
- Store: tessan.com home, hot-deals and flash-sale pages name no Christmas AERO Sale. It may be an affiliate-network promotion, which cannot be read without signing in.
- Fix: Confirm on the network, or remove the line.

## https://dealectric.com/best-rexing-dash-cam-hot-weather-temperature-ratings

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| C3 $129.99 | header, table, prose | $129.99, in stock | correct |
| C3 $117 with DEALECTRIC10 | header, table, use table | checkout -$12.99 = $117.00 | correct |
| C3 store's own checkout total $121.99; $4.99 below | header, table | "Buy more, save more - $8 off" = $121.99; $4.99 | correct |
| R4 $209.99 | table, use table | $209.99, in stock | correct |
| R4 $189 with DEALECTRIC10 | table, use table | checkout -$20.99 = $189.00 | correct |
| R4 store's own total $189.99; $0.99 below | table | -$20 = $189.99; $0.99 | correct |
| V1P 4K listed $159.99 | use table | $159.99 | correct |
| V33 listed $319.99 | use table | $319.99 | correct |
| V1P 4K price omits the checkout discount | main table, V1P 4K row, Price | Listed $159.99, but Rexing's checkout takes $8 off by itself ($151.99), and DEALECTRIC10 makes it $144.00 (rexing.com). The C3 and R4 rows show both figures; this row shows neither. | internally inconsistent |
| V33 price omits the checkout discount | main table, V33 row, Price | Listed $319.99, but Rexing's checkout takes $35 off by itself: $284.99 (rexing.com). DEALECTRIC10 does not beat it; the store keeps the $35. The C3 and R4 rows state this sale. | internally inconsistent |
| V1P Flex X4 price omits the checkout discount | main table, V1P Flex X4 row, Price | Listed $179.99, but Rexing's checkout takes $8 off by itself ($171.99), and DEALECTRIC10 makes it $162.00 (rexing.com). The C3 and R4 rows show both figures; this row shows neither. | internally inconsistent |
| 176°F models follow in order of store price | prose | $159.99, $209.99, $319.99 | correct |
| R88: $359.99, in stock | ratings table | $359.99, in stock on rexing.com | correct |
| V1P Pro: sold out, $199.99 | ratings table | sold out, $199.99 on rexing.com | correct |
| V1P Max: sold out, $179.99 | ratings table | sold out, $179.99 on rexing.com | correct |
| V3C: $129.99 | ratings table | $129.99 on rexing.com | correct |
| V5C Plus: $199.99, in stock | ratings table | $199.99, in stock on rexing.com | correct |
| R4 Pro: $224, in stock | ratings table | $224, in stock on rexing.com | correct |
| V1P SE: $126.00, in stock | ratings table | $126.00, in stock on rexing.com | correct |
| V1 Basic: $55.00, in stock | ratings table | $55.00, in stock on rexing.com | correct |
| M2 Smart BSD: $109.99 | ratings table | $109.99 on rexing.com | correct |
| V1 Basic is the cheapest in the table | not recommended | $55.00, lowest of the rows | correct |
| Buy link C3 | table | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link V1P 4K | table | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link R4 | table | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link V33 | table | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link V1P Flex X4 | table | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Rexing R88, microSD and hardwire kit links | ratings table, prose | 200, named products | correct |
| rexingusa.com model links (V1P Pro, V5, V3 Basic, M2, V1 Basic, V1P Max) | ratings table, sources | 200, page titles name the models | correct |
| Best Buy R4 and V1P Flex X4 links, V5C question | sources, ratings table | open the named products | correct |
| Leaseville R4 Pro link | ratings table | 200, R4 Pro | correct |
| Best Buy answer link for the V1P Flex X4 | Sources | The page failed to load in the browser (connection error) and to curl; the parent question page for the same camera opens. | could not verify |
| Samsung PRO Endurance link | prose, memory card paragraph | The link opens Samsung Canada (samsung.com/ca, "Samsung Pro Endurance MicroSD 128GB / Samsung Canada"), the right card but not a US page. | wrong |

Note: A raw research query is printed on the page: "Searched as: site:rexingusa.com dash cam operating temperature 176 158 V1 V5 V55 R4 M2 REXINGRexing dash cam ...".

**Finding 1: internally inconsistent** (main table, V1P 4K row, Price, read 11:11 UTC)
- Page text: "$159.99 on rexing.com, 2026-12-30"
- Store: Listed $159.99, but Rexing's checkout takes $8 off by itself ($151.99), and DEALECTRIC10 makes it $144.00 (rexing.com). The C3 and R4 rows show both figures; this row shows neither.
- Fix: $159.99 on rexing.com; Rexing's Buy More, Save More sale brings it to $151.99 at checkout; $144 with code DEALECTRIC10

**Finding 2: internally inconsistent** (main table, V33 row, Price, read 11:11 UTC)
- Page text: "$319.99 on rexing.com, 2026-12-30"
- Store: Listed $319.99, but Rexing's checkout takes $35 off by itself: $284.99 (rexing.com). DEALECTRIC10 does not beat it; the store keeps the $35. The C3 and R4 rows state this sale.
- Fix: $319.99 on rexing.com; Rexing's Buy More, Save More sale brings it to $284.99 at checkout, better than our code

**Finding 3: internally inconsistent** (main table, V1P Flex X4 row, Price, read 11:11 UTC)
- Page text: "$179.99 on rexing.com, 2026-12-30"
- Store: Listed $179.99, but Rexing's checkout takes $8 off by itself ($171.99), and DEALECTRIC10 makes it $162.00 (rexing.com). The C3 and R4 rows show both figures; this row shows neither.
- Fix: $179.99 on rexing.com; Rexing's Buy More, Save More sale brings it to $171.99 at checkout; $162 with code DEALECTRIC10

**Finding 4: could not verify** (Sources, read 11:15 UTC)
- Page text: "Rexing V1P Flex X4: RexingUSA answer on Best Buy, no battery, uses a supercapacitor"
- Store: The page failed to load in the browser (connection error) and to curl; the parent question page for the same camera opens.
- Fix: No change unless it fails again.

**Finding 5: wrong** (prose, memory card paragraph, read 11:12 UTC)
- Page text: "Samsung rates its PRO Endurance card"
- Store: The link opens Samsung Canada (samsung.com/ca, "Samsung Pro Endurance MicroSD 128GB | Samsung Canada"), the right card but not a US page.
- Fix: Link Samsung's US page for the PRO Endurance card.

## https://dealectric.com/best-2000wh-power-station

| Claim | Where | Store value | Verdict |
|---|---|---|---|
| 2000L $648 on Amazon | header, table, prose | $648.00, list $849.00, In Stock, ASIN B0DTTVWHBG, delivery Jan 12 | correct |
| 2000L $649 at Dabbsson | short answer, prose | $649.00, available | correct |
| $849 regular price | prose | $849.00 regular price on the product page | correct |
| Dabbsson's sale page with Dec 31 countdown | prose, ranking paragraph | The cited sale page is gone: dabbsson.com/pages/new-year-sale redirects (301) to the home page. The store now runs a Christmas Sale at /pages/christmas-sale; the product page still shows $649.00 against $849.00. | wrong |
| Dabbsson source link | Sources | https://www.dabbsson.com/pages/new-year-sale redirects to the store home page. | wrong |
| S2000 $749.99, regular $999.99 | table, prose | $749.99, saved $250.00 of $999.99 | correct |
| S2000 ships in 6-8 weeks for orders from Dec 28 | table, use table | "on or after Dec. 28 will ship within 6-8 weeks" | correct |
| Elite 200 V2 $949 | table, use table | $949.00 | correct |
| Elite 200 V2 $901.55 with DEALECTRIC | table, use table | checkout $901.55 | correct |
| Elite 200 V2 ships late January, orders from Dec 27 | table, alternative line | same words on the store page | correct |
| Growatt INFINITY 2000 PRO $799, ships now | alternative line, not recommended | $799.00, available, US warehouse, no delay stated | correct |
| C2000 Gen 2 $999.99 | table, prose | $999.99, SKU A17831A1 | correct |
| C2000 Gen 2 ships in 5-13 weeks, orders from Dec 24 | table | same words on the store page | correct |
| DELTA 3 Max $949, orderable | table, prose | $949.00 at checkout, "In Stock & Ready to Ship" | correct |
| Jackery 2000 v2 $999 on Amazon | table | $999.00, ASIN B0DFG2WDQH, delivery Jan 19-21 | correct |
| Jackery 2000 v2 in stock at Jackery | table | "E2000v2: In stock", $999.00 | correct |
| FridgePower $999 | table | $999.00 for the FridgePower alone | correct |
| FridgePower $949.05 with DEALECTRIC | table, prose | checkout $949.05 | correct |
| FridgePower ships late March, orders from Dec 15 | table | same words on the store page | correct |
| R2500 V2 $699, $629.10 with DEALECTRIC10 | not recommended | $699.00; checkout $629.10 | correct |
| EcoFlow Holiday Sale Dec 26-31 on now | Store sales line | "Holiday Sale" in the menu, flash sales end 12/31 | correct |
| Cost per usable Wh (7 figures) and 45¢ at $849 | table, prose | 35, 39, 45, 55, 59, 58, 59 and 45 cents recomputed | correct |
| Growatt 39¢ per rated Wh; R2500 needs 1,813 Wh, 94% | not recommended | 39.0¢; 1,813; 94.4% | correct |
| Cheapest for tested output | short answer | no in-stock rival in the page or offers.json beats 35¢ on a tested figure | correct |
| Buy link anker-solix-s2000 | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link bluetti-elite-200-v2 | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link growatt-infinity-2000-pro | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link anker-solix-c2000-gen-2 | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link ecoflow-delta-3-max | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| Buy link allpowers-r2500-v2-1920wh | table / prose | 302 to the exact product URL in offers.json; page opens the named product | correct |
| FridgePower buy link opens another configuration | table, FridgePower row, Buy | The link goes to bluettipower.com/products/fridgepower-battery-backup with no variant. That page opens on "FridgePower+Display 1" at US$1,049.00, not the $999 FridgePower the row prices. With ?variant=48862781210843 it opens at US$999.00. | wrong |
| Amazon links (2000L, Jackery 2000 v2) | table | both land on the named product | correct |
| Jackery and Anker maker links | table, sources | 200, named products | correct |

Note: The fridge run times, idle draws and load table were treated as test results and not checked against the reviewers.

**Finding 1: wrong** (prose, ranking paragraph, read 11:11 UTC)
- Page text: "Dabbsson's sale page lists $849 as the regular price, with a countdown set to December 31, 2026."
- Store: The cited sale page is gone: dabbsson.com/pages/new-year-sale redirects (301) to the home page. The store now runs a Christmas Sale at /pages/christmas-sale; the product page still shows $649.00 against $849.00.
- Fix: Dabbsson's product page lists $849 as the regular price and $649 as the sale price (read 2026-12-31).

**Finding 2: wrong** (Sources, read 11:02 UTC)
- Page text: "Dabbsson: 2000L sale price, regular price and countdown (read 2026-12-30)"
- Store: https://www.dabbsson.com/pages/new-year-sale redirects to the store home page.
- Fix: Dabbsson: 2000L sale price and regular price (read 2026-12-31), linking https://www.dabbsson.com/products/2000l-portable-power-station

**Finding 3: wrong** (table, FridgePower row, Buy, read 11:04 UTC)
- Page text: "$949.05 through this link"
- Store: The link goes to bluettipower.com/products/fridgepower-battery-backup with no variant. That page opens on "FridgePower+Display 1" at US$1,049.00, not the $999 FridgePower the row prices. With ?variant=48862781210843 it opens at US$999.00.
- Fix: Keep the text; point the link to https://www.bluettipower.com/products/fridgepower-battery-backup?variant=48862781210843

```json
{
 "pages": [
  {
   "page": "oscal-powermax-6000-3x-pm400-se-solar-kit",
   "checked": 9,
   "correct": 4,
   "wrong": 4,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "does-the-559-power-station-include-solar-kit-under-700",
   "checked": 32,
   "correct": 26,
   "wrong": 6,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 1
  },
  {
   "page": "litime-48v-51-2v-150ah-lithium-golf-cart-and-utv-battery",
   "checked": 7,
   "correct": 5,
   "wrong": 2,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "syncwire-discount-codes",
   "checked": 7,
   "correct": 5,
   "wrong": 2,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "tessan-65w-gan-desktop-power-hub-3-outlets-6-usb",
   "checked": 5,
   "correct": 4,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "best-rexing-dash-cam-hot-weather-temperature-ratings",
   "checked": 33,
   "correct": 28,
   "wrong": 1,
   "inconsistent": 3,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "best-2000wh-power-station",
   "checked": 33,
   "correct": 30,
   "wrong": 3,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "oscal-powermax-6000-3x-pm400-se-solar-kit",
   "verdict": "cnv",
   "where": "code box",
   "quote": "Tested in OSCAL's cart; last passed 2026-11-29: the store accepted the code and took $249.99 off this product at $2,499.98.",
   "store": "Kit is sold out, so the code cannot be tried on it. The code itself still works: RKNZF5TVK1F2 took $24.99 off a $249.98 PM200 SE panel at store.oscal.hk checkout.",
   "read_utc": "11:13",
   "fix": "No change needed to the dated line; could add that the code was last accepted on another OSCAL product on 2026-12-31."
  },
  {
   "page": "oscal-powermax-6000-3x-pm400-se-solar-kit",
   "verdict": "wrong",
   "where": "summary under the title",
   "quote": "no longer a pre-sale but sold out on OSCAL's US store on 2026-12-01",
   "store": "The kit page shows \"Pre-sale Notice / Estimated shipping date for the power station: December 14th / Bundle shipping: ... we will ship the solar panels first; the power station will be shipped later\", and is sold out (store.oscal.hk, read twice, 10:55 and 11:15).",
   "read_utc": "11:15",
   "fix": "sold out on OSCAL's US store (read 2026-12-31); the kit page still carries a pre-sale notice with a December 14 ship date for the power station"
  },
  {
   "page": "oscal-powermax-6000-3x-pm400-se-solar-kit",
   "verdict": "wrong",
   "where": "Stock and shipping line",
   "quote": "on 2026-12-01 it showed the kit as shipping now rather than on pre-sale",
   "store": "Same kit page: \"Pre-sale Notice\", station estimated December 14th (now past), panels ship first and separately. Nothing on it says the kit ships now.",
   "read_utc": "11:15",
   "fix": "Sold out. OSCAL's kit page still shows a pre-sale notice: station estimated to ship December 14 (a date now past), panels shipped first in a separate parcel (read 2026-12-31)."
  },
  {
   "page": "oscal-powermax-6000-3x-pm400-se-solar-kit",
   "verdict": "wrong",
   "where": "Store sales line",
   "quote": "OSCAL: Christmas Sale, no end date given (on now)",
   "store": "store.oscal.hk home and menu now show \"New Year Sale\" (/pages/power-new-year-sale). The linked /pages/christmas-sale still answers 200, but rendered with no products or offer text and is no longer in the menu.",
   "read_utc": "11:16",
   "fix": "OSCAL: New Year Sale (on now), linking https://store.oscal.hk/pages/power-new-year-sale"
  },
  {
   "page": "oscal-powermax-6000-3x-pm400-se-solar-kit",
   "verdict": "wrong",
   "where": "Caveats",
   "quote": "OSCAL listed the PowerMax 6000 alone at $1,659.99 (sold out on 2026-11-18) and the PM400 SE at $369.98; at those prices the parts come to $2,769.93, so this kit saves $269.95.",
   "store": "PowerMax 6000 alone (US Standard) $1,799.99, sold out; PM400 SE (US Standard) $399.98, sold out (store.oscal.hk). The old sum is right for the old prices.",
   "read_utc": "11:12",
   "fix": "OSCAL lists the PowerMax 6000 alone at $1,799.99 and the PM400 SE at $399.98, both sold out (read 2026-12-31); at those prices the parts come to $2,999.93, so this kit saves $499.95."
  },
  {
   "page": "does-the-559-power-station-include-solar-kit-under-700",
   "verdict": "wrong",
   "where": "table, U.S. order status",
   "quote": "Pre-order for Dec 31, 2026, the ship date for the SP037 400W solar panel (read 2026-12-28).",
   "store": "The kit page has no pre-order label or dispatch date: $698.00, \"Add to cart\", \"Local delivery, 3-5 days delivery\" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.",
   "read_utc": "11:16",
   "fix": "In stock; ALLPOWERS states local delivery in 3 to 5 days (read 2026-12-31)."
  },
  {
   "page": "does-the-559-power-station-include-solar-kit-under-700",
   "verdict": "wrong",
   "where": "table, Price",
   "quote": "$698 (pre-order, ships Dec 31, 2026)",
   "store": "The kit page has no pre-order label or dispatch date: $698.00, \"Add to cart\", \"Local delivery, 3-5 days delivery\" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.",
   "read_utc": "11:16",
   "fix": "$698"
  },
  {
   "page": "does-the-559-power-station-include-solar-kit-under-700",
   "verdict": "wrong",
   "where": "\"If you want\" table, More solar row",
   "quote": "ALLPOWERS P1800 + SP037 is on pre-order for Dec 31, 2026, the date ALLPOWERS gives for the SP037 400W solar panel (read 2026-12-28).",
   "store": "The kit page has no pre-order label or dispatch date: $698.00, \"Add to cart\", \"Local delivery, 3-5 days delivery\" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.",
   "read_utc": "11:16",
   "fix": "ALLPOWERS P1800 + SP037 is in stock, with local delivery in 3 to 5 days (read 2026-12-31)."
  },
  {
   "page": "does-the-559-power-station-include-solar-kit-under-700",
   "verdict": "wrong",
   "where": "prose under the \"If you want\" table",
   "quote": "It is on pre-order for Dec 31, 2026, the ship date for the SP037 400W solar panel.",
   "store": "The kit page has no pre-order label or dispatch date: $698.00, \"Add to cart\", \"Local delivery, 3-5 days delivery\" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.",
   "read_utc": "11:16",
   "fix": "It is in stock (read 2026-12-31)."
  },
  {
   "page": "does-the-559-power-station-include-solar-kit-under-700",
   "verdict": "wrong",
   "where": "Sources",
   "quote": "ALLPOWERS takes pre-orders and lists Dec 31, 2026 for the SP037 400W solar panel, which sets the kit’s ship date (read 2026-12-28).",
   "store": "The kit page has no pre-order label or dispatch date: $698.00, \"Add to cart\", \"Local delivery, 3-5 days delivery\" (iallpowers.com, variant 48279304044697, read 10:54 and 11:16). The SF200 kit page does carry its PRE-ORDER label, and the SP037 panel's own page shows none.",
   "read_utc": "11:16",
   "fix": "ALLPOWERS lists the kit in stock with no pre-order date (read 2026-12-31)."
  },
  {
   "page": "does-the-559-power-station-include-solar-kit-under-700",
   "verdict": "wrong",
   "where": "\"If you want\" table, Panels you can leave in place row",
   "quote": "EcoFlow’s separately sold lead was sold out.",
   "store": "EcoFlow Solar to XT60/XT60i Charging Cable: XT60i 11.48 ft/3.5 m is available at $24.99; only the 2.5 m XT60i and the XT60 lengths are sold out (us.ecoflow.com/products/solar-charging-cable).",
   "read_utc": "10:53",
   "fix": "EcoFlow sells the lead separately: the 3.5 m XT60i version is in stock at $24.99 (read 2026-12-31)."
  },
  {
   "page": "does-the-559-power-station-include-solar-kit-under-700",
   "verdict": "pick",
   "where": "header Pick line",
   "quote": "Pick: BLUETTI Elite 100 V2 + 200W: $849 on bluettipower.com; $806.55 with code DEALECTRIC",
   "store": "The question is a kit under $700. The BLUETTI kit is $806.55 after the code and ships Jan 25. The short answer names a different product, the EcoFlow DELTA 3 Classic + 2 x 100 W, which is orderable now at $659 ($629 at checkout).",
   "read_utc": "10:59",
   "fix": "Pick: EcoFlow DELTA 3 Classic + 2 × 100 W Rigid Solar Panels: $659 on us.ecoflow.com, $629 at checkout: https://dealectric.com/go/ecoflow-delta-3-classic-2x100w-rigid-solar-kit"
  },
  {
   "page": "litime-48v-51-2v-150ah-lithium-golf-cart-and-utv-battery",
   "verdict": "wrong",
   "where": "Code line",
   "quote": "it replaces the store's automatic 6% off orders of $799 or more",
   "store": "With no code, a $1,699.99 cart reaches checkout at $1,699.99: no automatic discount (litime.com, two fresh carts, 11:00 and 11:08).",
   "read_utc": "11:08",
   "fix": "Delete the clause; LiTime's checkout takes nothing off this order by itself (read 2026-12-31)."
  },
  {
   "page": "litime-48v-51-2v-150ah-lithium-golf-cart-and-utv-battery",
   "verdict": "wrong",
   "where": "Store sales line",
   "quote": "LiTime: Christmas Power Sale, no end date given: 5% OFF with $599 Purchase (on now).",
   "store": "No such sale: litime.com/pages/christmas-sale redirects to all products, the home page shows no sale banner, and a $1,699.99 cart gets no 5% off.",
   "read_utc": "11:12",
   "fix": "Remove the LiTime sale line."
  },
  {
   "page": "syncwire-discount-codes",
   "verdict": "wrong",
   "where": "product table",
   "quote": "$10.99 (sold out; last listed price)",
   "store": "The listing is in stock: 2m / Black $10.99, other 2m colours $11.99, 3m / Silver $12.99; 2m Black went into the cart (www.syncwire.com/products/headphone-extension-cable-3-3ft-1-meter). The 3.3 ft (1 m) length the catalog record describes is no longer offered at all.",
   "read_utc": "11:07",
   "fix": "$10.99 for the 2 m Black cable, in stock (read 2026-12-31); name the length in the product name, since the 3.3 ft version is gone"
  },
  {
   "page": "syncwire-discount-codes",
   "verdict": "wrong",
   "where": "Product by product",
   "quote": "the Syncwire Headphone Extension Cable is sold out at Syncwire's store (checked 2026-12-06); its last listed price was $10.99",
   "store": "The listing is in stock: 2m / Black $10.99, other 2m colours $11.99, 3m / Silver $12.99; 2m Black went into the cart (www.syncwire.com/products/headphone-extension-cable-3-3ft-1-meter). The 3.3 ft (1 m) length the catalog record describes is no longer offered at all.",
   "read_utc": "11:07",
   "fix": "the verified store price of the Syncwire Headphone Extension Cable (2 m, Black) is $10.99, in stock (read 2026-12-31)"
  },
  {
   "page": "tessan-65w-gan-desktop-power-hub-3-outlets-6-usb",
   "verdict": "cnv",
   "where": "Store sales line",
   "quote": "TESSAN: Christmas AERO Sale, no end date given: Give the Gift of Power (on now).",
   "store": "tessan.com home, hot-deals and flash-sale pages name no Christmas AERO Sale. It may be an affiliate-network promotion, which cannot be read without signing in.",
   "read_utc": "11:14",
   "fix": "Confirm on the network, or remove the line."
  },
  {
   "page": "best-rexing-dash-cam-hot-weather-temperature-ratings",
   "verdict": "inconsistent",
   "where": "main table, V1P 4K row, Price",
   "quote": "$159.99 on rexing.com, 2026-12-30",
   "store": "Listed $159.99, but Rexing's checkout takes $8 off by itself ($151.99), and DEALECTRIC10 makes it $144.00 (rexing.com). The C3 and R4 rows show both figures; this row shows neither.",
   "read_utc": "11:11",
   "fix": "$159.99 on rexing.com; Rexing's Buy More, Save More sale brings it to $151.99 at checkout; $144 with code DEALECTRIC10"
  },
  {
   "page": "best-rexing-dash-cam-hot-weather-temperature-ratings",
   "verdict": "inconsistent",
   "where": "main table, V33 row, Price",
   "quote": "$319.99 on rexing.com, 2026-12-30",
   "store": "Listed $319.99, but Rexing's checkout takes $35 off by itself: $284.99 (rexing.com). DEALECTRIC10 does not beat it; the store keeps the $35. The C3 and R4 rows state this sale.",
   "read_utc": "11:11",
   "fix": "$319.99 on rexing.com; Rexing's Buy More, Save More sale brings it to $284.99 at checkout, better than our code"
  },
  {
   "page": "best-rexing-dash-cam-hot-weather-temperature-ratings",
   "verdict": "inconsistent",
   "where": "main table, V1P Flex X4 row, Price",
   "quote": "$179.99 on rexing.com, 2026-12-30",
   "store": "Listed $179.99, but Rexing's checkout takes $8 off by itself ($171.99), and DEALECTRIC10 makes it $162.00 (rexing.com). The C3 and R4 rows show both figures; this row shows neither.",
   "read_utc": "11:11",
   "fix": "$179.99 on rexing.com; Rexing's Buy More, Save More sale brings it to $171.99 at checkout; $162 with code DEALECTRIC10"
  },
  {
   "page": "best-rexing-dash-cam-hot-weather-temperature-ratings",
   "verdict": "cnv",
   "where": "Sources",
   "quote": "Rexing V1P Flex X4: RexingUSA answer on Best Buy, no battery, uses a supercapacitor",
   "store": "The page failed to load in the browser (connection error) and to curl; the parent question page for the same camera opens.",
   "read_utc": "11:15",
   "fix": "No change unless it fails again."
  },
  {
   "page": "best-rexing-dash-cam-hot-weather-temperature-ratings",
   "verdict": "wrong",
   "where": "prose, memory card paragraph",
   "quote": "Samsung rates its PRO Endurance card",
   "store": "The link opens Samsung Canada (samsung.com/ca, \"Samsung Pro Endurance MicroSD 128GB | Samsung Canada\"), the right card but not a US page.",
   "read_utc": "11:12",
   "fix": "Link Samsung's US page for the PRO Endurance card."
  },
  {
   "page": "best-2000wh-power-station",
   "verdict": "wrong",
   "where": "prose, ranking paragraph",
   "quote": "Dabbsson's sale page lists $849 as the regular price, with a countdown set to December 31, 2026.",
   "store": "The cited sale page is gone: dabbsson.com/pages/new-year-sale redirects (301) to the home page. The store now runs a Christmas Sale at /pages/christmas-sale; the product page still shows $649.00 against $849.00.",
   "read_utc": "11:11",
   "fix": "Dabbsson's product page lists $849 as the regular price and $649 as the sale price (read 2026-12-31)."
  },
  {
   "page": "best-2000wh-power-station",
   "verdict": "wrong",
   "where": "Sources",
   "quote": "Dabbsson: 2000L sale price, regular price and countdown (read 2026-12-30)",
   "store": "https://www.dabbsson.com/pages/new-year-sale redirects to the store home page.",
   "read_utc": "11:02",
   "fix": "Dabbsson: 2000L sale price and regular price (read 2026-12-31), linking https://www.dabbsson.com/products/2000l-portable-power-station"
  },
  {
   "page": "best-2000wh-power-station",
   "verdict": "wrong",
   "where": "table, FridgePower row, Buy",
   "quote": "$949.05 through this link",
   "store": "The link goes to bluettipower.com/products/fridgepower-battery-backup with no variant. That page opens on \"FridgePower+Display 1\" at US$1,049.00, not the $999 FridgePower the row prices. With ?variant=48862781210843 it opens at US$999.00.",
   "read_utc": "11:04",
   "fix": "Keep the text; point the link to https://www.bluettipower.com/products/fridgepower-battery-backup?variant=48862781210843"
  }
 ]
}
```
