from rd2 import *
from b6 import co2
S={ 'gamakay.com':('GK10',[44792900616381,46255827648701,46532525686973]),
 'www.birdfy.com':('DEALECTRIC10',[53118773395736,52937120776472,46165627732248,49069817921816,52757074510104]),
 'www.evdances.com':('DEALECTRIC25',[51589500830018,51597869449538]),
 'iallpowers.com':('DEALECTRIC10',[48279218028697,48279304044697])}
for h,(code,vs) in S.items():
    ctx=C.new_context()
    try:
        t=C.Tab(f'https://{h}/discount/{code}?redirect=/pages/contact',ctx); time.sleep(12)
        for v in vs:
            print(h,code,now(),safe(t,"(async()=>{await fetch('/cart/clear.js',{method:'POST'});const a=await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:%d,quantity:1})});await fetch('/discount/%s');const c=await (await fetch('/cart.js')).json();return JSON.stringify([a.status,c.currency,c.total_price/100,c.total_discount/100,c.items.map(i=>[i.title,i.final_line_price/100]),(c.discount_codes||[])])})()"%(v,code)),flush=True)
            time.sleep(2)
        t.close()
    finally: C.dispose_context(ctx)
    co2(f'https://{h}/cart/{vs[0]}:1?discount={code}')
