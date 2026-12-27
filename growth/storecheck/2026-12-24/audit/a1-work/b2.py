from rd import *
ctx=C.new_context()
try:
    t=C.Tab('https://www.bluettipower.com/products/ac180?variant=45791800885467',ctx); time.sleep(9)
    print(now(), t.eval("""JSON.stringify([...document.querySelectorAll('button,input[type=submit],a.btn')].filter(b=>/cart|buy|stock|sold|notify/i.test(b.innerText||b.value)).map(b=>[(b.innerText||b.value).trim().slice(0,40),b.disabled,b.offsetParent!==null,b.className.slice(0,50)]))"""))
    for v in [45791800885467,45427542491355,44099774480603,47351650091227,47048301347035,49161674326235,51033777897691]:
        print(now(),v,t.eval("""(async()=>{await fetch('/cart/clear.js',{method:'POST'});const r=await fetch('/cart/add.js',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:%d,quantity:1})});const x=await r.text();return r.status+' '+x.slice(0,250)})()"""%v))
        time.sleep(2)
    t.close()
finally: C.dispose_context(ctx)
def co(url,w=12):
    ctx=C.new_context()
    try:
        t=C.Tab(url,ctx); time.sleep(w); print('##',url,now()); print(t.eval('location.href')[:140], '|', t.eval('document.title')); 
        x=t.eval('document.body.innerText'); import re; print(re.sub(r'\n\s*\n+','\n',x)[:2200]); t.close()
    finally: C.dispose_context(ctx)
for u in ['45791800885467:1,48836183392475:1','45427542491355:1,48836183392475:1','47048301347035:1','49161674326235:1','51033777897691:1']:
    co('https://www.bluettipower.com/cart/%s?discount=DEALECTRIC'%u)
