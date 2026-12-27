from rd2 import *
from b6 import co2
ctx=C.new_context()
try:
    t=C.Tab('https://fosiaudio.com/products/subwoofer-amplifier-m03-300watts-mono-amp-full-frequency-and-sub-bass-switchable-amplifier',ctx); time.sleep(12)
    print(now(),safe(t,'location.href'),safe(t,"(async()=>{const r=await fetch('/products/subwoofer-amplifier-m03-300watts-mono-amp-full-frequency-and-sub-bass-switchable-amplifier');const j=await fetch('/products/subwoofer-amplifier-m03-300watts-mono-amp-full-frequency-and-sub-bass-switchable-amplifier.js');const s=await (await fetch('/search/suggest.json?q=M03&resources[type]=product')).json();return JSON.stringify([r.status,r.redirected,r.url,j.status,s.resources.results.products.map(p=>[p.title,p.price,p.available])])})()"))
    t.close()
    t=C.Tab('https://www.bluettipower.com/products/b500k-expansion-battery',ctx); time.sleep(12)
    print(now(),safe(t,'location.href'),safe(t,"(async()=>{const o={};for(const p of ['b500k-expansion-battery','apex-200','b500k-for-ac300-ac200l']){try{const d=await (await fetch('/products/'+p+'.js')).json();o[p]=[d.title,d.variants.map(v=>[v.id,v.title,v.price/100,v.available])]}catch(e){o[p]=''+e}}return JSON.stringify(o)})()"))
    t.close()
finally: C.dispose_context(ctx)
co2('https://www.bluettipower.com/cart/46104316281051:1?discount=DEALECTRIC')
