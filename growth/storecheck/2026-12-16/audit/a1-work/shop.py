# shop.py <tag> <product url> [regex]  -> rendered read + .js variants, default context
import sys,time,re,json
sys.path.insert(0,'tools'); import codesweep as C
W=sys.argv[0].rsplit('/',1)[0]
tag,u=sys.argv[1],sys.argv[2]
pat=sys.argv[3] if len(sys.argv)>3 else r'(?i)pre-?order|ships? |shipping|dispatch|sold out|in stock|out of stock|\$\d|add to cart|buy now|code|save|deliver|notify'
t=C.Tab(u)
try:
    time.sleep(12)
    print('=====',time.strftime('%H:%M',time.gmtime()), t.eval("location.href")); print(t.eval("document.title"))
    print('cur', t.eval("JSON.stringify([window.Shopify&&Shopify.currency, window.Shopify&&Shopify.country])"))
    h=re.search(r'/products/([^?#/]+)',u).group(1)
    js=t.eval(f"fetch('/products/{h}.js').then(r=>r.text())")
    open(f'{W}/{tag}.js','w').write(js)
    try:
        d=json.loads(js); print(d['title'],'| handle',d['handle'])
        for v in d['variants']: print('  ',v['id'],v['title'],v['price']/100,(v.get('compare_at_price') or 0)/100,v['available'],v.get('sku'))
    except Exception as e: print('JS ERR',e,js[:200])
    txt=t.eval("document.body.innerText"); open(f'{W}/{tag}.txt','w').write(txt)
    seen=set()
    for l in txt.split('\n'):
        l=l.strip()
        if l and l not in seen and re.search(pat,l) and len(seen)<70:
            seen.add(l); print('  ',l[:230])
finally:
    t.close()
