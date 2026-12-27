from rd2 import *
ctx=C.new_context()
try:
    t=C.Tab('https://nuphy.com/products/nuphy-air75-he-magnetic-switch-gaming-keyboard',ctx); time.sleep(20)
    x=safe(t,TXT) or ''; print(now(),safe(t,'location.href'),safe(t,'document.title'),len(x)); 
    print([m.group(0) for m in re.finditer(r'.{0,100}\$\d[\d.,]*.{0,80}',x)][:15]); print([m.group(0) for m in re.finditer(r'.{0,80}(sold out|in stock|holiday|15%|add to cart|checkpoint).{0,80}',x,re.I)][:12])
    print(safe(t,"(async()=>{const r=await fetch('/products/nuphy-air75-he-magnetic-switch-gaming-keyboard.js');return r.status+' '+(await r.text()).slice(0,200)})()"))
    t.close()
finally: C.dispose_context(ctx)
