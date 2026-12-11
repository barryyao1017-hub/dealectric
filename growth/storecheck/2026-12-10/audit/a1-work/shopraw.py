#!/usr/bin/env python3.12
"""shopraw.py ORIGIN HANDLE [regex]: open ORIGIN/products/HANDLE.js in a background tab (no storefront JS runs, so no geo redirect),
print variants, then same-origin fetch the product HTML and grep its visible text."""
import sys,time,re,datetime,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
origin,handle=sys.argv[1],sys.argv[2]
rx=re.compile(sys.argv[3] if len(sys.argv)>3 else r"ship|pre-?order|back-?order|sold out|out of stock|in stock|restock|notify|coming soon|deliver|weeks|add to cart|\$\s?\d",re.I)
t=C.Tab(f'{origin}/products/{handle}.js')
try:
    time.sleep(5)
    print('READ_UTC',datetime.datetime.now(datetime.UTC).strftime('%H:%M'),'HREF',t.eval("location.href"))
    print(t.eval("(()=>{try{const d=JSON.parse(document.body.innerText);return JSON.stringify({t:d.title,h:d.handle,v:d.variants.map(v=>[v.id,v.title,v.price/100,(v.compare_at_price||0)/100,v.available])})}catch(e){return 'ERR '+e+' '+document.body.innerText.slice(0,200)}})()"))
    r=t.eval(f"fetch('/products/{handle}',{{redirect:'follow'}}).then(async r=>JSON.stringify({{status:r.status,url:r.url,html:await r.text()}}))")
    r=json.loads(r); print('HTML',r['status'],r['url'],len(r['html']))
    h=r['html']; open('lastraw.html','w').write(h)
    m=re.search(r'Shopify\.currency\s*=\s*(\{[^}]*\})',h); print('currency',m.group(1) if m else None, 'country',(re.search(r'Shopify\.country\s*=\s*"([^"]*)"',h) or [None,None])[1])
    h2=re.sub(r'(?is)<(script|style|noscript|svg|template)\b.*?</\1>',' ',h); txt=re.sub(r'<[^>]+>','\n',h2)
    import html as H; txt=H.unescape(txt)
    lines=[re.sub(r'\s+',' ',l).strip() for l in txt.split('\n')]; lines=[l for l in lines if l]
    open('lastraw.txt','w').write('\n'.join(lines))
    n=0
    for i,l in enumerate(lines):
        if rx.search(l) and len(l)<300:
            print(f'{i}: {l[:240]}'); n+=1
            if n>60: break
finally: t.close()
