import json
OUT='/Users/jiayiyao/Desktop/dealectric/.claude/worktrees/storecheck-2026-12-18/growth/storecheck/2026-12-18/audit/a2-results.md'
C,W,I,N='correct','wrong','internally inconsistent','could not verify'
AMZ='https://www.amazon.com/dp/'
pages=[]
# each claim: (claim, where, store value, verdict)
P1=('best-smartwatch-without-phone',[
 ('Pick: Apple Watch SE 3 GPS + Cellular, 40 mm, $229.99 on Amazon (checked 2026-12-17)','header','$229.99, shipper/seller Amazon.com, Add to cart / Buy Now (B0HJB73N19, 19:03)',C),
 ('"in stock at $229.99 on Amazon (checked 2026-12-16)"','short answer','$229.99, orderable from Amazon.com',C),
 ('Apple Watch SE 3 row: $229.99 on Amazon (checked 2026-12-17)','table row','$229.99',C),
 ('Galaxy Watch8 40 mm LTE row: $279.99 on Amazon (checked 2026-12-17)','table row','B0F7PX6RSB (Graphite): featured offer Used - Very Good $218.44 (Evergreen Renew Tech LLC); not sold new by Amazon itself; new from $338.00 (Lake Shore Sells). $279.99 is the Silver sibling B0F7QB2WM7',W),
 ('TickTalk 6 row: $144.99 on Amazon (checked 2026-12-17)','table row','$144.99, In Stock, sold by MyTickTalk, ships from Amazon',C),
 ('Pixel Watch 4 41 mm LTE row: $392.49 on Amazon (checked 2026-12-17)','table row','$393.83 at 19:03 (Forged Standard), $393.79 at 19:37 (Northwind Studio); third-party sellers, ships from Amazon',W),
 ('Amazfit Active Max row: $139.99 on us.amazfit.com, 2026-12-18','table row','$139.99 (compare-at $169.99), in stock',C),
 ('TickTalk plans start at $9.99 a month: 9.99 x 24 = $239.76','prose','myticktalk.com FAQ: "U.S. plans start at $9.99/month"; arithmetic right',C),
 ('Use table: Apple Watch SE 3 "in stock at $229.99 on Amazon (checked 2026-12-16)"','use table','$229.99, orderable',C),
 ('Use table: Pixel Watch 4 "$392.49 on Amazon (checked 2026-12-18)"','use table','$393.79-$393.83',W),
 ('Use table: Amazfit Active Max, $139.99 at Amazfit (read 2026-12-16)','use table','$139.99',C),
 ('Sources: Amazfit Active Max: $139.99 (read 2026-12-16)','sources','$139.99',C),
 ('Sources: TickTalk Wireless plan from $9.99/month','sources','$9.99/month (Essential)',C),
 ('Link amazon.com/dp/B0HJB73N19 (Apple Watch SE 3)','header, table, use table','lands on "Apple Watch SE 3 GPS + Cellular 40mm Smartwatch", Starlight, same ASIN',C),
 ('Link amazon.com/dp/B0F7PX6RSB (Galaxy Watch8 40 mm LTE)','table, use table','lands on "Samsung Galaxy Watch 8 40mm LTE ... Graphite", same ASIN; orderable (used, or new from third parties). Price claim judged separately',C),
 ('Link amazon.com/dp/B0HCH3VMR4 (TickTalk 6)','table, use table','lands on "TickTalk6 Kids SmartWatch", same ASIN',C),
 ('Link amazon.com/dp/B0FJWRJLXX (Pixel Watch 4 41 mm LTE)','table, use table','lands on "Google Pixel Watch 4 (41mm) ... Obsidian Active Band - LTE", same ASIN',C),
 ('Link /go/amazfit-active-max','table, use table','302 -> CJ link -> us.amazfit.com/products/active-max = offers.json merchant_url; right product',C),
 ('Name link /apple-watch-se-3-gps-cellular-40mm','table','200, "Apple Watch SE 3 GPS + Cellular, 40 mm"',C),
 ('Name link /samsung-galaxy-watch-8-40mm-lte','table','200, "Samsung Galaxy Watch 8, 40 mm, LTE"',C),
 ('Name link /ticktalk-6-kids-smartwatch','table','200, "TickTalk 6 Kids GPS Smartwatch..."',C),
 ('Name link /google-pixel-watch-4-41mm-lte','table','200, "Google Pixel Watch 4, 41 mm, LTE"',C),
 ('Name link /amazfit-active-max','table','200, "Amazfit Active Max, 48.5 mm"',C),
])
P2=('silent-hall-effect-keyboard',[
 ('Pick: TK75HE V2 (Phoenix V3 silent): $84.99 on gamakay.com, $76.50 with code GK10 (tested 2026-12-19)','header','$84.99 (compare-at $109.99); checkout with GK10: "GK10 (-$8.49)", total $76.50 (ANSI / White / Phoenix V3, 18:56)',C),
 ('TK75HE V2, NS75 and TK75 TMR in stock on gamakay.com (2026-11-29)','short answer','all three available with Phoenix V3 (ANSI) today',C),
 ('Phoenix V3 switches on their own from $13.99','short answer','Phoenix V3 Switch $13.99 (compare-at $19.99), available',C),
 ('TK75HE V2 row: $84.99 on gamakay.com, 2026-12-18','table row','$84.99',C),
 ('TK75HE V2 row: $76.50 through this link, code GK10','table row','$76.50 in checkout',C),
 ('TK75HE V2 row: Phoenix V3 "same price as the Mercury V3 version"','table row','both $84.99 on every layout/colour',C),
 ('NS75 row: $69.99 on gamakay.com, 2026-12-18','table row','$69.99 (compare-at $99.99), Phoenix variant available',C),
 ('NS75 row: $63 through this link, code GK10','table row','10% with the rounding the store used on the TK75HE V2 (8.499 -> $8.49): $6.99 off = $63.00; code tested once, on the TK75HE V2',C),
 ('TK75 TMR row: $99.99 on gamakay.com, 2026-12-18','table row','$99.99 (compare-at $159.99), available',C),
 ('TK75 TMR row: $90 through this link, code GK10','table row','$9.99 off = $90.00 by the same rounding',C),
 ('Wooting 80HE row: "$249.99 at Wooting, in stock, ships Dec 29, 2026 (read 2026-12-13)"','table row','Configurator: $249.99; only ANSI / Zinc Alloy / White offered, labelled "Back-order": "1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available."',W),
 ('NuPhy Air75 HE row: $103.96 on Amazon (checked 2026-12-18)','table row','$103.96, In Stock, sold by NuPhy, ships from Amazon (B0DP42TFQL, 19:02)',C),
 ('Epomaker HE68 Lite row: $42.49 at Epomaker (read 2026-12-18)','table row','$42.49 (compare-at $49.99), ANSI / Black available',C),
 ('Phoenix V3 vs Mercury V3 price difference $0 (2026-11-21)','prose','both $84.99',C),
 ('"on 2026-12-04 the store still sells the TK75HE V2 at $84.99 (list $109.99), with no end date shown"; in stock','prose','$84.99, compare-at $109.99, no end date on the page, in stock',C),
 ('Price gaps: 84.99 - 69.99 = $15.00; 99.99 - 84.99 = $15.00','prose','prices hold; arithmetic right',C),
 ('"Wooting 80HE ($249.99 at Wooting, in stock, ships Dec 29, 2026, read 2026-12-13): 249.99 - 84.99 = $165.00 more"','prose','price and arithmetic right; store says back-order, expected at warehouse 29 Dec 2026',W),
 ('Epomaker HE68 Lite $42.49 at Epomaker, $42.50 less than the TK75HE V2','prose','$42.49; 84.99 - 42.49 = 42.50',C),
 ('"The earlier quote was $49.99 on Amazon (checked 2026-12-17)"','prose','Amazon B0F7R7QMZH "EPOMAKER HE68 Lite": $49.99, In Stock, sold by EPOMAKER (19:37)',C),
 ('GK10 passed on all three: $76.50 / $63.00 / $90.00; gaps $13.50 and $13.50','prose','$76.50 confirmed in checkout; the others follow by the same 10%; arithmetic right',C),
 ('Phoenix V3 switches from $13.99: 13.99 / 45 = $0.31; two packs $27.98','prose','$13.99; arithmetic right (45 per pack is HLPlanet\'s count, not checked)',C),
 ('Use table: TK75HE V2 $84.99 / $76.50 with GK10; in stock','use table','as above',C),
 ('Use table: NS75 $69.99 / $63 with GK10, "$15 less"; in stock','use table','as above',C),
 ('Use table: TK75 TMR $99.99 / $90 with GK10; in stock','use table','as above',C),
 ('Use table: Wooting 80HE "in stock at Wooting for $249.99, ships Dec 29, 2026 (read 2026-12-13)"','use table','back-order, expected at warehouse 29 Dec 2026',W),
 ('Superlative: Epomaker HE68 Lite "Lowest price" / "the lowest-priced board here"','use table, not recommended','$42.49 is the lowest of the six rows; no cheaper Hall effect board named on the page',C),
 ('Gamakay "Hall Effect v1" switches from $3.99','not recommended','10 Pcs $3.99; Phoenix available, Mercury sold out',C),
 ('Sources: TK75HE V2 $84.99 (list $109.99), in stock, both versions same price','sources','holds',C),
 ('Sources: NS75 $69.99 (list $99.99), in stock','sources','holds',C),
 ('Sources: TK75 TMR $99.99 (list $159.99), in stock','sources','holds',C),
 ('Sources: Hall Effect V3 switches from $13.99','sources','holds',C),
 ('Sources: "Wooting 80HE store listing: $249.99, in stock, ships Dec 29, 2026 (read 2026-12-13)"','sources','back-order, expected at warehouse 29 Dec 2026',W),
 ('Sources: Epomaker $42.49 (read 2026-12-18); earlier $49.99 on Amazon','sources','holds',C),
 ('Sources: NuPhy $103.96 on Amazon (checked 2026-12-16)','sources','$103.96',C),
 ('Sources: NuPhy "$110.46 at NuPhy after the cart applies Holiday Sale 2026 - Auto Discount 15% OFF"','sources','nuphy.com shows $129.95 with "SAVE $19 - Holiday Sale - Discount automatically applied" (15% of 129.95 = $19.49 -> $110.46), but the headless store would not put the item in a cart from a background tab, so the cart total was not read to the cent',N),
 ('Sources: NuPhy $129.95 store price (read 2026-12-12)','sources','$129.95, InStock',C),
 ('Sources: Gamakay Hall Effect v1 switches from $3.99','sources','holds',C),
 ('Link /go/gamakay-tk75he-v2','header, table, use table','302 -> Awin -> gamakay.com TK75HE V2 page = merchant_url. Opens on ISO DE / White / Phoenix V3 (same price); a US buyer has to pick ANSI',C),
 ('Link /go/gamakay-ns75','table, use table','302 -> Awin -> NS75 page = merchant_url (opens on Outemu White Jade; the row says to choose Phoenix V3)',C),
 ('Link /go/gamakay-tk75-tmr','table, use table','302 -> Awin -> TK75 TMR page = merchant_url',C),
 ('Link wooting.io/wooting-80he (name link and "Wooting\'s page")','table','Wooting 80HE product page, $249.99; banner "The Wooting 80HE has a successor! See the Wooting 80HE+"',C),
 ('Name link nuphy.com/products/nuphy-air75-he-... on a row that quotes the Amazon price','table','right product on NuPhy\'s store ($129.95, 15% taken off automatically), while the row\'s only price is "$103.96 on Amazon"',I),
 ('Link amazon.com/dp/B0DP42TFQL (NuPhy Air75 HE)','table','lands on "nuphy Air75 HE ... (Magnetic Jade Switch)", same ASIN',C),
 ('Link epomaker.com/products/epomaker-he68-lite?variant=48624030023988','table','HE68 Lite, ANSI / Black / Clear Mag, $42.49',C),
 ('Name link /gamakay-tk75he-v2','table','200, right product',C),
 ('Name link /gamakay-ns75','table','200, right product',C),
 ('Name link /gamakay-tk75-tmr','table','200, right product',C),
])
P3=('natures-generator-l6000-power-pod-4x440w',[
 ('"in stock at Nature\'s Generator\'s US store for $6,199.99 on 2026-12-13"','summary','variant "L6000 + Power Pod + 4x 440W Rigid Bifacial Panel": $6,199.99 (compare-at $6,939.94), available (19:06)',C),
 ('"$5,890.00 through our link with code DEALECTRIC5, which took $309.99 off"','summary','checkout: "DEALECTRIC5 (-$309.99)", $6,199.99 -> $5,890.00',C),
 ('"Saving on this product: $309.99. Store price $6,199.99, verified 2026-12-18; $5,890 after the code"','code block','same',C),
 ('Code terms: 5% off ...; "Expires 2027-12-31"; exclusive to Dealectric','code block','5% confirmed on this product; the store shows no expiry date or issue terms for the code',N),
 ('"took $309.99 off this product at $6,249.98, its price that day; $309.99 is the same terms worked out on the current $6,199.99"','code block','5% of $6,249.98 is $312.50, not $309.99; $309.99 is 5% of $6,199.99, the price the page itself gives for 12-13 and 12-18 and the store shows today',I),
 ('"Checked 2026-12-18 ...: ships now (no pre-order label or ship date on the page)"','caveats','no pre-order label, ship date or back-order note anywhere in the page text; Add to cart live',C),
 ('"Nature\'s Generator: Holiday Deals, no end date given: Save Up to 25% (on now)"','store sales line','linked page: "Holiday Sale - December 8-22, 2026", up to 25% off',W),
 ('Link /go/natures-generator-l6000-power-pod-4x440w','buy line and button','302 -> Awin -> naturesgenerator.com/products/lithium-6000-solar-generator?variant=44251158970403 = merchant_url; the variant is this kit',C),
])
P4=('creality-otter-lite-k2-plus-combo',[
 ('"At Creality\'s own prices on 2026-12-04 the two cost $100 less bought separately"','summary','today: Otter Lite $607.00 + K2 Plus (Without CFS) $899.00 = $1,506 vs combo $1,606',C),
 ('"the listing\'s K1 Max option is the one that saves money"','summary','K1 Max combo $1,054.20 vs $607 + $649 = $1,256; K1C 2025 combo $1,228 vs $607 + $499; K2 Plus Combo $1,806 vs $607 + $1,099',C),
 ('Code CREAFF5-US: $80.30 off; store price $1,606 (list $2,208); $1,525.70 after','code block','$1,606.00 / $2,208.00; checkout: "Order discount CREAFF5-US - $80.30" on this variant (19:13)',C),
 ('Other options: K1 Max ($1,054.20), K1C 2025 ($1,228), K2 Plus Combo with CFS ($1,806), or Otter Lite Basic','spec row','listing variants priced $1,054.20, $1,228.00 and $1,806.00 (Otter Lite), plus four Otter Lite Basic variants',C),
 ('"$607 (Otter Lite) + $899 (K2 Plus without CFS) = $1,506 on 2026-12-04, $100 less than this combo"','spec row','$607.00 and $899.00 today',C),
 ('"$100 more than buying the Otter Lite ($607) and the K2 Plus ($899) separately"','caveats','holds',C),
 ('"The store\'s \'Save $602\' label is measured from list prices"','caveats','label "Save $602.00" = $2,208 - $1,606',C),
 ('"The store page opens on this K2 Plus option"','caveats','opens on Otter Lite + K2 Plus (Without CFS)',C),
 ('"Creality: Christmas Sale, no end date given: Don\'t Miss Our Biggest Christmas Deals! (on now)" linked to crealityfalcon.com/pages/christmas-sale','store sales line','the link is CrealityFalcon\'s store (laser engravers), not store.creality.com where this combo is sold; that page says "Our Christmas Sale runs from December 1 to December 31, 2026"',W),
 ('Link /go/creality-otter-lite-k2-plus-combo','buy line and button','302 -> CJ -> store.creality.com/products/otter-lite-3d-scanners-all-in-one-combo?variant=51915688477037 = merchant_url; right combo',C),
])
P5=('revopoint-metroy-ultra-standard',[
 ('Code SAS07: $30 off; store price $1,500, verified 2026-12-18; $1,470 after','code block','MetroY Ultra Standard Edition $1,500.00 (compare-at $1,899), In Stock; checkout: "SAS07 (-$30.00)", $1,470.00 (19:15)',C),
 ('"last passed 2026-12-19: the store accepted the code and took $30 off this product at $1,500"','code block','same today',C),
 ('Code terms: extra 2% on top of the Christmas sale (sale December 15-28, 2026); "Expires 2026-12-28"','code block','2% confirmed; Revopoint\'s sale page (pages/best-sales) shows no start or end date',N),
 ('Superlative: "tightest published volumetric formula under $2,000 and the largest scan volume of the Revopoint Metro scanners"','summary','no counterexample in offers.json (MetroY and MetroX Pro 0.02 + 0.04 mm/m; MetroX 1 m cube)',C),
 ('Link /go/revopoint-metroy-ultra-standard','buy line and button','302 -> Awin -> revopoint3d.com/products/metroy-ultra-metrology-solution = merchant_url; opens on the Standard Edition',C),
])
P6=('steelseries-discount-codes',[
 ('Arctis Nova 5X: $119.99','table row','$119.99 ("20% Off", MSRP $149.99), In Stock',C),
 ('Arctis Nova 5X: "no code applies", after code $119.99','table row','the store\'s banner code GIFT20 is accepted but the cart total stays $119.99',C),
 ('Arctis Nova 5X: "verified store price ... is $119.99"','prose','$119.99',C),
 ('Link /go/steelseries-arctis-nova-5x','table, prose','302 -> CJ -> steelseries.com/gaming-headsets/arctis-nova-5?color=black&primaryPlatform=xbox = merchant_url; Arctis Nova 5X Wireless, black',C),
 ('Arctis Nova Pro Omni: $399.99','table row','$399.99, In Stock',C),
 ('Arctis Nova Pro Omni: "no code applies", after code $399.99','table row','SteelSeries prints "Save 20% Off Sitewide | Code GIFT20" on every page (campaign ends 2026-12-20 06:00 UTC); in the cart GIFT20 took $80.00 off: $319.99',W),
 ('Arctis Nova Pro Omni: "verified store price ... is $399.99"','prose','$399.99',C),
 ('Link /go/steelseries-arctis-nova-pro-omni','table, prose','302 -> CJ -> steelseries.com/gaming-headsets/arctis-nova-pro-omni = merchant_url; right product',C),
 ('Arctis Nova Pro Wireless PC & PlayStation: $254.99','table row','$299.99 (white, wireless, PC|PS), In Stock; the page\'s own price data: $254.99 from 12-09 to 12-15, $299.99 since 12-16',W),
 ('Arctis Nova Pro Wireless PC & PlayStation: "no code applies", after code $254.99','table row','store $299.99; with GIFT20 the cart shows -$60.00 = $239.99 (until 2026-12-20 06:00 UTC)',W),
 ('"the verified store price of the SteelSeries Arctis Nova Pro Wireless Gaming Headset for PC & PlayStation is $254.99"','prose','$299.99',W),
 ('Link /go/steelseries-arctis-nova-pro-wireless-pc-ps','table, prose','302 -> CJ -> steelseries.com/gaming-headsets/arctis-nova-pro?connectivityType=wireless&color=white&primaryPlatform=pc%2Fps = merchant_url; right product and configuration',C),
 ('Apex Pro Gen 3 Full Size Wired: $161.99','table row','$161.99 ("38% Off", MSRP $259.99), In Stock',C),
 ('Apex Pro Gen 3: "no code applies", after code $161.99','table row','GIFT20 replaces the 38% sale with 20% off MSRP ($207.99), so no code lowers $161.99',C),
 ('Apex Pro Gen 3: "verified store price ... is $161.99"','prose','$161.99',C),
 ('Link /go/steelseries-apex-pro-gen-3-full-size-wired','table, prose','302 -> CJ -> steelseries.com/gaming-keyboards/apex-pro-gen-3?keyboardSize=fullSize&connectivityType=wired&keyboardLanguage=english&color=black = merchant_url; right configuration',C),
 ('Name link /steelseries-arctis-nova-5x','table','200, right product',C),
 ('Name link /steelseries-arctis-nova-pro-omni','table','200, right product',C),
 ('Name link /steelseries-arctis-nova-pro-wireless-pc-ps','table','200, right product',C),
 ('Name link /steelseries-apex-pro-gen-3-full-size-wired','table','200, right product',C),
])
P7=('best-build-plate-for-pla',[
 ('Pick: BIQU Panda CryoGrip Pro Frostbite, 257 x 257 mm: $29.99 on biqu.equipment (checked 2026-12-18)','header','Blue / Frostbite / 256mm*256mm: $29.99 (compare-at $42.99), available (19:22)',C),
 ('Frostbite 257 mm row: $29.99 on biqu.equipment, 2026-12-18','table row','$29.99',C),
 ('Glacier 257 mm row: $22.99 on biqu.equipment, 2026-12-18','table row','$22.99 (compare-at $32.99), available',C),
 ('Frostbite 180 mm row: $23.99 on biqu.equipment, 2026-12-18','table row','$23.99 (compare-at $33.93), available',C),
 ('Prusa Smooth PEI row: $34.99 (maker, 2026-12-13)','table row','$34.99 in the buy box and in the cart, ship to United States / USD, In stock',C),
 ('Prusa Satin row: $46.99 (maker, 2026-12-13)','table row','$46.99 in the buy box, In stock',C),
 ('Prusa Textured row: $39.99 (maker, 2026-12-13)','table row','$39.99 in the buy box, In stock',C),
 ('"BIQU: Christmas Sale, no end date given: 50% OFF + Free Gifts & Mystery Boxes (on now)"','store sales line','linked page: "End on Dec 31, 2026 (UTC+8)"; "The Christmas Sale runs from December 8, 2026 ... to December 31, 2026, at 23:59 (UTC+8)"; headline "Up to 50% Off"',W),
 ('Prusa sheet prices: Textured $5.00 more, Satin $12.00 more than Smooth','prose','39.99 - 34.99 and 46.99 - 34.99; prices hold',C),
 ('Glacier $22.99, "down from a $32.99 list price", about $11.50 per side','prose','holds',C),
 ('Frostbite $29.99, about $15.00 per side','prose','holds',C),
 ('Prusa Smooth PEI $34.99, about $17.50 per side','prose','holds',C),
 ('Superlative: "Of the three, the Glacier costs the least per side, and the Frostbite costs $2.50 less per side than the Prusa Smooth PEI sheet"','prose','11.50 < 15.00 < 17.50; difference $2.50',C),
 ('Use table: BIQU Frostbite 257 mm, $29.99 (read 2026-12-13)','use table','$29.99',C),
 ('Use table: BIQU Frostbite 180 mm, $23.99, list price $33.93','use table','$23.99 / $33.93',C),
 ('Use table: BIQU Glacier 257 mm, $22.99 (list $32.99)','use table','$22.99 / $32.99',C),
 ('Sources: Frostbite 257 mm $29.99, Glacier 257 mm $22.99 (list $32.99), Frostbite 180 mm $23.99, list $33.93','sources','holds',C),
 ('Sources: Prusa Smooth PEI sheet $34.99','sources','holds',C),
 ('Sources: Prusa Textured sheet $39.99','sources','holds',C),
 ('Sources: Prusa Satin sheet $46.99','sources','holds',C),
 ('Link /go/biqu-panda-cryogrip-pro-frostbite-256','header, table, prose, use table','302 -> Awin -> biqu.equipment ...cryogrip-pro?variant=41446028902498 = merchant_url; Blue / Frostbite / 256 mm',C),
 ('Link /go/biqu-panda-cryogrip-pro-glacier-256','table, prose, use table','302 -> Awin -> variant=41446028935266 = merchant_url; Blue / Glacier / 256 mm',C),
 ('Link /go/biqu-panda-cryogrip-pro-frostbite-a1-mini','table, use table','302 -> Awin -> variant=41574696157282 = merchant_url; Blue / Frostbite / 180 mm',C),
 ('Link prusa3d.com/product/smooth-pei-print-sheet/','table','Smooth PEI Print Sheet, US view',C),
 ('Link prusa3d.com/product/satin-powder-coated-print-sheet/','table','Satin Powder-coated Print Sheet',C),
 ('Link prusa3d.com/product/double-sided-textured-pei-powder-coated-spring-steel-sheet/','table','Textured Powder-coated Print Sheet',C),
 ('Name link /biqu-panda-cryogrip-pro-frostbite-256','table','200, right product',C),
 ('Name link /biqu-panda-cryogrip-pro-glacier-256','table','200, right product',C),
 ('Name link /biqu-panda-cryogrip-pro-frostbite-a1-mini','table','200, right product',C),
])
ALL=[P1,P2,P3,P4,P5,P6,P7]
F=[]
def f(page,verdict,where,quote,store,t,fix): F.append(dict(page=page,verdict=verdict,where=where,quote=quote,store=store,read_utc=t,fix=fix))
f(P1[0],'wrong','table row (Samsung Galaxy Watch8, 40 mm, LTE), Price cell','$279.99 on Amazon (checked 2026-12-17)',
  'https://www.amazon.com/dp/B0F7PX6RSB lands on "Samsung Galaxy Watch 8 40mm LTE Smartwatch ... Graphite [US Version, Amazon Exclusive 2Yr Warranty]". Featured offer: Used - Very Good $218.44, sold by Evergreen Renew Tech LLC. Not sold new by Amazon itself; new from $338.00 (Lake Shore Sells, ships from Amazon). $279.99 new from Amazon.com is the Silver sibling, https://www.amazon.com/dp/B0F7QB2WM7 ("Available to ship in 1-2 days", delivery January 2-5).','19:04',
  'Either link the Silver listing and say "$279.99 on Amazon in Silver (checked 2026-12-19; ships in 1-2 days)", or keep the Graphite link and say "Graphite: not sold by Amazon itself; new from $338.00 (Lake Shore Sells), checked 2026-12-19".')
f(P1[0],'wrong','table row (Google Pixel Watch 4, 41 mm, LTE), Price cell','$392.49 on Amazon (checked 2026-12-17)',
  'https://www.amazon.com/dp/B0FJWRJLXX "Google Pixel Watch 4 (41mm) - Smartwatch - Obsidian Active Band - LTE": $393.83 at 19:03 (sold by Forged Standard), $393.79 at 19:37 (sold by Northwind Studio); ships from Amazon. Third-party sellers are repricing by cents.','19:37',
  '$393.79 on Amazon (checked 2026-12-19)')
f(P1[0],'wrong','use table, row "Adult leaving an Android phone at home"','Google Pixel Watch 4, 41 mm, LTE on the phone\'s carrier, $392.49 on Amazon (checked 2026-12-18)',
  'Same listing: $393.79 (Northwind Studio, ships from Amazon), In Stock. https://www.amazon.com/dp/B0FJWRJLXX','19:37',
  'Google Pixel Watch 4, 41 mm, LTE on the phone\'s carrier, $393.79 on Amazon (checked 2026-12-19)')
WOOT='https://wooting.io/configurator/wooting-80he: Prebuilt $249.99. The only style offered is ANSI / Zinc Alloy / White, labelled "Back-order": "1 item in back-order - Latest expected at warehouse on 29 Dec 2026. The order ships once all parts are available." (Batch NA-white-1.) The product page also carries "The Wooting 80HE has a successor! See the Wooting 80HE+".'
f(P2[0],'wrong','table row (Wooting 80HE), Price cell','$249.99 at Wooting, in stock, ships Dec 29, 2026 (read 2026-12-13)',WOOT,'18:58',
  '$249.99 at Wooting, on back-order: expected at Wooting\'s warehouse Dec 29, 2026 and ships after that (read 2026-12-19)')
f(P2[0],'wrong','prose, "Price gaps to the TK75HE V2"','Wooting 80HE ($249.99 at Wooting, in stock, ships Dec 29, 2026, read 2026-12-13)',WOOT,'18:58',
  'Wooting 80HE ($249.99 at Wooting, on back-order, expected at the warehouse Dec 29, 2026, read 2026-12-19)')
f(P2[0],'wrong','use table, row "Full 4.0 mm travel and Wooting\'s software, wired"','in stock at Wooting for $249.99, ships Dec 29, 2026 (read 2026-12-13)',WOOT,'18:58',
  'on back-order at Wooting for $249.99, expected at the warehouse Dec 29, 2026 (read 2026-12-19)')
f(P2[0],'wrong','sources','Wooting 80HE store listing: $249.99, in stock, ships Dec 29, 2026 (read 2026-12-13)',WOOT,'18:58',
  'Wooting 80HE store listing: $249.99, back-order, expected at warehouse 29 Dec 2026 (read 2026-12-19)')
f(P2[0],'inconsistent','table row (NuPhy Air75 HE): name link','NuPhy Air75 HE',
  'The name link goes to https://nuphy.com/products/nuphy-air75-he-magnetic-switch-gaming-keyboard (right product; $129.95 with "Holiday Sale - Discount automatically applied, SAVE $19"), while the row\'s only price is "$103.96 on Amazon" and its Buy link is Amazon (B0DP42TFQL, $103.96, sold by NuPhy).','19:02',
  'Point the name link at the Amazon listing the price comes from, or keep it and add NuPhy\'s own price to the cell ("$103.96 on Amazon; $129.95 at NuPhy before its automatic 15% holiday discount").')
f(P2[0],'cnv','sources (NuPhy Air75 HE line)','$110.46 at NuPhy after the cart applies "Holiday Sale 2026 - Auto Discount 15% OFF" (read 2026-12-18)',
  'nuphy.com shows $129.95 and "SAVE $19 - Holiday Sale - Discount automatically applied. Ends in 15 Days". 15% of 129.95 gives $110.46, but the cart total could not be read: the store is headless, its cart permalink and /cart/add.js return 404, and Add to Cart did nothing from a background tab.','19:01',
  'No change proposed; re-read the cart total when the store can be driven.')
f(P3[0],'inconsistent','code block, "Tested daily in Nature\'s Generator\'s cart" sentence','took $309.99 off this product at $6,249.98, its price that day; $309.99 is the same terms worked out on the current $6,199.99',
  'https://www.naturesgenerator.com/products/lithium-6000-solar-generator?variant=44251158970403 is $6,199.99; checkout shows "DEALECTRIC5 (-$309.99)", $5,890.00. 5% of $6,249.98 would be $312.50, so $309.99 cannot have come off a $6,249.98 product, and the page itself gives $6,199.99 for 12-13 and 12-18. The $49.99 gap may be the free protective cover the store says it adds at checkout (not confirmed: the cart link carried one line only).','19:06',
  'Tested daily in Nature\'s Generator\'s cart; last passed 2026-12-19: the store accepted the code and took $309.99 off this product at $6,199.99.')
f(P3[0],'wrong','store sales line under the code block','Holiday Deals, no end date given: Save Up to 25% (on now)',
  'https://naturesgenerator.com/pages/power-through-the-holidays-sale: "Holiday Sale - December 8-22, 2026", "Up to 25% Off on select Nature\'s Generator systems"; the sale countdown on the site reads 00:00:00:00.','19:07',
  'Holiday Sale, December 8-22, 2026: Save Up to 25% (on now)')
f(P3[0],'cnv','code block','Expires 2027-12-31. Exclusive to Dealectric: Nature\'s Generator issued it to Dealectric only.',
  'The store\'s checkout accepts the code and shows the amount only; it gives no expiry date and nothing on who the code was issued to.','19:06','No change proposed.')
f(P4[0],'wrong','store sales line under the code block','Creality: Christmas Sale, no end date given: Don\'t Miss Our Biggest Christmas Deals! (on now)',
  'The line links https://www.crealityfalcon.com/pages/christmas-sale, which is CrealityFalcon\'s store ("Christmas Sale - CrealityFalcon | US", laser engravers), not store.creality.com where this combo is sold. That page also gives dates: "Our Christmas Sale runs from December 1 to December 31, 2026". Creality\'s own store has https://store.creality.com/pages/christmas-sale ("Christmas 3D Printer Deals 2026 | Creality US").','19:14',
  'Creality: Christmas Sale (on now) linked to https://store.creality.com/pages/christmas-sale; drop the CrealityFalcon line from Creality printer and scanner pages.')
f(P5[0],'cnv','code block','Extra 2% off on top of Revopoint\'s Christmas sale prices (sale December 15-28, 2026). Expires 2026-12-28.',
  'The 2% is confirmed (SAS07 took $30.00 off $1,500.00). https://www.revopoint3d.com/pages/best-sales ("Scan the Magic of Christmas - Up to 35% OFF") shows no start or end date, so the sale window and the expiry could not be read at the store.','19:16','No change proposed.')
GIFT='SteelSeries prints "Save 20% Off Sitewide | Code GIFT20 | Terms Apply" on every page; "Campaign ends on 2026-12-20T06:00:00.000Z".'
f(P6[0],'wrong','table row (Arctis Nova Pro Omni), Code / After code cells','no code applies',
  GIFT+' In the cart GIFT20 was accepted on the Omni: "Discount - $80.00, Estimated Total $319.99 ... Success! Coupon has been applied to applicable items: Arctis Nova Pro Omni". https://steelseries.com/gaming-headsets/arctis-nova-pro-omni','19:33',
  'Until 2026-12-20 06:00 UTC: code GIFT20 (printed on SteelSeries\'s own site), saves $80.00, $319.99 after code. Once the campaign ends: no code applies, $399.99.')
f(P6[0],'wrong','table row (Arctis Nova Pro Wireless for PC & PlayStation), Price cell','$254.99',
  'https://steelseries.com/gaming-headsets/arctis-nova-pro?connectivityType=wireless&color=white&primaryPlatform=pc%2Fps shows $299.99 (MSRP), In Stock, and $299.99 in the cart. The page\'s own price data lists $254.99 for 2026-12-09 to 12-15 ("US Price Matching 1") and $299.99 from 2026-12-16, current.','19:34',
  '$299.99')
f(P6[0],'wrong','table row (Arctis Nova Pro Wireless for PC & PlayStation), Code / After code cells','no code applies',
  'Store price $299.99; '+GIFT+' With GIFT20 the cart shows "Discount - $60.00, Estimated Total $239.99". The page\'s after-code figure is $254.99.','19:35',
  'Until 2026-12-20 06:00 UTC: code GIFT20, saves $60.00, $239.99 after code. Afterwards: no code applies, $299.99.')
f(P6[0],'wrong','prose, "Product by product"','the verified store price of the SteelSeries Arctis Nova Pro Wireless Gaming Headset for PC & PlayStation is $254.99',
  '$299.99 on steelseries.com (white, wireless, PC|PS), since 2026-12-16.','19:34',
  'the verified store price of the SteelSeries Arctis Nova Pro Wireless Gaming Headset for PC & PlayStation is $299.99')
f(P7[0],'wrong','store sales line under the table','BIQU: Christmas Sale, no end date given: 50% OFF + Free Gifts & Mystery Boxes (on now)',
  'https://biqu.equipment/pages/2026-biqu-shining-go-sale: "End on Dec 31, 2026 (UTC+8)"; "The Christmas Sale runs from December 8, 2026, at 00:00 to December 31, 2026, at 23:59 (UTC+8)"; headline "5 Festive Gifts | Unwrap & Win New Gear | Up to 50% Off".','19:22',
  'BIQU: Christmas Sale, December 8-31, 2026 (UTC+8): Up to 50% Off + Free Gifts & Mystery Boxes (on now)')

L=[]
L.append('# Blind audit a2, live pages read 2026-12-19 18:54-19:39 UTC\n')
L.append('Auditor a2. Pages fetched from dealectric.com with curl at 18:54 UTC. Store reads in the agent Chrome (background tabs, US exit, United States / USD on every store). curl to the stores was not usable: every Shopify store answered 429 to this Mac\'s direct connection. /go/ links were asked for their redirect only, as the link-check bot; none was followed. Amazon listings were opened without the tag. Codes were tested in checkout with nothing entered; no order placed.\n')
L.append('Counting: one row per claim per place it appears on the page, and each distinct link once per page. Specs, review quotes, warranty and return terms were not checked.\n')
tot=[]
for slug,claims in ALL:
    n=dict(checked=len(claims),correct=sum(c[3]==C for c in claims),wrong=sum(c[3]==W for c in claims),inconsistent=sum(c[3]==I for c in claims),cnv=sum(c[3]==N for c in claims),pick=0)
    tot.append((slug,n))
    L.append(f'\n## {slug}\n')
    L.append(f'https://dealectric.com/{slug} : {n["checked"]} checked, {n["correct"]} correct, {n["wrong"]} wrong, {n["inconsistent"]} internally inconsistent, {n["cnv"]} could not verify, no pick problem.\n')
    L.append('| # | Claim | Where | Store value | Verdict |\n|---|---|---|---|---|')
    for i,c in enumerate(claims,1):
        L.append('| %d | %s | %s | %s | %s |'%(i,c[0].replace('|','/'),c[1],c[2].replace('|','/'),c[3]))
    fs=[x for x in F if x['page']==slug]
    L.append('\n### Findings\n' if fs else '\n### Findings\n\nNone.\n')
    for k,x in enumerate(fs,1):
        v={'cnv':'could not verify','inconsistent':'internally inconsistent'}.get(x['verdict'],x['verdict'])
        L.append(f'{k}. **{v}**, {x["where"]}\n   - Page text: "{x["quote"]}"\n   - Store now: {x["store"]}\n   - Read: {x["read_utc"]} UTC\n   - Corrected wording: {x["fix"]}\n')
L.append('\n## Notes outside the counts\n')
L.append('- best-smartwatch-without-phone: the Pick line dates the Apple Watch price 2026-12-17 and the short answer dates the same price 2026-12-16; the Pixel Watch price is dated 12-17 in the table and 12-18 in the use table.')
L.append('- silent-hall-effect-keyboard: the three Gamakay links open on a non-US or non-silent default (TK75HE V2 and TK75 TMR on ISO DE, NS75 on Outemu White Jade), all at the row\'s price; the store\'s NS75 listing now offers Phoenix or Outemu White Jade only, no Mercury V3.')
L.append('- steelseries-discount-codes: GIFT20 ends 2026-12-20 06:00 UTC, so the two code findings expire then; the $254.99 price finding does not. GIFT20 must not be suggested for the Apex Pro Gen 3 (it replaces the 38% sale: $207.99 instead of $161.99) and changes nothing on the Nova 5X.')
L.append('- steelseries.com failed to load about every other time ("This page couldn\'t load"); every figure above comes from a load that rendered, and the headset prices were also read from the page\'s structured data.')
L.append('- prusa3d.com: the buy box and cart say $34.99 / $46.99 / $39.99 for a US shopper; the page\'s structured data carries $37.99 / $50.99 / $43.99 (a separate "gePricing" field). The buy box was taken as the price.')
L.append('- creality-otter-lite-k2-plus-combo: the page says the code is "Not yet cart-tested on this product"; it passed on this variant at 19:13 UTC (-$80.30).')
J={'pages':[dict(page=s,**n) for s,n in tot],'findings':F}
L.append('\n```json\n'+json.dumps(J,ensure_ascii=False,indent=1)+'\n```\n')
open(OUT,'w').write('\n'.join(L))
print('| page | checked | correct | wrong | inconsistent | cnv | pick |\n|---|---|---|---|---|---|---|')
for s,n in tot: print(f'| {s} | {n["checked"]} | {n["correct"]} | {n["wrong"]} | {n["inconsistent"]} | {n["cnv"]} | {n["pick"]} |')
print('TOTAL',sum(n['checked'] for _,n in tot),sum(n['correct'] for _,n in tot),sum(n['wrong'] for _,n in tot),sum(n['inconsistent'] for _,n in tot),sum(n['cnv'] for _,n in tot), len(F))
