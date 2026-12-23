# open cart permalink, type code into checkout discount field, apply, read
import sys,time,re,urllib.parse as U
sys.path.insert(0,'/Users/jiayiyao/Desktop/dealectric/tools'); import codesweep as C
url,code=sys.argv[1],sys.argv[2]; host=U.urlparse(url).hostname
t=C.Tab('about:blank')
try:
    t.call('Network.enable'); t.fresh_cart(host)
    t.call('Page.navigate',url=url); time.sleep(18)
    print('HREF',t.eval('location.href'))
    r=t.eval("""(async()=>{const inp=[...document.querySelectorAll('input')].find(i=>/discount|reduction/i.test((i.name||'')+(i.id||'')+(i.placeholder||'')+(i.getAttribute('aria-label')||'')));if(!inp)return 'no input';
inp.focus();const set=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;set.call(inp,%r);inp.dispatchEvent(new Event('input',{bubbles:true}));inp.dispatchEvent(new Event('change',{bubbles:true}));await new Promise(r=>setTimeout(r,800));
const form=inp.closest('form');const btn=(form?[...form.querySelectorAll('button')]:[...document.querySelectorAll('button')]).find(b=>/apply/i.test(b.innerText+(b.getAttribute('aria-label')||'')));if(btn){btn.disabled=false;btn.click()}else{inp.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true}))}
await new Promise(r=>setTimeout(r,7000));return 'applied via '+(btn?'button':'enter')})()"""%code)
    print(r)
    txt=t.eval('document.body.innerText')
    L=[l.strip() for l in txt.split('\n') if l.strip()]
    print('\n'.join([l for l in L if re.search(r'(discount|subtotal|total|code|\$|valid|eligible|isn|unable|enter a)',l,re.I) and len(l)<200 and 'security code' not in l.lower()][:30]))
finally:
    t.close()
