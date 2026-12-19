from build_common import *
P='black-friday-3d-printer-deals'
rows=rows_of(P,0)
PRICE_WRONG={'3dmakerpro-seal-3d-scanner':('$419.00 (regular $699.00) at store.3dmakerpro.com/products/seal, "Christmas Sale Ends Dec 30"; cart subtotal $419.00','19:13','$419 (store price read 2026-12-19); code ECTRIC15 takes $15, $404 after code'),
'3dmakerpro-seal-lite-3d-scanner':('$215.00 (regular $359.00) at store.3dmakerpro.com/products/seal-lite, "Christmas Sale Ends Dec 30"; cart subtotal $215.00','19:12','$215 (store price read 2026-12-19); code ECTRIC15 takes $15 (7%), $200 after code'),
'einstar-2':('$1,249.00 at www.einstar.com/products/einstar-2 (EINSTAR 2 option; rendered buy box and cart)','19:05','$1,249 (store price read 2026-12-19); code EINSTARSAS takes $50, $1,199 after code'),
'einstar-rockit':('$1,899.00 at www.einstar.com/products/einstar-rockit (EINSTAR Rockit option; cart line $1,899.00)','19:52','$1,899 (store price read 2026-12-19); code EINSTARSAS takes $50, $1,849 after code'),
'einstar-vega':('$1,999.00 at www.einstar.com/products/einstar-vega (cart line $1,999.00)','19:14','$1,999 (store price read 2026-12-19); EINSTARSAS takes $50 (3%), $1,949 after code'),
'einstar-einscan-rigil-lite':('$3,499.00 at www.einstar.com (EinScan Rigil Lite 24GB+512GB; cart line $3,499.00)','19:53','$3,499 (store price read 2026-12-19); code EINSTARSAS takes $50, $3,449 after code')}
NOCODE_WRONG={'qidi-q2-combo':('DEALCTRIC5','$29.95','$569.05','nc_q2combo'),'qidi-plus5-combo':('DEALCTRIC5','$42.45','$806.55',None),'qidi-plus4':('DEALCTRIC5','$32.45','$616.55','nc_plus4'),
'revopoint-metroy':('SAS07','$21.90','$1,073.10',None),'revopoint-trackit-sr-standard':('SAS07','$66.58','$3,262.42','nc_trackit'),'revopoint-range-3-pro-3d-scanner':('SAS07','$8.72','$427.28','nc_range3pro'),
'einstar-2':('EINSTARSAS','$50.00','$1,199.00 (off the store\'s $1,249.00)','nc_einstar2'),'einstar-rockit':('EINSTARSAS','$50.00','$1,849.00 (off the store\'s $1,899.00)','nc_rockit'),'einstar-ez-go':('EINSTARSAS','$50.00','$949.00','nc_ezgo'),
'einstar-einscan-rigil-24gb':('EINSTARSAS','$50.00','$4,649.00','nc_rigil'),'einstar-einscan-rigil-lite':('EINSTARSAS','$50.00','$3,449.00 (off the store\'s $3,499.00)','nc_rigillite')}
NOCODE_T={'qidi-plus5-combo':'19:48','revopoint-metroy':'19:49'}
SHIP={ # slug: (verdict, store text, read, fix)
'qidi-max4':('wrong','QIDI\'s Max4 / Standard / Polar Cooler*1 option shows "In stock, ready to ship"; Shipping Notice: "Order will be shipped out from the US warehouse within 1-3 business days once it is processed." and "The Polar Cooler will be shipped separately within 1 month." No pre-order label, no Jan 18 date (us.qidi3d.com/products/max4?variant=51271374078272)','19:06','$1,049 (in stock, ships in 1-3 business days; the free Polar Cooler gift ships separately within 1 month)'),
'creality-k3':('correct','Estimated Shipping Date: Early January (store.creality.com)',None,None),
'creality-mbox':('correct','Estimated Shipping Date: Dec 21 (store.creality.com)',None,None),
'revopoint-inspire-2-3d-scanner':('cnv','Revopoint\'s page says only "Ships approximately 30 days after payment." No ship date is shown on the product page or at the first checkout step; Jan 18 looks derived (Dec 18 + ~30 days), not given by Revopoint','19:06','$494 (Revopoint: "ships approximately 30 days after payment"; no date given)'),
'3dmakerpro-toucan-standard':('correct','Store title line carries a "Pre-order" tag, no date shown; variant Standard $1,199.00 can be added to cart',None,None),
'phrozen-sonic-mini-8k-s':('correct','"ETA: Middle of Jan, 2027"; "is backordered and will ship as soon as it is back in stock" (us.phrozen3d.com)',None,None),
'bambu-lab-a1-mini-combo':('correct','A1 mini Combo $299.00: "ETD: Ship around January 16, 2027", Backorder',None,None),
'bambu-lab-a1-mini':('correct','A1 mini $199.00: "ETD: Ship around January 15, 2027", Backorder',None,None),
'bambu-lab-a1-mini-2':('correct','A1 mini $199.00: "ETD: Ship around January 15, 2027", Backorder',None,None),
'bambu-lab-x2d':('inconsistent','X2D $599.00: "ETD: Ship around December 24, 2026", Backorder (us.store.bambulab.com/products/x2d, X2D option). The date is right; the cell\'s wording doubles the verb ("ships Ship around")','19:41','$599 (pre-order, ships around Dec 24, 2026)'),
'bambu-lab-x2d-2':('correct','X2D $599.00: "ETD: Ship around December 24, 2026", Backorder',None,None),
'bambu-lab-h2s':('correct','H2S $1,099.00: "ETD: Ship around December 31, 2026", Backorder',None,None),
'bambu-lab-s1':('correct','S1 $1,699.00: "ETD: Ship around January 09, 2027", Pre-order',None,None),
'bambu-lab-s1-2':('correct','S1 $1,699.00: "ETD: Ship around January 09, 2027", Pre-order',None,None),
'revopoint-metrox-3d-scanner':('correct','MetroX Standard Edition $999.00, unavailable (sold out)',None,None),
'revopoint-metrox-standard':('correct','MetroX Standard Edition $999.00, unavailable (sold out)',None,None),
'qidi-q2c':('correct','Q2C $349.00 "Sold Out" (both Q2C variants unavailable)',None,None),
'bambu-lab-h2c-ams-combo':('correct','H2C AMS Combo $1,999.00: "RESTOCKING", "Notify Me When Available"',None,None)}
tested_code={'3dmakerpro-mole-3d-scanner':'cart: MO15 (-$15.00), $194.00 → $179.00, 19:12','3dmakerpro-lynx-3d-scanner':'cart: SAVE15 (-$15.00), $230.00 → $215.00, 19:13','qidi-q2':'cart: DEALCTRIC5 (-$22.45), $449.00 → $426.55, 19:14',
'revopoint-inspire-2-3d-scanner':'cart: SAS07 (-$9.88), $494.00 → $484.12, 19:14','creality-cr-scan-ferret-se':'cart: CREAFF5-US -$14.95, $299.00 → $284.05, 20:06','3dmakerpro-moose-3d-scanner':'code ECTRIC15 took $15 off the Seal ($419.00 → $404.00) and Seal Lite in the same cart, 19:12-19:13'}
for r in rows:
    s=r['go']; name=r['cells'][0]; pc=r['cells'][1]; cc=r['cells'][2]; ac=r['cells'][3]
    f=fact(s); o=offers[s]['offer']; pp=o['price']
    w='table row "%s"'%name
    # price
    if s in PRICE_WRONG:
        st,t,fix=PRICE_WRONG[s]
        X(P,'wrong','Store price %s'%pc,w+', Store price',pc.split(' verified')[0],st,t,fix)
    else:
        ok=f['price'] is not None and abs(f['price']-pp)<0.005
        C(P,'Store price %s'%pc.split(' (')[0].split(' verified')[0],w+', Store price','%s%s — %s, read %s UTC'%(money(f['price']) if f['price'] is not None else '?', '' if f['avail'] or s in SHIP else ' (unavailable)',f['how'],f['read']),'correct' if ok else 'could not verify')
    # ship/stock note
    if s in SHIP:
        v,st,t,fix=SHIP[s]; note=pc[pc.find('(')+1:pc.find(')')]
        if v=='correct': C(P,'Stock/shipping: %s'%note,w+', Store price cell',st+', read %s UTC'%f['read'],'correct')
        else: X(P,v,'Stock/shipping: %s'%note,w+', Store price cell',pc.split(' verified')[0],st,t,fix)
    if s=='bambu-lab-ams-2-pro-6-pin-bus-cable':
        X(P,'wrong','Stock: listed at $5.99 with no stock note (in stock implied)',w+', Store price cell','$5.99','Bambu Lab US shows the cable at $5.99 with "ETA: December 24, 2026" and only a "Notify Me When Available" button; it cannot be added to the cart (us.store.bambulab.com/products/bambu-bus-cable-6pin-for-ams-2-pro-and-ams-ht)','19:30','$5.99 (out of stock; Bambu Lab gives ETA Dec 24, 2026)')
    # code
    if 'no code applies' in cc:
        if s in NOCODE_WRONG:
            code,off,after,lab=NOCODE_WRONG[s]; rec=cartrec(lab) if lab else None; t=rec['read_utc'] if rec else NOCODE_T.get(s,'19:50')
            extra=' QIDI\'s own page code 30FOR700 also took $30.00 off this $849.00 cart (19:48).' if s=='qidi-plus5-combo' else ''
            X(P,'wrong','Best tested code: no code applies; price after code %s'%ac,w+', Best tested code','no code applies','Cart test without buying: code %s was accepted and took %s off, total %s (%s cart permalink for this variant).%s'%(code,off,after,f['url'].split('/')[2],extra),t,'%s, %s off; %s after code'%(code,off,after.split(' (')[0]))
        elif s=='qidi-box':
            C(P,'Best tested code: no code applies',w+', Best tested code','Cart test: DEALCTRIC5 took nothing off the QIDI Box ($228.00 total), 19:50 UTC','correct')
        else:
            C(P,'Best tested code: no code applies',w+', Best tested code','No code for this brand is listed anywhere on the page to test%s'%(' (product sold out)' if not o.get('in_stock') else ''),'correct')
    else:
        code=cc.split(',')[0]
        if s in ('3dmakerpro-seal-3d-scanner','3dmakerpro-seal-lite-3d-scanner','einstar-vega'):
            m={'3dmakerpro-seal-3d-scanner':('ECTRIC15 accepted: -$15.00 off $419.00, total $404.00 (not $684)','19:13','ECTRIC15, $15 (4%) | $404'),'3dmakerpro-seal-lite-3d-scanner':('ECTRIC15 accepted: -$15.00 off $215.00, total $200.00 (not $344)','19:12','ECTRIC15, $15 (7%) | $200'),'einstar-vega':('EINSTARSAS (-$50.00) off $1,999.00, total $1,949.00 (not $1,549)','19:14','EINSTARSAS, $50 (3%) | $1,949')}[s]
            X(P,'wrong','Code %s; price after code %s'%(cc,ac.split(' cart')[0]),w+', Price after code',ac.split(' cart')[0],'Cart test without buying: '+m[0],m[1],m[2])
        else:
            C(P,'Code %s; price after code %s'%(cc,ac.split(' cart')[0]),w+', Best tested code / Price after code',tested_code.get(s,'code %s cart-tested on another %s product today (accepted); this row\'s saving and total recomputed from the store price read: consistent'%(code,offers[s]['brand'])),'correct')
    # link
    if s=='qidi-box':
        X(P,'inconsistent','Buy link https://dealectric.com/go/qidi-box on a row named "… for QIDI Q2"',w+', Product / Buy link','QIDI Box 4-Spool Multi-Color and Drying Unit for QIDI Q2','The link answers 302 to us.qidi3d.com/products/qidi-box?variant=53011328729408 (= offers.json), which is the "Plus5 / In Stock" box (SKU PLUS5BOX001), while the row is named for the Q2. On the store the "Q2 / In Stock" variant is Sold Out; "Q2 / Pre-Sale" is $228.00','19:00','Name the row as the store does (QIDI Box, compatibility chosen on the page: Q2 version is pre-sale only) or link the Q2 variant')
    else:
        C(P,'Buy link https://dealectric.com/go/%s'%s,w+', Buy link','302 → %s (matches offers.json merchant_url); store page is "%s"'%(go[s]['store'][:110],(f['title'] or '')[:60]),'correct')
    C(P,'Product-name link /%s'%r['internal'],w+', Product','dealectric.com/%s → HTTP 200'%r['internal'],'correct')
# Amazon line
for a,n in [('B0CFD49V4S','FLASHFORGE Adventurer 5M Pro 3D Printer'),('B0GYP89RTN','Snapmaker U1 3D Printer'),('B0H715R6HV','Anycubic Kobra 3 Max V2 3D Printer Only'),('B0G4LZY823','Revopoint INSPIRE 2 3D Scanner')]:
    r=json.load(open(W+'/amz/%s.json'%a)); C(P,'Amazon link for %s (dp/%s)'%(n,a),'"Sold on Amazon.com" line under the table','amazon.com/dp/%s lands on ASIN %s "%s", %s, read %s UTC'%(a,r['asin'],(r['title'] or '')[:60],r.get('price'),r['read_utc']),'correct')
# short answer
C(P,'Short answer: Mole 3D Scanner $179 with MO15 ($15, 8%, off $194)','short answer','cart: MO15 (-$15.00), $194.00 → $179.00, 19:12 UTC','correct')
C(P,'Short answer superlative: Mole is "the biggest discount confirmed at checkout"','short answer','By percent it still is: 7.7% (Seal Lite at today\'s $215 with $15 off is 7.0%)','correct')
C(P,'Short answer: QIDI Q2 $426.55 with DEALCTRIC5 ($22.45, 5%, off $449)','short answer','cart: DEALCTRIC5 (-$22.45), $449.00 → $426.55, 19:14 UTC','correct')
C(P,'Short answer links /go/3dmakerpro-mole-3d-scanner and /go/qidi-q2','short answer','same links as the table rows (302, right products)','correct')
X(P,'wrong','Short answer: "3 of these 10 brands still have a sale running; still running today: BIQU"','short answer','3 of these 10 brands still have a sale running; still running today: BIQU Dec 10–31 (up to 60% off).','At least seven of the ten stores show a sale today: 3DMakerpro "Christmas Sale Ends Dec 30", Creality Black Friday Sale page still up, QIDI "Christmas Sale", BIQU Christmas Sale to Dec 31, Phrozen "Christmas Sale: Save Up to 40%", Bambu Lab "Holiday Sale", LONGER "2026 Christmas Sales"; EINSTAR runs "Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31"','19:58','Recount from today\'s store banners (7 of 10 with a sale on) and name them')
X(P,'inconsistent','"49 of the 95 3D printers, scanners and build plates below"','line under the short answer','49 of the 95 3D printers, scanners and build plates below have a code that passed','The page shows 90 table rows plus 4 Amazon-only products = 94, not 95; and at least 11 rows marked "no code applies" accepted a code in the cart today (see row findings)','19:53','Count the products actually listed (94) and the rows whose code passes')
# sale table
SALE=[('3DMakerpro','wrong','Black Friday Sale: up to 50% off 3D scanners (on when we checked, Nov 29; no end date given)','The store now runs "Christmas Sale · Up to 50% off selected models", "Christmas Sale Ends Dec 30 · 10:00 UTC"; the linked https://store.3dmakerpro.com/collections/black-friday returns "404 Not Found"','19:58','Christmas Sale, until Dec 30: up to 50% off selected models (on now); link the live sale page'),
('Creality','correct','Black Friday Sale: up to 50% off with a 30-day price match (on when we checked, Nov 29)','store.creality.com/pages/black-friday-mega-sale still loads as "Creality Black Friday Sale: Up to 50% Off"','19:58',None),
('QIDI','wrong','Nothing announced on QIDI\'s US site when we checked (2026-11-29).','us.qidi3d.com home shows "Christmas Sale" / "Sale is underway!"; product pages print "USE CODE:30FOR700 Spend $700, Save $30" and "USE CODE:50FOR1000 Spend $1000, Save $50", and 30FOR700 took $30.00 off an $849.00 cart at 19:48 UTC, so the codes the Cyber Monday column calls "(ended)" still work','20:00','Christmas Sale (on now); codes 30FOR700 ($30 off $700+) and 50FOR1000 ($50 off $1,000+) still printed on product pages'),
('EINSTAR','wrong','Nothing announced on EINSTAR\'s US site when we checked (2026-11-29).','einstar.com banner: "Buy Rigil, Get a FREE $399 Bundle – Ends Dec 31!"; and the Black Friday prices are gone (EINSTAR 2 $1,249, Rockit $1,899, VEGA $1,999, Rigil Lite $3,499)','20:00','Buy Rigil, get a free $399 bundle, until Dec 31 (on now); Black Friday prices ended'),
('Revopoint','correct','Nothing announced on Revopoint\'s US site when we checked (2026-11-29).','No sale banner on revopoint3d.com home (Christmas blog posts only)','19:59',None),
('BIQU','cnv','Christmas Sale, Dec 10–31: up to 60% off (on now)','The linked sale page is live, "End on Dec 31, 2026 (UTC+8)", but the only figure it shows is "Up to 50% Off"; "up to 60%" and the Dec 10 start were not found on it','19:58','Christmas Sale, until Dec 31 (on now); quote the figure the sale page shows'),
('Phrozen','wrong','Nothing announced on Phrozen\'s US site when we checked (2026-11-29).','us.phrozen3d.com: "Christmas Sale: Save Up to 40% + Get a FREE Mystery Gift Box with Any Printer"','19:59','Christmas Sale: up to 40% off plus a free mystery gift box with any printer (on now)'),
('Sovol','correct','Nothing announced on Sovol\'s US site when we checked (2026-11-29).','No dated sale banner on sovol3d.com home','19:59',None),
('Bambu Lab','wrong','Nothing announced on Bambu Lab\'s US site when we checked (2026-11-29).','us.store.bambulab.com: "Holiday Deals — Christmas Bundles & festive savings!", "Holiday Sale"; product pages label prices "Extend Black Friday Price"','19:59','Holiday Sale: Christmas bundles and extended Black Friday prices (on now)'),
('LONGER','wrong','Nothing announced on LONGER\'s US site when we checked (2026-11-29).','longer.net: "2026 Christmas Sales | Save Up to $2048 Off"','20:00','2026 Christmas Sales: save up to $2,048 (on now)')]
for b,v,q,st,t,fix in SALE:
    if v=='correct': C(P,'Sale now: %s — %s'%(b,q),'"Sale dates for these brands" table, row %s'%b,st+', read %s UTC'%t,'correct')
    else: X(P,v,'Sale now: %s — %s'%(b,q),'"Sale dates for these brands" table, row %s (the same text repeats in the "Brand\'s sale now" column of that brand\'s product rows)'%b,q,st,t,fix)
C(P,'Sale links: Creality and BIQU sale pages','"Sale dates for these brands" table','both load the brand\'s sale page (19:58 UTC); the 3DMakerpro link is in its row finding','correct')
