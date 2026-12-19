import sys,time,json
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools')
import codesweep as C
url=sys.argv[1]; code=sys.argv[2] if len(sys.argv)>2 else None
print('read_utc',time.strftime('%H:%M',time.gmtime()),url)
ctx=C.new_context(); t=None
def load(t,url,tries=5):
    for k in range(tries):
        t.call('Page.navigate',url=url); time.sleep(14)
        txt=t.eval("document.body?document.body.innerText.slice(0,200):''")
        if "couldn’t load" not in txt and txt.strip():
            for w in range(10):
                if t.eval("!![...document.querySelectorAll('button')].find(b=>/^Add to Cart$/i.test(b.innerText.trim()))"): return True
                time.sleep(3)
        print('  load failed, retry',k); time.sleep(15)
    return False
CART=r"""(()=>{const e=[...document.querySelectorAll('[role=dialog],aside')].map(e=>e.innerText.replace(/\n+/g,' / ')).filter(s=>/Your Cart/.test(s))[0]||'';const i=e.indexOf('Your Cart');return e.slice(i,i+900)})()"""
try:
    t=C.Tab('about:blank',context=ctx)
    ok=load(t,url); print('pdp',ok, t.eval("document.title"))
    print('PDP:',t.eval(r"""(()=>{const d=document.cloneNode(true);d.querySelectorAll('script,style,noscript,svg').forEach(e=>e.remove());const t=(d.querySelector('main')||d.body).textContent.replace(/\s+/g,' ');return (t.match(/.{0,100}\$\s?\d[\d,.]*.{0,60}/g)||[]).slice(0,3).join(' || ')+' ## '+(t.match(/.{0,40}(In Stock|Out of Stock|Sold Out|Notify|Pre-?order|Back-?order|Estimated delivery).{0,40}/gi)||[]).slice(0,3).join(' || ')})()"""))
    print(t.eval(r"""(()=>{const b=[...document.querySelectorAll('button')].find(b=>/^Add to Cart$/i.test(b.innerText.trim()));if(!b)return 'no atc';b.click();return 'clicked atc'})()"""))
    time.sleep(8)
    print('BEFORE CODE:',t.eval(CART))
    if code:
        print(t.eval(r"""(()=>{const b=[...document.querySelectorAll('button')].find(b=>/Have a promo code/i.test(b.innerText));if(!b)return 'no promo btn';b.click();return 'clicked promo'})()"""))
        time.sleep(2)
        print(t.eval(r"""(()=>{const el=document.querySelector('#promo-code');if(!el)return 'no input';const s=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;el.focus();s.call(el,'%s');el.dispatchEvent(new Event('input',{bubbles:true}));el.dispatchEvent(new Event('change',{bubbles:true}));const f=el.closest('form');const b=(f&&f.querySelector('button'))||[...document.querySelectorAll('button')].find(b=>/^apply$/i.test(b.innerText.trim()));if(b){b.click();return 'applied via '+b.innerText}return 'no apply btn'})()""" % code))
        time.sleep(8)
        print('AFTER CODE:',t.eval(CART))
finally:
    if t: t.close()
    C.dispose_context(ctx)
