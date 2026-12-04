"""Shopify product read in one background tab: variants from <handle>.js (in-page fetch) + stock/ship/price lines + buttons. usage: sp.py URL [wait] [maxlines]"""
import sys,time,json,datetime,urllib.parse,re
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
url=sys.argv[1]; wait=float(sys.argv[2]) if len(sys.argv)>2 else 9; mx=int(sys.argv[3]) if len(sys.argv)>3 else 45
t=C.Tab(url)
try:
    time.sleep(wait)
    print('READ_UTC',datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S'))
    print('HREF',t.eval('location.href')); print('TITLE',t.eval('document.title'))
    try:
        r=t.eval("fetch(location.pathname.replace(/\\/$/,'')+'.js').then(r=>r.ok?r.json():{err:r.status}).then(d=>JSON.stringify(d.err?d:{t:d.title,h:d.handle,v:d.variants.map(v=>[v.id,v.title,v.price/100,(v.compare_at_price||0)/100,v.available])}))")
        d=json.loads(r)
        if 'err' in d: print('JS',d)
        else:
            print('PRODUCT',d['t'],'| handle',d['h'])
            for v in d['v']: print('   ',v)
    except Exception as e: print('JS ERR',e)
    try: print('CURRENCY',t.eval("(window.Shopify&&Shopify.currency&&Shopify.currency.active)+' '+(window.Shopify&&Shopify.country)"))
    except Exception as e: pass
    print(t.eval("(()=>{const t=document.body.innerText.replace(/\\n\\s*\\n+/g,'\\n');const m=t.split('\\n').filter(l=>/ship|pre-?order|sold out|out of stock|restock|add to cart|buy now|notify|\\$|deliver|back-?order|coming soon|in stock|unavailable|weeks/i.test(l)&&l.length<240);return m.slice(0,%d).join('\\n')})()"%mx))
    print('BUTTONS',t.eval("JSON.stringify([...document.querySelectorAll('button,[type=submit]')].filter(b=>/add to cart|buy now|buy it now|sold out|out of stock|notify|pre-?order|coming soon|unavailable/i.test(b.innerText||b.value||'')).map(b=>[(b.innerText||b.value).trim().slice(0,40),b.disabled,b.offsetParent!==null]).slice(0,10))"))
finally:
    t.close()
