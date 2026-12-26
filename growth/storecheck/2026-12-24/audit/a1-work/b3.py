from rd import *
import re
ctx=C.new_context()
try:
    t=C.Tab('https://www.bluettipower.com/cart/45791800885467:1,48836183392475:1?discount=DEALECTRIC',ctx)
    for i in range(4):
        time.sleep(7)
        x=t.eval("(()=>{const c=document.body.cloneNode(true);c.querySelectorAll('script,style,svg,noscript').forEach(e=>e.remove());return document.visibilityState+' '+document.readyState+' '+[...c.querySelectorAll('*')].filter(e=>!e.children.length&&e.textContent.trim()).map(e=>e.textContent.trim()).join(' | ')})()")
        print(i,now(),len(x),x[:1800])
    t.close()
    t=C.Tab('https://www.bluettipower.com/products/ac180',ctx); time.sleep(9)
    x=t.eval("document.body.innerText"); print(len(x)); print(re.sub(r'\n\s*\n+','\n',x)[:1800])
    print(t.eval("(async()=>{await fetch('/cart/clear.js',{method:'POST'});await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:45791800885467,quantity:1})});await fetch('/discount/DEALECTRIC');const c=await (await fetch('/cart.js')).json();return JSON.stringify([c.currency,c.total_price,c.total_discount,c.items.map(i=>[i.title,i.quantity,i.final_line_price]),c.cart_level_discount_applications])})()"))
    t.close()
finally: C.dispose_context(ctx)
