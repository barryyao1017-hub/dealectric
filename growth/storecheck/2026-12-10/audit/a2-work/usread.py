"""usread.py URL [js...] : isolated context; force Shopify market to US if needed; run shop.js + note.js (+extra js)."""
import sys,time,json,datetime
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
url=sys.argv[1]
ctx=C.new_context(); t=None
def now(): return datetime.datetime.now(datetime.UTC).strftime('%H:%M:%S')
try:
    t=C.Tab(url,context=ctx); time.sleep(8)
    st=t.eval('JSON.stringify({href:location.href,cur:(window.Shopify||{}).currency,country:(window.Shopify||{}).country})'); print('first',st)
    if json.loads(st).get('country')!='US':
        r=t.eval("""(async()=>{const f=new FormData();f.append('form_type','localization');f.append('_method','put');f.append('return_to','/');f.append('country_code','US');const r=await fetch('/localization',{method:'POST',body:f});return r.status+' '+r.url})()""")
        print('localization ->',r); t.call('Page.navigate',url=url); time.sleep(9)
    print('UTC',now(),t.eval('JSON.stringify({href:location.href,title:document.title,cur:(window.Shopify||{}).currency,country:(window.Shopify||{}).country})'))
    for js in [open('shop.js').read(),open('note.js').read()]+sys.argv[2:]:
        try:
            r=t.eval(js); print(r if isinstance(r,str) else json.dumps(r))
        except Exception as e: print('ERR',e)
        print('-----')
finally:
    if t: t.close()
    C.dispose_context(ctx)
