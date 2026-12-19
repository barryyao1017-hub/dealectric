from build_common import *
P='ugreen-discount-codes'
xm=json.load(open(W+'/xmas.json')) if os.path.exists(W+'/xmas.json') else {}
pc=json.load(open(W+'/ugreen_codes.json'))
# code table
X(P,'wrong','Code UL15976: "$34 off … (the cart takes $34.00 off $109.99)"','codes table, row UL15976, "What it takes off" (same text in the intro paragraph)','the cart takes $34.00 off $109.99','Cart test without buying: UL15976 (-$26.40), $109.99 → $83.59; UGREEN\'s page prints "$83.59 with code, Save 24%, Code: UL15976". The page\'s own log and product row say $26.40','19:15','$26.40 off the 40Gbps NVMe enclosure with cooling fan only (UGREEN\'s page: "Save 24%"; the cart takes $26.40 off $109.99)')
C(P,'Code UL55549: $50 off the Nexode 500W (cart takes $50.00 off $249.99)','codes table, row UL55549','cart: UL55549 (-$50.00), $249.99 → $199.99, 19:15 UTC; UGREEN prints "Save 20% Code: UL55549"','correct')
X(P,'wrong','Code UL75247: "30% off the MagFlow Pro Qi2 25W magnetic charger only (UGREEN\'s page: \'Save 30%\')"','codes table, row UL75247, "What it takes off" (same text in the intro paragraph)','30% off the MagFlow Pro Qi2 25W magnetic charger only','Cart: UL75247 (-$11.50), $49.99 → $38.49, which is 23%; UGREEN\'s page now prints "$38.49 with code, Save 23%, Code: UL75247"','19:17','$11.50 (23%) off the MagFlow Pro Qi2 25W magnetic charger only (UGREEN\'s page: "Save 23%")')
X(P,'wrong','Code UL75248: "20% off the MagFlow Pro Qi2 25W 2-in-1 stand only (UGREEN\'s page: \'Save 20%\')"','codes table, row UL75248, "What it takes off" (same text in the intro paragraph)','20% off the MagFlow Pro Qi2 25W 2-in-1 stand only','Cart: UL75248 (-$12.00), $99.99 → $87.99, which is 12%; UGREEN\'s page now prints "$87.99 with code, Save 12%, Code: UL75248"','19:18','$12 (12%) off the MagFlow Pro Qi2 25W 2-in-1 stand only (UGREEN\'s page: "Save 12%")')
for code,off,tot,t in [('UL15976','$26.40','$83.59','19:15'),('UL55549','$50','$199.99','19:15'),('UL75247','$11.50','$38.49','19:17'),('UL75248','$12','$87.99','19:18')]:
    C(P,'%s last passing cart test: %s off'%(code,off),'codes table, "Last passing cart test"','cart today: -%s, total %s, %s UTC'%(off,tot,t),'correct')
    C(P,'Cart test log: %s took %s off, total %s'%(code,off,tot),'cart test log table','cart today: same figures, %s UTC'%t,'correct')
X(P,'inconsistent','Store sales line: "Christmas Sale … 8% Off $89+ | 8% Off $159+ | 15% Off $219+ ( ) (on now)"','store sales line above the codes table','8% Off $89+ | 8% Off $159+ | 15% Off $219+ ( )','The line gives 8% for two different tiers and carries an empty "( )". UGREEN\'s banner today: "Up to 45% Off + Up to Extra 10%Off | Code: 26XMAS"; in the cart 26XMAS took $4.49 (5%) off an $89.99 Nexode 200W power bank (19:19 UTC)','19:19','Christmas Sale: up to 45% off, plus banner code 26XMAS on selected products (on now)')
rows=rows_of(P,2)
PRICE_WRONG={'ugreen-145w-25000mah-3-port-power-bank':('$69.99 (compare-at $99.99) on us.ugreen.com; cart line $69.99','19:27','$69.99'),'ugreen-nexode-100w-4-port-gan-charger':('$42.99 (compare-at $54.99) on us.ugreen.com; cart line $42.99','19:28','$42.99')}
PAGECODE={'ugreen-150w-usb-c-car-charger-4-port':('UL35027','$6.00','$43.99','19:22'),'ugreen-magflow-25w-magnetic-car-charger':('UL55967','$7.00','$32.99','19:23'),'ugreen-magflow-pro-10000mah-qi2-25w-magnetic-power-bank':('ULPB793','$52.15','$97.84','19:23'),
'ugreen-magflow-pro-qi2-25w-3-in-1-wireless-charger':('UL75249','$30.00','$129.99','19:24'),'ugreen-magflow-qi2-25w-2-in-1-cube-55960':('UL55960','$29.99','$30.00','19:24'),'ugreen-magflow-qi2-25w-2-in-1-folding-stand-55960':('UL55960','$29.99','$30.00','19:24'),
'ugreen-magflow-qi2-25w-2-in-1-foldable-55313':('UL55313','$10.00','$49.99','19:24'),'ugreen-nexode-20000mah-165w-retractable-cable':('UL55987','$17.50','$82.49','19:25'),'ugreen-nexode-65w-3-port-charger':('UL10334','$12.00','$27.99','19:16'),
'ugreen-nexode-air-45w-gan-charger':('UL95536','$7.00','$17.99','19:25'),'ugreen-nexode-air-65w-gan-charger':('ULX860','$13.00','$26.99','19:26'),'ugreen-nexode-air-slim-45w-gan-charger':('UL85252','$5.00','$29.99','19:26'),
'ugreen-nexode-pro-160w-retractable-cable-charger':('UL95127','$50.00','$99.99','19:27'),'ugreen-thunderbolt-5-cable-80gbps-240w':('UL45996','$6.00','$39.99','19:27')}
CODED={'ugreen-magflow-pro-qi2-25w-magnetic-charger':('UL75247','19:17'),'ugreen-magflow-pro-qi2-25w-2-in-1-stand':('UL75248','19:18'),'ugreen-nexode-500w-6-port-desktop-charger':('UL55549','19:15'),'ugreen-40gbps-nvme-enclosure-cooling-fan':('UL15976','19:15')}
AMZ={'B08TM8TW1R':'$11.99','B0CLH5NTDM':'$32.99','B07Q49SVYR':'$15.99','B0DYTFBGLQ':'$29.99'}
for r in rows:
    cells=r['cells']
    if len(cells)<5:
        txt=cells[0] if cells else ''
        # alternative line
        if r['go']:
            s=r['go']; f=fact(s)
            C(P,'Alternative line: %s'%txt[:150],'product table, alternative line','%s: %s, available %s (%s, read %s UTC); link 302 → %s'%(s,money(f['price']),f['avail'],f['how'],f['read'],go[s]['store'][:80]),'correct')
        elif r['asin']:
            a=json.load(open(W+'/amz/%s.json'%r['asin']))
            C(P,'Alternative line: %s'%txt[:150],'product table, alternative line','amazon.com/dp/%s: "%s", %s, %s, read %s UTC'%(r['asin'],(a['title'] or '')[:50],a['price'],a['avail'][:10],a['read_utc']),'correct' if a['price']==AMZ[r['asin']] else 'wrong')
        continue
    name=cells[0]; pcell=cells[1]; code=cells[2]; w='product table row "%s"'%name
    if r['asin'] and not r['go']:
        a=json.load(open(W+'/amz/%s.json'%r['asin']))
        C(P,'Price %s'%pcell,w+', Price','amazon.com/dp/%s: %s, %s, sold by %s, read %s UTC'%(r['asin'],a['price'],a['avail'][:8],(a.get('merchant') or '')[8:40],a['read_utc']),'correct' if a['price']==AMZ[r['asin']] else 'wrong')
        C(P,'Amazon link dp/%s'%r['asin'],w+', Buy link','lands on ASIN %s "%s"'%(a['asin'],(a['title'] or '')[:60]),'correct')
        C(P,'Product-name link /%s'%r['internal'],w,'HTTP 200','correct'); continue
    s=r['go']; f=fact(s); o=offers[s]['offer']
    # price
    if s=='ugreen-lightning-to-3-5mm-adapter-mfi':
        X(P,'cnv','Price $15.99 (sold out; last listed price)',w+', Price','$15.99 (sold out; last listed price)','UGREEN\'s US store no longer has this product page: us.ugreen.com/products/lightning-to-3-5mm-jack-adapter redirects to the collection /collections/audio-video-cables, so neither the price nor a sold-out notice can be read','20:01','Mark the product as delisted at UGREEN (the Amazon alternative below is live at $15.99)')
        X(P,'wrong','Buy link https://dealectric.com/go/ugreen-lightning-to-3-5mm-adapter-mfi',w+', Buy link','https://dealectric.com/go/ugreen-lightning-to-3-5mm-adapter-mfi','302 to us.ugreen.com/products/lightning-to-3-5mm-jack-adapter (= offers.json), but that URL now lands on the collection page "Adapter Cables for HDMI, USB, Audio & More" (/collections/audio-video-cables); the product is gone','20:01','Remove the buy link (or point the row at the Amazon listing dp/B07Q49SVYR)')
        C(P,'Product-name link /%s'%r['internal'],w,'HTTP 200','correct'); continue
    if s in PRICE_WRONG:
        st,t,fx=PRICE_WRONG[s]; X(P,'wrong','Price %s'%pcell,w+', Price',pcell,st,t,fx)
    else:
        ok=f['price'] is not None and abs(f['price']-o['price'])<0.005
        C(P,'Price %s'%pcell.split(' (')[0],w+', Price','%s — %s, read %s UTC'%(money(f['price']),f['how'],f['read']),'correct' if ok else 'could not verify')
    # stock notes
    if 'sold out' in pcell:
        C(P,'Stock: sold out',w+', Price','variant unavailable (Sold out) on the store, read %s UTC'%f['read'],'correct' if f['avail'] is False else 'wrong')
    elif s=='ugreen-nasync-dxp4800-pro':
        X(P,'wrong','Stock: (pre-order, ships Dec 20, 2026)',w+', Price','$679.99 (pre-order, ships Dec 20, 2026)','ai.ugreen.com: the option "DXP4800 Pro (ETD: Dec 20th)" $679.99 is marked "Sold out" (variant 46626674147522 unavailable); only the "+ UPS3000" bundle at $874.99 can be ordered','19:09','$679.99 (sold out; UGREEN labels the option "ETD: Dec 20th")')
    elif s=='ugreen-thunderbolt-5-nvme-enclosure-80gbps':
        X(P,'wrong','Stock: listed at $229.99 with no stock note (in stock implied)',w+', Price','$229.99',f['url']+' shows "Sold out" (variant unavailable); UGREEN prints "$229.99 / $159.98 with code, Save 30%, Code: UL95583" on it','19:08','$229.99 (sold out; last listed price)')
    # code
    if s in CODED:
        cd,t=CODED[s]; C(P,'Code %s, saves %s, %s after code (applied by the buy link)'%(cd,cells[3],cells[4]),w,'cart today: %s accepted, same saving and total, %s UTC'%(cd,t),'correct')
    elif s in PAGECODE:
        cd,off,tot,t=PAGECODE[s]
        X(P,'wrong','"no code applies"; after-code price %s'%cells[4],w+', Code','no code applies','UGREEN\'s own product page prints "Code: %s" for this product, and the cart accepted it without buying: %s (-%s), total %s'%(cd,cd,off,tot),t,'%s (printed on UGREEN\'s product page) | saves %s | %s after code'%(cd,off,tot))
    elif s=='ugreen-nexode-25000mah-200w-power-bank':
        X(P,'wrong','"no code applies"; after-code price $89.99',w+', Code','no code applies','UGREEN\'s site banner prints "Code: 26XMAS"; in the cart it took −$4.49 off this power bank at $89.99, total $85.50','19:19','26XMAS (UGREEN\'s banner code) | saves $4.49 | $85.50 after code')
    else:
        x=xm.get('x_'+s)
        if x and x.get('subtotal') and not x.get('off'):
            C(P,'"no code applies"',w+', Code','no product code printed on UGREEN\'s page; banner code 26XMAS took nothing off in the cart (subtotal $%s), %s UTC'%(x['subtotal'],x['read_utc']),'correct')
        elif x and x.get('off'):
            X(P,'wrong','"no code applies"; after-code price %s'%cells[4],w+', Code','no code applies','UGREEN\'s banner code 26XMAS took −$%s off this product in the cart (subtotal after $%s)'%(x['off'],x['subtotal']),x['read_utc'],'26XMAS (UGREEN\'s banner code) | saves $%s'%x['off'])
        elif f['avail'] is False:
            C(P,'"no code applies"',w+', Code','product sold out; nothing to test','correct')
        else:
            C(P,'"no code applies"',w+', Code','no product code printed on UGREEN\'s page; 26XMAS cart test did not load for this product','could not verify')
    C(P,'Buy link https://dealectric.com/go/%s'%s,w+', Buy link','302 → %s (= offers.json product); store page "%s"'%(go[s]['store'][:95],(f['title'] or '')[:50]),'correct')
    C(P,'Product-name link /%s'%r['internal'],w,'HTTP 200','correct')
for cd,t in [('UL75247','19:17'),('UL75248','19:18'),('UL55549','19:15'),('UL15976','19:15')]:
    C(P,'"Product by product" paragraph for %s (saving, before → after)'%cd,'"Product by product"','matches today\'s cart test, %s UTC'%t,'correct')
REJ={'UL35525':'Nexode 200W 25,000 mAh power bank','BFCM26':'Nexode 500W charger','UL45789':'80Gbps NVMe enclosure with fan','UL65636':'Nexode Pro 160W 5-Port','UL75250':'MagFlow Pro car charger with cooling','UL90409':'Nexode 65W travel charger'}
for cd,nm in REJ.items():
    x=xm.get('rej_'+cd)
    if x and x.get('subtotal') and not x.get('off'): C(P,'Rejected code %s (%s)'%(cd,nm),'"Codes that did not work"','still not accepted: cart subtotal $%s with no discount line, %s UTC'%(x['subtotal'],x['read_utc']),'correct')
    elif x and x.get('off'): X(P,'wrong','Rejected code %s'%cd,'"Codes that did not work"',cd,'the cart accepted %s today: −$%s'%(cd,x['off']),x['read_utc'],'move %s back to the working codes'%cd)
    else: C(P,'Rejected code %s (%s)'%(cd,nm),'"Codes that did not work"','cart test did not load','could not verify')
X(P,'cnv','Rejected code UL95583 (Thunderbolt 5 enclosure, SKU 95583), "rejected 2026-12-01"','"Codes that did not work"','UL95583 — $70 off the Thunderbolt 5 NVMe enclosure (SKU 95583) only','UGREEN\'s product page prints "Code: UL95583" again ("$159.98 with code, Save 30%"), but the enclosure is sold out, so the code could not be put through the cart','19:21','(re-test when the enclosure is back in stock)')
