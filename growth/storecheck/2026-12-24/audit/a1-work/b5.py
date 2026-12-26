from rd2 import *
import sys
L=[l.split(None,1) for l in open(sys.argv[1]) if l.strip()]
ctx=C.new_context()
SJ="(async()=>{const p=location.pathname.split('/products/')[1];if(!p||!window.Shopify)return null;const d=await (await fetch('/products/'+p+'.js')).json();return JSON.stringify({c:Shopify.currency&&Shopify.currency.active,v:d.variants.map(v=>[v.id,v.title,v.price/100,(v.compare_at_price||0)/100,v.available])})})()"
try:
    for n,u in L:
        u=u.strip()
        try:
            r=page(u,ctx,js=SJ); json.dump(r,open(f'pg/{n}.json','w'))
            print('##',n,r['t'],r['url'][:150],'|',r['title'],'|',len(r['text']),r.get('js'),flush=True)
        except Exception as e: print('##',n,'ERR',e,flush=True)
        time.sleep(1)
finally: C.dispose_context(ctx)
