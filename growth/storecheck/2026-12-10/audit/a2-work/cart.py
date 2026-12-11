"""cart.py PRODUCT_URL VARIANT_ID [CODE] [--checkout] : isolated context; add variant to cart, optional code; print cart.js and checkout text. No payment, no address."""
import sys,time,json,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
from urllib.parse import urlparse
args=[a for a in sys.argv[1:] if not a.startswith('--')]; flags=[a for a in sys.argv[1:] if a.startswith('--')]
url,vid=args[0],args[1]; code=args[2] if len(args)>2 else None
origin='{0.scheme}://{0.netloc}'.format(urlparse(url))
ctx=C.new_context(); t=None
def now(): return datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S')
try:
    t=C.Tab(url,context=ctx); time.sleep(8)
    print('UTC',now(),'HREF',t.eval('location.href'))
    print('region',t.eval('JSON.stringify({cur:(window.Shopify||{}).currency,country:(window.Shopify||{}).country})'))
    if t.eval('(window.Shopify||{}).country')!='US' and t.eval('location.origin')==origin:
        r=t.eval("""(async()=>{const f=new FormData();f.append('form_type','localization');f.append('_method','put');f.append('return_to',location.pathname);f.append('country_code','US');const r=await fetch('/localization',{method:'POST',body:f});return r.status+' '+r.url})()""")
        print('localization ->',r); t.call('Page.navigate',url=url); time.sleep(8)
        print('region now',t.eval('JSON.stringify({href:location.href,cur:(window.Shopify||{}).currency,country:(window.Shopify||{}).country})'))
    if t.eval('location.origin')!=origin:
        print('REDIRECTED off origin; abort'); raise SystemExit
    add=t.eval("""(async()=>{await fetch('/cart/clear.js',{method:'POST'});const r=await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({items:[{id:%s,quantity:1}]})});return r.status+' '+(await r.text()).slice(0,300)})()"""%vid)
    print('add',add)
    if code:
        t.call('Page.navigate',url=origin+'/discount/'+code+'?redirect=/cart'); time.sleep(8)
        print('after discount href',t.eval('location.href'))
    else:
        t.call('Page.navigate',url=origin+'/cart'); time.sleep(8)
    cj=t.eval("""(async()=>{const c=await (await fetch('/cart.js')).json();return JSON.stringify({currency:c.currency,total:c.total_price/100,orig:c.original_total_price/100,total_discount:c.total_discount/100,discount_codes:c.discount_codes,cart_level:c.cart_level_discount_applications,items:c.items.map(i=>({title:i.title,variant:i.variant_id,price:i.price/100,orig:i.original_price/100,final_line:i.final_line_price/100,line_disc:i.line_level_discount_allocations,disc:i.discounts}))})})()""")
    print('UTC',now(),'CART.JS',cj)
    print('CART TEXT',t.eval("(()=>{const m=document.querySelector('main')||document.body;return m.innerText.replace(/\\n\\s*\\n+/g,'\\n').slice(0,500)})()").replace('\n',' | '))
    if '--checkout' in flags:
        t.call('Page.navigate',url=origin+'/checkout'); time.sleep(12)
        print('UTC',now(),'CHECKOUT HREF',t.eval('location.href'))
        txt=t.eval("document.body.innerText.replace(/\\n\\s*\\n+/g,'\\n')")
        import re
        i=txt.find('Order summary'); print('CHECKOUT TEXT',(txt[i:i+900] if i>=0 else txt[:1500]).replace('\n',' | '))
    t.eval("fetch('/cart/clear.js',{method:'POST'}).then(r=>r.status)")
finally:
    if t: t.close()
    C.dispose_context(ctx)
