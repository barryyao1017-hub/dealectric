#!/usr/bin/env python3.12
"""shop.py URL [grep-regex] : Shopify product read in a background tab."""
import sys,time,re,datetime,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
url=sys.argv[1]; rx=re.compile(sys.argv[2] if len(sys.argv)>2 else r"ship|pre-?order|back-?order|sold out|out of stock|in stock|restock|notify|coming soon|deliver|weeks|add to cart|\$\s?\d",re.I)
wait=float(sys.argv[3]) if len(sys.argv)>3 else 9
t=C.Tab(url)
try:
    time.sleep(wait)
    print('READ_UTC',datetime.datetime.now(datetime.UTC).strftime('%H:%M'))
    print('HREF',t.eval("location.href")); print('TITLE',t.eval("document.title"))
    try: print('SHOPIFY',t.eval("JSON.stringify([window.Shopify&&Shopify.currency,window.Shopify&&Shopify.country,window.Shopify&&Shopify.locale,window.Shopify&&Shopify.shop])"))
    except Exception as e: print('noshopify',e)
    try:
        v=t.eval("fetch(location.pathname.replace(/\\/$/,'')+'.js').then(r=>r.ok?r.json():null).then(d=>d?JSON.stringify({title:d.title,handle:d.handle,v:d.variants.map(v=>[v.id,v.title,v.price/100,(v.compare_at_price||0)/100,v.available])}):'no .js')")
        print('JS',v)
    except Exception as e: print('jserr',e)
    txt=t.eval("document.body?document.body.innerText:''") or ''
    open('last.body.txt','w').write(txt)
    lines=[l.strip() for l in txt.split('\n') if l.strip()]
    n=0
    for i,l in enumerate(lines):
        if rx.search(l) and len(l)<400:
            print(f'{i}: {l[:260]}'); n+=1
            if n>70: break
finally:
    t.close()
