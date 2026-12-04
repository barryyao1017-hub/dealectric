"""Builds a1-results.md from the reads kept in this folder (auditor a1, 2026-12-04)."""
import json, re, hashlib, urllib.parse as U, os, sys
from decimal import Decimal as Dc, ROUND_HALF_UP, ROUND_DOWN
from bf_auto import rows as BFROWS, ap_status, D, BL, AP, Q4, key, fm

OUT = '/Users/jiayiyao/Desktop/dealectric/.claude/worktrees/storecheck-2026-12-04/growth/storecheck/2026-12-04/audit/a1-results.md'
C = {}          # page -> list of (claim, where, store, verdict)
F = []          # findings
PAGES = [l.strip() for l in open('../a1.txt') if l.strip()]
for p in PAGES: C[p] = []

def add(page, claim, where, store, verdict):
    assert verdict in ('correct', 'wrong', 'inconsistent', 'cnv'), verdict
    C[page].append((claim, where, store, verdict))

def find(page, verdict, where, quote, store, utc, fix, note=None):
    F.append({'page': page, 'verdict': verdict, 'where': where, 'quote': quote, 'store': store, 'read_utc': utc, 'fix': fix, **({'note': note} if note else {})})

def cj(k):
    return json.load(open(f'chrome/{k}.json'))

# =====================================================================================================
# 1. qi2-car-charger-that-keeps-iphone-cool
# =====================================================================================================
P = 'qi2-car-charger-that-keeps-iphone-cool'
add(P, 'ESR OmniLock CryoBoost 25W: $62.99 on esrtech.com', 'header Pick, table row, best-fit table, per-watt line', 'esrtech.com buy box $62.99 (was $74.99), Add to cart, 19:01', 'correct')
add(P, '$51.66 through this link (discount attached by the link, comes off at checkout; tested 2026-12-04)', 'header Pick, table row, best-fit table', 'checkout with DEALECTRIC18: subtotal $62.99, order discount DEALECTRIC18 −$11.33, $51.66 before tax, 19:12', 'correct')
add(P, 'link /go/esr-omnilock-qi2-25w-cryoboost-car-charger', 'header, table row, best-fit table', '302 → tkqlhce (CJ) → esrtech.com/discount/DEALECTRIC18?redirect=/products/black-omnilock-magnetic-qi2-25w-air-vent-car-mount-charger = offers.json merchant_url; lands on "OmniLock Magnetic Car Charger (25W, CryoBoost, Air Vent) - Black"', 'correct')
add(P, 'name link ESR OmniLock CryoBoost 25W → /esr-omnilock-qi2-25w-cryoboost-car-charger', 'table row', '200, Dealectric product page for the same model', 'correct')
add(P, 'UGREEN MagFlow Pro Qi2 25W Car Charger with Cooling: $33.24 on us.ugreen.com, 2026-12-04', 'table row, prose "($33.24: …)"', 'us.ugreen.com buy box $33.24 (was $49.99); checkout subtotal $33.24, 19:13', 'correct')
add(P, 'link /go/ugreen-magflow-pro-qi2-25w-car-charger-cooling', 'table row, prose', '302 → awin → us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-car-charger = merchant_url; lands on "UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling", Add to Cart', 'correct')
add(P, 'name link UGREEN MagFlow Pro → /ugreen-magflow-pro-qi2-25w-car-charger-cooling', 'table row', '200, same model', 'correct')
add(P, 'UGREEN MagFlow 25W Car Charger (no fan): $39.99 on us.ugreen.com, 2026-12-04', 'table row, per-watt line', 'buy box $39.99 at 18:59; the same buy box prints "Save 27% · Code: UL55967", which takes $11.00 off at checkout: $28.99 (19:12)', 'correct')
add(P, 'link /go/ugreen-magflow-25w-magnetic-car-charger', 'table row', '302 → awin → us.ugreen.com/products/25w-magnetic-car-charger = merchant_url; lands on "UGREEN MagFlow Magnetic Wireless Car Charger 25W (MagSafe compatible)"', 'correct')
add(P, 'name link UGREEN MagFlow 25W → /ugreen-magflow-25w-magnetic-car-charger', 'table row', '200, same model', 'correct')
add(P, 'Anker Prime Wireless Car Charger AirCool (A2933): $89.99 (maker, 2026-11-13); "$89.99 on anker.com today"; "costs the most here"', 'table row, Not recommended, per-watt line', 'anker.com $89.99, "In Stock—Estimated delivery in 3 - 7 business days", 18:52; dearest of the four rows ($62.99, $33.24, $39.99)', 'correct')
add(P, 'link anker.com/products/a2933-anker-prime-25w-qi2-wireless-car-charger', 'table row (name and "Anker\'s page")', 'lands on "Anker Prime Qi2 25W Wireless Car Charger (MagGo, Air Cool, Pad)" on anker.com US, the store the row quotes', 'correct')
add(P, 'Price per watt: ESR $62.99 ÷ 19.1 W = $3.30/W; UGREEN MagFlow $39.99 ÷ 13.5 W = $2.96/W; Anker $89.99 ÷ 11.7 W = $7.69/W', 'prose', '3.298, 2.962, 7.691: arithmetic holds at the listed prices', 'correct')
add(P, 'ESR HaloLock CryoBoost 15 W: $39.99 on esrtech.com, $32.80 through this link', 'best-fit table', 'esrtech.com $39.99 (was $59.99) 19:00; checkout with DEALECTRIC18: −$7.19, $32.80 before tax, 19:12', 'correct')
add(P, 'link /go/esr-halolock-15w-wireless-car-charger-cryoboost', 'best-fit table', '302 → CJ → esrtech.com/discount/DEALECTRIC18?redirect=/products/15w-wireless-car-charger-with-cryoboost-halolock = merchant_url; lands on "15W Wireless Car Charger with CryoBoost (HaloLock) - Black"', 'correct')
add(P, 'wording of the 15 W cell: "…the ESR HaloLock CryoBoost, $39.99 at ESR today ESR 15W car charger ($39.99 on esrtech.com, $32.80 through this link…"', 'best-fit table, third row', 'the price is said twice and the brand three times in one cell', 'inconsistent')
find(P, 'inconsistent', 'best-fit table, row "iPhone 15 and earlier, 17e (15 W)"',
     'A cooled 15 W mount such as the ESR HaloLock CryoBoost, $39.99 at ESR today ESR 15W car charger ($39.99 on esrtech.com, $32.80 through this link',
     'esrtech.com: 15W Wireless Car Charger with CryoBoost (HaloLock) - Black, $39.99; $32.80 at checkout with DEALECTRIC18 (https://www.esrtech.com/products/15w-wireless-car-charger-with-cryoboost-halolock). The figures are right; the cell states the price twice and names ESR three times.', '19:12',
     'A cooled 15 W mount such as the ESR HaloLock CryoBoost ($39.99 on esrtech.com, $32.80 through this link: https://dealectric.com/go/esr-halolock-15w-wireless-car-charger-cryoboost)')
add(P, 'Sources: ESR OmniLock price $62.99 on 2026-11-13', 'sources', 'still $62.99', 'correct')
add(P, 'Sources: UGREEN MagFlow Pro car charger price $49.99 on 2026-11-13', 'sources', 'us.ugreen.com now $33.24 ($49.99 is the struck-through price); the table on the same page says $33.24', 'wrong')
find(P, 'wrong', 'sources list', 'UGREEN MagFlow Pro car charger price $49.99 on 2026-11-13',
     'us.ugreen.com sells the UGREEN MagFlow Pro Qi2 25W Magnetic Car Charger with Cooling at $33.24 (struck-through $49.99); checkout subtotal $33.24. https://us.ugreen.com/products/magflow-pro-qi2-25w-magnetic-car-charger. Dated claim (2026-11-13) whose figure no longer holds, and it contradicts the $33.24 in the page\'s own table.', '19:13',
     'UGREEN MagFlow Pro car charger price $33.24 on 2026-12-04 ($49.99 on 2026-11-13)')
add(P, 'Sources: UGREEN MagFlow 25W car charger price $39.99 on 2026-11-13', 'sources', 'still $39.99 listed', 'correct')
add(P, 'Sources: Anker A2933 price $89.99', 'sources', 'still $89.99', 'correct')
add(P, 'Sources: ESR HaloLock CryoBoost 15 W car charger price $39.99 on 2026-11-13', 'sources', 'still $39.99', 'correct')

# =====================================================================================================
# 2. ecoflow-titan-5000-plus
# =====================================================================================================
P = 'ecoflow-titan-5000-plus'
add(P, 'EcoFlow TITAN 5000 Plus: $3,699 on Amazon (checked 2026-12-04)', 'title, lead line, price box, Price line', 'amazon.com/dp/B0HN1WCQNZ buy box $3,699.00, shipper/seller EcoFlow Inc., Add to cart, 19:04', 'correct')
add(P, 'link amazon.com/dp/B0HN1WCQNZ (lead, Buy line, button)', 'lead, Buy line, button', 'opened without the tag: stays on B0HN1WCQNZ, "EF EcoFlow TITAN 5000 Plus Power Station, 5017Wh LFP, 7.2kW Up to 10kW"', 'correct')
add(P, 'Sold on Amazon.com, no code needed; "Discount code: none … any Amazon coupon shows on the Amazon page itself"', 'price box, Discount code line', 'no coupon or promo line in the Amazon buy box', 'correct')
add(P, 'structure: "The return policy for this listing could not be read (see unsourced).."', 'Warranty / Returns line', 'the page has no "unsourced" section or list to see; the sentence ends with two full stops. Amazon\'s buy box for this listing reads "Returns: Non-returnable. Transportation of this item is subject to hazardous materials regulation" (19:04)', 'wrong')
find(P, 'wrong', 'Warranty / Returns line under the Buy button', 'The return policy for this listing could not be read (see unsourced)..',
     'Nothing on the page is headed or labelled "unsourced", so the pointer leads nowhere, and the sentence ends "..". Amazon\'s buy box for B0HN1WCQNZ shows the return terms: "Returns: Non-returnable. Transportation of this item is subject to hazardous materials regulation." https://www.amazon.com/dp/B0HN1WCQNZ', '19:04',
     'Returns: Amazon lists this item as non-returnable (hazardous-materials shipping rules), read 2026-12-04.')
add(P, 'Caveat: costs more per Wh than the Jackery Explorer 5000 Plus on Amazon (arithmetic, read 2026-11-15)', 'caveats', 'TITAN $3,699.00 ÷ 5,017.6 Wh = $0.737/Wh; Jackery Explorer 5000 Plus (B0DFGLG35L) $3,499.00 ÷ 5,040 Wh = $0.694/Wh, 19:05', 'correct')
add(P, 'Caveat: costs more per Wh than the Anker SOLIX S5000 on Amazon (arithmetic, read 2026-11-15)', 'caveats', 'no Anker SOLIX S5000 listing in Amazon\'s first results page for "Anker SOLIX S5000 portable power station" (19:19); Anker\'s own store shows it sold out at $3,599.99', 'cnv')
find(P, 'cnv', 'caveats, first bullet', 'Costs more per Wh than the Jackery Explorer 5000 Plus and Anker SOLIX S5000 on Amazon (arithmetic, read 2026-11-15)',
     'Jackery half holds: Jackery Explorer 5000 Plus $3,499.00 on Amazon (seller Jackery Inc, https://www.amazon.com/dp/B0DFGLG35L) = $0.694/Wh against the TITAN\'s $0.737/Wh. Anker half could not be verified: the page gives no Amazon listing for the S5000, Amazon\'s search showed none on its first page, and ankersolix.com lists the S5000 sold out at $3,599.99 ($0.717/Wh).', '19:19',
     'Costs more per Wh than the Jackery Explorer 5000 Plus on Amazon ($3,499 for 5,040 Wh, read 2026-12-04); name the Anker S5000 only with a listing and price that can be read')

# =====================================================================================================
# 7. glinet-beryl-ax-gl-mt3000
# =====================================================================================================
P = 'glinet-beryl-ax-gl-mt3000'
add(P, '$98.99 at GL.iNet\'s official US store, verified 2026-12-04 (also title and price box)', 'title, price box, Price line', 'gl-inet.com/en-us/products/gl-mt3000: $98.99, variant "US warehouse - US+EU+UK plug", available, ADD TO CART, 19:01', 'correct')
add(P, '"…$98.99 on 2026-11-05"', 'summary line', 'still $98.99', 'correct')
add(P, 'Discount code: none listed', 'Discount code line', 'no code printed on the store page', 'correct')
add(P, 'link /go/glinet-beryl-ax-gl-mt3000 — "opens GL.iNet\'s official US store"', 'Buy line, button', '302 → awin → https://www.gl-inet.com/products/gl-mt3000/ = merchant_url; the store sends it to /en-us/products/gl-mt3000, "Beryl AX (GL-MT3000) Pocket-sized AX3000 Wi-Fi 6 Travel Router", orderable', 'correct')

# =====================================================================================================
# 6. best-usb-xlr-microphone
# =====================================================================================================
P = 'best-usb-xlr-microphone'
add(P, 'Shure MV7+: $255 on Amazon (checked 2026-12-04)', 'header Pick, table row', 'amazon.com/dp/B0CTJ7PVN1 $255.00, In Stock, ships from Amazon, 19:04', 'correct')
add(P, 'link amazon.com/dp/B0CTJ7PVN1', 'header, table row "Buy on Amazon"', 'stays on B0CTJ7PVN1, "Shure MV7+ USB-C & XLR Podcast Dynamic Microphone - Black"', 'correct')
add(P, 'name link Shure MV7+ → soundpro.com/products/shure-mv7-k', 'table row', 'right product (Shure MV7+ Black, $255.00, in stock at SoundPro) but the row quotes Amazon\'s price and its Buy link goes to Amazon', 'inconsistent')
find(P, 'inconsistent', 'table row "Shure MV7+": the product name links to SoundPro while the row reads "$255 on Amazon (checked 2026-12-04)" and "Buy on Amazon"', 'https://soundpro.com/products/shure-mv7-k',
     'The name link lands on SoundPro\'s "Shure MV7+ XLR/USB-C Hybrid Cardioid Dynamic Microphone | Color: Black", $255.00, available; the row\'s price and buy link are Amazon\'s (B0CTJ7PVN1, $255.00). Right product, different store than the one the row quotes.', '19:21',
     'Link the name to the Amazon listing the row prices (or to a Dealectric product page), and keep SoundPro in the sources')
add(P, 'Maono PD400X: $154.99 on maono.com, 2026-12-04 (also "$154.99 at Maono (2026-11-30)", prose "($154.99: …)")', 'table row, use table, prose', 'maono.com variant "Black / PD400X【Desktop Stand】" $154.99, available, 19:02', 'correct')
add(P, 'link /go/maono-pd400x-usb-xlr-dynamic-microphone', 'table row, prose', '302 → awin → maono.com/cart/40470569287745:1; that variant is "Black / PD400X【Desktop Stand】" on the merchant_url product', 'correct')
add(P, 'name link Maono PD400X → /maono-pd400x-usb-xlr-dynamic-microphone', 'table row', '200, same model', 'correct')
add(P, 'Maono PD200X: $80.99 on maono.com, 2026-12-04; "$80.99 at Maono with its BA20 boom arm (2026-12-01)"; listed as \'PD200X【BA20 Boom Arm】\' at $80.99', 'table row, use table, prose', 'maono.com variant "USB/XLR / Black / PD200X【BA20 Boom Arm】" $80.99, available, 19:02', 'correct')
add(P, 'link /go/maono-pd200x-usb-xlr-dynamic-microphone', 'table row, prose', '302 → awin → maono.com/cart/41944228692033:1; that variant is "USB/XLR / Black / PD200X【BA20 Boom Arm】"', 'correct')
add(P, 'name link Maono PD200X → /maono-pd200x-usb-xlr-dynamic-microphone', 'table row', '200, same model', 'correct')
add(P, 'RØDE PodMic USB: $184 on Amazon (checked 2026-12-04)', 'table row', 'amazon.com/dp/B0BQM4TKF7 $184.00, In Stock, seller Kellards, 19:04', 'correct')
add(P, 'link amazon.com/dp/B0BQM4TKF7', 'table row "Buy on Amazon"', 'stays on B0BQM4TKF7, "RØDE PodMic USB Dynamic Broadcast Microphone, XLR + USB-C"', 'correct')
add(P, 'name link RØDE PodMic USB → micheomusic.com/products/rode-podmic-usb-dynamic-broadcast-microphone', 'table row', 'right product ($209.00, in stock at Micheo Music) but the row quotes Amazon\'s $184', 'inconsistent')
find(P, 'inconsistent', 'table row "RØDE PodMic USB": the product name links to Micheo Music while the row reads "$184 on Amazon (checked 2026-12-04)"', 'https://www.micheomusic.com/products/rode-podmic-usb-dynamic-broadcast-microphone',
     'The name link lands on Micheo Music\'s "Rode Podmic USB Dynamic Broadcast Microphone", $209.00, in stock; the row\'s price and buy link are Amazon\'s (B0BQM4TKF7, $184.00, seller Kellards). Right product, different store and a different price than the row quotes.', '18:52',
     'Link the name to the Amazon listing the row prices, and keep Micheo Music in the sources')
add(P, 'Samson Q9U: $149.99 (SoundPro, 2026-11-21)', 'table row, price gap line', 'soundpro.com/products/samson-saq9u $149.99, available (the "Sold out" badge in the page source is hidden), 19:21', 'correct')
add(P, 'link soundpro.com/products/samson-saq9u (name and "SoundPro")', 'table row', 'lands on "Samson Q9U USB/Analog Dynamic Broadcasting Mic" at SoundPro, the store the row quotes', 'correct')
add(P, 'Price gap: MV7+ $255 − PD400X $154.99 = $100.01', 'prose', '255.00 − 154.99 = 100.01; both prices hold today', 'correct')
add(P, 'Price gap: PodMic USB $209 − PD400X $154.99 = $54.01', 'prose', 'arithmetic holds, but $209 is Micheo Music\'s price; the table on the same page prices the PodMic USB at $184 on Amazon (184 − 154.99 = $29.01)', 'inconsistent')
find(P, 'inconsistent', 'prose, "Price gap"', 'PodMic USB $209 − PD400X $154.99 = $54.01',
     'The page\'s own table prices the RØDE PodMic USB at "$184 on Amazon (checked 2026-12-04)", and Amazon shows $184.00 (B0BQM4TKF7); $209.00 is Micheo Music\'s price. With the table\'s figure the gap is $184 − $154.99 = $29.01.', '19:04',
     'PodMic USB $184 on Amazon (2026-12-04) − PD400X $154.99 = $29.01')
add(P, 'Price gap: Q9U $149.99 is $5 below the PD400X', 'prose', '154.99 − 149.99 = 5.00', 'correct')
add(P, 'Not recommended: Samson\'s own page shows the Q9U as "Coming Soon" and says "this item is unavailable"', 'Not recommended', 'samsontech.com Q9U page: "Coming Soon", "We\'re sorry, but this item is unavailable.", 18:52', 'correct')
add(P, 'Not recommended: the Maono PD400X "costs $5 more at Maono and is in stock"', 'Not recommended', '$154.99 vs $149.99; PD400X available on maono.com', 'correct')
add(P, 'Sources: Shure MV7+ black $255.00 at SoundPro (read 2026-11-17)', 'sources', 'SoundPro $255.00', 'correct')
add(P, 'Sources: RØDE PodMic USB $209.00 at Micheo Music (read 2026-11-17)', 'sources', 'Micheo Music $209.00, in stock', 'correct')
add(P, 'Sources: Samson Q9U $149.99 at SoundPro (read 2026-11-17)', 'sources', 'SoundPro $149.99', 'correct')
add(P, 'Sources: Maono PD400X $154.99 (read 2026-11-30); Maono PD200X $80.99 (read 2026-11-30)', 'sources', 'both hold', 'correct')

# =====================================================================================================
# 3. best-2000wh-solar-generator-kit-with-panels
# =====================================================================================================
P = 'best-2000wh-solar-generator-kit-with-panels'
add(P, 'ALLPOWERS R2500 V2 + SP037 400 W: $1,038.05 on iallpowers.com', 'header Pick, short answer, table row, use table, prose', 'iallpowers.com variant "R2500 V2 + SP037 Solar Panel 400W" $1,038.05, 18:52', 'correct')
add(P, 'pre-order, ships Dec 11 ("dispatches from Dec 11")', 'header, short answer, table row, prose, use table, sources', 'store: PRE-ORDER, "R2500 V2 · Estimated dispatch: from Dec 11, 2026"; checkout accepts the item (19:23)', 'correct')
add(P, '"5% off at checkout in ALLPOWERS\'s Black Friday sale" / "ALLPOWERS\'s Black Friday sale takes 5% off at checkout by itself ($986.15)"', 'header Pick, table row', 'checkout with no code: subtotal $1,038.05, order discount "WELCOME OFFER – 5% OFF YOUR FIRST ORDER" −$51.90, total $986.15 (19:09 and 19:27). The figure holds; the checkout names the line a first-order offer, and the store\'s Black Friday page lists 5% off $1,000+', 'correct')
add(P, '$913.49 through this link (discount applied by the link; tested 2026-12-04)', 'header, table row, use table', 'checkout with APBF12: −$124.56, total $913.49 (19:09, 19:23)', 'correct')
add(P, 'link /go/allpowers-r2500-v2-sp037-solar-kit', 'header, table row, use table', '302 → CJ → iallpowers.com/discount/APBF12?redirect=/products/allpowers-r2500-v2-sp037-400w-solar-panel-2500w-solar-generator-kit?variant=67800818614425 = merchant_url; that variant is the one-panel kit', 'correct')
add(P, 'name link ALLPOWERS R2500 V2 + SP037 400 W → /allpowers-r2500-v2-sp037-solar-kit', 'table row', '200, same kit', 'correct')
add(P, 'panel cost $0.97/W ($1,038.05 − $649) and $0.54/Wh', 'short answer, table row, prose', '(1038.05 − 649) ÷ 400 = 0.973; 1038.05 ÷ 1920 = 0.541; bare R2500 V2 is $649 today', 'correct')
add(P, 'bare R2500 V2 $649, pre-order with estimated dispatch from Dec 4, 2026', 'prose, sources', 'iallpowers.com "R2500 v2" $649.00, PRE-ORDER, "Estimated dispatch: from Dec 4, 2026", 18:52', 'correct')
add(P, 'BLUETTI Elite 200 V2 + 200 W: $1,199 on bluettipower.com', 'table row, prose, sources', 'bluettipower.com "BLUETTI Elite 200 V2+200W Solar" $1,199.00, 18:50', 'correct')
add(P, 'Elite 200 V2 + 200 W: pre-order, ships Jan 19; "Checked Dec 4: the 200 W panel ships Jan 19"', 'table row, alternative line', 'store: "The Elite 200 V2 is expected to ship in early January for orders placed on or after Nov. 17 (PST)" and, on this option, "*200W panel ships from 1.19"', 'correct')
add(P, '$1,139.05 through this link (Elite 200 V2 + 200 W)', 'table row', 'checkout: DEALECTRIC (−$59.95), $1,139.05 before tax, 19:11', 'correct')
add(P, 'link /go/bluetti-elite-200-v2-200w-solar-kit', 'table row', '302 → awin → bluettipower.com/cart/46645791162587:1?discount=DEALECTRIC; that variant is "BLUETTI Elite 200 V2+200W Solar" (the merchant_url product)', 'correct')
add(P, 'name link BLUETTI Elite 200 V2 + 200 W → /bluetti-elite-200-v2-200w-solar-kit', 'table row', '200, same kit', 'correct')
add(P, '$1.25/W ($1,199 − $949) and $0.58/Wh; bare Elite 200 V2 $949', 'table row, prose, sources', 'bare Elite 200 V2 $949.00 today; 250 ÷ 200 = 1.25; 1199 ÷ 2073.6 = 0.578', 'correct')
add(P, 'alternative under the 200 W row: Growatt INFINITY 2000 PRO + 1× 200 W kit, ships now, $1,048, "$151 less"', 'alternative line, prose ("What ships when", ALLPOWERS paragraph, use table)', 'growattportable.com variant "INFINITY 2000 PRO + 1*200W Solar Panel" $1,048.00, available, ADD TO CART, no ship notice, 18:56; 1,199 − 1,048 = 151; 1,048 − 1,038.05 = 9.95', 'correct')
add(P, 'link /go/growatt-infinity-2000-pro-1-200-w-solar-panel', 'alternative line', '302 → awin → growattportable.com/products/growatt-infinity-2000-pro-portable-power-station?variant=46404481253563 = merchant_url; that variant is the 1 × 200 W kit', 'correct')
add(P, 'BLUETTI Elite 200 V2 + 2 × 200 W: $1,499 on bluettipower.com', 'table row, use table, prose, sources', 'bluettipower.com "BLUETTI Elite 200 V2+2*200W Solar" $1,499.00, 18:46', 'correct')
add(P, 'Elite 200 V2 + 2 × 200 W: pre-order, ships Jan 19; "the 200 W panel set ships Jan 19"; "the 200 W panels ship Jan 19, 2027"', 'table row, alternative line, use table', 'store: station early January; "*200W panel ships from 1.19"; SP200L page: "expected to ship on Jan. 19 for orders placed on or after Nov. 26 (PST)"', 'correct')
add(P, '$1,424.05 through this link (Elite 200 V2 + 2 × 200 W)', 'table row, use table', 'checkout: DEALECTRIC (−$74.95), $1,424.05 before tax, 19:11', 'correct')
add(P, 'link /go/bluetti-elite-200-v2-2x200w-solar-kit', 'table row, use table', '302 → awin → bluettipower.com/cart/46252055363803:1?discount=DEALECTRIC; that variant is "BLUETTI Elite 200 V2+2*200W Solar"', 'correct')
add(P, 'name link BLUETTI Elite 200 V2 + 2 × 200 W → /bluetti-elite-200-v2-2x200w-solar-kit', 'table row', '200, same kit', 'correct')
add(P, '$1.38/W ($1,499 − $949) and $0.72/Wh', 'table row, prose', '550 ÷ 400 = 1.375; 1499 ÷ 2073.6 = 0.723', 'correct')
add(P, 'alternative under the 2 × 200 W and Growatt rows: Growatt INFINITY 2000 PRO + 3 × 200 W kit, ships now, $1,349', 'two alternative lines', 'growattportable.com variant "INFINITY 2000 PRO + 3*200W Solar Panel" $1,349.00, available, ADD TO CART, 19:01', 'correct')
add(P, 'link /go/growatt-infinity-2000-pro-3x200w-solar-kit', 'two alternative lines', '302 → awin → …?variant=46405190582459 = merchant_url; that variant is the 3 × 200 W kit', 'correct')
add(P, 'Growatt INFINITY 2000 PRO + 2 × 200 W: $1,199 (sold out; last listed price); bare station $799', 'table row, prose, use table, sources', 'variant "INFINITY 2000 PRO + 2*200W Solar Panel" $1,199.00, SOLD OUT; bare $799.00, ADD TO CART, 19:01', 'correct')
add(P, 'link /go/growatt-infinity-2000-pro-2x200w-solar-kit', 'table row', '302 → awin → …?variant=46404481286331 = merchant_url; the 2 × 200 W kit, shown SOLD OUT by the store and by the page', 'correct')
add(P, 'name link Growatt INFINITY 2000 PRO + 2 × 200 W → /growatt-infinity-2000-pro-2x200w-solar-kit', 'table row', '200, same kit', 'correct')
add(P, 'Growatt $1.00/W ($1,199 − $799) and $0.59/Wh', 'table row, prose', '400 ÷ 400 = 1.00; 1199 ÷ 2048 = 0.585', 'correct')
add(P, 'Jackery Solar Generator 2000 v2 (2 × SolarSaga 200 W): $1,649 with Dune White panels, in stock; standard-panel option sold out', 'table row, prose, use table, sources', 'jackery.com: "Explorer 2000 v2 + SolarSaga 200W(Dune White) x 2" $1,649.00 (no stock notice); "Explorer 2000 v2 + SolarSaga 200W x 2" $1,649.00 Sold Out, 18:52', 'correct')
add(P, 'link jackery.com/products/jackery-solar-generator-2000-v2 (name and "Jackery\'s page")', 'table row', 'lands on Jackery\'s US "Jackery Solar Generator 2000 v2" page, the store the row quotes', 'correct')
add(P, 'Jackery $1.63/W ($1,649 − $999) and $0.81/Wh; bare Explorer 2000 v2 $999, in stock', 'table row, prose, sources', 'bare $999.00, Add to cart; 650 ÷ 400 = 1.625; 1649 ÷ 2042 = 0.808', 'correct')
add(P, 'Jackery 2 × 100 W Air kit: $1,379, pre-order, ships by Feb. 1; $1.90/W; "$340.95 more than the ALLPOWERS kit"', 'prose, Not recommended, sources', 'jackery.com "Explorer 2000 v2 + 100W air x2" $1,379.00; "Bundles with 100Wair: Pre-order · Ships by Feb. 1"; 380 ÷ 200 = 1.90; 1379 − 1038.05 = 340.95', 'correct')
add(P, '"of the five kits in the table\'s rows, only the Jackery kit ships now from its maker"', 'prose "What ships when"', 'ALLPOWERS pre-order (Dec 11), BLUETTI ×2 pre-order (Jan 19), Growatt 2 × 200 W sold out, Jackery Dune White kit orderable with no notice', 'correct')
add(P, 'structure: Growatt 1 × 200 W kit "shown as the alternative under the BLUETTI Elite 200 V2 + 200 W row"; 3 × 200 W kit "as an alternative under the Growatt row"', 'prose, use table', 'both alternative lines sit under those rows', 'correct')
add(P, 'BLUETTI: Elite 200 V2 ships in early January for orders on or after Nov. 17; its 200 W panel ships Jan 19, 2027 for orders on or after Nov. 26', 'prose, sources', 'both notices on bluettipower.com today, same wording', 'correct')
add(P, 'EcoFlow DELTA 2 Max + 2 × 220 W kit "still sold out"; $1,579; 2 × 100 W rigid kit $1,369, ships within 1 week', 'prose, sources', 'us.ecoflow.com: "With 2 × 220W Solar Panel - Sold out", $1,579 in the variant data; "With 2 x 100W Rigid Solar Panel" $1,369.00, "Ships Within 1 Week", 18:52', 'correct')
add(P, 'ALLPOWERS parts: $649 + $379.05 = $1,028.05, $10 less than the kit; SP037 alone $379.05, pre-order, dispatch from Dec 7', 'prose, sources', 'SP037 flash-deal listing $379.05, PRE-ORDER, "Estimated dispatch: from Dec 7, 2026", 19:18; arithmetic holds', 'correct')
add(P, 'ALLPOWERS R2500 V2 + 600 W kit: $1,228.05, "$190 more", $0.97/W, $0.64/Wh, pre-order with dispatch from Dec 11', 'prose, sources', 'iallpowers.com $1,228.05, PRE-ORDER, "R2500 V2 · Estimated dispatch: from Dec 11, 2026", 18:52; 579.05 ÷ 600 = 0.965; 1228.05 ÷ 1920 = 0.640', 'correct')
add(P, 'BLUETTI SP200L $399 on its own; "two would be $798, $248 more than the 2 × 200 W kit charges for them"', 'prose, sources', 'bluettipower.com 200W panel $399.00, 2 × $798.00; 798 − 550 = 248', 'correct')
add(P, 'Sources: bare Elite 200 V2 $949; code DEALECTRIC takes 5% off, $47.45, for $901.55', 'sources', '$949.00 today; 5% = $47.45; DEALECTRIC accepted at BLUETTI\'s checkout today on nine other items', 'correct')
add(P, 'superlative: "The lowest price for a 2 kWh-class kit with 400 W of panels" = ALLPOWERS R2500 V2 + SP037 at $1,038.05', 'use table, first row', 'counterexample in Dealectric\'s own catalog and on the same store: ALLPOWERS R2500 V2 + 2× SE200 200 W kit (same 1,920 Wh station, 400 W of panels) $1,018.10 on iallpowers.com, pre-order with the same Dec 11 dispatch; $895.93 with APBF12 at checkout', 'wrong')
find(P, 'wrong', 'use table ("If you want"), first row', 'The lowest price for a 2 kWh-class kit with 400 W of panels',
     'ALLPOWERS R2500 V2 + 2× SE200 200 W Solar Generator Kit (offers.json id allpowers-r2500-v2-2x-se200-solar-kit): $1,018.10 on iallpowers.com, variant "R2500 v2 + 2 x SE200 Foldable Panel", PRE-ORDER, "Estimated dispatch: from Dec 11, 2026"; $895.93 at checkout with APBF12. Same 1,920 Wh station with 2 × 200 W = 400 W of panels, $19.95 below the $1,038.05 pick ($17.56 below after the code). https://iallpowers.com/products/allpowers-r2500-v2-200w-solar-panel-2500w-solar-generator-kit?variant=48908282331289', '19:22',
     'The lowest price on this page for a 2 kWh-class kit with one 400 W panel (ALLPOWERS also sells the same station with two 200 W SE200 panels for $1,018.10)')
add(P, 'superlative: Jackery Air kit is "the dearest panel watt on this page" ($1.90/W)', 'Not recommended', 'page figures: 0.97, 1.00, 1.25, 1.38, 1.63, 1.90', 'correct')

# =====================================================================================================
# 4. 1000wh-power-station-with-400w-solar-panel-bundle
# =====================================================================================================
P = '1000wh-power-station-with-400w-solar-panel-bundle'
SOLD_P1800 = 'iallpowers.com checkout for variant 48279304044697 ("P1800 + 1x SP037"): "Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT", five times between 19:10 and 19:29. The product page still shows PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026" and an Add to cart button, and the variant data says available.'
add(P, 'ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com', 'header Pick, short answer, table row, use table, sources', 'product page $698.00 (18:51, 19:20)', 'correct')
add(P, 'P1800 + SP037: pre-order, ships Dec 7; "arrives in December"; "delivered in December"', 'header Pick, short answer, table row, use table, prose, sources', SOLD_P1800, 'wrong')
find(P, 'wrong', 'header Pick line; table row "ALLPOWERS P1800 + SP037 400 W"; short answer; use table row "Lowest outlay…"', 'ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com, 5% off a first order at ALLPOWERS\'s checkout by itself ($663.10), which a code replaces, $628.20 through this link; pre-order, ships Dec 7',
     SOLD_P1800 + ' https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel', '19:29',
     'ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com; the product page takes it as a pre-order (dispatch from Dec 7) but ALLPOWERS\'s checkout rejects it as sold out (checked 2026-12-04)')
add(P, '"5% off a first order at ALLPOWERS\'s checkout by itself ($663.10), which a code replaces"', 'header Pick, table row', 'cannot reach a total: the checkout removes the kit as sold out. (On other ALLPOWERS items the no-code line is "WELCOME OFFER – 5% OFF YOUR FIRST ORDER", and a code replaces it.)', 'cnv')
find(P, 'cnv', 'header Pick line; table row "ALLPOWERS P1800 + SP037 400 W"', '5% off a first order at ALLPOWERS\'s checkout by itself ($663.10), which a code replaces',
     'The checkout shows no total for this kit: it lists "P1800 + 1x SP037" as SOLD OUT and removes it. 698 × 0.95 = 663.10 is right as arithmetic.', '19:27',
     'Hold the figure until the kit can be checked out again')
add(P, '$628.20 through this link / "$628.20 with code DEALECTRIC10"', 'header, short answer, table row, use table, alternative line', 'cannot reach a total: checkout with DEALECTRIC10 removes the kit as sold out (19:10, 19:25, 19:29). DEALECTRIC10 itself works on 21 other ALLPOWERS items today', 'cnv')
find(P, 'cnv', 'header Pick line; short answer; table row; alternative line under the BLUETTI AC180 + 200 W row', '$628.20 through this link',
     'ALLPOWERS\'s checkout with DEALECTRIC10 shows "P1800 + 1x SP037 — SOLD OUT" and no total. 698 × 0.90 = 628.20 is right as arithmetic, and DEALECTRIC10 took 10% off 21 other ALLPOWERS items at checkout today.', '19:29',
     'Hold the after-code price until the kit can be checked out again')
add(P, 'link /go/allpowers-p1800-sp037-solar-kit', 'header, short answer, table row, use table, alternative line', '302 → CJ → iallpowers.com/discount/DEALECTRIC10?redirect=/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel = merchant_url; lands on the right kit (which then cannot be checked out)', 'correct')
add(P, 'name link ALLPOWERS P1800 + SP037 400 W → /allpowers-p1800-sp037-solar-kit', 'table row', '200, same kit', 'correct')
add(P, 'superlative: P1800 kit is "the lowest outlay for 1 kWh + 400 W on this page"', 'short answer, use table', '$698 against $1,232, $1,168 and $1,043.10 on the page (the kit itself fails at checkout, see the stock finding)', 'correct')
add(P, 'BLUETTI AC180 + 2 × 200 W: $1,232 on bluettipower.com', 'table row, prose, sources', 'bluettipower.com variant "AC180+2*200W Solar | 1800W,1152Wh,400W Solar Kit" US$1,232.00, 19:13', 'correct')
add(P, 'AC180 + 2 × 200 W: pre-order, ships Jan 20, the date given for the 200 W panel', 'short answer, table row, use table, sources', 'store: "AC180 ships from 12.24. 200W and 350W Solar Panel ships from 1.20. All others ship as normal."', 'correct')
add(P, 'link /go/bluetti-ac180-2x200w-solar-kit', 'table row', '302 → awin → bluettipower.com/cart/45791800885467:1; that variant is the AC180 + 2 × 200 W kit', 'correct')
add(P, 'name link BLUETTI AC180 + 2 × 200 W → /bluetti-ac180-2x200w-solar-kit', 'table row', '200, same kit', 'correct')
add(P, 'ALLPOWERS S2000 Pro + SP037 400 W: $1,043.10 on iallpowers.com; pre-order, ships Dec 7', 'table row, use table, prose, sources', 'iallpowers.com $1,043.10, PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026", 18:54; checkout accepts it', 'correct')
add(P, '"ALLPOWERS\'s Black Friday sale takes 5% off at checkout by itself ($990.95)" (S2000 Pro kit)', 'table row', 'checkout with no code: "WELCOME OFFER – 5% OFF YOUR FIRST ORDER" −$52.15, total $990.95 (19:26). The figure holds, but the row two lines up calls the same checkout line "5% off a first order"', 'inconsistent')
find(P, 'inconsistent', 'table rows "ALLPOWERS P1800 + SP037 400 W" and "ALLPOWERS S2000 Pro + SP037 400 W"', 'ALLPOWERS\'s Black Friday sale takes 5% off at checkout by itself ($990.95)',
     'ALLPOWERS\'s checkout with no code: subtotal $1,043.10, order discount "WELCOME OFFER – 5% OFF YOUR FIRST ORDER" −$52.15, total $990.95. The amount is right. The page describes the same checkout line two ways: "5% off a first order" on the P1800 row and "Black Friday sale" on the S2000 Pro row; the checkout\'s own name for it is the first-order welcome offer (its Black Friday line reads "SPEND $1,500+ – GET AN EXTRA 7% OFF" and starts at $1,500).', '19:26',
     'ALLPOWERS\'s checkout takes 5% off a first order by itself ($990.95)')
add(P, '$917.93 through this link (S2000 Pro + SP037)', 'table row, use table', 'checkout with APBF12: −$125.17, total $917.93 (19:10, 19:22)', 'correct')
add(P, 'link /go/allpowers-s2000-pro-sp037-solar-kit', 'table row, use table', '302 → CJ → iallpowers.com/discount/APBF12?redirect=/products/allpowers-solar-generator-kit-2400w-s2000-pro-sp037-400w-solar-panel = merchant_url', 'correct')
add(P, 'name link ALLPOWERS S2000 Pro + SP037 400 W → /allpowers-s2000-pro-sp037-solar-kit', 'table row', '200, same kit', 'correct')
add(P, 'BLUETTI AC180 + 200 W kit: $769 on bluettipower.com; pre-order, ships Jan 20', 'table row, prose', 'variant "AC180+200W Solar" $769.00; "200W and 350W Solar Panel ships from 1.20"', 'correct')
add(P, '$730.55 through this link (AC180 + 200 W)', 'table row, prose', 'checkout: DEALECTRIC (−$38.45), $730.55 before tax, 19:11', 'correct')
add(P, 'link /go/bluetti-ac180-200w-solar-kit', 'table row, prose', '302 → awin → bluettipower.com/cart/45427542491355:1?discount=DEALECTRIC; that variant is "AC180+200W Solar"', 'correct')
add(P, 'name link "BLUETTI AC180 + 200 W kit, plus a second SP200L" → /bluetti-ac180-200w-solar-kit', 'table row', '200, the AC180 + 200 W kit page', 'correct')
add(P, '"add a $399 SP200L (read 2026-11-18) for 400 W ($1,168 total)"', 'table row, prose, sources', 'SP200L $399.00 today; 769 + 399 = 1,168', 'correct')
add(P, 'alternative line: "Close match that ships sooner (Dec 7): ALLPOWERS P1800 + SP037 400 W Solar Generator Kit … $628.20 with code DEALECTRIC10"', 'alternative line under the BLUETTI AC180 + 200 W row', SOLD_P1800, 'wrong')
find(P, 'wrong', 'alternative line under the table row "BLUETTI AC180 + 200 W kit, plus a second SP200L"', 'Close match that ships sooner (Dec 7): ALLPOWERS P1800 + SP037 400 W Solar Generator Kit, same 1,800 W LiFePO4, 1,024 Wh vs 1,152 Wh, 400 W panel vs 200 W, $628.20 with code DEALECTRIC10',
     SOLD_P1800, '19:29',
     'Drop the alternative, or name one that passes checkout (for example ALLPOWERS P1800 + SP039 600 W kit, $798, pre-order with dispatch from Dec 7, $718.20 with DEALECTRIC10 at checkout today)')
add(P, 'Cost per delivered Wh: $1,232 ÷ 980 = $1.26; $1,168 ÷ 980 = $1.19; $1,043.10 ÷ 920 = $1.13 ("the lowest of the three priced above")', 'prose, use table', '1.257, 1.192, 1.134', 'correct')
add(P, 'Bundle against parts (BLUETTI): $499 AC180 + 2 × $399 = $1,297, bundle saves $65; $769 + $399 = $1,168, $64 under the bundle', 'prose, sources', 'AC180 $499.00 and SP200L $399.00 today; arithmetic holds', 'correct')
add(P, 'Bundle against parts (ALLPOWERS): $439 P1800 + $379.05 SP037 = $818.05, the $698 kit saves $120.05; SP037 alone is a pre-order shipping Dec 7', 'prose, use table, sources', 'P1800 $439.00 (18:51), SP037 $379.05, PRE-ORDER, dispatch from Dec 7; arithmetic holds', 'correct')
add(P, 'The Anker kit: "Anker\'s US page lists the C1000 Gen 2 + 400 W bifacial bundle as shipping from early December, but showed no price on 2026-11-08"', 'prose, sources', 'ankersolix.com/products/c1000-gen2 today: one option only (the station, $699.99, "Go Without Solar"), and "Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks." (18:59)', 'wrong')
find(P, 'wrong', 'prose, paragraph "The Anker kit."; sources line for ankersolix.com', 'Anker\'s US page lists the C1000 Gen 2 + 400 W bifacial bundle as shipping from early December, but showed no price on 2026-11-08',
     'ankersolix.com/products/c1000-gen2: the Select Options list shows only "Anker SOLIX C1000 Gen 2 Portable Power Station $699.99"; no 400 W bundle option is offered, and the page says "Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks." Dated claim (2026-11-08) that no longer holds: early December has arrived and the store gives a 5–9 week wait.', '18:59',
     'Anker\'s US page no longer offers a C1000 Gen 2 + 400 W bundle (2026-12-04); the station alone is $699.99 and all C1000 Gen 2 orders ship within 5–9 weeks')
add(P, 'Sources: AC180 $499 (read 2026-12-01); AC180 + 200W kit $769; both kits listed as shipping Jan 20, 2027', 'sources', 'all three hold today', 'correct')
add(P, 'Sources: ALLPOWERS P1800 alone $439; SP037 400 W $379.05, pre-order shipping Dec 7; S2000 Pro + SP037 kit $1,043.10, pre-order shipping Dec 7', 'sources', 'all hold today', 'correct')

# =====================================================================================================
# 5. black-friday-power-station-deals (generated from the reads)
# =====================================================================================================
P = 'black-friday-power-station-deals'
NL = {o['link']: o for o in json.load(open('namelinks.json'))}
CK = json.load(open('chrome_keys.json'))

def canon(s):
    s = s.replace('early-', 'early ').replace('Late-', 'late ').replace('Jan. ', 'Jan ').replace('Dec. ', 'Dec ')
    toks = set()
    for a, b in ((r'\b1\.19\b', 'Jan 19'), (r'\b1\.20\b', 'Jan 20'), (r'\b12\.24\b', 'Dec 24'), (r'\b12\.25\b', 'Dec 25'), (r'\bJan 19\b', 'Jan 19'), (r'\bJan 20\b', 'Jan 20'), (r'\bDec 24\b', 'Dec 24'), (r'\bDec 28\b', 'Dec 28'),
                 (r'early January', 'early January'), (r'mid-January', 'mid-January'), (r'late January', 'late January'), (r'early February', 'early February'), (r'mid-February', 'mid-February'),
                 (r'late February', 'late February'), (r'early March', 'early March'), (r'late December', 'late December')):
        if re.search(a, s, re.I): toks.add(b)
    return toks
ORDER = ['Dec 24', 'Dec 25', 'late December', 'Dec 28', 'early January', 'mid-January', 'Jan 19', 'Jan 20', 'late January', 'early February', 'mid-February', 'late February', 'early March']

def bl_store(x):
    """store text and tokens for a BLUETTI row"""
    ns = [n for n in x['notices'] if re.search(r'ship|restock|sold out|out of stock', n, re.I)]
    if x['final'] == key('https://www.bluettipower.com/products/ac180'):
        ns = ['AC180 ships from 12.24.', '200W and 350W Solar Panel ships from 1.20.', 'All others ship as normal.']
    foot = x.get('foot2') or x.get('foot') or []
    foot = [f for f in foot if 'ship' in f.lower()]
    ns = [n for n in ns if n not in ('Out of Stock', 'TEMPORARILY OUT OF STOCK', '- sold out -') and 'we will ship you' not in n and 'PV120' not in n]
    return ns, foot

# manual overrides for stock: slug -> (store, verdict)
STOCK = {
 'bluetti-ac180': ('"AC180 ships from 12.24. 200W and 350W Solar Panel ships from 1.20. All others ship as normal."; orderable', 'correct'),
 'bluetti-ac180-2-pack': ('"AC180 ships from 12.24. … All others ship as normal."; orderable', 'correct'),
 'bluetti-ac180-charger-2-bundle': ('"AC180 ships from 12.24. … All others ship as normal."; orderable', 'correct'),
 'bluetti-ac180-100w-solar-kit': ('"AC180 ships from 12.24. 200W and 350W Solar Panel ships from 1.20. All others ship as normal." (the 100 W panel is not named); orderable', 'correct'),
 'bluetti-ac200l': ('bluettipower.com labels the AC200L "Discontinued" under its $899.00 option (rendered 19:16); variant data: not available', 'wrong'),
 'bluetti-ac180-charger-1-bundle': ('bundle option "AC180+BLUETTI Charger 1" US$748.00, orderable, no ship notice on its page; BLUETTI\'s AC180 page says "AC180 ships from 12.24", which the page repeats on the AC180, AC180 × 2, AC180 + Charger 2 and AC180 + 100 W rows but not here', 'inconsistent'),
 'bluetti-pioneer-na-2x200w-solar-kit': ('orderable; the page data carries the 200 W panel notice "expected to ship on Jan. 19 for orders placed on or after Nov. 26 (PST)"', 'correct'),
 'bluetti-elite-200-v2-charger-1-200w-solar-kit': ('station: "expected to ship in early January for orders placed on or after Nov. 17"; 200 W panel "ships from 1.19"', 'correct'),
 'bluetti-premium-100-v2-200w-solar-kit': ('"200W Solar Panel ships Nov. 18th; 350W Solar Panel ships Nov. 9th. All others ship as normal." and a Pre-Order label; Add to cart', 'correct'),
 'bluetti-3-energypro-6k-at1-smart-distribution-panel': ('variant data: available; no ship notice (the product URL redirects to the EnergyPro 6K overview page)', 'correct'),
 'bluetti-elite-30-v2': ('"Deep Gray: Ships in early January / Light Gray: Ships on Dec. 28."; the linked variant "Elite 30 V2" is $299.99 and checks out', 'correct'),
 'bluetti-elite-30-v2-60w-solar-kit': ('"Deep Gray: Ships in early January / Light Gray: Ships on Dec. 28."; "*60W Solar Panel ships from 12.25"', 'correct'),
 'bluetti-elite-30-v2-100w-solar-kit': ('"Deep Gray: Ships in early January / Light Gray: Ships on Dec. 28."; "*Solar Charging Cable ships in mid-January."', 'correct'),
 'allpowers-r3500-sp039-solar-kit': ('kit option "R3500+SP039 600W Solar Panel" carries no PRE-ORDER tag; the SP039 panel on the same page: "PRE-ORDER · Estimated dispatch from Dec 7, 2026" (kit ships with its latest part); checkout accepts it', 'correct'),
 'allpowers-r3500-2x-sp039-solar-kit': ('kit option "R3500+2PCS SP039 600W Solar Panel" carries no PRE-ORDER tag, but the SP039 panel on the same store page reads "PRE-ORDER · Estimated dispatch from Dec 7, 2026", and the page\'s own one-panel row says "pre-order, ships Dec 7"', 'inconsistent'),
 'allpowers-volix-p300-100w-solar-kit': ('kit option "P300 + SE100 Laminated Panel" carries no PRE-ORDER tag, but the VOLIX P300 station in it is "PRE-ORDER · Estimated dispatch: from Dec 15, 2026" on its own listing, as the page\'s own VOLIX P300 row says', 'inconsistent'),
 'allpowers-p1800-sp037-solar-kit': ('product page: PRE-ORDER, "SP-037 · Estimated dispatch: from Dec 7, 2026", Add to cart; checkout: "Out of stock … P1800 + 1x SP037 SOLD OUT", five times 19:10–19:29', 'wrong'),
 'allpowers-p1800-sf200-solar-kit': ('product page: no notice, Add to cart; checkout: "Out of stock … P1800 + 1x SF200 SOLD OUT" at 19:25 and 19:29', 'wrong'),
 # other brands
 'anker-solix-c1000-gen-2-ankersolix': ('ankersolix.com: "Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks." Add to Cart; no pre-order label and no February date', 'wrong'),
 'anker-solix-e10-power-module-2-battery': ('ankersolix.com: "E10 system (No Power Dock): in stock in CA/TX only; other states ship mid-Jan." Add to Cart', 'wrong'),
 'anker-solix-e10-2-power-module-4-battery-power-dock': ('"With Power Dock: CA/TX — system ships now, Dock follows early Jan. Other states — ships together mid-Jan"', 'correct'),
 'anker-solix-s2000': ('"Orders placed on or after Nov. 26 will ship within 7-13 weeks." Add to Cart', 'correct'),
 'anker-solix-everfrost-2-40l': ('Add to Cart, "Estimated dispatch time varies by product", no notice', 'correct'),
 'anker-solix-s5000': ('Sold Out, Notify Me', 'correct'),
 'anker-solix-f3800-plus': ('Sold Out on all three options', 'correct'),
 'natures-generator-150w-wind-turbine': ('"Shipping Notice: Due to high demand, orders are expected to ship around mid December 2026." Add to cart (the store does not call it a pre-order; the date matches)', 'correct'),
 'tenergy-t320-300wh-power-station': ('"In Stock (Free Shipping) · Order now to ship in 1 Business Day"', 'correct'),
}
PRICE_MANUAL = {  # stores without Shopify variant data
 'anker-solix-c1000-gen-2-ankersolix': ('$699.99', 'correct'), 'anker-solix-e10-power-module-2-battery': ('$5,999.00 (was $6,299.00) on the selected option', 'correct'),
 'anker-solix-e10-2-power-module-4-battery-power-dock': ('$13,798.00 (was $14,098.00) on the selected option', 'correct'), 'anker-solix-everfrost-2-40l': ('$799.99', 'correct'),
 'anker-solix-s2000': ('$999.99', 'correct'), 'anker-solix-s5000': ('"Total Price $3,599.99" under a Sold Out button', 'correct'),
 'anker-solix-f3800-plus': ('the store shows no price while sold out', 'cnv'), 'tenergy-t320-300wh-power-station': ('"You Pay: $225.99"', 'correct'),
 'bluetti-3-energypro-6k-at1-smart-distribution-panel': ('the product URL redirects to the EnergyPro 6K overview page, which shows no price; the store\'s variant data for "3*EnergyPro 6K + AT1" says $15,430.00', 'cnv'),
}
CODE_MANUAL = {}
bf_stats = {'rows': 0}

def store_variant(slug):
    mu = D[slug]['merchant_url']; host = U.urlparse(mu).netloc
    if 'bluetti' in host:
        v = BL[slug]['v']; return v['price'], v['available'], v['title'], '18:46–18:52'
    if 'iallpowers' in host:
        a = AP[slug]; return a['price'], a['avail'], a['vtitle'], ap_status(slug)['utc']
    o = cj(key(mu))
    try: js = json.loads(o['js'])
    except Exception: return None, None, None, o.get('utc')
    mv = U.parse_qs(U.urlparse(mu).query).get('variant', [None])[0]
    m = re.search(r'/cart/(\d+):1', D[slug]['store'])
    want = int(m.group(1)) if m else (int(mv) if mv else None)
    v = next((x for x in js['variants'] if x['id'] == want), None) or js['variants'][0]
    return v['price'] / 100, v['available'], v['title'], o.get('utc')

CODE_LIVE = {
 'APBF12': 'APBF12 accepted at ALLPOWERS\'s checkout on every available $1,000+ row (19:21–19:23)',
 'DEALECTRIC10': 'DEALECTRIC10 accepted at ALLPOWERS\'s checkout (19:23–19:26)',
 'DEALECTRIC': 'DEALECTRIC accepted at BLUETTI\'s checkout on nine items today (19:10–19:32), 5% each',
 'DEALECTRIC5': 'DEALECTRIC5 accepted at Nature\'s Generator\'s checkout on the L3600 (−$74.99, $1,425.00, 19:12)',
 'BK08': 'BK08 accepted at BougeRV\'s checkout',
 'BVBF07': 'BVBF07 accepted at BougeRV\'s checkout',
 'BS7HMBHPDPYF': 'BS7HMBHPDPYF accepted at JJNSOLAR\'s checkout on the 200 W panel (−$8.94, $140.06, 19:12)',
}
bl_review = []
for x in BFROWS:
    slug, r, brand = x['slug'], x['r'], x['brand']
    nm = x['name']; where = f'table row "{nm}"'
    price, avail, vtitle, utc = store_variant(slug)
    # ---- price
    if slug in PRICE_MANUAL:
        st, vd = PRICE_MANUAL[slug]
    elif price is None:
        st, vd = 'no variant data read', 'cnv'
    else:
        st = f'{fm(price)} ("{vtitle}")'; vd = 'correct' if Dc(str(price)) == x['claim_price'] else 'wrong'
    add(P, f'{nm}: store price {fm(x["claim_price"])}', where + ', Store price', st + f', {utc}', vd)
    if vd == 'wrong':
        find(P, 'wrong', where + ', Store price', r['price'], st, (utc or '')[:5], f'{fm(price)}')
    if vd == 'cnv':
        find(P, 'cnv', where + ', Store price', r['price'].split(' // ')[0], st + f' ({D[slug]["merchant_url"]})', (utc or '18:59')[:5],
             'Keep "last listed price" only with the date it was last read' if 'f3800' in slug else 'State the price with the page a shopper can see it on, or link the EnergyPro order page')
    # ---- stock
    cs = x['claim_stock']
    claim_txt = f'{nm}: {cs}' if cs else f'{nm}: no stock note (orderable now)'
    if slug in STOCK:
        st, vd = STOCK[slug]
    elif brand == 'ALLPOWERS':
        s = ap_status(slug); q = Q4.get('co_ap_' + slug, {})
        if s['sold']: st = 'Sold out on the product page; variant not available'
        elif s['pre']: st = f'PRE-ORDER, "{s["disp"]}"'
        else: st = 'no pre-order tag, Add to cart'
        if q.get('total'): st += f'; checkout accepts it ({q["utc"]})'
        if cs.startswith('sold out'): vd = 'correct' if s['sold'] else 'wrong'
        elif not cs: vd = 'correct' if (not s['pre'] and not s['sold']) else 'wrong'
        elif 'unannounced' in cs:
            m = re.search(r'from (\w{3}) (\d+), 2026', s['disp'] or '')
            past = bool(m) and (m.group(1) in ('Oct', 'Nov') or (m.group(1) == 'Dec' and int(m.group(2)) < 4))
            vd = 'correct' if (s['pre'] and past) else 'wrong'
        else:
            m = re.search(r'ships (Dec \d+)', cs)
            vd = 'correct' if (s['pre'] and m and (m.group(1) + ',') in (s['disp'] or '')) else 'wrong'
        if q.get('soldout'): vd = 'wrong'
    elif brand == 'BLUETTI':
        b = BL[slug]; ns, foot = bl_store(b)
        st = ('; '.join(f'"{n}"' for n in ns + foot) or 'no ship notice') + ('; orderable' if b['v']['available'] else '; not available (Out of Stock)')
        toks = canon(' '.join(ns + foot))
        if cs.startswith('sold out'): vd = 'correct' if not b['v']['available'] else 'wrong'
        elif not cs: vd = 'correct' if (b['v']['available'] and not toks) else 'REVIEW'
        else:
            ct = canon(cs)
            latest = max(toks, key=ORDER.index) if toks else None
            vd = 'correct' if (b['v']['available'] and ct and latest in ct) else 'REVIEW'
        bl_review.append((slug, cs, st, vd))
    else:
        o = cj(key(D[slug]['merchant_url'])); t = o.get('text') or ''
        if cs.startswith('sold out'):
            st = 'Sold out on the store page; variant not available'; vd = 'correct' if avail is False else 'REVIEW'
        elif not cs:
            st = 'orderable (Add to cart), no ship notice'; vd = 'correct' if avail else 'REVIEW'
        else:
            st, vd = 'REVIEW', 'REVIEW'
    add(P, claim_txt, where + ', Store price cell', st, vd if vd != 'REVIEW' else 'cnv')
    x['stock_v'] = vd; x['stock_store'] = st
    # ---- code
    code_cell = r['code']
    if not code_cell.startswith('no code'):
        m = re.match(r'(\S+), \$([\d,.]+) \((\d+)%\)', code_cell); code, sv, pct = m.group(1), Dc(m.group(2).replace(',', '')), Dc(m.group(3))
        exp = x['claim_price'] * pct / 100
        ok_ar = sv in (exp.quantize(Dc('0.01'), ROUND_HALF_UP), exp.quantize(Dc('0.01'), ROUND_DOWN)) and x['claim_price'] - sv == x['after']
        q = Q4.get('co_ap_' + slug, {})
        if brand == 'OSCAL':
            st = f'{pct}% of {fm(x["claim_price"])} = {fm(exp)} holds as arithmetic; every OSCAL power station is sold out, so the code cannot be put through a cart'; vd = 'cnv'
        elif q.get('soldout'):
            st = 'checkout removes the kit as sold out, so no after-code total can be read; arithmetic holds'; vd = 'cnv'
        elif q.get('total'):
            st = f'checkout total {q["total"]} with {code} ({q["utc"]})'; vd = 'correct' if q['total'] == fm(x['after']) else 'wrong'
        elif slug == 'bougerv-crx3-30qt-240wh':
            st = 'checkout (19:11): the store adds a $12.89 "Worry-Free Purchase" line, subtotal $402.88, BVBF07 −$28.20; 7% of the $389.99 fridge alone is $27.30, so $362.69 after the code'; vd = 'wrong'
        elif slug == 'bougerv-crd2-v2-43qt-240wh':
            st = 'checkout (19:12): the store adds a $9.29 "Worry-Free Purchase" line, subtotal $489.28, BVBF07 −$34.24; 7% of the $479.99 fridge alone is $33.60, so $446.39 after the code'; vd = 'wrong'
        elif slug == 'bougerv-shadepower-200w':
            st = 'checkout: BK08 (−$19.19), discounted price $220.80 (19:11)'; vd = 'correct'
        elif slug in ('bougerv-crs-79qt-dual-zone', 'bougerv-23qt-portable-fridge'):
            st = f'checkout (19:28): BVBF07 accepted; with the store\'s auto-added protection line the discount reads {"−$34.24 on $489.28" if "crs" in slug else "−$11.12 on $158.88"}; 7% of the item alone matches the row within a cent'; vd = 'correct'
        else:
            live = CODE_LIVE.get(code, '')
            st = f'{pct}% of {fm(x["claim_price"])} = {fm(exp)}; {fm(x["claim_price"])} − {fm(sv)} = {fm(x["after"])}; {live}' + ('' if avail else ' (this item is sold out and cannot be carted)')
            vd = 'correct' if ok_ar else 'wrong'
            if slug in ('bluetti-elite-300-2x200w-solar-kit', 'bluetti-elite-200-v2-200w-solar-kit', 'bluetti-elite-200-v2-2x200w-solar-kit', 'bluetti-ac180-200w-solar-kit', 'bluetti-elite-30-v2', 'bluetti-ac180-charger-1-bundle', 'natures-generator-l3600-expandable-power-station', 'jjnsolar-200w-n-type-bifacial-solar-panel'):
                st = f'checkout: {code} takes {fm(sv)}, {fm(x["after"])} before tax'
        add(P, f'{nm}: {code} takes {fm(sv)} ({pct}%), {fm(x["after"])} after code', where + ', Best tested code / Price after code', st, vd)
        x['code_v'] = vd; x['code_store'] = st
    else:
        TESTED = {
         'bluetti-ac180-2x200w-solar-kit': ('checkout (19:11): DEALECTRIC (−$61.60), discounted price $1,170.40', 'wrong'),
         'bluetti-elite-400-500w-solar-kit': ('checkout (19:31): DEALECTRIC (−$112.45), discounted price $2,136.55', 'wrong'),
         'bluetti-elite-400-2x350w-solar-kit': ('checkout (19:32): DEALECTRIC (−$122.40), discounted price $2,325.60', 'wrong'),
         'natures-generator-150w-wind-turbine': ('checkout (19:28): DEALECTRIC5 (−$27.49), discounted price $522.50', 'wrong'),
         'bougerv-arch2-200w': ('checkout (19:28, 19:28, 19:31): "Discount code GGP10 (−$24.99)", discounted price $225.00, whatever code was passed in', 'wrong'),
        }
        if slug in TESTED:
            st, vd = TESTED[slug]
            add(P, f'{nm}: no code applies, {fm(x["after"])}', where + ', Best tested code / Price after code', st, vd)
            x['code_v'] = vd; x['code_store'] = st
    # ---- buy link
    d = D[slug]
    net = {'www.awin1.com': 'awin', 'www.tkqlhce.com': 'CJ', 'click.linksynergy.com': 'Rakuten'}[d['loc_kind']]
    tgt = d['store'].replace('https://', '')
    if slug == 'bluetti-3-energypro-6k-at1-smart-distribution-panel':
        st = '302 → awin → bluettipower.com/products/3-energypro-6k-at1 = merchant_url, but the store redirects that address to /pages/energypro-6k-home-energy-storage-system, an overview page with "Order Now" and "Free Consultation" and no price or 3-unit bundle'; vd = 'wrong'
    else:
        kind = 'cart link holding the row\'s variant' if '/cart/' in tgt else ('product page' + (' through /discount/' + d['disc'] if d['disc'] else ''))
        st = f'302 → {net} → {tgt[:110]} ({kind}); matches offers.json merchant_url; "{vtitle}"'; vd = 'correct'
    add(P, f'{nm}: buy link /go/{slug}', where + ', Buy link', st, vd)
    x['link_v'] = vd; x['link_store'] = st
    # ---- name link
    nl = NL[r['name_link'][0]]
    add(P, f'{nm}: name link {r["name_link"][0]}', where + ', Product', f'{nl["code"]}, Dealectric page "{nl["h1"][:70]}"', 'correct' if nl['code'] == '200' else 'wrong')

if '--review' in sys.argv:
    for b in bl_review:
        print('BL', b[3], '|', b[0], '|', b[1] or '-', '|', b[2][:230])
    for x in BFROWS:
        if x.get('stock_v') == 'REVIEW': print('REVIEW', x['slug'], x['claim_stock'], '|', x['stock_store'])

# ---- BF findings (stock)
def row_quote(x): return x['r']['price'].split(' // ')[0]
BYS = {x['slug']: x for x in BFROWS}
def bf_find(slug, verdict, col, store, utc, fix, quote=None):
    x = BYS[slug]
    q = quote or (row_quote(x) if x['claim_stock'] else x['name'])
    w = f'table row "{x["name"]}", {col}' + ('' if (quote or x['claim_stock']) else f' (the cell reads "{row_quote(x)}" with no stock note)')
    find(P, verdict, w, q, store, utc, fix)

bf_find('allpowers-p1800-sp037-solar-kit', 'wrong', 'Store price cell (stock)', SOLD_P1800 + ' https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-400w-solar-panel', '19:29',
        '$698 (the product page takes it as a pre-order with dispatch from Dec 7, but ALLPOWERS\'s checkout rejects it as sold out, checked 2026-12-04)')
bf_find('allpowers-p1800-sf200-solar-kit', 'wrong', 'Store price cell (stock)',
        'iallpowers.com checkout for variant 48279218028697 ("P1800 + 1x SF200"): "Out of stock — These items are no longer available and will be removed from your cart … SOLD OUT" at 19:25 and 19:29. The product page shows $638.00 with an Add to cart button and no notice. https://iallpowers.com/products/allpowers-1800w-solar-generator-p1800-1024wh-with-200w-solar-panel', '19:29',
        '$638 (ALLPOWERS\'s checkout rejects it as sold out, checked 2026-12-04)')
bf_find('allpowers-r3500-2x-sp039-solar-kit', 'inconsistent', 'Store price cell (stock)',
        'iallpowers.com, kit page: neither "R3500+SP039 600W Solar Panel" ($1,993.10) nor "R3500+2PCS SP039 600W Solar Panel" ($2,562.15) carries a PRE-ORDER tag; the SP039 panel listed on the same page reads "PRE-ORDER · Estimated dispatch from Dec 7, 2026". The page\'s one-panel row says "$1,993.10 (pre-order, ships Dec 7)" and this two-panel row, with the same panel, says nothing. https://iallpowers.com/products/allpowers-r3500-solar-generator-power-station-3200w-3168wh-with-sp039-600w-solar-panel?variant=43451064320153', '18:53',
        '$2,562.15 (pre-order, ships Dec 7), to match the one-panel row; or drop the note from both if ALLPOWERS confirms the kits ship now')
bf_find('allpowers-volix-p300-100w-solar-kit', 'inconsistent', 'Store price cell (stock)',
        'iallpowers.com, kit page: "P300 + SE100 Laminated Panel" $226.10 with no PRE-ORDER tag; the VOLIX P300 station on its own listing: "PRE-ORDER · P300 · Estimated dispatch: from Dec 15, 2026", which the page\'s own VOLIX P300 row repeats ("$139 (pre-order, ships Dec 15)"). The kit contains that station. https://iallpowers.com/products/volix-p300-100w-solar-panel?variant=46146600599705', '18:55',
        '$226.10 (the P300 station in the kit is a pre-order, ships Dec 15)')
bf_find('bluetti-ac200l', 'wrong', 'Store price cell (stock)',
        'bluettipower.com/products/ac200l-portable-power-station: the $899.00 option is labelled "Discontinued" (as are the AC200L + B300K bundles); variant data says not available.', '19:16',
        '$899 (discontinued; last listed price)')
bf_find('bluetti-ac180-charger-1-bundle', 'inconsistent', 'Store price cell (stock)',
        'bluettipower.com: bundle option "AC180+BLUETTI Charger 1" US$748.00 is orderable (checkout took it with DEALECTRIC at $710.60) and its page shows no ship notice; BLUETTI\'s AC180 page says "AC180 ships from 12.24. … All others ship as normal." The page marks the AC180, AC180 × 2, AC180 + Charger 2 and AC180 + 100 W rows "pre-order, ships Dec 24" but leaves this AC180 bundle unmarked. https://www.bluettipower.com/products/ac180-bluetti-charger-1-dc-input-cable', '19:27',
        '$748 (pre-order, ships Dec 24)')
bf_find('anker-solix-c1000-gen-2-ankersolix', 'wrong', 'Store price cell (stock)',
        'ankersolix.com/products/c1000-gen2: "Shipping Update: Due to high demand, all C1000 Gen 2 orders will ship within 5–9 weeks." $699.99, Add to Cart. The store does not call it a pre-order and gives no February date (5–9 weeks from Dec 4 runs Jan 8 to Feb 5).', '18:59',
        '$699.99 (all C1000 Gen 2 orders ship within 5–9 weeks)')
bf_find('anker-solix-e10-power-module-2-battery', 'wrong', 'Store price cell (stock)',
        'ankersolix.com/products/e10-b: "Shipping Update: E10 system (No Power Dock): in stock in CA/TX only; other states ship mid-Jan." $5,999.00, Add to Cart. The row leaves out that the system is in stock in California and Texas, which the page\'s own E10 + Power Dock row states.', '18:59',
        '$5,999 (in stock in California and Texas; other states ship mid-January)')
# code findings
bf_find('bougerv-crx3-30qt-240wh', 'wrong', 'Best tested code / Price after code',
        'bougerv.com checkout for "CRX3 30QT … Fridge+Battery": the store adds a "Worry-Free Purchase" line ($12.89), subtotal $402.88, order discount BVBF07 −$28.20, which is 7% of $402.88. On the $389.99 fridge alone 7% is $27.30, so the price after code is $362.69, not $361.79.', '19:11',
        'BVBF07, $27.30 (7%) and $362.69 after code', quote='BVBF07, $28.20 (7%)')
bf_find('bougerv-crd2-v2-43qt-240wh', 'wrong', 'Best tested code / Price after code',
        'bougerv.com checkout for "CRD2 V2.0 43QT … Fridge with Battery": the store adds a "Worry-Free Purchase" line ($9.29), subtotal $489.28, order discount BVBF07 −$34.24. On the $479.99 fridge alone 7% is $33.60, so the price after code is $446.39, not $445.68 (the row\'s $34.31 is 7% of neither figure).', '19:12',
        'BVBF07, $33.60 (7%) and $446.39 after code', quote='BVBF07, $34.31 (7%)')
for s, st, fx in (
    ('bluetti-ac180-2x200w-solar-kit', 'bluettipower.com checkout for "AC180+2*200W Solar | 1800W,1152Wh,400W Solar Kit": Discount code DEALECTRIC (−$61.60), original price $1,232.00, discounted price $1,170.40.', 'DEALECTRIC, $61.60 (5%) → $1,170.40'),
    ('bluetti-elite-400-500w-solar-kit', 'bluettipower.com checkout for "Elite 400+500W": Discount code DEALECTRIC (−$112.45), original price $2,249.00, discounted price $2,136.55.', 'DEALECTRIC, $112.45 (5%) → $2,136.55'),
    ('bluetti-elite-400-2x350w-solar-kit', 'bluettipower.com checkout for "Elite 400+2*350W": Discount code DEALECTRIC (−$122.40), original price $2,448.00, discounted price $2,325.60.', 'DEALECTRIC, $122.40 (5%) → $2,325.60'),
    ('natures-generator-150w-wind-turbine', 'naturesgenerator.com checkout for "Nature\'s Generator 150W Wind Turbine": Discount code DEALECTRIC5 (−$27.49), original price $549.99, discounted price $522.50.', 'DEALECTRIC5, $27.49 (5%) → $522.50'),
    ('bougerv-arch2-200w', 'bougerv.com checkout for "BougeRV Arch 2.0 200W N-Type Fiberglass Flexible Solar Panel | 1PC": "Discount code GGP10 (−$24.99)", original price $249.99, discounted price $225.00, in three tests with three different codes passed in (BK08, BVBF07, none). GGP10 is the store\'s own product code; the tests ran in a browser profile other agents share, so a code left in the checkout session cannot be ruled out.', 'GGP10 (the store applies it at checkout), $24.99 (10%) → $225.00'),
):
    bf_find(s, 'wrong', 'Best tested code cell, which reads "no code applies" (price after code ' + fm(BYS[s]['after']) + ')', st, {'bluetti-ac180-2x200w-solar-kit': '19:11', 'bluetti-elite-400-500w-solar-kit': '19:31', 'bluetti-elite-400-2x350w-solar-kit': '19:32', 'natures-generator-150w-wind-turbine': '19:28', 'bougerv-arch2-200w': '19:31'}[s], fx,
            quote=BYS[s]['name'])
for x in BFROWS:
    if x.get('code_v') == 'cnv':
        cq = x['r']['code'].split(' // ')[0]
        if x['brand'] == 'OSCAL':
            bf_find(x['slug'], 'cnv', 'Best tested code / Price after code', 'store.oscal.hk shows this product sold out (variant not available), as it does every OSCAL power station on the page, so RKNZF5TVK1F2 cannot be put through a cart today. The arithmetic holds. ' + D[x['slug']]['merchant_url'], '18:57',
                    'Keep the last cart-test date beside the code; it cannot be re-tested until a product is back in stock', quote=cq)
        else:
            bf_find(x['slug'], 'cnv', 'Best tested code / Price after code', 'ALLPOWERS\'s checkout removes the kit as SOLD OUT, so no after-code total can be read; DEALECTRIC10 works on other ALLPOWERS items and the arithmetic holds.', '19:29',
                    'Hold the after-code price until the kit can be checked out again', quote=cq)
bf_find('bluetti-3-energypro-6k-at1-smart-distribution-panel', 'wrong', 'Buy link',
        'https://dealectric.com/go/bluetti-3-energypro-6k-at1-smart-distribution-panel answers 302 to awin with ued=https://www.bluettipower.com/products/3-energypro-6k-at1 (the offers.json merchant_url). BLUETTI redirects that address to https://www.bluettipower.com/pages/energypro-6k-home-energy-storage-system, the EnergyPro 6K overview page: "Order Now", "Free Consultation", no price, no "3 × EnergyPro 6K + AT1" option; its Buy Now button did not open a product or cart. The store\'s variant data still lists "3*EnergyPro 6K + AT1" at $15,430.00.', '19:31',
        'Link the page BLUETTI sells this system from, or mark the row "by consultation; price from BLUETTI\'s product data"', quote='https://dealectric.com/go/bluetti-3-energypro-6k-at1-smart-distribution-panel')

# ---- Amazon paragraph
AN = json.load(open('amz_names.json'))
AMZ_BAD = {
 'B0H4W51ZMH': ('B0C864NQN2', '"Fossibot F2400 pink", $2,999.00, sold by HK Hongli Tech, only 1 left', 'another listing in the family, not the F2400 station at its normal price'),
 'B0DB1S36YP': ('B0B8MXPRDB', '"EF ECOFLOW Portable Power Station RIVER 2, 256Wh 300W", $229.00, ECOFLOW Direct', 'the RIVER 2, not the RIVER 3'),
 'B0FS67DKV5': ('B0BNN9M6ZP', '"BLUETTI 60W Portable Solar Panel", $139.00, sold by Bluetti', 'a 60 W folding panel, not the PV100 FX flexible panel'),
 'B0G1T1HKYQ': ('B0C4DW17PD', '"EF ECOFLOW Portable Power Station DELTA 2 Max 2048Wh", $1,028.99, EcoFlow Inc.', 'the DELTA 2 Max alone, not the DELTA 3 Max with 2 × 100 W panels'),
 'B0HMKR7119': ('B0HMKBHW25', '"BLUETTI Elite 30 Mini Portable Power Station 288Wh Pink", $249.99, usually ships within 4 to 5 weeks', 'the pink station alone, not the Elite 30 mini + 100 W panel kit'),
}
asins = re.findall(r'amazon\.com/dp/([A-Z0-9]+)\?tag=dealectric-20', open('black-friday-power-station-deals.html').read())
asins = list(dict.fromkeys(asins))
for a in asins:
    o = json.load(open(f'amz/{a}.json')); nm = AN.get(a, a)
    where = 'paragraph "Sold on Amazon.com…" under the table'
    if a in AMZ_BAD:
        land, what, why = AMZ_BAD[a]
        add(P, f'{nm}: Amazon link /dp/{a}', where, f'redirects to /dp/{land}: {what} ({o["utc"]}, same at {json.load(open(f"amz2/{a}.json"))["utc"]})', 'wrong')
        find(P, 'wrong', where + f', link https://www.amazon.com/dp/{a}?tag=dealectric-20', f'{nm} (Amazon)',
             f'Opened without the tag, https://www.amazon.com/dp/{a} redirects to https://www.amazon.com/dp/{land}: {what}. That is {why}. Same result on a second read.', o['utc'],
             f'Find the live ASIN for the {nm} or drop it from the list')
    else:
        av = (o.get('availability') or '').strip().replace('\n', ' ') or ('Add to cart' if 'Add to cart' in (o.get('buybox') or '') else '')
        add(P, f'{nm}: Amazon link /dp/{a}', where, f'stays on {a}: "{(o.get("productTitle") or "")[:80]}", {o.get("price") or "no price"}, {av[:60]} ({o["utc"]})', 'correct')
add(P, '"Sold on Amazon.com, where today\'s price shows on the Amazon page" (all 37 listings)', 'paragraph under the table', '36 of 37 show a price and can be ordered or pre-ordered; Growatt HELIOS 3600 (B0DF7SZJWY): "Currently unavailable. We don\'t know when or if this item will be back in stock.", no price', 'wrong')
find(P, 'wrong', 'paragraph "Sold on Amazon.com…" under the table, link https://www.amazon.com/dp/B0DF7SZJWY?tag=dealectric-20', 'Growatt HELIOS 3600 Portable Power Station (Amazon)',
     'amazon.com/dp/B0DF7SZJWY, "GROWATT HELIOS 3600 Portable Power Station, 3600Wh LFP Solar Generator": "Currently unavailable. We don\'t know when or if this item will be back in stock." No price, no offers. (Growatt\'s own store sells it at $1,599, in the table above.)', '19:07',
     'Take the HELIOS 3600 out of the Amazon list while Amazon shows it unavailable; the Growatt store row already covers it')

# ---- sale table and short answer
SALE = [
 ('ALLPOWERS', 'Black Friday Finale, Nov 27–Dec 4: extra 5% off $1,000+, 7% off $1,500+, 10% off $2,500+ (on now)', 'iallpowers.com/pages/black-friday-sale-2026: "NOV 27–DEC 4 · BLACK FRIDAY FINALE", 5% / 7% / 10% tiers at $1,000 / $1,500 / $2,500 (19:16). At checkout a $2,562.15 cart drew "SPEND $1,500+ – GET AN EXTRA 7% OFF" (−$179.35), not 10%, and a $1,038.05 cart drew the first-order welcome 5%', 'correct'),
 ('BougeRV', 'Nothing announced on BougeRV\'s US site when we checked (2026-11-29).', 'bougerv.com home: "Cyber Monday Encore Sale · UP TO 72% OFF · The Biggest Sale is Still On", "Encore Flash Deals Are Live"; product pages carry a "Cyber Monday Encore Sale" badge and a countdown with about 3 days left (19:17)', 'wrong'),
 ('JJNSOLAR', 'Nothing announced on JJNSOLAR\'s US site when we checked (2026-11-29).', 'jjnsolar.com home: no dated sale; "GET 5% OFF YOUR FIRST ORDER" (19:17)', 'correct'),
 ('BLUETTI', 'Nothing announced on BLUETTI\'s US site when we checked (2026-12-03).', 'bluettipower.com home: no sitewide sale banner; a "Pre-Launch Deal" sign-up and "5% off your first order" (19:17)', 'correct'),
 ("Nature's Generator", 'Nothing announced on Nature\'s Generator\'s US site when we checked (2026-11-29).', 'naturesgenerator.com home: "Best Deals" and per-product % OFF badges, no named or dated sale (19:17)', 'correct'),
 ('Tenergy', 'Nothing announced on Tenergy\'s US site when we checked (2026-11-29).', 'power.tenergy.com home: only "FREE GROUND SHIPPING On Orders Over $50 - Enter Coupon Code: THANKS" (19:17)', 'correct'),
 ('Anker SOLIX', 'Nothing announced on Anker SOLIX\'s US site when we checked (2026-11-29).', 'ankersolix.com home: "Cyber Week Sale | Dec. 1st - 7th", "E10 Cyber Week Deal: Up to $2,717 in Free Gifts + 60 Monthly Installments | Dec. 1st - 7th", "Save up to 55%" (19:17)', 'wrong'),
 ('Growatt', 'Nothing announced on Growatt\'s US site when we checked (2026-11-29).', 'growattportable.com home: "Spend $3,000, Save $100 | Spend $5,000, Save $300", "Growatt Black Friday Sale · 15% OFF on All Inverters & Solar Batteries", "Dec.1, 2026 ~ Jan 7, 2027 · HOPE Christmas Sale" (19:17)', 'wrong'),
 ('Sun Gold Power', 'Nothing announced on Sun Gold Power\'s US site when we checked (2026-11-29).', 'sungoldpower.com: "🎄 CHRISTMAS GIFT SALE - UP TO 25% OFF | GET $50 OFF YOUR FIRST ORDER | FREE SHIPPING" on every page (18:58, 19:18)', 'wrong'),
 ('OSCAL', 'Black Friday Sale: up to 50% off; the power stations on the sale page showed sold out (on when we checked, Dec 3; no end date given)', 'store.oscal.hk/pages/black-friday: "Up To 50% Off", products Sold out (19:18)', 'correct'),
 ('Mango Power', 'Black Friday Mega Sale: up to 70% off with 60-day price protection (on when we checked, Dec 3; no end date given)', 'mangopower.com home: "UP TO 70%OFF", "60-Day Price Protection"; the banner now reads "Christmas Sale" (19:18)', 'correct'),
]
FIX = {'BougeRV': 'Cyber Monday Encore Sale: up to 72% off (on when we checked, Dec 4; the product-page timer ends about Dec 7)',
       'Anker SOLIX': 'Cyber Week Sale, Dec 1–7: up to 55% off; E10 deal with up to $2,717 in free gifts (on now)',
       'Growatt': 'Spend $3,000 save $100, spend $5,000 save $300; 15% off inverters and solar batteries; HOPE Christmas Sale Dec 1–Jan 7 (on when we checked, Dec 4)',
       'Sun Gold Power': 'Christmas Gift Sale: up to 25% off, $50 off a first order (on when we checked, Dec 4; no end date given)'}
URLS = {'BougeRV': 'https://www.bougerv.com/', 'Anker SOLIX': 'https://www.ankersolix.com/', 'Growatt': 'https://growattportable.com/', 'Sun Gold Power': 'https://sungoldpower.com/'}
for b, claim, st, vd in SALE:
    n = sum(1 for x in BFROWS if x['name'].startswith(b.split()[0]))
    add(P, f'{b}: sale now — {claim}', f'"Sale dates for these brands" table and the "Brand\'s sale now" cell of its {n} rows (counted once)', st, vd)
    if vd == 'wrong':
        find(P, 'wrong', f'"Sale dates for these brands" table, row {b}; repeated in the "Brand\'s sale now" cell of {n} rows', claim, st + ' ' + URLS[b], '19:17', FIX[b])
add(P, 'short answer: "3 of these 11 brands still have a sale running; still running today: ALLPOWERS Nov 27–Dec 4…"', 'short answer', 'seven of the eleven show a sale on their US sites today: ALLPOWERS, BougeRV, Anker SOLIX, Growatt, Sun Gold Power, OSCAL, Mango Power', 'wrong')
find(P, 'wrong', 'short answer, last sentence', '3 of these 11 brands still have a sale running; still running today: ALLPOWERS Nov 27–Dec 4 (extra 5% off $1,000+, 7% off $1,500+, 10% off $2,500+).',
     'Sales showing on the brands\' US sites at 19:16–19:18 UTC: ALLPOWERS (Black Friday Finale, Nov 27–Dec 4), BougeRV (Cyber Monday Encore Sale, up to 72% off), Anker SOLIX (Cyber Week Sale, Dec 1–7), Growatt (spend-and-save, 15% off inverters and batteries, HOPE Christmas Sale to Jan 7), Sun Gold Power (Christmas Gift Sale, up to 25% off), OSCAL (Black Friday, up to 50% off), Mango Power (Christmas Sale, up to 70% off). That is 7 of 11.', '19:18',
     '7 of these 11 brands have a sale running today: ALLPOWERS (Nov 27–Dec 4), BougeRV, Anker SOLIX (Dec 1–7), Growatt, Sun Gold Power, OSCAL and Mango Power.')
add(P, 'short answer: R3500 Home Backup Power Station at $1,055.12 through this link (APBF12 takes $143.88, 12%, off $1,199; last passed 2026-12-04)', 'short answer', 'checkout with APBF12: −$143.88, total $1,055.12 (19:10, 19:21)', 'correct')
add(P, 'short answer: "the biggest discount confirmed at checkout is the ALLPOWERS R3500 Home Backup Power Station"', 'short answer', 'APBF12\'s 12% is on 15 other rows too, with larger savings (R3500 + 2× SP039: $307.45 off, no pre-order note on its row), and the table headed "biggest discount first" opens with the R3500 + 2× SF200 kit', 'inconsistent')
find(P, 'inconsistent', 'short answer, second sentence', 'the biggest discount confirmed at checkout is the ALLPOWERS R3500 Home Backup Power Station at $1,055.12 through this link (code APBF12 takes $143.88, 12%',
     'On the page itself APBF12 takes the same 12% off 15 other ALLPOWERS rows, several with bigger savings: R3500 + 2× SP039 600 W kit $307.45 off ($2,254.70 at checkout, 19:22), R3500 + 2× SP037 $261.85, R3500 + SP039 $239.17. The table headed "biggest discount first" opens with the R3500 + 2× SF200 kit ($175.56), not the R3500 station.', '19:22',
     'the biggest discount on a power station that ships now is the ALLPOWERS R3500 … (12%, $143.88); the same code takes 12% off every ALLPOWERS kit over $1,000 below')
add(P, 'short answer: BLUETTI Elite 300 + 2× 200 W kit (pre-order, ships early February 2027) at $1,614.05 (DEALECTRIC takes $84.95, 5%, off $1,699)', 'short answer', 'store: $1,699.00, "Orders placed on or after Nov. 30 (PST): Ships starting early February"; checkout: DEALECTRIC (−$84.95), $1,614.05 (19:10)', 'correct')
add(P, 'structure: "178 of the 246 power stations, solar kits and panels below have a code"', 'line under the short answer', '209 table rows + 37 Amazon listings = 246; 178 rows carry a code', 'correct')

# =====================================================================================================
# pick problems
# =====================================================================================================
PICK = {p: 0 for p in PAGES}
PICK['1000wh-power-station-with-400w-solar-panel-bundle'] = 1
find('1000wh-power-station-with-400w-solar-panel-bundle', 'pick', 'title pick: header Pick line and short answer',
     'Pick: ALLPOWERS P1800 + SP037 400 W: $698 on iallpowers.com',
     'The page links one seller for its pick, iallpowers.com, and that store\'s checkout rejects the kit: "Out of stock — These items are no longer available and will be removed from your cart. ALLPOWERS 1800W Solar Generator P1800 1024Wh with 400W Solar Panel · P1800 + 1x SP037 · SOLD OUT" (19:10, 19:10, 19:25, 19:27, 19:29). The product page still shows PRE-ORDER with dispatch from Dec 7 and an Add to cart button, and adding to the cart works; only the checkout refuses.', '19:29',
     'Pick a kit that passes checkout today, or say plainly that ALLPOWERS\'s checkout shows the P1800 + SP037 kit sold out (2026-12-04). On the page, the S2000 Pro + SP037 kit ($1,043.10, $917.93 with APBF12, dispatch from Dec 7) passes checkout; on the store, the P1800 + SP039 600 W kit ($798, $718.20 with DEALECTRIC10) does too.')

# =====================================================================================================
# write
# =====================================================================================================
def esc(s): return str(s).replace('|', '\\|').replace('\n', ' ')
TITLE = {
 'qi2-car-charger-that-keeps-iphone-cool': 'Which Qi2 magnetic car charger keeps an iPhone cool and charging at full speed? (2026)',
 'ecoflow-titan-5000-plus': 'EcoFlow TITAN 5000 Plus',
 'best-2000wh-solar-generator-kit-with-panels': 'Best 2,000 Wh solar generator kits with panels included (2026)',
 '1000wh-power-station-with-400w-solar-panel-bundle': '1,000 Wh power stations sold with a 400 W solar panel (2026)',
 'black-friday-power-station-deals': 'Portable power station deals after Black Friday 2026',
 'best-usb-xlr-microphone': 'Best USB XLR microphone',
 'glinet-beryl-ax-gl-mt3000': 'GL.iNet Beryl AX (GL-MT3000) Wi-Fi 6 Travel Router',
}
NOTES = {
 'qi2-car-charger-that-keeps-iphone-cool': [
   'Not counted as a claim: ESR\'s own banner prints "20% off sitewide with code FLC20", which would make the OmniLock $50.39, $1.27 under the page\'s $51.66 link price (not cart-tested).',
   'Not counted as a claim: UGREEN prints code UL55967 in the MagFlow 25W buy box; it takes $11.00 off at checkout ($28.99). The page lists the charger at $39.99 with a plain Buy link.'],
 'best-2000wh-solar-generator-kit-with-panels': [
   'Not counted (a spec): the ALLPOWERS listing the page cites for the SP037 on its own is now titled "Flash Deal-ALLPOWERS SP037 Monocrystalline Portable Solar Panel 400W"; the page calls the SP037 polycrystalline and builds its 55% output caveat on that.'],
 '1000wh-power-station-with-400w-solar-panel-bundle': [
   'Not counted as a claim: the BLUETTI AC180 + 2 × 200 W row gives no code price and a plain Buy link, but DEALECTRIC took 5% off that kit at checkout today (−$61.60, $1,170.40, 19:11). The same kit is marked "no code applies" on the Black Friday page, where it is counted.'],
 'black-friday-power-station-deals': [
   '"No code applies" rows were counted only where the brand has a published code and it was put through checkout (5 rows: all five took a discount). The other 26 are brands with no code on the page.',
   'Code claims on sold-out rows (35 BLUETTI, 3 ALLPOWERS) were judged on arithmetic plus the code passing on other items of the brand; they cannot be carted.',
   'Every available ALLPOWERS row was put through checkout with its own code (38 rows); 36 totals matched to the cent and 2 kits were refused as sold out.',
   'Code end dates ("ends 2026-12-14") and the "Its Cyber Monday (Nov 30) sale" column are history or cannot be read from the store, and were not counted.'],
}
tot = {}
out = []
out.append('# Blind audit a1 — 2026-12-04\n')
out.append('Auditor a1. Pages fetched from dealectric.com with curl at 18:42 UTC; store reads between 18:46 and 19:32 UTC on 2026-12-04. Stores were read directly (curl where the store allowed it, otherwise one background tab at a time in the agent\'s Chrome); no /go/ link was opened or followed (redirect targets were read with the link-check bot user agent), and Amazon listings were opened without the tag. Codes were tested through cart links to the store\'s checkout; nothing was ordered and no details were entered.\n')
out.append('Verdicts: correct / wrong / inconsistent (internally inconsistent) / cnv (could not verify). One row per distinct claim per page; a fact repeated in several places on a page is one row with its places listed.\n')
order = PAGES
summary_rows = []
for p in order:
    cl = C[p]
    n = len(cl); k = {v: sum(1 for c in cl if c[3] == v) for v in ('correct', 'wrong', 'inconsistent', 'cnv')}
    tot[p] = {'page': p, 'checked': n, 'correct': k['correct'], 'wrong': k['wrong'], 'inconsistent': k['inconsistent'], 'cnv': k['cnv'], 'pick': PICK[p]}
    out.append(f'\n## {p}\n')
    out.append(f'https://dealectric.com/{p} — "{TITLE[p]}"\n')
    out.append(f'Checked {n}: {k["correct"]} correct, {k["wrong"]} wrong, {k["inconsistent"]} inconsistent, {k["cnv"]} could not verify; pick problems: {PICK[p]}.\n')
    out.append('| # | Claim | Where | Store value | Verdict |')
    out.append('|---|---|---|---|---|')
    for i, (claim, where, store, vd) in enumerate(cl, 1):
        out.append(f'| {i} | {esc(claim)} | {esc(where)} | {esc(store)} | {vd if vd != "cnv" else "could not verify"} |')
    fs = [f for f in F if f['page'] == p]
    out.append(f'\n### Findings ({len(fs)})\n')
    if not fs: out.append('None.\n')
    for j, f in enumerate(fs, 1):
        lab = {'wrong': 'wrong', 'inconsistent': 'internally inconsistent', 'cnv': 'could not verify', 'pick': 'pick problem'}[f['verdict']]
        out.append(f'{j}. **{lab}** — {f["where"]}')
        out.append(f'   - Page text: "{f["quote"]}"')
        out.append(f'   - Store now: {f["store"]}')
        out.append(f'   - Read: {f["read_utc"]} UTC')
        out.append(f'   - Corrected wording: {f["fix"]}\n')
    if NOTES.get(p):
        out.append('Notes:\n')
        for nline in NOTES[p]: out.append(f'- {nline}')
        out.append('')
out.append('\n## Totals\n')
out.append('| Page | Checked | Correct | Wrong | Inconsistent | Could not verify | Pick problems |')
out.append('|---|---|---|---|---|---|---|')
for p in order:
    t = tot[p]; out.append(f'| {p} | {t["checked"]} | {t["correct"]} | {t["wrong"]} | {t["inconsistent"]} | {t["cnv"]} | {t["pick"]} |')
T = {k: sum(tot[p][k] for p in order) for k in ('checked', 'correct', 'wrong', 'inconsistent', 'cnv', 'pick')}
out.append(f'| **All 7** | {T["checked"]} | {T["correct"]} | {T["wrong"]} | {T["inconsistent"]} | {T["cnv"]} | {T["pick"]} |')
out.append('')
js = {'pages': [tot[p] for p in order], 'findings': [{k: f[k] for k in ('page', 'verdict', 'where', 'quote', 'store', 'read_utc', 'fix')} for f in F]}
out.append('```json')
out.append(json.dumps(js, ensure_ascii=False, indent=1))
out.append('```')
if '--write' in sys.argv:
    open(OUT, 'w').write('\n'.join(out) + '\n')
# consistency: findings per page vs non-correct claims
for p in order:
    fs = [f for f in F if f['page'] == p and f['verdict'] != 'pick']
    nc = tot[p]['wrong'] + tot[p]['inconsistent'] + tot[p]['cnv']
    print(p, tot[p], 'findings', len(fs), 'non-correct claims', nc)
print('TOTAL', T, 'findings', len(F))
