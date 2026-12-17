# Blind audit a2 — 2026-12-17 (reads 01:17–01:41 UTC)

Auditor a2, 7 pages. Live pages fetched with curl; stores read in their US view (Shopify stores, Creality, Soundcore, Anker, Amazon in background tabs of the agent's Chrome, which exits in the US; go3dpro read by direct curl because it answers 403 to the US exit, its markup says USD). Codes tested in each store's checkout from a cart permalink in a throwaway browser context; nothing bought, no details entered. /go/ links: redirect header only, as the link-check bot; never followed.

Counting: one row per claim as it appears in one place on the page (the same fact repeated in another section is another claim). A distinct link is counted once per page.

Totals: 184 claims checked, 167 correct, 13 wrong, 3 internally inconsistent, 1 could not verify, 1 pick problem. Per-page numbers are in the table at the end and in the JSON.

---

## 1. ddpai-n2-front-hardwire-kit

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | "$51.92 with code DEALECTRIC12" | title / h1 | DDPAI checkout: N2 Front + Hardwire Kit $59.00, DEALECTRIC12 −$7.08, subtotal $51.92 (01:19) | correct |
| 2 | "Dealectric-exclusive code DEALECTRIC12: $7.08 off at DDPAI" | header | −$7.08 in checkout | correct |
| 3 | "12% off at DDPAI's US store" | code line | 7.08 / 59.00 = 12% | correct |
| 4 | "Store price $59, verified 2026-12-16; $51.92 after the code" | header | ddpai.com/en-us, variant 50972026896671 "N2 Front + Hardwire Kit" $59.00, available, market "USA (EN)" | correct |
| 5 | "last passed 2026-12-16: the store accepted the code and took $7.08 off this product at $59" | header | passes today too | correct |
| 6 | Buy link /go/ddpai-n2-front-hardwire-kit (twice, one link) | header | 302 → Awin → ddpai.com/products/n2-2k-dash-cam?variant=50972026896671 = offers.json merchant_url; lands on N2 Front + Hardwire Kit, $59.00, Add to Cart | correct |
| 7 | "cart-tested on this variant on 2026-12-15: $7.08 off the $59 store price, $51.92" | caveats | same figures today | correct |
| 8 | "appears in this table next to models from other brands" → /best-dash-cam-under-100 | body | that page names the N2 Front + Hardwire Kit and links it | correct |
| 9 | "Warranty and returns terms were not read; fill these from DDPAI's policy page before publishing." | caveats | the same page states both, a few lines up ("Warranty: 1-year limited warranty…", "Returns: Returns are set up by email…") | internally inconsistent |

### Findings
**1.1 internally inconsistent — caveats.** Quote: "Warranty and returns terms were not read; fill these from DDPAI's policy page before publishing." It is an editor's note left in shopper copy, and it contradicts the page's own line "Warranty: 1-year limited warranty on dash cams bought from the DDPAI store; accessories 3 months.. Returns: Returns are set up by email with DDPAI". DDPAI's product page shows "1-Year Warranty & Easy Replacement" and "30-Day Money-Back Guarantee" (https://www.ddpai.com/en-us/products/n2-2k-dash-cam?variant=50972026896671, 01:19 UTC). Fix: delete the caveat.

Not counted: DDPAI's store banner reads "DDPAI Holiday Sale | Ends Dec. 24 | Up to 20% OFF"; this variant shows no sale price ($59.00, no compare-at).

---

## 2. best-3d-scanner-for-reverse-engineering

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | Pick "Revopoint MetroX Pro: $1,088 on revopoint3d.com" | header | MetroX Pro Standard Edition $1,088.00, regular $1,209.00, available (01:19) | correct |
| 2 | "$1,066.24 through this link … discount already applied (tested 2026-12-17)" | header | checkout: SAS07 −$21.76, $1,066.24 (01:20) | correct |
| 3 | link /go/revopoint-metrox-pro-standard | header, table, prose | 302 → Awin → revopoint3d.com/cart/52816658137453:1?discount=SAS07; that variant is "MetroX Pro Standard Edition" on the listing that is the merchant_url (the /go/ opens its checkout, as the page says) | correct |
| 4 | UE Pro2 "in stock at Top3DShop, price on quote, read 2026-12-08" | short answer | top3dshop.com/product/shining3d-freescan-ue-pro2-3d-scanner: "In Stock", "Request a quote", "Lead time is 2-3 weeks" (01:22) | correct |
| 5 | HandySCAN 3D PRO "sold by Creaform and its resellers on a price quote (2026-12-07)" | short answer | GoEngineer page shows no price (01:21) | correct |
| 6 | MetroX Pro "$1,088 on Revopoint's store, list $1,209, read 2026-12-16" | short answer | $1,088.00 / $1,209.00 | correct |
| 7 | UE Pro2 row: "Quote only (Top3DShop; in stock, read 2026-12-08)" with name and Buy links to go3dpro.com | table | go3dpro.com/freescan-ue-pro2.html: FreeScan UE Pro2, "$24,999.00" (was $32,999.00), USD, InStock, Add to cart (01:21) | internally inconsistent |
| 8 | MetroX Pro row "$1,088 on revopoint3d.com, 2026-12-16" | table | $1,088.00 | correct |
| 9 | "$1,066.24 through this link / discount applied by the link; tested 2026-12-17" | table | $1,066.24 | correct |
| 10 | name link /revopoint-metrox-pro-standard | table | 200, MetroX Pro page | correct |
| 11 | HandySCAN row "Price on quote from Creaform or its resellers (2026-12-07)" | table | no price on GoEngineer | correct |
| 12 | link goengineer.com/3d-scanners/creaform/handyscan-pro | table | 200, "Creaform HandySCAN 3D PRO Series" | correct |
| 13 | Raptor Pro "$1,349 on store.creality.com, 2026-12-16" | table | $1,349.00 (was $1,999.00), US(English), est. shipping Dec 17–19 (01:20) | correct |
| 14 | link /go/creality-raptor-pro | table | 302 → CJ → store.creality.com/products/creality-raptor-pro-3d-scanner = merchant_url; Raptor Pro selected | correct |
| 15 | name link /creality-raptor-pro | table | 200 | correct |
| 16 | MetroY "$1,095 on revopoint3d.com, 2026-12-16" | table | MetroY $1,095.00, regular $1,319.00, available | correct |
| 17 | link /go/revopoint-metroy | table, prose | 302 → Awin → revopoint3d.com/cart/52142806040941:1; variant "MetroY"; checkout $1,095.00 (01:20) | correct |
| 18 | name link /revopoint-metroy | table | 200 | correct |
| 19 | Rigil "$4,999 (MatterHackers, 2026-11-08)" | table | $4,999.00, Add to Cart (01:21) | correct |
| 20 | link matterhackers.com/…/sk/MHZ21UAA | table | 200, "Einscan Rigil Wireless Handheld 3D Scanner" | correct |
| 21 | "original CR-Scan Raptor ($879 on Creality's store, 2026-12-04)" | prose | $879.00 (was $1,499.00) (01:21) | correct |
| 22 | "Creality sells QUICKSURFACE Lite as a 540-dollar one-year add-on to the Raptor" | prose | add-on "QUICKSURFACE Lite (1-Year)": $540.00 struck, $486.00 (CR-Scan Raptor and Raptor Pro pages) | wrong |
| 23 | "MetroX Pro Standard Edition ($1,088 on Revopoint's store, list $1,209, read 2026-12-16…" | prose | as above | correct |
| 24 | "The MetroX Standard was sold out on 2026-11-21" | prose | MetroX Standard Edition $999.00, unavailable today | correct |
| 25 | "Revopoint MetroY ($1,095 on Revopoint's store, list $1,319, read 2026-12-16…" | prose | as above | correct |
| 26 | "the MetroX Pro Standard Edition, the pick above" | prose (structure) | header Pick is the MetroX Pro | correct |
| 27 | "At $4,999 (MatterHackers, 2026-11-08)" | not recommended | $4,999.00 | correct |
| 28 | "FreeScan UE Pro2 price: CA$24,999 at 3D Printing Canada (read 2026-11-08)" | sources | product data in CAD: 24,999.00, available; the rendered page shows "Special Order / Request Quote" and no price; the source link is a search page (01:23) | correct (figure holds in the store's product data only) |
| 29 | "EinScan Rigil price: $4,999 at MatterHackers (read 2026-11-08)" | sources | $4,999.00 | correct |
| 30 | "MetroX series from $749 on Revopoint's store (read 2026-11-08)" | sources | cheapest variant on that listing: MetroX Standard Edition $999.00 (sold out); cheapest in stock $1,088.00 | wrong |
| 31 | "Raptor Pro price: $1,349 (list $1,999) on Creality's store (read 2026-12-04)" | sources | $1,349.00 / $1,999.00 | correct |
| 32 | "CR-Scan Raptor price $879 (read 2026-12-04)" | sources | $879.00 | correct |
| 33 | "QUICKSURFACE Lite 1-year $540 add-on (read 2026-11-08)" | sources | $486.00 (struck $540.00) | wrong |
| 34 | HandySCAN "sold by Creaform and its resellers on a price quote (2026-12-07)" | sources | no price | correct |

### Findings
**2.1 internally inconsistent — table row (SHINING 3D FreeScan UE Pro2).** Quote: "Quote only (Top3DShop; in stock, read 2026-12-08)". The row's price names Top3DShop, but both its links go to https://www.go3dpro.com/freescan-ue-pro2.html, and that store does list a price: "FreeScan UE Pro2 | Wireless Laser Handheld 3D Scanner", $24,999.00 (original $32,999.00), USD, in stock, Add to cart (01:21 UTC, read direct; the page answers 403 through the US exit). Top3DShop itself still says "In Stock", "Request a quote", "Lead time is 2-3 weeks" (01:22 UTC). Fix: "$24,999 on go3dpro.com (list $32,999; in stock, read 2026-12-17)", and in the short answer "$24,999 at GO3DPRO (read 2026-12-17)" instead of "price on quote".

**2.2 wrong — prose.** Quote: "Creality sells QUICKSURFACE Lite as a 540-dollar one-year add-on to the Raptor." Creality's CR-Scan Raptor page lists the add-on "QUICKSURFACE Lite (1-Year)" at $486.00 with $540.00 struck through (https://store.creality.com/products/cr-scan-raptor-3d-scanner, 01:21 UTC; same on the Raptor Pro page). Fix: "Creality sells QUICKSURFACE Lite as a one-year add-on to the Raptor for $486 (regular $540, read 2026-12-17)."

**2.3 wrong — sources.** Quote: "QUICKSURFACE Lite 1-year $540 add-on (read 2026-11-08)". Same read as 2.2: $486.00 now, $540.00 struck. Dated 2026-11-08. Fix: "QUICKSURFACE Lite 1-year add-on $486, regular $540 (read 2026-12-17)".

**2.4 wrong — sources.** Quote: "MetroX series from $749 on Revopoint's store (read 2026-11-08)". https://www.revopoint3d.com/products/3d-laser-scanner-metrox now starts at $999.00 (MetroX Standard Edition, sold out); the cheapest variant that can be ordered is the MetroX Pro Standard Edition at $1,088.00 (01:19 UTC). Dated 2026-11-08. Fix: "MetroX series from $999 on Revopoint's store (MetroX Standard Edition, sold out; MetroX Pro from $1,088; read 2026-12-17)".

**2.5 pick problem — header vs short answer.** Header: "Pick: Revopoint MetroX Pro: $1,088 on revopoint3d.com". Short answer: "The best 3D scanner for reverse engineering is the SHINING 3D FreeScan UE Pro2". The header Pick is the short answer's budget choice, not the product it calls best. Both can be ordered (MetroX Pro in stock; UE Pro2 in stock at go3dpro). Fix: label the header "Budget pick: Revopoint MetroX Pro …", or name the UE Pro2 first.

Not counted: code SAS07 also works on the MetroY (checkout −$21.90, $1,073.10, 01:38 UTC), but the MetroY row and its /go/ link carry no code.

---

## 3. soundcore-sleep-earbuds-4

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | "$229.99 at Soundcore" | title / header | $229.99, Moonlit White, Add to Cart (01:24) | correct |
| 2 | "Price: $229.99 at Soundcore's official US store, verified 2026-12-16" | header | variant 48817476010174 "Moonlit White" $229.99, available | correct |
| 3 | "no code needed" / "none of the Soundcore codes we tested applies to this product (last cart test 2026-12-16)" | header | the one live Soundcore code on the site's codes page, AFSC20, in Soundcore's checkout on this variant: no discount line, subtotal $229.99 (01:25) | correct |
| 4 | link /go/soundcore-sleep-earbuds-4 (twice, one link) | header | 302 → CJ → soundcore.com/products/d1303-…?variant=48817476010174 = merchant_url; lands on Sleep Earbuds 4, Moonlit White | correct |
| 5 | "appears in these tables next to models from other brands" (six pages) | body (structure) | all six pages are live and name the Sleep Earbuds 4 | correct |
| 6 | "Best of these four for streaming over Bluetooth with ANC on for a rated eight hours." | Who it's for (structure) | the page lists no four products | internally inconsistent |

### Findings
**3.1 internally inconsistent — "Who it's for".** Quote: "Best of these four for streaming over Bluetooth with ANC on for a rated eight hours." "These four" points at a comparison that is not on this product page (it shows one product and links six comparison pages). Fix: "For streaming over Bluetooth with ANC on: rated about 8 hours (Soundcore)."

---

## 4. bluetti-2-fridgepower-2-bc200

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | "$3,324.05 with code DEALECTRIC" | title | checkout: 2 × FridgePower + 2 × BC200 $3,499.00, DEALECTRIC −$174.95, $3,324.05 (01:26) | correct |
| 2 | "$3,499 on bluettipower.com" | header | US$3,499.00, variant 48956366815451 available (01:25) | correct |
| 3 | "$3,324.05 with code DEALECTRIC applied by the link (5% off, saves $174.95; tested in BLUETTI's cart 2026-12-16)" | header | −$174.95, $3,324.05 | correct |
| 4 | "Saving on this product: $174.95. Store price $3,499, verified 2026-12-16; $3,324.05 after the code" | code block | same | correct |
| 5 | "last passed 2026-12-16: the store accepted the code and took $174.95 off this product at $3,499" | code block | passes today | correct |
| 6 | "Pre-order on BLUETTI's US store when we checked on 2026-12-16: BLUETTI dispatches from late March 2027 (FridgePower)" | header | "The FridgePower is expected to ship in late March for orders placed on or after Dec. 15 (PST)." | correct |
| 7 | link /go/bluetti-2-fridgepower-2-bc200, "opens BLUETTI's official US checkout with the … Bundle in the cart and code DEALECTRIC already applied" | header | 302 → Awin → bluettipower.com/cart/48956366815451:1?discount=DEALECTRIC; checkout opens with the bundle and the code applied | correct |
| 8 | "Checked 2026-12-16 on BLUETTI's US store: pre-order; the page says the FridgePower ships late March." | caveats | same notice | correct |
| 9 | "two FridgePower units ($949 each) and two BC200s ($899 each) came to $3,696; at $3,499 (read 2026-12-01) this bundle saves $197" | caveats | FridgePower US$949.00, BC200 US$899.00 today; 2×949 + 2×899 = 3,696; 3,696 − 3,499 = 197 | correct |

No findings. Not counted: the same page sells "FridgePower × 2" at US$1,799.00 and "FridgePower + BC200" at US$1,799.00, so the cheapest way to buy the four pieces without this bundle is $3,597 (1,799 + 2 × 899), which makes the bundle's real saving $98, not $197.

---

## 5. samsung-galaxy-tab-s10-fe-13-1-inch-256gb-amazon

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | "$619.99 on Amazon" | title | $619.99 (01:33) | correct |
| 2 | "Price: $619.99 on Amazon (checked 2026-12-16)" | header | $619.99, list $819.99, Shipper / Seller Amazon.com, "Available to ship in 1-2 days" | correct |
| 3 | link amazon.com/dp/B0DVZQTR47 (twice, one link) | header | opened without the tag: landed ASIN B0DVZQTR47, "Samsung Galaxy Tab S10 FE+ 13.1” 256GB WiFi Android Tablet, Silver … US Version" | correct |
| 4 | "Returns: Amazon: free refund/replacement until Jan 31, 2027 (holiday window)" | header | "FREE refund/replacement until Jan 31, 2027" | correct |
| 5 | "can pay about $120 more for double the storage" | Who it's for | 128 GB Silver (B0DVZWJL91): $509.99, seller Amazon Now, "Only 2 left in stock" (01:34); 619.99 − 509.99 = $110.00 | wrong |

### Findings
**5.1 wrong — "Who it's for".** Quote: "It suits buyers who want the exact 13.1-inch FE+ they picked and can pay about $120 more for double the storage." On Amazon the 128 GB Silver FE+ ("Samsung Galaxy Tab S10 FE+ 13.1” 128GB WiFi Android Tablet Silver", https://www.amazon.com/dp/B0DVZWJL91) is $509.99 and this 256 GB one is $619.99: $110.00 apart (01:34 UTC). $120 is the gap between the two list prices ($699.99 and $819.99). Fix: "…and can pay about $110 more on Amazon for double the storage (128 GB $509.99, 256 GB $619.99, checked 2026-12-17)."

Not counted: the page ends with an empty "Caveats" heading.

---

## 6. best-solar-generator-kit-under-500

Store reads behind this page (UTC):
- ALLPOWERS P1800 + 100 W (variant 68330915070105 "P1800 + SE100"): $478.00, regular $1,059.98, available, no pre-order notice on the kit, "Local delivery, 3-5 days delivery". Checkout with DEALECTRIC10: −$47.80 → $430.20. Checkout with no code: "WELCOME OFFER – 5% OFF YOUR FIRST ORDER" −$23.90 → $454.10 (01:30–01:31).
- ALLPOWERS R1500 + SF100 (variant 44309884895385): $548.00, regular $1,028.00, "Sold out" (01:31).
- ALLPOWERS P1800 + 200 W: "P1800 + 1x SF200" $638.00, available, Add to cart, no pre-order notice on the kit; the two pre-order lines sit under the $132.00 SF200 and $99.99 SF100 add-ons (dispatch from Nov 9 and Oct 30, 2026); "Local delivery, 3-5 days delivery" (01:31).
- BLUETTI Elite 30 V2 + 100 W (variant 47282470027483): US$489.99; "The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST).", "*Solar Charging Cable ships in mid-January.", "*100W Solar Panel ships on January 29." Checkout with DEALECTRIC: −$24.49 → $465.50 (01:28–01:29).
- BLUETTI Elite 30 V2 + 60 W (variant 47636267729115, shown as Deep Grey): US$399.99; page header "Deep Gray: Ships in early January / Light Gray: Ships on Dec. 28."; under the kit's price: "The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST)." Read three times (01:28, 01:37, 01:41). Checkout with DEALECTRIC: −$19.99 → $380.00 (01:29).
- BLUETTI Elite 30 mini + 100 W (variant 50948257186011): US$429.99; "Orders placed on or after Dec. 9 (PST): Ships starting early-February (in order of purchase)."; panel Jan 29, cable mid-January. Checkout with DEALECTRIC: −$21.49 → $408.50 (01:29–01:30).
- Anker SOLIX C300 DC + 60 W (variant 49702164005194): "Sold Out", "Notify Me", no price shown (01:32).
- Jackery: Explorer 300 v2 + SolarSaga 40 Air $419.00, available; Explorer 300 v2 alone $299.00, "Sold Out" (01:33).
- BLUETTI EB3A: "(Discontinued) BLUETTI EB3A Portable Power Station", every variant unavailable (01:25).

| # | Claim | Where | Store value | Verdict |
|---|---|---|---|---|
| 1 | Pick "ALLPOWERS P1800 + 100 W solar panel: $478 on iallpowers.com" | header | $478.00 | correct |
| 2 | "takes 5% off a first order by itself ($454.10)" | header | $454.10 | correct |
| 3 | "$430.20 through this link … it comes off at checkout (tested 2026-12-16)" | header | $430.20 | correct |
| 4 | link /go/allpowers-p1800-100w-amazon | header, short answer, use table, sources | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=<merchant_url>; lands on P1800 + SE100 | correct |
| 5 | "$478 on iallpowers.com (read 2026-12-08)" | short answer | $478.00 | correct |
| 6 | "For delivery in December" (P1800 + 100 W) | short answer | no pre-order notice; local delivery 3–5 days | correct |
| 7 | "$454.10 there on a first order with the automatic Welcome Offer" | short answer | $454.10 | correct |
| 8 | "$430.20 through this link with code DEALECTRIC10 (… last passed 2026-12-16)" | short answer | $430.20 | correct |
| 9 | Elite 30 V2 + 100 W "$489.99 (BLUETTI, read 2026-12-03)" | short answer | US$489.99 | correct |
| 10 | "It does not ship now: BLUETTI lists it as shipping on "Jan 29, 2027", when its 100 W solar panel is due (read 2026-12-16)" | short answer | "*100W Solar Panel ships on January 29." (the store prints no year) | correct |
| 11 | "The BLUETTI Elite 30 V2 + 60 W kit ships now (BLUETTI, read 2026-12-16)." | short answer | Deep Gray "expected to ship in early January" | wrong |
| 12 | "It costs $399.99 on bluettipower.com (read 2026-12-12)" | short answer | US$399.99 | correct |
| 13 | "$380 through our link with code DEALECTRIC (last passed in BLUETTI's cart 2026-12-16)" | short answer | $380.00 | correct |
| 14 | link /go/bluetti-elite-30-v2-60w-solar-kit | short answer, table, use table | 302 → Awin → bluettipower.com/products/elite-30-v2-60w-solar = merchant_url, but that URL opens with "BLUETTI Elite 30 V2 Portable Power Station \| 600W 288Wh (Blush Pink)", US$289.99, colour Pink selected; the 60 W kit is an unselected option | wrong |
| 15 | Elite 30 mini + 100 W "ships in "early February 2027", when the included Elite 30 mini is due (BLUETTI, read 2026-12-13)" | short answer | "Ships starting early-February" | correct |
| 16 | "The same P1800 with a 200 W panel ships now from ALLPOWERS (read 2026-12-03)" | short answer | available, no pre-order notice on the kit | correct |
| 17 | "at $638 it is over $500" | short answer | $638.00 | correct |
| 18 | "which makes it $606.10, still over $500 (read 2026-12-06)" | short answer | 638 × 0.95 = 606.10 (offer seen live on the 100 W kit) | correct |
| 19 | P1800 + 100 W "$0.47/Wh (iallpowers.com, 2026-12-08)" | table | 478 ÷ 1,024 = 0.467 | correct |
| 20 | "$478 … ($454.10) on iallpowers.com, 2026-12-16" | table | $478.00 / $454.10 | correct |
| 21 | "$430.20 through this link / discount applied by the link; tested 2026-12-16" | table | $430.20 | correct |
| 22 | name link /allpowers-p1800-100w-amazon | table | 200 | correct |
| 23 | Elite 30 V2 + 100 W "$1.70/Wh" | table | 489.99 ÷ 288 = 1.701 | correct |
| 24 | "$489.99 … on bluettipower.com, 2026-12-16" | table | US$489.99 | correct |
| 25 | "(pre-order, ships Jan 29, 2027)" | table | panel "ships on January 29", the latest part | correct |
| 26 | "$465.50 through this link / discount applied by the link; tested 2026-12-16" | table | $465.50 | correct |
| 27 | link /go/bluetti-elite-30-v2-100w-solar-kit | table | 302 → Awin → bluettipower.com/cart/47282470027483:1?discount=DEALECTRIC; checkout line "Elite 30 V2+100W Solar" | correct |
| 28 | name link /bluetti-elite-30-v2-100w-solar-kit | table | 200 | correct |
| 29 | Elite 30 V2 + 60 W "$1.39/Wh" | table | 399.99 ÷ 288 = 1.389 | correct |
| 30 | "$399.99 on bluettipower.com, 2026-12-16" | table | US$399.99 (the row carries no pre-order note; see finding 6.1) | correct |
| 31 | "$380 through this link / code DEALECTRIC at checkout; tested 2026-12-16" | table | $380.00 | correct |
| 32 | name link /bluetti-elite-30-v2-60w-solar-kit | table | 200 | correct |
| 33 | Anker "$1.22/Wh (last listed price)" | table | 349.99 ÷ 288 = 1.215 | correct |
| 34 | "(sold out …) on ankersolix.com, 2026-12-12" | table | "Sold Out" | correct |
| 35 | "$349.99 (… last listed price)" | table | no price on the page; the store's product data has $279.99 on this "60W Solar Panel" variant and $349.99 on "Go Without Solar", both unavailable | could not verify |
| 36 | link /go/anker-solix-c300x-dc-plus-60-w-solar-panel | table | 302 → ankersolix.com/products/c300-dc?variant=49702164005194 = merchant_url; lands on "C300 DC Solar Generator + 60W Solar Panel", sold out as the page says | correct |
| 37 | name link /anker-solix-c300x-dc-plus-60-w-solar-panel | table | 200 | correct |
| 38 | Elite 30 mini + 100 W "$1.49/Wh" | table | 429.99 ÷ 288 = 1.493 | correct |
| 39 | "$429.99 … on bluettipower.com, 2026-12-16" | table | US$429.99 | correct |
| 40 | "(pre-order, ships early February 2027)" | table | "Ships starting early-February" | correct |
| 41 | "$408.50 through this link / discount applied by the link; tested 2026-12-16" | table | $408.50 | correct |
| 42 | link /go/bluetti-elite-30-mini-100w-solar-kit | table | 302 → Awin → bluettipower.com/cart/50948257186011:1?discount=DEALECTRIC; checkout line "Elite 30 mini + 100W" | correct |
| 43 | name link /bluetti-elite-30-mini-100w-solar-kit | table | 200 | correct |
| 44 | R1500 + SF100 "$0.48/Wh (last listed price)" | table | 548 ÷ 1,152 = 0.476 | correct |
| 45 | "$548 (… last listed price)" | table | $548.00 | correct |
| 46 | "(sold out …)" | table | "Sold out" | correct |
| 47 | "($520.60) on iallpowers.com, 2026-12-16" | table | 548 × 0.95 = 520.60 (cannot be carted while sold out) | correct |
| 48 | link /go/allpowers-r1500-sf100-solar-kit | table, use table | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=<merchant_url, variant 44309884895385> | correct |
| 49 | name link /allpowers-r1500-sf100-solar-kit | table | 200 | correct |
| 50 | P1800 + SF200 "$0.62/Wh" | table | 638 ÷ 1,024 = 0.623 | correct |
| 51 | "$638" | table | $638.00 (P1800 + 1x SF200) | correct |
| 52 | "($606.10) on iallpowers.com, 2026-12-16" | table | 606.10 | correct |
| 53 | "$574.20 through this link / discount applied by the link; tested 2026-12-13" | table | 638 × 0.90 = 574.20 (code seen live on the 100 W kit) | correct |
| 54 | link /go/allpowers-p1800-sf200-solar-kit | table, use table | 302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=<merchant_url>; opens with "P1800 + 1x SF200" | correct |
| 55 | name link /allpowers-p1800-sf200-solar-kit | table | 200 | correct |
| 56 | "$478 on iallpowers.com ÷ 1,024 Wh = $0.47, a cent under the ALLPOWERS R1500 + 100 W kit at its last listed price" | differences | 0.467 vs 0.476 | correct |
| 57 | "at $430.20 through our link with code DEALECTRIC10 (…) it is $0.42" | differences | 0.420 | correct |
| 58 | "Elite 30 V2 + 100 W: $489.99 ÷ 288 Wh = $1.70" | differences | 1.701 | correct |
| 59 | "comes to $1.39/Wh ($399.99 ÷ 288 Wh)" | differences | 1.389 | correct |
| 60 | "and ships now (BLUETTI, read 2026-12-16)" (60 W kit) | differences | early January (Deep Gray) | wrong |
| 61 | "Anker C300X DC + 60 W: … (sold out at Anker SOLIX, read 2026-12-08)" | differences | "Sold Out" | correct |
| 62 | "comes to $1.49/Wh ($429.99 ÷ 288 Wh)" | differences | 1.493 | correct |
| 63 | "The kit ships in "early February 2027" … (BLUETTI, read 2026-12-13)" | differences | early-February | correct |
| 64 | "For $60 more, the BLUETTI Elite 30 V2 + 100 W kit" | differences | 489.99 − 429.99 = 60.00 | correct |
| 65 | "It ships on "Jan 29, 2027", when its 100 W solar panel is due (BLUETTI, read 2026-12-16)" | differences | January 29 | correct |
| 66 | "ALLPOWERS R1500 + 100 W: $548 when last listed ÷ 1,152 = $0.48 (sold out at ALLPOWERS, read 2026-12-16)" | differences | $548.00, sold out | correct |
| 67 | "ALLPOWERS P1800 + 200 W: $638 ÷ 1,024 = $0.62" | differences | 0.623 | correct |
| 68 | "The BLUETTI kit ships now (BLUETTI, read 2026-12-16)." | solar refill paragraph | early January (Deep Gray) | wrong |
| 69 | "The BLUETTI Elite 30 mini + 100 W kit … ships in "early February 2027"" | solar refill paragraph | early-February | correct |
| 70 | P1800 + 100 W "($478 on iallpowers.com, $454.10 …, $430.20 through this link with code DEALECTRIC10 …" | use table | all three hold | correct |
| 71 | "delivered in December" / "under $500 at ALLPOWERS's own price" | use table | ships now; $478.00 | correct |
| 72 | Elite 30 V2 + 100 W "ships on "Jan 29, 2027" …" | use table | January 29 | correct |
| 73 | Elite 30 V2 + 60 W "($399.99 on bluettipower.com (read 2026-12-12), $380 through our link with code DEALECTRIC …" | use table | US$399.99 / $380.00 | correct |
| 74 | "Costs $90 less than the Elite 30 V2 + 100 W kit" | use table | 489.99 − 399.99 = 90.00 | correct |
| 75 | "The 60 W kit ships now (BLUETTI, read 2026-12-16)." | use table | early January (Deep Gray) | wrong |
| 76 | "The 100 W kit ships on "Jan 29, 2027" … (read 2026-12-16)" | use table | January 29 | correct |
| 77 | "Sold out at Anker SOLIX (read 2026-12-08); last listed at $349.99" | use table | sold out (price: see row 35) | correct |
| 78 | R1500 "(sold out at ALLPOWERS, read 2026-12-16; last listed at $548 on iallpowers.com, $520.60 …, $493.20 through this link before it sold out" | use table | sold out; $548.00; 548 × 0.90 = 493.20 | correct |
| 79 | "Last listed at $548 … or $520.60 …, so at those prices it was under $500 only through the link" | use table | 493.20 < 500 < 520.60 | correct |
| 80 | "ALLPOWERS lists the kit as sold out (read 2026-12-16); until it is back, the ALLPOWERS P1800 + 100 W kit, $478 on iallpowers.com (read 2026-12-08)" | use table | sold out; $478.00 | correct |
| 81 | P1800 + 200 W "($638 on iallpowers.com, $606.10 …, $574.20 through this link" | use table | hold | correct |
| 82 | "Costs $638 … or $606.10 …: over $500 either way" | use table | hold | correct |
| 83 | "It ships now: ALLPOWERS lists the kit with no pre-order notice and local delivery in 3–5 days (read 2026-12-03)" | use table | same today | correct |
| 84 | Jackery "kit with the 40 W panel costs $419 ($1.45 per Wh, read 2026-12-03)" | not recommended | $419.00; 419 ÷ 288 = 1.455 | correct |
| 85 | "Jackery's store takes orders for the kit again, while the station alone ($299) is sold out" | not recommended | kit available; station $299.00 sold out | correct |
| 86 | "BLUETTI's US store lists the EB3A as discontinued and out of stock (read 2026-12-03)" | not recommended | "(Discontinued)", unavailable | correct |
| 87 | "the Elite 30 V2 + 60 W at $399.99 on bluettipower.com (read 2026-12-12)" | not recommended | US$399.99 | correct |
| 88 | "It ships now (BLUETTI, read 2026-12-16)." | not recommended | early January (Deep Gray) | wrong |
| 89 | P1800 + 100 W "$478 …, $454.10 …, $430.20 through our link with code DEALECTRIC10 (ALLPOWERS, read 2026-12-08)" | sources | hold | correct |
| 90 | "Elite 30 V2 + 100 W kit: $489.99 (read 2026-12-03); ships on 'Jan 29, 2027' … (read 2026-12-16 …)" | sources | hold | correct |
| 91 | "Elite 30 V2 + 60 W kit: $399.99 (BLUETTI US, read 2026-12-03 …)" | sources | US$399.99 | correct |
| 92 | "ships now (BLUETTI US, read 2026-12-16)" | sources | early January (Deep Gray) | wrong |
| 93 | "Anker SOLIX C300X DC + 60 W: … sold out on 2026-12-08" | sources | sold out | correct |
| 94 | source link us.ankersolix.com/products/c300x-dc-portable-power-station-us | sources | lands on www.ankersolix.com/products/c300x-dc-portable-power-station-us, "404 Not Found - Anker SOLIX US" (01:41) | wrong |
| 95 | "BLUETTI Elite 30 mini + 100 W kit: $429.99 … ships in "early February 2027"" | sources | hold | correct |
| 96 | "Jackery Solar Generator 300 v2: kit with 40 W panel $419, available; station alone $299, sold out (read 2026-12-03)" | sources | hold | correct |
| 97 | "ALLPOWERS P1800 + 200 W kit: $638 … ships now …; the two pre-order lines … sit under $99.99 and $132 add-on items, not under the kit" | sources | hold, exactly | correct |
| 98 | "ALLPOWERS R1500 + SF100 100 W kit: $548 (regular price $1,028) … sold out on 2026-12-16" | sources | hold | correct |

### Findings
**6.1 wrong — the Elite 30 V2 + 60 W kit "ships now" (one fact, six places).** BLUETTI's kit page (https://www.bluettipower.com/products/elite-30-v2-60w-solar?variant=47636267729115, Deep Grey, the listing's only variant and the one the code is tested on) shows at the top "Deep Gray: Ships in early January" and "Light Gray: Ships on Dec. 28.", and under the US$399.99 price "The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST)." Read 01:28, 01:37 and 01:41 UTC. Only the other colours (the "Elite 30 V2 Blush Pink +60W" option, US$399.99) show no ship notice. The six quotes:
- short answer: "The BLUETTI Elite 30 V2 + 60 W kit ships now (BLUETTI, read 2026-12-16)."
- What the differences mean: "comes to $1.39/Wh ($399.99 ÷ 288 Wh) and ships now (BLUETTI, read 2026-12-16)"
- solar refill paragraph: "The BLUETTI kit ships now (BLUETTI, read 2026-12-16)."
- use table: "The 60 W kit ships now (BLUETTI, read 2026-12-16)."
- Not recommended: "It ships now (BLUETTI, read 2026-12-16)."
- sources: "ships now (BLUETTI US, read 2026-12-16)"

The table row "$399.99 on bluettipower.com, 2026-12-16" also lacks the pre-order note the two neighbouring BLUETTI rows carry. Fix, each place: "is a pre-order in Deep Gray: BLUETTI lists the Elite 30 V2 (Deep Gray) as shipping in "early January" and Light Gray on "Dec. 28"; the Blush Pink kit shows no ship notice (BLUETTI, read 2026-12-17)"; table row: "$399.99 (pre-order, ships early January 2027) on bluettipower.com, 2026-12-17".

**6.2 wrong — link /go/bluetti-elite-30-v2-60w-solar-kit (short answer, table row, use table).** The redirect is a 302 to Awin with store URL https://www.bluettipower.com/products/elite-30-v2-60w-solar, which matches offers.json. That URL, with no variant, opens with the buy box on "BLUETTI Elite 30 V2 Portable Power Station | 600W 288Wh (Blush Pink)", US$289.99, colour Pink: the station alone. "Elite 30 V2 Blush Pink +60W US$399.99" is an unselected option below it. Same in the agent's Chrome profile and in a fresh context (01:37, 01:38 UTC). The page says "$380 through this link"; a shopper who presses Buy Now there buys a $289.99 station with no panel. The other two BLUETTI links on this page open a cart with the right variant. Fix: point the link at https://www.bluettipower.com/cart/47636267729115:1?discount=DEALECTRIC (opens the kit at $380.00, tested 01:29 UTC) or at the product URL with ?variant=47636267729115.

**6.3 wrong — sources link.** Quote: "Anker SOLIX C300X DC + 60 W: $349.99 when last listed (2026-11-21), sold out on 2026-12-08; 300 W total output, no AC; LFP rated for 3,000 cycles (Anker SOLIX US, read 2026-11-13) — us.ankersolix.com". The link https://us.ankersolix.com/products/c300x-dc-portable-power-station-us lands on "404 Not Found - Anker SOLIX US" (01:41 UTC). Fix: link https://www.ankersolix.com/products/c300-dc?variant=49702164005194, the page the row's Buy link uses.

**6.4 could not verify — table row (Anker SOLIX C300X DC + 60 W).** Quote: "$349.99 (sold out; last listed price) on ankersolix.com, 2026-12-12". Sold out is right. The price cannot be read: the page shows "Sold Out / Notify Me" and no price (01:32 UTC). The store's product data (us.ankersolix.com/products/c300-dc.js) lists the "60W Solar Panel" variant 49702164005194 at $279.99 and the "Go Without Solar" variant at $349.99, both unavailable, which leaves open that $349.99 was read off the other variant. Fix: none until the kit is back in stock; then re-read the kit variant's price.

---

## 7. best-smartwatch-without-phone

| # | Claim | Where | Store value (read UTC) | Verdict |
|---|---|---|---|---|
| 1 | Pick "Apple Watch SE 3 GPS + Cellular, 40 mm, $229.99 on Amazon (checked 2026-12-15)" | header | $229.99, Shipper / Seller Amazon.com (01:34) | correct |
| 2 | link amazon.com/dp/B0HJB73N19 | header, table, use table | landed ASIN B0HJB73N19, "Apple Watch SE 3 GPS + Cellular 40mm Smartwatch \| Starlight Aluminum Case, Sand Sport Band - S/M" | correct |
| 3 | "is in stock at $229.99 on Amazon (checked 2026-12-16)" — price | short answer | $229.99 | correct |
| 4 | same — stock | short answer | "Available to ship in 1-2 days", delivery Dec 26 – Jan 3 | correct |
| 5 | Apple row "$229.99 on Amazon (checked 2026-12-15)" | table | $229.99 | correct |
| 6 | name link /apple-watch-se-3-gps-cellular-40mm | table | 200 | correct |
| 7 | Galaxy Watch8 row "$279.99 on Amazon (checked 2026-12-15)" | table | $279.99, Amazon.com (01:34) | correct |
| 8 | link amazon.com/dp/B0F7PX6RSB | table, use table | landed ASIN B0F7PX6RSB, "Samsung Galaxy Watch 8 40mm LTE Smartwatch … Graphite [US Version…]" | correct |
| 9 | name link /samsung-galaxy-watch-8-40mm-lte | table | 200 | correct |
| 10 | TickTalk 6 row "$144.99 on Amazon (checked 2026-12-15)" | table | $144.99, sold by MyTickTalk, ships from Amazon, In Stock (01:35) | correct |
| 11 | link amazon.com/dp/B0HCH3VMR4 | table, use table | landed ASIN B0HCH3VMR4, "TickTalk6 Kids SmartWatch…" | correct |
| 12 | name link /ticktalk-6-kids-smartwatch | table | 200 | correct |
| 13 | Pixel Watch 4 row "$354.48 on Amazon (checked 2026-12-15)" | table | $399.00, sold by Forged Standard, ships from Amazon; Amazon.com's own offer $399.99; no new offer under $399.00 (01:35–01:36) | wrong |
| 14 | link amazon.com/dp/B0FJWRJLXX | table, use table | landed ASIN B0FJWRJLXX, "Google Pixel Watch 4 (41mm) - Smartwatch - Obsidian Active Band - LTE" | correct |
| 15 | name link /google-pixel-watch-4-41mm-lte | table | 200 | correct |
| 16 | Amazfit row "$139.99 on us.amazfit.com, 2026-12-16" | table | $139.99 (was $169.99), Add to cart (01:33) | correct |
| 17 | link /go/amazfit-active-max | table, use table | 302 → us.amazfit.com/products/active-max = merchant_url; Active Max, one variant | correct |
| 18 | name link /amazfit-active-max | table | 200 | correct |
| 19 | "Plans start at $9.99 a month: 9.99 × 24 = $239.76 over two years" | differences | TickTalk FAQ: "Essential — $9.99/month"; 9.99 × 24 = 239.76 (01:36) | correct |
| 20 | "Apple Watch SE 3 GPS + Cellular, in stock at $229.99 on Amazon (checked 2026-12-16)" | use table | $229.99, available | correct |
| 21 | "Amazfit Active Max, $139.99 at Amazfit (read 2026-12-16)" | use table | $139.99 | correct |
| 22 | "Amazfit Active Max: $139.99 (read 2026-12-16)" | sources | $139.99 | correct |
| 23 | "TickTalk Wireless plan from $9.99/month" | sources | $9.99/month | correct |

### Findings
**7.1 wrong — table row (Google Pixel Watch 4, 41 mm, LTE).** Quote: "$354.48 on Amazon (checked 2026-12-15)". https://www.amazon.com/dp/B0FJWRJLXX ("Google Pixel Watch 4 (41mm) - Smartwatch - Obsidian Active Band - LTE") shows $399.00, list $449.99, ships from Amazon, sold by Forged Standard, "Only 15 left in stock"; the other new offers are $399.99 (Amazon.com, BT Supply Co, Northwind Studio) and $400.00 (Re-Com). Read 01:35–01:36 UTC; the page's figure is dated 2026-12-15. Fix: "$399.00 on Amazon (checked 2026-12-17)".

---

## Per-page totals

| Page | Checked | Correct | Wrong | Inconsistent | Could not verify | Pick problem |
|---|---|---|---|---|---|---|
| ddpai-n2-front-hardwire-kit | 9 | 8 | 0 | 1 | 0 | 0 |
| best-3d-scanner-for-reverse-engineering | 34 | 30 | 3 | 1 | 0 | 1 |
| soundcore-sleep-earbuds-4 | 6 | 5 | 0 | 1 | 0 | 0 |
| bluetti-2-fridgepower-2-bc200 | 9 | 9 | 0 | 0 | 0 | 0 |
| samsung-galaxy-tab-s10-fe-13-1-inch-256gb-amazon | 5 | 4 | 1 | 0 | 0 | 0 |
| best-solar-generator-kit-under-500 | 98 | 89 | 8 | 0 | 1 | 0 |
| best-smartwatch-without-phone | 23 | 22 | 1 | 0 | 0 | 0 |
| **Total** | **184** | **167** | **13** | **3** | **1** | **1** |

Six of the 13 wrong claims are one fact (the 60 W kit's ship date, finding 6.1) and two more are one fact (the QUICKSURFACE price, 2.2 and 2.3): 7 distinct wrong facts.

```json
{
 "pages": [
  {
   "page": "ddpai-n2-front-hardwire-kit",
   "checked": 9,
   "correct": 8,
   "wrong": 0,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "best-3d-scanner-for-reverse-engineering",
   "checked": 34,
   "correct": 30,
   "wrong": 3,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 1
  },
  {
   "page": "soundcore-sleep-earbuds-4",
   "checked": 6,
   "correct": 5,
   "wrong": 0,
   "inconsistent": 1,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "bluetti-2-fridgepower-2-bc200",
   "checked": 9,
   "correct": 9,
   "wrong": 0,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "samsung-galaxy-tab-s10-fe-13-1-inch-256gb-amazon",
   "checked": 5,
   "correct": 4,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "checked": 98,
   "correct": 89,
   "wrong": 8,
   "inconsistent": 0,
   "cnv": 1,
   "pick": 0
  },
  {
   "page": "best-smartwatch-without-phone",
   "checked": 23,
   "correct": 22,
   "wrong": 1,
   "inconsistent": 0,
   "cnv": 0,
   "pick": 0
  }
 ],
 "findings": [
  {
   "page": "ddpai-n2-front-hardwire-kit",
   "verdict": "inconsistent",
   "where": "caveats",
   "quote": "Warranty and returns terms were not read; fill these from DDPAI's policy page before publishing.",
   "store": "The same page states both (\"Warranty: 1-year limited warranty on dash cams bought from the DDPAI store; accessories 3 months\", \"Returns: Returns are set up by email with DDPAI\"); DDPAI's product page shows \"1-Year Warranty & Easy Replacement\" and \"30-Day Money-Back Guarantee\". https://www.ddpai.com/en-us/products/n2-2k-dash-cam?variant=50972026896671",
   "read_utc": "01:19",
   "fix": "Delete the caveat."
  },
  {
   "page": "best-3d-scanner-for-reverse-engineering",
   "verdict": "inconsistent",
   "where": "table row, SHINING 3D FreeScan UE Pro2 (price cell and both links)",
   "quote": "Quote only (Top3DShop; in stock, read 2026-12-08)",
   "store": "The row's links go to go3dpro.com, which lists \"FreeScan UE Pro2 | Wireless Laser Handheld 3D Scanner\" at $24,999.00 (original $32,999.00), USD, in stock, Add to cart: https://www.go3dpro.com/freescan-ue-pro2.html. Top3DShop still says In Stock, Request a quote, lead time 2-3 weeks: https://top3dshop.com/product/shining3d-freescan-ue-pro2-3d-scanner",
   "read_utc": "01:21",
   "fix": "$24,999 on go3dpro.com (list $32,999; in stock, read 2026-12-17)"
  },
  {
   "page": "best-3d-scanner-for-reverse-engineering",
   "verdict": "wrong",
   "where": "prose, scan-to-CAD paragraph",
   "quote": "Creality sells QUICKSURFACE Lite as a 540-dollar one-year add-on to the Raptor.",
   "store": "Creality store, CR-Scan Raptor page, add-on \"QUICKSURFACE Lite (1-Year)\": $486.00, with $540.00 struck through. https://store.creality.com/products/cr-scan-raptor-3d-scanner",
   "read_utc": "01:21",
   "fix": "Creality sells QUICKSURFACE Lite as a one-year add-on to the Raptor for $486 (regular $540, read 2026-12-17)."
  },
  {
   "page": "best-3d-scanner-for-reverse-engineering",
   "verdict": "wrong",
   "where": "sources",
   "quote": "QUICKSURFACE Lite 1-year $540 add-on (read 2026-11-08)",
   "store": "Creality store: $486.00, $540.00 struck through. https://store.creality.com/products/cr-scan-raptor-3d-scanner (page figure dated 2026-11-08)",
   "read_utc": "01:21",
   "fix": "QUICKSURFACE Lite 1-year add-on $486, regular $540 (read 2026-12-17)"
  },
  {
   "page": "best-3d-scanner-for-reverse-engineering",
   "verdict": "wrong",
   "where": "sources",
   "quote": "MetroX series from $749 on Revopoint's store (read 2026-11-08)",
   "store": "Revopoint US: cheapest variant on the listing is MetroX Standard Edition $999.00 (sold out); cheapest that can be ordered is MetroX Pro Standard Edition $1,088.00. https://www.revopoint3d.com/products/3d-laser-scanner-metrox (page figure dated 2026-11-08)",
   "read_utc": "01:19",
   "fix": "MetroX series from $999 on Revopoint's store (MetroX Standard Edition, sold out; MetroX Pro from $1,088; read 2026-12-17)"
  },
  {
   "page": "best-3d-scanner-for-reverse-engineering",
   "verdict": "pick",
   "where": "header Pick line vs short answer",
   "quote": "Pick: Revopoint MetroX Pro: $1,088 on revopoint3d.com",
   "store": "The short answer names another product as best: \"The best 3D scanner for reverse engineering is the SHINING 3D FreeScan UE Pro2\"; the MetroX Pro is its budget choice. Both can be ordered (MetroX Pro in stock at Revopoint; UE Pro2 in stock at go3dpro.com).",
   "read_utc": "01:21",
   "fix": "Budget pick: Revopoint MetroX Pro: $1,088 on revopoint3d.com (or name the FreeScan UE Pro2 first in the header)."
  },
  {
   "page": "soundcore-sleep-earbuds-4",
   "verdict": "inconsistent",
   "where": "Who it's for",
   "quote": "Best of these four for streaming over Bluetooth with ANC on for a rated eight hours.",
   "store": "The product page lists no four products for \"these four\" to point at. Store facts on the page hold: $229.99, Moonlit White, in stock. https://www.soundcore.com/products/d1303-sleep-earbuds-4-noise-cancelling-earbuds-for-sleeping?variant=48817476010174",
   "read_utc": "01:24",
   "fix": "For streaming over Bluetooth with ANC on: rated about 8 hours (Soundcore)."
  },
  {
   "page": "samsung-galaxy-tab-s10-fe-13-1-inch-256gb-amazon",
   "verdict": "wrong",
   "where": "Who it's for",
   "quote": "can pay about $120 more for double the storage",
   "store": "Amazon: 128 GB Silver FE+ (B0DVZWJL91, \"Samsung Galaxy Tab S10 FE+ 13.1” 128GB WiFi Android Tablet Silver\") $509.99, seller Amazon Now; this 256 GB (B0DVZQTR47) $619.99, Amazon.com: $110.00 apart. $120 is the gap between the list prices ($699.99, $819.99). https://www.amazon.com/dp/B0DVZWJL91",
   "read_utc": "01:34",
   "fix": "can pay about $110 more on Amazon for double the storage (128 GB $509.99, 256 GB $619.99, checked 2026-12-17)"
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "wrong",
   "where": "short answer",
   "quote": "The BLUETTI Elite 30 V2 + 60 W kit ships now (BLUETTI, read 2026-12-16).",
   "store": "BLUETTI kit page, Deep Grey variant 47636267729115: \"Deep Gray: Ships in early January\", \"Light Gray: Ships on Dec. 28.\", and under US$399.99 \"The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST).\"; only the Blush Pink +60W option shows no ship notice. https://www.bluettipower.com/products/elite-30-v2-60w-solar?variant=47636267729115",
   "read_utc": "01:41",
   "fix": "The BLUETTI Elite 30 V2 + 60 W kit is a pre-order in Deep Gray: BLUETTI lists the Elite 30 V2 (Deep Gray) as shipping in \"early January\" and Light Gray on \"Dec. 28\"; the Blush Pink kit shows no ship notice (BLUETTI, read 2026-12-17)."
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "wrong",
   "where": "What the differences mean, cost per Wh paragraph",
   "quote": "comes to $1.39/Wh ($399.99 ÷ 288 Wh) and ships now (BLUETTI, read 2026-12-16)",
   "store": "BLUETTI kit page, Deep Grey variant 47636267729115: \"Deep Gray: Ships in early January\", \"Light Gray: Ships on Dec. 28.\", and under US$399.99 \"The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST).\"; only the Blush Pink +60W option shows no ship notice. https://www.bluettipower.com/products/elite-30-v2-60w-solar?variant=47636267729115",
   "read_utc": "01:41",
   "fix": "comes to $1.39/Wh ($399.99 ÷ 288 Wh) and is a pre-order in Deep Gray: BLUETTI lists the Elite 30 V2 (Deep Gray) as shipping in \"early January\" and Light Gray on \"Dec. 28\"; the Blush Pink kit shows no ship notice (BLUETTI, read 2026-12-17)"
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "wrong",
   "where": "What the differences mean, solar refill paragraph",
   "quote": "The BLUETTI kit ships now (BLUETTI, read 2026-12-16).",
   "store": "BLUETTI kit page, Deep Grey variant 47636267729115: \"Deep Gray: Ships in early January\", \"Light Gray: Ships on Dec. 28.\", and under US$399.99 \"The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST).\"; only the Blush Pink +60W option shows no ship notice. https://www.bluettipower.com/products/elite-30-v2-60w-solar?variant=47636267729115",
   "read_utc": "01:41",
   "fix": "The BLUETTI kit is a pre-order in Deep Gray: BLUETTI lists the Elite 30 V2 (Deep Gray) as shipping in \"early January\" and Light Gray on \"Dec. 28\"; the Blush Pink kit shows no ship notice (BLUETTI, read 2026-12-17)."
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "wrong",
   "where": "use table, row \"Same station, mostly wall or car charging\"",
   "quote": "The 60 W kit ships now (BLUETTI, read 2026-12-16).",
   "store": "BLUETTI kit page, Deep Grey variant 47636267729115: \"Deep Gray: Ships in early January\", \"Light Gray: Ships on Dec. 28.\", and under US$399.99 \"The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST).\"; only the Blush Pink +60W option shows no ship notice. https://www.bluettipower.com/products/elite-30-v2-60w-solar?variant=47636267729115",
   "read_utc": "01:41",
   "fix": "The 60 W kit is a pre-order in Deep Gray: BLUETTI lists the Elite 30 V2 (Deep Gray) as shipping in \"early January\" and Light Gray on \"Dec. 28\"; the Blush Pink kit shows no ship notice (BLUETTI, read 2026-12-17)."
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "wrong",
   "where": "Not recommended, BLUETTI EB3A + 100 W",
   "quote": "It ships now (BLUETTI, read 2026-12-16).",
   "store": "BLUETTI kit page, Deep Grey variant 47636267729115: \"Deep Gray: Ships in early January\", \"Light Gray: Ships on Dec. 28.\", and under US$399.99 \"The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST).\"; only the Blush Pink +60W option shows no ship notice. https://www.bluettipower.com/products/elite-30-v2-60w-solar?variant=47636267729115",
   "read_utc": "01:41",
   "fix": "It is a pre-order in Deep Gray: BLUETTI lists the Elite 30 V2 (Deep Gray) as shipping in \"early January\" and Light Gray on \"Dec. 28\"; the Blush Pink kit shows no ship notice (BLUETTI, read 2026-12-17)."
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "wrong",
   "where": "sources, Elite 30 V2 + 60 W kit",
   "quote": "ships now (BLUETTI US, read 2026-12-16)",
   "store": "BLUETTI kit page, Deep Grey variant 47636267729115: \"Deep Gray: Ships in early January\", \"Light Gray: Ships on Dec. 28.\", and under US$399.99 \"The Elite 30 V2 (Deep Gray) is expected to ship in early January for orders placed on or after Nov. 18 (PST).\"; only the Blush Pink +60W option shows no ship notice. https://www.bluettipower.com/products/elite-30-v2-60w-solar?variant=47636267729115",
   "read_utc": "01:41",
   "fix": "pre-order in Deep Gray, shipping in \"early January\"; Light Gray on \"Dec. 28\"; no ship notice on Blush Pink (BLUETTI US, read 2026-12-17)"
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "wrong",
   "where": "link in short answer, table row and use table",
   "quote": "https://dealectric.com/go/bluetti-elite-30-v2-60w-solar-kit",
   "store": "302 to Awin with store URL https://www.bluettipower.com/products/elite-30-v2-60w-solar (matches offers.json). That URL opens with the buy box on \"BLUETTI Elite 30 V2 Portable Power Station | 600W 288Wh (Blush Pink)\", US$289.99, colour Pink: the station alone; \"Elite 30 V2 Blush Pink +60W US$399.99\" is an unselected option. Same in a fresh browser context.",
   "read_utc": "01:38",
   "fix": "Point the link at https://www.bluettipower.com/cart/47636267729115:1?discount=DEALECTRIC (opens the kit at $380.00) or at the product URL with ?variant=47636267729115."
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "wrong",
   "where": "sources link, Anker SOLIX C300X DC + 60 W",
   "quote": "Anker SOLIX C300X DC + 60 W: $349.99 when last listed (2026-11-21), sold out on 2026-12-08; 300 W total output, no AC; LFP rated for 3,000 cycles (Anker SOLIX US, read 2026-11-13)",
   "store": "The link https://us.ankersolix.com/products/c300x-dc-portable-power-station-us lands on https://www.ankersolix.com/products/c300x-dc-portable-power-station-us, \"404 Not Found - Anker SOLIX US\".",
   "read_utc": "01:41",
   "fix": "Link https://www.ankersolix.com/products/c300-dc?variant=49702164005194 instead."
  },
  {
   "page": "best-solar-generator-kit-under-500",
   "verdict": "cnv",
   "where": "table row, Anker SOLIX C300X DC + 60 W solar panel",
   "quote": "$349.99 (sold out; last listed price) on ankersolix.com, 2026-12-12",
   "store": "Sold out is right (\"Sold Out\", \"Notify Me\"). No price is shown, so the last listed price cannot be read. The store's product data lists the \"60W Solar Panel\" variant 49702164005194 at $279.99 and \"Go Without Solar\" at $349.99, both unavailable. https://www.ankersolix.com/products/c300-dc?variant=49702164005194",
   "read_utc": "01:32",
   "fix": "Keep until the kit is back in stock, then re-read the kit variant's own price (the store's data suggests $349.99 may be the other variant's)."
  },
  {
   "page": "best-smartwatch-without-phone",
   "verdict": "wrong",
   "where": "table row, Google Pixel Watch 4, 41 mm, LTE",
   "quote": "$354.48 on Amazon (checked 2026-12-15)",
   "store": "Amazon B0FJWRJLXX \"Google Pixel Watch 4 (41mm) - Smartwatch - Obsidian Active Band - LTE\": $399.00, list $449.99, ships from Amazon, sold by Forged Standard; other new offers $399.99 (Amazon.com) and up. https://www.amazon.com/dp/B0FJWRJLXX (page figure dated 2026-12-15)",
   "read_utc": "01:35",
   "fix": "$399.00 on Amazon (checked 2026-12-17)"
  }
 ]
}
```
