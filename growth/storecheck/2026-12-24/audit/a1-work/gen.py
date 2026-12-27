import json,re,html,sys
S='silent-hall-effect-keyboard';B='balcony-solar-generator-railing-panels';R='renogy-400w-12v-complete-solar-panel-kit-with-3-6kwh-battery';K='2k-alternatives-to-a-4k-bird-feeder-camera';D='10-foot-charging-cord-level-2-or-14-30-dryer-outlet';M='best-amplifier-for-passive-subwoofer';A='bluetti-apex-200-b500k'
c,w,i,n='correct','wrong','inconsistent','cnv'
T={}
T[S]=[
('TK75HE V2 $84.99, list $109.99','header, row, use table, sources','ANSI/Black/Phoenix V3 $84.99, compare-at $109.99 (gamakay.com)',c),
('TK75HE V2 $76.50 with GK10','header, row, prose, use table','checkout total $76.50, −$8.49',c),
('TK75HE V2 in stock','short answer, prose, use table, sources','ANSI Phoenix V3 variants available',c),
('NS75 $69.99, list $99.99, Phoenix option in stock','row, prose, use table, sources','$69.99 / $99.99, available',c),
('NS75 $63 with GK10','row, prose, use table','cart $63.00',c),
('TK75 TMR $99.99, list $159.99, in stock','row, prose, use table, sources','$99.99 / $159.99, available',c),
('TK75 TMR $90 with GK10','row, prose, use table','cart $90.00',c),
('Phoenix V3 same price as Mercury V3 ($0 difference)','row, prose, sources','both $84.99',c),
('Gaps to TK75HE V2: $15 less / $15 more; $13.50 with code','prose, use table','arithmetic holds at today\'s prices',c),
('Phoenix V3 switches from $13.99; $0.31 a switch; $27.98 for two','short answer, prose, sources','$13.99, available; arithmetic holds',c),
('Hall Effect v1 switches from $3.99, still sold','not recommended, sources','10-pack Phoenix $3.99 available',c),
('Wooting 80HE $249.99, ANSI / Zinc Alloy / White, batch NA-white-1','row, prose, use table, sources','configurator: $249.99, batch NA-white-1',c),
('Wooting back-order, expected at warehouse 29 Dec 2026','row, prose, use table, sources','"1 item in back-order · Latest expected at warehouse on 29 Dec 2026"',c),
('Wooting $165.00 more than TK75HE V2','prose','249.99 − 84.99 = 165.00',c),
('NuPhy Air75 HE $129.95 on Amazon','row, sources','$129.95, in stock, sold by NuPhy',c),
('NuPhy store $129.95; about 15% automatic holiday discount','sources','structured data $129.95 InStock; "Holiday Sale, SAVE $19, automatically applied"',c),
('HE68 Lite $40.49 on Amazon','table row','$47.49 (sold by EPOMAKER, Black)',w),
('HE68 Lite $40.49 on Amazon, $44.50 less than the TK75HE V2','prose','$47.49, so $37.50 less',w),
('HE68 Lite $40.49 on Amazon','sources','$47.49',w),
('HE68 Lite $42.49 at Epomaker','prose, sources','$42.49, Black variant available',c),
('HE68 Lite is the lowest price on this page','use table, not recommended','still lowest at $47.49 or $42.49',c),
('Links: 3 /go/ links (Gamakay)','header, rows, use table','302 to the matching gamakay.com product; equals offers.json',c),
('Links: Amazon B0DP42TFQL and B0F7R7QMZH','rows, prose','land on the same ASINs, NuPhy Air75 HE and HE68 Lite (Black)',c),
('Links: Wooting, NuPhy, Epomaker maker pages','rows, prose','each lands on the named model',c)]
T[B]=[
('Two-panel kit link opens checkout with both items at $1,242.60','header','checkout: kit "Sold out" and removed; cable alone, $56.05',w),
('Kit: "late January 2027" ship notice','short answer','product page "Out of Stock", no ship date',w),
('Two-panel kit ships "late January 2027"','table row 1','Out of Stock, no ship date',w),
('Two-panel /go/ link, both items in cart','table row 1','kit removed as sold out; $56.05',w),
('AC180 ships late January','alternative line, header and row 1','Out of Stock, no ship date',w),
('Premium 100 V2 + 200 W: $1,185.60 with DEALECTRIC, ships Jan 19','alternative line, header and row 1','checkout $1,185.60; "200W Solar Panel ships from January 19"',c),
('One-panel kit: "late January 2027"','table row 2','Out of Stock, no ship date',w),
('One-panel /go/ link, both items in cart at $910.10','table row 2','kit removed as sold out; $56.05',w),
('AC180 ships late January; 200W panel from Jan 20','alternative line, row 2','Out of Stock, neither notice on the page',w),
('ALLPOWERS P1800 + SP037 $628.20 with DEALECTRIC10, ships Dec 31','alternative line, row 2','cart $628.20; "from Dec 31, 2026"',c),
('Elite 100 V2 + 200W $849 / $806.55 with code','row 3, prose, sources','checkout $849.00 → $806.55',c),
('Elite 100 V2 kit ships Jan 25, 2027 (panel is last)','row 3, alternative line, prose, sources','station Jan 20, 200 W panel Jan 25',c),
('20 A MC4-to-XT60 cable is in stock','table row 3','"Out of Stock"; checkout "Sold out"',w),
('ALLPOWERS P1800 + SF200 $574.20 with DEALECTRIC10, ships Jan 11','alternative line, row 3','checkout $574.20; "from Jan 11, 2027"',c),
('Two-panel kit store price $1,308 ($1,249 + $59)','row 1, prose','listed at $1,249 (sold out) and $59',c),
('One-panel kit store price $958 ($899 + $59)','row 2, prose','listed at $899 (sold out) and $59',c),
('Elite kit costs less than either AC180 kit','row 3, prose','$849 < $899 < $1,249',c),
('BLUETTI Special Sale on now, no end date','sale line','no such banner on the home or product pages read',n),
('Both AC180 kits ship "late January 2027"','prose, refill time','Out of Stock, no ship date',w),
('Bundle and standalone AC180: "late January 2027"','prose, bundle saving','Out of Stock, no ship date',w),
('Bundle $1,249, −$62.45 with code = $1,186.55; AC180 $549 → $521.55; 2-pack $798','prose, bundle saving','listed prices unchanged; arithmetic holds',c),
('Separate total $1,319.55 with code; bundle saves $133','prose, bundle saving','code also takes 5% off the 2-pack ($758.10): $1,279.65, saving $93.10',i),
('Bundle saves $98 at store prices','prose, bundle saving','1,347 − 1,249 = 98',c),
('Two-panel kit ships "late January 2027"','"Your balcony" table','Out of Stock',w),
('One-panel kit: "late January 2027" for the station','"Your balcony" table','Out of Stock',w),
('Two-panel paragraph: link opens checkout with both items; notice "late January 2027"','prose','kit sold out and removed',w),
('One-panel paragraph: link opens checkout with both items; panel Jan 20, station late January','prose','kit sold out and removed; no notices',w),
('SP200L $399, $379.05 with code','prose','checkout $399.00 → $379.05',c),
('SP200L ships Jan 25, 2027','prose, sources','"expected to ship on Jan. 25 for orders placed on or after Dec. 14"',c),
('20 A cable $29','prose, sources','$29.00',c),
('20 A cable is in stock','prose','Out of Stock',w),
('SP200L 3-pack $1,197','not recommended','$1,197',c),
('AC180 and kits: late January 2027; panel Jan 20','sources','Out of Stock, no notices',w),
('Extension cable 5 m $59, 10 m $79','sources','$59 (available), $79 (10 m sold out)',c),
('20 A cable is in stock','sources','Out of Stock',w),
('Links: 4 kit alternatives and Elite 100 V2 /go/ links','header, rows','302 to the matching store product; equal offers.json',c)]
T[R]=[
('$1,899.99 at Renogy','title, header, price line','$1,899.99 for the AGM option, variant 43178651091059',c),
('In stock','header','available, add to cart active',c),
('Buy link lands on the kit','header','302 to renogy.com, same product; equals offers.json',c),
('Winter Power Sale, no end date given','sale line','product page: "Winter Power Sale … Ends In: 12 D 00 H 40 M"',w),
('Winter Power Sale is on now, up to 10% off, already in the price','sale line','$2,089.99 → $1,899.99 (9.1% off)',c),
('New Launch Offer, up to 14% off, on now','sale line','not shown on the home or kit page',n),
('Kit appears in the linked off-grid table','compared side by side','row present, $1,899.99',c),
('Renogy discount codes page link','header','200',c)]
T[K]=[
('Metal 2 2K $179.99; $162 with DEALECTRIC10, saves $17.99','header, row','$179.99; checkout −$17.99 = $162.00 before tax',c),
('Saves $20 versus the 4K','short answer, prose','199.99 − 179.99 = 20.00',c),
('Metal A $109.99; $99 with code, saves $10.99','row','$109.99; cart $99.00',c),
('Feeder 2K Solar Bundle (Standard Set) $99.99; $90 with code, saves $9.99','row','Standard Set $99.99; cart $90.00',c),
('Nook Solar 2K Basic $89','row','$89, 2K selected',c),
('Individual Premium $69.99/year','rows, prose','$69.99/year',c),
('$158.99 for Nook Solar plus a year of Premium','prose','89 + 69.99 = 158.99',c),
('Feeder 2 Pro (Gift Set) $199.99; $180 with code, saves $19.99','row','Gift Set $199.99; cart $180.00',c),
('Birdbuddy Home Basic $199.00','row, sources','$199',c),
('Metal 2 4K (Gift Set) $199.99; $180 with code, saves $19.99','row','Gift Set $199.99; cart $180.00',c),
('Christmas sale Dec 1–28, free gift packaging','sale line, prose','"December 01 - December 28"; free gift packaging banner',c),
('Sold and shipped by Birdfy; all five orderable','rows','all available',c),
('Links: 5 /go/ links (Birdfy)','header, rows','302 to the matching birdfy.com product; equal offers.json',c),
('Links: Birdbuddy Nook Solar and Home','rows','land on the named models with the 2K and Basic options',c),
('Link: Birdfy Christmas sale page','sale line','loads the sale page',c)]
T[D]=[
('EVDANCE Flux ETL / Wi-Fi $139.95','header, row, use table','$139.95, available',c),
('Flux $104.97 with DEALECTRIC25, saves $34.98','header, row, use table','checkout $104.97, −$34.98',c),
('EVDANCE 14-30 24 A J1772 $239.95; $179.97 with code','use table','$239.95; cart $179.97',c),
('EVDANCE deal ends December 28, 2026','sale line, use table','"CHRISTMAS DEAL Ends Dec 28"',c),
('Sale "Your price $123.16"; sale price already counts in the page\'s prices','sale line','$123.16 needs code EDSF12; page price is $139.95',i),
('DEWALT DXPAEV016 $299.00 at Home Depot','table row','Home Depot returned an error page twice',n),
('DEWALT price is Home Depot\'s, the row\'s only link goes to DEWALT\'s site','table row, header pick','DEWALT page shows no price, seller or order button',i),
('DEWALT page is the named model','header, row','DXPAEV016, 16 A, J1772, 6-20 plug with 5-15 adapter',c),
('ELEGRP 25 ft $116.99','row','$116.99, 25FT available',c),
('ELEGRP is the lower-priced option beside DEWALT','use table','$116.99 against the $299 printed',c),
('Tesla Mobile Connector $300 plus a separate 6-20 adapter','row, use table','$300; 6-20 adapter sold separately ($35–$45)',c),
('Ampure 10-foot TurboCord sold out','not recommended, sources','"SOLD OUT", $199',c),
('Links: 2 /go/ links (EVDANCE)','header, row, use table','302 to the matching variants; equal offers.json',c),
('Links: ELEGRP, Tesla','rows','land on the named products',c)]
T[M]=[
('Crown XLS 1002 $500 on Amazon','header, row','Amazon served a "Continue shopping" checkpoint twice',n),
('Link: Amazon B011TI97VE is the Crown XLS 1002','header, row, prose','same checkpoint; landed title not seen',n),
('Dayton SPA250DSP $277.98 on Amazon','row','$277.98, 6 left, sold by Foresight Distributors',c),
('Behringer NX3000D $339 on Amazon','row, sources','$339.00, sold by Sweetwater Sound',c),
('Behringer NX3000D $339.00 at Guitar Center','sources','$339.00, add to cart',c),
('Fosi M01-BT $89.99','row, use table, sources','$89.99, available',c),
('Fosi M03 sold out, no longer listed, URL returns 404','row, use table, prose, sources','404; a store search for M03 does not return it',c),
('Fosi M03 row "Buy" link','table row, prose','the product address is a 404 and a browser ends on the Fosi home page',w),
('Holiday returns through Jan 31, 2027','sources','Amazon listings: "refund/replacement until Jan 31, 2027"',c),
('Link: Fosi M01-BT /go/','row, use table','302 to the M01-BT; equals offers.json',c),
('Links: Dayton and Behringer on Amazon, Behringer at Guitar Center','rows, prose','land on the named models',c),
('M01-BT is the other desktop amp in the table','use table','true on the page',c)]
T[A]=[
('Bundle $3,299','title area, price lines','$3,299.00',c),
('$3,134.05 with DEALECTRIC, saves $164.95','title, header, code block','checkout $3,134.05, −$164.95',c),
('Pre-order, dispatch "early March 2027 (Apex 200)"','summary, header, stock block','"Ships starting early March" for orders from Dec. 14',c),
('Notice was mid-February on 12-13, early March by 12-16','stock block','past state; cannot be read today',n),
('Buy link opens checkout with the bundle and code','header','bundle in cart, code applied',c),
('BLUETTI Special Sale on now, no end date','sale line','no such banner on the home or product pages read',n),
('Bought separately $2,698, $601 less than the bundle','caveats','$1,399 + $2,099 = $3,498, $199 more than the bundle',w),
('Code last accepted 2026-12-08, bundle then $3,199','caveats','contradicts "last passed 2026-12-24 … at $3,299" on the same page',i),
('Bundle appears in the linked cost-per-kWh table','compared side by side','row present; page title says "From $282/kWh"',c),
('BLUETTI discount codes page link','header','200',c)]
blu='https://www.bluettipower.com/products/ac180'
oos='BLUETTI\'s page shows the AC180 and every AC180 kit "Out of Stock" with no ship date; '+blu
co2='BLUETTI checkout: "Out of stock … AC180+2*200W Solar … Sold out", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45791800885467:1,48836183392475:1?discount=DEALECTRIC'
co1='BLUETTI checkout: "Out of stock … AC180+200W Solar … Sold out", removed from the cart; only the extension cable is left, total $56.05; https://www.bluettipower.com/cart/45427542491355:1,48836183392475:1?discount=DEALECTRIC'
cab='BLUETTI, Solar Charging Cable (20A MC4 to XT60), $29.00: "Out of Stock"; checkout marks it "Sold out"; https://www.bluettipower.com/products/apex300-solar-charging-cable'
epo='$47.49, sold by EPOMAKER, ships from Amazon, title "EPOMAKER HE68 Lite Hall Effect Gaming Keyboard … (Black)"; https://www.amazon.com/dp/B0F7R7QMZH'
F=[
(S,'wrong','table row (Epomaker HE68 Lite), Price','$40.49 on Amazon (checked 2026-12-23)',epo,'07:12','$47.49 on Amazon (checked 2026-12-26); $42.49 at Epomaker, now the cheaper of the two'),
(S,'wrong','prose, "Price gaps to the TK75HE V2"','$44.50 less than the TK75HE V2 at Gamakay before code GK10',epo,'07:12','The black Epomaker HE68 Lite costs $47.49 on Amazon (checked 2026-12-26), $37.50 less than the TK75HE V2 at Gamakay before code GK10 (84.99 − 47.49).'),
(S,'wrong','sources (Epomaker HE68 Lite)','$40.49 on Amazon (checked 2026-12-24) and $42.49 at Epomaker (read 2026-12-24)',epo,'07:12','$47.49 on Amazon (checked 2026-12-26) and $42.49 at Epomaker (read 2026-12-26)'),
(B,'pick','header Kit line and short answer','Best for most: the BLUETTI AC180 with two 200 W panels in series',oos+'. BLUETTI is the only seller the page links for this kit.','07:07','Lead with a kit that can be ordered, for example the BLUETTI Elite 100 V2 + 200W bundle ($806.55 with code DEALECTRIC, ships Jan 25, 2027), and say the AC180 kits are out of stock at BLUETTI (checked 2026-12-26).'),
(B,'wrong','header Kit line','which opens BLUETTI\'s checkout with both in the cart and the discount applied (tested 2026-12-23)',co2,'07:09','Out of stock at BLUETTI (checked 2026-12-26), with no buy link until the kit returns'),
(B,'wrong','short answer','BLUETTI lists "late January 2027 (AC180 power station)" for the kit.',oos,'07:07','BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26).'),
(B,'wrong','table row 1, Who it\'s for','The kit ships in "late January 2027", per BLUETTI\'s AC180 power station notice',oos,'07:07','BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26)'),
(B,'wrong','table row 1, Buy','opens BLUETTI\'s checkout with both in the cart and the discount applied; tested 2026-12-23',co2,'07:09','Out of stock at BLUETTI (checked 2026-12-26). The same words stand in row 2.'),
(B,'wrong','alternative line, header and under row 1','Checked Dec 23: the AC180 power station ships late January.',oos,'07:07','Checked Dec 26: the AC180 is out of stock at BLUETTI, with no ship date.'),
(B,'wrong','table row 2, Who it\'s for','BLUETTI lists "late January 2027" for the AC180 station, the kit\'s last part',oos,'07:07','BLUETTI lists the kit as out of stock, with no ship date (checked 2026-12-26)'),
(B,'wrong','table row 2, Buy','$910.10 through this link',co1,'07:08','Out of stock at BLUETTI (checked 2026-12-26)'),
(B,'wrong','alternative line under row 2','Checked Dec 25: the AC180 station (its last part; the 200W panel ships from Jan 20) ships late January.',oos+'. Neither notice is on the page now; the standalone 200 W panel says Jan. 25.','07:07','Checked Dec 26: the AC180 is out of stock at BLUETTI, with no ship date.'),
(B,'wrong','table row 3, Who it\'s for','The separately sold BLUETTI 20 A MC4-to-XT60 solar charging cable is in stock (checked 2026-12-23).',cab,'07:10','The separately sold BLUETTI 20 A MC4-to-XT60 solar charging cable is out of stock at BLUETTI (checked 2026-12-26).'),
(B,'wrong','prose, "June refill time"','Both AC180 kits ship in "late January 2027", when BLUETTI says their power stations will ship.',oos,'07:07','Both AC180 kits are out of stock at BLUETTI, with no ship date (checked 2026-12-26).'),
(B,'wrong','prose, "Bundle saving"','BLUETTI lists "late January 2027 (AC180 power station)" for the bundle and "late January 2027" for the standalone AC180 (checked 2026-12-23).',oos,'07:07','BLUETTI lists the bundle and the standalone AC180 as out of stock (checked 2026-12-26).'),
(B,'inconsistent','prose, "Bundle saving"','The bundle saves $98 at store prices or $133 when comparing the prices with the code.','Code DEALECTRIC also takes 5% off the SP200L 2-pack: checkout $798.00 → $758.10. The page itself prints the single panel at $379.05 with the code. Separate total with code: 521.55 + 758.10 = $1,279.65.','07:31','The separate total is $1,347 at store prices or $1,279.65 with the code on both items. The bundle saves $98 at store prices or $93.10 with the code.'),
(B,'wrong','"Your balcony" table, row 1','(ships in "late January 2027" per BLUETTI\'s AC180 power station notice)',oos,'07:07','(out of stock at BLUETTI, checked 2026-12-26)'),
(B,'wrong','"Your balcony" table, row 2','(BLUETTI lists "late January 2027" for the AC180 station, the kit\'s last part)',oos,'07:07','(out of stock at BLUETTI, checked 2026-12-26)'),
(B,'wrong','prose, two-panel kit paragraph','BLUETTI\'s shipping notice for the two-panel kit reads "late January 2027 (AC180 power station)" (checked 2026-12-23).',co2,'07:09','BLUETTI lists the two-panel kit as out of stock (checked 2026-12-26). Also drop "The link opens BLUETTI\'s checkout with both items in the cart".'),
(B,'wrong','prose, one-panel kit paragraph','BLUETTI says the 200 W panel ships from Jan 20, 2027, and lists "late January 2027" for the AC180 station, the kit\'s last part (checked 2026-12-23).',co1,'07:08','BLUETTI lists the one-panel kit as out of stock (checked 2026-12-26). Also drop "The link opens BLUETTI\'s checkout with both items in the cart".'),
(B,'wrong','prose, Elite 100 V2 paragraph','is sold separately for $29 (read 2026-11-13) and is in stock (checked 2026-12-23)',cab,'07:10','is sold separately for $29 and is out of stock at BLUETTI (checked 2026-12-26)'),
(B,'wrong','sources (BLUETTI US prices)','The one-panel kit ships in "late January 2027" with the AC180 station, its last part. Its 200 W panel ships from Jan 20, 2027 (checked 2026-12-23)',oos,'07:07','BLUETTI lists the standalone AC180 and both kits as out of stock (checked 2026-12-26).'),
(B,'wrong','sources (20 A cable)','It costs $29 (read 2026-11-13) and is in stock (checked 2026-12-23)',cab,'07:10','It costs $29 and is out of stock (checked 2026-12-26)'),
(B,'cnv','store sales line','BLUETTI: Special Sale, no end date given (on now)','No "Special Sale" banner on bluettipower.com\'s home page or the product pages read; the network feed was not checked.','07:32','Drop the line unless the network still lists the sale.'),
(R,'wrong','store sales line','Winter Power Sale, no end date given: Enjoy up to 10% OFF (on now)','Renogy\'s kit page: "Winter Power Sale: Enjoy up to $200 OFF … Ends In: 12 D 00 H 40 M", which runs out about Jan 7, 2027 08:00 UTC; https://www.renogy.com/products/renogy-400w-complete-kit-for-workshop-shed','07:19','Winter Power Sale, until about Jan 6, 2027 by the store\'s countdown (on now)'),
(R,'cnv','store sales line','New Launch Offer, no end date given: Enjoy up to 14% OFF (on now)','Not shown on Renogy\'s home page or the kit page; the network feed was not checked.','07:32','Drop the line unless the network still lists the offer.'),
(D,'inconsistent','store sales line','Your price $123.16 (12% off) (on now)','EVDANCE: "Your price with code $123.16 … CODE EDSF12 … enter at checkout". The page\'s $139.95 does not include it, although the line goes on to say a sale price already counts. It names neither the product nor the code; https://www.evdances.com/products/evdance-flux-level-1-nema-5-15-plug-12a-nacs-portable-ev-charger?variant=51589500830018','07:19','EVDANCE: Christmas deal until Dec 28, 12% off with its own code EDSF12 (the Flux comes to $123.16). DEALECTRIC25 takes off more ($104.97). The page\'s prices are before either code.'),
(D,'inconsistent','table row (DEWALT) and header Pick','$299.00 (Home Depot, 2026-12-21)','The row\'s only link goes to DEWALT\'s own page, which shows no price, seller or order button; https://dewaltevcharger.com/export-chargers/chargers/16-amp-portable-ev-charger','07:15','Link the row and the pick to the Home Depot product page for DXPAEV016, or say DEWALT\'s page does not sell it.'),
(D,'cnv','table row (DEWALT), Price','$299.00 (Home Depot, 2026-12-21) ','Home Depot returned "Error Page" for the page\'s source link and for a search on DXPAEV016. The source link is a DEWALT category address, not a product page.','07:16','Re-read the price on Home Depot\'s product page and cite that page.'),
(M,'cnv','header Pick and table row (Crown XLS 1002)','$500 on Amazon (checked 2026-12-23)','Amazon answered https://www.amazon.com/dp/B011TI97VE twice with a "To continue, please click the Continue shopping button" checkpoint, which was not clicked. Price, stock and landed title were not seen.','07:26','No change proposed; re-read the listing.'),
(M,'cnv','header Pick, table row and prose (Crown XLS 1002 link)','Crown XLS1002 2-Channel Class D DriveCore Power Amplifier (buy on Amazon:','Same Amazon checkpoint; the landed product could not be compared.','07:26','No change proposed; re-read the listing.'),
(M,'wrong','table row (Fosi Audio M03), Buy link, and the link in the M03 paragraph','$75.99 (sold out; last listed price) on fosiaudio.com, 2026-12-06','The store address behind /go/fosi-audio-m03-subwoofer-amplifier returns 404, and a browser ends on the home page https://fosiaudio.com/. The row still offers "Buy".','07:30','Keep "sold out" and remove the Buy link, or point it to the Fosi M01-BT ($89.99, in stock).'),
(A,'wrong','caveats','came to $2,698, $601 less than this bundle\'s $3,299 store price (read 2026-12-16)','BLUETTI now lists the Apex 200 at $1,399 and the B500K for Apex at $2,099, together $3,498; https://www.bluettipower.com/products/apex-200-b500k and https://www.bluettipower.com/products/b500k-expansion-battery','07:26','Bought separately at BLUETTI\'s US store on 2026-12-26, the Apex 200 ($1,399) and the B500K ($2,099) come to $3,498, $199 more than this bundle\'s $3,299.'),
(A,'inconsistent','caveats','the code was last accepted in BLUETTI\'s cart 2026-12-08, when the bundle was $3,199','The same page says "last passed 2026-12-24: the store accepted the code and took $164.95 off this product at $3,299". Today\'s checkout confirms that: $3,134.05.','07:11','Drop the clause.'),
(A,'cnv','stock and shipping','by 2026-12-16 that had moved to early March 2027','A past state of the store page; today it says "Ships starting early March" for orders placed on or after Dec. 14.','06:58','No change proposed.'),
(A,'cnv','store sales line','BLUETTI: Special Sale, no end date given (on now)','No "Special Sale" banner on bluettipower.com\'s home page or the product pages read; the network feed was not checked.','07:32','Drop the line unless the network still lists the sale.'),
]
def plain(p):
    s=open(p+'.html').read(); s=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    s=re.sub(r'</?[a-zA-Z!][^>]*>','',s); return re.sub(r'\s+',' ',html.unescape(s))
bad=0
F=[tuple(x.strip() if k==3 else x for k,x in enumerate(f)) for f in F]
for f in F:
    if f[3] not in plain(f[0]): print('QUOTE NOT ON PAGE:',f[0],'|',f[3]); bad+=1
order=[l.strip() for l in open('../a1.txt') if l.strip()]; pages=[]
out=['# Blind audit a1, live pages read 2026-12-26 06:56 UTC','',
'Stores were read 2026-12-26 between 06:57 and 07:33 UTC: Shopify product data by curl and then again in the agent\'s Chrome (US exit, USD), checkouts and carts in fresh isolated browser contexts, no personal data entered. /go/ links were checked with the bot user agent only and never followed. One claim that stands in several places is one row when the verdict is the same everywhere; a wrong sentence is one row per place. A model-name link to the maker\'s page was not counted as inconsistent when the row also has a Buy link to the store whose price it quotes.','']
notes={B:['The alternative line gives the Premium 100 V2 as 1,800 W; BLUETTI\'s page says 2,000 W output. Specs are outside this audit, so it is not counted.','The product data in offers.json still marks bluetti-ac180, bluetti-ac180-200w-solar-kit, bluetti-ac180-2x200w-solar-kit and the 20 A cable as in stock.','/cart/add accepts the AC180 and early checkout text shows the discounted kit price. The "Sold out" notice appears only once the checkout has finished loading, so a cart-only test passes wrongly.'],
R=='' and '' or R:['$1,899.99 is the AGM battery option. The Pro lithium option is $2,299.99. The page discusses both and never says which one its price buys. Not counted, since the price and link are right for the AGM kit.','The "Who it\'s for" and "Caveats" headings are empty.'],
A:['The code terms say "excluding accessories", yet today\'s checkouts took 5% off BLUETTI\'s extension cable ($59.00 → $56.05). Not counted.'],
D:['Home Depot could not be read, so the availability of the page\'s pick at a seller is unconfirmed.'],
M:['The page\'s pick is the Crown, which could not be read. No pick problem is recorded, but its availability is unconfirmed.']}
for p in order:
    t=T[p]; k={v:sum(1 for r in t if r[3]==v) for v in (c,w,i,n)}; pk=sum(1 for f in F if f[0]==p and f[1]=='pick')
    for v in (w,i,n):
        nf=sum(1 for f in F if f[0]==p and f[1]==v)
        if nf!=k[v]: print('COUNT MISMATCH',p,v,'table',k[v],'findings',nf); bad+=1
    pages.append(dict(page=p,checked=len(t),correct=k[c],wrong=k[w],inconsistent=k[i],cnv=k[n],pick=pk))
    out+=[f'## {p}','',f'https://dealectric.com/{p}','','| Claim | Where | Store value | Verdict |','|---|---|---|---|']
    lab={c:'correct',w:'**wrong**',i:'**internally inconsistent**',n:'could not verify'}
    out+=['| '+' | '.join(x.replace('|','/') for x in r[:3])+f' | {lab[r[3]]} |' for r in t]; out.append('')
    fs=[f for f in F if f[0]==p]
    out+=['### Findings','']+(['None.',''] if not fs else [])
    for j,f in enumerate(fs,1): out+=[f'{j}. **{f[1]}**, {f[2]}',f'   - Quote: "{f[3]}"',f'   - Store: {f[4]}',f'   - Read: {f[5]} UTC',f'   - Fix: {f[6]}','']
    if p in notes: out+=['### Notes (not counted)','']+['- '+x for x in notes[p]]+['']
js={'pages':pages,'findings':[dict(page=f[0],verdict=f[1],where=f[2],quote=f[3],store=f[4],read_utc=f[5],fix=f[6]) for f in F]}
out+=['```json',json.dumps(js,ensure_ascii=False,indent=1),'```','']
if bad: sys.exit(f'{bad} problems, not written')
open('../a1-results.md','w').write('\n'.join(out))
for q in pages: print(q)
print({v:sum(q[v] for q in pages) for v in ('checked','correct','wrong','inconsistent','cnv','pick')})
